---
name: design-23-impeccable
description: Use when a page or app looks generic or AI-made, or needs a scored design critique, a technical audit or a final polish. Routes to pbakaus's Impeccable, one skill with named design commands and a rule-based checker.
---
# Design-23 — Impeccable

**Category:** Tool Library · Design
**Powered by:** [pbakaus/impeccable](https://github.com/pbakaus/impeccable) (Apache-2.0: free to use, change and share, including commercially, as long as the licence and notices are kept)
**Website:** https://impeccable.style

> This entry is a guide, not a copy. It explains when to use an external skill, how to install it and how to get good results. It contains none of the original's text; install the original to use it.

## What it does

Impeccable gives an AI agent a design vocabulary. Instead of "make it pop", you name a move, such as `bolder`, `quieter` or `typeset`, and point it at one part of the page. `critique` scores the design and ranks what to fix, `audit` checks accessibility, performance and responsive behaviour, and a separate checker flags common signs of AI-made design without using an AI model.

## When to use

- Use when a page has the usual AI look: default fonts, purple gradients, cards inside cards.
- Use to improve one section of an existing page. This is where it is strongest.
- Use for a scored review before showing or shipping a design.
- Do not use for detailed motion decisions. Use Design-22 Emil Kowalski's design skills.
- Do not use to redesign a whole vibecoded screen from its own character. Use Design-14 unslop.
- For one full check before shipping, use Design-13 Quality Pack, which includes Impeccable as its fix-and-polish step.

## Routing

| Job | Call | Why |
| --- | --- | --- |
| Set up a project | `/impeccable init`, `document` | Records who the product is for (`PRODUCT.md`) and its look (`DESIGN.md`) |
| Plan before building | `/impeccable shape` | Works out the experience before code |
| Review the design | `/impeccable critique` | Scored review with ranked fixes |
| Check the technical side | `/impeccable audit` | Accessibility, performance and responsive findings, ranked by severity |
| Change the strength of a design | `/impeccable bolder`, `quieter`, `distill` | Turns it up, tones it down or strips it back |
| Fix one area | `/impeccable typeset`, `layout`, `colorize`, `animate`, `delight` | One focused move at a time |
| Go all out on effects | `/impeccable overdrive` | Shaders, spring physics and scroll-driven effects |
| Get ready to ship | `/impeccable polish`, `harden`, `clarify`, `adapt`, `optimize`, `onboard` | Final details, edge cases, wording, devices, speed, first use |
| Try versions in the browser | `/impeccable live`, `generate` | Pick an element and compare variants in place |
| Reuse repeated patterns | `/impeccable extract` | Moves them into your design system |

## Install

From your project's main folder:

```bash
npx impeccable install
```

Then reload your coding tool and run `/impeccable init`. On Codex, type `$impeccable` instead of `/impeccable`.

Requirements: Node.js 18.19 or later and a supported coding tool, such as Claude Code, Codex, Cursor or Gemini CLI. No account needed. It downloads its engine the first time it runs.

To run only the checker on a folder or web page:

```bash
npx impeccable detect src/
npx impeccable detect https://example.com
```

## How to ask

- "/impeccable critique the pricing cards"
- "/impeccable quieter the landing page"
- "/impeccable polish the settings screen"

Small targets work better than a whole page at once.

## Watch-outs

- The installer can add a hook that checks every interface file the agent edits. Hooks run without asking each time, so look at what was installed.
- It asks once about anonymous usage data. Turn it off with `npx impeccable telemetry off`.
- `live` works on a local copy of a site, not a published one.
- It overlaps with Design-03 Taste Pack on visual direction. Choose one of them to lead each project.
- A clean checker result means no known warning signs were found. It does not mean the design is good, so still look at it.

## Credit

Original work by Paul Bakaus, Apache-2.0. Checked on 2026-12-31 at commit `98b3a9d`.

## Copy-ready English prompt

```text
/impeccable critique <page or section>. Rank the problems, then fix the top three using the matching commands (for example typeset, layout or quieter), keeping my brand colours, copy and content. Finish with /impeccable audit on the same section and tell me what is still open.
```
