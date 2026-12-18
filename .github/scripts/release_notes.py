import glob, json, os, re, subprocess, sys

E = lambda k, d="": os.environ.get(k) or d
ART = "downloaded-artifacts"
ROOT = E("RN_ROOT_NAME", "KernelSU")
BASE = "%s/%s" % (E("GITHUB_SERVER_URL", "https://github.com"), E("GITHUB_REPOSITORY"))
DL = "%s/releases/download/%s" % (BASE, E("NEW_TAG"))
KF = "https://github.com/fatalcoder524/KernelFlasher/releases"

ICONS = [("susfs", "🧷 SUSFS"), ("nms", "🫥 NoMount"), ("vpnhide", "🕵️ VPNHide"), ("hmbird", "🐦 HMBIRD"),
         ("bbr", "🚀 BBR"), ("bbg", "🛡️ BBG"), ("ttl", "🌐 TTL"), ("ip_set", "🧱 IP_SET & IPv6 NAT"),
         ("unicode", "🔧 Unicode Fix"), ("ds", "💻 Droidspaces"), ("ntsync", "🔃 NTSync"), ("bore", "🧠 BORE"),
         ("adios", "💾 ADIOS"), ("afdo", "📈 AutoFDO"), ("mlgo", "🤖 MLGO"), ("oryon", "🐉 Oryon"), ("opt", "⚡ Opt")]


def on(v):
    return v is True or str(v).lower() == "true"


def zips():
    out = []
    for f in sorted(glob.glob(ART + "/AK3_*.zip")):
        z = os.path.basename(f)[:-4]
        p = z[4:].split("_")
        out.append({"zip": z, "model": p[0], "kv": p[1] if len(p) > 1 else "", "ver": p[3] if len(p) > 3 else ""})
    return out


def doc(path, text):
    return " · [%s](%s/blob/%s/%s)" % (text, BASE, E("GITHUB_REF_NAME", "master"), path) if os.path.exists(path) else ""


def codegen(z):
    d = {}
    try:
        for l in open("%s/%s.codegen" % (ART, z)):
            k, _, v = l.strip().partition("=")
            d[k] = on(v)
    except OSError:
        pass
    return d


