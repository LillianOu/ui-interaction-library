---
name: design-20-reanimate
description: Use when you want to rebuild an animation you saw (on a live site, in a screen recording, mp4, gif or Lottie file) in your own code and check the copy against the original frame by frame. Routes to NiazMorshed2007's reanimate skill for Claude Code.
---
# Design-20 — reanimate

**Category:** 工具庫 / Tool Library · 設計 / Design
**Powered by:** [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) (MIT: free to use, change and share, including commercially, as long as the licence notice is kept)
**Website:** https://reanimate.niazmorshed.dev

> This entry is a guide, not a copy. It explains when to use an external skill, how to install it and how to get good results. It contains none of the original's text; install the original to use it.

## What it does

reanimate studies an animation you point it at and rebuilds it in your project. It films the original in a headless browser, writes a timing table (what moves, when, how far, with which easing), builds the animation in whatever your project already uses (CSS, Framer Motion, GSAP, three.js), then films the copy the same way and compares the two. It repeats this, usually two to five rounds, until timing, easing and layout match, and lists anything it couldn't match in a report.

The source can be a live URL, a screen recording, an mp4, a gif or a Lottie file. It also handles canvas, WebGL and 3D scenes by recording the drawing calls.

## When to use

- Use when you saw a hero entrance, loader, hover card, marquee or other motion you like and want a measured starting point in your own code.
- Use to study how a polished animation is timed, then change it into your own (new colours, assets, your brand).
- Use to turn a motion reference video into working code for a portfolio piece or one of your apps.
- Do not use to animate a logo from a static image. Use Design-16 Pixel2Motion.
- Do not use to choose timing and easing from scratch. Use Design-17 motion-design-skill or UI-25 Easing & Timing.
- Do not use for scroll timelines written from a brief. Use Design-08 GSAP Skills.
- Do not use for videos and reels. Use the Video & Media tools.

## Routing

| Job | Call | Why |
| --- | --- | --- |
| Copy the motion only (default) | `/reanimate` with "clone this animation" | Matches trigger, order, timing and easing; leaves the look to you |
| Copy motion and look | `/reanimate` with "match it exactly" | Also matches fonts, sizes, colours and spacing |
| Copy and add your own changes | `/reanimate` with "clone X and add Y" | Keeps your additions separate from the cloned part |

## Install

```bash
npx skills add NiazMorshed2007/reanimate -g -a claude-code
```

Requirements: Claude Code, and [Bun](https://bun.sh) 1.1 or later on macOS or Linux (Windows is untested). The first run downloads ffmpeg and Playwright's Chromium, about 250 MB. No API keys. It has only been tested with Claude Code.

## How to ask

In Claude Code, say what to copy, where it is and where the code should go:

- "/reanimate the hero entrance on https://example.com, into components/Hero.tsx"
- "/reanimate this loader, 0:03 to 0:05 of ~/Downloads/loader.mov"
- "/reanimate the card hover in this gif, match it exactly"

For a video or gif, always give the time range you want.

## Watch-outs

- It runs in Claude Code on your own computer, which uses Terminal. It does not run from a normal Claude chat.
- Pages behind a login, YouTube and Loom can't be recorded directly; give it a screen recording instead.
- Each clone can take 30 to 90 minutes and many rounds, so it uses a lot of tokens. Start with a short, single animation.
- Its recordings and comparison sheets go in a `.reanimate/` folder in your project. Add it to `.gitignore` unless you want to keep them.
- It copies what you point it at. Fonts, images and code from another site still belong to their owners. Use it to study and as a starting point, and make the result your own before shipping it in client or paid work.

## Credit

reanimate by Niaz Morshed, MIT. Checked on 2026-12-06 at commit `3f7a55a`.

## Copy-ready English prompt

```text
/reanimate the <animation> on <URL or file, with time range for video>, into <file path>. Clone the motion only, using what this project already uses. Then <your changes: colours, assets, timing>.
```
