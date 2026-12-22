<h1 align="center">
  Bro Apps
</h1>

<h4 align="center">Multi-app <a href="https://sidestore.io/" target="_blank">SideStore</a> &amp; <a href="https://altstore.io/" target="_blank">AltStore</a> source for personal iOS apps by <a href="https://github.com/LTY526" target="_blank">me</a>.</h4>

<p align="center">
  <a href="#included-apps">Included Apps</a> •
  <a href="#add-to-sidestore--altstore">Add Source</a> •
  <a href="#manual-download">Manual Download</a> •
  <a href="#publishing-maintainer">Publishing</a>
</p>

<div align="center">

  [![Source JSON](https://img.shields.io/badge/SideStore%20%2F%20AltStore-source.json-126451?logo=apple&logoColor=white)](https://raw.githubusercontent.com/LTY526/bro-apps-repo/main/source.json)
  [![GitHub Releases](https://img.shields.io/github/v/release/LTY526/bro-apps-repo?label=Latest%20Release)](https://github.com/LTY526/bro-apps-repo/releases)
  [![Platform](https://img.shields.io/badge/iOS-26%2B-007AFF?logo=apple&logoColor=white)](#included-apps)

</div>

## Included Apps

| App | Description | Latest | Min iOS | Links |
| --- | --- | --- | --- | --- |
| <img src="icons/local.bro-finance.ios.png" alt="bro-finance" width="44" align="middle">&nbsp; **[bro-finance](https://github.com/LTY526/bro-finance)** | Local-first personal finance ledger with multi-currency accounts, split bills & repayments, daily/monthly-rest loan tracking, savings pots, budgets, recurring schedules, Apple Shortcuts, and receipt attachments. | `v0.4.4` (b14) | iOS 26.0 | [GitHub](https://github.com/LTY526/bro-finance) • [Download `.ipa`](https://github.com/LTY526/bro-apps-repo/releases/download/bro-finance-v0.4.4-b14/bro-finance-0.4.4-unsigned.ipa) • [Install Guide](https://github.com/LTY526/bro-finance/blob/main/INSTALL.md) |
| <img src="icons/local.bro-scanner.ios.png" alt="bro-scanner" width="44" align="middle">&nbsp; **[bro-scanner](https://github.com/LTY526/bro-scanner)** | Local-first document scanner with VisionKit capture, virtual folders & multi-item drag flocking, lossless PDF import preservation, batch exports (individual files or folder-structured ZIP with per-doc overrides), non-destructive editing and native QuickLook Markup, and automatic Files app sync. | `v0.1.3` (b4) | iOS 26.0 | [GitHub](https://github.com/LTY526/bro-scanner) • [Download `.ipa`](https://github.com/LTY526/bro-apps-repo/releases/download/bro-scanner-v0.1.3-b4/bro-scanner-0.1.3-unsigned.ipa) |

<details>
  <summary>Latest release notes &amp; metadata</summary>

### bro-finance `v0.4.4` (build 14)
- Individual repayment rows on Home (traceable by repayment date without counting as income)
- Split Bill auto-scrolls to the active friend's custom share input
- Fixed Repayment flow to advance forward from Account to Date
- Theme-reactive Dark & Light backgrounds across all 6 presets
- Compact Add Transaction layout, calendar date selector & universal custom amount keypad

- **Bundle ID**: `local.bro-finance.ios`
- **SHA-256**: `74fa3de727b427e6cfb5d9744e53674cfb354f7ab45ba0a731a35ea79e801878`

### bro-scanner `v0.1.3` (build 4)
- Batch export multiple selected folders and documents in one go
- Batch Export modal with global defaults (Original / PDF / JPEG and High / Standard / Compact) plus one-tap per-document format & quality overrides
- Export as Individual Files or as a folder-structured ZIP archive (grouped docs in subfolders, ungrouped docs at root) without cluttering saved Formats
- Unified multi-select across folders and documents with Export, Move, and safe batch Delete
- Standardized unified format handlers, import/export pipelines, and updated documentation & screenshots

- **Bundle ID**: `local.bro-scanner.ios`
- **SHA-256**: `49994eb1fa9dabebf78efdd583c270158067e4b8d221b0653c184b34c3cb3d77`

</details>

## Add to SideStore / AltStore

Copy and add this Source URL in **SideStore → Sources → `+`** (or **AltStore → Browse → Sources → `+`**):

```text
https://raw.githubusercontent.com/LTY526/bro-apps-repo/main/source.json
```

> [!TIP]
> Once added, new releases published to [source.json](source.json) appear automatically in SideStore / AltStore with one-tap updates.

## Manual Download

All unsigned `.ipa` builds and version histories are also hosted on the [Releases](https://github.com/LTY526/bro-apps-repo/releases) page if you prefer installing with **Sideloadly** or another sideloading tool.

> [!NOTE]
> These `.ipa` archives are unsigned and require signing with your Apple ID via SideStore, AltStore, Sideloadly, or Xcode.

## Publishing (Maintainer)

<details>
  <summary>How to publish an update or add a new app with <code>scripts/publish-app.py</code></summary>

### Publish an Update (Existing App)

```bash
./scripts/publish-app.py \
  --ipa /path/to/bro-finance-0.4.5-unsigned.ipa \
  --notes "What's new in 0.4.5"
```

### Add a New App

```bash
./scripts/publish-app.py \
  --ipa /path/to/scanner-0.1.0-unsigned.ipa \
  --icon /path/to/scanner-icon.png \
  --name "My Scanner" \
  --subtitle "Fast document scanner" \
  --description "Local-first document & receipt scanner." \
  --tint "#2563EB" \
  --notes "Initial release"
```

[scripts/publish-app.py](scripts/publish-app.py) automatically reads `CFBundleIdentifier`, `CFBundleShortVersionString`, `CFBundleVersion`, `MinimumOSVersion`, and all `NS*UsageDescription` privacy strings from the `.ipa`'s `Info.plist`, computes byte `size` and `sha256`, creates the GitHub Release, uploads the `.ipa`, updates [source.json](source.json), and commits + pushes.

</details>
