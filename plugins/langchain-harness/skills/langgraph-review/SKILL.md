---
name: langgraph-review
description: Review code and design decisions against pinned official LangGraph, LangChain, and Deep Agents patterns.
---

# langgraph-review

## Overview

Use this skill to review code, plans, or snippets for deprecated or non-official patterns.

## Instructions

1. Open:
   - `../../docs/pattern-rules.yaml`
   - `../../docs/official-sources.yaml`
   - `../../docs/templates/review-findings.md`
2. If the code or plan touches multi-agent behavior, multiple-question handling, `hitl`, `memory`, `skills`, `streaming`, `tools`, `middleware`, or uncertain current APIs, invoke `langgraph-docs` first and use the official findings as the review baseline.
3. Review for concrete violations of:
   - forbidden patterns
   - missing approved patterns
   - the wrong abstraction choice
4. Prioritize findings that would cause:
   - deprecated API usage
   - wrong durability or resume behavior
   - incorrect runtime dependency handling
   - incorrect chat state handling
   - non-official multi-agent decomposition or orchestration
5. For every finding, provide:
   - severity
   - file and line reference when available
   - violated rule id
   - approved replacement
   - source ids and URLs

## Rules

- Explicitly flag `create_react_agent`, manual message merge logic, missing checkpoint or thread handling, and `Command(update=...)` misuse when present.
- Explicitly flag unsupported or undocumented multi-agent decomposition choices when official subagent or supervisor patterns would be clearer.
- Do not produce style-only comments unless they block or obscure an official pattern.
- If there are no findings, say so plainly.
