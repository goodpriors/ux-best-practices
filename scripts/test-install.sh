#!/bin/sh
# Runs install.sh against a temporary home and checks each promise it makes: sh scripts/test-install.sh
set -eu

root=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
HOME=$(mktemp -d)
export HOME
trap 'rm -rf "$HOME"' EXIT
skill=$HOME/.agents/skills/ux-best-practices

fail() { echo "test-install: $1" >&2; exit 1; }
run() { sh "$root/install.sh" "$@" > /dev/null 2>&1; }

run || fail "a first install failed"
[ -f "$skill/SKILL.md" ] || fail "the skill was not copied to ~/.agents/skills"
[ ! -e "$HOME/.claude" ] || fail "~/.claude was created for someone who does not have it"
diff -r -x .installed-by-install-sh "$root/skills/ux-best-practices" "$skill" > /dev/null || fail "the copy differs from the skill"

echo stale > "$skill/SKILL.md"
mkdir "$HOME/.claude"
run || fail "a second run failed"
grep -q '^name: ux-best-practices$' "$skill/SKILL.md" || fail "a second run did not update the copy"
[ -f "$HOME/.claude/skills/ux-best-practices/SKILL.md" ] || fail "~/.claude/skills was skipped although ~/.claude exists"

mkdir -p "$HOME/theirs/ux-best-practices"
echo keep > "$HOME/theirs/ux-best-practices/note"
if run --dir "$HOME/theirs"; then fail "it overwrote a folder it did not install"; fi
if run --uninstall --dir "$HOME/theirs"; then fail "it removed a folder it did not install"; fi
[ "$(cat "$HOME/theirs/ux-best-practices/note")" = keep ] || fail "a folder it did not install was changed"
run --dir "$HOME/theirs" --force || fail "--force did not replace the folder"
[ -f "$HOME/theirs/ux-best-practices/SKILL.md" ] || fail "--force left the old folder"

run --uninstall || fail "uninstall failed"
[ ! -e "$skill" ] && [ ! -e "$HOME/.claude/skills/ux-best-practices" ] || fail "uninstall left the skill behind"
run --uninstall || fail "a second uninstall failed"

echo "install.sh ok"
