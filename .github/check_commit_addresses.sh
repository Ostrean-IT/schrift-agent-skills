#!/usr/bin/env bash
# Fails when a commit in the given range (or in the whole history of the given commit) has an author or committer address other than the project's.
# The history of this repository is public, and an address in it can be removed only by rewriting it.
# The address itself is not printed: the log of the check is public too.
set -euo pipefail

allowed="noreply@ostrean.com"
range="${1:?usage: check_commit_addresses.sh <commit or range>}"

commits=$(git log --format='%h %ae %ce' "$range")
bad=0
while read -r hash author committer; do
  [ -n "$hash" ] || continue
  if [ "$author" != "$allowed" ]; then
    echo "::error::Commit $hash: the author address is not $allowed"
    bad=1
  fi
  if [ "$committer" != "$allowed" ]; then
    echo "::error::Commit $hash: the committer address is not $allowed"
    bad=1
  fi
done <<< "$commits"

if [ "$bad" -ne 0 ]; then
  echo "Set it for this clone and rewrite the commits of the branch:"
  echo "  git config user.name Ostrean && git config user.email $allowed"
  echo "  git rebase --force-rebase --exec 'git commit --amend --no-edit --reset-author' origin/main"
  exit 1
fi
echo "Commit addresses are correct: $range"
