# Upstream Attribution & Adaptations (`Liber1917/skill-router`)

- **Upstream Repository**: <https://github.com/Liber1917/skill-router>
- **Pinned Upstream Commit**: `e10e884d3c7b9652ab7029f6f384f7d1fe9d613c` (`2026-05-15T23:37:34+08:00`)
- **Upstream Author**: `Liber1917` (MIT License declared in upstream `README.md`)

## Preserved Architecture
- `ENTRY GUARD -> SCAN -> MATCH -> LOAD GUARD -> EXECUTE -> VERIFY -> CONTROL BOUNDARY GUARD` lifecycle
- Directory scanning across `.agents/skills/`, `.claude/skills/`, `.gemini/skills/`, `.cursor/skills/` (project overriding user-global)
- Confidence-band matching (`High >= 0.85`, `Medium 0.50–0.84`, `Low < 0.50`, `None` -> optional `npx skills find` fallback)
- Multi-skill cross-domain detection and sequential `Pipeline` / `Compose` orchestration
- `[skill-router]` grep-able audit output prefix contract
- Silent `CONTROL BOUNDARY GUARD` preventing repetitive routing prompts on same-domain follow-up turns

## Key Adaptations for `webcraft-agent`
1. **English-only specification** (replacing bilingual Chinese/English prompts and triggers).
2. **Autonomous Load Guard**: High-confidence matches auto-load immediately without pausing for confirmation per step, pausing only on genuine ambiguity or `/architect` load-bearing decisions.
3. **Two-Tier Priority**: Tier 1 prioritizes the 23 bundled `webcraft-agent` skills; Tier 2 pulls in local specialist skills (such as `cloudflare`, `web-perf`, `figma`, `modern-web-guidance`) on demand.
4. **Dynamic Workflow Depth**: Selects JS Mastery `Alpha` for quick websites/landing pages vs `Beta`/`GA` for dashboards, SaaS apps, and live services.
5. **Workspace design**. Routes explicit ICM, agent-context, and file-based workflow design requests to `icm-architect`. Existing workspace migrations require approval of the migration map.
6. **Mandatory Exit Gates**: Binds `stop-slop -> no-ai-slop` (human-facing copy only) and `remove-ai-watermarks` (user-owned AI assets) into every routed build/audit pipeline, plus an explicit Existing-URL Audit/Record/Test/Upgrade path.
