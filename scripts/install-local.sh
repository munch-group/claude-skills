#!/usr/bin/env bash
# Symlink skills/<name> into ~/.claude/skills/ for local development in Claude Code.
#
#   scripts/install-local.sh                   # all skills
#   scripts/install-local.sh NAME [NAME...]    # selected skills
#   scripts/install-local.sh --uninstall [NAME...]  # remove the symlinks again
#
# Set CLAUDE_SKILLS_DIR to install somewhere else (e.g. <project>/.claude/skills).
# Existing symlinks are replaced; a real file or folder of the same name is
# never touched.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
skills_dir="$repo/skills"
target_dir="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"

uninstall=0
names=()
for arg in "$@"; do
    case "$arg" in
        --uninstall) uninstall=1 ;;
        -h|--help) sed -n '2,10p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
        -*) echo "unknown option: $arg" >&2; exit 2 ;;
        *) names+=("${arg%/}") ;;
    esac
done
if [ ${#names[@]} -eq 0 ]; then
    for d in "$skills_dir"/*/; do names+=("$(basename "$d")"); done
fi

mkdir -p "$target_dir"
status=0
for name in "${names[@]}"; do
    src="$skills_dir/$name"
    dest="$target_dir/$name"
    if [ ! -d "$src" ]; then
        echo "✗ $name: no such skill folder skills/$name" >&2
        status=1; continue
    fi
    if [ $uninstall -eq 1 ]; then
        if [ -L "$dest" ]; then
            rm "$dest"; echo "removed $dest"
        elif [ -e "$dest" ]; then
            echo "✗ $dest is not a symlink; left alone" >&2; status=1
        fi
        continue
    fi
    if [ -e "$dest" ] && [ ! -L "$dest" ]; then
        echo "✗ $dest exists and is not a symlink; left alone" >&2
        status=1; continue
    fi
    ln -sfn "$src" "$dest"
    echo "$dest -> $src"
done
exit $status
