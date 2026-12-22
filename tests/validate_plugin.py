#!/usr/bin/env python3
"""Structural validator for the webcraft-agent Antigravity plugin repository."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

ALLOWED_PLUGIN_KEYS = {
    "name",
    "displayName",
    "description",
    "version",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}

EXPECTED_SKILLS = [
    "motion-director", "higgsfield-video", "video-optimizer", "motion-qa",
    "scope",
    "audit",
    "architect",
    "icm-architect",
    "develop",
    "design-continuity",
    "check",
    "test",
    "document",
    "sync",
    "debug",
    "web-quality-audit",
    "accessibility",
    "best-practices",
    "core-web-vitals",
    "performance",
    "seo",
    "senior-backend-dev",
    "nano-banana-parallax",
    "nano-banana-live2d",
    "no-ai-slop",
    "stop-slop",
    "remove-ai-watermarks",
    "skill-router",
]

EXPECTED_UPSTREAMS = {
    "jsmastery-skills",
    "icm-architect",
    "no-ai-slop",
    "stop-slop",
    "remove-ai-watermarks",
    "skill-router",
    "web-quality-skills",
    "senior-backend-dev",
    "nano-banana-3-skills",
}

SUPPORTED_MERMAID_HEADERS = (
    "flowchart ",
    "graph ",
    "sequenceDiagram",
    "stateDiagram-v2",
    "stateDiagram",
    "classDiagram",
    "erDiagram",
    "xychart-beta",
)


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse top-level YAML frontmatter scalars, including > and | block scalars."""
    match = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not match:
        return {}
    fields: dict[str, str] = {}
    lines = match.group(1).splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if ":" in line and not line.startswith(" ") and not line.startswith("-"):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">", "|", ">-", "|-"):
                block_lines: list[str] = []
                i += 1
                while i < len(lines) and (lines[i].startswith(" ") or lines[i].strip() == ""):
                    if lines[i].strip():
                        block_lines.append(lines[i].strip())
                    i += 1
                fields[key] = " ".join(block_lines)
                continue
            fields[key] = val.strip('"').strip("'")
        i += 1
    return fields


def fail(msg: str, errors: list[str]) -> None:
    errors.append(msg)


