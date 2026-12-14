#!/usr/bin/env bash
# Links this repo's global CLAUDE.md and skills into ~/.claude so every
# project picks them up. Edits in this repo apply immediately (symlinks).
# Anything already there is moved to ~/.claude/backup-<timestamp>/, never
# deleted — and kept OUT of ~/.claude/skills so Claude does not load it twice.
set -euo pipefail

SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${CLAUDE_HOME:-$HOME/.claude}"
TS="$(date +%Y%m%d%H%M%S)"
BACKUP="$DEST/backup-$TS"
mkdir -p "$DEST/skills"

backup() {  # backup <path>
  mkdir -p "$BACKUP"
  mv "$1" "$BACKUP/"
  echo "backup   $1 -> $BACKUP/$(basename "$1")"
}

link() {  # link <source> <target>
  local src="$1" dst="$2"
  if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then
    echo "ok       $dst"; return
  fi
  if [ -e "$dst" ] || [ -L "$dst" ]; then backup "$dst"; fi
  ln -s "$src" "$dst"; echo "linked   $dst -> $src"
}

# retire skills from earlier versions of this setup
for old in khanh-project-architecture git-workflow; do
  if [ -e "$DEST/skills/$old" ] || [ -L "$DEST/skills/$old" ]; then
    backup "$DEST/skills/$old"
  fi
done

link "$SRC/global/CLAUDE.md" "$DEST/CLAUDE.md"
for skill in "$SRC"/skills/*/; do
  name="$(basename "$skill")"
  link "${skill%/}" "$DEST/skills/$name"
done

echo
echo "Done. Restart Claude Code, then try: \"audit this repo with project-bootstrap\""
