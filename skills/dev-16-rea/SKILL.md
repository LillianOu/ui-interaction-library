---
name: dev-16-rea
description: Use when you want to know how a feature in an app, game or website really works, with evidence, and then build your own version of it. REA (Reverse Engineer Anything) routes to the open-source tool from morluto.
---
# Dev-16 — REA (Reverse Engineer Anything)

**Category:** Tool Library · Dev & Workflow
**Powered by:** [morluto/rea](https://github.com/morluto/rea) `reverse-engineer-anything` (MIT)

> This skill is a guide, not a copy. It explains when to use an external tool, how to install it and how to get good results. It contains none of the original's text; install the original to use it.

## What it does

REA lets an AI coding agent look inside finished software and explain how one feature works. The job runs in four steps:

1. **Spot** a feature you like in an app, game or website.
2. **Ask** the agent how it works.
3. **Check** the evidence it returns: the file, function or network request behind each claim, and what it could not see.
4. **Build** your own version in your own project, with your own code, design and assets.

## When to use

- Use on your own apps, open-source software, or software you have permission to examine.
- Use when watching a feature is not enough and you need the rule behind it, such as how a game speeds up or what happens after a button is pressed.
- Use when you have a finished build of your own app but have lost the source.
- Do not use it to copy someone's code or artwork, get around a licence, paywall, copy protection or login, or make game cheats. The project rules these out too.
- Do not use it on a project whose source code you already have. Ask the agent to read the code, or use Dev-15 graphify.

## Routing

| Job | Use | Why |
| --- | --- | --- |
| Explain how a feature in a finished app or site works | REA | Evidence from the shipped files or a recording |
| Rebuild an animation you can see | Design-20 reanimate | Made for motion, checked frame by frame |
| Borrow the look of a site | Design-04 Awesome DESIGN.md + design-md-chrome | Colours, type and spacing, not behaviour |
| Understand a project you have the source for | Dev-15 graphify | Maps the code directly |
| Find security problems in your own app | Dev-10 security-audit-skill | Made for verified security findings |
| Test the version you built | Dev-07 Playwright CLI | Runs the feature in a real browser |

## Install

Requirements: a coding agent such as Claude Code, and Node.js 22 (22.23.4 or later), 24 (24.22.1 or later) or 26.12.1 or later.

Run these from a folder you trust, not from inside the app you want to study. The first command only shows what would change:

```bash
npx rea-agents setup --dry-run
npx rea-agents setup
```

Setup shows its plan, asks before changing anything and backs up your agent's settings. Restart the agent afterwards. To remove REA later, run `npx rea-agents uninstall`.

What else you need depends on the target:

| Target | Extra tool |
| --- | --- |
| JavaScript and Electron apps, .NET files | None for reading the files |
| Compiled Mac, Windows or Linux programs | Hopper, Ghidra or IDA. Ghidra is free; Hopper has a limited free demo |
| Websites, Android apps and others | Check the project's [supported targets](https://github.com/morluto/rea/blob/main/docs/reference/supported-targets.md) |

To try it without connecting it to an agent, run one analysis on a folder of JavaScript:

```bash
npx -y rea-agents@latest analyze-javascript-application /path/to/app --detail complete --json > evidence.json
```

## How to ask

Name one target and one question. "How does this app work?" is too wide.

- "Use REA on my app build in this folder. What happens between pressing Scan and the refund being saved? Show the evidence for each step."
- "Use REA to find the rule that makes this open-source game speed up, then build my own small version with a speed slider."
- "List what you confirmed, what you are guessing and what you could not see."

## Watch-outs

- **Get it from the right place.** Only use the repo above, [rea.tools](https://rea.tools/) or the npm package `rea-agents`. A fake copy offering a Windows `.exe` has been [reported as malware](https://pasqualepillitteri.it/en/news/23845/rea-reverse-engineer-anything-github-true-false).
- **Check you are allowed.** Many software licences restrict reverse engineering, and the law differs by country. Get proper advice before using findings from someone else's product commercially.
- **It is not a safe box for unknown files.** Do not open suspicious software with it on your main computer.
- **Your AI provider sees the results.** The analysis runs on your computer, but the agent reads what it finds. Keep client, employer and customer data out.
- **It does not recover the original source.** From a compiled program you get an approximation, without the original names and comments.
- **"Not found" does not mean "not there".** Large apps can exceed its result limit. Ask for the complete result, or a narrower question.
- **It can fill up the conversation.** REA adds a large set of tools to the agent, so remove it when you are not using it.

## Credit

REA by morluto, MIT. Checked on 2027-01-02 at commit `ec47190`. Version 7.2.0 from npm was installed and run on a small two-file JavaScript sample, where it found the link between the files and the network request. Setup with an agent, websites, Android and compiled programs were not tested.

## Copy-ready English prompt

```text
Use REA (reverse-engineer-anything) on <app, file or site>. I own it or have permission to examine it. My question: how does <one feature> work? Trace it step by step and show the file, function or request behind each step. Separate what you confirmed from what you are guessing, and say what you could not see. Do not bypass any login, licence or protection. Then propose a version for my project, <project>, written from scratch with my own code, design and assets. Wait for my yes before you build it.
```
