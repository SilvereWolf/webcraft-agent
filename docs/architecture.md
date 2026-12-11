# WebCraft Agent Architecture & UML Diagrams

This document details how `webcraft-agent` integrates Antigravity's plugin layer, `PreInvocation` hook enforcement, `Liber1917/skill-router`, `jsmastery-pro/skills`, `hardikpandya/stop-slop`, `petergyang/no-ai-slop`, and `wiltodelta/remove-ai-watermarks`.

---

## 1. Component Architecture Diagram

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

---

## 2. Execution Sequence Diagram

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

---

## 3. Skill Router State Machine Diagram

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

---

## 4. Task-to-Skill Routing Flowchart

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
