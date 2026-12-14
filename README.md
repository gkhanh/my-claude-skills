# my-claude-skills

How I want Claude Code to work with me: how I code, how I learn, and how to keep
token use low. It is the template for every project; each project adjusts only
what differs. Private.

## The mindset

- Understand first: read the code, ask when unsure, plan before a big change.
- Smallest correct solution; every choice has a trade-off worth naming.
- Debug to the root cause and add a test.
- I must be able to explain what was built, not only ship it.

The full rules are in [`global/CLAUDE.md`](global/CLAUDE.md).

## What is in here

```
global/CLAUDE.md              rules read in every project
skills/
  project-bootstrap/          standard project files and code layouts
    SKILL.md                  the steps
    scripts/bootstrap.py      creates the files, or lists what is missing
    assets/                   templates the script copies (docs, CI, commit checks)
    references/               layouts (web, microservices, Python) and my projects
  git-defaults/               commits, branches, versions (examples and setup in references/)
  architecture-evolution/     when to split modules or services (signals, migration steps)
install.py                    puts everything into ~/.claude
GUIDE.vi.md                   why it is designed this way (Vietnamese)
```

## Install

Needs Git and Python 3 (Windows without Python: `winget install Python.Python.3.12`).

```powershell
git clone https://github.com/gkhanh/my-claude-skills.git "$HOME\code\my-claude-skills"
cd "$HOME\code\my-claude-skills"
py install.py
```

On macOS or Linux, clone into `~/code/my-claude-skills` and run `python3 install.py`.
Restart Claude Code or VS Code. Replaced files go to `~/.claude/backups/`.

## Use it

| Say | What happens |
|---|---|
| "bootstrap this as a python project" | creates the standard files and layout |
| "audit this repo" | lists what is missing, changes nothing |
| "commit my changes" | the project's git rules, else `git-defaults` |
| "should this be its own service?" | asks for evidence, offers options |

Run the script yourself (Windows: `py` instead of `python3`):

```bash
python3 ~/.claude/skills/project-bootstrap/scripts/bootstrap.py <repo> --type web --dry-run
```

`--type` is `web`, `services` or `python`. It never overwrites a file.

## Adjust it for one project

| What differs | Put it in |
|---|---|
| commands, domain rules, scopes, `Mode: ship` or `learn` | `<repo>/CLAUDE.md` |
| a different way of working | `<repo>/.claude/skills/<repo>-<topic>/SKILL.md` |

The project wins over the global rules. Give a project skill its own name: a global
skill with the same name would hide it.

## Why it uses few tokens

| Part | When Claude reads it |
|---|---|
| `global/CLAUDE.md` | every session, so it stays short |
| skill name and description | every session, one paragraph each |
| `SKILL.md` | only when the task matches |
| `references/` | only when the skill needs that detail |
| `assets/`, `bootstrap.py` | copied or run, so they need not be read |

So more files does not mean more tokens. Keep details in `references/`, not in
`CLAUDE.md`.

## Change a rule

Edit it here (not in `~/.claude`), run `install.py`, commit and push.
On another computer: `git pull`, then run `install.py` again.

Chat history, `settings.json` and passwords are not stored here. RTK (shortens
command output) is optional and installed separately.
