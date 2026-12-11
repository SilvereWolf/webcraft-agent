---
name: skill-router
description: "Autonomous English two-tier meta-router for webcraft-agent. Scans Tier 1 bundled skills (JS Mastery workflow, stop-slop, no-ai-slop, remove-ai-watermarks) and Tier 2 local specialist skills, selects workflow depth dynamically, composes multi-skill pipelines with [skill-router] audit logs, and enforces mandatory copy and watermark gates."
triggers:
  - route
  - which skill
  - skill routing
  - webcraft
  - build website
  - build dashboard
  - build web app
  - live service
  - audit website
---

# Skill Router — Autonomous Execution Lifecycle

**CRITICAL: This is a meta-skill. It does not implement features itself; it selects, sequences, and verifies the right skills for the task.**

Adapted from `Liber1917/skill-router` for `webcraft-agent`:
- **English-only** output and prompts.
- **Autonomous-by-default** on high-confidence matches (`>= 0.85` or clear build/audit workflow phase): logs `[skill-router]` audit lines and loads skills immediately without interrupting the user.
- **Ask only when genuinely required**: Low confidence (`< 0.5`), competing Medium matches (`0.5–0.85`) with no clear dominant fit, or when `/architect` hits an undecided load-bearing architectural choice.

Every routing decision line **MUST** be prefixed with `[skill-router]` so routing behavior is grep-able across session logs (`grep '\[skill-router\]'`).

```text
[skill-router] ENTRY GUARD -> SCAN (Tier 1 + Tier 2) -> MATCH -> AUTONOMOUS LOAD GUARD -> EXECUTE PIPELINE + MANDATORY GATES -> VERIFY -> CONTROL BOUNDARY GUARD
```

---

## 1. ENTRY GUARD — Route or Pass Through?

Run this before scanning or loading any skill:

- **Pass through without routing** (do not emit `[skill-router]` prefixes) when the user explicitly opts out (`skip webcraft`, `no webcraft`, `without webcraft`), is purely chatting/greeting, or asks a pure factual question unrelated to building, editing, auditing, testing, or upgrading software or web assets.
- **Enter SCAN** when the user asks to:
  - build, scaffold, design, redesign, extend, or deploy a website, landing page, dashboard, web app, SaaS, API, or live service;
  - audit, test, record evidence, optimize, or improve an existing codebase or website URL;
  - fix a bug, review code, write docs/PR copy, clean AI prose slop, or remove AI watermarks.
- **Rule**: When building/editing websites, apps, dashboards, or live services is even plausibly implied, route. False negatives miss critical quality gates.

---

## 2. SCAN — Two-Tier Discovery

Scan skills dynamically rather than guessing from memory. Deduplicate by `name` with **Tier 1 > Project > User Global** precedence:

### Tier 1 — Bundled Core Backbone (Highest Priority)

Always load and prioritize the 13 bundled `webcraft-agent` skills:

1. **Lifecycle & Engineering (`jsmastery-pro/skills`)**:
   - `scope` — feature scope & workflow depth (`docs/scope/`)
   - `audit` — codebase discovery & `AGENTS.md` context bootstrap
   - `architect` — load-bearing technical/design decisions & build specs (`docs/specs/`)
   - `develop` — UI + logic implementation gated on specs & `AGENTS.md`
   - `check` — runtime verification (`/check verify`) and fresh-model review (`/check review`)
   - `test` — automated test suites & regression tests
   - `document` — PR body, changelog, release notes, postmortem
   - `sync` — final reconciliation of `AGENTS.md`, scope, and spec statuses
   - `debug` — reproduce/localize/fix root cause + regression test handoff
2. **Human Copy Quality Gates**:
   - `stop-slop` — drafting constraints, banned phrases/structures, 35/50 prose scorecard
   - `no-ai-slop` — final voice-preserving editorial audit & minimum-effective rewrite
3. **Asset Provenance Gate**:
   - `remove-ai-watermarks` — identify & strip visible AI marks, C2PA/EXIF/XMP metadata, audio marks, and text provenance on user-owned assets
4. **Router**:
   - `skill-router` — this routing protocol

