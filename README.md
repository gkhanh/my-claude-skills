# my-claude-skills

My private Claude Code setup: one global `CLAUDE.md` and three skills.

| Folder | What it holds |
|---|---|
| `global/CLAUDE.md` | rules Claude reads in every project |
| `skills/project-bootstrap` | standard project files and layouts; `bootstrap.py` creates or checks them |
| `skills/git-defaults` | commit, branch and version rules for projects without their own |
| `skills/architecture-evolution` | when and how to split modules or services |
| `tests/` | checks for the skills, the script and both installers |

## Set up a computer

You need Git (a recent version, this repository uses SHA-256), Claude Code and Python 3.

**macOS or Linux** (files are linked, so edits apply at once)

```bash
git clone https://github.com/gkhanh/my-claude-skills.git ~/code/my-claude-skills
bash ~/code/my-claude-skills/install.sh
```

**Windows**, in PowerShell (files are copied)

```powershell
git clone https://github.com/gkhanh/my-claude-skills.git "$HOME\code\my-claude-skills"
powershell -ExecutionPolicy Bypass -File "$HOME\code\my-claude-skills\install.ps1"
```

Restart Claude Code or VS Code afterwards. Old files are moved to `~/.claude/backup-<time>/`.

## Keep computers in sync

1. Edit files in this folder, not the copies in `~/.claude`.
2. `git add`, `git commit`, `git push`.
3. On the other computer: `git pull`. On Windows, run `install.ps1` again.

## Not stored here

Chat history, `settings.json`, plugins and RTK stay on each computer. Never commit
passwords or keys.

- To keep chats longer than 30 days, add `"cleanupPeriodDays": 3650` to
  `~/.claude/settings.json` on each computer.
- RTK (Rust Token Killer, shortens command output) is optional; install it separately.

## Test

```bash
python3 -m unittest discover -s tests     # Windows: py -m unittest discover -s tests
```

How the skills are designed (in Vietnamese): `GUIDE.vi.md`.
