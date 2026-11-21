---
name: design-19-compositor
description: Use when you need a free Photoshop-style image editor on a Mac (layers, masks, adjustments, retouching, PSD import), or want an AI agent to build or edit a layered image directly as a Compositor .comp project. Routes to robbietilton's Compositor app.
---
# Design-19 — Compositor

**Category:** 工具庫 / Tool Library · 設計 / Design
**Powered by:** [robbietilton/Compositor](https://github.com/robbietilton/Compositor) (MIT: free to use, change and share, including commercially, as long as the licence notice is kept)
**Website:** https://robbietilton.com/compositor

> This entry is a guide, not a copy. It explains when to use an external tool, how to install it and how to get good results. It contains none of the original's text.

## What it does

Compositor is a free, open-source image editor for Mac, built to feel like Photoshop for compositing and photo finishing. It is an app, not an AI skill. You get layers and folders with Photoshop's blend modes, layer and clipping masks, adjustment and filter layers, layer effects such as drop shadow and stroke, non-destructive transforms, selections including Select Subject, content-aware fill and healing, brushes, editable shapes and type, a Camera Raw–style panel, and Photoshop-style shortcuts. It opens JPEG, PNG, HEIC, WebP, SVG, PDF, camera RAW and 8-bit RGB PSD/PSB files, and exports PNG, JPEG, PDF and animated GIF.

What makes it useful with AI: a Compositor project (`.comp`) is just a folder of PNG layers plus a `manifest.json`. An AI agent that can write files on your Mac can build or edit the project, and the open canvas updates live as it does, leaving you ordinary layers to finish by hand.

## When to use

- Use as a free replacement for Photoshop for mockups, product photos, composites, thumbnails and social graphics (AARVO Shop, VinoIQ, YouTube covers).
- Use to open a client's PSD without a Photoshop subscription (8-bit RGB only).
- Use when you want Claude Code or Codex to lay out a layered image you can then retouch yourself.
- Do not use for vector logos or illustration. Use a vector tool, or Design-16 Pixel2Motion to vectorise a logo.
- Do not use for UI screens or prototypes. Use Figma, Design-01 Wireframer or Design-09 PencilPlaybook.
- Do not use for print work in CMYK; it does not support CMYK files.

## Routing

| Job | Use | Why |
| --- | --- | --- |
| Edit or composite an image yourself | The Compositor app | Photoshop-style tools and shortcuts |
| AI builds a layered image for you | An agent writing a `.comp` project, following Compositor's `docs/writing-comp-files.md` | The canvas updates live; you get real layers |
| Open a PSD | File → Open in Compositor | Keeps folders, masks, blend modes and simple text editable |
| Game textures | Export As → Channel Pack | Packs layers into a PNG's colour and alpha channels |

## Install

**Download:** get the latest release from [GitHub Releases](https://github.com/robbietilton/Compositor/releases/latest) or the website, and drag it into Applications.

**Homebrew (Terminal):**

```bash
brew install --cask robbietilton-compositor
```

Requirements: macOS 26 or later on an Apple silicon Mac. Windows and Linux are only available as unofficial ports by other people, listed in the repo's README; they are not covered by this guide.

## How to ask

For the AI workflow, open a saved project in Compositor first (for example `~/Desktop/demo.comp`), keep it open, then ask Claude Code or Codex on your Mac:

- "Read docs/writing-comp-files.md in github.com/robbietilton/Compositor, then build a product mockup for <product> in ~/Desktop/demo.comp. Work one or two layers at a time."
- "Add a soft drop-shadow layer and a warm gradient background to the open .comp project."

## Watch-outs

- Mac only, and only recent Macs: check your macOS version and chip before relying on it.
- The AI workflow needs an agent running on your own Mac (Claude Code, Codex, or Claude linked to your computer). A cloud-only chat cannot write to your Desktop.
- PSD import is 8-bit RGB. Complex vectors and vertical text become pixels; read the conversion report before saving over anything.
- English interface only.
- One person maintains it, so features move fast. Check the release notes when something looks different.

## Credit

Compositor by Wonder Assembly LLC (robbietilton), MIT. Checked on 2026-11-22 at commit `8654628`.

## Copy-ready English prompt

```text
Read docs/writing-comp-files.md in github.com/robbietilton/Compositor. Then build <image> in the open Compositor project at <path>.comp, <width>×<height> px, one or two layers at a time, with clear layer names so I can retouch it by hand.
```
