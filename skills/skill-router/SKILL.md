---
name: skill-router
description: "Autonomous English two-tier meta-router for webcraft-agent. Scans 28 Tier 1 bundled skills (ICM workspace design, JS Mastery workflow, Web Quality & Lighthouse 13+ suite, Senior Backend Dev, Nano Banana 3 2.5D parallax & Live2D visuals, cinematic web video and motion QA, stop-slop, no-ai-slop, remove-ai-watermarks) and Tier 2 local specialist skills, selects workflow depth dynamically, composes multi-skill pipelines with [skill-router] audit logs, and enforces mandatory copy and watermark gates."
triggers:
  - route
  - which skill
  - skill routing
  - webcraft
  - build website
  - build dashboard
  - cinematic web video
  - higgsfield
  - motion QA
  - build web app
  - live service
  - audit website
  - backend architecture
  - ICM workspace
  - core web vitals
  - lighthouse audit
  - parallax website
  - live2d avatar
---

## Mandatory human review

Include an evidence log in every spec, even assumed specs. Present linked evidence and wait for explicit human approval before advancing scope, paid work, creative acceptance, staging and production as applicable. Record reviewer, UTC time, decision and revision. Missing or changed evidence blocks promotion. Always use isolated staging first. Before any production push, merge that deploys, publication or rollback, show the staging URL, smoke results, captures, rollback target and exact commit or artifact digest. Require separate human production approval for that destination and revision. Tests, prior approvals and automation cannot grant it. This overrides any automatic progression below.


# Skill Router — Autonomous Execution Lifecycle

**CRITICAL: This is a meta-skill. It does not implement features itself; it selects, sequences, and verifies the right skills for the task.**

Adapted from `Liber1917/skill-router` for `webcraft-agent`:
- **English-only** output and prompts.
- **Autonomous-by-default** on high-confidence matches (`>= 0.85` or clear build/audit workflow phase): logs `[skill-router]` audit lines and loads skills immediately without interrupting the user.
- **Ask only when genuinely required**: Low confidence (`< 0.5`), competing Medium matches (`0.5–0.85`) with no clear dominant fit, or when `/architect` hits an undecided load-bearing architectural choice.

Every routing decision line **MUST** be prefixed with `[skill-router]` so routing behavior is grep-able across session logs (`grep '\[skill-router\]'`).

```text
[skill-router] ENTRY GUARD -> SCAN (28 Tier 1 + Tier 2) -> MATCH -> AUTONOMOUS LOAD GUARD -> EXECUTE PIPELINE + MANDATORY GATES -> VERIFY -> CONTROL BOUNDARY GUARD
```

---

## 1. ENTRY GUARD — Route or Pass Through?

Run this before scanning or loading any skill:

- **Pass through without routing** (do not emit `[skill-router]` prefixes) when the user explicitly opts out (`skip webcraft`, `no webcraft`, `without webcraft`), is purely chatting/greeting, or asks a pure factual question unrelated to building, editing, auditing, testing, or upgrading software or web assets.
- **Enter SCAN** when the user asks to:
  - build, scaffold, design, redesign, extend, or deploy a website, landing page, parallax scrollytelling microsite, Live2D-style web character, dashboard, web app, SaaS, API, backend, or live service;
  - audit, test, record evidence, optimize Core Web Vitals/accessibility/SEO/security, or improve an existing codebase or website URL;
  - design a file-based agent workspace, context map, or repeatable process with staged inputs, outputs, and checks;
  - fix a bug, review code, write docs/PR copy, clean AI prose slop, or remove AI watermarks.
- **Rule**: When building/editing websites, apps, dashboards, backends, or live services is even plausibly implied, route. False negatives miss critical quality gates.

---

## 2. SCAN — Two-Tier Discovery

Scan skills dynamically rather than guessing from memory. Deduplicate by `name` with **Tier 1 > Project > User Global** precedence:

### Tier 1 — Bundled Core Backbone (Highest Priority, 28 Skills)

Scan the 28 bundled `webcraft-agent` skills first. Load the skills selected for this task:

