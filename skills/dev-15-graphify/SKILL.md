---
name: dev-15-graphify
description: Use when an AI agent needs to understand a large project folder (code, docs, PDFs, images, video) without reading every file, by turning it into a knowledge graph it can query. graphify routes to the open-source graphify tool from Graphify Labs.
---
# Dev-15 — graphify

**Category:** 工具庫 / Tool Library · 開發與工作流 / Dev & Workflow
**Powered by:** [safishamsi/graphify](https://github.com/safishamsi/graphify) graphify (Apache-2.0, with an MIT licence file too)

> This skill is a guide, not a copy. It explains when to use an external tool, how to install it and how to get good results. It contains none of the original's text.

## What it does

graphify reads a whole folder and builds a map of it: the important things in it (functions, files, ideas, people, products) and how they connect. Code is parsed on your own computer. Docs, PDFs and images are read by your AI assistant, and video and audio are transcribed on your computer. The result lands in a `graphify-out/` folder:

- `graph.html`: an interactive map you can click, search and filter.
- `GRAPH_REPORT.md`: a short summary of the main parts, surprising links and good questions to ask.
- `graph.json`: the saved graph, so later sessions can ask questions without rereading every file.

After that, the agent answers questions with a small, targeted look-up (`graphify query`, `graphify path`, `graphify explain`) instead of opening file after file. That is where the token savings come from.

## When to use

- Use on a big codebase you need to understand, explain or hand over, such as an app with many files.
- Use on a large, mixed folder (code plus specs, PDFs, screenshots, demo videos) that you want to ask questions about.
- Use when several sessions or agents keep rereading the same big project.
- Do not use on a handful of short notes or one profile file. The graph and its report can be as long as the notes themselves, and building it costs tokens for docs. A short index file that says what is where saves more.
- Do not feed it private client, employer or account data unless you are fine with the docs being read by your AI provider.

## Routing

| Job | Use | Why |
| --- | --- | --- |
| Map a large project and query it | graphify (`/graphify .`) | Targeted look-ups instead of reading everything |
| Find refactoring opportunities in code | Dev-03 Codebase Architecture | Built for clean-up reports |
| Security check before launch or sale | Dev-10 security-audit-skill | Verified security findings |
| Small set of personal notes | A short index file | Cheaper than a graph |

## Install

Requirements: Python 3.11 or newer, and `uv` (recommended) or `pipx`.

```bash
uv tool install graphifyy      # the install name has two y's; the command is still graphify
graphify install               # registers the /graphify skill with Claude Code
```

Then, inside Claude Code, in the project folder:

```text
/graphify .
```

Optional, so the assistant checks the graph before searching files: `graphify claude install` (writes a short section into the project's CLAUDE.md).

In the Claude app (no Terminal): attach the folder or a zip and ask Claude to install graphify in its workspace and run it. You get `graph.html` and `GRAPH_REPORT.md` back.

## How to ask

- "Run graphify on this project and send me the graph page and the report."
- "Use the graphify graph to explain how returns move from scan to refund, and name the files involved."
- "Update the graph with only the files that changed (`--update`)."

## Watch-outs

- Docs, PDFs and images are sent to your AI assistant (or a provider you configure) for reading. Code files stay local.
- Links it marks as INFERRED or AMBIGUOUS are guesses; check them before relying on them.
- graphify also offers an optional cloud service and hosted MCP endpoint. They are separate from the open-source tool; you don't need them.
- The PyPI package is `graphifyy` (two y's). A package spelled `graphify` is not the same tool.

## Credit

graphify by Safi Shamsi / Graphify Labs, Apache-2.0 and MIT. Checked on 2026-11-28 at commit `0f22ae7`.

## Copy-ready English prompt

```text
Install graphify (uv tool install graphifyy, then graphify install) and run /graphify on <folder>. Send me graph.html and GRAPH_REPORT.md. Then answer my questions with graphify query, path or explain instead of reading whole files, name the files each answer comes from, and flag any link marked INFERRED or AMBIGUOUS.
```
