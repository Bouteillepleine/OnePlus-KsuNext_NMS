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

> [!TIP]
> **Help us test our new kernels: [OPlus Kernels](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS)**
>
> For OnePlus, OPPO and Realme, with KernelSU, KernelSU Next, SukiSU Nova, BakaSU or FinaSU. New there:
> - 🔋 Falls asleep sooner around alarms
> - 🔌 Charges at 900 mA from a computer instead of 500 mA
> - ⚡ Full 55 W USB-C (PPS) charging in every region, on phones that support it
> - 🎮 Bypass charging on most 5.10 and 5.15 phones
> - 📱 Quicker app start when memory is nearly full (6.1, 6.6 and 6.12)
>
> Optional, when you [build your own](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS#building):
> - 🕹️ Game controllers: Switch 2, Switch Pro, Xbox, Stadia, Logitech wheels
> - 💿 Boot a PC from big ISO files
> - 🌐 Internet from another phone or 4G stick over USB
> - 🔒 AmneziaWG VPN
> - 🛠️ USB debugging only while on a PC
>
> [All features](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS#features) · [Download](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS/releases/latest) · [Tell us if it works or bootloops](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS/issues/new?template=test.yml)

| ⬇️ Download | 📲 Install |
|---|---|
| [Download the latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest)<br>Your device's kernel ZIP and the manager APK | 1. Flash the kernel ZIP with [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher/releases)<br>2. Install the manager APK<br>3. Reboot<br>Details: [Installation](#installation) |

If these kernels work well on your phone, a ⭐ star on this repo helps other people find them. Telling a friend helps too. Thank you!

## What's in a release

| | File | Notes |
|---|---|---|
| Kernel | `AK3_<device>_….zip` | One per build. Flash it with Kernel Flasher |
| Manager | `KernelSU_Next_…-release.apk` | Use this one: a manager from another build won't talk to this kernel |
| NoMount Suite (optional) | `00_NoMount-Module-vX.Y.Z.zip` | First in Assets. See [NoMount Suite](#nomount-suite-optional) |

**[Download the latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest)**

## Features

✅ every build · ☑️ some devices · ⚙️ opt-in · – not available

| Feature | 5.10 | 5.15 | 6.1 | 6.6 | 6.12 |
|---|:-:|:-:|:-:|:-:|:-:|
| [KernelSU Next root](https://github.com/KernelSU-Next/KernelSU-Next) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite) | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| [SUSFS v2.4.0](https://gitlab.com/simonpunk/susfs4ksu) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [VPNHide](https://github.com/soranerai/vpnhide_next) | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| [Critical CVE fixes](https://github.com/Bouteillepleine/kernel_patches) | 26 | 33 | 43 | 44 | 44 |
| [BORE CPU scheduler](https://github.com/firelzrd/bore-scheduler) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [ADIOS I/O scheduler](https://github.com/firelzrd/adios) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [BBRv3 and ECN (TCP)](https://github.com/google/bbr) | ✅ | ✅ | ✅ | ✅ | ✅ |
| [WireGuard](https://www.wireguard.com/) | ✅ | ✅ | ✅ | ✅ | ✅ |
| IP sets, IPv6 NAT, TTL target | ✅ | ✅ | ✅ | ✅ | ✅ |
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

Per-feature notes and how to switch each one off: [docs/features.md](docs/features.md).

- **ADIOS** is 43% faster than mq-deadline on cold app launches under write load. [Benchmark](docs/adios-benchmark.md).
- **Security**: 50 critical upstream CVE fixes, applied only where the source still lacks them. [List](docs/cve.md).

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
49 devices, 104 builds.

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

OnePlus 16 (6.18) testers: see [op16-test-3](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/tag/op16-test-3). Two kernels: KernelSU Next root only (start with this one), and root + SUSFS. No NoMount, and nobody has reported booting them yet. Warning: 17.0.2.302 raises the TrustZone anti-rollback level. After updating to 302, never flash 301 or older firmware; the 17.0.0.152 EDL package can no longer restore the phone. gbl-root-hawi users should stay on 301.

## Installation

OnePlus made for China, on ColorOS 17? [Check fastboot first](#chinese-phones-on-coloros-17-with-unapproved-bootloader).

You need an unlocked bootloader, a backup of your stock `boot.img`, and [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher/releases).

1. From the [latest release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest), download your kernel ZIP and one `KernelSU_Next_…-release.apk`.
2. Flash the kernel ZIP with Kernel Flasher.
3. Install the manager APK. The `-spoofed_` one is the same app under a random package name, so a package scan finds no known root manager. Use the attached APK: a manager from another build won't talk to this kernel.
4. Reboot.

KernelSU Next mounts modules only through a metamodule. Without one, root works, but the files modules place under `system/` aren't mounted. Install one metamodule: [NoMount Suite](#nomount-suite-optional) or another of your choice.

> [!NOTE]
> The spoofed package name changes with each build. Update hiding rules that name it.

### Chinese phones on ColorOS 17 with unapproved bootloader

ColorOS 17 blocks fastboot on phones made for China, unless OnePlus approved the bootloader unlock. Global, EU or Indian firmware on them doesn't change that. Phones made for other regions are fine.

Affected: OnePlus 11, 12, 13, 13T, Ace 3, Ace 3V, Ace 3 Pro, Ace 5, Ace 5 Pro, Pad Pro, Pad 2 Pro.

Without fastboot, you can't flash your stock `boot.img` back if a kernel doesn't start. Before you flash:

1. **Check:** run `adb reboot bootloader`. If the fastboot screen stays, you're done. If the phone restarts, go on.
2. **Get the old bootloader:** take `abl.img` from the last ColorOS 16 or OxygenOS 16 of the model shown in Settings. The [guide](https://github.com/yashaswee-exe/AndroidGuides/wiki/Fixing-bootloader-on-ColorOS17) shows how. An `abl` from another model can brick the phone.
3. **Flash it:** `adb reboot fastboot`, then `fastboot flash abl abl.img`, then `fastboot reboot`. With root and no PC, use option 2 of the guide, but don't rename the file.
4. **Check again** with step 1, then flash the kernel.

You only need `abl`, not `engineering_cdt`. Repeat after each system update. The Chinese Ace 5 Racing and Pad (OPD2407) are blocked too, but this doesn't work on them.

We checked this in the firmware files, not on a phone yet. Tell us if it worked.

### Kernel name for Play Integrity

Each kernel carries the stock name and build date of one firmware, usually the newest. If your phone runs another version, Play Integrity can fail DEVICE and STRONG. Set the values of your own firmware:

1. Find your exact firmware in luigimak's [web table](https://luigimak.github.io/oem-kernel-build-version/) and copy its **Kernel** and **Kernel build** values. If you saved your stock `uname -a` before flashing, use that instead.
2. Install the [SUSFS module](https://github.com/sidex15/susfs4ksu-module/releases) while online, so it gets the current SUSFS tool, and reboot.
3. Open the module's page, go to **Kernel Uname**, paste the two values into **Spoof Kernel Version** and **Spoof Kernel Build**, tick both boxes and **Spoof on boot**, then tap **Make it SuS**.
4. Check with `uname -rv`, then test Play Integrity again.

Change the values after each system update.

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

| | |
|---|---|
| **Update** | Flash the new kernel ZIP, and NoMount Suite with it if you use it. |
| **After an OTA** | The update restores the stock kernel, so flash the release again. |
| **Remove** | If you use NoMount Suite, delete it in the manager and reboot. Then flash your stock `boot.img` (or take an OTA). Files with emoji in the name that an older build saved open on stock only if you rename them first. |

## FAQ

| Question | Answer |
|---|---|
| **Do I need NoMount Suite?** | No. Any metamodule mounts your modules. Pick NoMount Suite if you want no mounts for apps to find, and per-app rules. |
| **Can I use NoMount Suite on another kernel?** | The `00_` ZIP attached here needs NoMount built into the kernel, as it is in these builds. For other GKI kernels, NoMount Suite ships an `01_` ZIP that loads NoMount as a kernel module; see [its README](https://github.com/Bouteillepleine/NoMount-Suite#supported-kernels). |
| **Will it pass Play Integrity or my bank?** | A custom kernel may break hardware key attestation (STRONG, Wallet), and nothing here restores it. If DEVICE fails too, set your [firmware's kernel name](#kernel-name-for-play-integrity). NoMount Suite only removes the mount signal. Test with your own apps. |

## Building it yourself

See [docs/building.md](docs/building.md).

## Credits

| Project | By |
|---|---|
| [NoMount Suite](https://github.com/Bouteillepleine/NoMount-Suite) | Contributors, built on [maxsteeel/nomount](https://github.com/maxsteeel/nomount) |
| [KernelSU Next](https://github.com/KernelSU-Next/KernelSU-Next) | KernelSU Next developers |
| [SUSFS](https://gitlab.com/simonpunk/susfs4ksu) | simonpunk |
| [VPNHide Next](https://github.com/soranerai/vpnhide_next) | soranerai, built on [VPNHide](https://github.com/okhsunrog/vpnhide) by okhsunrog; the builds patch in its [kernel backend](https://github.com/soranerai/vpnhide_next_backend) |
| [AnyKernel3](https://github.com/osm0sis/AnyKernel3) | osm0sis and contributors |
| [WildKernels/OnePlus_KernelSU_SUSFS](https://github.com/WildKernels/OnePlus_KernelSU_SUSFS) | fatalcoder524, the build framework this is forked from |
| [OnePlusOSS](https://github.com/OnePlusOSS) | Kernel source |
| [BORE](https://github.com/firelzrd/bore-scheduler) and [ADIOS](https://github.com/firelzrd/adios) | Masahito Suzuki (firelzrd) |
| [BBRv3](https://github.com/google/bbr/tree/v3) | Google's BBR team (Neal Cardwell, Yuchung Cheng and others), backported by fatalcoder524 |
| HMBIRD scheduler | OPlus (Dao Huang), built on sched_ext by Tejun Heo (Meta), ported by luigimak and fatalcoder524 |
| [Baseband-guard](https://github.com/vc-teahouse/Baseband-guard) | vc-teahouse |
| [NTSync](https://docs.kernel.org/userspace-api/ntsync.html) | Elizabeth Figura (CodeWeavers), Android backport by [luigimak](https://github.com/luigimak) |
| [Droidspaces](https://github.com/ravindu644/Droidspaces-OSS) | Ravindu Deshan (ravindu644), KMI-safe SYSVIPC patches by [nullptr-t-oss](https://github.com/nullptr-t-oss) and [lateautumn233](https://github.com/lateautumn233) |
| Extra optimisation patches | [Sultan Alsawaf](https://github.com/kerneltoast), [Panchajanya1999](https://github.com/Panchajanya1999), [ztc1997](https://github.com/ztc1997), Arjan van de Ven and others |
| [ZyC Clang](https://github.com/ZyCromerZ/Clang) | ZyCromerZ, the base of [our Clang fork](https://github.com/Bouteillepleine/Clang) used for the Qualcomm 6.1, 6.6 and 6.12 builds |
| [Re-Kernel](https://github.com/Sakion-Team/Re-Kernel) | Sakion Team |
| Testing | Community testers and contributors |

To support fatalcoder524, author of the upstream WildKernels framework: [PayPal](https://paypal.me/fatalcoder524), or UPI via [Telegram](https://t.me/anonymous_yolo).

## License

[GPL-2.0](LICENSE), the same license as the kernel. NoMount Suite is a separate project with [its own license](https://github.com/Bouteillepleine/NoMount-Suite).
