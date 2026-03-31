---
name: langgraph-refresh
description: Refresh pinned official sources and version-sensitive notes for the LangGraph harness.
---

# langgraph-refresh

## Overview

Use this skill to re-verify the harness against current official LangGraph, LangChain, and Deep Agents documentation.

## Instructions

1. Open `../../docs/official-sources.yaml`.
2. Use `langgraph-docs` style official retrieval behavior: pinned pages first, `llms.txt` only as a discovery fallback.
3. Re-check all entries marked `version_sensitive: true` against:
   - the current changelog
   - the relevant v1 release notes
4. Pay special attention to:
   - multi-agent pattern pages
   - subagent pages
   - deep research delegation guidance
   - hitl pages
   - memory pages
   - streaming pages
   - tools and middleware pages
   - example-oriented pages
5. Update:
   - `last_verified`
   - source titles or URLs if the official docs moved
   - notes in companion docs if a rule changed
6. Keep ids stable. Add new ids only when an official page becomes the canonical reference for a pattern this harness enforces.

## Rules

- Do not replace official sources with secondary sources.
- If a canonical page disappeared or changed materially, report that explicitly before changing downstream rules.
