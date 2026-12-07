"""Strict validator for MershLab/saturday-plugins marketplace."""

from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def _has_frontmatter(text: str, required_keys: tuple[str, ...]) -> list[str]:
    norm = text.replace("\r\n", "\n")
    if not norm.startswith("---\n"):
        return ["missing YAML frontmatter"]
    end = norm.find("\n---\n", 4)
    if end == -1:
        return ["unterminated YAML frontmatter"]
    header = norm[4:end]
    missing = [k for k in required_keys if f"{k}:" not in header]
    return [f"missing frontmatter key '{k}'" for k in missing]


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

        raw_src = str(entry.get("source", ""))
        if "\\" in raw_src:
            errors.append(f"{name}: source path must use POSIX forward slashes: {raw_src!r}")
        src = (ROOT / raw_src).resolve()
        if not src.is_dir() or ROOT not in src.parents:
            errors.append(f"{name}: invalid source dir {entry.get('source')}")
            continue

        pj = src / ".claude-plugin" / "plugin.json"
        if not pj.is_file():
            errors.append(f"{name}: missing .claude-plugin/plugin.json")
        else:
            pmeta = json.loads(pj.read_text(encoding="utf-8"))
            if pmeta.get("name") != name:
                errors.append(f"{name}: plugin.json name mismatch ({pmeta.get('name')!r})")
            if pmeta.get("version") != entry.get("version"):
                errors.append(f"{name}: version mismatch between marketplace.json and plugin.json")

        # Skills
        skills = list((src / "skills").glob("*/SKILL.md")) if (src / "skills").is_dir() else []
        if not skills:
            errors.append(f"{name}: must include at least one skills/*/SKILL.md")
        for sf in skills:
            txt = sf.read_text(encoding="utf-8")
            for msg in _has_frontmatter(txt, ("name", "description")):
                errors.append(f"{name}/{sf.name}: {msg}")
            if len(txt.strip()) < 300:
                errors.append(f"{name}/{sf.name}: skill too short (<300 chars)")

        # Commands
        cmds = list((src / "commands").glob("*.md")) if (src / "commands").is_dir() else []
        if not cmds:
            errors.append(f"{name}: must include at least one commands/*.md")
        for cf in cmds:
            txt = cf.read_text(encoding="utf-8")
            for msg in _has_frontmatter(txt, ("description",)):
                errors.append(f"{name}/{cf.name}: {msg}")
            if len(txt.strip()) < 120:
                errors.append(f"{name}/{cf.name}: command too short (<120 chars)")

        # Agents
        agents = list((src / "agents").glob("*.md")) if (src / "agents").is_dir() else []
        if not agents:
            errors.append(f"{name}: must include at least one agents/*.md")
        for af in agents:
            txt = af.read_text(encoding="utf-8")
            for msg in _has_frontmatter(txt, ("name", "description")):
                errors.append(f"{name}/{af.name}: {msg}")
            if len(txt.strip()) < 150:
                errors.append(f"{name}/{af.name}: agent too short (<150 chars)")

        # Icon (must be 64x64 PNG inside repo)
        icon = entry.get("icon", "")
        if not icon:
            errors.append(f"{name}: missing icon field")
        elif "\\" in str(icon):
            errors.append(f"{name}: icon path must use POSIX forward slashes: {icon!r}")
        else:
            ip = (ROOT / icon).resolve()
            if not ip.is_file() or ROOT not in ip.parents:
                errors.append(f"{name}: missing or out-of-tree icon {icon}")
            else:
                raw = ip.read_bytes()
                if not raw.startswith(PNG_SIG):
                    errors.append(f"{name}: icon {icon} is not a valid PNG")
                else:
                    w, h = struct.unpack(">II", raw[16:24])
                    if (w, h) != (64, 64):
                        errors.append(f"{name}: icon {icon} is {w}x{h}, expected 64x64")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: validated {len(plugins)} launch-quality plugins in {mp_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
