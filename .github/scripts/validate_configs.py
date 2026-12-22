#!/usr/bin/env python3
"""Validate the configs/ and manifests/ inventory."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

REQUIRED_FIELDS = (
    "model",
    "soc",
    "branch",
    "manifest",
    "android_version",
    "kernel_version",
    "os_version",
)


def check_configs(root: Path, errors: list[str]) -> dict[str, str]:
    """Return manifest filename -> os_version of the configs that use it."""
    configs_dir = root / "configs"
    configs = sorted(configs_dir.glob("*.json"))
    if not configs:
        errors.append("configs/ contains no JSON configurations")

    # set-op-model collects configs/**/*.json, so a stray subfolder would build.
    for path in sorted(configs_dir.glob("*/**/*.json")):
        errors.append(f"{path.relative_to(root).as_posix()}: configs must sit directly in configs/")

    manifest_os: dict[str, str] = {}

    for path in configs:
        rel = path.relative_to(root).as_posix()
        if path.is_symlink() or not path.is_file():
            errors.append(f"{rel}: not a regular file")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{rel}: invalid JSON: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{rel}: not a JSON object")
            continue

        for field in REQUIRED_FIELDS:
            value = data.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{rel}: {field} must be a non-empty string")

        os_version = data.get("os_version")
        if not isinstance(os_version, str) or not re.fullmatch(r"A\d+", os_version):
            errors.append(f"{rel}: os_version must look like 'A16'")

        # set-op-model selects devices on .model, so it has to be the filename.
        if data.get("model") != path.stem:
            errors.append(f"{rel}: model must be {path.stem!r}")

        # The KMI check needs what stock drivers import on this kernel and chip vendor.
        vendor = "mtk" if str(data.get("soc")).startswith(("dimensity", "helio")) else "qc"
        if not list((root / ".github/kmi").glob(f"{data.get('kernel_version')}-gen*-{vendor}.tsv")):
            errors.append(f"{rel}: no stock import list .github/kmi/{data.get('kernel_version')}-gen*-{vendor}.tsv")

        manifest = data.get("manifest")
        if (
            not isinstance(manifest, str)
            or not manifest.endswith(".xml")
            or Path(manifest).name != manifest
        ):
            errors.append(f"{rel}: manifest must be a local .xml filename")
        else:
            target = root / "manifests" / manifest
            if target.is_symlink() or not target.is_file():
                errors.append(f"{rel}: missing manifest {target.relative_to(root).as_posix()}")
            manifest_os.setdefault(manifest, str(os_version))

    return manifest_os


def check_manifests(root: Path, errors: list[str], manifest_os: dict[str, str]) -> int:
    manifests_dir = root / "manifests"
    paths = sorted(manifests_dir.glob("*.xml"))
    if not paths:
        errors.append("manifests/ contains no XML manifests")
    for path in sorted(manifests_dir.glob("*/**/*.xml")):
        errors.append(f"{path.relative_to(root).as_posix()}: manifests must sit directly in manifests/")

    # kernel-source-sync resolves the mirror asset as {label}-{revision}.tar.gz,
    # so a stray AnyKernel3 revision misses the toolchain cache and only falls
    # back to a direct download on runs of four devices or fewer. Checked per
    # os_version: A17's raw 6.18 Image needs AnyKernel3@op16, which A16 does not.
    ak3_by_os: dict[str, dict[str, list[str]]] = {}
    # A manifest no config uses is held to the fleet's usual AnyKernel3.
    usual_os = Counter(manifest_os.values()).most_common(1)[0][0] if manifest_os else ""

    for path in paths:
        rel = path.relative_to(root).as_posix()
        ak3 = ak3_by_os.setdefault(manifest_os.get(path.name, usual_os), {})
        if path.is_symlink() or not path.is_file():
            errors.append(f"{rel}: not a regular file")
            continue
        try:
            document = ET.parse(path)
        except Exception as exc:
            errors.append(f"{rel}: invalid XML: {exc}")
            continue
        if document.getroot().tag != "manifest":
            errors.append(f"{rel}: XML root must be <manifest>")
            continue
        for project in document.getroot().iter("project"):
            if project.get("name") == "AnyKernel3":
                ak3.setdefault(project.get("revision") or "<unset>", []).append(rel)

    for ak3 in ak3_by_os.values():
        if len(ak3) <= 1:
            continue
        majority = max(ak3, key=lambda rev: len(ak3[rev]))
        for revision, users in sorted(ak3.items()):
            if revision == majority:
                continue
            for rel in users:
                errors.append(
                    f"{rel}: AnyKernel3 revision {revision!r} differs from "
                    f"{majority!r} used by {len(ak3[majority])} other manifest(s)"
                )

    return len(paths)


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    errors: list[str] = []

    manifest_os = check_configs(root, errors)
    manifest_count = check_manifests(root, errors, manifest_os)

    if errors:
        for error in errors:
            print(f"::error::{error}")
        print(f"{len(errors)} problem(s) found", file=sys.stderr)
        return 1

    config_count = sum(1 for _ in (root / "configs").glob("*.json"))
    print(f"validated {config_count} configurations and {manifest_count} manifests")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
