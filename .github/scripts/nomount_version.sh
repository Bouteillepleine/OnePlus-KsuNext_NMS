#!/usr/bin/env bash
# Print the NoMount version (NM_MODULE_VERSION) at NoMount-Suite commit $1.
# GitHub's raw host can answer 503 for a while: the API serves the same file, and
# both are asked again for about two minutes.
set -uo pipefail
REPO="${NOMOUNT_REPO:-Bouteillepleine/NoMount-Suite}"
FILE=hookless/src/nomount.h
ref="${1:?usage: nomount_version.sh <commit>}"

raw() { curl -fsSL --max-time 20 "https://raw.githubusercontent.com/$REPO/$ref/$FILE"; }
api() { timeout 20 gh api -H 'Accept: application/vnd.github.raw' "repos/$REPO/contents/$FILE?ref=$ref"; }

for wait in ${NM_WAITS:-5 10 20 30 30 0}; do
  for src in raw api; do
    hdr="$("$src")" || { echo "  ⚠️  NoMount version: no answer from GitHub ($src)" >&2; continue; }
    ver="$(sed -n 's/^#define[[:space:]]\+NM_MODULE_VERSION[[:space:]]\+"\([^"]*\)".*/\1/p' <<< "$hdr" | head -n1)"
    [ -z "$ver" ] || { echo "$ver"; exit 0; }
    echo "  ⚠️  NoMount version: no NM_MODULE_VERSION in the file ($src)" >&2
  done
  sleep "$wait"
done
exit 1
