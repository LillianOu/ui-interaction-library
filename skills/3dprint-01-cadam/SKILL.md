---
name: 3dprint-01-cadam
description: Use when you want to turn a text description, sketch or photo into a 3D model you can resize with sliders and export as an STL for 3D printing, without learning CAD first. Routes to Adam-CAD's CADAM web app.
---
# 3DPrint-01 — CADAM

**Category:** 工具庫 / Tool Library · 3D 列印 / 3D Printing
**Powered by:** [Adam-CAD/CADAM](https://github.com/Adam-CAD/CADAM) (GPL-3.0: free to use and change; if you distribute a changed version of the app, it must stay under GPL-3.0)
**Use it online:** https://adam.new/cadam

> This entry is a guide, not a copy. It explains when to use an external tool, how to reach it and how to get good results. It contains none of the original's text.

## What it does

CADAM is an open-source web app, not an AI skill. You describe an object in plain English, or add a reference image, and it writes the 3D model for you as OpenSCAD code. It then pulls out the important measurements as sliders, so you can change a width or a wall thickness without asking the AI again. When the model looks right, you download it and take it to your printer's slicer.

## When to use

- Use for practical objects with real measurements: hooks, stands, boxes, brackets, knobs, name tags, planters, simple jewellery and packaging prototypes.
- Use while learning: change one slider at a time and see what it does to the shape.
- Use when you want a file you can edit later. The `.scad` export keeps the measurements adjustable.
- Do not use for prints that carry weight, touch food, hold mains electricity or keep someone safe, unless someone qualified checks the design.
- Do not use for flat logos or illustration. Design-16 Pixel2Motion turns a raster logo into an SVG.

## Routing

| Job | Use | Why |
| --- | --- | --- |
| A part with exact sizes | Parametric mode (the default) | Gives you sliders and clean geometry; exports STL, SCAD and DXF |
| A character or organic shape | Creative mode (the Mesh button) | Makes a sculpted mesh instead of measured parts; exports include STL and OBJ |
| Change a model you already have | Attach an `.stl` in parametric mode | It can be used as the starting point |
| Print it | Export `.stl` | The usual file for slicers |
| Edit it later | Export `.scad` | Opens in the free OpenSCAD app with its measurements intact |
| Laser or vinyl cutting | Export `.dxf` | A flat 2D outline, not for 3D printing |

## Install

**Nothing to install:** open https://adam.new/cadam in a browser and sign up. The hosted app runs on credits, with a free plan and paid plans; check the current limits at https://adam.new/pricing.

**Run your own copy (developers only):** follow the Quick Start in the [CADAM README](https://github.com/Adam-CAD/CADAM#-quick-start). It needs Node.js 20.19+ or 22.12+, the Supabase CLI, and your own paid AI API keys. Start with the hosted app unless you want to change the code.

## How to ask

Give the object, its size in millimetres, the wall thickness, and what it has to fit:

- "A phone stand 80 mm wide with a 12 mm slot, tilted back 65 degrees, 4 mm walls, and a hole at the back for a charging cable."
- "A wall hook 60 mm tall and 5 mm thick with two 4 mm screw holes. It should print flat on its back without supports."
- "A round name tag 40 mm across and 3 mm thick, with LILY in raised letters and a 5 mm hole for a key ring."

## From model to print

1. Check the shape from every side in the preview, then adjust the sliders.
2. Export the `.stl`.
3. Open it in your slicer, the program that turns a model into printer instructions. Use the one your printer's maker recommends and pick your exact printer and filament.
4. Check the size. STL files do not store units, and slicers normally read them as millimetres.
5. Lay the largest flat side on the bed and turn on supports if parts hang in the air.
6. Look through the layer preview for gaps or floating pieces, then print.

## Watch-outs

- A good-looking preview is not proof that it prints. Always check the slicer's layer preview.
- Walls under about 1.2 mm are often fragile on a standard 0.4 mm nozzle.
- Parts that fit together need a gap. Start around 0.2 to 0.3 mm per side and print a small test piece first.
- Measure real objects with calipers. The AI cannot read an exact size from a photo.
- For a large print, make a small test of the tricky area before spending hours and filament.
- The hosted app stores your models on its servers, so do not upload confidential designs. Its terms say you keep the rights to what you make; read the current terms before selling prints.
- Do not sell prints of characters, logos or designs that belong to someone else.

## Credit

CADAM by Adam (Adam-CAD), GPL-3.0. Checked on 2026-12-23 at commit `b85f10f`, from its README and source code; no test print was made.

## Copy-ready English prompt

```text
Make a <object> for 3D printing. Overall size <width> × <depth> × <height> mm, walls <thickness> mm. It must fit <item and its measured size> with <0.3> mm clearance per side. Include <holes, slots, text>. Give it a flat base, avoid overhangs steeper than 45 degrees so it prints without supports, and make the main measurements adjustable.
```
