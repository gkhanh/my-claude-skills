# my-claude-skills

My private Claude Code rules (`global/CLAUDE.md`) and three skills (`skills/`).

## Install

Needs Git and Python 3 (Windows without Python: `winget install Python.Python.3.12`).

```powershell
git clone https://github.com/gkhanh/my-claude-skills.git "$HOME\code\my-claude-skills"
cd "$HOME\code\my-claude-skills"
py install.py
```

On macOS or Linux, clone into `~/code/my-claude-skills` and run `python3 install.py`.
Restart Claude Code or VS Code afterwards. Replaced files go to `~/.claude/backups/`.

## Change a rule

Edit it here (not in `~/.claude`), run `install.py`, commit and push.
On another computer: `git pull`, then run `install.py` again.

Chat history, `settings.json` and passwords are not stored here. To keep chats longer
than 30 days, add `"cleanupPeriodDays": 3650` to `~/.claude/settings.json`.
