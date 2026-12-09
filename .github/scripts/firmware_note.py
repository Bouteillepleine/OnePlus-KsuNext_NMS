import re, sys

# Each argument: stock_release|kernel_version|zip model|covers ("-" if unset)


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


def join(items, last):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + last + items[-1]


def ver(k):
    return tuple(int(x) for x in re.findall(r"\d+", k))


rows = [a.split("|") for a in sys.argv[1:]]
for rel in sorted({r[0] for r in rows}):
    fw = rel.split("-")[0]
    mine = [r for r in rows if r[0] == rel]
    kernels = [f"`{k}`" for k in sorted({r[1] for r in mine}, key=ver)]
    zips = {}
    for _, _, model, covers in mine:
        zips[model] = [n.removeprefix("OnePlus ") for n in covers.split(", ")] if covers != "-" else [name(model)]
    clauses = []
    for i, (model, names) in enumerate(sorted(zips.items(), key=lambda z: (-len(z[1]), z[0]))):
        who = ("The OnePlus " if i == 0 else "the ") + join(names, " and ")
        clauses.append(f"{who} {'share' if len(names) > 1 else 'uses'} `AK3_{model}_…`")
    print()
    print("> [!NOTE]")
    print(f"> **{fw} firmware**")
    print(">")
    print(f"> On `{fw}` firmware you can also flash our {join(kernels, ' or ')} kernel: `uname -r` still shows `{rel}`, which keeps Play Integrity green. {'; '.join(clauses)}.")
