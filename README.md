<div align="center">

# OnePlus · KernelSU Next · NoMount · SuSfS 2.4.0

### A custom OnePlus kernel + a **mountless** hiding add-on

**English** | [简体中文](README_zh.md)

*Automated AnyKernel3 builds for dozens of OnePlus models, with `KernelSU Next` root and **NoMount** hookless VFS redirection baked in.*

[![Latest Release](https://img.shields.io/github/v/release/Bouteillepleine/OnePlus-KsuNext_NMS?style=for-the-badge&logo=github&label=Latest%20Release&color=6C4AB6)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Bouteillepleine/OnePlus-KsuNext_NMS/total?style=for-the-badge&logo=icloud&logoColor=white&label=Downloads&color=2E8B57)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases)
[![Build](https://img.shields.io/github/actions/workflow/status/Bouteillepleine/OnePlus-KsuNext_NMS/build-kernel-release.yml?style=for-the-badge&logo=githubactions&logoColor=white&label=Build)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/actions)
[![Stars](https://img.shields.io/github/stars/Bouteillepleine/OnePlus-KsuNext_NMS?style=for-the-badge&logo=github&color=E3B341)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/stargazers)

**Based on [WildKernels/OnePlus_KernelSU_SUSFS](https://github.com/WildKernels/OnePlus_KernelSU_SUSFS)**

</div>

> [!WARNING]
> A custom kernel can disable hardware key-attestation, so **Google Wallet** tap-to-pay, Play Integrity **STRONG**, and some banking apps may stop working. Unlocking the bootloader **wipes your data**. Back up your stock `boot.img` first. Flash at your own risk.

---

## A kernel plus an add-on

Every release contains two things. Flash the kernel first, then add NoMount Suite on top.

|  | The kernel, built here | NoMount Suite, the add-on |
|---|---|---|
| **What it is** | AnyKernel3 ZIP (`AK3_<device>_…zip`) with `KernelSU Next` root and `CONFIG_NOMOUNT=y` compiled in | `00_NoMount-Module-vX.Y.Z.zip`, the metamodule that switches NoMount **on** |
| **Where it comes from** | This repo's GitHub Actions, one ZIP per device | The separate **[NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite)**, attached to each release as an add-on (sorted to the top of the Assets list) |
| **How you install it** | Flash with **Kernel Flasher** or **KernelSU Next Manager** | **KernelSU Next Manager → Modules → Install from storage** |
| **Get it now** | [⬇️ Latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest) | [⬇️ Latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest). It's at the top of the Assets list |

> [!IMPORTANT]
> **The kernel on its own does nothing visible.** NoMount is *compiled in* but stays **dormant** until the **NoMount Suite** module activates it. NoMount Suite is the part that carries your injection rules, the WebUI, and the spoofing. Think of it like a Magisk/KSU module. **You need both.**

## SUSFS (v2.4.0)

Every kernel has **SUSFS** compiled in, patched from [simonpunk/susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu)
at build time (the version is in the release notes and the build summary).

The `susfs_ref` workflow input picks the susfs4ksu ref: `auto` follows the gki branch of each device,
a 40-char SHA pins a release, empty builds without SUSFS. No `.ko` and no loader module ride along.

Every SUSFS release from `v1.5.8` to `v2.4.0` is accepted — each has a fix set in
[`kernel_patches/next/susfs_fix_patches`](https://github.com/Bouteillepleine/kernel_patches/tree/main/next/susfs_fix_patches).
A newer one fails the build rather than producing a half-patched kernel, so pin `susfs_ref`
if `auto` moves ahead of this repo.

---

## Why NoMount

Most hiding solutions mount something, an `overlayfs` or a bind mount, to swap files in.
Every mount is a line in `/proc/mounts` and an `st_dev` mismatch a detector can read.

NoMount serves your modules with no mounts at all. It's a hookless, per-inode VFS
redirection inside the kernel:

- **Nothing in the mount table.** No overlay, no bind mounts.
- **Per-app, per-file.** Redirect only the files you pick, only for the UIDs you pick.
- **Nothing to catch.** You can't be caught hiding a mount that never existed.
- **Driven from the WebUI.** Rules, per-app hiding and health checks, inside your manager.

<table>
  <tr>
    <td align="center"><a href="https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/blob/master/docs/screenshots/status.jpg"><img src="https://raw.githubusercontent.com/Bouteillepleine/OnePlus-KsuNext_NMS/master/docs/screenshots/status.jpg" width="155" alt="Status"></a></td>
    <td align="center"><a href="https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/blob/master/docs/screenshots/hiding.jpg"><img src="https://raw.githubusercontent.com/Bouteillepleine/OnePlus-KsuNext_NMS/master/docs/screenshots/hiding.jpg" width="155" alt="Hiding"></a></td>
    <td align="center"><a href="https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/blob/master/docs/screenshots/rules.jpg"><img src="https://raw.githubusercontent.com/Bouteillepleine/OnePlus-KsuNext_NMS/master/docs/screenshots/rules.jpg" width="155" alt="Rules"></a></td>
    <td align="center"><a href="https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/blob/master/docs/screenshots/diagnostics.jpg"><img src="https://raw.githubusercontent.com/Bouteillepleine/OnePlus-KsuNext_NMS/master/docs/screenshots/diagnostics.jpg" width="155" alt="Checks"></a></td>
    <td align="center"><a href="https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/blob/master/docs/screenshots/duckdetector.jpg"><img src="https://raw.githubusercontent.com/Bouteillepleine/OnePlus-KsuNext_NMS/master/docs/screenshots/duckdetector.jpg" width="155" alt="Duck Detector"></a></td>
  </tr>
  <tr>
    <td align="center"><sub><b>Status</b></sub></td>
    <td align="center"><sub><b>Hiding</b></sub></td>
    <td align="center"><sub><b>Rules</b></sub></td>
    <td align="center"><sub><b>Checks</b></sub></td>
    <td align="center"><sub><b>Duck Detector</b></sub></td>
  </tr>
</table>

<sub>Tap a screenshot to enlarge.</sub>

---

## What else is in the kernel

- **KernelSU Next**, kernel-level root.
- **AutoFDO**, profile-guided codegen using the AOSP profile matched to each kernel sublevel.
- **MLGO register allocation**, ML-guided allocation on targets whose toolchain ships the model.
- **BORE** (Burst-Oriented Response Enhancer), a scheduler that favours low-burst interactive
  tasks. On by default; `sched_bore` in `/proc/sys/kernel` turns it off at runtime without a
  reboot.
- **ADIOS** (Adaptive Deadline I/O Scheduler), the default I/O scheduler: 4.0.0-rc1 on 6.12,
  3.1.9 on 5.10 to 6.6. On by default; untick `enable_adios` to build without it, or write
  `mq-deadline` to `/sys/block/<dev>/queue/scheduler` to switch back at runtime.
- **BBRv3 and ECN** for TCP.
- **WireGuard**, built into the kernel.
- **IP sets and IPv6 NAT**, and the netfilter **TTL target**.
- **sched_ext**, the extensible scheduler framework, on kernels that carry it, with
  HMBIRD on the targets that support it.
- A **Unicode** fix patch.

<details>
<summary><b>📊 ADIOS vs mq-deadline</b> — measured on a OnePlus 15 (click to expand)</summary>

ADIOS 4.0.0-rc1 against the stock mq-deadline on the same kernel (OnePlus 15, 6.12.69), with the
scheduler switched at runtime. Rounds alternate the two schedulers, so drift and heat land on both.

| | ADIOS | mq-deadline | Change |
|---|---:|---:|---:|
| **Cold app launch, background write** (sum of 7 medians) | **9,256 ms** | 16,352 ms | **−43%** |
| YouTube | 1,826 ms | 4,716 ms | −61% |
| Calendar | 815 ms | 1,804 ms | −55% |
| Gallery | 923 ms | 2,043 ms | −55% |
| Chrome | 1,020 ms | 1,908 ms | −47% |
| Settings | 1,366 ms | 1,980 ms | −31% |
| Gmail | 1,478 ms | 2,026 ms | −27% |
| Play Store | 1,828 ms | 1,875 ms | −3% |
| **Cold app launch, no load** (sum of 7 medians) | 2,651 ms | 2,607 ms | +2% (noise) |
| **Direct read, background write**, median | **1,480 ms** | 1,876 ms | **−21%** |
| Direct read, background write, p90 | **1,887 ms** | 3,501 ms | **−46%** |
| Direct read, background write, worst | **2,100 ms** | 4,241 ms | **−50%** |
| **Direct read, no load**, median | 209 ms | 214 ms | same |
| Background writer, during launches | 246 MB/s | 272 MB/s | −10% |
| Background writer, during reads | 419 MB/s | 320 MB/s | +31% |

- **Cold launch:** app force-stopped and page cache dropped before each launch, `am start -W` total
  time, 7 apps × 6 rounds per scheduler under write load (4 rounds with no load). ADIOS was faster
  in 34 of 42 pairs (sign test p < 0.001).
- **Direct read:** 4,096 × 4 KiB `O_DIRECT` reads per sample, 30 samples per scheduler under write
  load (18 with no load). ADIOS was faster in 22 of 30 pairs (p = 0.016).
- **Background write:** `dd` writing 1 GiB to `/data`, then `sync`, in a loop.
- With no load the two are within noise (p = 0.08 for launches, p = 0.48 for reads).
- 6.12 builds use ADIOS 4.0.0-rc1; the 5.10 to 6.6 builds carry ADIOS 3.1.9, which was not measured here.

</details>

<details>
<summary><b>🛡️ Security backports</b> — 23 critical upstream CVE fixes (click to expand)</summary>

<!-- generated by .github/scripts/cve_table.py from kernel_patches/common/cve; regenerate when the series changes -->

Bugs exploited in the wild, app-reachable use-after-frees (binder, futex, af_unix, epoll, timers,
pipe, memfd), remote TCP and IP-fragment bugs, and an exFAT bug reachable from a plugged-in drive.
Fixes per kernel: 5.10: **9** · 5.15: **13** · 6.1: **18** · 6.6: **19** · 6.12: **17**. Each kernel applies only the fixes its source still lacks; the build
log lists the result per CVE.

| CVE | Fix | Kernels |
|---|---|---|
| [CVE-2024-50154](https://nvd.nist.gov/vuln/detail/CVE-2024-50154) | tcp/dccp: Don't use timer_pending() in reqsk_queue_unlink(). | 5.10 · 5.15 |
| [CVE-2024-53206](https://nvd.nist.gov/vuln/detail/CVE-2024-53206) | tcp: Fix use-after-free of nreq in reqsk_timer_handler(). | 5.15 · 6.1 |
| [CVE-2025-38236](https://nvd.nist.gov/vuln/detail/CVE-2025-38236) | af_unix: Don't leave consecutive consumed OOB skbs. | 5.15 · 6.1 · 6.6 |
| [CVE-2025-38352](https://nvd.nist.gov/vuln/detail/CVE-2025-38352) | posix-cpu-timers: fix race between handle_posix_cpu_timers() and posix_cpu_timer_del() | 5.15 · 6.1 |
| [CVE-2025-39977](https://nvd.nist.gov/vuln/detail/CVE-2025-39977) | futex: Prevent use-after-free during requeue-PI | 6.1 · 6.6 |
| [CVE-2025-40214](https://nvd.nist.gov/vuln/detail/CVE-2025-40214) | af_unix: Initialise scc_index in unix_add_edge(). | 6.1 · 6.6 |
| [CVE-2026-31554](https://nvd.nist.gov/vuln/detail/CVE-2026-31554) | futex: Require sys_futex_requeue() to have identical flags | 6.12 |
| [CVE-2026-43074](https://nvd.nist.gov/vuln/detail/CVE-2026-43074) | eventpoll: defer struct eventpoll free to RCU grace period | 6.6 · 6.12 |
| [CVE-2026-43499](https://nvd.nist.gov/vuln/detail/CVE-2026-43499) | rtmutex: Use waiter::task instead of current in remove_waiter() | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-53361](https://nvd.nist.gov/vuln/detail/CVE-2026-53361) | af_unix: Set gc_in_progress to true in unix_gc(). | 6.1 · 6.6 · 6.12 |
| [CVE-2026-63808](https://nvd.nist.gov/vuln/detail/CVE-2026-63808) | exfat: fix potential use-after-free in exfat_find_dir_entry() | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-63952](https://nvd.nist.gov/vuln/detail/CVE-2026-63952) | memfd: deny writeable mappings when implying SEAL_WRITE | 6.6 · 6.12 |
| [CVE-2026-64109](https://nvd.nist.gov/vuln/detail/CVE-2026-64109) | af_unix: Fix UAF read of tail->len in unix_stream_data_wait() | 6.6 · 6.12 |
| [CVE-2026-64468](https://nvd.nist.gov/vuln/detail/CVE-2026-64468) | binder: fix UAF in binder_free_transaction() | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-64469](https://nvd.nist.gov/vuln/detail/CVE-2026-64469) | binder: fix UAF in binder_thread_release() | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-64560](https://nvd.nist.gov/vuln/detail/CVE-2026-64560) | posix-cpu-timers: Prevent UAF caused by non-leader exec() race | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-74662](https://nvd.nist.gov/vuln/detail/CVE-2026-74662) | inet: frags: publish queues before arming timer | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-80521](https://nvd.nist.gov/vuln/detail/CVE-2026-80521) | af_unix: Unlink scc_entry in unix_del_edge(). | 6.1 · 6.6 · 6.12 |
| [CVE-2026-90003](https://nvd.nist.gov/vuln/detail/CVE-2026-90003) | futex: Prevent rcuwait use-after-free during requeue PI | 6.1 · 6.6 · 6.12 |
| [CVE-2026-98260](https://nvd.nist.gov/vuln/detail/CVE-2026-98260) | exec: Cleanup POSIX timers right after de_thread() | 6.1 · 6.6 · 6.12 |
| [CVE-2026-98374](https://nvd.nist.gov/vuln/detail/CVE-2026-98374) | tcp: fix use-after-free of retransmit_skb_hint in tcp_send_synack() | 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-98432](https://nvd.nist.gov/vuln/detail/CVE-2026-98432) | ipv4: free inet_opt and ireq_opt after an RCU grace period | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-99203](https://nvd.nist.gov/vuln/detail/CVE-2026-99203) | pipe: preserve existing fasync readers on writer setup failure | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |

</details>

### Opt-in

Set in `configs/`, or at dispatch time for the ones marked as inputs:

- **BBG LSM** (`bbg`).
- **NTSync** (`ntsync`), Win32-style sync primitives.
- **Droidspaces** (`ds`), enables SYSVIPC without breaking the KMI.
- Extra **optimisation patches** (`opt`).
- **-O3** instead of -O2 (`optimize_level` input).
- **Re-Kernel module** (`rekernel_module` input), a per-device KSU module zip. App freezers (NoActive, Freezeit…) freeze background apps to save battery; Re-Kernel tells them when a frozen app gets a binder call, signal or network packet, so it can be woken briefly instead of hanging. Useless without such an app.

---

## Supported devices

One build fans out to dozens of OnePlus models, Android 13 to 16, kernel 5.10 to 6.12.
See the [**latest release**](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest) for the full, per-device list, or browse:

```text
configs/
```

---

## Installation

**Prerequisites:** unlocked bootloader · a backed-up stock `boot.img` · **[Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher/releases)** installed.

1. **Download** the [latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest) and grab **all three**:
   - the **kernel** ZIP matching your exact device / OS / kernel base,
   - the **`00_NoMount-Module-vX.Y.Z.zip`** add-on (top of the Assets list), and
   - one **`KernelSU_Next_…-release.apk`** manager.
2. **Flash the kernel** ZIP with **Kernel Flasher** (or **KernelSU Next Manager**).
3. **Install the manager APK** from this release's Assets. Two are attached and you install **one**:
   the plain package, or the `-spoofed_` build, which is the same app under a randomised package
   name so a scan of installed packages finds no known root manager. Both are the build the
   kernels here were compiled against, which is why they are attached at all: a manager and a
   driver from different builds stop talking to each other.
   > The spoofed package name is randomised per build, so hiding rules that name the manager
   > package need updating after each one.
4. **Add NoMount Suite:** KernelSU Next Manager → **Modules → Install from storage** → select `00_NoMount-Module-…zip`.
   > Already have a metamodule? Remove it and reboot **first**: only one metamodule can be active at a time.
5. **Reboot.**
6. Open **KernelSU Next Manager → NoMount Suite → Open**. The WebUI should show **Active** with your rules.

Safety net: three boots in a row that never finish and NoMount disables itself, so the
fourth comes up without it. Keep your stock `boot.img` handy either way.

---

## Updating and removing

- **Update**: re-flash the kernel ZIP **and** NoMount Suite together (keep them a matched set).
- **After an OTA**: the system update restores the stock kernel; just re-flash the release.
- **Remove**: delete NoMount Suite in KernelSU Next Manager and reboot, then flash a stock boot image (or take an OTA) to drop the custom kernel.

---

## FAQ

**Do I really need the module?** Yes. The kernel ships NoMount dormant and the Suite activates it. No Suite, no hiding.

**Where does the module come from?** It's a **separate add-on**, maintained in the [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite) and attached to each release as `00_NoMount-Module-vX.Y.Z.zip` (named to sort to the top of the Assets).

**Can I keep my current kernel and just flash the module?** No. NoMount must be compiled into the kernel (`CONFIG_NOMOUNT=y`), so use the kernel from this release.

**Will it pass Play Integrity or my bank?** NoMount removes the mount signal. It cannot restore hardware key-attestation, which a custom kernel may break (STRONG, Wallet). Test with your own apps.

---

## Building it yourself

Via GitHub Actions:

```text
Actions → Build and Release OnePlus Kernels → Run workflow
```

Root option:

```json
[{"type":"KSUN","hash":"main"}]
```

> **First run:** enable **Force toolchain sync before build** (auto-on for releases). Required once to populate the toolchain cache.

---

## Links

- [KernelSU Next](https://github.com/KernelSU-Next/KernelSU-Next) · [KernelSU Next Manager releases](https://github.com/KernelSU-Next/KernelSU-Next/releases)
- [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite), the hiding add-on
- [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher)
- [Releases](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases)

---

## Donations

Appreciated, never expected.

- PayPal: [paypal.me/fatalcoder524](https://paypal.me/fatalcoder524)
- DM on Telegram for UPI donations!

## Acknowledgments

- **[NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite)** &amp; all contributors (built on **[maxsteeel/nomount](https://github.com/maxsteeel/nomount)**)
- **KernelSU Next**, the root solution
- **AnyKernel3** by osm0sis and contributors
- **[WildKernels/OnePlus_KernelSU_SUSFS](https://github.com/WildKernels/OnePlus_KernelSU_SUSFS)**, the excellent OnePlus build framework this is forked from
- **OnePlusOSS**, kernel source
- **[BORE](https://github.com/firelzrd/bore-scheduler)** and **[ADIOS](https://github.com/firelzrd/adios)** by Masahito Suzuki (firelzrd)
- **[Re-Kernel](https://github.com/Sakion-Team/Re-Kernel)** by Sakion Team
- Community testers and contributors
---

## License

[GPL-2.0](LICENSE), the same license as the kernel this builds.

Kernel source comes from **OnePlusOSS** (GPL-2.0); the build framework is forked from
**[WildKernels/OnePlus_KernelSU_SUSFS](https://github.com/WildKernels/OnePlus_KernelSU_SUSFS)**.
The **NoMount Suite** add-on is a separate project; see [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite) for its own license.
