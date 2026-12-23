# color-audit

Repository for the **`color-fix`** [Agent Skill](https://agentskills.io/specification): audit and fix **color readability and consistency** in front-end codebases (theme tokens, light/dark mode, accents, hover/focus states, hardcoded overrides).

> **Invoke:** `/color-fix` to fix, `/color-fix audit` for report-only (no edits).  
> The Git repo is named `color-audit`; the installable skill name is **`color-fix`**.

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
npx skills add amrsorne/color-audit

# Global user install, Cursor only, skill color-fix
npx skills add amrsorne/color-audit -g -a cursor -s color-fix -y

# From GitLab
npx skills add ameersorne/ideas/skills/color-audit -g -a cursor -s color-fix -y

# Pin a release
npx skills add amrsorne/color-audit@v1.0.2 -s color-fix -y
```

```bash
npx skills add https://gitlab.com/ameersorne/ideas/skills/color-audit
```

List skills in the repo (expects `color-fix`):

```bash
npx skills add amrsorne/color-audit --list
```

### GitHub CLI

```bash
gh skill install amrsorne/color-audit color-fix --agent cursor --scope user
gh skill preview amrsorne/color-audit color-fix
```

Maintainers: from a clone, after upgrading to **gh 2.90+**:

```bash
gh skill publish --dry-run
gh skill publish --tag v1.0.2
```

## Use in the agent

```text
/color-fix
/color-fix audit
```

Typical triggers: hard-to-read text, weak hover states, accent colors that fail on dark mode, or “check contrast / theming.”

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
color-audit/                 # git repo name
├── README.md
├── LICENSE
└── skills/
    └── color-fix/           # skill name → /color-fix
        ├── SKILL.md
        └── scripts/
            └── wcag-contrast.py
```

## Mirrors

| Host | Repository |
|------|------------|
| GitLab (primary) | https://gitlab.com/ameersorne/ideas/skills/color-audit |
| GitHub | https://github.com/amrsorne/color-audit |

**GitLab → GitHub:** push mirror in **Settings → Repository → Mirroring** (Push to `https://github.com/amrsorne/color-audit.git` + GitHub PAT), or set masked CI variable `GITHUB_MIRROR_TOKEN` for [`.gitlab-ci.yml`](.gitlab-ci.yml).

## npm package?

Use **`npx skills add <git repo>`** (npm package [`skills`](https://www.npmjs.com/package/skills)). A separate npm package for this skill is optional and not required for installs.

## License

MIT — see [LICENSE](LICENSE).