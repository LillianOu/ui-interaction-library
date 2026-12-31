---
name: design-22-emil-kowalski-skills
description: Use when building, reviewing or fixing motion and small interface details, such as whether something should animate, how fast, how a drag or sheet should feel, or why a screen feels off. Routes to Emil Kowalski's design skills (emilkowalski/skills).
---
# Design-22 — Emil Kowalski's design skills

**Category:** Tool Library · Design
**Powered by:** [emilkowalski/skills](https://github.com/emilkowalski/skills) (MIT: free to use, change and share, including commercially, as long as the licence notice is kept)
**Website:** https://aiforui.dev/skills

> This entry is a guide, not a copy. It explains when to use an external skill, how to install it and how to get good results. It contains none of the original's text; install the original to use it.

## What it does

A set of 17 skills that help an AI agent make better interface decisions, with a strong focus on motion. The main one, `emil-design-eng`, decides whether something should animate at all, then picks the timing, easing and exit and writes the code. The others cover reviewing motion you already have, coordinating several moving parts, gestures, mobile feel and testing a screen with awkward data.

## When to use

- Use when a menu, modal, button, card or toast works but doesn't feel right.
- Use when an app has too much animation, or animation that jumps, lags or ignores clicks.
- Use when building drawers, swipes, drag interactions or other touch gestures.
- Use before showing work, to test a screen with very long names, empty lists and huge numbers.
- Do not use to choose the overall visual direction. Use Design-03 Taste Pack or Design-23 Impeccable.
- Do not use for general motion theory. Use Design-17 motion-design-skill or UI-25 Easing & Timing.
- For one full check before shipping, use Design-13 Quality Pack, which includes `emil-design-eng` as its motion step.

## Routing

| Job | Call | Why |
| --- | --- | --- |
| Not sure where to start | `ask-emil` | Points you to the right skill or order of skills |
| Build or polish one piece of UI | `emil-design-eng` | Main skill: motion decisions and small details |
| Review, audit, trim or speed up existing motion | `improve-animations` | Modes: review, audit, find, remove, interrupt, performance |
| Several elements moving together | `choreograph` | Sets what leads, what follows and what stays still |
| Drag, swipe and sheets | `gestures` | Follows the finger and can be interrupted |
| Fluid, Apple-style interface feel | `apple-design` | Interface and motion principles applied to the web |
| Find the name of an effect | `animation-vocabulary` | Turns a vague description into the exact term |
| Study how good products solve a problem | `ui-research` | Ends in one recommendation with exact values |
| Compare several versions | `prototype` | Builds options with a switcher |
| Choose a component library | `pick-ui-library` | Picks from a curated list |
| Make a web app feel right on a phone | `mobile-native` | Taps, safe areas, viewport and input fixes |
| Test with worst-case data | `break-ui` | Shows what breaks and how to fix it |
| Stop content jumping while loading | `fix-layout-shift` | Finds and fixes the cause |
| Keep your design corrections | `learn-taste` | Saves them as rules in `DESIGN.md` |
| React Native and Expo motion | `animate-expo` | The same decisions for mobile apps |

It also includes `ask-sonner` (help with the Sonner toast library) and `write-swift` (Swift code).

## Install

```bash
npx skills@latest add emilkowalski/skills
```

Or, in Claude Code, as a plugin:

```text
/plugin marketplace add emilkowalski/skills
/plugin install emil@emilkowalski
```

Requirements: a coding agent that supports skills, and Node.js for the `npx` command. Plugin skills are called with `emil:` in front, for example `/emil:emil-design-eng`.

## How to ask

- "Use emil-design-eng to polish this dropdown."
- "Use improve-animations review on this page and tell me what to fix first."
- "Use break-ui on the product card with very long names and missing photos."

## Watch-outs

- `ask-emil`, `learn-taste`, `pick-ui-library` and `prototype` only run when you call them by name.
- Several older skills were merged in this version. `animate` is now part of `emil-design-eng`, and `review-animations` is now `improve-animations review`. If you installed an earlier version, update and remove the old copies.
- It overlaps with Impeccable's `animate` command. Use this one for motion decisions and Impeccable for the overall look, rather than running both on the same change.
- Check the result yourself with reduced motion turned on and on a real phone.

## Credit

Original work by Emil Kowalski, MIT. Checked on 2026-12-31 at commit `3ee2f06`.

## Copy-ready English prompt

```text
Use emil-design-eng on <component or page>. First decide what should and should not animate, then set the timing, easing and exit for each. Keep my existing look, support reduced motion, and finish with improve-animations review and a short list of what changed and why.
```
