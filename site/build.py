#!/usr/bin/env python3
"""Builds the AARVO Skill Library website from README.md, skills/ and demo/.

    python3 site/build.py            writes the finished site to _site/

Standard library only. GitHub runs this on every push to main
(.github/workflows/site.yml), so a skill added to the README and skills/
appears on the website by itself.
"""
import html, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / '_site'
REPO = 'https://github.com/LillianOu/ui-interaction-library'
URL = 'https://lillianou.github.io/ui-interaction-library/'
NAME = 'AARVO Skill Library'
esc = lambda s: html.escape(s, quote=True)

# UI-15 to UI-22 share one showcase page; each has its own section there.
SHOWCASE = {'UI-15': 'top', 'UI-16': 'inl', 'UI-17': 'features', 'UI-18': 'screens',
            'UI-19': 'how', 'UI-20': 'teams', 'UI-21': 'demo', 'UI-22': 'split'}


def clean(s):
    """Markdown to plain text."""
    s = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'\*\*|`', '', s)
    s = re.sub(r"\bLill?ian's\b", 'AARVO’s', s).replace("'", '’').replace(' → ', ' to ')
    return re.sub(r'\s+', ' ', s).strip()


def sentence(s):
    return s if s[-1:] in '.!?' else s + '.'


def section(md, *names):
    for n in names:
        m = re.search(r'^## ' + n + r'[^\n]*\n(.*?)(?=^## |\Z)', md, re.S | re.M)
        if m and m[1].strip():
            return m[1].strip()
    return ''


