---
name: langgraph-scaffold
description: Choose the correct official LangGraph-family abstraction and produce an implementation brief before coding.
---

# langgraph-scaffold

## Overview

Use this skill when a request needs to be mapped to `create_agent`, `StateGraph`, or `create_deep_agent`.

## Instructions

1. Open:
   - `../../docs/pattern-rules.yaml`
   - `../../docs/official-sources.yaml`
   - `../../docs/templates/implementation-brief.md`
2. Invoke `langgraph-docs` first whenever the request depends on current APIs, includes multiple questions, or mentions multi-agent, subagents, routing, handoffs, or comparisons.
3. When the request mentions `hitl`, `memory`, `skills`, `streaming`, `tools`, `middleware`, or asks for examples, make sure the `langgraph-docs` pass covers those topic sources explicitly.
4. Classify the request before writing code:
   - choose `langchain.agents.create_agent` for standard tool-calling loops or middleware-driven agents
   - choose `StateGraph` for explicit state machines, branching, reducers, interrupts, or durable graph orchestration
   - choose `create_deep_agent` for planning, filesystem-backed context management, subagents, or long-running coding tasks
5. For multi-agent or multiple-question requests, explicitly decide whether the official pattern is:
   - a single agent with skills
   - a supervisor with tool-wrapped subagents
   - a Deep Agents harness with delegated subagents
   - a custom `StateGraph` workflow
6. Cite the source ids that justify the choice.
7. Produce an implementation brief that names:
   - the chosen abstraction
   - the required official patterns
   - the forbidden patterns to avoid
   - the runtime, state, and durability decisions that must exist

## Rules

- Never recommend `langgraph.prebuilt.create_react_agent`.
- If the request can be solved by `create_agent`, do not escalate to `StateGraph` or `create_deep_agent` without a concrete reason.
- If the request claims durable execution or approval flows, include checkpointer and `configurable.thread_id`.
- If the request asks multiple independent questions, do not choose an architecture until those questions have been researched from official docs.