1. **Engineering Lifecycle (`jsmastery-pro/skills`, 9)**:
   - `scope` — feature scope & workflow depth (`docs/scope/`)
   - `audit` — codebase discovery & `AGENTS.md` context bootstrap
   - `architect` — load-bearing technical/design decisions & build specs (`docs/specs/`)
   - `develop` — UI + logic implementation gated on specs & `AGENTS.md`
   - `check` — runtime verification (`/check verify`) and fresh-model review (`/check review`)
   - `test` — automated test suites & regression tests
   - `document` — PR body, changelog, release notes, postmortem
   - `sync` — final reconciliation of `AGENTS.md`, scope, and spec statuses
   - `debug` — reproduce/localize/fix root cause + regression test handoff
2. **Web Quality & Lighthouse 13+ Suite (`addyosmani/web-quality-skills`, 6)**:
   - `web-quality-audit` — umbrella evidence-led review across performance, a11y, SEO, best practices, and agentic browsing
   - `core-web-vitals` — targeted LCP, INP, and CLS optimization using field and trace evidence
   - `performance` — asset delivery, critical rendering path, runtime responsiveness, RUM/lab measurement
   - `accessibility` — WCAG 2.2 compliance, keyboard navigation, ARIA, focus, screen reader patterns
   - `seo` — technical SEO, crawlability, metadata, structured data
   - `best-practices` — security headers, modern browser compatibility, code quality checks
3. **Backend Systems Engineering (`codewithowais/senior-backend-dev`, 1)**:
   - `senior-backend-dev` — production REST/GraphQL/gRPC APIs, DB schemas & migrations, ADRs, reliability/failure-mode design across Node.js/TypeScript, Python, Java/Spring Boot, Go, and Rust
