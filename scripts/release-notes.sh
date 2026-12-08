#!/usr/bin/env bash
# Prints the release notes for one version: its CHANGELOG.md entry,
# then a link to Getting updates. Fails when the entry is missing,
# so a release never goes out without notes.
# Usage: scripts/release-notes.sh <version> <repository address> [changelog]
set -euo pipefail
version="$1"
repo_url="$2"
changelog="${3:-CHANGELOG.md}"

entry="$(awk -v v="\`$version\`" '
  index($0, v) == 1 { found = 1; print; next }
  found && (/^`[0-9]/ || /^## /) { exit }
  found { print }
' "$changelog")"

if [ -z "$entry" ]; then
  echo "No CHANGELOG.md entry starts with \`$version\`." >&2
  exit 1
fi

# Trim trailing blank lines, then add the update link.
printf '%s\n' "$entry" | sed -e :a -e '/^\n*$/{$d;N;ba' -e '}'
printf '\nHow to update: %s/blob/main/docs/setup-guide.md#getting-updates\n' "$repo_url"
