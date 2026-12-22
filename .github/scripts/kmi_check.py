#!/usr/bin/env python3
"""Compare a built kernel's exported symbol CRCs against the tree's GKI ABI.

A vendor module built against the stock kernel carries the CRC of every symbol
it imports; a missing symbol or a changed CRC stops it from loading.

ABI sources: STG text (6.1+: gki/aarch64/abi.stg, android/abi_gki_aarch64.stg)
and libabigail XML (5.10/5.15: android/abi_gki_aarch64.xml).
Built side: Module.symvers or vmlinux.symvers. vmlinux.symvers lacks every symbol a
GKI loadable module exports (bluetooth, can, zsmalloc...), so with it the ABI symbols
that are missing are only listed; CRCs of what vmlinux exports are still judged.

IMPORTS (.github/kmi/<kernel>-gen<N>-<qc|mtk>.tsv) is every kernel symbol the surveyed stock
modules import, with the CRC they want and the sublevels whose firmware imports it. The
ones of SUBLEVEL must be there; a sublevel without surveyed firmware uses the one below.

usage: kmi_check.py ABI SYMVERS IMPORTS SUBLEVEL REPORT
Prints one summary line on stdout; the symbol lists go to REPORT.
Exit 0 when clean, 3 when a symbol is missing or a CRC changed (kmi_benign.tsv
entries excepted) or a stock import is not met, 2 when an input cannot be read or parsed.
"""
import fnmatch
import os
import re
import sys

STG_BLOCK = re.compile(r"^elf_symbol \{\n(.*?)^\}", re.M | re.S)
STG_FIELD = re.compile(r"^\s+(\w+): (.+)$", re.M)
XML_SYMBOL = re.compile(r"<elf-symbol\s([^>]*?)/?>")
XML_ATTR = re.compile(r"(\w[\w-]*)='([^']*)'")


def parse_abi(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    abi = {}
    if path.endswith(".xml"):
        for m in XML_SYMBOL.finditer(text):
            a = dict(XML_ATTR.findall(m.group(1)))
            if a.get("is-defined") == "yes" and a.get("crc", "").startswith("0x") and a.get("name"):
                abi[a["name"]] = int(a["crc"], 16)
    else:
        for m in STG_BLOCK.finditer(text):
            f = dict(STG_FIELD.findall(m.group(1)))
            name = f.get("name", "").strip().strip('"')
            crc = f.get("crc", "").strip()
            if f.get("is_defined", "").strip() == "true" and name and crc.startswith("0x"):
                abi[name] = int(crc, 16)
    return abi


def parse_symvers(path):
    built = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].startswith("0x"):
            built[parts[1]] = int(parts[0], 16)
    return built


def parse_imports(path, sublevel):
    rows = []
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        crc, sym, subs, mod = line.rstrip("\n").split("\t")
        rows.append((sym, int(crc, 16), mod, {int(x) for x in subs.split(",")}))
    known = set().union(*(r[3] for r in rows))
    at = max((x for x in known if x <= sublevel), default=min(known, default=0))
    return [r[:3] for r in rows if at in r[3]], at


def load_benign(model):
    """Symbols whose CRC change or absence is known not to matter for this model (kmi_benign.tsv)."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kmi_benign.tsv")
    out = {}
    if not model or not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        sym, globs, why = (line.rstrip("\n").split("\t") + ["", ""])[:3]
        if any(fnmatch.fnmatchcase(model, g.strip()) for g in globs.split(",")):
            out[sym] = why
    return out


def main():
    if len(sys.argv) != 6:
        print("usage: kmi_check.py ABI SYMVERS IMPORTS SUBLEVEL REPORT", file=sys.stderr)
        return 2
    try:
        abi = parse_abi(sys.argv[1])
        built = parse_symvers(sys.argv[2])
        need, at = parse_imports(sys.argv[3], int(sys.argv[4]))
    except (OSError, ValueError) as e:
        print(f"kmi_check: {e}", file=sys.stderr)
        return 2
    if not abi or not built or not need:
        print(f"kmi_check: nothing parsed (abi={len(abi)} built={len(built)} imports={len(need)})", file=sys.stderr)
        return 2

    vmlinux_only = sys.argv[2].endswith("vmlinux.symvers")
    benign_ok = load_benign(os.environ.get("OP_MODEL", ""))
    absent = sorted(n for n in abi if n not in built)
    allmissing = [] if vmlinux_only else absent
    missing = [n for n in allmissing if n not in benign_ok]
    benign_missing = [n for n in allmissing if n in benign_ok]
    allchanged = sorted((n, abi[n], built[n]) for n in abi if n in built and built[n] != abi[n])
    changed = [c for c in allchanged if c[0] not in benign_ok]
    benign = [c for c in allchanged if c[0] in benign_ok]
    unmet = [(n, c, m) for n, c, m in need if built.get(n) != c]

    lines = [f"ABI: {sys.argv[1]}", f"built: {sys.argv[2]}",
             f"{len(abi)} ABI symbols, {len(built)} exported, "
             + ("missing not judged (vmlinux.symvers), " if vmlinux_only else f"{len(missing)} missing, ")
             + f"{len(changed)} CRC changed",
             f"{len(need)} symbols imported by stock .{at} modules, {len(unmet)} not met"]
    if unmet:
        lines += ["", "stock module imports not met:"] + [
            f"  {n}: {m} wants 0x{c:08x}, built has " + (f"0x{built[n]:08x}" if n in built else "no such symbol")
            for n, c, m in unmet]
    if missing:
        lines += ["", "missing:"] + [f"  {n}" for n in missing]
    if benign_missing:
        lines += ["", "Not exported by stock either (kmi_benign.tsv):"] + [f"  {n}  # {benign_ok[n]}" for n in benign_missing]
    if benign:
        lines += ["", "CRC changed but not used by any stock module (kmi_benign.tsv):"] + [f"  {n}: 0x{a:08x} != 0x{b:08x}  # {benign_ok[n]}" for n, a, b in benign]
    if changed:
        lines += ["", "CRC changed (abi != built):"] + [f"  {n}: 0x{a:08x} != 0x{b:08x}" for n, a, b in changed]
    if vmlinux_only and absent:
        lines += ["", "ABI symbols vmlinux does not export (normally from GKI modules, not judged):"] + [f"  {n}" for n in absent]
    with open(sys.argv[5], "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")

    checked = sum(1 for n in abi if n in built)
    note = f" · {len(benign)} not used ({', '.join(n for n, _, _ in benign)})" if benign else ""
    if benign_missing:
        note += f" · {len(benign_missing)} absent on stock too"
    stock = f"{len(need) - len(unmet)}/{len(need)} stock .{at} module imports met"
    if vmlinux_only:
        print(f"{stock} · {checked}/{len(abi)} ABI symbols in vmlinux · {len(changed)} CRC changed{note} (Image-only: module exports not built)")
    else:
        print(f"{stock} · {len(abi)} ABI symbols · {len(missing)} missing · {len(changed)} CRC changed{note}")
    return 3 if missing or changed or unmet else 0


if __name__ == "__main__":
    sys.exit(main())
