---
name: langgraph-docs
description: Research LangGraph, LangChain, and Deep Agents behavior from current official documentation with minimal context.
---

# langgraph-docs

## Overview

Use this skill to answer documentation-heavy questions about LangGraph, LangChain, and Deep Agents from official sources only.

## Instructions

1. Open `../../docs/official-sources.yaml` first.
2. Open `../../docs/topic-map.yaml` and map the request to one or more topics before retrieving sources.
3. Break the user request into the smallest set of official research units needed to answer it.
4. If the request includes multiple independent questions, explicit comparisons, or multi-agent design choices, create separate research units for each question or aspect.
5. For topic-driven questions such as `hitl`, `memory`, `skills`, `streaming`, `tools`, `middleware`, `multi-agent`, `handoffs`, `router`, `subagents`, or `examples`, use the mapped source ids before broad discovery.
6. For multi-agent requests, always check the official multi-agent and subagent sources before answering.
7. If the host supports delegation, run research units in subagents so the main context only receives compact summaries.
8. Bias toward a single research unit for a single topic. Parallelize only for clearly independent aspects or explicit comparisons.
9. Use the pinned URLs in `../../docs/official-sources.yaml` first. If more discovery is needed, use `https://docs.langchain.com/llms.txt` as a table-of-contents fallback.
10. Re-check any version-sensitive recommendation against:
   - `langgraph-v1`
   - `langchain-v1`
   - `releases-changelog`
11. Return a short research brief with:
   - the answer
   - source ids and URLs
   - any version-sensitive caveats
   - the smallest set of facts the caller needs next
12. When the request had multiple questions or aspects, return the answer grouped by question or aspect and then add a final synthesis.
13. If the user asks for usage examples, include at least one official example page or code-oriented doc page in the sources.
14. If the user asks about LangChain multi-agent, explicitly check whether the question is about `handoffs`, `skills`, `router`, `subagents`, or `custom workflow` and retrieve that page directly instead of relying only on the overview page.

## Rules

- Do not answer from memory when the official docs can answer it.
- Do not cite blog posts or third-party tutorials unless the user explicitly asks for them.
- Keep retrieval narrow. Read only the pages needed for the current question.
- For multi-agent or multiple-question requests, do not collapse everything into one vague summary. Preserve per-topic findings and citations.
- Prefer topic-based retrieval over raw keyword matching.
