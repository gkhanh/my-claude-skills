# claude-setup

My personal engineering standard for working with Claude Code: one global
`CLAUDE.md` plus three stack-agnostic skills, so every repo I touch gets the
same form (docs, commit rules, CI) and the same way of making decisions.

| Piece | Loaded | Purpose |
|---|---|---|
| `global/CLAUDE.md` | always, every repo | mindset and non-negotiables |
| `skills/project-bootstrap` | on demand | standard repo form + layouts for web fullstack, microservices, Python/ML; `bootstrap.py` scaffolds or audits a repo |
| `skills/git-defaults` | on demand | Conventional Commits, branching, PRs, versioning, lint setup |
| `skills/architecture-evolution` | on demand | when to modularise / extract services, migration playbook, ADRs |
| `<repo>/CLAUDE.md` | always, in that repo | repo-specific commands and domain rules (created from the template) |

## Install (macOS / Linux)

Fresh install from the single-file installer (writes this folder to
`~/code/claude-setup`, backs up any old copy, links into `~/.claude`, runs a
smoke test):

```bash
bash claude-setup-installer.sh
```

On another machine with this repo already cloned, only re-link:

```bash
~/code/claude-setup/install.sh
```

## Use

- New repo: *"bootstrap this as a python project"*
- Existing repo: *"audit this repo against project-bootstrap"*
- *"commit these changes"* → git-defaults
- *"should extraction be its own service?"* → architecture-evolution

Direct script use:

```bash
python ~/.claude/skills/project-bootstrap/scripts/bootstrap.py . --type web --dry-run
```

See `GUIDE.vi.md` for how the skills are designed and how to extend them.
