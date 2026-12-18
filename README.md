<div align="center">

# OnePlus · KernelSU Next · NMS · SUSFS

Custom kernels for OnePlus phones and tablets: KernelSU Next root, SUSFS, the BORE and ADIOS schedulers, BBRv3 and critical CVE fixes. NoMount (NMS) is built in too, and stays off unless you install its module.

**English** | [简体中文](README_zh.md)

[![Latest Release](https://img.shields.io/github/v/release/Bouteillepleine/OnePlus-KsuNext_NMS?style=for-the-badge&logo=github&label=Latest%20Release&color=6C4AB6)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Bouteillepleine/OnePlus-KsuNext_NMS/total?style=for-the-badge&logo=icloud&logoColor=white&label=Downloads&color=2E8B57)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases)
[![Build](https://img.shields.io/github/actions/workflow/status/Bouteillepleine/OnePlus-KsuNext_NMS/build-kernel-release.yml?style=for-the-badge&logo=githubactions&logoColor=white&label=Build)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/actions)
[![SUSFS](https://img.shields.io/badge/SUSFS-v2.4.0-C2410C?style=for-the-badge)](https://gitlab.com/simonpunk/susfs4ksu)
[![Stars](https://img.shields.io/github/stars/Bouteillepleine/OnePlus-KsuNext_NMS?style=for-the-badge&logo=github&color=E3B341)](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/stargazers)
[![Website](https://img.shields.io/badge/Website-bouteillepleine.github.io-0A7EA4?style=for-the-badge&logo=googlechrome&logoColor=white)](https://bouteillepleine.github.io/)

Based on [WildKernels/OnePlus_KernelSU_SUSFS](https://github.com/WildKernels/OnePlus_KernelSU_SUSFS)

</div>

> [!WARNING]
> A custom kernel can break hardware key attestation: Google Wallet tap-to-pay, Play Integrity STRONG and some banking apps may stop working. Unlocking the bootloader wipes your data. Back up your stock `boot.img` and flash at your own risk.

## What's in a release

- **Kernel**: `AK3_<device>_….zip`, one per build. Flash it with Kernel Flasher.
- **Manager**: `KernelSU_Next_…-release.apk`.
- **NoMount Suite**, optional: `00_NoMount-Module-vX.Y.Z.zip`, first in Assets. See [NoMount Suite](#nomount-suite-optional).

**[Download the latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest)**

## Features

✅ every build · ☑️ some devices · ⚙️ opt-in · – not available

| Feature | 5.10 | 5.15 | 6.1 | 6.6 | 6.12 |
|---|:-:|:-:|:-:|:-:|:-:|
| [KernelSU Next root](https://github.com/KernelSU-Next/KernelSU-Next) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite) | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| [SUSFS v2.4.0](https://gitlab.com/simonpunk/susfs4ksu) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [VPNHide](https://github.com/soranerai/vpnhide_next) | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| [Critical CVE fixes](https://github.com/Bouteillepleine/kernel_patches) | 12 | 16 | 20 | 21 | 19 |
| [BORE CPU scheduler](https://github.com/firelzrd/bore-scheduler) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [ADIOS I/O scheduler](https://github.com/firelzrd/adios) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [BBRv3 and ECN (TCP)](https://github.com/google/bbr) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [WireGuard](https://www.wireguard.com/) | ✅ | ✅ | ✅ | ✅ | ✅ |
| IP sets, IPv6 NAT, TTL target | ✅ | ✅ | ✅ | ✅ | ✅ |
| Unicode fix | ✅ | ✅ | ✅ | ✅ | ✅ |
| KMI check vs stock | ✅ | ✅ | ✅ | ✅ | ✅ |
| [BBG LSM](https://github.com/vc-teahouse/Baseband-guard) | ✅ | ✅ | ✅ | ✅ | ⚙️ |
| HMBIRD scheduler | – | – | – | ✅ | ☑️ |
| [AutoFDO](https://github.com/google/autofdo) | – | – | – | – | ✅ |
| [MLGO register allocation](https://github.com/google/ml-compiler-opt) | – | – | ☑️ | ✅ | ✅ |
| Oryon CPU tuning (`-mcpu=oryon-1`) | – | – | – | ☑️ | ☑️ |
| [NTSync](https://docs.kernel.org/userspace-api/ntsync.html) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [Droidspaces](https://github.com/ravindu644/Droidspaces-OSS/releases) | ✅ | ✅ | ✅ | ✅ | ✅ |
| Extra optimisation patches | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| -O3 build | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| [Re-Kernel module](https://github.com/Sakion-Team/Re-Kernel) | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |

- AutoFDO: 6.12 builds, using the AOSP profile shipped in each kernel tree. Off on 6.6: it bootloops the OnePlus 13 ([BakaSu #55](https://github.com/Bouteillepleine/OnePlus-BakaSu_NMS/issues/55)).
- MLGO: 6.6 and 6.12 builds, and 6.1 on Qualcomm. Qualcomm builds use [our Clang 19.1.2](https://github.com/Bouteillepleine/Clang), which has it built in. The AOSP clangs used for 5.10, 5.15 and MediaTek 6.1 ship without the model.
- Oryon tuning: SM8750, SM8850 and SM8845 builds are compiled for the Snapdragon Oryon cores.
- NTSync: `/dev/ntsync` is a node stock kernels lack, and any app can `stat` it. It has a fixed number, so no other device moves. Turn it off with `"ntsync": false` in a device config.
- Droidspaces: keeps stock device numbering. Turn it off with `"ds": false` in a device config.
- VPNHide: opt-in, off on every device. Hides a VPN from selected apps by filtering the kernel's own answers per UID (`/proc/net/route`, the rtnetlink link and address dumps, `getsockname`, `IP_PKTINFO`, the tc and fib_rule queries), patched in from [soranerai/vpnhide_next_backend](https://github.com/soranerai/vpnhide_next_backend) after SUSFS. **The kernel half hides nothing on its own**: it needs [VPNHide Next](https://github.com/soranerai/vpnhide_next)'s userspace daemon and LSPosed app, and it adds a fixed `/dev/vpnhide_ctrl` node any app can `stat`, so flashing it without the userspace leaves you more detectable, not less. Turn it on with `enable_vpnhide` in the workflow or `"vpnhide": true` in a device config.
- KMI check: each build compares its exported symbol CRCs with the stock kernel's GKI ABI, so a change that would stop vendor modules from loading shows up in the build summary.
- HMBIRD: patched in on 6.6. On 6.12 the stock sched_ext version is kept on devices that ship it.
- ADIOS can be switched off at runtime: write `mq-deadline` to `/sys/block/<dev>/queue/scheduler`. BORE can be switched off on 6.12 through `sched_bore` in `/proc/sys/kernel`; on 5.10, 5.15 and 6.1 it stays on.
- Building it yourself, most ✅ rows can be switched off: `enable_bore`, `enable_adios`, `enable_mlgo`, `enable_afdo` and `susfs_ref` in the workflow, and `bbr3`, `ttl`, `ip_set` and `unicode` in the device config.

<details>
<summary><b>ADIOS vs mq-deadline</b>: 43% faster cold app launches under write load (OnePlus 15)</summary>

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
- Measured on 6.12; the 5.10 to 6.6 builds run the same ADIOS 4.0.0-rc1 source, not measured here.

</details>

<details>
<summary><b>Security backports</b>: 25 critical upstream CVE fixes</summary>

<!-- generated by .github/scripts/cve_table.py from kernel_patches/common/cve; regenerate when the series changes -->

Bugs exploited in the wild, app-reachable use-after-frees (binder, futex, af_unix, epoll, timers,
pipe, memfd), a wacom HID use-after-free reachable through /dev/uhid from adb shell, remote TCP and
IP-fragment bugs, and an exFAT bug reachable from a plugged-in drive.
Fixes per kernel: 5.10: **12** · 5.15: **16** · 6.1: **20** · 6.6: **21** · 6.12: **19**. Each kernel applies only the fixes its source still lacks; the build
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
| [CVE-2026-98260](https://nvd.nist.gov/vuln/detail/CVE-2026-98260) | exec: Cleanup POSIX timers right after de_thread() | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-98374](https://nvd.nist.gov/vuln/detail/CVE-2026-98374) | tcp: fix use-after-free of retransmit_skb_hint in tcp_send_synack() | 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-98432](https://nvd.nist.gov/vuln/detail/CVE-2026-98432) | ipv4: free inet_opt and ireq_opt after an RCU grace period | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-99203](https://nvd.nist.gov/vuln/detail/CVE-2026-99203) | pipe: preserve existing fasync readers on writer setup failure | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-99490](https://nvd.nist.gov/vuln/detail/CVE-2026-99490) | HID: wacom: Fix Use-After-Free in wacom_bamboo_pad | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |
| [CVE-2026-99491](https://nvd.nist.gov/vuln/detail/CVE-2026-99491) | HID: wacom: Fix Use-After-Free in wacom_intuos_pad | 5.10 · 5.15 · 6.1 · 6.6 · 6.12 |

</details>

### Opt-in

| Option | Turn on with |
|---|---|
| NoMount Suite | install the `00_` module, see [NoMount Suite](#nomount-suite-optional) |
| BBG LSM on 6.12 | `bbg` in the device config |
| Extra optimisation patches | `opt` in the device config |
| -O3 instead of -O2 | `optimize_level` input |
| Re-Kernel module, wakes frozen apps for NoActive, Freezeit and similar | `rekernel_module` input |

## Supported devices

<!-- generated by .github/scripts/device_table.py from configs; regenerate when configs change -->
49 devices, 95 builds.

| Kernel | Devices |
|---|---|
| `android16-6.12` | OnePlus 15, OnePlus 15R, OnePlus 15T, OnePlus Ace 6 Ultra, OnePlus Ace 6T, OnePlus Pad 3 Pro, OnePlus Pad 4, OnePlus Pad Lite |
| `android15-6.6` | OnePlus 13, OnePlus 13S, OnePlus 13T, OnePlus Nord 6, OnePlus Ace 5 Pro, OnePlus Ace 5 Ultra, OnePlus Ace 6, OnePlus Turbo 6, OnePlus Pad 2 (MT6991), OnePlus Pad 2 Pro, OnePlus Pad 3 (SM8750) |
| `android14-6.1` | OnePlus 12, OnePlus 13R, OnePlus Nord 4, OnePlus Nord CE4 Lite, OnePlus Nord 5, OnePlus Nord CE5, OnePlus Nord CE6, OnePlus Nord CE6 Lite, OnePlus Ace 3 Pro, OnePlus Ace 3V, OnePlus Ace 5, OnePlus Ace 5 Racing, OnePlus Turbo 6V, OnePlus Turbo 6X, OnePlus Pad 2 (SM8650), OnePlus Pad Go 2, OnePlus Pad 3 (MT6897), OnePlus Pad Pro |
| `android13-5.15` | OnePlus 11, OnePlus 12R, OnePlus Open, OnePlus Nord CE4, OnePlus Ace 2 Pro, OnePlus Ace 3 |
| `android12-5.10` | OnePlus 10 Pro, OnePlus 11R, OnePlus Nord 3, OnePlus Ace 2, OnePlus Ace 2V, OnePlus Pad (MT6983) |

A kernel ZIP is named `AK3_<device>_<GKI branch>-<kernel version>_<root>_<root build>_NMS_<NoMount version>.zip`, for example `AK3_OP-SNAPDRAGON_android16-6.12.69_KSUN_33749_NMS_1.36.8.zip`.

The builds cover OxygenOS and ColorOS 16 and 17.

### 6.12.69 firmware

On `6.12.69` firmware you can also flash our `android16-6.12.81` or `android16-6.12.92` kernel: `uname -r` still shows `6.12.69-android16-6-g5fd39602326e-ab16372235-4k`, which keeps Play Integrity green. This covers the OnePlus 15, 15T, 15R, Ace 6T, Pad 3 Pro and Pad 4 (`AK3_OP-SNAPDRAGON_…`); the Ace 6 Ultra gets `android16-6.12.69` only.

Each release's `00_DOWNLOADS.md` lists every ZIP with its SHA256.

### OnePlus 16 (testers)

A test kernel for the OnePlus 16 (6.18) is ready. It hasn't been booted on a device yet, so only flash it if you can get to fastboot and restore.

- Firmware: CN `17.0.2.301` only. Before flashing, `uname -r` must show `6.18.21-android17-5-g5489049a8442-ab16881216-4k`.
- Contents: KernelSU Next + SUSFS. No NoMount, so skip NoMount Suite.
- [op16-test-1](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/tag/op16-test-1): the kernel ZIP, the manager, and the stock `17.0.2.301` `boot.img` in case you need to go back.

1. Back up your own `boot.img`.
2. Flash the kernel ZIP with Kernel Flasher, install the manager, and reboot.
3. If it doesn't boot: boot to fastboot and run `fastboot flash boot OP16_PYB110_17.0.2.301_CN01_stock_boot.img`.

Tell us in [Issues](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/issues) whether it boots, whether root works, and anything that's broken (Wi-Fi, camera, fingerprint, modem, charging).

## Installation

You need an unlocked bootloader, a backup of your stock `boot.img`, and [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher/releases).

1. From the [latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest), download your kernel ZIP and one `KernelSU_Next_…-release.apk`.
2. Flash the kernel ZIP with Kernel Flasher.
3. Install the manager APK. The `-spoofed_` one is the same app under a random package name, so a package scan finds no known root manager. Use the attached APK: a manager from another build won't talk to this kernel.
4. Reboot.

KernelSU Next mounts modules only through a metamodule. Without one, root works, but the files modules place under `system/` aren't mounted. Install one metamodule: [NoMount Suite](#nomount-suite-optional) or another of your choice.

> [!NOTE]
> The spoofed package name changes with each build. Update hiding rules that name it.

## NoMount Suite (optional)

NoMount Suite is a metamodule. Other metamodules mount module files over the system partitions, and apps can find those mounts. NoMount mounts nothing: the kernel serves module files in place, per file and per app. Rules, per-app hiding and health checks live in its WebUI, inside your manager.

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

1. Download `00_NoMount-Module-vX.Y.Z.zip` from the [latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest).
2. In the manager: Modules → Install from storage → the ZIP. If another metamodule is installed, remove it and reboot first.
3. Reboot, then open NoMount Suite in the manager. The WebUI should show Active.

If three boots in a row never finish, NoMount disables itself and the fourth comes up without it.

Without the Suite, the NoMount code in the kernel stays idle.

## Updating and removing

- Update: flash the new kernel ZIP, and NoMount Suite with it if you use it.
- After an OTA: the update restores the stock kernel, so flash the release again.
- Remove: if you use NoMount Suite, delete it in the manager and reboot. Then flash your stock `boot.img` (or take an OTA).

## FAQ

**Do I need NoMount Suite?** No. Any metamodule mounts your modules. Pick NoMount Suite if you want no mounts for apps to find, and per-app rules.

**Can I use NoMount Suite on another kernel?** The `00_` ZIP attached here needs NoMount built into the kernel, as it is in these builds. For other GKI kernels, NoMount Suite ships an `01_` ZIP that loads NoMount as a kernel module; see [its README](https://github.com/Bouteillepleine/NoMount-Suite#supported-kernels).

**Will it pass Play Integrity or my bank?** A custom kernel may break hardware key attestation (STRONG, Wallet), and nothing here restores it. NoMount Suite only removes the mount signal. Test with your own apps.

## Building it yourself

Actions → Build and Release OnePlus Kernels → Run workflow. Root option:

```json
[{"type":"KSUN","hash":"dev"}]
```

`hash` takes a KernelSU Next branch or a 40-char SHA. On the first run, enable Force toolchain sync (auto-on for releases) to fill the toolchain cache.

`op_target_model` picks configs by name or prefix. `OP-SNAPDRAGON` builds the 6.12.69, 6.12.81 and 6.12.92 kernels for the six Snapdragon 6.12 devices; `OP15` builds only the OnePlus 15's 6.12.23 and 6.12.58 kernels.

A 6.12.69 target also builds the 6.12.81 and 6.12.92 kernels for the same firmware; untick `same_firmware_kernels` to build it alone.

`susfs_ref` picks the [susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu) ref: `pinned` (default) builds the commits in [`.github/pins.json`](.github/pins.json), which also pins the root manager, `auto` follows each device's gki branch, a 40-char SHA picks one commit, `off` builds without SUSFS. Every release from v1.5.8 to v2.4.0 has a fix set in [`kernel_patches/next/susfs_fix_patches`](https://github.com/Bouteillepleine/kernel_patches/tree/main/next/susfs_fix_patches). A newer one fails the build instead of producing a half-patched kernel; the pins move only once the weekly canary builds upstream green.

## Links

- [KernelSU Next](https://github.com/KernelSU-Next/KernelSU-Next) · [manager releases](https://github.com/KernelSU-Next/KernelSU-Next/releases)
- [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite)
- [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher)

## Credits

- [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite) and contributors, built on [maxsteeel/nomount](https://github.com/maxsteeel/nomount)
- [KernelSU Next](https://github.com/KernelSU-Next/KernelSU-Next)
- [SUSFS](https://gitlab.com/simonpunk/susfs4ksu) by simonpunk
- [VPNHide Next](https://github.com/soranerai/vpnhide_next) by soranerai, built on [VPNHide](https://github.com/okhsunrog/vpnhide) by okhsunrog; the builds patch in its [kernel backend](https://github.com/soranerai/vpnhide_next_backend)
- [AnyKernel3](https://github.com/osm0sis/AnyKernel3) by osm0sis and contributors
- [WildKernels/OnePlus_KernelSU_SUSFS](https://github.com/WildKernels/OnePlus_KernelSU_SUSFS), the build framework this is forked from
- [OnePlusOSS](https://github.com/OnePlusOSS), kernel source
- [BORE](https://github.com/firelzrd/bore-scheduler) and [ADIOS](https://github.com/firelzrd/adios) by Masahito Suzuki (firelzrd)
- [BBRv3](https://github.com/google/bbr/tree/v3) by Google's BBR team (Neal Cardwell, Yuchung Cheng and others), backported by fatalcoder524
- HMBIRD scheduler by OPlus (Dao Huang), built on sched_ext by Tejun Heo (Meta), ported by luigimak and fatalcoder524
- [Baseband-guard](https://github.com/vc-teahouse/Baseband-guard) by vc-teahouse
- [NTSync](https://docs.kernel.org/userspace-api/ntsync.html) by Elizabeth Figura (CodeWeavers), Android backport by [luigimak](https://github.com/luigimak)
- [Droidspaces](https://github.com/ravindu644/Droidspaces-OSS) by Ravindu Deshan (ravindu644), KMI-safe SYSVIPC patches by [nullptr-t-oss](https://github.com/nullptr-t-oss) and [lateautumn233](https://github.com/lateautumn233)
- Extra optimisation patches by [Sultan Alsawaf](https://github.com/kerneltoast), [Panchajanya1999](https://github.com/Panchajanya1999), [ztc1997](https://github.com/ztc1997), Arjan van de Ven and others
- [ZyC Clang](https://github.com/ZyCromerZ/Clang) by ZyCromerZ, the base of [our Clang fork](https://github.com/Bouteillepleine/Clang) used for the Qualcomm 6.1, 6.6 and 6.12 builds
- [Re-Kernel](https://github.com/Sakion-Team/Re-Kernel) by Sakion Team
- Community testers and contributors

To support fatalcoder524, author of the upstream WildKernels framework: [PayPal](https://paypal.me/fatalcoder524), or UPI via [Telegram](https://t.me/anonymous_yolo).

## License

[GPL-2.0](LICENSE), the same license as the kernel. NoMount Suite is a separate project with [its own license](https://github.com/Bouteillepleine/NoMount-Suite).
