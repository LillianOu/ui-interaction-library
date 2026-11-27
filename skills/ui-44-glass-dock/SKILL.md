---
name: ui-44-glass-dock
description: Use when an app or site needs a compact icon-only launcher bar at the bottom of the screen, where the hovered icon grows, its neighbours grow a little with it, and its name appears above. Glass Dock (玻璃停靠欄) recipe with distance-based magnification, labels, touch and keyboard support and reduced-motion handling.
---
# UI-44 — 玻璃停靠欄 / Glass Dock

**Category:** 導覽與視圖 / Navigation & Views

## Effect

A frosted glass bar floats centred at the bottom of the screen and holds icons only. As the pointer moves along it, the icon under the pointer swells, the icons next to it swell a little less, and the rest stay small, so a smooth wave of size follows the pointer. A small label with the icon's name appears above the one you're on.

## When to use

Use for a short set (4–9) of top-level destinations or tools: a portfolio's main sections, an app launcher, a creative tool's tool bar, a dashboard's quick actions. Not as the only navigation when the icons are not instantly recognisable, for more than about nine items, or for actions whose meaning needs words up front. This skill is an interaction recipe, not an existing code component.

Timing follows UI-25 Easing & Timing; size changes use UI-26 Spring.

## Interaction contract

- Input: mouse — magnification follows the pointer's position along the dock; click opens. Touch — tap opens (label shows briefly first on a long press); dragging a finger along the dock magnifies like a mouse and releasing on an icon opens it. Keyboard — Tab into the dock, Left/Right move between icons, Home/End jump to the ends, Enter/Space opens; the focused icon magnifies and shows its label.
- States: rest (all icons base size), magnifying (sizes follow the pointer), focused (keyboard), active/current (a small dot under the current section), pressed (brief scale-down).
- Cancellation and edge cases: leaving the dock or `pointercancel` returns every icon to rest with the spring; the dock grows from the bottom so it never covers content above more than planned; the bar's own width animates with its icons so neighbours never overlap; labels near the screen edge shift to stay on screen.
- Accessibility: a `<nav aria-label>` with a list of links or buttons. Every icon has an accessible name (`aria-label` or visually hidden text) that matches its visible label. The label is shown on hover and on focus, and it is `aria-hidden` because the name is already on the control. Target size at least 44×44px at rest on touch screens. Current section uses `aria-current="page"`.
- Reduced motion: no magnification wave; the hovered or focused icon gets a highlight ring and its label, with no size change.

## Implementation notes

- On `pointermove` over the dock, for each icon take the distance `d` from the pointer to the icon's centre (along the dock's axis). Scale = `1 + (max − 1) × falloff(d)`, with `max` about 1.6–1.8 and `falloff` a cosine or Gaussian curve that reaches 0 at about 2.5 icon widths. Smooth each icon's scale toward its target with a spring in one `requestAnimationFrame` loop.
- Animate `width` of the icon slots only if the bar must grow (the macOS feel); otherwise scale with `transform` from `transform-origin: bottom center` and give the bar enough padding so scaled icons don't collide. Keep everything in one rAF loop; read layout once per frame.
- Measure icon centres once on enter and on resize, not every move, to avoid layout thrash.
- Glass bar: `backdrop-filter: blur(18px) saturate(170%)`, a white fill at 12–20%, a 1px light border, a soft drop shadow and a rounded radius of about 22–26px.
- Labels: a small dark pill above the icon (`translateY(-8px)` in, fade 150 ms). Delay about 80 ms on hover so a quick sweep across the dock does not flash every label.
- Avoid: magnifying more than ~1.8×, magnification that runs while the user scrolls the page on touch, hover-only labels, and text-free icons for unfamiliar actions.

## Acceptance criteria

1. The icon under the pointer reaches about 1.6–1.8× size, its neighbours scale less, and the wave follows the pointer smoothly.
2. Leaving the dock or cancelling the pointer returns all icons to rest with a spring.
3. Labels appear above the active icon on hover and on keyboard focus, and stay on screen at the edges.
4. Works with mouse, touch (tap, and drag along the dock) and keyboard (arrows, Home/End, Enter/Space).
5. Reduced-motion mode shows a highlight and label with no size change.
6. Only `transform`, `opacity`, colour and shadow animate in the default build; no layout thrash; smooth on a mid-range phone.
7. No console errors or leaks; listeners and animation frames are cleaned up.
8. Responsive at 375px, 768px and 1440px.

## Prompt terms

| English prompt line | 中文提示詞 |
| --- | --- |
| Add a Glass Dock: a frosted glass bar centred at the bottom with icons only; on hover the icon under the pointer grows, its neighbours grow a little with it, and its name shows above. | 加一個玻璃停靠欄（Glass Dock）：底部居中只放圖標，懸停時當前圖標放大、相鄰圖標跟隨，上方顯示名稱。 |

## Copy-ready English prompt

```text
Create a reusable Glass Dock. A nav with an aria-label holds 4 to 9 icon-only links, each with an accessible name, centred at the bottom of the screen in a frosted glass bar (backdrop-filter blur(18px) saturate(170%), white fill about 15%, 1px light border, soft shadow, radius 24px). On pointermove, scale each icon from transform-origin bottom centre by 1 + 0.7 x a cosine falloff of its distance from the pointer, reaching 0 at 2.5 icon widths; smooth the scales with a spring in a single requestAnimationFrame loop and measure icon centres only on enter and resize. A small dark label with the icon's name fades in above the active icon after 80ms, and stays on screen at the edges. On leave or pointercancel, everything springs back. Touch: tap opens, dragging along the dock magnifies. Keyboard: Left/Right/Home/End move focus, the focused icon magnifies and shows its label, Enter opens. The current page has aria-current and a dot under its icon. Under prefers-reduced-motion, no scaling: show a highlight ring and the label instead.
```
