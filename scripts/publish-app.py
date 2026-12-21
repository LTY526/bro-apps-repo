#!/usr/bin/env python3
"""Publish an unsigned .ipa into this multi-app SideStore / AltStore source repo.

Works for both existing apps (matched by CFBundleIdentifier) and brand-new apps.
Reads CFBundleIdentifier, CFBundleDisplayName, CFBundleShortVersionString,
CFBundleVersion, MinimumOSVersion, and NS*UsageDescription privacy keys directly
from the .ipa's Info.plist, uploads the .ipa to a GitHub Release on this repo,
prepends the new version entry in source.json, and commits + pushes.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import plistlib
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_PATH = REPO_ROOT / "source.json"
ICONS_DIR = REPO_ROOT / "icons"
DEFAULT_GH_REPO = "LTY526/altstore-source"
DEFAULT_BRANCH = "main"


def run(cmd: list[str], cwd: Path | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    print("+", " ".join(cmd))
    return subprocess.run(cmd, cwd=cwd, text=True, check=check)


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "app"


def inspect_ipa(ipa_path: Path) -> dict:
    size = ipa_path.stat().st_size
    sha256 = hashlib.sha256(ipa_path.read_bytes()).hexdigest()
    with zipfile.ZipFile(ipa_path) as zf:
        plist_names = [
            name for name in zf.namelist()
            if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", name)
        ]
        if not plist_names:
            sys.exit(f"Error: No Payload/*.app/Info.plist found inside {ipa_path}")
        info = plistlib.loads(zf.read(plist_names[0]))

    bundle_id = info.get("CFBundleIdentifier")
    version = str(info.get("CFBundleShortVersionString", "")).strip()
    build = str(info.get("CFBundleVersion", "")).strip()
    if not bundle_id or not version or not build:
        sys.exit(f"Error: Missing required Info.plist keys (bundle={bundle_id!r}, version={version!r}, build={build!r})")

    privacy = {
        k: str(v)
        for k, v in sorted(info.items())
        if k.startswith("NS") and k.endswith("UsageDescription") and isinstance(v, str)
    }

    return {
        "bundleIdentifier": bundle_id,
        "displayName": info.get("CFBundleDisplayName") or info.get("CFBundleName") or bundle_id,
        "version": version,
        "buildVersion": build,
        "minOSVersion": str(info.get("MinimumOSVersion", "17.0")),
        "size": size,
        "sha256": sha256,
        "privacy": privacy,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish an iOS IPA to LTY526/altstore-source.")
    parser.add_argument("--ipa", required=True, help="Path to the .ipa file")
    parser.add_argument("--notes", default="", help="Release notes for this version")
    parser.add_argument("--icon", help="Optional path to app icon PNG (copied to icons/<bundleIdentifier>.png)")
    parser.add_argument("--name", help="Override app display name (for new apps or renames)")
    parser.add_argument("--subtitle", help="App subtitle (required for brand-new apps, optional for updates)")
    parser.add_argument("--description", help="Full app localizedDescription (for new apps or updates)")
    parser.add_argument("--developer", default="LTY526", help="Developer name for new apps")
    parser.add_argument("--tint", default="#126451", help="Hex tint color (e.g. #2563EB) for new apps")
    parser.add_argument(
        "--category",
        default="utilities",
        choices=["developer", "entertainment", "games", "lifestyle", "other", "photo-video", "social", "utilities"],
        help="AltStore/SideStore category for new apps",
    )
    parser.add_argument("--slug", help="Custom release tag prefix (defaults to slugified app name)")
    parser.add_argument("--repo", default=DEFAULT_GH_REPO, help="GitHub repo (owner/name)")
    parser.add_argument("--branch", default=DEFAULT_BRANCH, help="Git branch for raw icon/source URLs")
    parser.add_argument("--dry-run", action="store_true", help="Inspect and print changes without uploading or pushing")
    args = parser.parse_args()

    ipa_path = Path(args.ipa).expanduser().resolve()
    if not ipa_path.is_file():
        sys.exit(f"Error: IPA not found: {ipa_path}")

    meta = inspect_ipa(ipa_path)
    bundle_id = meta["bundleIdentifier"]
    app_name = args.name or meta["displayName"]
    app_slug = args.slug or slugify(app_name)
    tag = f"{app_slug}-v{meta['version']}-b{meta['buildVersion']}"
    asset_name = ipa_path.name
    download_url = f"https://github.com/{args.repo}/releases/download/{tag}/{asset_name}"
    icon_rel = f"icons/{bundle_id}.png"
    icon_url = f"https://raw.githubusercontent.com/{args.repo}/{args.branch}/{icon_rel}"

    source = json.loads(SOURCE_PATH.read_text(encoding="utf-8"))
    apps: list[dict] = source.setdefault("apps", [])
    existing = next((a for a in apps if a.get("bundleIdentifier") == bundle_id), None)

    if args.icon:
        icon_src = Path(args.icon).expanduser().resolve()
        if not icon_src.is_file():
            sys.exit(f"Error: Icon not found: {icon_src}")
        if not args.dry_run:
            ICONS_DIR.mkdir(parents=True, exist_ok=True)
            shutil.copy2(icon_src, REPO_ROOT / icon_rel)
    elif existing is None and not (REPO_ROOT / icon_rel).is_file():
        sys.exit(f"Error: Brand-new app {bundle_id} requires --icon /path/to/icon.png")

    now_iso = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    version_entry = {
        "version": meta["version"],
        "buildVersion": meta["buildVersion"],
        "date": now_iso,
        "localizedDescription": args.notes or f"{app_name} v{meta['version']} (build {meta['buildVersion']})",
        "downloadURL": download_url,
        "size": meta["size"],
        "sha256": meta["sha256"],
        "minOSVersion": meta["minOSVersion"],
    }

    if existing is None:
        app_entry = {
            "name": app_name,
            "bundleIdentifier": bundle_id,
            "developerName": args.developer,
            "subtitle": args.subtitle or f"{app_name} for iOS",
            "localizedDescription": args.description or args.subtitle or f"{app_name} for iOS.",
            "iconURL": icon_url,
            "tintColor": args.tint,
            "category": args.category,
            "screenshots": [],
            "versions": [version_entry],
            "appPermissions": {
                "entitlements": [],
                "privacy": meta["privacy"],
            },
        }
        apps.append(app_entry)
        featured = source.setdefault("featuredApps", [])
        if bundle_id not in featured:
            featured.append(bundle_id)
    else:
        if args.name:
            existing["name"] = args.name
        if args.subtitle:
            existing["subtitle"] = args.subtitle
        if args.description:
            existing["localizedDescription"] = args.description
        if args.icon:
            existing["iconURL"] = icon_url
        existing.setdefault("appPermissions", {"entitlements": [], "privacy": {}})["privacy"] = meta["privacy"]
        versions = [
            v for v in existing.get("versions", [])
            if not (v.get("version") == meta["version"] and str(v.get("buildVersion", "")) == meta["buildVersion"])
        ]
        versions.insert(0, version_entry)
        existing["versions"] = versions

    if args.dry_run:
        print(json.dumps(source, indent=2))
        print(f"[dry-run] Would create/update release {tag} on {args.repo} with {ipa_path}")
        return

    # Ensure we are up-to-date before modifying source.json
    run(["git", "pull", "--rebase", "origin", args.branch], cwd=REPO_ROOT)

    # Create or replace GitHub Release asset
    view = subprocess.run(
        ["gh", "release", "view", tag, "--repo", args.repo],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if view.returncode == 0:
        run(["gh", "release", "upload", tag, str(ipa_path), "--repo", args.repo, "--clobber"])
    else:
        run([
            "gh", "release", "create", tag, str(ipa_path),
            "--repo", args.repo,
            "--title", f"{app_name} v{meta['version']} (build {meta['buildVersion']})",
            "--notes", version_entry["localizedDescription"],
        ])

    SOURCE_PATH.write_text(json.dumps(source, indent=2) + "\n", encoding="utf-8")

    run(["git", "add", "source.json", "icons"], cwd=REPO_ROOT)
    status = subprocess.run(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True, capture_output=True)
    if status.stdout.strip():
        run(["git", "commit", "-m", f"release({app_slug}): v{meta['version']} (build {meta['buildVersion']})"], cwd=REPO_ROOT)
        run(["git", "push", "origin", args.branch], cwd=REPO_ROOT)

    print(f"\nPublished {app_name} v{meta['version']} (build {meta['buildVersion']})!")
    print(f"Source URL: https://raw.githubusercontent.com/{args.repo}/{args.branch}/source.json")
    print(f"Download URL: {download_url}")


if __name__ == "__main__":
    main()
