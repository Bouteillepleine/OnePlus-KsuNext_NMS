import glob, json, os, re, subprocess, sys

E = lambda k, d="": os.environ.get(k) or d
ART = "downloaded-artifacts"
ORYON_BRANCHES = {"nms/sm8750", "nms/sm8850", "nms/sm8845"}
AFDO_BRANCHES = ORYON_BRANCHES | {"nms/mt6991", "nms/sm8735", "nms/mt6789", "nms/mt6993", "nms/art"}
ROOT = E("RN_ROOT_NAME", "KernelSU")
BASE = "%s/%s" % (E("GITHUB_SERVER_URL", "https://github.com"), E("GITHUB_REPOSITORY"))
DL = "%s/releases/download/%s" % (BASE, E("NEW_TAG"))
DOC_REF = E("NEW_TAG") or E("GITHUB_REF_NAME", "master")
KF = "https://github.com/fatalcoder524/KernelFlasher/releases"
KMI = (os.environ.get("RN_KMI") or "").lower() == "true"

ICONS = [("susfs", "🧷 SUSFS"), ("nms", "🫥 NoMount"), ("vpnhide", "🕵️ VPNHide"), ("hmbird", "🐦 HMBIRD"),
         ("bbr", "🚀 BBR"), ("bbg", "🛡️ BBG"), ("ttl", "🌐 TTL"), ("ip_set", "🧱 IP_SET & IPv6 NAT"),
         ("unicode", "🔧 Unicode Fix"), ("ds", "💻 Droidspaces"), ("ntsync", "🔃 NTSync"), ("bore", "🧠 BORE"),
         ("adios", "💾 ADIOS"), ("afdo", "📈 AutoFDO"), ("mlgo", "🤖 MLGO"), ("oryon", "🐉 Oryon"), ("opt", "⚡ Opt")]

T = {
    "en": {"susfs_off": "off", "cve": "CVE fixes", "list": "list", "sched": "Schedulers",
           "bore_off": "BORE (off until `sched_bore` = 1)", "adios": ", default I/O scheduler",
           "every": "On every kernel", "every_v": "WireGuard · KMI check vs stock (result in each build's summary)",
           "opt": "Optimisation", "opt_v": "%s · per-device codegen in the 📈 🤖 🐉 icons", "notes": "feature notes",
           "debug": "Debug", "debug_v": "`debug_<device>.zip` per device in the Assets (vmlinux, System.map, Module.symvers)",
           "commit": "Commit",
           "mgr": "Manager. Install this one, and don't let it update itself past this kernel",
           "spoof": "Same manager under a random package name", "one": ". Install one of the two",
           "nomgr": "Manager | Not attached: no upstream build matches driver %s. Take one built for it from [%s releases](%s)",
           "nms": "NoMount Suite, optional. One metamodule at a time",
           "rk": "Re-Kernel module for app freezers, one per device: pick the one named like your kernel ZIP",
           "sum": "SHA256 of every file", "file": "| File | What it is |"},
    "zh": {"susfs_off": "关闭", "cve": "CVE 修复", "list": "列表", "sched": "调度器",
           "bore_off": "BORE（`sched_bore` = 1 前关闭）", "adios": "，默认 I/O 调度器",
           "every": "所有内核", "every_v": "WireGuard · 对比原厂的 KMI 检查（结果见各构建摘要）",
           "opt": "优化", "opt_v": "%s · 各机型代码生成见 📈 🤖 🐉 图标", "notes": "功能说明",
           "debug": "调试", "debug_v": "每个机型一个 `debug_<device>.zip`（vmlinux、System.map、Module.symvers）",
           "commit": "提交",
           "mgr": "管理器。请安装此版本，并且不要让它自动更新到超出本内核的版本",
           "spoof": "同一管理器，使用随机包名", "one": "。二选一安装",
           "nomgr": "管理器 | 未附带：没有与驱动 %s 匹配的上游构建，请从 [%s Releases](%s) 获取与之匹配的版本",
           "nms": "NoMount Suite，可选。同一时间只能启用一个元模块",
           "rk": "Re-Kernel 模块（用于应用冻结工具），每个机型一个：选择与内核 ZIP 机型同名的那个",
           "sum": "所有文件的 SHA256", "file": "| 文件 | 说明 |"},
}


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
    return " · [%s](%s/blob/%s/%s)" % (text, BASE, DOC_REF, path) if os.path.exists(path) else ""


def mlgo_clang(c):
    if c.get("zyc_compiler"):
        return True
    m = re.search(r"clang-r(\d+)", c.get("c_compiler") or "")
    return bool(m) and int(m.group(1)) >= 510928


