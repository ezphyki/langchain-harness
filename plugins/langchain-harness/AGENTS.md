# LangGraph Harness Policy

This plugin keeps LangGraph, LangChain, and Deep Agents guidance aligned with current official documentation.

## Source Precedence

1. The bundled `langgraph-docs` skill
2. Pinned pages in `docs/official-sources.yaml`
3. `https://docs.langchain.com/llms.txt` only when the pinned pages do not cover the question

Do not prefer blogs, tutorials, or secondary summaries over the official sources above unless the user explicitly asks for them.

## Research Workflow

1. Use `langgraph-docs` whenever the answer depends on current LangGraph, LangChain, or Deep Agents behavior.
2. If the request includes multiple independent questions, explicit comparisons, or multi-agent architecture choices, split the research into distinct official research units.
3. Run those research units in delegated subagents when the host supports delegation.
4. Bias toward one research unit for a single topic. Parallelize only for clearly independent aspects or explicit comparisons.
5. Keep only distilled findings in the main context.
6. Re-check version-sensitive behavior against `releases/changelog` and the relevant v1 release notes before recommending an API or pattern.
7. Return source URLs or source ids with any recommendation that changes implementation direction.

## Pattern Guardrails

- Prefer `langchain.agents.create_agent` for standard tool-calling loops.
- Prefer raw `StateGraph` for explicit state, branching, reducers, interrupts, or durable orchestration.
- Prefer `create_deep_agent` for planning, filesystem-backed context management, subagents, or long-running coding work.
- Prefer official multi-agent patterns over ad hoc orchestration when the request involves specialized workers, parallel question handling, or context isolation.
- Pass runtime dependencies through `context_schema`, `Runtime`, or `ToolRuntime`, not global state.
- Use `MessagesState` or `add_messages` for chat state handling.
- Require a checkpointer and stable `configurable.thread_id` when durable execution or human-in-the-loop behavior is claimed.
- Use `interrupt()` plus `Command(resume=...)` for approval or resume flows.
- Treat anything listed in `docs/pattern-rules.yaml` as a hard review target.

## Review Behavior

- Review findings must map to either a forbidden pattern or a missing approved pattern.
- Cite specific files and lines when reviewing code.
- Prefer replacement guidance over generic criticism.
- Do not nitpick style when no official rule or documented pattern is being violated.
- For multi-agent code or plans, anchor findings to the official multi-agent and subagent docs rather than generic architectural preference.
