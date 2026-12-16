#!/usr/bin/env python3
"""Regenerate the manifest count and version table in README.md from bucket/*.json."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUCKET = ROOT / "bucket"
README = ROOT / "README.md"
HEADING = "## 应用清单"
HEADER_RE = re.compile(r"^\|\s*Name\s*\|\s*Version\s*\|\s*Description\s*\|\s*$")


def load_manifests() -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for path in sorted(BUCKET.glob("*.json"), key=lambda p: p.stem.casefold()):
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))
        except Exception as exc:  # leave the broken manifest for the workflow to report
            print(f"skip invalid manifest {path.name}: {exc}", file=sys.stderr)
            continue
        if not isinstance(data, dict):
            continue
        version = str(data.get("version", "")).strip()
        description = " ".join(str(data.get("description", "")).split()).replace("|", "\\|")
        if version:
            rows.append((path.stem, version, description))
    return rows


def main() -> int:
    lines = README.read_text(encoding="utf-8").splitlines()
    heading_idx = next((i for i, l in enumerate(lines) if l.startswith(HEADING)), None)
    header_idx = next((i for i, l in enumerate(lines) if HEADER_RE.match(l)), None)
    if heading_idx is None or header_idx is None:
        raise SystemExit("README.md: cannot find 应用清单 heading or table header")

    end = header_idx + 2
    old_descriptions: dict[str, str] = {}
    while end < len(lines) and lines[end].lstrip().startswith("|"):
        parts = lines[end].split("|")
        if len(parts) >= 4:
            old_descriptions[parts[1].strip()] = parts[3].strip()
        end += 1

    manifests = load_manifests()
    if not manifests:
        raise SystemExit("README.md: no valid manifest found in bucket/")

    table = ["| Name | Version | Description |", "| :--- | :--- | :--- |"]
    for name, version, description in manifests:
        # Keep the hand-written README description when the row already exists.
        table.append(f"| {name} | {version} | {old_descriptions.get(name, description)} |")

    lines[heading_idx] = f"{HEADING}（共 {len(manifests)} 个）"
    lines[header_idx:end] = table
    README.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"README.md: {len(manifests)} manifests written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
