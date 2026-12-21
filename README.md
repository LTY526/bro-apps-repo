# LTY526 Apps — SideStore / AltStore Source

One multi-app SideStore / AltStore source for all personal iOS apps.

## Add to SideStore / AltStore

Copy and add this Source URL in **SideStore → Sources → `+`** (or **AltStore → Browse → Sources → `+`**):

```text
https://raw.githubusercontent.com/LTY526/altstore-source/main/source.json
```

## Publish an Update (Existing App)

```bash
./scripts/publish-app.py \
  --ipa /path/to/bro-finance-0.4.5-unsigned.ipa \
  --notes "What's new in 0.4.5"
```

## Add a New App (e.g., Scanner App)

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

`publish-app.py` automatically reads `CFBundleIdentifier`, `CFBundleShortVersionString`, `CFBundleVersion`, `MinimumOSVersion`, and all `NS*UsageDescription` privacy strings from the `.ipa`'s `Info.plist`, computes byte `size` and `sha256`, creates the GitHub Release, uploads the `.ipa`, updates `source.json`, and pushes.
