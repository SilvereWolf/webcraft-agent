# WebCraft Agent (`webcraft-agent`)

[Review the human approval and staging workflow](docs/approval-workflow.md)

<p align="center">
  <img src="assets/logo.svg" alt="WebCraft Agent logo" width="128" height="128" />
</p>

**`webcraft-agent`** is a web engineering agent for Codex, Antigravity, and Claude Code. It builds, audits, tests, and ships **websites, 2.5D parallax & Live2D web experiences, dashboards, backend APIs, live services, and full-stack applications**. It can also map an existing project for handoff or design an ICM workspace for a repeatable process.

Webcraft’s router selects from nine open-source skill projects and any relevant local skills. Antigravity also provides a `PreInvocation` auto-summon hook.

**[Browse the recorded Webcraft runs](https://silverewolf.github.io/webcraft-agent/)** · Pick a recording and press **Play**, or select a skill on the chart and choose **Watch this skill**. Playback works in your browser without a Codex installation or account.

Start with the [heading regression](https://silverewolf.github.io/webcraft-agent/?run=heading), [backend contract](https://silverewolf.github.io/webcraft-agent/?run=service) or [five web checks](https://silverewolf.github.io/webcraft-agent/?run=url). **Jump to failure** goes to the first recorded failure when one occurred. Events keep their original timestamps with shorter playback pauses.

These are real Codex runs on small, deliberately scoped projects. The tasks specify which skills to exercise and some begin with missing files or failing checks. The chart preserves loader events and agent-reported outcomes. The web audit checks local source, the visual examples test controller logic, and the asset example checks tool availability. Entering a custom task switches to a keyword-based simulation. Select **Recorded playback** to return to the recordings.

## Motion and video in 1.4.0

[Play the web video regression](https://silverewolf.github.io/webcraft-agent/?run=motion) or [inspect the Higgsfield quote retry](https://silverewolf.github.io/webcraft-agent/?run=provider). The first run uses an FFmpeg test clip. The second validates recorded responses from the signed-in CLI. No generation credits were spent.

For a new shot, install the [official Higgsfield CLI](https://github.com/higgsfield-ai/cli), run `higgsfield auth login`, and select a workspace. Run these commands from the checkout in a network-enabled terminal. Sandbox restrictions may block remote calls in a live Codex session.

```sh
python3 skills/higgsfield-video/scripts/shot.py probe
python3 skills/higgsfield-video/scripts/shot.py estimate --model seedance_2_0 --prompt "Slow push toward a ceramic bowl"
```

The estimate is a quote, not a price guarantee. For approved generation replace `estimate` with `submit` and supply `--approved --budget CREDITS --receipt PRIVATE_PATH`. Each receipt reserves one attempt and holds the provider response. Keep it private and reuse the downloaded master. Reconcile a timeout with the provider before authorizing a retry.

For a silent background clip, install FFmpeg with ffprobe and run the following against a local master. Use a fresh output directory for each attempt.

```sh
python3 skills/video-optimizer/scripts/encode.py master.mp4 web-video
python3 skills/motion-qa/scripts/verify.py web-video/desktop.mp4 --max-bytes 4000000
python3 skills/motion-qa/scripts/verify.py web-video/mobile.mp4 --max-bytes 2000000
```

Check loop seams, reduced motion, fallback and browser playback separately. File verification covers format, average frame rate, decoding and byte limits.

## Live flowchart

To run the actual agent, use a local checkout, Python 3.9 or later and a signed-in Codex CLI on macOS or Linux.

```sh
git clone https://github.com/SilvereWolf/webcraft-agent.git
cd webcraft-agent
python3 scripts/flow.py
```

Open [the local chart](http://127.0.0.1:47821/) if it doesn't open automatically. With **Live Codex run** checked, enter a task and press **Play**. This sends your prompt to Codex using your account and consumes your usual usage allowance. Each run gets a new folder under `webcraft-runs/` beside the checkout. The CLI uses workspace-write isolation and ignores user configuration. Use **Stop run** to cancel and Ctrl+C in the terminal to stop the server.

The timeline records reads through the bundled skill loader and outcomes reported by the agent. Select an event to revisit a transition. A skill read outside the loader or an unreported result can be absent. The final message and working folder appear under the log. Uncheck live mode to explore the offline examples.

---

## Bundled projects

Each upstream project covers a distinct failure mode in full-stack web, visual, and service delivery:

| Component | Upstream Repo | Problem It Solves Together With the Rest |
| --- | --- | --- |
| **Engineering Lifecycle (9 skills)** | [`jsmastery-pro/skills`](https://github.com/jsmastery-pro/skills) | Prevents ad-hoc code generation by sequencing `scope -> audit -> architect -> develop -> check verify -> test -> check review -> document -> sync` (and `debug`), keeping durable state in `AGENTS.md`, `docs/scope/`, and `docs/specs/`. |
| **Workspace design (1 skill)** | [`RinDig/icm-architect`](https://github.com/RinDig/icm-architect) | Maps projects for handoff and designs agent workspaces with a routing file and per-stage instructions. |
| **Web Quality & Lighthouse 13+ (6 skills)** | [`addyosmani/web-quality-skills`](https://github.com/addyosmani/web-quality-skills) | Adds evidence-led audits for Core Web Vitals (`LCP`, `INP`, `CLS`), runtime performance, WCAG 2.2 accessibility, technical SEO, and security best practices instead of guessing optimizations. |
| **Backend Systems Engineering (1 skill)** | [`codewithowais/senior-backend-dev`](https://github.com/codewithowais/senior-backend-dev) | Grounds APIs (REST, GraphQL, gRPC), database schemas/migrations, ADRs, and failure-mode design across Node.js/TypeScript, Python, Java, Go, and Rust. |
| **2.5D Parallax & Live2D Visuals (2 skills)** | [`EvoLinkAI/Awesome-Nano-Banana-3-usecases-library`](https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library) | Adds scroll-driven 4K 2.5D multi-plane parallax websites (`nano-banana-parallax`) and zero-dependency WebGL interactive avatars (`nano-banana-live2d`), with generated assets routed straight through `remove-ai-watermarks` before shipping. |
| **Autonomous Router (1 skill)** | [`Liber1917/skill-router`](https://github.com/Liber1917/skill-router) | Reads plain-English requests (or pasted URLs), discovers all 28 bundled skills plus local specialists, chooses workflow depth (`Alpha` vs `Beta/GA`), and outputs a grep-able `[skill-router]` audit trail. |
| **Structural Copy Rules (1 skill)** | [`hardikpandya/stop-slop`](https://github.com/hardikpandya/stop-slop) | Acts as Stage 1 during drafting: eliminates throat-clearing openers, em-dash crutches, passive inanimate agency, and binary contrasts with a 5-dimension `35/50` scorecard. |
| **Voice-Preserving Edit (1 skill)** | [`petergyang/no-ai-slop`](https://github.com/petergyang/no-ai-slop) | Acts as Stage 2 before delivery: runs a minimum-effective editorial pass so headlines, UI microcopy, and docs keep crisp human voice instead of becoming bland corporate text. |
| **AI Provenance Hygiene (1 skill)** | [`wiltodelta/remove-ai-watermarks`](https://github.com/wiltodelta/remove-ai-watermarks) | Audits and strips visible AI watermarks, C2PA/EXIF/XMP metadata, audio marks, and text provenance from **user-owned** AI media before shipping (never touching third-party stock assets). |

**Why `stop-slop` + `no-ai-slop` work best together:** running two copy rewriters arbitrarily creates over-edited prose. Here, `stop-slop` supplies the drafting constraints and checklist while copy is written, and `no-ai-slop` performs the final targeted polish on finished UI copy, empty states, error messages, and docs, while leaving source code untouched.

---

## How to Invoke It (Greenfield & Existing Websites)

### 1. Automatic invocation in Antigravity
With the plugin active, both `rules/AGENTS.md` and `hooks/auto-summon.py` (`PreInvocation`) detect build/app intents automatically:
- *"Build a SaaS analytics dashboard with billing webhooks and user roles."* Auto-selects **`Beta/GA`** depth (pairing `architect` + `senior-backend-dev` + `web-quality-audit`).
- *"Create a fast landing page for an architectural studio."* Auto-selects **`Alpha`** depth (including `web-quality-audit` for SEO, WCAG 2.2 accessibility, and CWV).
- *"Build a 2.5D parallax scrollytelling site for a mountain tea house."* Routes to **`nano-banana-parallax`** -> `web-quality-audit` -> `stop-slop`/`no-ai-slop` -> `remove-ai-watermarks`.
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
2. **`web-quality-audit` + Live Recording** (evaluates Core Web Vitals, performance, WCAG 2.2 accessibility, SEO, and security best practices alongside the `browser` subagent / `web-perf` to exercise flows, capture console/network logs, and save screenshots)
3. **`scope` + `architect` (+ `senior-backend-dev`)** (records prioritized fixes, frontend upgrades, and backend/API improvements)
4. **`develop` -> `test` -> `check verify` -> `check review`** (implements improvements, writes tests, captures after-change runtime proof, and runs a fresh-model diff review)
5. **`stop-slop` -> `no-ai-slop` -> `remove-ai-watermarks`** (polishes all UI copy/docs and checks user-owned AI assets)
6. **`document` + `sync`** (updates `AGENTS.md`, specs, and scope)

---

## Installation

### Codex desktop

From the Webcraft checkout, build the local Codex package, register its marketplace, and install it:

```bash
python3 scripts/build-codex-plugin.py
codex plugin marketplace add "$PWD"
codex plugin add webcraft-agent@webcraft-local
```

In a new local Codex chat, type `@webcraft-agent`, select the plugin, then enter your task.

- `@webcraft-agent Map this repo for handoff. Show me the proposed layout first.` Webcraft uses ICM to inspect the project. It waits for approval before reorganizing existing files.
- `@webcraft-agent Fix the mobile menu.` Webcraft uses its debugging workflow.

After updating the checkout, rerun the build command and `codex plugin add webcraft-agent@webcraft-local` to refresh the installed copy. Start a new chat to load it.

### Quick Install (macOS / Linux)

```bash
git clone https://github.com/SilvereWolf/webcraft-agent.git ~/Developer/webcraft-agent
cd ~/Developer/webcraft-agent

# Install across Antigravity, Claude Code, ~/.agents, plus lightweight watermark CLI
./install.sh --mode copy --install-cli
```

Useful installer flags:
- `--target <all|antigravity|claude|agents>`: choose specific agent runtimes (default: `all`)
- `--mode <symlink|copy>`: symlink for live repo development, or `--mode copy` for a self-contained plugin install
- `--install-cli`: runs `uv tool install --force "remove-ai-watermarks[visible]"` (lightweight non-ML stack for visible marks, C2PA/EXIF/XMP metadata, and text provenance on CPU)
- `--force`: overwrite existing links/skills cleanly
- `--uninstall`: cleanly remove installed symlinks/copies
- `--dry-run`: preview all changes first

### Setup for Nano Banana 3 Skills (Zero API Key by Default)
When using `nano-banana-parallax` or `nano-banana-live2d`:
- **Default in Antigravity (zero API key)**: `webcraft-agent` automatically invokes Antigravity's built-in `image-generator` subagent to generate raw layer PNGs locally, then runs automatic flat-backdrop chroma keying (`clean-rgba --key-bg auto`), Live2D crop/uncrop (`manifest` + `uncrop`), `remove-ai-watermarks`, and `sharp` / WebGL assembly.
- **Optional EvoLink override**: If you set `EVOLINK_API_KEY` (or connect an EvoLink MCP server), the pipeline can call EvoLink's direct API instead.
- On first use, install Node dependencies inside that skill's `scripts/` directory (`npm install` for `sharp` + `playwright`, plus `npx playwright install chromium` for browser QA).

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
    User["User Request (Build, Audit URL, Dashboard, Backend, 2.5D Parallax, Live2D)"]
    Host["Antigravity Host Runtime"]
    Codex["Codex (explicit Webcraft invocation)"]
    Claude["Claude Code agent adapter"]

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

    subgraph Tier1["Tier 1: 28 Bundled Core Skills"]
        direction TB
        ICM["icm-architect (workspace design and handoff maps)"]
        JSM["JS Mastery Lifecycle (9: scope, audit, architect, develop, check, test, document, sync, debug)"]
        WQ["Web Quality Suite (6: web-quality-audit, core-web-vitals, performance, accessibility, seo, best-practices)"]
        SBD["Backend Engineering (1: senior-backend-dev APIs, DB schemas, ADRs, reliability)"]
        NB3["Interactive Visuals (2: nano-banana-parallax 4K 2.5D, nano-banana-live2d WebGL avatar)"]
        Design["Design continuity"]
        Motion["Motion director → Higgsfield or supplied video → optimizer → motion QA"]
        Gates["Mandatory Exit Gates (stop-slop, no-ai-slop, remove-ai-watermarks)"]
    end

    subgraph Tier2["Tier 2: Local Specialists and Runtime Tools"]
        LocalSkills["~/.agents/skills & ~/.claude/skills (cloudflare, web-perf, figma, modern-web-guidance)"]
        ImgGen["Built-in image-generator Subagent (Zero-Key Default) / Optional EvoLink"]
        Browser["Live Browser Subagent / Chrome DevTools MCP / Playwright QA"]
        CLI["remove-ai-watermarks CLI (uv tool: visible, metadata, text, erase)"]
    end

    User --> Host
    User --> Codex
    User --> Claude
    Codex -->|"Codex entry skill"| Agent
    Claude --> SR
    Host -->|"invocationNum == 0"| HookCfg
    HookCfg --> HookPy
    Host --> Rule
    HookPy -->|"Injects [webcraft-agent] directive"| Agent
    Rule -->|"Auto-summons on web/app intent"| Agent
    Agent --> SR
    SR --> AuditLog
    SR --> Tier1
    SR -.->|"Opportunistic domain match"| Tier2
    Gates --> CLI
    SR --> Design --> Motion
    Motion --> Browser
    NB3 -->|"Default zero-key layer generation"| ImgGen
    NB3 -.->|"Clean generated RGBA layers"| CLI
    NB3 -.->|"Playwright pixel and avatar QA"| Browser
    WQ -.->|"Evidence-led browser & trace checks"| Browser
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
    participant J as JS Mastery + senior-backend-dev
    participant V as Nano Banana 3 Visuals
    participant Q as Web Quality Suite + Browser
    participant C as Copy Gate (stop-slop + no-ai-slop)
    participant M as remove-ai-watermarks CLI

    U->>H: Prompt (build site/dashboard/backend/2.5D/Live2D OR inspect URL)
    H->>Hook: PreInvocation JSON (invocationNum = 0)
    alt Opt-out ("skip webcraft") or pure Q&A / bare Git link
        Hook-->>H: {} (fail open, silent pass-through)
    else Web / Dashboard / Backend / Visual / URL Intent Detected
        Hook-->>H: systemMessage ("[webcraft-agent] Auto-summon active")
        H->>W: Summon webcraft-agent (via rule + hook)
        W->>R: Enter ENTRY GUARD -> SCAN (28 Tier-1 + Tier-2)
        R-->>W: [skill-router] Selected Depth + Pipeline Plan

        loop Feature / Backend / Visual / Upgrade Loop
            W->>J: Execute phase (audit / scope / architect + senior-backend-dev / develop)
            opt 2.5D Parallax Storytelling or Live2D Avatar
                W->>V: Generate layers via built-in image-generator (zero-key default) or optional EvoLink
                V-->>W: Auto chroma-key / uncrop -> self-contained HTML + Playwright QA
            end
            opt Frontend Surface or Existing Live URL
                J->>Q: Run web-quality-audit (CWV, WCAG 2.2, SEO, Security) + live browser capture
                Q-->>J: Runtime evidence ledger (screenshots, traces, audit findings)
            end
            J->>J: Run tests (/test) and fresh-model review (/check review)
        end

        W->>C: Stage 1 (stop-slop) + Stage 2 (no-ai-slop) on UI/story copy & docs
        C-->>W: Clean, specific human copy (source code untouched)

        opt User-Owned AI Media (including Nano Banana 3 assets) or Generated Text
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

    EntryGuard --> PassThrough : Opt-out, casual chat, pure Q&A, or bare repo URL
    PassThrough --> [*]

    EntryGuard --> ScanSkills : Website, dashboard, 2.5D/Live2D, backend/API, URL audit, or bug detected
    ScanSkills --> MatchAndScore : 28 Tier-1 bundled + N Tier-2 local skills indexed

    MatchAndScore --> AutoLoadHigh : Confidence >= 0.85 or clear workflow phase
    MatchAndScore --> Disambiguate : Medium conflict or Low < 0.50
    MatchAndScore --> NetworkFallback : No local match

    Disambiguate --> AutoLoadHigh : User picks direction
    NetworkFallback --> AutoLoadHigh : User approves npx skills install

    AutoLoadHigh --> ExecuteWorkflow : Emit skill-router Load (auto) and run JS Mastery phase
    ExecuteWorkflow --> InteractiveVisuals : 2.5D parallax or Live2D web avatar requested
    InteractiveVisuals --> ExecuteWorkflow : nano-banana-parallax / nano-banana-live2d built
    ExecuteWorkflow --> BackendEngineering : API, DB schema, ADR, or service reliability needed
    BackendEngineering --> ExecuteWorkflow : senior-backend-dev patterns applied
    ExecuteWorkflow --> WebQualityAudit : Website UI or live URL verification needed
    WebQualityAudit --> ExecuteWorkflow : CWV, WCAG 2.2, SEO, and security evidence recorded
    ExecuteWorkflow --> LoadBearingGate : Architect finds unmade tech/design choice
    LoadBearingGate --> ExecuteWorkflow : Decision ratified in docs/specs/

    ExecuteWorkflow --> MandatoryCopyGate : Code & visuals ready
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
    Type -->|"Interactive 2.5D Parallax / Live2D Web"| Visuals["Depth: Alpha or Beta (Visuals)"]
    Type -->|"Dashboard / SaaS / Full-Stack App"| Beta["Depth: Beta or GA"]
    Type -->|"Backend / Live Service / API / DB"| Backend["Depth: Beta or GA (Backend)"]
    Type -->|"Existing URL (Audit, Test, Record, Improve)"| UrlFlow["Depth: Beta or GA (URL Mode)"]
    Type -->|"Bug / Regression / Failing Test"| BugFlow["Depth: Targeted Debug"]

    Alpha --> A_Chain["scope -> architect -> develop -> web-quality-audit -> check verify"]
    Visuals --> V_Chain["scope -> nano-banana-parallax or nano-banana-live2d -> web-quality-audit -> check verify"]
    Beta --> B_Chain["scope + audit -> architect + senior-backend-dev -> develop -> web-quality-audit -> check verify -> test -> check review -> document -> sync"]
    Backend --> S_Chain["scope + audit -> architect + senior-backend-dev -> develop -> check verify -> test -> check review -> document -> sync"]
    UrlFlow --> U_Chain["audit -> web-quality-audit (CWV/a11y/SEO/security) + browser recording -> scope -> architect + senior-backend-dev -> develop -> test -> check verify -> check review -> sync"]
    BugFlow --> D_Chain["debug (+ senior-backend-dev or web-quality-skills) -> test -> check verify"]

    A_Chain --> Tier2{"Needs Tier-2 Specialist?"}
    V_Chain --> Tier2
    B_Chain --> Tier2
    S_Chain --> Tier2
    U_Chain --> Tier2
    D_Chain --> Tier2

    Tier2 -->|"Cloudflare / Figma / CWV Trace / Video"| SpecSkills["Pull Tier-2 Skills (cloudflare, figma, web-perf, hyperframes)"]
    Tier2 -->|"Standard Stack"| CopyGate

    SpecSkills --> CopyGate["Mandatory Gate A: stop-slop + no-ai-slop (Human Copy Only)"]
    CopyGate --> AssetGate["Mandatory Gate B: remove-ai-watermarks (User-Owned AI Assets Only)"]
    AssetGate --> Ship["Verified Output + Evidence Ledger"]
```

---

## Bundled Skills Matrix (28 Tier-1 Skills)

| Skill | Role | Upstream Source |
| --- | --- | --- |
| `scope` | Coarse living scope & workflow depth selector (`docs/scope/`) | `jsmastery-pro/skills` |
| `audit` | Codebase discovery & `AGENTS.md` context bootstrapper | `jsmastery-pro/skills` |
| `architect` | Load-bearing decisions & build specs (`docs/specs/`) | `jsmastery-pro/skills` |
| `icm-architect` | Design an agent workspace, map a repository for handoff, or propose a folder reorganization | `RinDig/icm-architect` |
| `develop` | Spec-gated implementation for UI & backend logic | `jsmastery-pro/skills` |
| `check` | Runtime verification (`/check verify`) & fresh-model review (`/check review`) | `jsmastery-pro/skills` |
| `test` | Test suite & regression test generation | `jsmastery-pro/skills` |
| `document` | PR text, changelog, release notes, postmortem | `jsmastery-pro/skills` |
| `sync` | Final reconciliation of `AGENTS.md`, scope, and specs | `jsmastery-pro/skills` |
| `debug` | Reproduce, localize, fix root cause, hand off regression test | `jsmastery-pro/skills` |
| `web-quality-audit` | Umbrella Lighthouse 13+ audit across CWV, a11y, SEO, best practices | `addyosmani/web-quality-skills` |
| `core-web-vitals` | Targeted LCP, INP, and CLS optimization from lab/field traces | `addyosmani/web-quality-skills` |
| `performance` | Loading speed, runtime responsiveness, and asset delivery | `addyosmani/web-quality-skills` |
| `accessibility` | WCAG 2.2 patterns, keyboard navigation, ARIA, screen reader support | `addyosmani/web-quality-skills` |
| `seo` | Technical SEO, metadata, crawlability, and structured data | `addyosmani/web-quality-skills` |
| `best-practices` | Web security hardening, modern compatibility, and code quality | `addyosmani/web-quality-skills` |
| `senior-backend-dev` | Production REST/GraphQL/gRPC APIs, DB schemas, ADRs, reliability | `codewithowais/senior-backend-dev` |
| `design-continuity` | Preserve visual references across screens | Webcraft |
| `motion-director` | Plan choreography, shot boundaries and fallbacks | Webcraft |
| `higgsfield-video` | Estimate and submit approved shots | Webcraft |
| `video-optimizer` | Encode web variants and poster | Webcraft |
| `motion-qa` | Verify media and browser playback | Webcraft |
| `nano-banana-parallax` | Scroll-driven 4K multi-plane 2.5D parallax storytelling websites | `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library` |
| `nano-banana-live2d` | Live2D-style zero-dependency WebGL interactive web character | `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library` |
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

To restore only the ICM bundle at the revision recorded in `UPSTREAM_LOCK.json`, run `./scripts/sync-upstream.sh icm-architect`.

---

## License & Attribution

Original orchestration code, hooks, adapters, and documentation are licensed under the [MIT License](LICENSE). All bundled upstream skills keep their original licenses and copyright notices in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md), pinned to exact upstream SHAs in [UPSTREAM_LOCK.json](UPSTREAM_LOCK.json).
