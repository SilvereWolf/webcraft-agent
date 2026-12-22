#!/usr/bin/env python3
"""Assemble the local Codex marketplace package from this checkout."""

import fcntl
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNTIME_PATHS = (
    ".codex-plugin/plugin.json", "adapters/codex/skills", "agents/webcraft-agent.md",
    "skills", "LICENSE", "THIRD_PARTY_LICENSES.md", "UPSTREAM_LOCK.json",
)
LOCAL_DIRS = {
    "node_modules", "__pycache__", "venv", "target", "dist", "build", "coverage",
    ".venv", ".cache", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".tox", ".next",
}
ICM_RESOURCES = {
    "references": ("core.md", "forms.md", "bundle-from-sources.md", "system-map.md"),
    "assets/templates": (
        "entry.md", "CONTEXT.md", "stage-CONTEXT.md", "questionnaire.md",
        "context-map-node.md", "context-map-schema.md", "object.md", "process.md",
        "concept.md", "source.md", "plan.md", "claim.md", "bundle-schema.md", "keep-out.txt",
    ),
    "scripts": ("index.py", "links.py", "quotes.py", "viz.py"),
}


def validate_package(staged):
    required = [
        ".codex-plugin/plugin.json", "adapters/codex/skills/webcraft-agent/SKILL.md",
        "agents/webcraft-agent.md", "skills/skill-router/SKILL.md", "skills/icm-architect/SKILL.md",
        "skills/icm-architect/LICENSE", "LICENSE", "THIRD_PARTY_LICENSES.md", "UPSTREAM_LOCK.json",
        "skills/motion-director/SKILL.md", "skills/higgsfield-video/SKILL.md",
        "skills/video-optimizer/SKILL.md", "skills/motion-qa/SKILL.md",
        "skills/higgsfield-video/scripts/shot.py", "skills/video-optimizer/scripts/encode.py",
        "skills/motion-qa/scripts/verify.py",
        "skills/design-continuity/SKILL.md", "skills/design-continuity/scripts/check_receipt.py",
        "skills/design-continuity/acceptance.md", "skills/design-continuity/scripts/check_slice.py",
        "skills/design-continuity/scripts/check_brand_gate.py", "skills/design-continuity/scripts/check_screen_set.py",
    ]
    for folder, names in ICM_RESOURCES.items():
        required.extend(f"skills/icm-architect/{folder}/{name}" for name in names)
    lock = json.loads((staged / "UPSTREAM_LOCK.json").read_text())
    for upstream in lock["upstreams"]:
        required.extend(f"skills/{name}/SKILL.md" for name in upstream["bundledSkills"])
    for path in required:
        if not (staged / path).is_file():
            raise ValueError(f"Missing package source: {path}")


def build(root):
    destination = root / "build/codex/webcraft-agent"
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Git's standard excludes cover repository, user, and .git/info/exclude rules.
    # Exclude dependency trees before walking them, even in a fresh clone.
    args = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    args.extend(f"--exclude={name}/" for name in sorted(LOCAL_DIRS))
    files = subprocess.check_output([*args, "--", *RUNTIME_PATHS], cwd=root)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        staged = Path(temp) / "package"
        for encoded in files.split(b"\0"):
            if not encoded:
                continue
            relative = Path(os.fsdecode(encoded))
            if LOCAL_DIRS.intersection(relative.parts) or any(part.startswith(".git") for part in relative.parts):
                continue
            if relative.suffix in {".pyc", ".pyo"} or (relative.name.startswith(".env") and relative.name != ".env.example"):
                continue
            source = root / relative
            if not source.is_file():
                continue
            if source.resolve() != source:
                raise ValueError(f"Unexpected symlink in plugin sources: {relative}")
            output = staged / relative
            output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, output)

        validate_package(staged)
        # Serialize publishers and retain the previous complete build until replacement succeeds.
        with (destination.parent / ".build.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            previous = Path(temp) / "previous"
            if destination.exists():
                destination.rename(previous)
            try:
                staged.rename(destination)
            except OSError:
                if previous.exists():
                    previous.rename(destination)
                raise
    return destination


if __name__ == "__main__":
    print(build(ROOT))
