#!/bin/sh
# Installs the ux-best-practices skill by copying its folder into your agents' skills folders.
# Run from a clone, it copies that clone's skill. Run through a pipe, it downloads the
# repository from GitHub with curl and tar. It writes nothing outside the folders it names.
set -eu

NAME=ux-best-practices
REPO=goodpriors/ux-best-practices
MARK=.installed-by-install-sh # marks a folder as this script's, so reruns and --uninstall leave others alone

usage() {
  cat <<'EOF'
sh install.sh                  install or update
sh install.sh --uninstall      remove what this script installed
sh install.sh --dir DIR        use one skills folder instead of the defaults
sh install.sh --force          replace or remove a folder this script did not install
sh install.sh --ref REF        take the skill from a branch or tag (default: main)

Defaults: ~/.agents/skills, which Codex, Cursor, Gemini CLI, OpenCode and GitHub Copilot
read, and ~/.claude/skills when ~/.claude exists.
EOF
}

action=install force=0 ref=main dir=
while [ $# -gt 0 ]; do
  case $1 in
    --uninstall) action=uninstall ;;
    --force) force=1 ;;
    --dir | --ref)
      [ $# -ge 2 ] || { echo "install.sh: $1 needs a value" >&2; exit 2; }
      if [ "$1" = --dir ]; then dir=$2; else ref=$2; fi
      shift ;;
    -h | --help) usage; exit 0 ;;
    *) echo "install.sh: unknown option $1 (try --help)" >&2; exit 2 ;;
  esac
  shift
done

skipped=0

install_to() {
  dest=$1/$NAME
  if [ "$force" = 0 ] && { [ -L "$dest" ] || { [ -e "$dest" ] && [ ! -f "$dest/$MARK" ]; }; }; then
    echo "skipped $dest: this script did not put it there. Rerun with --force to replace it." >&2
    skipped=1
    return
  fi
  mkdir -p "$1"
  rm -rf "$1/.$NAME.new"
  cp -R "$src" "$1/.$NAME.new"
  echo "$REPO $ref" > "$1/.$NAME.new/$MARK"
  rm -rf "$dest"
  mv "$1/.$NAME.new" "$dest"
  echo "installed $dest"
}

remove_from() {
  dest=$1/$NAME
  if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
    echo "nothing at $dest"
  elif [ "$force" = 1 ] || { [ ! -L "$dest" ] && [ -f "$dest/$MARK" ]; }; then
    rm -rf "$dest"
    echo "removed $dest"
  else
    echo "left $dest: this script did not put it there. Rerun with --force to remove it." >&2
    skipped=1
  fi
}

if [ "$action" = install ]; then
  here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
  if [ -f "$0" ] && [ -f "$here/skills/$NAME/SKILL.md" ]; then
    src=$here/skills/$NAME
  else
    work=$(mktemp -d)
    trap 'rm -rf "$work"' EXIT
    curl -fsSL "https://codeload.github.com/$REPO/tar.gz/$ref" | tar -xz -C "$work" 2>/dev/null || true
    src=$(echo "$work"/*/skills/"$NAME")
    [ -f "$src/SKILL.md" ] || { echo "install.sh: could not download $REPO at $ref" >&2; exit 1; }
  fi
fi

if [ -n "$dir" ]; then
  set -- "$dir"
elif [ -d "$HOME/.claude" ]; then
  set -- "$HOME/.agents/skills" "$HOME/.claude/skills"
else
  set -- "$HOME/.agents/skills"
fi

for d in "$@"; do
  if [ "$action" = install ]; then install_to "$d"; else remove_from "$d"; fi
done
exit "$skipped"
