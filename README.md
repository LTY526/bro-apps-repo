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
| <img src="icons/local.bro-finance.ios.png" alt="bro-finance" width="44" align="middle">&nbsp; **[bro-finance](https://github.com/LTY526/bro-finance)** | Local-first personal finance ledger with native iOS 26 transaction entry, historical FX snapshots & live rate sync, split bills & repayments, trackable loans with dated sync adjustments, savings pots, budgets, recurring schedules, Apple Shortcuts, append-only audit log, auto-backups, and receipt attachments. | `v0.6.0` (b16) | iOS 26.0 | [GitHub](https://github.com/LTY526/bro-finance) • [Download `.ipa`](https://github.com/LTY526/bro-apps-repo/releases/download/bro-finance-v0.6.0-b16/bro-finance-0.6.0-unsigned.ipa) • [Install Guide](https://github.com/LTY526/bro-finance/blob/main/INSTALL.md) |
| <img src="icons/local.bro-scanner.ios.png" alt="bro-scanner" width="44" align="middle">&nbsp; **[bro-scanner](https://github.com/LTY526/bro-scanner)** | Local-first document scanner with VisionKit capture, virtual folders & multi-item drag flocking, lossless PDF import preservation, batch exports (individual files or folder-structured ZIP with per-doc overrides), non-destructive editing and native QuickLook Markup, and automatic Files app sync. | `v0.1.3` (b4) | iOS 26.0 | [GitHub](https://github.com/LTY526/bro-scanner) • [Download `.ipa`](https://github.com/LTY526/bro-apps-repo/releases/download/bro-scanner-v0.1.3-b4/bro-scanner-0.1.3-unsigned.ipa) |
| <img src="icons/local.bro-watch.ios.png" alt="bro-watch" width="44" align="middle">&nbsp; **[bro-watch](https://github.com/LTY526/bro-watch-ios)** | Native iOS 26 client for self-hosted `bro-watch` servers with multi-server switching, customizable Discover shelves, search, Jellyfin availability, 1-credit media requests, live SSE notifications & credits, and full Admin controls (Source Picker, batch season matcher, Folder Browser, Downloads queue, Users, Server Settings, and Outbox). | `v0.1.0` (b1) | iOS 26.0 | [GitHub](https://github.com/LTY526/bro-watch-ios) • [Download `.ipa`](https://github.com/LTY526/bro-apps-repo/releases/download/bro-watch-v0.1.0-b1/bro-watch-0.1.0-unsigned.ipa) |

<details>
  <summary>Latest release notes &amp; metadata</summary>

### bro-finance `v0.6.0` (build 16)
- Dated loan balance sync adjustments (preserving historical loan charts) & safe `v2 → v3` migration with permanent `ledger.pre-v3.json` backup
- Daily USD-anchored historical FX snapshots with **Past reports** toggle (**Transaction date rate** default vs **Current rate**), pinned manual rate overrides, and optional keyless Frankfurter live rate sync (**Off** by default)
- Append-only local Audit Log (`audit-log.jsonl`) bundled in ZIP backups with PrivacyLock amount masking and collapsible Transaction Detail Change History
- Change-aware local Auto Backups with SHA-256 deduplication, optional Files mirror, and fail-closed pre-destructive safety snapshots
- Native iOS 26 transaction composer, 4×4 contextual cent keypad, borderless Apple Calendar picker, and Insights `Income | Spending` breakdown

- **Bundle ID**: `local.bro-finance.ios`
- **SHA-256**: `80dfca967e332d15107ad16097746d4c3dc0916548a0bfcabb64118059f7c110`

### bro-scanner `v0.1.3` (build 4)
- Batch export multiple selected folders and documents in one go
- Batch Export modal with global defaults (Original / PDF / JPEG and High / Standard / Compact) plus one-tap per-document format & quality overrides
- Export as Individual Files or as a folder-structured ZIP archive (grouped docs in subfolders, ungrouped docs at root) without cluttering saved Formats
- Unified multi-select across folders and documents with Export, Move, and safe batch Delete
- Standardized unified format handlers, import/export pipelines, and updated documentation & screenshots

- **Bundle ID**: `local.bro-scanner.ios`
- **SHA-256**: `49994eb1fa9dabebf78efdd583c270158067e4b8d221b0653c184b34c3cb3d77`

### bro-watch `v0.1.0` (build 1)
- Connect to any self-hosted `bro-watch` server (HTTPS, LAN, or Tailscale) with multi-server switching and 90-day sliding Bearer sessions stored in Keychain
- Ocean Teal Light, Dark & System theme with native iOS 26 Liquid Glass navigation and full web feature parity
- Customizable Discover shelves, instant search, Title Detail with Jellyfin availability & clickable IMDb links, and 1-credit movie/series request creation
- Live SSE updates for Requests, Credits, Notifications Inbox, and Admin Downloads with live tab badges
- Full Admin suite: Source Picker with batch season matching, Folder Browser with Jellyfin/Smart naming & No-Clobber protection, Downloads queue controls, Users & per-user Credits, all 5 Server Settings pages, and Outbox job retry

- **Bundle ID**: `local.bro-watch.ios`
- **SHA-256**: `654a7476f730f3f6fa0b4588631eddb4d9cb59bf15b0627c2d279b300bbc3e2a`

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
