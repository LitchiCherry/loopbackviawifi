# LAN 回环

适用于 OpenWrt / iStoreOS 24.10 的 LuCI 插件。将 LAN 设备发往指定 IPv4 地址的报文反射回原设备。

## 功能

- 默认停用，手动启用并应用后加载独立 nftables 表。
- 停用或卸载时移除本插件规则。
- 显示命中包数、流量及最近访问日志时间。
- 提供运行日志和可选、限速的访问日志，支持 IP / 协议筛选。
- SideStore 设置中的 Connection Config 关闭 Use Local VPN。连接到 Wi-Fi，即可手动在 SideStore 中刷新 App。

## 实际运行截图

<img width="1436" height="897" alt="image" src="https://github.com/user-attachments/assets/15c9e383-2486-4292-a026-12bac6d8fbc6" />


## 安装与使用

在 iStoreOS 手动安装 Release 中的 `.ipk`，打开「服务 → LAN 回环」。填写实际 LAN 接口及网段，设置目标地址，启用后保存并应用。

默认值为 `br-lan`、`192.168.100.0/24`、`10.7.0.1`，请核对实际网络。升级后需要重新启用。

访问日志最多每秒 5 条、突发 10 条，保存在系统日志缓冲区；界面每 5 秒刷新。命中统计在规则重新加载后重置，最近日志时间不是每个报文的到达时间。

设备发往目标地址的流量必须到达路由器。本机 VPN、OpenClash 策略及 LAN 转发策略可能影响回环。内核需支持 nftables 地址改写、notrack；可选访问日志还需要 nft log 支持。

## 构建

需要 Python 3，无第三方 Python 依赖：

```sh
python3 build.py
```

产物位于 `dist/`。版本号取自 `control/control`。

## 检查

```sh
sh -n files/etc/init.d/sidestore-loopback
node --check files/www/luci-static/resources/view/sidestore-loopback/overview.js
sh tests/check.sh
```

宿主检查不覆盖 opkg 安装、LuCI 主题显示和 nft 内核行为。用户在 iStoreOS 24.10.2 环境反馈回环及访问日志可用；未覆盖所有 OpenWrt 发行版和网络拓扑。

## 实现

使用独立 `ip sidestore_lan` 表，在 prerouting priority -350 改写源/目的 IPv4 并设置 notrack。只匹配配置接口、源网段和目标地址。

## 许可证

本项目采用 [MIT License](LICENSE)。