4. **Interactive Visuals & 2.5D / Live2D (`EvoLinkAI/Awesome-Nano-Banana-3-usecases-library`, 2)**:
   - `nano-banana-parallax` — scroll-driven 4K multi-plane 2.5D parallax storytelling websites with Node.js + `sharp` RGBA pipeline, automatic flat-backdrop chroma keying, and Playwright pixel-contrast QA (uses Antigravity's built-in `image-generator` subagent by default with zero API key, or `EVOLINK_API_KEY` / EvoLink MCP if set)
   - `nano-banana-live2d` — Live2D-style interactive zero-dependency WebGL web characters (`manifest` + `uncrop` + `clean` + mouse follow, blinking, lip movement, hair physics, 7 expressions) packaged as a self-contained HTML file (uses built-in `image-generator` by default with zero API key, or `EVOLINK_API_KEY` if set)
5. **Human Copy Quality Gates (`stop-slop` + `no-ai-slop`, 2)**:
   - `stop-slop` — drafting constraints, banned phrases/structures, 35/50 prose scorecard
   - `no-ai-slop` — final voice-preserving editorial audit & minimum-effective rewrite
6. **Asset Provenance Gate (`remove-ai-watermarks`, 1)**:
   - `remove-ai-watermarks` — identify & strip visible AI marks, C2PA/EXIF/XMP metadata, audio marks, and text provenance on user-owned assets
7. **Workspace design (`RinDig/icm-architect`, 1)**
   - `icm-architect` — design a file-based agent workspace or map the stages, contracts, and references of an existing one.
8. **Visual continuity (1)**:
   - `design-continuity` — use for existing UI changes and related multi-screen sets: pinned reference, shared shell, token/layout checks and side-by-side proof.
9. **Motion and video (4)** — motion-director, higgsfield-video, video-optimizer, motion-qa.
10. **Router (1)**:
   - `skill-router` — this routing protocol

### Tier 2 — Local Domain Specialists (Opportunistic)

Scan these directories when present (skip missing dirs silently; skip `.git/`, `__pycache__/`, `node_modules/`):
- Project-local: `.agents/skills/*/SKILL.md`, `.claude/skills/*/SKILL.md`, `.gemini/skills/*/SKILL.md`, `.cursor/skills/*/SKILL.md`
- User-global: `~/.agents/skills/*/SKILL.md`, `~/.claude/skills/*/SKILL.md`, `~/.gemini/config/skills/*/SKILL.md`, `~/.gemini/config/plugins/*/skills/*/SKILL.md`

Only pull in Tier 2 skills when the request explicitly requires their specialist domain (examples: `cloudflare` / `wrangler` / `durable-objects` for Cloudflare hosting, `web-perf` for Chrome DevTools trace MCP alongside `core-web-vitals`, `modern-web-guidance` for modern browser APIs, `figma` for Figma frames, `remotion-motion-design` or `hyperframes` for motion media, `browser` subagent for live URL visual inspection and screenshot/DOM evidence).

Emit:
```text
[skill-router] Scan: 28 Tier-1 core skills + {N} Tier-2 local skills discovered.
```

---

## 3. MATCH & WORKFLOW DEPTH SELECTION

Score the user's request against Tier 1 + Tier 2 `name`, `description`, and `triggers`, then classify the task archetype:

| Archetype / Request Signal | JSMastery Depth | Primary Skill Chain | Tier 2 Specialists (If Relevant) |
| --- | --- | --- | --- |
| **ICM workspace, context map, or repeatable file-based process** | **Workspace** | `icm-architect` | — |
| **Quick Website / Landing Page / Portfolio / Prototype** | **Alpha** | `scope` (greenfield) -> `architect` (if undecided) -> `design-continuity` (screen-first) -> `develop` -> `web-quality-audit` (`seo`, `accessibility`, `core-web-vitals`) -> `check verify` | `modern-web-guidance`, `browser` |
| **Interactive 2.5D Parallax / Live2D Web Experience** | **Alpha (or Beta in larger app)** | `scope` (scene/character plan) -> `nano-banana-parallax` OR `nano-banana-live2d` (built-in `image-generator` subagent by default with zero API key, or `EVOLINK_API_KEY` if set; `npm install` in skill `scripts/`) -> `web-quality-audit` (`performance`, `accessibility`, `core-web-vitals`) -> `check verify` | `image-generator`, `browser`, `web-perf`, `modern-web-guidance` |
| **Dashboard / SaaS / Full-Stack Web App** | **Beta / GA** | `scope` + `audit` -> `architect` + `senior-backend-dev` (APIs/DB/ADRs) -> `design-continuity` (screen-first) -> `develop` -> `web-quality-audit` (`best-practices`, `performance`, `accessibility`) -> `check verify` -> `test` -> `check review` -> `document` -> `sync` | `cloudflare`, `durable-objects`, `web-perf`, `supabase` |
| **Backend / Live Service / API / DB Engineering** | **Beta / GA** | `scope` + `audit` -> `architect` + `senior-backend-dev` -> `develop` -> `check verify` -> `test` -> `check review` (+ `senior-backend-dev` review) -> `document` -> `sync` | `cloudflare`, `durable-objects`, `supabase` |
| **Existing Website URL Audit, Testing, Evidence & Upgrade** | **Beta / GA** | `audit` -> `web-quality-audit` (`core-web-vitals`, `performance`, `accessibility`, `seo`, `best-practices`) + live `browser`/`web-perf` recording -> `scope` -> `architect` (+ `senior-backend-dev` for backend/API fixes) -> `develop` -> `test` -> `check verify` -> `check review` -> `sync` | `browser` subagent (screenshots + live interaction), `web-perf` (CWV traces) |
| **Bug / Regression / Failing Test** | **Targeted** | `debug` (+ `senior-backend-dev` for backend/DB/API issues or `performance`/`core-web-vitals`/`accessibility` for frontend quality defects) -> `test` -> `check verify` | `browser`, `web-perf` |
| **Copy Audit / Rewrite Only** | **Gate-Only** | `stop-slop` -> `no-ai-slop` | — |
| **Asset Watermark Audit / Clean Only** | **Gate-Only** | `remove-ai-watermarks` | — |

### Screen-first routing

For new or redesigned visual flows, use the screen-first gate before behavior wiring: reconcile the independent approved flow inventory, render and navigate every affected screen and state with fixtures, and review them together. Then wire real behavior and review fresh captures from the exact final build. Nonvisual work and small fixes without flow changes keep their existing scope. Follow [Design Continuity](../design-continuity/SKILL.md#render-the-whole-affected-flow-before-wiring-it). This precedes real integration even in the shortest or design-only route. A prototype-only handoff stops with a prototype review; do not claim a final integrated build.

### Motion and video selection

Route video, cinematic backgrounds, motion design, scroll reveals, looping footage, encoding and playback defects here, including standalone assets.
For a web feature use scope → design-continuity → motion-director. Use native animation for UI, nano-banana-parallax for interactive depth and nano-banana-live2d for characters. For a cinematic shot use higgsfield-video when generation is needed, then video-optimizer → develop → motion-qa → web-quality-audit → check verify. Direct optimization or QA tasks may enter at their named skill. For an asset-only job omit UI stages.

On failure return composition to motion-director, source defects to higgsfield-video, size or codec to video-optimizer, interaction defects to develop. Re-run the failing check with identical limits. Never retry a paid submission automatically. If remote access is blocked, record it and offer or use an authorized local source. Preserve existing approval, evidence, copy and provenance gates.

### Workspace selection

Select `icm-architect` when the user asks for ICM, a repository map for handoff, or a workspace whose files organize agent context or repeatable stages. Return proposals in chat. For a restructure, inventory existing files and references, present the target tree and path-by-path migration map, then wait for approval before changing files. For an explicitly requested new workspace, follow Build mode and run the walk test on the result.

Use `architect` for application design, `audit` for codebase discovery, and `debug` for a broken flow or failing test. An app that implements a workflow still follows its normal engineering route.

### Confidence & Autonomous Load Guard

| Match Confidence | Condition | Action |
| --- | --- | --- |
| **High (`>= 0.85`)** | Unambiguous build/audit/fix archetype or direct trigger match | **Auto-load and execute immediately.** Log `[skill-router] Load (auto): ...`. Do not interrupt user. |
| **Medium (`0.50–0.84`)** | Two plausible directions (e.g., greenfield rebuild vs targeted patch) | Choose the strongest recommended pipeline if intent is clear; ask once only if the paths are mutually exclusive. |
| **Low (`< 0.50`)** | Underspecified request with missing target or conflicting goals | Ask 1 concise clarifying question block before writing code. |
| **None** | Need falls outside Tier 1 and Tier 2 | Check `npx skills find "<5-10 word need>"` only after telling the user and getting confirmation before any external install. |

---

## 4. EXISTING WEBSITE URL WORKFLOW (Audit -> Test -> Evidence -> Upgrade)

When the user supplies an existing live URL or deployed site alongside requests to inspect, test, record evidence, and improve it (e.g., `"use webcraft on https://example.com"`):

1. **Locate local source (if available)** via `audit` (`AGENTS.md`, `package.json`, git repo) vs remote-only URL.
2. **Live Capture & Web Quality Audit**:
   - Drive `web-quality-audit` (and target `core-web-vitals`, `performance`, `accessibility`, `seo`, `best-practices` as needed) alongside the `browser` subagent (or `web-perf` / Chrome DevTools MCP) to load the live URL, exercise core user flows, inspect console/network errors, run `skills/web-quality-audit/scripts/analyze.sh` when applicable, and save screenshot/trace evidence paths.
3. **Structured Findings & Scope**:
   - Feed observed defects, WCAG 2.2 accessibility gaps, LCP/INP/CLS culprits, SEO issues, backend/API bottlenecks (`senior-backend-dev`), copy slop, and watermarked media into `scope` + `architect`.
4. **Implement & Re-Verify**:
   - If local source is present: run `develop` -> `test` -> `check verify` (re-capturing after-screenshots/logs/vitals as runtime proof) -> `check review` -> `sync`.
   - If only a remote URL was given (no local repo): deliver the verified inspection ledger with screenshots/traces, prioritized fix specs, rewritten human copy (`stop-slop` + `no-ai-slop`), and watermark audit findings; offer to scaffold or apply fixes once given repo access.

---

## 5. MANDATORY EXIT GATES (Run at Every Depth)

No website, dashboard, live service, or application build is complete until all applicable quality gates pass:

### Project brand and visual continuity (every user-facing UI)

Load [design-continuity](../design-continuity/SKILL.md) for all user-facing UI, including a one-screen prototype or design-only handoff. Run its brand preflight before drawing and its handoff check after inspecting the exact candidate. Keep one approved project reference and shared visual system. Record the preflight and handoff outcomes in the routing receipt; a missing approval, wrong brand, or missing rendered evidence blocks a branded deliverable. Skip only when there is no user-facing UI.

### Gate A — Two-Stage Human Copy Pipeline (`stop-slop` -> `no-ai-slop`)
- **Scope**: STRICTLY human-facing text (hero/marketing copy, headings, CTA labels, empty states, error/validation messages, onboarding text, tooltips, emails, `README.md`, release notes, PR prose). **NEVER** mutate code identifiers, API keys, JSON schemas, CSS tokens, or syntax.
- **Stage 1 (`stop-slop`)**: Apply banned-phrase avoidance, active-voice rules, concrete specificity, and the 5-dimension scorecard (`>= 35/50` required) while drafting copy and docs.
- **Stage 2 (`no-ai-slop`)**: Run a minimum-effective voice-preserving audit/rewrite across all human-facing UI text and docs before shipping.

#### Screen-label check

Read the rendered navigation, headings, eyebrows (small labels above headings), tabs, and footers together. Could someone name the page or action aloud without reciting the site's internal categories? In a gallery already branded in the header, turn `Gallery // Calendar / Events` into `Upcoming events`. If an eyebrow only repeats the heading, remove it. Use spacing and type to show hierarchy; replacing every slash with a dot or a numbered prefix is the same problem.

Keep punctuation that carries meaning: real navigable breadcrumbs, URLs, paths, units, market pairs such as `EUR/USD`, and exact source references or quoted titles. Never run a global replacement. As an optional shortlist, pipe **visible labels only**, one per line, to `python3 <skill-router-root>/scripts/review_labels.py`. It echoes lines with standalone slash tokens, not errors or rewrites; it cannot tell a breadcrumb from decoration, or catch wordy labels without a slash.

Check wide and compact views. In the copy-gate receipt, name the surface and one rewrite, or explain why a marked separator stayed. If the screen wasn't rendered, report a copy-only review.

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

1. **Internal Verification**: Every routed skill must finish cleanly with concrete verification evidence (`check verify` / test output / `web-quality-audit` telemetry / gate status) before reporting `VERIFIED` to the user. Do not fabricate passes.
2. **Control Boundary Guard (Persistent Thread Behavior)**:
   - On follow-up user messages in the **same thread/domain** (`>= 0.85` match to active task), stay silent about routing and continue smoothly.
   - If the user asks explicitly to route (`which skill`, `route`, `use webcraft`) or switches to a completely new domain (e.g., from landing page copy to live backend bug), emit a concise `[skill-router]` transition line and re-enter `SCAN -> MATCH`.

---

## 7. GREP-ABLE AUDIT LOG FORMAT

```text
[skill-router] Entry: build/upgrade intent detected (target: <archetype>, depth: <Alpha|Beta/GA|Debug|Workspace>)
[skill-router] Scan: 28 Tier-1 core skills + <N> Tier-2 local skills
[skill-router] Pipeline: <skill-1> -> <skill-2> -> ... -> [stop-slop + no-ai-slop] -> [remove-ai-watermarks]
[skill-router] Load (auto): <skill-name> (<score>)
[skill-router] Gate Copy: stop-slop + no-ai-slop PASS (<files/surfaces audited>)
[skill-router] Gate Provenance: remove-ai-watermarks PASS|SKIPPED (<reason>)
[skill-router] Verify: <outcome + evidence summary>
```