### Tier 2 — Local Domain Specialists (Opportunistic)

Scan these directories when present (skip missing dirs silently; skip `.git/`, `__pycache__/`, `node_modules/`):
- Project-local: `.agents/skills/*/SKILL.md`, `.claude/skills/*/SKILL.md`, `.gemini/skills/*/SKILL.md`, `.cursor/skills/*/SKILL.md`
- User-global: `~/.agents/skills/*/SKILL.md`, `~/.claude/skills/*/SKILL.md`, `~/.gemini/config/skills/*/SKILL.md`, `~/.gemini/config/plugins/*/skills/*/SKILL.md`

Only pull in Tier 2 skills when the request explicitly requires their specialist domain (examples: `cloudflare` / `wrangler` / `durable-objects` for Cloudflare hosting, `web-perf` for Chrome DevTools performance tracing, `modern-web-guidance` for modern browser APIs, `figma` for Figma frames, `remotion-motion-design` or `hyperframes` for motion media, `browser` subagent for live URL visual inspection and screenshot/DOM evidence).

Emit:
```text
[skill-router] Scan: 13 Tier-1 core skills + {N} Tier-2 local skills discovered.
```

---

## 3. MATCH & WORKFLOW DEPTH SELECTION

Score the user's request against Tier 1 + Tier 2 `name`, `description`, and `triggers`, then classify the task archetype:

| Archetype / Request Signal | JSMastery Depth | Primary Skill Chain | Tier 2 Specialists (If Relevant) |
| --- | --- | --- | --- |
| **Quick Website / Landing Page / Portfolio / Prototype** | **Alpha** | `scope` (greenfield) -> `architect` (if stack/design undecided) -> `develop` -> `check verify` | `modern-web-guidance`, `web-perf`, `browser` |
| **Dashboard / SaaS / Full-Stack Web App / Live Service / API** | **Beta / GA** | `scope` + `audit` -> `architect` -> `develop` -> `check verify` -> `test` -> `check review` -> `document` -> `sync` | `cloudflare`, `durable-objects`, `web-perf`, `supabase` |
| **Existing Website URL Audit, Testing, Evidence & Upgrade** | **Beta / GA** | `audit` -> live inspection & recording -> `scope` -> `architect` (for structural fixes) -> `develop` -> `test` -> `check verify` -> `check review` -> `sync` | `browser` subagent (screenshots + live interaction), `web-perf` (CWV traces) |
| **Bug / Regression / Failing Test** | **Targeted** | `debug` -> `test` -> `check verify` | `browser`, `web-perf` |
| **Copy Audit / Rewrite Only** | **Gate-Only** | `stop-slop` -> `no-ai-slop` | — |
| **Asset Watermark Audit / Clean Only** | **Gate-Only** | `remove-ai-watermarks` | — |

### Confidence & Autonomous Load Guard

| Match Confidence | Condition | Action |
| --- | --- | --- |
| **High (`>= 0.85`)** | Unambiguous build/audit/fix archetype or direct trigger match | **Auto-load and execute immediately.** Log `[skill-router] Load (auto): ...`. Do not interrupt user. |
| **Medium (`0.50–0.84`)** | Two plausible directions (e.g., greenfield rebuild vs targeted patch) | Choose the strongest recommended pipeline if intent is clear; ask once only if the paths are mutually exclusive. |
| **Low (`< 0.50`)** | Underspecified request with missing target or conflicting goals | Ask 1 concise clarifying block before writing code. |
| **None** | Need falls outside Tier 1 and Tier 2 | Check `npx skills find "<5-10 word need>"` only after telling the user and getting confirmation before any external install. |

---

## 4. EXISTING WEBSITE URL WORKFLOW (Audit -> Test -> Evidence -> Upgrade)

When the user supplies an existing live URL or deployed site alongside requests to inspect, test, record evidence, and improve it (e.g., `"use webcraft on https://example.com"`):

1. **Locate local source (if available)** via `audit` (`AGENTS.md`, `package.json`, git repo) vs remote-only URL.
2. **Live Capture & Recording**:
   - Use the `browser` subagent (or `web-perf` / Chrome DevTools MCP if available) to load the live URL, exercise core user flows (navigation, forms, responsive viewports), inspect console/network errors, and save screenshot/trace evidence paths.
