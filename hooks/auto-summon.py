#!/usr/bin/env python3
"""Antigravity PreInvocation hook that auto-summons webcraft-agent for web/app builds.

Reads PreInvocation JSON on stdin and emits strict PreInvocationHookResult JSON
on stdout. Fails open ({} with exit 0) on invalid input or unrelated tasks.
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

OPT_OUT_RE = re.compile(
    r"\b(?:skip|no|disable|without|bypass)\s+webcraft(?:-agent)?\b",
    re.IGNORECASE,
)

EXPLICIT_TRIGGER_RE = re.compile(
    r"(?:^|[\s\[@/(])webcraft(?:-agent)?(?:[\s\]):,.!?]|$)",
    re.IGNORECASE,
)

QA_OPENER_RE = re.compile(
    r"^\s*(?:what\s+is|what\s+are|explain|tell\s+me\s+about|how\s+does|why\s+does|define)\b",
    re.IGNORECASE,
)

ACTION_VERB_RE = re.compile(
    r"\b(?:build|create|make|scaffold|design|redesign|develop|ship|launch|deploy|"
    r"implement|add|refactor|upgrade|extend|set\s*up|setup|spin\s+up|rebuild|"
    r"convert|migrate|fix|audit|test|check|inspect|review|improve|optimize|"
    r"record|verify)\b",
    re.IGNORECASE,
)

TARGET_NOUN_RE = re.compile(
    r"\b(?:website|web\s+site|web\s+app|webapp|landing\s+page|homepage|home\s+page|"
    r"portfolio|dashboard|admin\s+panel|portal|saas|live\s+service|web\s+service|"
    r"microservice|backend(?:\s+service)?|api\s+server|api\s+service|rest\s+api|"
    r"graphql|grpc|database\s+schema|full[- ]stack|frontend|front[- ]end|next\.?js|"
    r"react\s+app|sveltekit|astro|remix|nuxt|vue\s+app|web\s+application|"
    r"application|e-?commerce|storefront|checkout|booking\s+app|crm|cms|"
    r"lighthouse|core\s+web\s+vitals|wcag|seo\s+audit|"
    r"higgsfield|hero\s+video|motion\s+design|video\s+optimization|motion\s+qa|parallax|scrollytelling|2\.5d|live2d|web\s+avatar|vtuber|nano\s+banana)\b",
    re.IGNORECASE,
)

URL_RE = re.compile(r"(?:https?://\S+|localhost:\d{2,5})", re.IGNORECASE)

GIT_HOST_URL_RE = re.compile(
    r"^https?://(?:www\.)?(?:github\.com|gitlab\.com|bitbucket\.org|codeberg\.org)/\S+",
    re.IGNORECASE,
)

BETA_GA_SIGNAL_RE = re.compile(
    r"\b(?:dashboard|admin\s+panel|portal|saas|live\s+service|web\s+service|"
    r"microservice|backend(?:\s+service)?|api\s+server|api\s+service|rest\s+api|"
    r"graphql|grpc|database\s+schema|full[- ]stack|e-?commerce|storefront|"
    r"checkout|booking\s+app|crm|cms|web\s+app|webapp|web\s+application|"
    r"application|audit|record|test|lighthouse|core\s+web\s+vitals|wcag)\b",
    re.IGNORECASE,
)

DEBUG_SIGNAL_RE = re.compile(
    r"^\s*(?:fix|debug|resolve|diagnose)\b|\b(?:broken|failing\s+test|bug|crash|regression)\b",
    re.IGNORECASE,
)

WORKSPACE_REQUEST_RE = re.compile(
    r"^(?:please\s+)?(?:(?:can|could)\s+you\s+)?"
    r"(?:use\s+icm-architect|(?:build|create|design|plan|propose)\s+(?:(?:an?|the)\s+)?icm\s+workspace"
    r"|(?:restructure|organize|convert)\s+(?:(?:this|the|our)\s+)?(?:repo(?:sitory)?|project|folder|vault)"
    r"\s+(?:into|as)\s+(?:(?:an?|the)\s+)?icm\s+workspace"
    r"|map\s+(?:(?:this|the|our)\s+)?(?:repo(?:sitory)?|project|workspace)\s+for\s+(?:a\s+)?handoff)\b",
    re.IGNORECASE,
)


def classify_intent(prompt: str) -> tuple[bool, str, str]:
    """Return (should_summon, recommended_depth, category)."""
    text = prompt.strip()
    if len(text) < 8:
        return False, "", ""

    if OPT_OUT_RE.search(text):
        return False, "", ""

    explicit = bool(EXPLICIT_TRIGGER_RE.search(text))
    raw_urls = URL_RE.findall(text)
    has_url = any(not GIT_HOST_URL_RE.match(u) for u in raw_urls)
    text_no_urls = URL_RE.sub(" ", text)

    has_action = bool(ACTION_VERB_RE.search(text_no_urls))
    has_target = bool(TARGET_NOUN_RE.search(text_no_urls))

    if not explicit and QA_OPENER_RE.search(text_no_urls) and not has_url:
        return False, "", ""
    request = re.sub(r"^\s*@webcraft(?:-agent)?\b[\s,:]*", "", text_no_urls, flags=re.IGNORECASE)
    if WORKSPACE_REQUEST_RE.match(request):
        return True, "Workspace", "icm-architect"
    if not (explicit or (has_action and (has_target or has_url))):
        return False, "", ""

    if DEBUG_SIGNAL_RE.search(request) and not re.search(
        r"\b(?:build|create|scaffold|redesign|audit)\b", text_no_urls, re.IGNORECASE
    ):
        depth = "Debug"
        category = "web-app-debug"
    elif has_url and re.search(
        r"\b(?:audit|check|test|record|inspect|improve|upgrade|verify)\b",
        text_no_urls,
        re.IGNORECASE,
    ):
        depth = "Beta/GA"
        category = "existing-url-audit-upgrade"
    elif BETA_GA_SIGNAL_RE.search(text_no_urls):
        depth = "Beta/GA"
        category = "dashboard-service-app"
    else:
        depth = "Alpha"
        category = "website-landing-page"

    return True, depth, category


def state_file_path(payload: dict[str, Any]) -> Path:
    """Resolve debounce state path inside artifact scratch directory or temp."""
    artifact_dir = payload.get("artifactDirectoryPath")
    if isinstance(artifact_dir, str) and artifact_dir.strip():
        return Path(artifact_dir) / "scratch" / ".webcraft_hook_state.json"
    return Path(tempfile.gettempdir()) / "webcraft_hook_state.json"


def load_state(path: Path) -> dict[str, Any]:
    try:
        if path.is_file():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except (OSError, json.JSONDecodeError):
        pass
    return {"activatedConversations": []}


def save_state(path: Path, state: dict[str, Any]) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        # Bound history so state never grows unbounded across sessions.
        activated = state.get("activatedConversations", [])
        if isinstance(activated, list) and len(activated) > 200:
            state["activatedConversations"] = activated[-200:]
        tmp_path = path.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(state), encoding="utf-8")
        os.replace(tmp_path, path)
    except OSError:
        pass


def build_directive(depth: str, category: str) -> dict[str, Any]:
    message = (
        f"[webcraft-agent] Auto-summon active (recommended depth: {depth}, trigger: {category}). "
        "Route this task through `webcraft-agent` using `[skill-router]` "
        "(Tier 1 bundled skills including ICM workspace design, JS Mastery, Web Quality/Lighthouse, Senior Backend, 2.5D Parallax/Live2D and quality gates, "
        "plus Tier 2 local specialists; include live `browser`/`web-perf` evidence capture when inspecting a URL). "
        "Mandatory exit gates: `stop-slop` -> `no-ai-slop` on all human-facing UI copy and docs, "
        "and `remove-ai-watermarks` on any generated or user-owned AI media/text assets. "
        "(Opt out anytime with 'skip webcraft'.)"
    )
    return {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": message,
                }
            }
        ],
        "terminationBehavior": "",
    }


def main() -> int:
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            print("{}")
            return 0
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            print("{}")
            return 0
    except Exception:
        print("{}")
        return 0

    invocation_num = payload.get("invocationNum", 0)
    if invocation_num != 0:
        print("{}")
        return 0

    last_user_input = payload.get("lastUserInput", "")
    if not isinstance(last_user_input, str):
        print("{}")
        return 0

    should_summon, depth, category = classify_intent(last_user_input)
    if not should_summon:
        print("{}")
        return 0

    conversation_id = str(payload.get("conversationId") or "").strip()
    state_path = state_file_path(payload)
    if conversation_id:
        state = load_state(state_path)
        activated = state.setdefault("activatedConversations", [])
        if conversation_id in activated:
            print("{}")
            return 0
        activated.append(conversation_id)
        save_state(state_path, state)

    print(json.dumps(build_directive(depth, category)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
