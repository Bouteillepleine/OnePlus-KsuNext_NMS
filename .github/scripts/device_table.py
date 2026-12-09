import glob, json, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "configs"
series = ["", "Nord", "Ace", "Turbo", "Pad"]
fixed = {"OP-ACE-5-RACE": "Ace 5 Racing", "OP-NORD-4-CE": "Nord CE4", "OP-OPEN": "Open"}


def name(model):
    if model in fixed:
        return fixed[model]
    parts = re.sub(r"^OP-?", "", model).split("-")
    out = []
    for p in parts:
        if re.fullmatch(r"(MT|SM)\d+", p):
            out.append(f"({p})")
        elif re.fullmatch(r"\d+(pro)", p, re.I):
            out.append(p[:-3] + " Pro")
        elif re.fullmatch(r"\d+r", p):
            out.append(p[:-1] + "R")
        elif p.isalpha() and p != "CE":
            out.append(p.capitalize())
        else:
            out.append(p.upper())
    return re.sub(r"CE (\d)", r"CE\1", " ".join(out))


def key(n):
    head = n.split(" ")[0]
    s = series.index(head) if head in series else 0
    num = re.search(r"\d+", n)
    return (s, int(num.group()) if num else 99, n)


lines = {}
builds = 0
for f in glob.glob(os.path.join(root, "*.json")):
    with open(f) as fh:
        c = json.load(fh)
    # Same set as op_model All: OP16 (A17) stays out until it boots.
    if c.get("os_version") != "A16":
        continue
    builds += 1
    base = re.sub(r"-\d+\.\d+\.\d+$", "", c["model"])
    gki = f"{c['android_version']}-{c['kernel_version']}"
    # A config built once for several devices names them in "covers".
    names = [n.removeprefix("OnePlus ") for n in c["covers"].split(", ")] if c.get("covers") else [name(base)]
    lines.setdefault(gki, set()).update(names)

order = sorted(lines, key=lambda g: tuple(int(x) for x in g.split("-")[1].split(".")), reverse=True)
devices = set().union(*lines.values())
print(f"{len(devices)} devices, {builds} builds.")
print()
print("| Kernel | Devices |")
print("|---|---|")
for g in order:
    print(f"| `{g}` | {', '.join("OnePlus " + n for n in sorted(lines[g], key=key))} |")