def notes():
    matrix = json.load(open(ART + "/matrix.json"))
    by = {c.get("model"): c for c in matrix}
    devs = zips()
    if not devs:
        sys.exit("no AK3 zips")
    susfs = E("SUSFS_VER")
    rows, fw, used = [], [], set()
    for d in sorted(devs, key=lambda d: d["model"] + "_" + d["kv"]):
        full_kv = d["kv"].split("-", 1)[-1]
        c = by.get("%s-%s" % (d["model"], full_kv)) or by.get(d["model"]) or {}
        cg = codegen(d["zip"])
        f = {"susfs": bool(susfs), "nms": on(c.get("NMS")), "vpnhide": on(c.get("vpnhide")), "hmbird": on(c.get("hmbird")),
             "bbr": on(c.get("bbr")) or on(c.get("bbr3")), "bbg": on(c.get("bbg")), "ttl": on(c.get("ttl")),
             "ip_set": on(c.get("ip_set")), "unicode": on(c.get("unicode")), "ds": on(c.get("ds")),
             "ntsync": on(c.get("ntsync")), "bore": on(E("RN_ENABLE_BORE")), "adios": on(E("RN_ENABLE_ADIOS")),
             "afdo": cg.get("afdo", False), "mlgo": cg.get("mlgo", False), "oryon": cg.get("oryon", False),
             "opt": on(c.get("opt"))}
        icons = [i for k, i in ICONS if f[k]]
        used.update(icons)
        cell = "<br>".join("   ".join(icons[i:i + 4]) for i in range(0, len(icons), 4)) or "–"
        covers = c.get("covers") or "-"
        link = "[%s](%s/%s.zip)" % (d["model"], DL, d["zip"]) + ("<br><sub>%s</sub>" % covers if covers != "-" else "")
        banner = "%s-%s-%s" % (full_kv, d["kv"].split("-")[0], c["uname"]) if c.get("uname") else "n/a"
        if c.get("stock_release") and c.get("stock_release") != "-":
            banner = c["stock_release"]
        if banner != "n/a":
            fw.append("%s|%s|%s|%s" % (banner, d["kv"], d["model"], covers))
        rows.append("| %s | %s | `%s` | %s |" % (link, d["kv"], banner, cell))

    n = len(devs)
    out = ["# " + E("RELEASE_TITLE"), ""]
    cves = E("RN_CVE_COUNT")
    out += ["OnePlus kernels for OxygenOS and ColorOS 16 and 17: %s root, %sBORE and ADIOS, BBRv3%s. "
            "NoMount is built in and stays off until you install its module." %
            (ROOT, "SUSFS, " if susfs else "", " and %s critical CVE fixes" % cves if cves else ""), ""]
    out += ["> [!WARNING]", "> A custom kernel can break hardware key attestation (Google Wallet, Play Integrity STRONG, "
            "some banking apps). Back up your stock `boot.img`.", ""]
    out += ["| ⬇️ Download | 📲 Install |", "|---|---|",
            "| Your device's `AK3_…zip` from [Downloads](#-downloads-%d)<br>One manager APK from [Other files](#-other-files) "
            "| 1. Flash the ZIP with [Kernel Flasher](%s)<br>2. Install the manager APK<br>3. Reboot<br>Details: [README](%s#readme) |"
            % (n, KF, BASE), ""]
    cl = E("RN_CHANGELOG")
    if cl and os.path.getsize(cl):
        out += ["## 📝 What changed", "", open(cl, encoding="utf-8").read().strip(), ""]
    note = subprocess.run([sys.executable, ".github/scripts/firmware_note.py"] + fw, capture_output=True, text=True).stdout.strip()
    if note:
        out += [note, ""]
    out += ["## 🧰 Other files", "", "<!--OTHER_FILES-->", ""]
    out += ["## 📦 Downloads (%d)" % n, "", "<details>", "<summary>Pick your device</summary>", "",
            "**Feature key:** " + " · ".join(i for _, i in ICONS if i in used), "",
            "| Model | Kernel Version | Must match your `uname -r` | Features |", "|---|---|---|---|"] + rows + ["", "</details>", ""]

    ref, sha = E("RN_KSU_REF"), E("RN_KSU_RESOLVED_HASH")
    rootv = ("`%s`" % ref) if re.fullmatch(r"[0-9a-f]{40}", ref) else "`%s` @ `%s`" % (ref, sha[:8] or "?")
    rootv += " · " + devs[0]["ver"]
    mod = E("MOD_VER")
    sched = []
    if on(E("RN_ENABLE_BORE")):
        sched.append("BORE" + ("" if on(E("RN_BORE_DEFAULT_ON")) else " (off until `sched_bore` = 1)"))
    if on(E("RN_ENABLE_ADIOS")):
        sched.append(("ADIOS " + E("RN_ADIOS_VER")).strip() + ", default I/O scheduler")
    out += ["## 🔧 Build", "", "| | |", "|---|---|", "| %s | %s |" % (ROOT, rootv),
            "| NoMount | %s%s |" % (E("NOMOUNT_VERSION"), " · Suite " + mod if mod else ""),
            "| SUSFS | %s |" % (susfs or "off")]
    if cves:
        out.append("| CVE fixes | %s · %s%s |" % (cves, E("RN_CVE_PER"), doc("docs/cve.md", "list")))
    if sched:
        out.append("| Schedulers | %s |" % " · ".join(sched))
    out += ["| On every kernel | WireGuard · KMI check vs stock (result in each build's summary) |",
            "| Optimisation | %s · per-device codegen in the 📈 🤖 🐉 icons%s |" % (E("RN_OPTIMIZE_LEVEL", "O2"), doc("docs/features.md", "feature notes"))]
    if on(E("RN_DEBUG")):
        out.append("| Debug | `debug_<device>.zip` per device in the Assets (vmlinux, System.map, Module.symvers) |")
    out += ["| Run | [%s](%s/actions/runs/%s) · %s |" % (E("GITHUB_RUN_ID"), BASE, E("GITHUB_RUN_ID"),
            subprocess.run(["date", "-u", "+%Y-%m-%d %H:%M UTC"], capture_output=True, text=True).stdout.strip()), ""]
    out += ["Credits and full docs: [README](%s#readme)." % BASE]
    return "\n".join(out) + "\n"


def other_files(path):
    t = open(path, encoding="utf-8").read()
    apks = sorted(os.path.basename(a) for a in glob.glob("managers/*.apk"))
    rows = []
    both = any("spoofed" in a for a in apks) and any("spoofed" not in a for a in apks)
    for a in sorted(apks, key=lambda a: "spoofed" in a):
        if "spoofed" in a:
            what = "Same manager under a random package name" + (". Install one of the two" if both else "")
        else:
            what = "Manager. Install this one, and don't let it update itself past this kernel"
        rows.append("| [%s](%s/%s) | %s |" % (a, DL, a, what))
    if not apks:
        v = (zips() or [{"ver": "?"}])[0]["ver"]
        rows.append("| Manager | Not attached: no upstream build matches driver %s. Take one built for it from [%s releases](%s) |"
                    % (v, ROOT, E("RN_MGR_RELEASES")))
    ma = E("MOD_ASSET")
    if ma:
        url = "%s/%s" % (DL, ma) if on(E("MOD_MIRRORED")) else E("MOD_URL")
        rows.append("| [%s](%s) | NoMount Suite, optional. One metamodule at a time |" % (ma, url))
    if glob.glob(ART + "/ReKernel_*.zip"):
        rows.append("| `ReKernel_<device>_….zip` | Re-Kernel module for app freezers, one per device: pick the one named like your kernel ZIP |")
    if os.path.exists("00_CHECKSUMS.txt"):
        rows.append("| [00_CHECKSUMS.txt](%s/00_CHECKSUMS.txt) | SHA256 of every file |" % DL)
    t = t.replace("<!--OTHER_FILES-->", "\n".join(["| File | What it is |", "|---|---|"] + rows))
    open(path, "w", encoding="utf-8").write(t)
    print(t)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--other-files":
        other_files(sys.argv[2])
    else:
        sys.stdout.write(notes())
