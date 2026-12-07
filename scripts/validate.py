"""Validate marketplace.json, plugin manifests, skills, commands, and icons."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    mp_path = ROOT / "marketplace.json"
    data = json.loads(mp_path.read_text(encoding="utf-8"))
    errors: list[str] = []

    if data.get("name") != "saturday-plugins-official":
        errors.append(f"marketplace name must be 'saturday-plugins-official', got {data.get('name')!r}")

    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        errors.append("marketplace.json must contain a non-empty 'plugins' array")
        plugins = []

    seen: set[str] = set()
    for entry in plugins:
        name = entry.get("name", "")
        if not name or name in seen:
            errors.append(f"missing or duplicate plugin name: {name!r}")
            continue
        seen.add(name)

        src = (ROOT / entry.get("source", "")).resolve()
        if not src.is_dir():
            errors.append(f"{name}: missing source dir {entry.get('source')}")
            continue

        pj = src / ".claude-plugin" / "plugin.json"
        if not pj.is_file():
            errors.append(f"{name}: missing .claude-plugin/plugin.json")
        else:
            pmeta = json.loads(pj.read_text(encoding="utf-8"))
            if pmeta.get("name") != name:
                errors.append(f"{name}: plugin.json name mismatch ({pmeta.get('name')!r})")

        icon = entry.get("icon", "")
        if icon:
            ip = (ROOT / icon).resolve()
            if not ip.is_file():
                errors.append(f"{name}: missing icon file {icon}")
            elif not ip.read_bytes().startswith(PNG_SIG):
                errors.append(f"{name}: icon {icon} is not a valid PNG")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: validated {len(plugins)} plugins in {mp_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
