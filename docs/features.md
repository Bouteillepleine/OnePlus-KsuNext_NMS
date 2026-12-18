# Feature notes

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
