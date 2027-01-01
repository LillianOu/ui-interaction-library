// AARVO Skill Library website. Plain JavaScript: every page also works without it.
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- saved skills (kept in this browser only) ---------- */
const KEY = 'aarvo-skills-saved';
let saved = [], onSaved = () => {};   // the home page's list redraws itself through onSaved
const load = () => { try { const v = JSON.parse(localStorage.getItem(KEY) || '[]'); saved = Array.isArray(v) ? v : []; } catch { saved = []; } };
const paintSaved = () => {
  $$('[data-count]').forEach((e) => { e.textContent = saved.length || ''; });
  $$('[data-save]').forEach((b) => {
    const on = saved.includes(b.dataset.save);
    b.textContent = on ? 'Saved' : 'Save';
    b.classList.toggle('on', on);
    b.setAttribute('aria-pressed', on);
  });
  onSaved();
};
load(); paintSaved();
document.addEventListener('click', (e) => {
  const b = e.target.closest('[data-save]');
  if (!b) return;
  const id = b.dataset.save;
  load();
  saved = saved.includes(id) ? saved.filter((x) => x !== id) : [...saved, id];
  try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch {}
  const gone = b.closest('.card');
  paintSaved();
  if (gone?.hidden) ($('.card:not([hidden]) [data-save]') || $('.none .btn')).focus({ preventScroll: true });
});
addEventListener('storage', () => { load(); paintSaved(); });
addEventListener('pageshow', () => { load(); paintSaved(); });

/* ---------- copy the prompt ---------- */
$$('[data-copy]').forEach((b) => {
  let t;
  b.addEventListener('click', async () => {
    const box = $(b.dataset.copy);
    try { await navigator.clipboard.writeText(box.textContent); b.textContent = 'Copied'; }
    catch {
      const r = document.createRange(); r.selectNodeContents(box);
      const s = getSelection(); s.removeAllRanges(); s.addRange(r);
      b.textContent = 'Selected, now copy it';
    }
    clearTimeout(t); t = setTimeout(() => { b.textContent = 'Copy prompt'; }, 2200);
  });
});

/* ---------- search, filters and the shelf ---------- */
const list = $('#list');
if (list) {
  const STEP = 12, cards = $$('.card', list), spines = $$('.sp'), fields = $$('input[type=search]');
  const u = new URLSearchParams(location.search);
  let q = u.get('q') || '', cat = u.get('cat') || 'All', only = location.hash === '#saved', n = Number(u.get('n')) || STEP;
  if (!$$('.chip').some((c) => c.dataset.cat === cat)) cat = 'All';
  const hit = (e) => q.toLowerCase().split(/\s+/).filter(Boolean).every((w) => e.dataset.s.includes(w));

  const draw = () => {
    q = q.trimStart();
    const typed = q.trim();
    const pool = cards.filter((c) => (!only || saved.includes(c.dataset.id)) && hit(c));
    const found = pool.filter((c) => cat === 'All' || c.dataset.cat === cat);
    const show = new Set(found.slice(0, n));
    cards.forEach((c) => { c.hidden = !show.has(c); });
    spines.forEach((s) => { const h = hit(s); s.classList.toggle('off', !h); s.classList.toggle('up', !!typed && h); });
    fields.forEach((f) => { if (f.value !== q) f.value = q; });
    $$('.chip', list).forEach((c) => c.setAttribute('aria-pressed', !only && c.dataset.cat === cat));
    $('.find .btn').textContent = typed ? 'Show ' + pool.length : 'Search';
    const k = found.length;
    $('.count').textContent = k ? `${k} skill${k === 1 ? '' : 's'}${only ? ' saved' : ''}${typed ? ` for “${typed}”` : ''}` : '';
    $('.none').hidden = !!k;
    $('.none p').textContent = only && !typed ? 'You haven’t saved any skills yet. Tap Save on a skill to keep it here.' : 'No skill matches that search. Try a shorter word, such as scroll or video.';
    $('#more').hidden = k <= n;
    $('#more').textContent = 'Show ' + Math.min(k - n, STEP) + ' more';
    // remember the view, so Back returns to the same place and a search can be shared
    const p = new URLSearchParams();
    if (typed) p.set('q', typed);
    if (cat !== 'All') p.set('cat', cat);
    if (n > STEP) p.set('n', n);
    const s = p.toString();
    try { history.replaceState(history.state, '', location.pathname + (s ? '?' + s : '') + (only ? '#saved' : location.hash === '#saved' ? '' : location.hash)); } catch {}
  };
  const set = (f) => { f(); draw(); };
  const toList = () => list.scrollIntoView({ behavior: calm ? 'auto' : 'smooth' });

  fields.forEach((f) => f.addEventListener('input', () => set(() => { q = f.value; n = STEP; })));
  $$('form', document).forEach((f) => f.addEventListener('submit', (e) => { e.preventDefault(); document.activeElement.blur(); toList(); }));
  $$('.chip', list).forEach((c) => c.addEventListener('click', () => set(() => { cat = c.dataset.cat; only = false; n = STEP; })));
  $('#more').addEventListener('click', () => { const next = cards.filter((c) => !c.hidden).length; set(() => { n += STEP; }); const c = cards.filter((x) => !x.hidden)[next]; if (c) $('h3 a', c).focus({ preventScroll: true }); });
  $('.none .btn').addEventListener('click', () => set(() => { q = ''; cat = 'All'; only = false; n = STEP; }));
  $('#all-demos').addEventListener('click', (e) => { e.preventDefault(); set(() => { q = ''; cat = 'UI'; only = false; n = STEP; }); toList(); });
  $('[data-saved]').addEventListener('click', (e) => { e.preventDefault(); set(() => { q = ''; cat = 'All'; only = true; n = STEP; }); toList(); });
  onSaved = () => { if (only) draw(); };
  draw();
  if (only) list.scrollIntoView();
}