3. **Structured Findings & Scope**:
   - Feed observed defects, accessibility/UX gaps, copy slop, watermarked media, and Core Web Vitals issues into `scope` + `architect` (for load-bearing fixes).
4. **Implement & Re-Verify**:
   - If local source is present: run `develop` -> `test` -> `check verify` (re-capturing after-screenshots/logs as runtime proof) -> `check review` -> `sync`.
   - If only a remote URL was given (no local repo): deliver the verified inspection ledger with screenshots/traces, prioritized fix specs, rewritten human copy (`stop-slop` + `no-ai-slop`), and watermark audit findings; offer to scaffold or apply fixes once given repo access.

---

## 5. MANDATORY EXIT GATES (Run at Every Depth)

No website, dashboard, live service, or application build is complete until both quality gates pass:

### Gate A — Two-Stage Human Copy Pipeline (`stop-slop` -> `no-ai-slop`)
- **Scope**: STRICTLY human-facing text (hero/marketing copy, headings, CTA labels, empty states, error/validation messages, onboarding text, tooltips, emails, `README.md`, release notes, PR prose). **NEVER** mutate code identifiers, API keys, JSON schemas, CSS tokens, or syntax.
- **Stage 1 (`stop-slop`)**: Apply banned-phrase avoidance, active-voice rules, concrete specificity, and the 5-dimension scorecard (`>= 35/50` required) while drafting copy and docs.
- **Stage 2 (`no-ai-slop`)**: Run a minimum-effective voice-preserving audit/rewrite across all human-facing UI text and docs before shipping.

### Gate B — AI Asset Provenance Gate (`remove-ai-watermarks`)
- **Scope**: Run whenever generating, downloading, or bundling **user-owned AI images, icons, audio, video, or generated text/HTML files**.
- **Protocol**:
  1. Run `python3 <remove-ai-watermarks-skill-root>/scripts/probe.py` first.
  2. Run `remove-ai-watermarks identify` (or `video identify` / `audio identify` / `text identify`) before modifying.
  3. Strip detected marks on user-owned assets (`visible`, `metadata`, `text metadata`, `audio metadata`, etc.) to a verified `-o` output path.
- **Strict Lawful-Use & Hardware Guardrails**:
  - **NEVER** remove watermarks protecting third-party paid stock agencies, marketplaces, or copyrighted previews.
  - On macOS without NVIDIA CUDA, never run `invisible` image regeneration or `all` with invisible extras; clearly report the CUDA boundary and fallback (`https://raiw.cc`) if invisible image removal is explicitly requested.

---

## 6. VERIFY & CONTROL BOUNDARY GUARD

1. **Internal Verification**: Every routed skill must finish cleanly with concrete verification evidence (`check verify` / test output / gate status) before reporting `VERIFIED` to the user. Do not fabricate passes.
2. **Control Boundary Guard (Persistent Thread Behavior)**:
   - On follow-up user messages in the **same thread/domain** (`>= 0.85` match to active task), stay silent about routing and continue smoothly.
   - If the user asks explicitly to route (`which skill`, `route`, `use webcraft`) or switches to a completely new domain (e.g., from landing page copy to live backend bug), emit a concise `[skill-router]` transition line and re-enter `SCAN -> MATCH`.

---

## 7. GREP-ABLE AUDIT LOG FORMAT

```text
[skill-router] Entry: build/upgrade intent detected (target: <archetype>, depth: <Alpha|Beta/GA|Debug>)
[skill-router] Scan: 13 Tier-1 core skills + <N> Tier-2 local skills
[skill-router] Pipeline: <skill-1> -> <skill-2> -> ... -> [stop-slop + no-ai-slop] -> [remove-ai-watermarks]
[skill-router] Load (auto): <skill-name> (<score>)
[skill-router] Gate Copy: stop-slop + no-ai-slop PASS (<files/surfaces audited>)
[skill-router] Gate Provenance: remove-ai-watermarks PASS|SKIPPED (<reason>)
[skill-router] Verify: <outcome + evidence summary>
```
