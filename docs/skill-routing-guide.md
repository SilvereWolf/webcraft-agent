# Skill Routing & Quality Gate Guide

This guide explains how `webcraft-agent` uses `skill-router` to pick the right engineering phases, keep copy human, and strip AI watermarks across every web build.

## Two-Tier Skill Discovery

When `webcraft-agent` starts a task, `skill-router` resolves skills with strict precedence:

1. **Tier 1: Bundled Core Backbone (13 skills inside `webcraft-agent`)**
   - Engineering workflow (`jsmastery-pro/skills`): `scope`, `audit`, `architect`, `develop`, `check`, `test`, `document`, `sync`, `debug`
   - Human copy defense: `stop-slop`, `no-ai-slop`
   - Asset provenance: `remove-ai-watermarks`
   - Meta-routing: `skill-router`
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

## Dynamic JS Mastery Depth Selection

| Request Type | Selected Depth | Executed Phase Chain |
| --- | --- | --- |
| Quick website, landing page, portfolio, marketing site | **Alpha** | `scope` (greenfield) -> `architect` (if design/stack open) -> `develop` -> `check verify` |
| Dashboard, SaaS app, live service, REST/GraphQL API, full-stack app | **Beta / GA** | `scope` + `audit` -> `architect` -> `develop` -> `check verify` -> `test` -> `check review` -> `document` -> `sync` |
| Existing live URL (`audit`, `test`, `record evidence`, `improve`) | **Beta / GA** | `audit` -> live `browser`/`web-perf` recording -> `scope` -> `architect` -> `develop` -> `test` -> `check verify` -> `check review` -> `sync` |
| Bug, crash, test regression | **Debug** | `debug` -> `test` -> `check verify` |

## Why `stop-slop` and `no-ai-slop` Work Best Together

Running two generic prose rewriters blindly creates churn. `webcraft-agent` splits their jobs sequentially:

1. **Drafting Guardrails (`stop-slop`)**: Enforced while writing headlines, product copy, empty states, error strings, tooltips, and docs. Blocks filler openers, binary contrasts (`not X, it's Y`), em-dash crutches, passive agency, and enforces the 5-dimension scorecard (`>= 35/50`).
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