/* "All skills" returns to the same search and scroll position when you came from the home page */
$('.back')?.addEventListener('click', (e) => {
  if (e.metaKey || e.ctrlKey || e.shiftKey) return;
  try {
    const from = new URL(document.referrer), home = new URL(e.currentTarget.href);
    if (from.origin === home.origin && from.pathname.replace(/index\.html$/, '') === home.pathname.replace(/index\.html$/, '')) { e.preventDefault(); history.back(); }
  } catch {}
});

/* ---------- the four demos on the home page ---------- */
const sheet = $('.sheet');
if (sheet) {
  const LOW = 120, btn = $('button', sheet);
  let y = LOW, g = null, skip = false;
  const put = (v, drag) => {
    y = v; sheet.style.transform = `translateY(${v}px)`; sheet.classList.toggle('drag', !!drag);
    if (!drag) { btn.textContent = v < 60 ? 'Push me down' : 'Pull me up'; btn.setAttribute('aria-expanded', v < 60); }
  };
  sheet.addEventListener('pointerdown', (e) => { if (g || e.button) return; g = { id: e.pointerId, y0: e.clientY, s: y, t: Date.now(), m: false }; });
  sheet.addEventListener('pointermove', (e) => {
    if (!g || e.pointerId !== g.id) return;
    const d = e.clientY - g.y0;
    if (!g.m) { if (Math.abs(d) < 4) return; g.m = true; try { sheet.setPointerCapture(e.pointerId); } catch {} }
    let v = g.s + d;
    if (v < 0) v /= 4;
    if (v > LOW) v = LOW + (v - LOW) / 4;
    put(v, true);
  });
  const end = (e) => {
    if (!g || e.pointerId !== g.id) return;
    const o = g, d = e.clientY - o.y0, v = d / Math.max(1, Date.now() - o.t);
    g = null;
    if (!o.m) return;
    skip = true; setTimeout(() => { skip = false; }, 60);
    put((e.type === 'pointercancel' ? o.s < 60 : Math.abs(v) > 0.3 ? v < 0 : o.s + d < 60) ? 0 : LOW);
  };
  ['pointerup', 'pointercancel'].forEach((t) => sheet.addEventListener(t, end));
  btn.addEventListener('click', () => { if (!skip) put(y < 60 ? LOW : 0); });

  const folds = $$('.fold');
  const front = (a) => folds.forEach((f, i) => {
    const k = (i - a + folds.length) % folds.length;
    f.style.zIndex = folds.length - k;
    f.style.transform = `translate(-50%,${14 - k * 7}px) scale(${1 - k * 0.035})`;
    $('.tab', f).setAttribute('aria-pressed', !k);
  });
  folds.forEach((f, i) => $('.tab', f).addEventListener('click', () => front(i)));
  front(0);

  const bubs = $$('.bub').map((e) => ({ e, x: e.offsetLeft + e.offsetWidth / 2, y: e.offsetTop + e.offsetHeight / 2 }));
  const swell = () => bubs.forEach((b) => {
    let px = 0, py = 0;
    bubs.forEach((o) => {
      if (o === b || o.e.getAttribute("aria-pressed") !== "true") return;
      const dx = b.x - o.x, dy = b.y - o.y, r = Math.hypot(dx, dy) || 1;
      px += dx / r * 7; py += dy / r * 7;
    });
    b.e.style.transform = `translate(${px.toFixed(1)}px,${py.toFixed(1)}px) scale(${b.e.getAttribute("aria-pressed") === "true" ? 1.14 : 1})`;
  });
  bubs.forEach((b) => b.e.addEventListener('click', () => { b.e.setAttribute('aria-pressed', b.e.getAttribute('aria-pressed') !== 'true'); swell(); }));
  swell();

  const st = $('.state'), words = $$('span', st);
  let run = 0;
  const step = (v) => { run = v; words.forEach((w, i) => { w.style.opacity = +(i === v); w.style.transform = `translateY(${(i - v) * 16}px)`; w.setAttribute('aria-hidden', i !== v); }); };
  st.addEventListener('click', () => { if (run === 1) return; if (run === 2) return step(0); step(1); setTimeout(() => step(2), 1100); });
  step(0);
}
