---
name: design-24-three-js
description: Use when a web page needs real 3D in the browser (a product you can turn, a 3D hero, particles, shader effects, a small 3D scene or game) and CSS transforms are not enough. Routes to mrdoob's three.js library and its documentation for AI agents.
---
# Design-24 — Three.js

**Category:** Tool Library · Design
**Powered by:** [mrdoob/three.js](https://github.com/mrdoob/three.js) (MIT)
**Website:** https://threejs.org

> This entry is a guide, not a copy. It explains when to use an external tool, how to install it and how to get good results. It contains none of the original's text.

## What it does

Three.js is the JavaScript library most 3D websites are built on. It draws 3D scenes inside a normal web page: you set up a scene, a camera, lights and objects, and it renders them with WebGL or WebGPU. It is a code library, not an AI skill, but it publishes documentation written for AI agents, so Claude Code, Codex or Cursor can look up the current version instead of guessing from memory.

## When to use

- Use for a product or logo people can turn and zoom, a 3D hero section, particle fields, or a shader background.
- Use to show a 3D model file (glTF or GLB) on a web page.
- Use for the optional 3D versions of UI-09, UI-10 and UI-12 in this library.
- Do not use for a card tilt, a flip or simple depth. UI-32 Tilt and CSS 3D transforms are lighter.
- Do not use for scroll timing on its own. Use Design-08 GSAP Skills, and pair the two when scrolling drives a 3D scene.
- Do not use to make an MP4. Use Video-02 HyperFrames Pack.

## Routing

| Job | Use | Why |
| --- | --- | --- |
| Look up how something works | [Docs for AI agents](https://threejs.org/docs/llms.txt) | Current guidance, so the agent does not mix old and new versions |
| Find a starting point | [Official examples](https://threejs.org/examples/) | Working scenes with source code, by topic |
| Let people turn and zoom | `OrbitControls` add-on | Ready-made mouse and touch control |
| Load a 3D model | `GLTFLoader` add-on | Reads glTF and GLB files |
| Arrange a scene by hand | [Three.js editor](https://threejs.org/editor/) | Runs in the browser, with no code |

## Install

```bash
npm install three
```

Requirements: a web project and a browser with WebGL 2. No account or key is needed.

## How to ask

- "Use Three.js to build a hero where the AARVO.AI logo turns slowly and follows the pointer a little."
- "Use Three.js to show this GLB file on a product page, with drag to rotate and a still image as the fallback."

## Watch-outs

- Ask the agent to read the AI docs first and to state the version it is using. Three.js changes often, and older tutorials may not run on the current release.
- 3D is heavy on phones. Ask for a limit on pixel ratio, compressed models and textures, and a pause when the scene is off screen.
- Provide a still version for people who prefer reduced motion, and a fallback image when WebGL is missing.
- A 3D canvas is invisible to screen readers and keyboards. Keep headings, text and buttons as normal HTML on top.
- Free the scene's memory when a component unmounts, or the page slows down over time.
- Models, textures and fonts from other people, including those in the examples, have their own licences. Check before publishing.

## Credit

Three.js by mrdoob and the three.js authors, MIT. Checked on 2027-01-02 at commit `268da9e`. Version 0.188.0 was installed from npm and rendered a lit, animated 3D scene in Chromium without errors; `npm audit` reported no known vulnerabilities.

## Copy-ready English prompt

```text
Read https://threejs.org/docs/llms.txt first and tell me which three.js version you will use. Then build <scene> for <page> with three.js. Keep all text and buttons as HTML over the canvas. Cap the pixel ratio, pause when off screen, support touch, show a still version for prefers-reduced-motion and a fallback image without WebGL. Clean up the scene on unmount. Test at 375px and desktop, and report the frame rate.
```
