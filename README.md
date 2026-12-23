# color-fix

[Agent Skill](https://agentskills.io/specification) to audit and fix **color readability and consistency** in front-end codebases: theme tokens, light/dark mode, accents, hover/focus states, and hardcoded overrides.

**Invoke:** `/color-fix` to fix, `/color-fix audit` for report-only (no edits).

WCAG targets used by the skill:

| Content | Minimum contrast |
|--------|------------------|
| Normal text | 4.5:1 |
| Large text, icons, focus rings, meaningful borders | 3:1 |

## Install

Requires [Node.js](https://nodejs.org/) **22.20+** for [Vercel Skills CLI](https://github.com/vercel-labs/skills), or **GitHub CLI 2.90+** with `gh skill`.

### Cursor / Claude Code / Codex / Copilot (npx)

```bash
# Interactive (pick agents and scope)
npx skills add amrsorne/color-fix

# Global user install, Cursor only
npx skills add amrsorne/color-fix -g -a cursor -s color-fix -y

# GitLab (primary remote)
npx skills add ameersorne/ideas/skills/color-audit -g -a cursor -s color-fix -y

# Pin a release (tags on GitHub)
npx skills add amrsorne/color-fix@v1.0.2 -s color-fix -y
```

```bash
npx skills add https://gitlab.com/ameersorne/ideas/skills/color-audit
npx skills add https://github.com/amrsorne/color-fix
```

List skills in the repo:

```bash
npx skills add amrsorne/color-fix --list
```

### GitHub CLI

```bash
gh skill install amrsorne/color-fix color-fix --agent cursor --scope user
gh skill preview amrsorne/color-fix color-fix
```

Maintainers: clone GitLab primary, or GitHub mirror; **gh 2.90+**:

```bash
gh skill publish --dry-run
gh skill publish --tag v1.0.2
```

## Use in the agent

```text
/color-fix
/color-fix audit
```

## What it does

1. **Discover** stack, theme entrypoints, accents, and real surface colors.
2. **Tokens** — `accent`, `on-accent`, per-mode `accent-text` (brand accent unchanged without asking).
3. **Search** for hardcoded colors and overrides.
4. **Apply rules** for surfaces, accent fills, focus rings, muted copy.
5. **Interactive states** across modes.
6. **Verify** with contrast script + optional lint guard.
7. **Report** failing pairs, changes, exceptions, unclear cases.

Skill definition: [`skills/color-fix/SKILL.md`](skills/color-fix/SKILL.md).

### Contrast helper (optional)

```bash
python skills/color-fix/scripts/wcag-contrast.py ratio "#6366f1" "#ffffff"
python skills/color-fix/scripts/wcag-contrast.py on-accent "#6366f1"
python skills/color-fix/scripts/wcag-contrast.py audit pairs.json
```

## Repository layout

```text
color-fix/
├── README.md
├── LICENSE
└── skills/
    └── color-fix/
        ├── SKILL.md
        └── scripts/
            └── wcag-contrast.py
```

## Mirrors

| Host | Repository |
|------|------------|
| GitLab (primary) | https://gitlab.com/ameersorne/ideas/skills/color-audit |
| GitHub (mirror) | https://github.com/amrsorne/color-fix |

GitLab **push mirror** target: `https://github.com/amrsorne/color-fix.git`.

> If you change the GitLab project path slug to `color-fix`, update the GitLab URL above and `npx skills add ameersorne/ideas/skills/color-fix` in this file.

## npm package?

Use **`npx skills add <git repo>`** ([`skills`](https://www.npmjs.com/package/skills) on npm). A separate package for this repo is optional.

## License

MIT — see [LICENSE](LICENSE).