def build_rows(lang, ver):
    t = T[lang]
    ref, sha = E("RN_KSU_REF"), E("RN_KSU_RESOLVED_HASH")
    rootv = ("`%s`" % ref) if re.fullmatch(r"[0-9a-f]{40}", ref) else "`%s` @ `%s`" % (ref, sha[:8] or "?")
    mod, cves = E("MOD_VER"), E("RN_CVE_COUNT")
    nm = E("RN_NOMOUNT_REF")
    nm = " @ [`%s`](https://github.com/Bouteillepleine/NoMount-Suite/commit/%s)" % (nm[:7], nm) if nm else ""
    rows = ["| | |", "|---|---|", "| %s | %s · %s |" % (ROOT, rootv, ver),
            "| NoMount | %s%s |" % (E("NOMOUNT_VERSION") + nm, " · Suite " + mod if mod else ""),
            "| SUSFS | %s |" % (E("SUSFS_VER") or t["susfs_off"])]
    if cves:
        rows.append("| %s | %s · %s%s |" % (t["cve"], cves, E("RN_CVE_PER"), doc("docs/cve.md", t["list"])))
    sched = []
    if on(E("RN_ENABLE_BORE")):
        sched.append("BORE" if on(E("RN_BORE_DEFAULT_ON")) else t["bore_off"])
    if on(E("RN_ENABLE_ADIOS")):
        sched.append(("ADIOS " + E("RN_ADIOS_VER")).strip() + t["adios"])
    if sched:
        rows.append("| %s | %s |" % (t["sched"], " · ".join(sched)))
    rows += ["| %s | %s |" % (t["every"], t["every_v"]),
             "| %s | %s%s |" % (t["opt"], t["opt_v"] % E("RN_OPTIMIZE_LEVEL", "O2"), doc("docs/features.md", t["notes"]))]
    if on(E("RN_DEBUG")):
        rows.append("| %s | %s |" % (t["debug"], t["debug_v"]))
    date = E("RN_RUN_DATE") or subprocess.run(["date", "-u", "+%Y-%m-%d %H:%M UTC"], capture_output=True, text=True).stdout.strip()
    built = E("GITHUB_SHA")
    kp = E("RN_PATCHES_REF")
    kp = " · kernel_patches [`%s`](https://github.com/Bouteillepleine/kernel_patches/commit/%s)" % (kp[:7], kp) if kp else ""
    rows.append("| %s | [`%s`](%s/commit/%s)%s · %s |" % (t["commit"], built[:7], BASE, built, kp, date))
    return rows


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
        br, kver = c.get("branch", ""), str(c.get("kernel_version", ""))
        f = {"susfs": bool(susfs), "nms": on(c.get("NMS")), "vpnhide": on(c.get("vpnhide")), "hmbird": on(c.get("hmbird")),
             "bbr": on(c.get("bbr")) or on(c.get("bbr3")), "bbg": on(c.get("bbg")), "ttl": on(c.get("ttl")),
             "ip_set": on(c.get("ip_set")), "unicode": on(c.get("unicode")), "ds": on(c.get("ds")),
             "ntsync": on(c.get("ntsync")), "bore": on(E("RN_ENABLE_BORE")), "adios": on(E("RN_ENABLE_ADIOS")),
             "afdo": on(E("RN_ENABLE_AFDO")) and kver != "6.6" and br in AFDO_BRANCHES,
             "mlgo": on(E("RN_ENABLE_MLGO")) and mlgo_clang(c), "oryon": br in ORYON_BRANCHES,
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
    ver = devs[0]["ver"]
    cves = E("RN_CVE_COUNT")
    cl = E("RN_CHANGELOG")
    cl = cl if cl and os.path.exists(cl) and os.path.getsize(cl) else ""
    cl_zh = re.sub(r"\.md$", ".zh.md", cl) if cl else ""
    cl_zh = cl_zh if cl_zh and os.path.exists(cl_zh) and os.path.getsize(cl_zh) else ""
    note = subprocess.run([sys.executable, ".github/scripts/firmware_note.py"] + fw, capture_output=True, text=True).stdout.strip()
    readme_zh = "%s/blob/%s/README_zh.md" % (BASE, DOC_REF) if os.path.exists("README_zh.md") else BASE + "#readme"

    UNAME = "%s/blob/%s/docs/uname.md" % (BASE, DOC_REF)
    out = ["# " + E("RELEASE_TITLE"), ""]
    out += ["%s: %s root, %sBORE and ADIOS, BBRv3%s. "
            "NoMount is built in and stays off until you install its module." %
            ("One kernel per KMI for OnePlus phones and tablets on OxygenOS and ColorOS 16 and 17" if KMI else
             "OnePlus kernels for OxygenOS and ColorOS 16 and 17",
             ROOT, "SUSFS, " if susfs else "", " and %s critical CVE fixes" % cves if cves else ""), ""]
    out += ["> [!WARNING]", "> A custom kernel can break hardware key attestation (Google Wallet, Play Integrity STRONG, "
            "some banking apps). Back up your stock `boot.img`.", ""]
    out += ["| ⬇️ Download | 📲 Install |", "|---|---|",
            ("| Your KMI's `AK3_…zip` from **Downloads**<br>One manager APK from **Other files** "
             "| 1. Pick the kernel whose `uname -r` matches yours<br>2. Flash the ZIP with [Kernel Flasher](%s)<br>3. Install the manager APK"
             "<br>4. Reboot<br>5. Set your stock banner with `ksu_susfs set_uname` ([per-device strings](%s))<br>Details: [README](%s#readme) |"
             % (KF, UNAME, BASE)) if KMI else
            "| Your device's `AK3_…zip` from **Downloads**<br>One manager APK from **Other files** "
            "| 1. Flash the ZIP with [Kernel Flasher](%s)<br>2. Install the manager APK<br>3. Reboot<br>Details: [README](%s#readme) |"
            % (KF, BASE), ""]

    zh = ["<details>", "<summary><b>简体中文</b></summary>", "",
          "%s：%s root、%sBORE 与 ADIOS、BBRv3%s。内核内置 NoMount，未安装其模块时不会启用。"
          % ("每个 KMI 一个内核，适用于运行 OxygenOS 与 ColorOS 16、17 的一加手机与平板" if KMI else "一加内核，适用于 OxygenOS 与 ColorOS 16、17", ROOT, "SUSFS、" if susfs else "", "，以及 %s 个高危 CVE 修复" % cves if cves else ""), "",
          "> ⚠️ 自定义内核可能导致硬件密钥认证失效（Google Wallet、Play Integrity STRONG、部分银行应用）。刷入前请备份原厂 `boot.img`。", "",
          "| ⬇️ 下载 | 📲 安装 |", "|---|---|",
          ("| 从 **Downloads** 选择你 KMI 的 `AK3_…zip`<br>从下方「其他文件」选择一个管理器 APK "
           "| 1. 选择与你的 `uname -r` 匹配的内核<br>2. 用 [Kernel Flasher](%s) 刷入 ZIP<br>3. 安装管理器 APK<br>4. 重启"
           "<br>5. 用 `ksu_susfs set_uname` 设置原厂版本信息（[各机型字符串](%s)）<br>详见：[中文 README](%s) |" % (KF, UNAME, readme_zh)) if KMI else
          "| 从 **Downloads** 选择你机型的 `AK3_…zip`<br>从下方「其他文件」选择一个管理器 APK "
          "| 1. 用 [Kernel Flasher](%s) 刷入 ZIP<br>2. 安装管理器 APK<br>3. 重启<br>详见：[中文 README](%s) |" % (KF, readme_zh), ""]
    if cl_zh:
        zh += ["### 📝 更新内容", "", open(cl_zh, encoding="utf-8").read().strip(), ""]
    if note:
        zh += ["### 🔁 同固件内核", "", "见上方英文表格：表中内核的 `uname -r` 与原厂固件一致，Play Integrity 保持通过。", ""]
    zh += ["### 🧰 其他文件", "", "<!--OTHER_FILES_ZH-->", "", "### 🔧 构建", ""] + build_rows("zh", ver) + ["", "</details>", ""]
    out += zh

    if cl:
        out += ["## 📝 What changed", "", open(cl, encoding="utf-8").read().strip(), ""]
    if note:
        out += [note, ""]
    out += ["## 🧰 Other files", "", "<!--OTHER_FILES-->", ""]
    out += ["## 📦 Downloads (%d)" % n, "", "<details>", "<summary>Pick your device</summary>", "",
            "**Feature key:** " + " · ".join(i for _, i in ICONS if i in used), "",
            "| Model | Kernel Version | Must match your `uname -r` | Features |", "|---|---|---|---|"] + rows + ["", "</details>", ""]
    out += ["## 🔧 Build", ""] + build_rows("en", ver) + [""]
    out += ["Credits and full docs: [README](%s#readme)." % BASE]
    return "\n".join(out) + "\n"


def file_rows(lang):
    t = T[lang]
    apks = sorted(os.path.basename(a) for a in glob.glob("managers/*.apk"))
    rows = [t["file"], "|---|---|"]
    both = any("spoofed" in a for a in apks) and any("spoofed" not in a for a in apks)
    for a in sorted(apks, key=lambda a: "spoofed" in a):
        what = (t["spoof"] + (t["one"] if both else "")) if "spoofed" in a else t["mgr"]
        rows.append("| [%s](%s/%s) | %s |" % (a, DL, a, what))
    if not apks:
        v = (zips() or [{"ver": "?"}])[0]["ver"]
        rows.append("| " + t["nomgr"] % (v, ROOT, E("RN_MGR_RELEASES")) + " |")
    ma = E("MOD_ASSET")
    if ma:
        url = "%s/%s" % (DL, ma) if on(E("MOD_MIRRORED")) else E("MOD_URL")
        rows.append("| [%s](%s) | %s |" % (ma, url, t["nms"]))
    if glob.glob(ART + "/ReKernel_*.zip"):
        rows.append("| `ReKernel_<device>_….zip` | %s |" % t["rk"])
    if os.path.exists("00_CHECKSUMS.txt"):
        rows.append("| [00_CHECKSUMS.txt](%s/00_CHECKSUMS.txt) | %s |" % (DL, t["sum"]))
    return "\n".join(rows)


def other_files(path):
    t = open(path, encoding="utf-8").read()
    t = t.replace("<!--OTHER_FILES-->", file_rows("en")).replace("<!--OTHER_FILES_ZH-->", file_rows("zh"))
    open(path, "w", encoding="utf-8").write(t)
    print(t)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--other-files":
        other_files(sys.argv[2])
    else:
        sys.stdout.write(notes())
