#!/usr/bin/env python3
"""Add the ARM64 erratum 4118414 workaround (CVE-2025-10263) to a tree that lacks it.

usage: add_erratum_4118414.py <kernel source>
The trees differ in which CPU ids they already define, so only the missing ones are added.
"""
import re
import sys
from pathlib import Path

ARM = "ARM_CPU_IMP_ARM"
CPUS = [  # MIDR name, implementer, part name, part number
    ("MIDR_CORTEX_A76AE", ARM, "ARM_CPU_PART_CORTEX_A76AE", "0xD0E"),
    ("MIDR_NEOVERSE_V3AE", ARM, "ARM_CPU_PART_NEOVERSE_V3AE", "0xD83"),
    ("MIDR_C1_ULTRA", ARM, "ARM_CPU_PART_C1_ULTRA", "0xD8C"),
    ("MIDR_C1_PREMIUM", ARM, "ARM_CPU_PART_C1_PREMIUM", "0xD90"),
    ("MIDR_NVIDIA_OLYMPUS", "ARM_CPU_IMP_NVIDIA", "NVIDIA_CPU_PART_OLYMPUS", "0x010"),
    ("MIDR_MICROSOFT_AZURE_COBALT_100", "ARM_CPU_IMP_MICROSOFT",
     "MICROSOFT_CPU_PART_AZURE_COBALT_100", "0xD49"),
]
AFFECTED = """C1_PREMIUM C1_ULTRA CORTEX_A76 CORTEX_A76AE CORTEX_A77 CORTEX_A78 CORTEX_A78AE
CORTEX_A78C CORTEX_A710 CORTEX_X1 CORTEX_X1C CORTEX_X2 CORTEX_X3 CORTEX_X4 CORTEX_X925
NEOVERSE_N1 NEOVERSE_N2 NEOVERSE_V1 NEOVERSE_V2 NEOVERSE_V3 NEOVERSE_V3AE NVIDIA_OLYMPUS
MICROSOFT_AZURE_COBALT_100""".split()
KCONFIG = """config ARM64_ERRATUM_4118414
	bool "Various: Completion of affected memory accesses might not be guaranteed by completion of a TLBI"
	default y
	select ARM64_WORKAROUND_REPEAT_TLBI
	help
	  On affected Arm cores (Cortex-A76 to C1-Ultra), some memory accesses
	  might not be completed by broadcast TLB invalidation.

	  This issue is also known as CVE-2025-10263.

	  If unsure, say Y.

"""


def stop(msg):
    sys.exit(f"::error::erratum 4118414: {msg}")


def insert_before(text, anchor, new, where):
    if text.count(anchor) != 1:
        stop(f"expected one {anchor.strip()!r} in {where}, found {text.count(anchor)}")
    return text.replace(anchor, new + anchor)


def defined(text, name):
    return re.search(rf"^#define[ \t]+{name}\b", text, re.M)


def main():
    root = Path(sys.argv[1]) / "arch/arm64"
    kconfig, cputype, errata = root / "Kconfig", root / "include/asm/cputype.h", root / "kernel/cpu_errata.c"
    k, c, e = kconfig.read_text(), cputype.read_text(), errata.read_text()
    if re.search(r"^config ARM64_ERRATUM_4118414$", k, re.M):
        print("ARM64_ERRATUM_4118414 already in the tree")
        return

    k = insert_before(k, "config CAVIUM_ERRATUM_22375\n", KCONFIG, "Kconfig")

    parts, midrs = "", ""
    if not defined(c, "ARM_CPU_IMP_MICROSOFT"):
        parts += "#define ARM_CPU_IMP_MICROSOFT\t\t0x6D\n"
    for midr, imp, part, number in CPUS:
        if not defined(c, part):
            parts += f"#define {part}\t{number}\n"
        if not defined(c, midr):
            midrs += f"#define {midr} MIDR_CPU_MODEL({imp}, {part})\n"
    for anchor, new in ((r"^#define APM_CPU_PART_\w+", parts), (r"^#define MIDR_THUNDERX\s", midrs)):
        at = re.search(anchor, c, re.M)
        if not at:
            stop(f"{anchor} not found in cputype.h")
        c = c[:at.start()] + new + c[at.start():]
    for cpu in AFFECTED:
        if not defined(c, f"MIDR_{cpu}"):
            stop(f"MIDR_{cpu} is not defined in cputype.h")

    table = re.search(r"^static const struct arm64_cpu_capabilities arm64_repeat_tlbi_list\[\] = \{\n.*?^\};", e, re.M | re.S)
    if not table or not re.search(r"\n\t\{\},?\n\};$", table[0]):
        stop("arm64_repeat_tlbi_list has another layout")
    entry = "#ifdef CONFIG_ARM64_ERRATUM_4118414\n\t{\n\t\tERRATA_MIDR_RANGE_LIST(((const struct midr_range[]) {\n"
    entry += "".join(f"\t\t\tMIDR_ALL_VERSIONS(MIDR_{cpu}),\n" for cpu in AFFECTED)
    entry += "\t\t\t{}\n\t\t})),\n\t},\n#endif\n\t{}\n};"
    e = e[:table.start()] + re.sub(r"\t\{\},?\n\};$", lambda _: entry, table[0]) + e[table.end():]
    e, n = re.subn(r'\.desc = "[^"]*",(\n\t\t\.capability = ARM64_WORKAROUND_REPEAT_TLBI,)',
                   r'.desc = "Broken broadcast TLBI completion",\1', e)
    if n != 1:
        stop("the REPEAT_TLBI capability entry has another layout")

    kconfig.write_text(k)
    cputype.write_text(c)
    errata.write_text(e)
    print("ARM64_ERRATUM_4118414 added (CVE-2025-10263)")


if __name__ == "__main__":
    main()
