#!/usr/bin/env bash
# KMI check of a finished build. A check that cannot run fails the job: the release
# notes say every kernel was checked.
set -euo pipefail
: "${COMMON_KERNEL_FOLDER:?}" "${OP_MODEL:?}" "${RUNNER_TEMP:?}"
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$COMMON_KERNEL_FOLDER"

# Stock driver import list of this kernel line, KMI generation and chip vendor.
mk() { awk -v k="$1" '$1==k && $2=="=" {print $3; exit}' Makefile; }
kver="$(mk VERSION).$(mk PATCHLEVEL)" sublevel="$(mk SUBLEVEL)"
case "${OP_SOC:?}" in dimensity*|helio*) vendor=mtk ;; *) vendor=qc ;; esac
imports=""
lists=("$here/../kmi/$kver"-gen*-"$vendor.tsv")
if [ "${#lists[@]}" -gt 1 ]; then
  gen=$(sed -n 's/^KMI_GENERATION=//p' build.config.constants build.config.common 2>/dev/null | head -1) || true
  lists=("$here/../kmi/$kver-gen${gen:-unknown}-$vendor.tsv")
fi
if [ -s "${lists[0]}" ]; then imports="${lists[0]}"; fi

abi="" symvers=""
for f in gki/aarch64/abi.stg android/abi_gki_aarch64.stg android/abi_gki_aarch64.xml; do
  if [ -s "$f" ]; then abi="$f"; break; fi
done
for f in out/Module.symvers out/vmlinux.symvers; do
  if [ -s "$f" ]; then symvers="$f"; break; fi
done

report="$RUNNER_TEMP/kmi_report.txt"
rm -f "$report"
rc=0
if [ -z "$abi" ] || [ -z "$symvers" ] || [ -z "$imports" ]; then
  s="could not run (ABI file: ${abi:-none}, symvers: ${symvers:-none}, stock import list for $kver $vendor: ${imports:-none})"
  rc=2
else
  s=$(python3 -I "$here/kmi_check.py" "$abi" "$symvers" "$imports" "$sublevel" "$report") || rc=$?
  case "$rc" in 0|3) ;; *) s="could not run (checker failed on $abi, $symvers or ${imports##*/})" ;; esac
fi

if [ "$rc" = 0 ]; then s="✅ $s"; else s="❌ $s"; fi
echo "KMI: $s"
if [ -s "$report" ]; then cat "$report"; fi
echo "summary=$s" >> "$GITHUB_OUTPUT"
echo "KMI_SUMMARY=$s" >> "$GITHUB_ENV"
{
  echo "### 🧬 KMI check ($OP_MODEL)"
  echo ""
  echo "$s"
  if [ "$rc" = 3 ]; then
    echo ""
    echo '```'
    awk '/^(stock module imports|missing|CRC changed \(abi)/{on=1} /^ABI symbols vmlinux/{on=0} on && n++ < 200' "$report"
    echo '```'
  fi
} >> "$GITHUB_STEP_SUMMARY"

case "$rc" in
  0) ;;
  3) echo "::error::KMI broken on $OP_MODEL: $s. Stock vendor modules that import these symbols would not load."; exit 1 ;;
  *) echo "::error::KMI check $s on $OP_MODEL"; exit 1 ;;
esac