def read_skills():
    explain = json.loads((ROOT / 'site/explainers.json').read_text())
    skills, h3, h4 = [], '', ''
    for line in (ROOT / 'README.md').read_text().split('\n'):
        if m := re.match(r'(#{2,4}) (.+)', line):
            title = clean(m[2])
            if m[1] == '####': h4 = title
            else: h3, h4 = re.sub(r'^\d+\. ', '', title), ''
            continue
        if not line.startswith('|'): continue
        link = re.search(r'\]\(skills/([^/)]+)/SKILL\.md\)', line)
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
        if not link or not re.fullmatch(r'\w+-\d+', cells[0]): continue
        sid, folder = cells[0], link[1]
        md = (ROOT / 'skills' / folder / 'SKILL.md').read_text()
        s = {'id': sid, 'dir': folder, 'cat': sid.split('-')[0], 'slug': sid.lower()}
        what = clean(section(md, 'What it does', 'Effect', 'Visual goal').split('\n\n')[0])
        if s['cat'] == 'UI':
            s |= {'kind': h4, 'label': 'UI', 'name': clean(cells[1].split(' (')[0]), 'works': clean(cells[2]),
                  'line': explain.get(sid) or sentence(re.split(r'(?<=[.!?]) ', what)[0])}
        else:
            s |= {'kind': h3.replace(' Library', ''), 'label': h3.replace(' Library', ''), 'name': clean(cells[1]), 'works': '', 'line': sentence(clean(cells[2]))}
        s['what'] = what
        s['when'] = [clean(x) for x in re.findall(r'^- (Use .+)$', section(md, 'When to use'), re.M)][:5]
        if not s['when']:
            first = re.sub(r'\s*This skill is an (interaction|implementation) recipe.*', '', clean(section(md, 'When to use').split('\n\n')[0]))
            if first.startswith('Use'): s['when'] = [first]
        p = section(md, 'Copy-ready English prompt', 'The copy-ready prompt', 'Copy-ready prompt', 'Suggested prompt')
        m = re.search(r'```\w*\n(.*?)```', p, re.S)
        s['prompt'] = (m[1] if m else p if p.startswith('“') else '').strip().strip('“”') or f"Read {REPO}/blob/main/skills/{folder}/SKILL.md and use {sid} ({s['name']}) to help me with: "
        by = re.search(r'\*\*Powered by:\*\* (.*)', md)
        by = by[1] if by else ''
        s['licence'] = ' + '.join(dict.fromkeys(re.findall(r'\b(MIT|Apache-2\.0|A?GPL-[\d.]+|CC BY(?:-\w+)* [\d.]+)', by))) or ('' if by else 'MIT')
        s['tools'] = list(dict.fromkeys(re.findall(r'\]\(https://github\.com/([\w.-]+/[\w.-]+)', by)))
        s['demo'] = ''
        if (ROOT / 'demo' / (folder + '.html')).exists(): s['demo'] = folder + '.html'
        elif sid in SHOWCASE: s['demo'] = 'returns-bench.html#' + SHOWCASE[sid]
        skills.append(s)
    missing = {p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md')} - {s['dir'] for s in skills}
    if missing: sys.exit('These skills have no row in README.md, so they would be left off the website: ' + ', '.join(sorted(missing)))
    return skills


def tone(s, groups):
    """Book colour: 0 orange, 1 blue, 2 cream, 3 clear glass."""
    if s['cat'] == 'UI': return [0, 1, 2, 1][groups.index(s['kind']) % 4]
    return {'Design': 2, 'Dev': 1, 'Video': 0, 'Content': 3, 'Music': 1, 'Learning': 0}.get(s['cat'], 3)


def page(title, desc, body, up='', path=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{URL}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The AARVO.AI mascot waving, next to the words AARVO Skill Library">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#070d22">
<link rel="icon" href="{up}assets/icon.png" type="image/png">
<link rel="apple-touch-icon" href="{up}assets/icon.png">
<link rel="preload" href="{up}assets/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar blur"><div class="w top">
<a class="brand" href="{up}index.html">AARVO <span>Skill Library</span></a>
<nav class="links" aria-label="Main">
<a class="wide" href="{up}index.html#demos">Live demos</a>
<a class="wide" href="{up}index.html#how">How to use</a>
<a class="wide" href="{REPO}">GitHub</a>
<a class="btn" data-saved href="{up}index.html#saved"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h12v18l-6-5-6 5z"/></svg>Saved <span data-count></span></a>
</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="w">
<p><strong>{NAME}</strong>AARVO’s own skills are free to use under the MIT licence. Other people’s tools keep their own licences, shown on each skill.</p>
<a class="btn solid" href="{REPO}">View on GitHub</a>
</div></footer>
<script src="{up}assets/site.js" type="module"></script>
</body>
</html>
'''


def meta(s):
    return ' · '.join(x for x in (s['works'] and 'Works on: ' + s['works'].lower(), s['licence'] and s['licence'] + ' licence') if x) or 'Licence details in the guide'


def words(s):
    return esc(' '.join((s['id'], s['name'], s['line'], s['kind'], s['label'], s['works'])).lower())


def card(s, up=''):
    return f'''<article class="card glass" data-id="{s['id']}" data-cat="{s['cat']}" data-s="{words(s)}">
<p class="kind"><span class="id t{s['tone']}">{s['id']}</span>{esc(s['kind'])}</p>
<h3><a href="{up}skill/{s['slug']}.html">{esc(s['name'])}</a></h3>
<p>{esc(s['line'])}</p>
<p class="meta">{esc(meta(s))}</p>
<div class="acts"><a class="btn soft" href="{up}skill/{s['slug']}.html" aria-label="Details for {esc(s['name'])}">Details</a><button class="btn" type="button" data-save="{s['id']}" aria-pressed="false" aria-label="Save {esc(s['name'])}">Save</button></div>
</article>'''


def shelf(items, label):
    books = ''.join(f'''<a class="sp t{s['tone']}" tabindex="-1" href="skill/{s['slug']}.html" title="{esc(s['name'])}" data-s="{words(s)}" style="--h:{188 + (i * 37 + len(s['name']) * 11) % 5 * 12}px;--d:{min(i, 30) * 14}ms"><b>{esc(s['name'])}</b><i>{s['id'].split('-')[1]}</i></a>''' for i, s in enumerate(items))
    return f'<div class="shelf" aria-hidden="true">{books}</div>\n<div class="board"></div>'   # the same links are in the list below


def home(skills):
    ui = [s for s in skills if s['cat'] == 'UI']
    live = sum(bool(s['demo']) for s in ui)
    cats = list(dict.fromkeys((s['cat'], s['label']) for s in skills))
    link = lambda sid: f"skill/{sid.lower()}.html"
    chips = ''.join(f'<button class="chip" type="button" data-cat="{c}" aria-pressed="{str(c == "All").lower()}">{esc(n)}<span>{k}</span></button>'
                    for c, n, k in [('All', 'All', len(skills))] + [(c, n, sum(s['cat'] == c for s in skills)) for c, n in cats])
    folds = ''.join(f'<div class="fold"><button class="tab" type="button" style="left:{2 + i * 32.5}%;background:{bg};color:{fg}">{n}</button><div style="background:{bg};color:{fg}"><p>{t}</p><p>{d}</p></div></div>'
                    for i, (n, t, d, bg, fg) in enumerate([
                        ('Home', 'Everything in one place', 'The front folder is the page you are on.', 'linear-gradient(180deg,#5f7cf0,#3a53bd)', '#fff'),
                        ('Work', 'Three projects open', 'The others step back but stay in reach.', 'linear-gradient(180deg,#fff7ed,#f0d5bb)', '#0b1430'),
                        ('Notes', 'Ideas for later', 'Nothing reloads, so it feels quick.', 'linear-gradient(180deg,#ffb25c,#f58200)', '#0b1430')]))
    bubs = ''.join(f'<button class="bub" type="button" aria-pressed="{str(not i).lower()}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px">{n}</button>'
                   for i, (n, x, y, d) in enumerate([('Design', 84, 62, 112), ('Video', 12, 20, 84), ('Music', 192, 18, 88), ('Code', 14, 136, 90), ('Writing', 188, 132, 94)]))
    return page(f'{NAME}: skills for designing and building with AI',
                f'{len(skills)} skills for Claude, Codex and other AI tools. Search them, try the live demos and copy the prompts for free.', f'''<section class="home-top">
<div class="w hero">
<div class="intro">
<h1 class="sz1">{len(skills)} skills for designing and building with AI</h1>
<p class="lead">A skill is a short set of instructions your AI tool can follow. Pick one, copy its prompt and use it in your own project.</p>
<form class="find" role="search"><label class="vh" for="q1">Search skills</label><input id="q1" name="q" class="field" type="search" placeholder="Try scroll or video" autocomplete="off"><button class="btn solid">Search</button></form>
</div>
<div class="buddy">
<p class="say glass blur">Hi! Tap any book on my shelf.</p>
<div class="orb"><img src="assets/mascot-wave.webp" alt="The AARVO.AI mascot, a round cream furry character with an orange brain emblem, waving" width="960" height="960" fetchpriority="high"></div>
</div>
</div>
{shelf(ui, 'UI')}
{shelf([s for s in skills if s['cat'] != 'UI'], 'Tools')}
</section>

<section id="demos"><div class="w">
<div class="head"><h2 class="sz2">Try the UI skills before you use them</h2>
<p class="lead">{'All ' + str(live) if live == len(ui) else str(live)} UI skills have a live demo. Here are four to play with.</p></div>
<div class="demos">
<article class="demo d-sheet"><div class="stage"><div class="sheet blur"><button type="button" aria-expanded="false">Pull me up</button><div class="tiles"><i style="background:#ff8a00"></i><i style="background:#fff0e0"></i><i style="background:#1b2a6b"></i></div></div></div>
<div class="cap blur"><h3><a href="{link('UI-07')}">Drag to Expand &amp; Collapse</a></h3><p>Pull the panel up, or tap its handle.</p></div></article>
<article class="demo d-fold"><div class="stage">{folds}</div>
<div class="cap blur"><h3><a href="{link('UI-20')}">Folder Tabs</a></h3><p>Choose a tab to bring its folder forward.</p></div></article>
<article class="demo d-bub"><div class="stage"><div class="bubs">{bubs}</div></div>
<div class="cap blur"><h3><a href="{link('UI-21')}">Bubble Picker</a></h3><p>Tap your interests and watch the others make room.</p></div></article>
<article class="demo d-state"><div class="stage"><button class="btn state" type="button" aria-live="polite"><span>Save changes</span><span>Saving…</span><span>Saved</span></button></div>
<div class="cap blur"><h3><a href="{link('UI-04')}">Animated State Transition</a></h3><p>Press the button. It changes without jumping.</p></div></article>
</div>
<div class="mid"><a class="btn" id="all-demos" href="#list">See all {live} demos</a></div>
</div></section>

<section id="list"><div class="w">
<div class="row"><h2 class="sz2">Find a skill</h2><form role="search"><label class="vh" for="q2">Search the list</label><input id="q2" name="q" class="field" type="search" placeholder="Search by name or job" autocomplete="off"></form></div>
<div class="chips" role="group" aria-label="Filter by category">{chips}</div>
<p class="count" aria-live="polite">{len(skills)} skills</p>
<div class="cards">
{chr(10).join(card(s) for s in skills)}
</div>
<div class="none" hidden><p></p><button class="btn solid" type="button">Show all skills</button></div>
<div class="mid"><button class="btn" id="more" type="button" hidden>Show more</button></div>
</div></section>

<section id="how"><div class="w">
<div class="how-top"><h2 class="sz2">Use a skill in three steps</h2><div class="orb small"><img src="assets/mascot-cheer.webp" alt="The AARVO.AI mascot raising a paw" width="960" height="960" loading="lazy"></div></div>
<ol class="steps">
<li class="glass"><h3>Pick a skill</h3><p class="soft-t">Search for what you need, or try a demo first. Every skill has its own number, such as UI-07.</p></li>
<li class="glass"><h3>Copy the prompt</h3><p class="soft-t">Open its details and tap Copy prompt. There is nothing to install for the UI skills.</p></li>
<li class="glass"><h3>Paste it into your AI tool</h3><p class="soft-t">It works with Claude, Claude Code, Codex and Cursor. Add what you are making, and ask for changes until it fits.</p></li>
</ol>
</div></section>''')


def detail(s, skills):
    same = [x for x in skills if x['cat'] == s['cat'] and x['kind'] == s['kind']]
    i = same.index(s)
    near = (same[i + 1:] + same[:i])[:3]
    demo = ''
    if s['demo']:
        tip = ''
        if '#' not in s['demo']:
            m = re.search(r'class="lede"[^>]*>(.*?)</p>', (ROOT / 'demo' / s['demo']).read_text(), re.S)
            tip = html.unescape(re.sub(r'<[^>]+>', '', m[1])) if m else ''
            tip = re.sub(r'\s*Part of the \d+ motion essentials.*', '', re.sub(r'\s+', ' ', tip)).strip()
        demo = f'''<section class="live"><div class="w">
<div class="row"><h2>Live demo</h2><a class="btn" href="../demo/{s['demo']}">Open full screen</a></div>
<iframe name="embed {(s['demo'] + '#').split('#')[1]}" src="../demo/{s['demo'].split('#')[0]}" title="Live demo of {esc(s['name'])}" loading="lazy"></iframe>
{f'<p class="try">{esc(tip)}</p>' if tip else ''}
</div></section>'''
    when = f"<p>{esc(s['when'][0])}</p>" if len(s['when']) == 1 else '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in s['when']) + '</ul>' if s['when'] else ''
    tools = ''.join(f'<br><a href="https://github.com/{t}">Original tool: {esc(t)}</a>' for t in s['tools'])
    return page(f"{s['name']} · {NAME}", s['line'], f'''<section class="top-d"><div class="w">
<a class="back" href="../index.html#list"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>All skills</a>
<p class="kind"><span class="id t{s['tone']}">{s['id']}</span>{esc(s['kind'])}</p>
<h1 class="sz1">{esc(s['name'])}</h1>
<p class="e">{esc(s['line'])}</p>
</div></section>
{demo}
<section class="w det body-d">
<div class="col"><div>
<h2>Prompt to copy</h2>
<p class="prompt glass" id="prompt">{esc(s['prompt'])}</p>
<div class="acts"><button class="btn solid" type="button" data-copy="#prompt" aria-live="polite">Copy prompt</button><button class="btn" type="button" data-save="{s['id']}" aria-pressed="false" aria-label="Save {esc(s['name'])}">Save</button></div>
</div></div>
<div class="col">
{f'<div><h2>What it does</h2><p>{esc(s["what"])}</p></div>' if s['what'] else ''}
{f'<div><h2>When to use it</h2>{when}</div>' if when else ''}
<div><h2>Good to know</h2><p>{esc(meta(s))}</p><p><a href="{REPO}/blob/main/skills/{s['dir']}/SKILL.md">Read the full skill on GitHub</a>{tools}</p></div>
</div>
</section>
{f'<section class="w near"><h2>More in {esc(s["kind"])}</h2><div class="cards">{"".join(card(x, "../") for x in near)}</div></section>' if near else ''}''', '../', f"skill/{s['slug']}.html")


# Inside a skill's page the demo plays alone: no header or intro, and on the
# showcase page only that skill's section. The frame's name says which one
# (a #link would also scroll the page around it).
EMBED = """<script>{const [on,id]=window.name.split(' ');if(on==='embed'){const e=document.documentElement;e.classList.add('embed');e.dataset.theme='dark';if(id)document.write('<style>.embed :is(body>header,body>footer,main>section:not(#'+id+')){display:none!important}</style>')}}</script>
<style>.embed :is(.d-top,.d-intro,.d-foot,.demo-bar,nav.more,header>.no){display:none!important}.embed .d-stage{padding:0!important}.embed .d-stage.wrap{max-width:none}.embed .d-stage .frame{border-radius:0;border:0;min-height:100vh}</style>
</head>"""


def copy_demos(skills):
    shutil.copytree(ROOT / 'demo', OUT / 'demo', ignore=shutil.ignore_patterns('_template.html'))
    home_of = {s['demo']: s['slug'] for s in skills if s['demo'] and '#' not in s['demo']}
    for f in (OUT / 'demo').glob('*.html'):
        t = f.read_text()
        t = t.replace('</head>', EMBED, 1)
        if f.name in home_of:
            t = t.replace('<a href="./">← All demos</a>', f'<a href="../skill/{home_of[f.name]}.html">← Skill Library</a>')
        else:
            t = t.replace('<a href="./">← All demos</a>', '<a href="../index.html#demos">← Skill Library</a>')
        f.write_text(t)


def main():
    skills = read_skills()
    groups = list(dict.fromkeys(s['kind'] for s in skills if s['cat'] == 'UI'))
    for s in skills: s['tone'] = tone(s, groups)
    shutil.rmtree(OUT, ignore_errors=True)
    (OUT / 'skill').mkdir(parents=True)
    shutil.copytree(ROOT / 'site/assets', OUT / 'assets')
    copy_demos(skills)
    (OUT / 'index.html').write_text(home(skills))
    for s in skills: (OUT / 'skill' / (s['slug'] + '.html')).write_text(detail(s, skills))
    lost = page('Page not found · ' + NAME, 'This page has moved or never existed.', '<section class="top-d"><div class="w" style="padding-block:96px 120px"><h1 class="sz1">This page isn’t on the shelf</h1><p class="e">It may have moved. Every skill is on the home page.</p><p style="margin-top:28px"><a class="btn solid" href="./index.html">See all skills</a></p></div></section>')
    (OUT / '404.html').write_text(lost.replace('<head>', f'<head>\n<base href="{URL}">', 1).replace('href="#main"', f'href="{URL}404.html#main"'))
    urls = [''] + [f"skill/{s['slug']}.html" for s in skills]
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{URL}{u}</loc></url>' for u in urls) + '</urlset>\n')
    (OUT / '.nojekyll').touch()
    print(f'{len(skills)} skills, {sum(bool(s["demo"]) for s in skills)} with a live demo → {OUT}')
    return skills


if __name__ == '__main__':
    main()
