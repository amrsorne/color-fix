# color-audit

[Agent Skill](https://agentskills.io/specification) for auditing and fixing **color readability and consistency** in front-end codebases: theme tokens, light/dark mode, accents, hover/focus states, and hardcoded color overrides.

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
npx skills add ameersorne/ideas/skills/color-audit

# Global user install, Cursor only, this skill
npx skills add ameersorne/ideas/skills/color-audit -g -a cursor -s color-audit -y

# From GitHub mirror
npx skills add amrsorne/color-audit -g -a cursor -s color-audit -y

# Pin a release
npx skills add amrsorne/color-audit@v1.0.0 -s color-audit -y
```

GitLab URL form also works:

```bash
npx skills add https://gitlab.com/ameersorne/ideas/skills/color-audit
```

List skills in the repo without installing:

```bash
npx skills add amrsorne/color-audit --list
```

### GitHub CLI

Upgrade to **gh 2.90+**, then publish or install:

```bash
gh skill install amrsorne/color-audit color-audit --agent cursor --scope user
gh skill preview amrsorne/color-audit color-audit
```

Maintainers: from a clone of this repo, after validation:

```bash
gh skill publish --dry-run
gh skill publish --tag v1.0.0
```

`gh skill publish` adds the `agent-skills` topic and creates a GitHub release. See [gh skill publish](https://cli.github.com/manual/gh_skill_publish).

## Use in the agent

After install, invoke the skill in chat:

```text
/color-audit
```

Audit only (no file edits):

```text
/color-audit audit
```

Typical triggers: hard-to-read text, weak hover states, accent colors that fail on dark mode, or “check contrast / theming.”

## What it does

1. **Discover** stack, theme entrypoints, accents, and real surface colors.
2. **Tokens** — ensure each accent has `accent`, `on-accent`, and per-mode `accent-text` (brand accent is not changed without asking).
3. **Search** the repo for hardcoded colors and overrides (Tailwind, CSS variables, inline styles, SVG/chart colors).
4. **Apply rules** for text on surfaces vs on accent fills, focus rings, and muted copy.
5. **Interactive states** — hover, focus, active, selected, disabled across modes.
6. **Verify** with a contrast script and optional lint guard for new hardcoded colors.
7. **Report** failing pairs, files changed, exceptions, and ambiguous spots.

Skill definition: [`skills/color-audit/SKILL.md`](skills/color-audit/SKILL.md).

### Contrast helper (optional)

Bundled Python utility for local checks:

```bash
python skills/color-audit/scripts/wcag-contrast.py ratio "#6366f1" "#ffffff"
python skills/color-audit/scripts/wcag-contrast.py on-accent "#6366f1"
python skills/color-audit/scripts/wcag-contrast.py audit pairs.json
```

## Repository layout

```text
color-audit/
├── README.md
├── LICENSE
└── skills/
    └── color-audit/
        ├── SKILL.md
        └── scripts/
            └── wcag-contrast.py
```

Follows [Agent Skills discovery](https://agentskills.io/specification) (`skills/<name>/SKILL.md`).

## Mirrors

| Host | Repository |
|------|------------|
| GitLab (primary) | https://gitlab.com/ameersorne/ideas/skills/color-audit |
| GitHub | https://github.com/amrsorne/color-audit |

**GitLab → GitHub (choose one):**

1. **Push mirror (recommended)** — GitLab project → **Settings → Repository → Mirroring repositories** → direction **Push** → URL `https://github.com/amrsorne/color-audit.git` → authenticate with a GitHub PAT (`repo` scope or fine-grained **Contents: Read and write** on this repo).
2. **CI mirror** — if you use [`.gitlab-ci.yml`](.gitlab-ci.yml), add a masked CI/CD variable `GITHUB_MIRROR_TOKEN` (same PAT). The job pushes `main` to GitHub after each GitLab commit.

Install from either host; releases are published on GitHub (`v1.0.0`+).

## npm package?

The public install path is **`npx skills add <git repo>`** (package name [`skills`](https://www.npmjs.com/package/skills) on npm). You do **not** need to publish this repo as its own npm package for standard agent installs.

Publishing a dedicated `@scope/color-audit` npm package is possible (thin wrapper that copies `skills/` into the user’s agent directory), but it is **not** what `npx skills` uses by default and adds maintenance overhead. Prefer **Git tags + `gh skill publish`** for versioning.

## License

MIT — see [LICENSE](LICENSE).