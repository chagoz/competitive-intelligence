#!/usr/bin/env bash
# Pre-release check. Fails if any private term appears in tracked files.
#
# The terms live in .release-denylist, one per line, which is deliberately
# gitignored: a committed denylist would publish exactly what it protects.
# Copy .release-denylist.example to .release-denylist and fill it in.
#
# LICENSE is excluded: its copyright line names the owner on purpose.
#
# A term may be allowed in named files only. Add @only and the paths after it:
#   some-term @only README.md docs/faq.md
# Paths are separated by spaces and relative to the repo root. The term then
# passes in those files and blocks everywhere else.
#
# Usage: scripts/check-release.sh [denylist-path]
set -uo pipefail

list="${1:-.release-denylist}"
case "$list" in /*) ;; *) list="$PWD/$list" ;; esac
cd "$(git rev-parse --show-toplevel)" || exit 2
if [ ! -f "$list" ]; then
  echo "No $list found. Copy .release-denylist.example to .release-denylist and fill it in."
  exit 2
fi

fail=0
while IFS= read -r term || [ -n "$term" ]; do
  term="$(printf '%s' "$term" | sed 's/[[:space:]]*$//')"
  [ -z "$term" ] && continue
  case "$term" in \#*) continue ;; esac
  allowed=()
  case "$term" in
    *@only*)
      paths="${term#*@only}"
      term="$(printf '%s' "${term%%@only*}" | sed 's/[[:space:]]*$//')"
      set -f
      for path in $paths; do allowed+=(":(top,exclude)$path"); done
      set +f
      if [ -z "$term" ] || [ "${#allowed[@]}" -eq 0 ]; then
        echo "Malformed @only line: it needs a term, then @only, then at least one file path."
        exit 2
      fi
      ;;
  esac
  if hits="$(git grep -I -n -i -e "$term" -- . ':!.release-denylist*' ':!scripts/check-release.sh' ':!LICENSE' ${allowed[@]+"${allowed[@]}"} 2>/dev/null)"; then
    echo "BLOCKED: \"$term\" appears in tracked files"
    printf '%s\n' "$hits" | head -5 | sed 's/^/    /'
    fail=1
  fi
done < "$list"

if [ "$fail" -eq 0 ]; then
  echo "Clean. No denylisted term found in tracked files."
fi
exit "$fail"
