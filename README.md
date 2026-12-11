# WebCraft Agent (`webcraft-agent`)

<p align="center">
  <img src="assets/logo.svg" alt="WebCraft Agent logo" width="128" height="128" />
</p>

**`webcraft-agent`** is an auto-summoned engineering agent and Antigravity plugin (with a Claude Code adapter) for building, auditing, testing, and shipping **websites, dashboards, live services, and full-stack applications**.

Instead of relying on one-shot prompts that produce unarchitected code, generic AI prose, and watermarked assets, `webcraft-agent` combines five specialized open-source skill projects behind an autonomous router and a `PreInvocation` auto-summon hook.

---

## Why These Five Projects Were Combined

Each upstream project covers a distinct failure mode in AI-assisted web and product development:

| Component | Upstream Repo | Problem It Solves Together With the Rest |
| --- | --- | --- |
| **Engineering Lifecycle** | [`jsmastery-pro/skills`](https://github.com/jsmastery-pro/skills) | Prevents ad-hoc code generation by sequencing `scope -> audit -> architect -> develop -> check verify -> test -> check review -> document -> sync` (and `debug`), keeping durable state in `AGENTS.md`, `docs/scope/`, and `docs/specs/`. |
| **Autonomous Router** | [`Liber1917/skill-router`](https://github.com/Liber1917/skill-router) | Reads plain-English requests (or pasted URLs), discovers all 13 bundled skills plus local specialists, chooses workflow depth (`Alpha` vs `Beta/GA`), and outputs a grep-able `[skill-router]` audit trail. |
| **Structural Copy Rules** | [`hardikpandya/stop-slop`](https://github.com/hardikpandya/stop-slop) | Acts as Stage 1 during drafting: eliminates throat-clearing openers, em-dash crutches, passive inanimate agency, and binary contrasts with a 5-dimension `35/50` scorecard. |
| **Voice-Preserving Edit** | [`petergyang/no-ai-slop`](https://github.com/petergyang/no-ai-slop) | Acts as Stage 2 before delivery: runs a minimum-effective editorial pass so headlines, UI microcopy, and docs keep crisp human voice instead of becoming bland corporate text. |
| **AI Provenance Hygiene** | [`wiltodelta/remove-ai-watermarks`](https://github.com/wiltodelta/remove-ai-watermarks) | Audits and strips visible AI watermarks, C2PA/EXIF/XMP metadata, audio marks, and text provenance from **user-owned** AI media before shipping (never touching third-party stock assets). |

**Why `stop-slop` + `no-ai-slop` work best together:** running two copy rewriters arbitrarily creates over-edited prose. Here, `stop-slop` supplies the drafting constraints and checklist while copy is written, and `no-ai-slop` performs the final targeted polish on finished UI copy, empty states, error messages, and docs, while leaving source code untouched.

---

## How to Invoke It (Greenfield & Existing Websites)

### 1. Automatic Invocation (Zero Syntax Required)
With the plugin active, both `rules/AGENTS.md` and `hooks/auto-summon.py` (`PreInvocation`) detect build/app intents automatically:
- *"Build a SaaS analytics dashboard with billing webhooks and user roles."* Auto-selects **`Beta/GA`** depth.
- *"Create a fast landing page for an architectural studio."* Auto-selects **`Alpha`** depth.
- **Opt out anytime** by adding `"skip webcraft"` or `"no webcraft"` to your message.

### 2. Existing Website URL: Audit, Test, Record Evidence & Improve
When someone already has a live website and wants `webcraft-agent` to inspect it, capture visual/runtime evidence, run tests, and upgrade it, they paste the URL and write any of these:

```text
Use webcraft on https://example.com. Audit the site, test all flows, record screenshots and performance evidence, fix issues, clean copy, and improve it.
```

Or using explicit invocation syntax:
- **`@webcraft-agent`** `https://example.com: audit, test, record evidence, and upgrade UI and copy`
- **`[webcraft-agent]`** `https://example.com: check site health, capture traces, and implement fixes`

When triggered on an existing URL, `skill-router` automatically sequences:
1. **`audit`** (scans local codebase if present, or establishes baseline context)
2. **Live Inspection & Recording** (drives the `browser` subagent / `web-perf` to exercise flows, capture console/network logs, Core Web Vitals, and screenshot evidence)
3. **`scope` + `architect`** (records concrete improvement slices and architectural fixes)
4. **`develop` -> `test` -> `check verify` -> `check review`** (implements improvements, writes tests, captures after-change runtime proof, and runs a fresh-model diff review)
5. **`stop-slop` -> `no-ai-slop` -> `remove-ai-watermarks`** (polishes all UI copy/docs and checks user-owned AI assets)
6. **`document` + `sync`** (updates `AGENTS.md`, specs, and scope)

---

## Installation

### Quick Install (macOS / Linux)

```bash
git clone https://github.com/SilvereWolf/webcraft-agent.git ~/Developer/webcraft-agent
cd ~/Developer/webcraft-agent

# Install across Antigravity, Claude Code, ~/.agents, plus lightweight watermark CLI
./install.sh --mode copy --install-cli
```

Useful installer flags:
- `--target <all|antigravity|claude|agents>`: choose specific agent runtimes (default: `all`)
- `--mode <symlink|copy>`: symlink for live repo development, or `--mode copy` for a self-contained plugin install (recommended for Antigravity)
- `--install-cli`: runs `uv tool install --force "remove-ai-watermarks[visible]"` (lightweight non-ML stack for visible marks, C2PA/EXIF/XMP metadata, and text provenance on CPU)
- `--force`: overwrite existing links/skills cleanly
- `--uninstall`: cleanly remove installed symlinks/copies
- `--dry-run`: preview all changes first

### Hardware Notes for `remove-ai-watermarks`
- **Included with `--install-cli` (`[visible]`)**: Visible image watermarks (`visible`, `erase`), image `identify`, C2PA/EXIF/XMP metadata (`metadata`), and text C2PA/Unicode steganography (`text identify`, `text metadata`) run locally on CPU (including Apple Silicon macOS).
- **Optional heavy extras (install manually only if needed)**:
  - Video marks + bundled FFmpeg: `uv tool install "remove-ai-watermarks[video]"`
  - Apple Silicon MLX text regeneration: `uv tool install "remove-ai-watermarks[text-mlx]"`
  - Audio watermark detection & neural cleaning: `uv tool install "remove-ai-watermarks[audio-detect,audio-codec]"`
  - Invisible *image* pixel regeneration (`invisible`) requires **NVIDIA CUDA** (unavailable on macOS CPU/MPS; falls back to `https://raiw.cc`).

---

## Architecture & UML Execution Diagrams

Full architectural documentation also lives in [docs/architecture.md](docs/architecture.md) and [docs/skill-routing-guide.md](docs/skill-routing-guide.md).

### 1. Component Architecture

```mermaid
flowchart TB
    User["User Request (Build, Audit URL, Dashboard, Live Service)"]
    Host["Antigravity / Claude Code Host Runtime"]

    subgraph Plugin["webcraft-agent Plugin Bundle"]
        Manifest["plugin.json (Manifest + Metadata)"]
        Rule["rules/AGENTS.md (Always-On Auto-Summon Contract)"]
        HookCfg["hooks.json (Plugin Root Hook Registry)"]
        HookPy["hooks/auto-summon.py (Debounced PreInvocation Detector)"]
        Agent["agents/webcraft-agent.md (Orchestrator Persona)"]
    end

    subgraph Router["Autonomous Two-Tier Routing Engine"]
        SR["skills/skill-router/SKILL.md (English Autonomous Router)"]
        AuditLog["[skill-router] Grep-able Audit Trail"]
    end

    subgraph Tier1["Tier 1: 13 Bundled Core Skills"]
        direction TB
        JSM["JS Mastery Lifecycle (scope, audit, architect, develop, check, test, document, sync, debug)"]
        Slop1["stop-slop (Stage 1: Drafting Guardrails + 35/50 Score)"]
        Slop2["no-ai-slop (Stage 2: Voice-Preserving Editorial Pass)"]
        RAIW["remove-ai-watermarks Skill + scripts/probe.py"]
    end

    subgraph Tier2["Tier 2: Local Specialists and Runtime Tools"]
        LocalSkills["~/.agents/skills & ~/.claude/skills (cloudflare, web-perf, figma, modern-web-guidance)"]
        Browser["Live Browser Subagent / Chrome DevTools MCP (Screenshots & Traces)"]
        CLI["remove-ai-watermarks CLI (uv tool: visible, metadata, text, erase)"]
    end

    User --> Host
    Host -->|"invocationNum == 0"| HookCfg
    HookCfg --> HookPy
    Host --> Rule
    HookPy -->|"Injects [webcraft-agent] directive"| Agent
    Rule -->|"Auto-summons on web/app intent"| Agent
    Agent --> SR
    SR --> AuditLog
    SR --> Tier1
    SR -.->|"Opportunistic domain match"| Tier2
    RAIW --> CLI
    JSM -.->|"check verify / live URL proof"| Browser
```

### 2. Execution Sequence

```mermaid
sequenceDiagram
    actor U as User
    participant H as Host Runtime
    participant Hook as hooks/auto-summon.py
    participant W as webcraft-agent
    participant R as skill-router
    participant J as JS Mastery Chain
    participant B as Browser / Check Verify
    participant C as Copy Gate (stop-slop + no-ai-slop)
    participant M as remove-ai-watermarks CLI

    U->>H: Prompt (build site/dashboard/service OR inspect URL)
    H->>Hook: PreInvocation JSON (invocationNum = 0)
    alt Opt-out ("skip webcraft") or pure Q&A
        Hook-->>H: {} (fail open, silent pass-through)
    else Web / Dashboard / Service / URL Intent Detected
        Hook-->>H: systemMessage ("[webcraft-agent] Auto-summon active")
        H->>W: Summon webcraft-agent (via rule + hook)
        W->>R: Enter ENTRY GUARD -> SCAN (Tier 1 + Tier 2)
        R-->>W: [skill-router] Selected Depth + Pipeline Plan

        loop Feature / Upgrade Loop
            W->>J: Execute phase (audit / scope / architect / develop)
            opt Existing Live URL or UI Verification
                J->>B: Navigate, interact, capture screenshots & traces
                B-->>J: Runtime evidence ledger (pass / fail / metrics)
            end
            J->>J: Run tests (/test) and fresh-model review (/check review)
        end

        W->>C: Stage 1 (stop-slop) + Stage 2 (no-ai-slop) on UI copy & docs
        C-->>W: Clean, specific human copy (source code untouched)

        opt User-Owned AI Media or Generated Text Assets
            W->>M: probe.py -> identify -> strip visible/metadata/text marks (-o)
            M-->>W: Verified clean asset paths
        end

        W->>J: Final reconciliation (/document + /sync)
        W-->>U: VERIFIED summary, [skill-router] log, and saved evidence paths
    end
```

### 3. Skill Router State Machine

```mermaid
stateDiagram-v2
    [*] --> EntryGuard

    EntryGuard --> PassThrough : Opt-out or casual chat / pure Q&A
    PassThrough --> [*]

    EntryGuard --> ScanSkills : Website, dashboard, service, URL audit, or bug detected
    ScanSkills --> MatchAndScore : 13 Tier-1 bundled + N Tier-2 local skills indexed

    MatchAndScore --> AutoLoadHigh : Confidence >= 0.85 or clear workflow phase
    MatchAndScore --> Disambiguate : Medium conflict or Low < 0.50
    MatchAndScore --> NetworkFallback : No local match

    Disambiguate --> AutoLoadHigh : User picks direction
    NetworkFallback --> AutoLoadHigh : User approves npx skills install

    AutoLoadHigh --> ExecuteWorkflow : Emit skill-router Load (auto) and run phase
    ExecuteWorkflow --> LoadBearingGate : Architect finds unmade tech/design choice
    LoadBearingGate --> ExecuteWorkflow : Decision ratified in docs/specs/

    ExecuteWorkflow --> MandatoryCopyGate : Code & tests ready
    MandatoryCopyGate --> MandatoryAssetGate : stop-slop + no-ai-slop PASS
    MandatoryAssetGate --> VerifyOutcome : remove-ai-watermarks PASS or SKIPPED

    VerifyOutcome --> ScanSkills : Check verify failed -> route to /debug
    VerifyOutcome --> ControlBoundaryGuard : Check verify PASS with concrete evidence

    ControlBoundaryGuard --> PassThrough : Follow-up in same thread >= 0.85 (silent)
    ControlBoundaryGuard --> ScanSkills : New domain shift or explicit route command
```

### 4. Task-to-Skill Routing Flowchart

```mermaid
flowchart LR
    Req["Incoming Request"] --> Type{"Classify Task Archetype"}

    Type -->|"Quick Website / Landing Page"| Alpha["Depth: Alpha"]
    Type -->|"Dashboard / SaaS / Live Service / API"| Beta["Depth: Beta or GA"]
    Type -->|"Existing URL (Audit, Test, Record, Improve)"| UrlFlow["Depth: Beta or GA (URL Mode)"]
    Type -->|"Bug / Regression / Failing Test"| BugFlow["Depth: Targeted Debug"]

    Alpha --> A_Chain["scope -> architect (if open) -> develop -> check verify"]
    Beta --> B_Chain["scope + audit -> architect -> develop -> check verify -> test -> check review -> document -> sync"]
    UrlFlow --> U_Chain["audit -> browser/web-perf recording -> scope -> architect -> develop -> test -> check verify -> check review -> sync"]
    BugFlow --> D_Chain["debug -> test -> check verify"]

    A_Chain --> Tier2{"Needs Specialist?"}
    B_Chain --> Tier2
    U_Chain --> Tier2
    D_Chain --> Tier2

    Tier2 -->|"Cloudflare / Figma / CWV / Video"| SpecSkills["Pull Tier-2 Skills (cloudflare, figma, web-perf, hyperframes)"]
    Tier2 -->|"Standard Stack"| CopyGate

    SpecSkills --> CopyGate["Mandatory Gate A: stop-slop -> no-ai-slop (Human Copy Only)"]
    CopyGate --> AssetGate["Mandatory Gate B: remove-ai-watermarks (User-Owned AI Assets Only)"]
    AssetGate --> Ship["Verified Output + Evidence Ledger"]
```

---

## Bundled Skills Matrix (13 Tier-1 Skills)

| Skill | Role | Upstream Source |
| --- | --- | --- |
| `scope` | Coarse living scope & workflow depth selector (`docs/scope/`) | `jsmastery-pro/skills` |
| `audit` | Codebase discovery & `AGENTS.md` context bootstrapper | `jsmastery-pro/skills` |
| `architect` | Load-bearing decisions & build specs (`docs/specs/`) | `jsmastery-pro/skills` |
| `develop` | Spec-gated implementation for UI & backend logic | `jsmastery-pro/skills` |
| `check` | Runtime verification (`/check verify`) & fresh-model review (`/check review`) | `jsmastery-pro/skills` |
| `test` | Test suite & regression test generation | `jsmastery-pro/skills` |
| `document` | PR text, changelog, release notes, postmortem | `jsmastery-pro/skills` |
| `sync` | Final reconciliation of `AGENTS.md`, scope, and specs | `jsmastery-pro/skills` |
| `debug` | Reproduce, localize, fix root cause, hand off regression test | `jsmastery-pro/skills` |
| `stop-slop` | Stage 1 AI-slop drafting guardrails + `35/50` scorecard | `hardikpandya/stop-slop` |
| `no-ai-slop` | Stage 2 voice-preserving editorial copy audit | `petergyang/no-ai-slop` |
| `remove-ai-watermarks` | Visible mark, metadata, audio & text AI provenance cleaner | `wiltodelta/remove-ai-watermarks` |
| `skill-router` | Adapted autonomous English two-tier meta-router | `Liber1917/skill-router` (adapted) |

---

## Verification & Testing

Run the built-in test suite and structural plugin validator anytime:

```bash
python3 -m unittest discover -s tests -v
python3 tests/validate_plugin.py
bash -n install.sh scripts/sync-upstream.sh
```

To pull future updates from upstream skills while preserving the adapted English router:

```bash
./scripts/sync-upstream.sh
```

---

## License & Attribution

Original orchestration code, hooks, adapters, and documentation are licensed under the [MIT License](LICENSE). All bundled upstream skills keep their original licenses and copyright notices in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md), pinned to exact upstream SHAs in [UPSTREAM_LOCK.json](UPSTREAM_LOCK.json).
