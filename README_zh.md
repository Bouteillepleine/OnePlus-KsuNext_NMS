# OnePlus · KernelSU Next · NMS · SUSFS

**[English](README.md)** | 简体中文

[![网站](https://img.shields.io/badge/%E7%BD%91%E7%AB%99-bouteillepleine.github.io-0A7EA4?style=for-the-badge&logo=googlechrome&logoColor=white)](https://bouteillepleine.github.io/)

> 本页仅为简要说明。支持机型、内核功能、FAQ 与自行构建等完整内容，以 [英文 README](README.md) 为准。

为数十款一加机型自动构建的 AnyKernel3 内核：KernelSU Next root、SUSFS、BORE 与 ADIOS 调度器、BBRv3 以及高危 CVE 修复。内核同时内置 NoMount（NMS），未安装其模块时不会启用。

> [!WARNING]
> 自定义内核可能导致硬件密钥认证失效：Google Wallet 感应支付、Play Integrity **STRONG** 及部分银行应用可能无法使用。解锁 Bootloader 会**清除全部数据**。刷入前请备份原厂 `boot.img`，风险自负。

> [!TIP]
> **欢迎测试我们的新内核：[OPlus Kernels](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS/blob/master/README_zh.md)**
>
> 适用于一加、OPPO 与 Realme，可选 KernelSU、KernelSU Next、SukiSU Nova、BakaSU 或 FinaSU。新增功能：
> - 🔋 闹钟前后更快进入休眠
> - 🔌 连接电脑时以 900 mA 充电，而非 500 mA
> - ⚡ 支持的机型在所有地区均可使用 55 W USB-C（PPS）满功率充电
> - 🎮 多数 5.10 与 5.15 机型支持旁路充电
> - 📱 内存将满时应用启动更快（6.1、6.6、6.12）
>
> 可选功能，[自行构建](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS/blob/master/README_zh.md#构建)时开启：
> - 🕹️ 游戏手柄：Switch 2、Switch Pro、Xbox、Stadia、罗技方向盘
> - 💿 用大型 ISO 文件启动电脑
> - 🌐 通过 USB 使用其他手机或 4G 网卡的网络
> - 🔒 AmneziaWG VPN
> - 🛠️ 仅在连接电脑时开启 USB 调试
>
> [全部功能](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS/blob/master/README_zh.md#功能) · [下载](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS/releases/latest) · [反馈是否正常或无限重启](https://github.com/Bouteillepleine/OPlus-Kernels_SUSFS_NMS/issues/new?template=test.yml)

| ⬇️ 下载 | 📲 安装 |
|---|---|
| [下载最新 Release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest)<br>你机型的内核 ZIP 与管理器 APK | 1. 用 [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher/releases) 刷入内核 ZIP<br>2. 安装管理器 APK<br>3. 重启<br>详见：[安装](#安装) |

如果这些内核在你的手机上运行良好，欢迎给本仓库点个 ⭐ Star，让更多人能找到它们。推荐给朋友也很有帮助。谢谢！

## Release 内容

| | 文件 | 说明 |
|---|---|---|
| 内核 | `AK3_<机型>_….zip` | 每个构建一个，用 Kernel Flasher 刷入 |
| 管理器 | `KernelSU_Next_…-release.apk` | 请使用此版本：其他构建的管理器无法与本内核通信 |
| NoMount Suite（可选） | `00_NoMount-Module-vX.Y.Z.zip` | 位于 Assets 列表顶部，见下文「NoMount Suite（可选）」一节 |

**[下载最新 Release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest)**

## 功能

✅ 所有构建 · ☑️ 部分机型 · ⚙️ 可选 · – 不可用

| 功能 | 5.10 | 5.15 | 6.1 | 6.6 | 6.12 |
|---|:-:|:-:|:-:|:-:|:-:|
| KernelSU Next root | ✅ | ✅ | ✅ | ✅ | ✅ |
| NoMount Suite | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| SUSFS v2.4.0 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 高危 CVE 修复 | 26 | 33 | 43 | 44 | 44 |
| BORE CPU 调度器 | ✅ | ✅ | ✅ | ✅ | ✅ |
| ADIOS I/O 调度器 | ✅ | ✅ | ✅ | ✅ | ✅ |
| BBRv3 与 ECN (TCP) | ✅ | ✅ | ✅ | ✅ | ✅ |
| WireGuard | ✅ | ✅ | ✅ | ✅ | ✅ |
| IP sets、IPv6 NAT、TTL target | ✅ | ✅ | ✅ | ✅ | ✅ |
| KMI 检查（对比原厂） | ✅ | ✅ | ✅ | ✅ | ✅ |
| BBG LSM | ✅ | ✅ | ✅ | ✅ | ⚙️ |
| HMBIRD 调度器 | – | – | – | ✅ | ☑️ |
| AutoFDO | – | – | – | – | ✅ |
| MLGO 寄存器分配 | – | – | ☑️ | ✅ | ✅ |
| Oryon CPU 调优（`-mcpu=oryon-1`） | – | – | – | ☑️ | ☑️ |
| NTSync | ✅ | ✅ | ✅ | ✅ | ✅ |
| Droidspaces | ✅ | ✅ | ✅ | ✅ | ✅ |
| 额外优化补丁 | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| -O3 编译 | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| Re-Kernel 模块 | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |

KMI 检查：每次构建都会将导出符号的 CRC 与原厂内核的 GKI ABI 对比，任何会导致 vendor 模块无法加载的变化都会显示在构建摘要中。

自行构建时，多数 ✅ 项可以关闭：工作流输入 `enable_bore`、`enable_adios`、`enable_mlgo`、`enable_afdo` 与 `susfs_ref`，以及设备配置中的 `bbr3`、`ttl` 与 `ip_set`。

各项说明与可选功能见 [英文 README](README.md#features)。

每个 Release 的 `00_DOWNLOADS.md` 列出了全部 ZIP 及其 SHA256。

内核 ZIP 的命名为 `AK3_<机型>_<GKI 分支>-<内核版本>_<root>_<root 构建号>_NMS_<NoMount 版本>.zip`，例如 `AK3_OP-SNAPDRAGON_android16-6.12.69_KSUN_33749_NMS_1.36.8.zip`。

构建同时覆盖 OxygenOS 与 ColorOS 16、17。

在 6.12.69 固件上也可以刷入我们的 `android16-6.12.81` 或 `android16-6.12.92` 内核：`uname -r` 仍显示 `6.12.69-android16-6-g5fd39602326e-ab16372235-4k`，Play Integrity 保持通过。适用于 OnePlus 15、15T、15R、Ace 6T、Pad 3 Pro、Pad 4（`AK3_OP-SNAPDRAGON_…`）；Ace 6 Ultra 仅提供 `android16-6.12.69`。

### OnePlus 16（测试）

OnePlus 16（6.18 内核）的测试内核已就绪。它还没有在真机上启动过，只有在你能进入 fastboot 并还原的情况下才刷入。

- 固件：国行 `17.0.2.301` 或 `17.0.2.302`（内核相同）。刷入前，`uname -r` 必须显示 `6.18.21-android17-5-g5489049a8442-ab16881216-4k`。
- 警告：`17.0.2.302` 提高了 TrustZone 防回滚等级。升级到 302 后，切勿刷入 301 或更旧的固件；`17.0.0.152` 的 EDL 包也无法再救砖。使用 gbl-root-hawi 的用户请停留在 301。
- 内容：KernelSU Next，或 KernelSU Next + SUSFS。不含 NoMount，请不要安装 NoMount Suite。
- [op16-test-3](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/tag/op16-test-3)：两个内核，仅 root（先刷这个）与 root + SUSFS，各有 ZIP（已 root 的手机，用 Kernel Flasher 刷入）和 `boot_….img`（未 root 的手机），另有管理器，以及原厂 `17.0.2.301` 的 `boot.img`（302 与之相同），以备还原。

1. 备份数据和你自己的 `boot.img`。
2. 已 root：用 Kernel Flasher 刷入 ZIP 并安装管理器。如果当前的 root 来自 AERA、KernelSU LKM 或 Magisk，刷完 ZIP 后再进入 bootloader，刷回当前固件（301 或 302）的原厂 `init_boot`，然后重启。未 root（bootloader 须已解锁）：先执行 `adb reboot bootloader`，再执行 `fastboot flash boot <boot_….img>` 和 `fastboot reboot`，然后安装管理器。
3. 如果无法开机：等待 3 分钟，记下是否自动重启。然后进入 fastboot，执行 `fastboot flash boot OP16_PYB110_17.0.2.301_CN01_stock_boot.img`，开机后立即运行 `adb bugreport`（保留失败那次启动的日志）并附在 Issue 中。

请在 [Issues](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/issues) 中告诉我们：能否开机、root 是否正常，以及哪些功能异常（Wi-Fi、相机、指纹、基带、充电）。

## 安装

国行一加，系统是 ColorOS 17？[请先检查 fastboot](#bootloader-未经批准的-coloros-17-国行机型)。

前提：已解锁 Bootloader、已备份原厂 `boot.img`、已安装 [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher/releases)。

1. 从 [最新 Release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest) 下载与你的**机型与内核版本（`uname -r`）完全对应**的内核 ZIP，以及一个 KernelSU Next 管理器 APK。
2. 用 **Kernel Flasher**（或 KernelSU Next 管理器）刷入内核 ZIP。
3. 安装 Release 中附带的 KernelSU Next 管理器 APK（普通版或 spoofed 版，二选一）。请使用附带的版本：管理器与内核驱动必须来自同一构建，否则无法通信。
4. 重启。

KernelSU Next 只通过元模块（metamodule）挂载模块。未安装元模块时 root 照常可用，但模块放在 `system/` 下的文件不会被挂载。请安装一个元模块：NoMount Suite 或其他任意一个。

### Bootloader 未经批准的 ColorOS 17 国行机型

ColorOS 17 会阻止国行机型进入 fastboot，除非 Bootloader 是经一加官方批准解锁的。刷入国际版、欧版或印度版固件也一样。非国行机型不受影响。

受影响机型：OnePlus 11、12、13、13T、Ace 3、Ace 3V、Ace 3 Pro、Ace 5、Ace 5 Pro、Pad Pro、Pad 2 Pro。

没有 fastboot，内核无法启动时就无法刷回原厂 `boot.img`。刷入内核前：

1. **检查：** 执行 `adb reboot bootloader`。停留在 fastboot 界面则无需处理；手机自动重启则继续。
2. **获取旧版 Bootloader：** 按系统设置中显示的型号，从其最后一版 ColorOS 16 或 OxygenOS 16 固件中提取 `abl.img`，方法见[指南](https://github.com/yashaswee-exe/AndroidGuides/wiki/Fixing-bootloader-on-ColorOS17)。其他型号的 `abl` 可能导致变砖。
3. **刷入：** 依次执行 `adb reboot fastboot`、`fastboot flash abl abl.img`、`fastboot reboot`。已 root 且没有电脑时，可用指南的 Option 2，但不要重命名文件。
4. **再次检查：** 重复第 1 步，然后刷入内核。

只需刷入 `abl`，不需要 `engineering_cdt`。每次系统更新后都要重做。国行 Ace 5 Racing 和 Pad（OPD2407）同样受限，但此方法对它们无效。

我们只检查了固件文件，尚未在真机上测试。是否有效，请告诉我们。

### Play Integrity 与内核名称

每个内核都带有某一个固件的原厂名称与构建日期，通常是最新固件的。如果你的手机运行其他版本，Play Integrity 的 DEVICE 和 STRONG 可能无法通过。请设置你自己固件的值：

1. 在 luigimak 的[在线表格](https://luigimak.github.io/oem-kernel-build-version/)中找到你的固件版本，复制 **Kernel** 与 **Kernel build** 两个值。如果刷入前保存过原厂的 `uname -a`，请优先使用它。
2. 安装 [SUSFS 模块](https://github.com/sidex15/susfs4ksu-module/releases)并重启。安装时请保持联网，以获取最新的 SUSFS 工具。
3. 打开模块页面，在 **Kernel Uname** 中把两个值分别填入 **Spoof Kernel Version** 和 **Spoof Kernel Build**，勾选这两项和 **Spoof on boot**，然后点击 **Make it SuS**。
4. 用 `uname -rv` 检查，再重新测试 Play Integrity。

每次系统更新后都要更新这两个值。

## NoMount Suite（可选）

NoMount Suite 是一个元模块。其他元模块会把模块文件挂载到系统分区上，应用可以发现这些挂载；NoMount 不做任何挂载，由内核按文件、按应用直接提供模块文件。规则、按应用隐藏与健康检查都在管理器内的 WebUI 中。

1. 从 [最新 Release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest) 下载 `00_NoMount-Module-vX.Y.Z.zip`。
2. KernelSU Next 管理器 → **模块 → 从本地安装** → 选择该 ZIP。如已安装其他元模块，请先删除并重启：同一时间只能启用一个。
3. 重启后打开 KernelSU Next 管理器 → NoMount Suite，WebUI 应显示 **Active**。

连续三次启动未完成时，NoMount 会自动停用，第四次启动将不再加载它。

未安装 NoMount Suite 时，内核中的 NoMount 代码保持闲置。

## 更新与卸载

| | |
|---|---|
| **更新** | 刷入新的内核 ZIP；如使用 NoMount Suite，请一并更新，保持版本配套。 |
| **系统 OTA 后** | OTA 会还原原厂内核，重新刷入即可。 |
| **卸载** | 如使用 NoMount Suite，先在管理器中删除并重启；再刷回原厂 boot 镜像（或进行一次 OTA）。旧版构建保存的、文件名含 emoji 的文件，需先重命名才能在原厂内核上打开。 |
