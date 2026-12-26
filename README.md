<h1 align="center">GarlicTransfer iOS</h1>

<p align="center">
  <strong>PS5 save management for iPhone and iPad.</strong><br>
  Download, manage, decrypt, encrypt, resign and transfer your saves.
</p>

> [!IMPORTANT]
> **This repository is archived.**
>
> Hey everyone, I'm stepping back from maintaining the GarlicTransfer iOS port and archiving it. I jailbroke my own PS5, so this project doesn't spark my interest anymore. I'll still be around, but I won't be building or releasing the iOS app anymore.
>
> The final verified IPA is **0.4.30, build 587**, from [Actions run #64](https://github.com/jxzvyy/GarlicTransfer-iOS/actions/runs/51930207036). You can download it from the [final pre-release](https://github.com/jxzvyy/GarlicTransfer-iOS/releases/tag/v0.4.30-beta.1). The IPA is ad-hoc signed, so re-sign it before you install it.
>
> I left [.github/MAINTAINER_GUIDE.md](https://github.com/jxzvyy/GarlicTransfer-iOS/blob/developer/.github/MAINTAINER_GUIDE.md) on the `developer` branch so anyone can pick it up. Thank you for all the help and patience. I'm happy to answer questions when I'm around, but I won't be maintaining the port.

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
  <a href="#installation">Installation</a> · <a href="#features">Features</a> · <a href="#getting-started">Getting started</a> · <a href="#credits">Credits</a>
  <br>
  <sub><a href="README.md">English</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.pt-BR.md">Português (Brasil)</a> · <a href="README.zh-CN.md">简体中文</a></sub>
</p>

## Features

| Feature | Description |
| --- | --- |
| **PS5 transfers** | Discover and pair your PS5, download original saves and upload compatible saves. |
| **Save processing** | Decrypt, encrypt and resign saves using authorized workers. |
| **Save library** | Organize saves, import and export ZIPs, edit decrypted saves in Files and keep original backups. |
| **PSN accounts** | Detect profiles, save account IDs and choose target accounts. |
| **ReRegion** | Prepare saves for different PPSA title IDs. |
| **Local JB Worker · Experimental** | Use a compatible jailbroken PS5 for save processing or transfer keys. |
| **Personalization** | Custom skins, fonts, appearance and Privacy Mode. |
| **Updates and activity** | Check for updates, manage your queue, view logs and access diagnostics. |

## Installation

> [!WARNING]
> **PS5 firmware and network requirements**
>
> PS5 Data Transfer works on firmware **14.40** and **14.42**, including with PlayStation update DNS blocking enabled.
>
> If you use DNS blocking:
>
> - **Allow:** `fus01.ps5.update.playstation.net`
> - **Keep blocked:** `dXX01.ps5.update.playstation.net` (firmware download URL)
>
> Do not update a separate jailbroken worker console to meet these requirements.

### Requirements

- iPhone or iPad running iOS or iPadOS 17 or newer.
- A compatible PS5 on the same local network through Wi-Fi or Ethernet.
- A GarlicSaves account with the necessary authorization if using remote services.
- A trusted signing app such as [SideStore](https://sidestore.io/), [AltStore Classic](https://faq.altstore.io/altstore-classic/your-altstore) or [Sideloadly](https://sideloadly.io/).

Your transfer console does not need to be jailbroken. The experimental local worker requires a compatible jailbroken PS5.

### Manual installation

1. Download the IPA from [Releases](https://github.com/jxzvyy/GarlicTransfer-ios/releases).
2. Sign and install it using your preferred signing method.
3. Open GarlicTransfer and allow Local Network access.

The IPA requires signing for your device. When updating, preserve existing app data to keep your saves and settings.

### Sideload sources

Use the buttons at the top of this page to add the source through [AltDirect](https://github.com/StikDebug/altdirect), or copy this URL into a compatible signing app:

```text
https://github.com/jxzvyy/GarlicTransfer-ios/releases/latest/download/sideload-source.json
```

The source lists published stable releases. Compatibility with ESign, KSign, Scarlet, LiveContainer and other signing apps may vary.

**AltStore PAL:** Not supported. The source is intended for AltStore Classic and compatible signing apps.

## Getting started

### 1. Connect and authorize

Locate your PS5 or enter its IP address manually. Follow the pairing instructions on your console.

Open **Settings → Oracle** and authorize GarlicSaves using your account and the displayed approval code.

Local save processing and the transfer Oracle can be configured independently.

### 2. Download saves

Open **Download Saves**, select the saves you want to back up and follow the PS5 instructions. Finish the transfer session when downloading is complete.

Original saves are stored in the app library and accessible through Files. You can also save PSN profiles without downloading saves.

### 3. Process saves

Choose an operation in **Saves**:

- **Decrypt:** Prepare an encrypted save for editing.
- **Encrypt:** Prepare a decrypted save for a target PSN account.
- **Resign:** Prepare a compatible encrypted save for a different account.

> [!TIP]
> You do **not** need to resign a save after encrypting it for your PSN Account ID.

Import supported files or select existing saves, choose the target PSN account when required and start the queue in **Activity**. Edit decrypted saves through Files.

Compatible GarlicSaves jobs batch automatically, with up to 20 saves per batch. 

#### Hosted queue

GarlicSaves processing availability depends on server capacity and your account access.

Manage jobs and resume interrupted queues through **Activity**. Accepted jobs and local saves are preserved for recovery.

### 4. Upload saves

See the [PS5 firmware and network requirements](#installation) before transferring.

Open **Upload Saves** and select compatible encrypted or resigned saves for the target account, or eligible original backups from the same download session.

You can also import raw encrypted PS5 images or encrypted ZIPs directly (up to 80 MiB per image). Direct imports preserve the encrypted data but do not verify the account or title or resign the saves. Confirm ownership and compatibility before uploading.

Review the destination title and account, then follow the PS5 prompts under **Settings → System → System Software → Data Transfer**. Keep GarlicTransfer open until the transfer finishes.

> **Important:** Uploads can overwrite or remove console saves. Keep backups and verify the result in-game before deleting any original files.

## ReRegion

Choose a decrypted save, destination PPSA title ID and target account. The app prepares a separate workspace and queues encryption while preserving the original save. The default method changes regional metadata and retains the source keystone. A destination sample or keystone may be supplied when needed.

ReRegion compatibility varies by game. It does not guarantee conversion for every title.

## Experimental features

<details>
<summary><strong>Local JB Worker — setup and compatibility</strong></summary>

The [GarlicSaves server worker](https://github.com/earthonion/garlic-worker) (`garlic-worker-ps5.elf`) is not the local helper. GarlicTransfer iOS bundles the separate [GarlicTransfer local helper](https://github.com/earthonion/GarlicTransfer/tree/dad7aa1d01efaa408ffa85910e44985a1c5a0b11/poc/local_worker) (`garlic-local-worker.elf`). Loading the server worker alone does not make the local backend discoverable. The official volunteer worker remains unchanged.

1. On your own compatible jailbroken PS5, start an ELF loader.
2. In Configure JB Worker, locate the console or enter its IP and firmware and choose **Connect directly by IP**.
3. Enable automatic deployment and choose **Start local helper**. The app deploys its bundled helper if the worker connection is refused.
4. Run JB diagnostics again. A valid local worker greeting on TCP 9023 verifies the protocol, while TCP 9022 and 9024 check Oracle and shutdown reachability.

If TCP 9021 (or your configured loader port) is reachable but 9023 is not verified, the loader is responding but the correct local helper has not been verified. Diagnostics alone never send a payload. Export the diagnostic report including the startup result if the helper does not respond. Firmware eligibility alone does not establish compatibility.

The **Local save processing** switch controls decrypt, encrypt and resign. **Local transfer Oracle** controls pairing and the session-key derivation used by Download Saves and Upload Saves. Turning the transfer switch off uses authorized GarlicSaves for transfer keys only; local save jobs remain local. On firmware 5.50, local decryption and resigning are verified, as is uploading to an official-firmware PS5 using GarlicSaves transfer keys. Local transfer key derivation and CoW encryption are not verified on this firmware. No automatic remote fallback occurs.


</details>

## Compatibility and privacy

- Hardware and firmware coverage is not universal. Experimental features require additional validation.
- Background execution is subject to iOS limits. Keep the app open during console transfers.
- Privacy Mode masks supported information in the interface and reports. It does not encrypt saves or protect every external screen.
- Local deletion does not delete saves on your PS5, remove separate exported copies or cancel hosted jobs.
- Activity logs default to three-hour retention, with a Keep Forever option. Save files, Upload History and queue recovery data are managed separately.

[Privacy Policy](PRIVACY.md) · [Terms of Use](TERMS.md) · [Security](SECURITY.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)

## Support

Report bugs through [GitHub Issues](https://github.com/jxzvyy/GarlicTransfer-ios/issues). Include the app version, device OS, console firmware, operation and relevant redacted logs. Do not share credentials, account IDs, console identifiers or IP addresses. Report security vulnerabilities privately using [SECURITY.md](SECURITY.md).

## Credits

- [GarlicSaves](https://garlicsaves.com) — Save processing service and API.
- [GarlicTransfer](https://github.com/earthonion/GarlicTransfer) — Original project by earthonion and contributors.
- [GarlicTransfer iOS](https://github.com/jxzvyy/GarlicTransfer-ios) — iOS and iPadOS port by jxzvyy.
- [GarlicTransfer Enhanced](https://github.com/Rival99900/GarlicTransferEnhanced) — Additional project and distribution inspiration.
- [ReRegion Web](https://github.com/m2k7m/re-region-web) — ReRegion workflow inspiration.
- [PlayStation-Titles](https://github.com/andshrew/PlayStation-Titles) — PS5 title metadata.

## License

Licensed under [GPL-3.0](LICENSE). Bundled components retain their respective licenses and source notices. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Game covers, artwork, logos and trademarks belong to their respective owners. GarlicTransfer iOS is an unofficial community project and is not affiliated with Sony Interactive Entertainment.

<details>
<summary><strong>Building from source</strong></summary>

The port uses SwiftUI for the native application and a Swift package for shared protocol, archive, account and queue logic.

| Path | Purpose |
| --- | --- |
| `App/` | iOS application, native transfer transport and SwiftUI views |
| `Sources/GarlicCore/` | Swift protocol and save-processing library |
| `Tests/GarlicCoreTests/` | Automated core tests |
| `Scripts/` | Build-time resource generation |
| `project.yml` | XcodeGen application project |
| `.github/` | Issue templates and repository contribution metadata |

On macOS with a compatible Xcode and XcodeGen:

```sh
swift test
brew install xcodegen
swift Scripts/GenerateAppIcon.swift
xcodegen generate
xcodebuild -project GarlicTransferIOS.xcodeproj -scheme GarlicTransferIOS \
  -configuration Release -sdk iphoneos -destination 'generic/platform=iOS' \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO ARCHS=arm64 build
```

The helper build scripts bundle the GPL local worker and verify its SHA-256. Application and helper licenses and source notices are bundled. The command above compiles without signing.

The initial upstream integration places iOS alongside desktop and Android. Subsequent standalone changes require a separately reviewed synchronization before claiming upstream parity.

</details>

