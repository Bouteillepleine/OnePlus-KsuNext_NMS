#!/usr/bin/env bash
# Adds the Baseband-guard LSM at the commit pinned in .github/pins.json.
set -euo pipefail
pins="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/pins.json"
cd "${KERNEL_PLATFORM_FOLDER:?}"
sha="$(jq -r '.bbg.sha' "$pins")"
[[ "$sha" =~ ^[0-9a-f]{40}$ ]] || { echo "::error::.github/pins.json bbg.sha is not a commit sha"; exit 1; }
echo "BBG: $sha"
repo=https://github.com/vc-teahouse/Baseband-guard
cloned=false
for i in 1 2 3; do
  rm -rf Baseband-guard
  if git clone -q "$repo" Baseband-guard && git -C Baseband-guard checkout -q "$sha"; then cloned=true; break; fi
  echo "clone attempt $i failed"
  sleep $((i * 5))
done
[ "$cloned" = true ] || { echo "::error::could not fetch Baseband-guard $sha"; exit 1; }
# Its closing notice needs gawk and can fail after the wiring is done, so the result is what is checked.
bash Baseband-guard/setup.sh "$sha" || echo "setup.sh exited $?, checking what it did"
[ "$(git -C Baseband-guard rev-parse HEAD)" = "$sha" ] || { echo "::error::Baseband-guard is not at $sha"; exit 1; }
[ -e common/security/baseband-guard/Kconfig ] && grep -q '^obj-.*baseband-guard/' common/security/Makefile \
  && grep -q '^source "security/baseband-guard/Kconfig"' common/security/Kconfig \
  || { echo "::error::Baseband-guard setup.sh did not wire the LSM in"; exit 1; }
echo "CONFIG_BBG=y" >> common/arch/arm64/configs/gki_defconfig
sed -i '/^config LSM$/,/^help$/{ /^[[:space:]]*default/ { /baseband_guard/! s/selinux/selinux,baseband_guard/ } }' common/security/Kconfig
echo "✅ BBG LSM added"
