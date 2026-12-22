---
name: webcraft-agent
description: Entry point for the webcraft-agent plugin. Use when the user invokes @webcraft-agent or asks Webcraft to plan, build, audit, or test a web project, create or optimize web video, test motion, map a workspace, or design handoffs between workflow stages.
---

# Webcraft for Codex

Read the [Webcraft orchestrator](../../../../agents/webcraft-agent.md), then follow its [skill-router](../../../../skills/skill-router/SKILL.md) for the user's request. Resolve both links from the installed copy of this file. Resolve the orchestrator's `skills/` references from that same plugin root, including when a workspace has a skill with the same name.

Use the tools available in the Codex session for the selected workflow. Treat the orchestrator's frontmatter as host metadata. Honor the requested scope, including requests to explain or plan before making changes.
