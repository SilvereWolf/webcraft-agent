# WebCraft Agent Architecture & UML Diagrams

This document details how `webcraft-agent` integrates Antigravity's plugin layer, `PreInvocation` hook enforcement, `Liber1917/skill-router`, `RinDig/icm-architect`, `jsmastery-pro/skills`, `addyosmani/web-quality-skills`, `codewithowais/senior-backend-dev`, `EvoLinkAI/Awesome-Nano-Banana-3-usecases-library`, `hardikpandya/stop-slop`, `petergyang/no-ai-slop`, and `wiltodelta/remove-ai-watermarks`.

---

## 1. Component Architecture Diagram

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
        ICM["Workspace design (icm-architect)"]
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

---

## 2. Execution Sequence Diagram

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

---

## 3. Skill Router State Machine Diagram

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

---

## 4. Task-to-Skill Routing Flowchart

```mermaid
flowchart LR
    Req["Incoming Request"] --> Type{"Classify Task Archetype"}

    Type -->|"Agent workspace or file-based process"| ICM["icm-architect: choose form and design contracts"]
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
