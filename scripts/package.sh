#!/usr/bin/env bash
# Build dist/<name>.zip for one, several or all skills.
#
#   scripts/package.sh                 # all skills
#   scripts/package.sh NAME [NAME...]  # selected skills
#   scripts/package.sh --strict ...    # also refuse skills with warnings (e.g. TODOs)
#
# The skill folder itself is the root inside the ZIP (NAME/SKILL.md, ...).
# Symlinks are followed, so shared files linked into a skill (such as
# references/conventions.md -> shared/conventions.md) are stored as real files.
# Each skill is validated first; a skill with errors is not packaged.
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
skills_dir="$repo/skills"
dist="$repo/dist"

strict=()
names=()
for arg in "$@"; do
    case "$arg" in
        --strict) strict=(--strict) ;;
        -h|--help) sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
        -*) echo "unknown option: $arg" >&2; exit 2 ;;
        *) names+=("${arg%/}") ;;
    esac
done
if [ ${#names[@]} -eq 0 ]; then
    for d in "$skills_dir"/*/; do names+=("$(basename "$d")"); done
fi

command -v zip >/dev/null || { echo "zip is not installed" >&2; exit 1; }
mkdir -p "$dist"

status=0
for name in "${names[@]}"; do
    if [ ! -d "$skills_dir/$name" ]; then
        echo "✗ $name: no such skill folder skills/$name" >&2
        status=1; continue
    fi
    if ! python3 "$repo/scripts/validate.py" --quiet "${strict[@]}" "$name"; then
        echo "✗ $name: validation failed, not packaged" >&2
        status=1; continue
    fi
    out="$dist/$name.zip"
    rm -f "$out"
    (
        cd "$skills_dir"
        zip -qr "$out" "$name" \
            -x '*/.DS_Store' '*/.gitkeep' '*/__pycache__/*' '*.pyc' '*/.*.swp'
    )
    size=$(( ($(wc -c < "$out") + 1023) / 1024 ))
    echo "→ dist/$name.zip (${size} KB)"
done
exit $status
