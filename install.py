"""Copy these Claude Code rules and skills into ~/.claude. Safe to run again.

Windows:      py install.py
macOS/Linux:  python3 install.py
"""
import datetime
import os
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parent
DEST = Path(os.environ.get("CLAUDE_HOME") or Path.home() / ".claude")
BACKUP = DEST / "backups" / datetime.datetime.now().strftime("install-%Y%m%d-%H%M%S-%f")
OLD_SKILLS = ["git-workflow", "khanh-project-architecture"]


def backup(path):
    """Move what is there out of the way. Nothing is deleted."""
    if path.exists() or path.is_symlink():
        BACKUP.mkdir(parents=True, exist_ok=True)
        shutil.move(str(path), str(BACKUP / path.name))
        print(f"backup     {path.name} -> {BACKUP}")


def contents(path):
    if path.is_file():
        return path.read_bytes()
    return {f.relative_to(path): f.read_bytes() for f in path.rglob("*") if f.is_file()}


def install(source, target):
    if target.exists() and not target.is_symlink() and contents(source) == contents(target):
        print(f"unchanged  {target}")
        return
    backup(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, target)
    else:
        shutil.copy2(source, target)
    print(f"installed  {target}")


def main():
    for name in OLD_SKILLS:
        backup(DEST / "skills" / name)
    install(REPO / "global" / "CLAUDE.md", DEST / "CLAUDE.md")
    for skill in sorted((REPO / "skills").iterdir()):
        if skill.is_dir():
            install(skill, DEST / "skills" / skill.name)
    print("Done. Restart Claude Code / VS Code.")


if __name__ == "__main__":
    main()
