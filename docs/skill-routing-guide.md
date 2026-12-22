# Skill Routing & Quality Gate Guide

This guide explains how `webcraft-agent` uses `skill-router` to pick the right engineering phases, audit Lighthouse 13+ web quality, design production backends, craft interactive 4K 2.5D/Live2D web visuals, keep related screens visually consistent, keep copy human, and strip AI watermarks.

## Two-Tier Skill Discovery

When `webcraft-agent` starts a task, `skill-router` resolves skills with strict precedence:

1. **Tier 1: Bundled Core Backbone (24 skills inside `webcraft-agent`)**
   - Engineering lifecycle (`jsmastery-pro/skills`, 9): `scope`, `audit`, `architect`, `develop`, `check`, `test`, `document`, `sync`, `debug`
   - Web quality & Lighthouse 13+ (`addyosmani/web-quality-skills`, 6): `web-quality-audit`, `core-web-vitals`, `performance`, `accessibility`, `seo`, `best-practices`
   - Backend systems engineering (`codewithowais/senior-backend-dev`, 1): `senior-backend-dev`
   - Interactive visuals & 2.5D/Live2D (`EvoLinkAI/Awesome-Nano-Banana-3-usecases-library`, 2): `nano-banana-parallax`, `nano-banana-live2d`
   - Human copy defense (2): `stop-slop`, `no-ai-slop`
   - Asset provenance (1): `remove-ai-watermarks`
   - Workspace design (`RinDig/icm-architect`, 1): `icm-architect`
   - Visual continuity (1): [`design-continuity`](../skills/design-continuity/SKILL.md)
   - Meta-routing (1): `skill-router`
