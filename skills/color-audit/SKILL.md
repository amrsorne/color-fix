---
name: color-audit
description: >-
  Audit and fix color readability and consistency in any front-end project
  (accents, themes, light/dark mode, hover states, hardcoded overrides). Use when
  the user runs /color-audit, reports hard-to-read text, or asks to check contrast
  or theming.
license: MIT
compatibility: Requires Python 3 for scripts/wcag-contrast.py (optional during audits).
metadata:
  author: ameersorne
  version: "1.0.0"
argument-hint: "[audit]"
---

# Color audit

Make text and UI readable across every theme in this project. Targets (WCAG): normal text >= 4.5:1; large text, icons, focus rings and meaningful borders >= 3:1. If the user passes `audit`, report only and change nothing.

Arguments: $ARGUMENTS

Treat `audit` (any case) in the user message or arguments as audit-only mode.

## 1. Discover (don't assume)

- Stack and styling method (Tailwind, CSS variables, CSS-in-JS, component library, native theme files).
- Where theme colors are defined.
- All accent options, color modes and the default.
- Real page, card, popover, input and hover background colors.

## 2. Tokens

Reuse the project's naming. In one central theme place, make sure each accent has:

- **accent**: the brand fill color. Never change it without asking.
- **on-accent**: text/icons on that fill. Compute contrast for near-black and white, pick the higher. It depends on the accent, not the mode.
- **accent-text** (one per mode): accent-colored text on page backgrounds. Use the accent itself if it passes; otherwise keep the hue and darken (light backgrounds) or lighten (dark backgrounds) until it passes on every surface of that mode.

If no fill/text color pair can pass, report it and propose the nearest shade.

## 3. Search the whole codebase

- Token and accent usage, including all variants, CSS variables, inline styles, SVGs and charts.
- Hardcoded overrides: utility colors (black, white, grays, palette names), arbitrary values, hex/rgb/hsl/named colors, for text, bg, border, ring, fill and stroke.
- Child elements, shared components and className/style props that override defaults.

## 4. Rules

- Accent-colored text and icons on page surfaces: accent-text.
- Anything on or inside an accent background: on-accent.
- Accent backgrounds: accent.
- Focus rings and meaningful borders: a color that passes 3:1.
- Body, heading and muted text: the global foreground/muted tokens.
- Remove opacity or filters that push text below target.
- Leave intentional exceptions (logos, status colors, images) and list them.
- If intent is unclear, don't guess. List file and line.

## 5. Interactive states

Check hover, focus, active, selected and disabled, in every mode and accent.

- Text and icons, including children, pass against the state's actual background.
- A hover fill shifts away from its text color (darker under white text, lighter under dark text). Don't fade with opacity.
- Disabled is exempt from contrast targets but must stay recognizable.
- Never rely on hover alone for visibility (touch devices).

## 6. Verify and guard

- Write a script that computes contrast for every accent x mode x surface x state. Rerun until it passes. Prefer extending [scripts/wcag-contrast.py](scripts/wcag-contrast.py) or generate a project-specific runner that imports its `contrast_ratio` and `passes_wcag`.
- Add a lint rule or check that fails on new hardcoded colors outside the theme files.
- Don't change layout or unrelated colors.

## 7. Report

A table of failing pairs (before and after ratio), files changed, exceptions, and unclear cases for the user to decide.

### Report template

```markdown
# Color audit report

Mode: fix | audit

## Summary
- Stack / theme entrypoints:
- Accents and modes:
- WCAG targets: 4.5:1 body text; 3:1 large text, icons, focus, borders

## Failing pairs (before → after)

| Context | Foreground | Background | Before | After | Fix |
|---------|------------|------------|--------|-------|-----|
| ... | ... | ... | ... | ... | token / file |

## Files changed
- ...

## Exceptions (intentional)
- ...

## Unclear (user decision)
- `path:line` — ...

## Verification
- Script: `...` — pass/fail
- Lint/check added: yes/no — ...
```

## Workflow checklist

```
- [ ] 1. Discover stack, themes, accents, surfaces
- [ ] 2. Define or fix accent / on-accent / accent-text tokens
- [ ] 3. Grep hardcoded colors and overrides
- [ ] 4. Apply rules; list exceptions and unclear cases
- [ ] 5. Interactive states all modes/accent
- [ ] 6. Contrast script + lint guard
- [ ] 7. Report (audit: skip edits, still run discover + report)
```

## Contrast quick reference

- **Normal text**: &lt; 18pt regular or &lt; 14pt bold → 4.5:1
- **Large text**: ≥ 18pt regular or ≥ 14pt bold → 3:1
- **Non-text UI** (icons, focus ring, meaningful borders) → 3:1 against adjacent color

When adjusting accent-text, change lightness in HSL (or equivalent) in small steps; preserve hue. For on-accent, only choose between dark and light foreground unless the user approves a custom near-black/off-white.

## Search patterns (adapt to stack)

Run ripgrep (or IDE search) for likely hardcoded colors:

- Hex: `#[0-9a-fA-F]{3,8}`
- `rgb(`, `rgba(`, `hsl(`, `hsla(`
- Tailwind: `text-(slate|gray|zinc|neutral|stone|red|...)-`, `bg-`, `border-`, `ring-`, `fill-`, `stroke-`, arbitrary `[#`
- Inline: `color:`, `backgroundColor`, `borderColor`, `fill:`, `stroke:`

Always cross-check hits against theme files: only fix UI styling, not assets or third-party vendored CSS unless the user asks.