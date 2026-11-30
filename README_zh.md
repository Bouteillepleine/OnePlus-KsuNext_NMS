# OnePlus · KernelSU Next · NoMount · SUSFS

**[English](README.md)** | 简体中文

> 本页仅为简要说明。支持机型、内核功能、FAQ 与自行构建等完整内容，以 [英文 README](README.md) 为准。

为数十款一加机型自动构建的 AnyKernel3 内核，内置 KernelSU Next root、SUSFS，以及 **NoMount**（无挂载的 VFS 重定向隐藏）。

> [!WARNING]
> 自定义内核可能导致硬件密钥认证失效：Google Wallet 感应支付、Play Integrity **STRONG** 及部分银行应用可能无法使用。解锁 Bootloader 会**清除全部数据**。刷入前请备份原厂 `boot.img`，风险自负。

## 内核 + 附加模块

每个 Release 包含两部分，**缺一不可**：

- **内核**：`AK3_<机型>_….zip`，已编译 `CONFIG_NOMOUNT=y`。单独刷入时 NoMount 处于休眠状态，不会生效。
- **NoMount Suite**：`00_NoMount-Module-vX.Y.Z.zip`（位于 Assets 列表顶部），负责启用 NoMount，并提供规则、WebUI 与伪装功能。

## 功能

✅ 所有构建 · ☑️ 部分机型 · ⚙️ 可选 · – 不包含

| 功能 | 5.10 | 5.15 | 6.1 | 6.6 | 6.12 |
|---|:-:|:-:|:-:|:-:|:-:|
| KernelSU Next root | ✅ | ✅ | ✅ | ✅ | ✅ |
| NoMount | ✅ | ✅ | ✅ | ✅ | ✅ |
| SUSFS v2.4.0 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 高危 CVE 修复 | 9 | 13 | 18 | 19 | 17 |
| BORE CPU 调度器 | ✅ | ✅ | ✅ | ✅ | ✅ |
| ADIOS I/O 调度器 | ✅ | ✅ | ✅ | ✅ | ✅ |
| BBRv3 与 ECN (TCP) | ✅ | ✅ | ✅ | ✅ | ✅ |
| WireGuard | ✅ | ✅ | ✅ | ✅ | ✅ |
| IP sets、IPv6 NAT、TTL target | ✅ | ✅ | ✅ | ✅ | ✅ |
| Unicode 修复 | ✅ | ✅ | ✅ | ✅ | ✅ |
| KMI 检查（对比原厂） | ✅ | ✅ | ✅ | ✅ | ✅ |
| BBG LSM | ✅ | ✅ | ✅ | ✅ | ⚙️ |
| HMBIRD 调度器 | – | – | – | ✅ | ☑️ |
| AutoFDO | – | – | – | ☑️ | ☑️ |
| MLGO 寄存器分配 | – | – | – | ✅ | ☑️ |
| Oryon CPU 调优（`-mcpu=oryon-1`） | – | – | – | ☑️ | ☑️ |
| NTSync | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| Droidspaces | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| 额外优化补丁 | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| -O3 编译 | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |
| Re-Kernel 模块 | ⚙️ | ⚙️ | ⚙️ | ⚙️ | ⚙️ |

KMI 检查：每次构建都会将导出符号的 CRC 与原厂内核的 GKI ABI 对比，任何会导致 vendor 模块无法加载的变化都会显示在构建摘要中。

各项说明与可选功能见 [英文 README](README.md#features)。

> [!CAUTION]
> 请用完整的 `uname -r` 匹配 ZIP，而不只是内核版本号。OnePlus 15 上若刷入 16.0.10.601 另一侧的 ZIP，会卡在开机画面。详见 [compatibility.md](compatibility.md)。每个 Release 的 `00_DOWNLOADS.md` 列出了全部 ZIP 及其 SHA256。

内核 ZIP 的命名为 `AK3_<机型>_<GKI 分支>-<内核版本>_<root>_<root 构建号>_NMS_<NoMount 版本>.zip`，例如 `AK3_OP15_android16-6.12.69_KSUN_33749_NMS_1.36.8.zip`。

构建同时覆盖 OxygenOS 与 ColorOS 16、17。ZIP 名中的 `android16-6.12` 是 GKI 分支，不是系统版本。

## 安装

前提：已解锁 Bootloader、已备份原厂 `boot.img`、已安装 [Kernel Flasher](https://github.com/fatalcoder524/KernelFlasher/releases)。

1. 从 [最新 Release](https://github.com/Bouteillepleine/OnePlus-KsuNext_NMS/releases/latest) 下载与你的**机型与内核版本（`uname -r`）完全对应**的内核 ZIP，以及 `00_NoMount-Module-…zip`。
2. 用 **Kernel Flasher**（或 KernelSU Next 管理器）刷入内核 ZIP。
3. 安装 Release 中附带的 KernelSU Next 管理器 APK（普通版或 spoofed 版，二选一）。请使用附带的版本：管理器与内核驱动必须来自同一构建，否则无法通信。
4. KernelSU Next 管理器 → **模块 → 从本地安装** → 选择 `00_NoMount-Module-…zip`。如已安装其他元模块（metamodule），请先删除并重启：同一时间只能启用一个。
5. 重启后打开 KernelSU Next 管理器 → NoMount Suite → 打开，WebUI 应显示 **Active**。

连续三次启动未完成时，NoMount 会自动停用，第四次启动将不再加载它。

## 更新与卸载

- **更新**：内核 ZIP 与 NoMount Suite 请一起重新刷入，保持版本配套。
- **系统 OTA** 会还原原厂内核，OTA 完成后重新刷入即可。
- **卸载**：在 KernelSU Next 管理器 中删除 NoMount Suite 并重启，再刷回原厂 boot 镜像（或进行一次 OTA）。
