import re, sys

# Each argument: uname banner|kernel_version|zip model|covers ("-" if unset).
# A firmware is a banner that a newer kernel reports; every zip with that banner is listed.


def name(model):
    out = []
    for p in re.sub(r"^OP-?", "", model).split("-"):
        if re.fullmatch(r"\d+pro", p, re.I):
            out.append(p[:-3] + " Pro")
        elif re.fullmatch(r"\d+r", p):
            out.append(p[:-1] + "R")
        elif p.isalpha() and p != "CE":
            out.append(p.capitalize())
        else:
            out.append(p)
    return " ".join(out)


def ver(k):
    return tuple(int(x) for x in re.findall(r"\d+", k))


rows = [a.split("|") for a in sys.argv[1:]]
for rel in sorted({r[0] for r in rows if r[0].split("-")[0] != r[1].split("-")[-1]}):
    fw = rel.split("-")[0]
    zips = {}
    for _, kernel, model, covers in (r for r in rows if r[0] == rel):
        names = [n.removeprefix("OnePlus ") for n in covers.split(", ")] if covers != "-" else [name(model)]
        zips.setdefault(model, (names, set()))[1].add(kernel)
    print(f"## 🔁 {fw} firmware")
    print()
    print(f"Every kernel below shows `uname -r` as `{rel}`, so Play Integrity stays green.")
    print()
    print("| Devices | Zip | Kernels |")
    print("|---|---|---|")
    for model, (names, kernels) in sorted(zips.items(), key=lambda z: (-len(z[1][0]), z[0])):
        ks = ", ".join(f"`{k}`" for k in sorted(kernels, key=ver))
        print(f"| OnePlus {', '.join(names)} | `AK3_{model}_…` | {ks} |")
    print()
