# WebCraft Agent Auto-Summon Rule

## Mandatory human review

Include an evidence log in every spec, even assumed specs. Present linked evidence and wait for explicit human approval before advancing scope, paid work, creative acceptance, staging and production as applicable. Record reviewer, UTC time, decision and revision. Missing or changed evidence blocks promotion. Always use isolated staging first. Before any production push, merge that deploys, publication or rollback, show the staging URL, smoke results, captures, rollback target and exact commit or artifact digest. Require separate human production approval for that destination and revision. Tests, prior approvals and automation cannot grant it. This overrides any automatic progression below.


## When to Summon `webcraft-agent`

Automatically summon `webcraft-agent` (via `invoke_subagent` with `TypeName: "webcraft-agent"`, or execute the full `webcraft-agent` + `skill-router` workflow inline when the task requires interactive browser/user steps or direct main-thread edits) whenever the user asks to:

1. **Build, scaffold, design, redesign, extend, deploy, or debug** any **website, landing page, 2.5D parallax scrollytelling site, Live2D-style interactive web avatar, portfolio, web app, dashboard, admin portal, SaaS, REST/GraphQL/gRPC API, backend/database service, live service, or full-stack application**.
2. **Audit, test, optimize web quality (CWV, Lighthouse, WCAG 2.2 accessibility, SEO, security best practices), capture live browser evidence/recordings, or upgrade an existing website URL** (for example: `"use webcraft on https://..."`, `"@webcraft-agent https://..."`, `"check, test, record evidence, and improve this website"`).
3. Explicitly invokes `@webcraft-agent`, `[webcraft-agent]`, or `use webcraft`.

### When to Stay Out of the Way

Do **NOT** summon `webcraft-agent` when:
- The user explicitly opts out (`"skip webcraft"`, `"no webcraft"`, `"without webcraft"`).
- The request is a greeting, pure factual Q&A (`"what is..."`, `"how does..."`), a one-off shell command, a standalone ML/data notebook, or a trivial single-line typo edit.

## Mandatory Execution Contract

When `webcraft-agent` is summoned, the active workflow MUST:

1. **Route via `skill-router` (`skills/skill-router/SKILL.md`)** using `[skill-router]` audit prefixes across **Tier 1** (the 28 bundled core skills) and **Tier 2** (local domain specialists such as `web-perf`, `modern-web-guidance`, `cloudflare`, `figma`, `browser`).
2. **Follow Dynamic Engineering Depth & Specialist Pairing**:
   - **Agent workspace design**. When the requested deliverable is an ICM workspace, context map, or repeatable file-based workflow, load `icm-architect`. Propose a migration map and wait for approval before reorganizing an existing workspace.
   - **Quick Website / Landing Page**: `Alpha` (`scope` -> `architect` if undecided -> `develop` -> `web-quality-audit` -> `check verify`).
   - **Interactive 2.5D Parallax / Live2D Web Visuals**: `Alpha` / `Beta` (`scope` -> `nano-banana-parallax` or `nano-banana-live2d` using Antigravity's built-in `image-generator` subagent by default with zero API key, or `EVOLINK_API_KEY` if set -> `web-quality-audit` -> `check verify`, with `remove-ai-watermarks` on generated image layers).
   - **Dashboard / SaaS / Full-Stack / Backend / Live Service / Existing URL Upgrade**: `Beta / GA` (`audit` + `scope` -> `architect` + `senior-backend-dev` for APIs/schemas/ADRs -> `develop` -> `web-quality-audit` / `core-web-vitals` / `performance` / `accessibility` / `seo` / `best-practices` -> `check verify` -> `test` -> `check review` -> `document` -> `sync`).
   - **Bug / Failing Test**: `debug` (+ `senior-backend-dev` or `performance`/`core-web-vitals`/`accessibility` when relevant) -> `test` -> `check verify`.
   - **Live URL Evidence**: Use the `browser` subagent and/or `web-perf` alongside `web-quality-audit` to inspect, interact, record console/network diagnostics, and capture screenshot evidence before and after changes.
3. **Enforce Mandatory Quality Gates at Every Depth**:
   - **Human Copy Gate (`stop-slop` -> `no-ai-slop`)**: Audit and tighten all human-facing UI copy, headings, microcopy, error messages, empty states, and documentation. Never touch source code identifiers or syntax.
   - **AI Provenance Gate (`remove-ai-watermarks`)**: Run `probe.py` and `remove-ai-watermarks identify` + stripping commands on any generated or user-owned AI images, icons, audio, video, or text assets. Never strip third-party stock/marketplace watermarks, and respect macOS CPU vs CUDA limits.
   - **Screen-first gate for new or redesigned flows**: For new or redesigned visual flows, use the screen-first gate before behavior wiring: reconcile the independent approved flow inventory, render and navigate every affected screen and state with fixtures, and review them together. Then wire real behavior and review fresh captures from the exact final build. Nonvisual work and small fixes without flow changes keep their existing scope.
   - **Project Brand Gate (`design-continuity`)**: Before any user-facing design work, verify the approved brand for the target project. Before handoff, check the exact rendered candidate, including affected states and sizes. An unapproved reference, drift, or missing rendered evidence blocks a branded result.

For behavior changes, use the [acceptance slice](../skills/design-continuity/acceptance.md) at scope and check/review. Do not infer a production result from a passing local receipt.

## Motion and video

For cinematic video, hero loops, motion design, Higgsfield, encoding or motion QA, follow the motion branch in skill-router. Load motion-director for shot planning and preserve design-continuity on user-facing pages. Require explicit budget approval before remote generation.
