---
name: ui-43-liquid-glass
description: Use when a sidebar menu, tab bar or segmented control should mark the selected item with a see-through glass capsule that stretches like a water drop as it slides to the new item, then springs back. Liquid Glass (液態玻璃) recipe with a two-edge stretch, glass layers, keyboard support and reduced-motion handling.
---
# UI-43 — 液態玻璃 / Liquid Glass

**Category:** 導覽與視圖 / Navigation & Views

## Effect

The selected item in a menu sits on a translucent glass capsule. When you pick another item, the capsule does not just slide: its leading edge races ahead, the capsule stretches thin like a drop of water being pulled, then the trailing edge catches up and the capsule bounces into its new place. Behind the glass the background stays visible, blurred and slightly brighter.

## When to use

Use for a sidebar nav, a bottom tab bar or a segmented control (2–8 items) on a colourful or photographic background, where you want the selection to feel physical and premium. Not for long lists that scroll, plain white pages (the glass has nothing to show), or menus people use hundreds of times a day where speed matters more than delight. This skill is an interaction recipe, not an existing code component.

Timing follows UI-25 Easing & Timing; the settle uses UI-26 Spring.

## Interaction contract

- Input: click or tap an item; keyboard Tab into the menu, arrow keys move between items (Up/Down in a vertical menu, Left/Right in a horizontal one), Home/End jump to the ends, Enter or Space selects. Touch: tap only; no hover state required.
- States: resting under the selected item, stretching (both edges moving at different speeds), settling (small overshoot), hover preview (optional faint glass under the hovered item on pointer devices).
- Cancellation and edge cases: a new selection mid-animation starts from the capsule's current position, never jumps back; resize and font loading re-measure the target; items of different widths or heights are handled by animating each edge separately; the first paint places the capsule without animating.
- Accessibility: it is navigation, so items are links or buttons with `aria-current="page"` (or a `role="tablist"` with `aria-selected` when it switches panels). The capsule is decoration with `aria-hidden="true"`. Selected text keeps at least 4.5:1 contrast against the capsule over the busiest part of the background; add a solid tint under the blur if needed.
- Reduced motion: the capsule moves straight to the new item with a short fade (or no transition), no stretch and no bounce.

## Implementation notes

- One absolutely positioned capsule inside the menu. Track two numbers, the start edge and the end edge (top/bottom for vertical, left/right for horizontal), and draw the capsule from them with `transform` (translate + scale on an inner element) or with `inset` on a layer that does not affect layout.
- The stretch: the edge in the direction of travel moves first with a fast ease-out (about 220 ms); the trailing edge follows with a spring (stiffness ~260, damping ~22, about 420 ms). While the gap is largest, squash the cross axis slightly (`scale` 0.92) so the capsule looks pulled thin, then let it return to 1 with the spring.
- Run it with the Web Animations API or a small `requestAnimationFrame` spring so a new selection can start from the live values; cancel the old frame loop first.
- Glass layers: `backdrop-filter: blur(14px) saturate(160%)` (with `-webkit-` prefix), a white fill at 10–18% opacity, a 1px inner highlight (`inset 0 1px 0 rgba(255,255,255,.55)`), a faint bottom inner shadow and a soft outer shadow. A light diagonal gradient on `::before` gives the specular shine.
- Optional refraction: an SVG `feDisplacementMap` filter used as `backdrop-filter: url(#lens)` bends the background at the capsule's edges in Chromium; keep the plain blur as the fallback everywhere else.
- Avoid: animating `width`/`height`/`top` on elements in the layout flow, a stretch longer than about 1.6× the item size (it reads as a glitch), glass on glass on glass, and blur radius above ~20px on mobile.

## Acceptance criteria

1. Selecting an item moves the capsule with a visible stretch (leading edge first) and a small spring settle, in about 400–500 ms.
2. Interrupting mid-move continues from the current shape; nothing snaps.
3. Works with mouse, touch and keyboard (arrows, Home/End, Enter/Space), and `aria-current` or `aria-selected` follows the selection.
4. Text on the capsule stays readable over every part of the background.
5. Reduced-motion mode moves the capsule without stretch or bounce.
6. Only `transform`, `opacity`, colour and shadow animate; no layout thrash; smooth on a mid-range phone.
7. No console errors or leaks; animation frames and resize observers are cleaned up.
8. Responsive at 375px, 768px and 1440px (a vertical sidebar may become a horizontal tab bar on phones).

## Prompt terms

| English prompt line | 中文提示詞 |
| --- | --- |
| Give the menu a Liquid Glass selection: the selected item sits on a translucent glass capsule that stretches like a water drop when it moves to the new item, then springs back. | 菜單選中項用半透明玻璃膠囊做底（液態玻璃 Liquid Glass），切換時像水滴一樣拉長流過去再回彈。 |

## Copy-ready English prompt

```text
Create a reusable Liquid Glass selection indicator for a menu. One absolutely positioned glass capsule (aria-hidden) sits behind the selected item: backdrop-filter blur(14px) saturate(160%), white fill at about 14% opacity, a 1px inner top highlight, a soft outer shadow and a diagonal specular sheen. Track the capsule's start and end edges separately. When the selection changes, move the leading edge first with a fast ease-out (about 220ms) and let the trailing edge follow with a spring (stiffness 260, damping 22), squashing the cross axis to about 0.92 while stretched, so the capsule pulls thin like a water drop and bounces into place. A new selection mid-move starts from the live values. Items are links with aria-current="page"; arrow keys, Home and End move focus and Enter or Space selects. Re-measure on resize. Under prefers-reduced-motion, move the capsule directly with no stretch or bounce. Keep selected text at 4.5:1 contrast over the background.
```
