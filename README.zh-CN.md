<h1 align="center">GarlicTransfer iOS</h1>

<p align="center">
  <strong>适用于 iPhone 和 iPad 的 PS5 存档管理工具。</strong><br>
  下载、管理、解密、加密、重新签名并传输游戏存档。
</p>

> [!IMPORTANT]
> **此仓库已归档。**
>
> 大家好，我不再维护 GarlicTransfer iOS 移植版，并将仓库归档。我已经给自己的 PS5 越狱了，所以这个项目对我已经没有吸引力了。我还会在这里，但我不会再构建或发布 iOS 应用了。
>
> 最终验证的 IPA 是 **0.4.30，build 587**，来自 [Actions 运行 #64](https://github.com/jxzvyy/GarlicTransfer-iOS/actions/runs/51930207036)。你可以从[最终预发布版](https://github.com/jxzvyy/GarlicTransfer-iOS/releases/tag/v0.4.30-beta.1)下载。该 IPA 使用临时签名（ad-hoc），安装前请重新签名。
>
> 我把 [.github/MAINTAINER_GUIDE.md](https://github.com/jxzvyy/GarlicTransfer-iOS/blob/developer/.github/MAINTAINER_GUIDE.md) 留在了 `developer` 分支，方便任何人接手这个项目。感谢大家的帮助和耐心。我偶尔在线时愿意回答问题，但不会再维护这个移植版。

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/v/release/jxzvyy/GarlicTransfer-ios?style=flat" alt="Release"></a>
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/github/downloads/jxzvyy/GarlicTransfer-ios/total?style=flat&amp;color=brightgreen" alt="Downloads"></a>
  <img src="https://img.shields.io/badge/iOS%20%2F%20iPadOS-17%2B-3478F6?style=flat" alt="iOS and iPadOS 17+">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/jxzvyy/GarlicTransfer-ios?style=flat&amp;color=blueviolet" alt="License"></a>
</p>

<p align="center">
  <a href="https://github.com/jxzvyy/GarlicTransfer-ios/releases"><img src="https://img.shields.io/badge/Download-IPA-24292f?style=for-the-badge" alt="Download IPA from Releases"></a>
  <a href="https://garlicsaves.com"><img src="https://img.shields.io/badge/GarlicSaves-Website-475569?style=for-the-badge" alt="GarlicSaves"></a>
</p>

<p align="center">
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=feather"><img src="https://img.shields.io/badge/Feather-Add%20Source-3478F6?style=flat-square" alt="Add source to Feather"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=sidestore"><img src="https://img.shields.io/badge/SideStore-Add%20Source-6854D9?style=flat-square" alt="Add source to SideStore"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=altstore"><img src="https://img.shields.io/badge/AltStore%20Classic-Add%20Source-198754?style=flat-square" alt="Add source to AltStore Classic"></a>
  <a href="https://altdirect.app/?url=https%3A%2F%2Fgithub.com%2Fjxzvyy%2FGarlicTransfer-ios%2Freleases%2Flatest%2Fdownload%2Fsideload-source.json&amp;r=livecontainer"><img src="https://img.shields.io/badge/LiveContainer-Add%20Source-475569?style=flat-square" alt="Add source to LiveContainer"></a>
</p>

<p align="center">
  <a href="https://ko-fi.com/G3D32BVGRW"><img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="Support jxzvyy on Ko-fi"></a>
</p>

<p align="center">
  <a href="#installation">安装</a> · <a href="#features">功能</a> · <a href="#getting-started">快速入门</a> · <a href="#credits">致谢</a>
  <br>
  <sub><a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.zh-CN.md">简体中文</a></sub>
</p>

<a id="features"></a>
## 功能

| 功能 | 说明 |
| --- | --- |
| **PS5 数据传输** | 搜索并配对 PS5，下载原始存档，上传兼容的存档。 |
| **存档处理** | 通过已授权的服务解密、加密和重新签名存档。 |
| **存档库** | 整理存档、导入和导出 ZIP 文件、通过“文件”App 编辑已解密存档并保留原始备份。 |
| **PSN 账户** | 检测账户档案、保存账户 ID 并选择目标账户。 |
| **ReRegion** | 将存档准备为其他 PPSA 游戏标题 ID。 |
| **本地 JB Worker（实验性）** | 使用兼容的已越狱 PS5 处理存档或获取传输密钥。 |
| **个性化** | 皮肤、字体、外观和隐私模式。 |
| **更新与活动** | 检查更新、管理队列并查看日志及诊断信息。 |

<a id="installation"></a>
## 安装

> [!WARNING]
> **PS5 固件与网络要求**
>
> PS5 数据传输支持 **14.40** 和 **14.42** 固件，包括启用了 PlayStation 更新 DNS 屏蔽的情况。
>
> 如果使用 DNS 屏蔽：
>
> - **允许访问：** `fus01.ps5.update.playstation.net`
> - **继续屏蔽：** `dXX01.ps5.update.playstation.net`（固件下载地址）
>
> 请勿仅为满足这些要求而升级另一台作为 Worker 的已越狱主机。

### 设备要求

- 运行 iOS 或 iPadOS 17 及以上版本的 iPhone 或 iPad。
- 通过 Wi-Fi 或以太网连接至同一本地网络的兼容 PS5。
- 使用远程服务时，需要具有相应授权的 GarlicSaves 账户。
- 可信的签名安装应用，例如 [SideStore](https://sidestore.io/)、[AltStore Classic](https://faq.altstore.io/altstore-classic/your-altstore) 或 [Sideloadly](https://sideloadly.io/)。

用于数据传输的 PS5 不需要越狱。实验性本地 Worker 需要兼容的已越狱 PS5。

### 手动安装

1. 从 [Releases](https://github.com/jxzvyy/GarlicTransfer-ios/releases) 下载 IPA。
2. 使用你选择的签名方式签名并安装 IPA。
3. 打开 GarlicTransfer 并允许访问本地网络。

IPA 必须针对你的设备进行签名。更新时请保留现有应用数据，以免丢失存档和设置。

### 侧载软件源

使用页面顶部按钮通过 [AltDirect](https://github.com/StikDebug/altdirect) 添加软件源，或将以下地址复制到兼容的安装应用中：

```text
https://github.com/jxzvyy/GarlicTransfer-ios/releases/latest/download/sideload-source.json
```

此软件源列出已发布的稳定版本。ESign、KSign、Scarlet、LiveContainer 等应用的兼容性可能有所不同。

**AltStore PAL：** 不受支持。此软件源适用于 AltStore Classic 及其他兼容的签名工具。

<a id="getting-started"></a>
## 快速入门

### 1. 连接与授权

搜索 PS5，或手动输入其 IP 地址。在主机上按照提示完成配对。

打开 **Settings → Oracle**，使用 GarlicSaves 账户和屏幕显示的批准代码完成授权。

本地存档处理与传输 Oracle 可以分别配置。

### 2. 下载存档

打开 **Download Saves**，选择要备份的存档，并按照 PS5 上的提示操作。下载完成后结束传输会话。

原始存档保存在应用的存档库中，可通过“文件”App 访问。也可以仅保存 PSN 账户档案，无须下载存档。

### 3. 处理存档

在 **Saves** 中选择操作：

- **Decrypt（解密）：** 将加密存档解密以便编辑。
- **Encrypt（加密）：** 为目标 PSN 账户加密已解密的存档。
- **Resign（重新签名）：** 将兼容的加密存档重新签名至其他账户。

> [!TIP]
> 使用自己的 PSN 账户 ID 加密存档后，**无需**再次重新签名。

导入兼容文件或选择现有存档，在必要时选择目标 PSN 账户，然后在 **Activity** 中启动队列。可通过“文件”App 编辑已解密存档。

兼容的 GarlicSaves 任务会自动分批处理，每批最多 20 个存档。本地 Worker 任务则单独处理。

| 处理限制 | 最大值 |
| --- | --- |
| 远程处理输入 | 1 GiB |
| 本地 JB Worker 输入 | 80 MiB |

大于 80 MiB 的远程输入采用分块上传方式。服务器可能设置更低的限制。

#### 远程任务队列

GarlicSaves 的处理可用性取决于服务器容量以及你的账户权限。

在 **Activity** 中管理任务并恢复中断的队列。已接受的任务和本地存档会予以保留，以便恢复。

### 4. 上传存档

传输前请查看[固件与网络要求](#installation)。

打开 **Upload Saves**，选择与目标账户兼容的加密或重新签名存档，或同一次下载会话中符合条件的原始备份。

也可以直接导入加密的 PS5 镜像或 ZIP 文件（每个镜像最大 80 MiB）。直接导入会保留加密数据，但不会验证账户或游戏标题，也不会对存档重新签名。上传前请确认存档归属和兼容性。

检查目标游戏标题和账户，然后按照 PS5 的 **Settings → System → System Software → Data Transfer** 中的提示操作。传输结束前请保持 GarlicTransfer 开启。

> **重要：** 上传可能覆盖或删除主机上的存档。请保留备份，并在游戏内验证结果后再删除原始文件。

## ReRegion

选择已解密存档、目标 PPSA 标题 ID 和目标账户。应用会创建独立工作区，将加密任务加入队列，并保留原始存档。

默认方法会更改地区元数据并保留来源 keystone。必要时可以提供目标地区的示例存档或 keystone。

ReRegion 的兼容性因游戏而异，无法保证转换所有游戏标题。

## 实验性功能

<details>
<summary><strong>本地 JB Worker 设置与兼容性</strong></summary>

[GarlicSaves 服务器 Worker](https://github.com/earthonion/garlic-worker)（`garlic-worker-ps5.elf`）不是本地辅助程序。GarlicTransfer iOS 内置单独的 [GarlicTransfer 本地辅助程序](https://github.com/earthonion/GarlicTransfer/tree/dad7aa1d01efaa408ffa85910e44985a1c5a0b11/poc/local_worker)（`garlic-local-worker.elf`）。仅加载服务器 Worker 不会使本地后端可被搜索到。官方志愿 Worker 保持不变。

1. 在兼容的已越狱 PS5 上启动 ELF 加载器。
2. 打开 **Configure JB Worker**，搜索主机，或输入其 IP 地址和固件版本，然后选择 **Connect directly by IP**。
3. 启用自动部署，并选择 **Start local helper**。若 Worker 连接被拒绝，应用会部署内置的辅助程序。
4. 再次运行 JB 诊断。TCP 9023 用于验证 Worker 协议，TCP 9022 和 9024 用于检查 Oracle 和关闭功能。

如果 TCP 9021（或你设置的加载器端口）可访问，但 TCP 9023 未得到验证，则说明加载器正在响应，但尚未确认正确的本地辅助程序。诊断功能本身不会发送可执行文件。如果辅助程序没有响应，请导出包含启动结果的诊断报告。

**Local save processing** 控制解密、加密和重新签名。**Local transfer Oracle** 控制配对及传输会话密钥派生。关闭本地 Oracle 后，传输密钥由已授权的 GarlicSaves 提供，本地处理仍保持启用。

对于固件 5.50，已验证本地解密、重新签名，以及使用 GarlicSaves 传输密钥上传至官方固件 PS5。本地密钥派生和 CoW 加密尚未得到验证。发生故障时不会自动切换至远程服务。

</details>

## 兼容性与隐私

- 并非所有设备、固件和游戏都经过验证。实验性功能可能受到限制。
- 传输过程中请保持应用开启。iOS 对后台执行有限制。
- **Privacy Mode** 可在界面和报告中隐藏受支持的敏感信息，但不会加密存档，也无法保护所有外部屏幕。
- 删除本地存档不会删除 PS5 上的副本、已导出的文件或取消远程任务。
- Activity 日志默认保留三小时，也可以选择 **Keep Forever**。存档、上传历史和队列恢复数据分别管理。

[隐私政策](PRIVACY.md) · [使用条款](TERMS.md) · [安全说明](SECURITY.md) · [第三方声明](THIRD_PARTY_NOTICES.md)

## 支持

请通过 [GitHub Issues](https://github.com/jxzvyy/GarlicTransfer-ios/issues) 报告问题。请提供应用版本、设备系统、PS5 固件、相关操作及已去除敏感信息的日志。

请勿分享凭据、账户 ID、主机标识符或 IP 地址。请按照 [SECURITY.md](SECURITY.md) 私密报告安全漏洞。

<a id="credits"></a>
## 致谢

- [GarlicSaves](https://garlicsaves.com) — 存档处理服务及 API。
- [GarlicTransfer](https://github.com/earthonion/GarlicTransfer) — earthonion 及贡献者开发的原始项目。
- [GarlicTransfer iOS](https://github.com/jxzvyy/GarlicTransfer-ios) — jxzvyy 开发的 iOS 和 iPadOS 移植版。
- [GarlicTransfer Enhanced](https://github.com/Rival99900/GarlicTransferEnhanced) — 其他项目及分发方案的参考。
- [ReRegion Web](https://github.com/m2k7m/re-region-web) — ReRegion 工作流程参考。
- [PlayStation-Titles](https://github.com/andshrew/PlayStation-Titles) — PS5 游戏标题元数据。

## 许可证

GarlicTransfer iOS 根据 [GPL-3.0](LICENSE) 许可证发布。包含的组件保留各自的许可证和来源声明。参见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

游戏封面、插画、徽标和商标属于其各自所有者。GarlicTransfer iOS 是非官方社区项目，与 Sony Interactive Entertainment 没有隶属关系。

<details>
<summary><strong>从源代码构建</strong></summary>

项目使用 SwiftUI，以及用于协议、存档、账户和队列逻辑的共享 Swift Package。

| 路径 | 用途 |
| --- | --- |
| `App/` | iOS 应用、原生传输与 SwiftUI 视图 |
| `Sources/GarlicCore/` | 协议与存档处理 Swift 库 |
| `Tests/GarlicCoreTests/` | 自动化测试 |
| `Scripts/` | 资源生成 |
| `project.yml` | XcodeGen 项目 |
| `.github/` | 问题模板和贡献信息 |

在已安装兼容版本 Xcode 和 XcodeGen 的 macOS 上执行：

```sh
swift test
brew install xcodegen
swift Scripts/GenerateAppIcon.swift
xcodegen generate
xcodebuild -project GarlicTransferIOS.xcodeproj -scheme GarlicTransferIOS \
  -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO ARCHS=arm64 build
```

构建脚本会包含 GPL 本地辅助程序并验证其 SHA-256。许可证和声明一并包含。以上命令仅编译，不进行签名。

最初的集成使 iOS 与桌面和 Android 版本并列。独立修改必须经过审查后，才能宣称与上游同步。

</details>