2. **Tier 2: Local Domain Specialists (scanned on demand)**
   - Discovered from project-local (`.agents/skills/`, `.claude/skills/`, `.gemini/skills/`, `.cursor/skills/`) and global (`~/.agents/skills/`, `~/.claude/skills/`, `~/.gemini/config/skills/`, `~/.gemini/config/plugins/*/skills/`).
   - Project-local definitions override user-global ones with the same `name`.
   - Loaded only when the request needs specialist tooling (for example: `cloudflare`, `wrangler`, `durable-objects`, `web-perf`, `modern-web-guidance`, `figma`, `remotion-motion-design`, or Antigravity's built-in `browser` subagent).

## Autonomous Load Guard & Confidence Bands

| Score Band | Meaning | `webcraft-agent` Behavior |
| --- | --- | --- |
| **High (`>= 0.85`)** | Direct trigger or clear build/audit archetype | Auto-loads skills with `[skill-router]` audit lines; no interruption |
| **Medium (`0.50–0.84`)** | Two valid paths exist | Picks the recommended pipeline automatically unless mutually exclusive |
| **Low (`< 0.50`)** | Missing requirements or unclear target | Asks one concise clarifying question block |
| **None** | Capability missing locally | Offers `npx skills find` results only after confirmation |

## Dynamic Engineering Depth Selection

| Request Type | Selected Depth | Executed Phase Chain |
| --- | --- | --- |
| Design an ICM workspace, context map, or staged file-based workflow | **Workspace** | `icm-architect` inventories the inputs, identifies the form, and designs the folder contracts. |
| Quick website, landing page, portfolio, marketing site | **Alpha** | `scope` (greenfield) -> `architect` (if open) -> `develop` -> `web-quality-audit` (`seo`, `accessibility`, `core-web-vitals`) -> `check verify` |
| Interactive 2.5D parallax microsite or Live2D-style web avatar | **Alpha / Beta** | `scope` -> `nano-banana-parallax` or `nano-banana-live2d` -> `web-quality-audit` (`performance`, `accessibility`, `core-web-vitals`) -> `check verify` |
| Dashboard, SaaS app, full-stack web app | **Beta / GA** | `scope` + `audit` -> `architect` + `senior-backend-dev` -> `develop` -> `web-quality-audit` -> `check verify` -> `test` -> `check review` -> `document` -> `sync` |
| Backend, live service, REST/GraphQL/gRPC API, DB schema | **Beta / GA** | `scope` + `audit` -> `architect` + `senior-backend-dev` -> `develop` -> `check verify` -> `test` -> `check review` (+ `senior-backend-dev` review) -> `document` -> `sync` |
| Existing live URL (`audit`, `test`, `record evidence`, `improve`) | **Beta / GA** | `audit` -> `web-quality-audit` (`core-web-vitals`, `performance`, `accessibility`, `seo`, `best-practices`) + live `browser`/`web-perf` recording -> `scope` -> `architect` (+ `senior-backend-dev`) -> `develop` -> `test` -> `check verify` -> `check review` -> `sync` |
| Bug, crash, test regression | **Debug** | `debug` (+ `senior-backend-dev` or `performance`/`core-web-vitals`/`accessibility`) -> `test` -> `check verify` |

For example, `@webcraft-agent propose an ICM workspace for reviewing client briefs` produces a proposed tree in chat. For an existing workspace, Webcraft inventories files and referrers and waits for approval of the migration map before changing files. A request to fix a broken client-brief form uses the usual debug route.

## Specialist Domain Notes

- **Frontend / Live Site Quality (`addyosmani/web-quality-skills`)**: Replaces generic optimization guesses with evidence-led checks mapped to Lighthouse 13+ Performance Insights (`LCP`, `INP`, `CLS`), WCAG 2.2 accessibility, technical SEO/structured data, and security best practices (`best-practices`).
- **Backend / Data / API Reliability (`codewithowais/senior-backend-dev`)**: Grounds `/architect`, `/develop`, and `/check review` in production backend standards (failure modes, schema & migration design, REST/GraphQL/gRPC contracts, ADRs, and multi-stack guidance across Node.js/TypeScript, Python, Java, Go, and Rust).
- **2.5D Parallax & Live2D Visuals (`EvoLinkAI/Awesome-Nano-Banana-3-usecases-library`)**:
  - `nano-banana-parallax` builds 4K multi-plane scroll-driven storytelling sites (`sharp` RGBA compositing + Playwright pixel-contrast QA).
  - `nano-banana-live2d` turns a character prompt or image into a zero-dependency interactive WebGL avatar (`dist/index.html`) with mouse tracking, blinking, lip movement, hair physics, and 7 expressions.
  - **Zero-key default & first-use setup**: By default in Antigravity, `webcraft-agent` uses the built-in `image-generator` subagent (zero external API key needed) paired with automatic flat-backdrop chroma keying (`clean-rgba --key-bg auto`) and Live2D layer manifest/uncrop helpers (`manifest` / `uncrop`). If `EVOLINK_API_KEY` (or EvoLink MCP) is explicitly configured, the scripts can also call EvoLink directly. On first use, run `npm install` inside the skill's `scripts/` folder (`sharp` + `playwright`). Any generated AI image layers pass through `remove-ai-watermarks` before final packaging.

## Visual continuity for existing UI and related screens

Load [`design-continuity`](../skills/design-continuity/SKILL.md) before extending an existing design or making multiple related screens. Pin the approved reference, reuse the shared shell and tokens, and review same-size renders together. The optional receipt checker detects differences in recorded observations; it does not inspect screenshots or replace visual review.

## Why `stop-slop` and `no-ai-slop` Work Best Together

Running two generic prose rewriters blindly creates churn. `webcraft-agent` splits their jobs sequentially:

1. **Drafting Guardrails (`stop-slop`)**: Enforced while writing headlines, storytelling copy, empty states, error strings, tooltips, and docs. Blocks filler openers, binary contrasts (`not X, it's Y`), em-dash crutches, passive agency, and enforces the 5-dimension scorecard (`>= 35/50`).
2. **Voice-Preserving Final Audit (`no-ai-slop`)**: Runs after the copy draft is complete, making minimum-effective edits so sharp human voice and specific numbers survive without generic smoothing.

**Boundary**: Neither skill touches code identifiers, API schemas, JSON keys, CSS variables, or syntax.

## AI Watermark Removal (`remove-ai-watermarks`)

`webcraft-agent` invokes the `remove-ai-watermarks` CLI whenever you generate, download, or embed user-owned AI images, icons, audio, video, or generated HTML/text wrappers.

- **Installed lightweight core (`uv tool install "remove-ai-watermarks[visible]"`)**: Supports visible AI mark detection/removal (`identify`, `visible`, `erase`), C2PA/EXIF/XMP metadata stripping (`metadata`), audio metadata (`audio metadata`), and text C2PA/Unicode steganography stripping (`text identify`, `text metadata`) on macOS CPU.
- **Hardware & Lawful-Use Boundaries**:
  - Never touches third-party paid stock, marketplace, or copyrighted previews.
  - Invisible *image* regeneration (`invisible`, `[qwen-zimage]`) requires NVIDIA CUDA and refuses macOS CPU/MPS; the skill falls back cleanly and points to `https://raiw.cc` if requested.
- **Optional Heavy Extras (Install Only When Needed)**:
  - Video marks + bundled FFmpeg: `uv tool install "remove-ai-watermarks[video]"`
  - Apple Silicon local text regeneration: `uv tool install "remove-ai-watermarks[text-mlx]"`
  - Audio spectral/neural cleaning: `uv tool install "remove-ai-watermarks[audio-detect,audio-codec]"`


## Cinematic web video

Start with design-continuity and motion-director. Use higgsfield-video for a new approved shot or supply a local master. Pass footage through video-optimizer and motion-qa. Retry an over-budget rendition locally. Reconcile provider jobs before any approved resubmission. For interactive pages continue through develop, web-quality-audit and check verify.
