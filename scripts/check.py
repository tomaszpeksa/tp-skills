#!/usr/bin/env python3
"""Check that the skills and plugin files fit together. Run: python3 scripts/check.py"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".agents/plugins/marketplace.json",
    ".antigravity-plugin/plugin.json",
    "package.json",
]


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    lines = match.group(1).splitlines() if match else []
    return dict(line.split(": ", 1) for line in lines if ": " in line)


def main():
    errors = []
    names = {path.name for path in SKILLS.iterdir() if path.is_dir()}

    for name in sorted(names):
        folder = SKILLS / name
        skill = folder / "SKILL.md"
        if not skill.is_file():
            errors.append(f"{name}: SKILL.md is missing")
            continue
        meta = frontmatter(skill.read_text())
        if meta.get("name") != name:
            errors.append(f"{name}: name in SKILL.md is {meta.get('name')!r}")
        if not meta.get("description"):
            errors.append(f"{name}: description is missing")

        for page in folder.rglob("*.md"):
            # Templates and examples link to files of the project that uses them.
            if "templates" in page.parts or page.name.startswith("example-"):
                continue
            text = re.sub(r"```.*?```", "", page.read_text(), flags=re.S)
            for target in re.findall(r"\]\(([^)\s]+)\)", text):
                file = target.split("#")[0]
                if file in ("", "…") or re.match(r"[a-z]+:", file):
                    continue
                path = (page.parent / file).resolve()
                if not path.is_relative_to(folder) or not path.exists():
                    errors.append(f"{page.relative_to(ROOT)}: broken link {target}")

        for page in folder.rglob("*.yaml"):
            for used in re.findall(r"\$([a-z][a-z-]+)", page.read_text()):
                if used not in names:
                    errors.append(f"{page.relative_to(ROOT)}: unknown skill {used}")

    listed = re.findall(r"^- \[`([a-z-]+)`\]\(skills/", (ROOT / "README.md").read_text(), re.M)
    if sorted(listed) != sorted(names):
        errors.append(f"README.md: skill list differs: {sorted(set(listed) ^ names) or 'duplicates'}")

    for manifest in MANIFESTS:
        data = json.loads((ROOT / manifest).read_text())
        for entry in [data, *data.get("plugins", [])]:
            if entry["name"] != "tp-skills":
                errors.append(f"{manifest}: name is {entry['name']!r}")
            if "version" in entry:
                errors.append(f"{manifest}: remove version, or updates stop arriving")

    for path in ROOT.rglob("*"):
        if path.is_symlink() and ".git" not in path.relative_to(ROOT).parts:
            errors.append(f"{path.relative_to(ROOT)}: symlinks are lost on install")

    print("\n".join(errors) or f"{len(names)} skills OK")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