def validate() -> list[str]:
    errors: list[str] = []

    # 1. plugin.json
    plugin_path = REPO_ROOT / "plugin.json"
    if not plugin_path.is_file():
        fail("Missing plugin.json", errors)
    else:
        plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
        unknown = set(plugin.keys()) - ALLOWED_PLUGIN_KEYS
        if unknown:
            fail(f"plugin.json contains unsupported top-level keys: {sorted(unknown)}", errors)
        if plugin.get("name") != "webcraft-agent":
            fail("plugin.json name must be 'webcraft-agent'", errors)
        logo_rel = plugin.get("logo", "")
        if not logo_rel or not (REPO_ROOT / logo_rel).is_file():
            fail(f"Missing plugin logo file: {logo_rel!r}", errors)
        prompts = plugin.get("suggestedPrompts", [])
        if not isinstance(prompts, list) or not (1 <= len(prompts) <= 3):
            fail("plugin.json suggestedPrompts must have 1-3 entries", errors)

    # 2. hooks.json & hook script
    hooks_path = REPO_ROOT / "hooks.json"
    if not hooks_path.is_file():
        fail("Missing hooks.json at plugin root", errors)
    else:
        hooks = json.loads(hooks_path.read_text(encoding="utf-8"))
        hook_cfg = hooks.get("webcraft-auto-summon", {})
        pre_inv = hook_cfg.get("PreInvocation", [])
        if not pre_inv:
            fail("hooks.json missing webcraft-auto-summon.PreInvocation entries", errors)
    hook_script = REPO_ROOT / "hooks" / "auto-summon.py"
    if not hook_script.is_file() or not os.access(hook_script, os.X_OK):
        fail("hooks/auto-summon.py missing or not executable", errors)

    # 3. rules/AGENTS.md (no YAML frontmatter, <24000 bytes)
    rules_path = REPO_ROOT / "rules" / "AGENTS.md"
    if not rules_path.is_file():
        fail("Missing rules/AGENTS.md", errors)
    else:
        rules_bytes = rules_path.read_bytes()
        if len(rules_bytes) >= 24000:
            fail(f"rules/AGENTS.md exceeds 24,000 byte limit ({len(rules_bytes)} bytes)", errors)
        rules_text = rules_bytes.decode("utf-8")
        if rules_text.lstrip().startswith("---"):
            fail("rules/AGENTS.md must NOT contain YAML frontmatter", errors)

    # 4. Agents (Antigravity + Claude Code)
    agy_agent = REPO_ROOT / "agents" / "webcraft-agent.md"
    if not agy_agent.is_file():
        fail("Missing agents/webcraft-agent.md", errors)
    else:
        fm = parse_frontmatter(agy_agent.read_text(encoding="utf-8"))
        if fm.get("name") != "webcraft-agent":
            fail("agents/webcraft-agent.md frontmatter name must be 'webcraft-agent'", errors)
        if fm.get("subagent") != "true" or fm.get("mainAgent") != "false":
            fail("agents/webcraft-agent.md must set subagent: true and mainAgent: false", errors)
        if not fm.get("tools"):
            fail("agents/webcraft-agent.md must declare tools", errors)

    cc_agent = REPO_ROOT / "adapters" / "claude-code" / "webcraft-agent.md"
    if not cc_agent.is_file():
        fail("Missing adapters/claude-code/webcraft-agent.md", errors)
    else:
        fm = parse_frontmatter(cc_agent.read_text(encoding="utf-8"))
        if fm.get("name") != "webcraft-agent":
            fail("adapters/claude-code/webcraft-agent.md name must be 'webcraft-agent'", errors)

    # 5. Bundled skills
    skills_dir = REPO_ROOT / "skills"
    for skill_name in EXPECTED_SKILLS:
        skill_md = skills_dir / skill_name / "SKILL.md"
        if not skill_md.is_file():
            fail(f"Missing skills/{skill_name}/SKILL.md", errors)
            continue
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        if fm.get("name") != skill_name:
            fail(f"skills/{skill_name}/SKILL.md frontmatter name={fm.get('name')!r} != {skill_name!r}", errors)
        if not fm.get("description"):
            fail(f"skills/{skill_name}/SKILL.md missing description", errors)

    # 6. Executable scripts
    for script_rel in ["install.sh", "scripts/sync-upstream.sh"]:
        sp = REPO_ROOT / script_rel
        if not sp.is_file() or not os.access(sp, os.X_OK):
            fail(f"{script_rel} missing or not executable", errors)

    # 7. UPSTREAM_LOCK.json & licenses
    lock_path = REPO_ROOT / "UPSTREAM_LOCK.json"
    if not lock_path.is_file():
        fail("Missing UPSTREAM_LOCK.json", errors)
    else:
        lock = json.loads(lock_path.read_text(encoding="utf-8"))
        found_ids = {u["id"] for u in lock.get("upstreams", [])}
        if found_ids != EXPECTED_UPSTREAMS:
            fail(f"UPSTREAM_LOCK.json ids mismatch: {found_ids} vs {EXPECTED_UPSTREAMS}", errors)

    for required_doc in [
        "LICENSE",
        "THIRD_PARTY_LICENSES.md",
        "README.md",
        "docs/architecture.md",
        "docs/skill-routing-guide.md",
        "skills/icm-architect/LICENSE",
        "skills/icm-architect/references/forms.md",
        "skills/icm-architect/assets/templates/stage-CONTEXT.md",
        "skills/icm-architect/scripts/links.py",
        "skills/design-continuity/scripts/check_receipt.py",
        "skills/nano-banana-parallax/NOTICE",
        "skills/nano-banana-parallax/scripts/backdrop_key.mjs",
        "skills/nano-banana-live2d/NOTICE",
    ]:
        if not (REPO_ROOT / required_doc).is_file():
            fail(f"Missing required doc: {required_doc}", errors)

    # 8. Check Mermaid diagrams in README.md and docs/architecture.md
    for doc_rel in ["README.md", "docs/architecture.md"]:
        doc_path = REPO_ROOT / doc_rel
        if not doc_path.is_file():
            continue
        text = doc_path.read_text(encoding="utf-8")
        blocks = re.findall(r"```mermaid\r?\n(.*?)\r?\n```", text, re.DOTALL)
        if len(blocks) != 4:
            fail(f"{doc_rel} expected 4 Mermaid diagrams, found {len(blocks)}", errors)
        for idx, block in enumerate(blocks, 1):
            first_line = block.strip().splitlines()[0].strip()
            if not any(first_line.startswith(h) for h in SUPPORTED_MERMAID_HEADERS):
                fail(f"{doc_rel} Mermaid #{idx} unsupported header: {first_line!r}", errors)
            if re.search(r"<[a-zA-Z][^>]*>", block):
                fail(f"{doc_rel} Mermaid #{idx} contains HTML tag inside diagram", errors)

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("PLUGIN VALIDATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(
        f"PLUGIN VALIDATION PASSED: {len(EXPECTED_SKILLS)} skills, plugin.json, "
        "hooks.json, rules/AGENTS.md, agents, docs, and 4 Mermaid UML diagrams verified."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
