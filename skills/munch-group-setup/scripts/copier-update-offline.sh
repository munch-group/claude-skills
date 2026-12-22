#!/usr/bin/env bash
# copier update for a repository made from a munch-group template, where
# GitHub cannot be reached (a walls box). Run it in the top folder of the
# repository, with everything committed.
#
# usage: copier-update-offline.sh [--to vX.Y.Z] [--template DIR] [--dry-run]
#
#   --to vX.Y.Z     the template release to update to (default: the newest
#                   release the template copy has)
#   --template DIR  a copy of the template: a checkout (tags not needed) or the
#                   folder the host commands below make. Default: the first of
#                   $MUNCH_TEMPLATES/<name>, ../<name>, ../../<name>,
#                   ../../../<name> that exists.
#   --dry-run       show what would be done
#
# The template and the version the repository is at come from
# .copier-answers.yml (_src_path: gh:munch-group/<name>, _commit: vX.Y.Z).
#
# With a template copy, the script clones it into a temporary folder, tags
# every "Release vX.Y.Z" commit that has no tag (local checkouts get no tags
# from walls fetch), points copier at that clone instead of GitHub and runs
# copier update. _commit comes out as the release tag.
#
# Without one, it prints the commands that make one on the host (with gh,
# from GitHub's release archives) and stops: run them there, then run this
# again with --template.
set -euo pipefail

die() { echo "error: $*" >&2; exit 1; }

to="" template="" dry_run=false
while [ $# -gt 0 ]; do
  case $1 in
    --to) to=${2:?--to needs a version}; shift 2 ;;
    --template) template=${2:?--template needs a folder}; shift 2 ;;
    --dry-run) dry_run=true; shift ;;
    -h|--help) sed -n '2,/^set -e/p' "$0" | sed '$d; s/^# \{0,1\}//'; exit 0 ;;
    *) die "unknown argument $1 (see --help)" ;;
  esac
done
[ -z "$to" ] || [[ "$to" == v* ]] || to="v$to"

[ -f .copier-answers.yml ] || die "no .copier-answers.yml here: run this in the top folder of the repository"
src=$(sed -n 's/^_src_path: *//p' .copier-answers.yml)
old=$(sed -n 's/^_commit: *//p' .copier-answers.yml)
name=${src#gh:munch-group/}
name=${name#https://github.com/munch-group/}
name=${name%.git}
[ -n "$name" ] && [ "$name" != "$src" ] || die "_src_path is '$src', not a munch-group template"
[ -n "$old" ] || die "no _commit in .copier-answers.yml"
[ -z "$(git status --porcelain)" ] || die "the working tree is not clean: commit first"

if [ -z "$template" ]; then
  for d in ${MUNCH_TEMPLATES:+"$MUNCH_TEMPLATES/$name"} "../$name" "../../$name" "../../../$name"; do
    if [ -e "$d/.git" ] && [ -f "$d/copier.yml" ]; then template=$d; break; fi
  done
fi

if [ -z "$template" ]; then
  dest="<folder>/$name"
  [ -n "$to" ] && want="$old $to" || want="$old \$(gh release view --repo munch-group/$name --json tagName -q .tagName)"
  cat <<EOF
No copy of the template $name was found (looked in \$MUNCH_TEMPLATES/$name,
../$name, ../../$name and ../../../$name), and GitHub cannot be reached from
here. On the host, with gh logged in, make one from the release archives of
$old (the version this repository is at) and the release to update to.
Pick a <folder> the box can read:

  mkdir -p $dest && cd $dest && git init -q -b main
  for v in $want; do
    git rm -rq --ignore-unmatch . && gh api repos/munch-group/$name/tarball/\$v | tar xz --strip-components=1 &&
    git add -A && git -c user.name=template -c user.email=template@localhost commit -qm "Release \${v#v}" && git tag \$v
  done

Then run this again, in the box: $(basename "$0") --template $dest${to:+ --to $to}
EOF
  exit 2
fi

[ -f "$template/copier.yml" ] || die "$template is not a copy of a template (no copier.yml)"
template=$(cd "$template" && pwd)

tmp=$(mktemp -d "${TMPDIR:-/tmp}/template-$name.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
git clone -q --no-hardlinks "$template" "$tmp/$name"
git -C "$tmp/$name" log --all --format='%H %s' | sed -n 's/^\([0-9a-f]*\) Release \(v[0-9][0-9.]*\(rc[0-9]*\)\{0,1\}\)$/\1 \2/p' |
  while read -r sha tag; do
    git -C "$tmp/$name" rev-parse -q --verify "refs/tags/$tag" >/dev/null || git -C "$tmp/$name" tag "$tag" "$sha"
  done

git -C "$tmp/$name" rev-parse -q --verify "refs/tags/$old" >/dev/null ||
  die "the template copy has no release $old (the version this repository is at): bring it up to date (walls fetch) or make one with the host commands (run without --template to see them)"
newest=$(git -C "$tmp/$name" tag --list 'v*' | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | sort -V | tail -1)
to=${to:-$newest}
git -C "$tmp/$name" rev-parse -q --verify "refs/tags/$to" >/dev/null ||
  die "the template copy has no release $to (newest: $newest)"
[ "$old" != "$to" ] || { echo "Already at $to."; exit 0; }

echo "Updating from $name $old to $to, using a copy of $template"
$dry_run && { echo "(dry run) would run: copier update --defaults --trust --vcs-ref $to"; exit 0; }
GIT_CONFIG_COUNT=2 \
  GIT_CONFIG_KEY_0="url.$tmp/$name/.git.insteadOf" GIT_CONFIG_VALUE_0="https://github.com/munch-group/$name.git" \
  GIT_CONFIG_KEY_1="url.$tmp/$name/.git.insteadOf" GIT_CONFIG_VALUE_1="https://github.com/munch-group/$name" \
  pixi exec --spec "copier>=9.4,<10" copier update --defaults --trust --vcs-ref "$to"
echo
echo "_commit is now $(sed -n 's/^_commit: *//p' .copier-answers.yml). Resolve any conflict markers,"
echo "then pixi install --all, the tests, and commit."
