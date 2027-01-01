# Adding a skill

1. Pick the category it fits and take that category's next number (see "Next numbers" in the README). Each category numbers from 01: UI-, Design-, Dev-, Video-, Content-, Music-, Learning-.
2. Copy `templates/SKILL-TEMPLATE.md` to `skills/<category>-<NN>-<kebab-case-name>/SKILL.md`, for example `skills/ui-41-glass-card/SKILL.md`.
3. Set `name` in the frontmatter to exactly the folder name, for example `ui-14-cursor-driven-hero`.
4. Write `description` as one sentence that starts with "Use when…", so AI tools know when to pick the skill.
5. Give the title the ID and the name: `# UI-14 — Cursor-driven Animated Hero`. Write everything in English.
6. Choose one category (below), write it on the `**Category:**` line, and fill in every section of the template.
7. UI Library skills only — build a demo: copy `demo/_template.html` to `demo/<category>-<NN>-<name>.html` (same name as the skill folder), build the interaction in it using the tokens in `demo/assets/demo.css`, fix the prev/next links of its neighbours, and add a card for it in `demo/index.html`. Check it at 375px and with reduced motion.
8. Add a row to the matching category table in `README.md`, update "Next numbers", and add a line to `CHANGELOG.md`, all in the same change.

9. UI Library skills only — add a one-line explainer for the website in `site/explainers.json`: one plain sentence on what people see. Without it the website uses the first sentence of **Effect**. Everything else on the website comes from the README row and the `SKILL.md`, so a new skill appears there by itself.
10. Do not add "inspired by" credits to people unless Lilian confirms the original creator.

Keep commits small and descriptive. Do not add private client, employer, health, account or analytics data.

## Categories

Skills sit inside the Skill Library's sections (UI Library, Tool Library, Learning Library). Pick the one category that fits best; IDs never change when a skill is filed.

| Shelf | Category | Use for |
| --- | --- | --- |
| Layout | Navigation & Views | Moving between views and pages: expanding cards, sheets, tabs, menus, carousels |
| Layout | Grids & Panels | Arranging and rearranging content: reorderable lists, reflowing grids, columns, rails, resizable splits |
| Components | Inputs & Controls | Entering or choosing a value: fields, pickers, sliders, steppers, swipes |
| Components | Feedback & Loading | Confirming actions and showing loading, success, error or progress |
| Motion | Motion Foundations | The rules behind all motion: easing, duration, spring physics, stagger |
| Motion | Scroll | Effects driven by scrolling: pinned stories, parallax, reveals, scroll-scrubbed transitions |
| Motion | Cursor & Hover | Effects that follow or react to the pointer: glows, tilts, magnetic pulls, lifts, cursor-driven heroes |
| Motion | Text & Type | Headlines and numbers that move: knockout and inline-image type, scramble, typewriter, count up |
| Motion | Ambient & Attention | Self-running motion that sets a mood or points at one thing: floating scenes, border beams, marquees |
| Tool Library | Design | Design tools, one job each, listed in workflow order |
| Tool Library | Dev & Workflow | Tools for planning, coding, testing, browsing and marketing |
| Tool Library | Video & Media | Tools that make videos, reels and media |
| Tool Library | Content & Social | Tools that plan and write posts for social platforms: hooks, scripts, captions, replies, DMs |
| Tool Library | Music | Tools that write songs for AI music tools: lyrics, style prompts |
| Learning Library | Learning | Tools that turn books, courses, talks and transcripts into usable knowledge |

Motion skills take their durations and curves from UI-25 Easing & Timing. If a new skill fits none of these categories, add a category to this table, the README and the demo gallery in the same change.

## Adding a guide skill (Tool Library or Learning Library)

Guide skills guide people and AI tools to someone else's skill; they never copy it.

1. Copy `templates/TOOLKIT-SKILL-TEMPLATE.md` instead of the interaction template.
2. Name the folder `<category>-<NN>-<tool-name>` (for example `design-14-figma-skill`) and title it `# Design-14 — Tool Name`, using the tool's real name. Do not invent character or nickname names.
3. Only wrap skills under an open licence (MIT, Apache-2.0 or similar). Link the source, name the licence, and record the date and commit you checked.
4. Write the guide in your own words. Do not paste text, rules or prompts from the original skill.
5. Give it one clear job. If it overlaps an existing guide skill, add it to that guide's routing table instead of creating a new entry.

If a new skill fits none of these, add a new category to this table and to the README in the same change.

## Quality check

Before committing, confirm that:

- the skill describes a reusable interaction, not one portfolio-specific screen;
- it covers mouse, touch, keyboard, accessibility, reduced motion, cancellation and edge states where relevant;
- it works on its own when copied without the rest of the library;
- it does not promise a production-ready implementation unless one exists.
