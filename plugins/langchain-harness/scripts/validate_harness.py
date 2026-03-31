#!/usr/bin/env python3
"""Validate plugin structure and a few high-signal harness expectations."""

from __future__ import annotations

import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
PLUGIN_ROOT = ROOT / "plugins" / "langchain-harness"
MARKETPLACE_PATH = ROOT / ".agents" / "plugins" / "marketplace.json"
PLUGIN_JSON_PATH = PLUGIN_ROOT / ".codex-plugin" / "plugin.json"


def load_json(path: Path) -> dict:
    with path.open() as handle:
        return json.load(handle)


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def validate_json_links() -> None:
    marketplace = load_json(MARKETPLACE_PATH)
    plugin_json = load_json(PLUGIN_JSON_PATH)

    assert_true(marketplace["plugins"][0]["name"] == plugin_json["name"], "Marketplace and plugin names differ.")
    assert_true(
        marketplace["plugins"][0]["source"]["path"] == "./plugins/langchain-harness",
        "Marketplace source path is unexpected.",
    )
    assert_true(plugin_json["skills"] == "./skills/", "Plugin skills path is unexpected.")
    assert_true("mcpServers" not in plugin_json, "Plugin should use the langgraph-docs skill rather than declare MCP servers.")


def validate_required_files() -> None:
    required_files = [
        ROOT / "README.md",
        PLUGIN_ROOT / "AGENTS.md",
        PLUGIN_ROOT / "assets" / "langgraph-harness.svg",
        PLUGIN_ROOT / "docs" / "official-sources.yaml",
        PLUGIN_ROOT / "docs" / "topic-map.yaml",
        PLUGIN_ROOT / "docs" / "pattern-rules.yaml",
        PLUGIN_ROOT / "docs" / "templates" / "research-brief.md",
        PLUGIN_ROOT / "docs" / "templates" / "implementation-brief.md",
        PLUGIN_ROOT / "docs" / "templates" / "review-findings.md",
        PLUGIN_ROOT / "skills" / "langgraph-docs" / "SKILL.md",
        PLUGIN_ROOT / "skills" / "langgraph-scaffold" / "SKILL.md",
        PLUGIN_ROOT / "skills" / "langgraph-review" / "SKILL.md",
        PLUGIN_ROOT / "skills" / "langgraph-refresh" / "SKILL.md",
    ]
    for path in required_files:
        assert_true(path.exists(), f"Missing required file: {path}")
        assert_true(path.read_text().strip() != "", f"Required file is empty: {path}")


def validate_smoke_tokens() -> None:
    scaffold = (PLUGIN_ROOT / "skills" / "langgraph-scaffold" / "SKILL.md").read_text()
    review = (PLUGIN_ROOT / "skills" / "langgraph-review" / "SKILL.md").read_text()
    docs = (PLUGIN_ROOT / "skills" / "langgraph-docs" / "SKILL.md").read_text()
    rules = (PLUGIN_ROOT / "docs" / "pattern-rules.yaml").read_text()
    topics = (PLUGIN_ROOT / "docs" / "topic-map.yaml").read_text()

    for token in ("create_agent", "StateGraph", "create_deep_agent"):
        assert_true(token in scaffold, f"Scaffold skill is missing token: {token}")

    for token in ("create_react_agent", "Command(update=...)", "manual", "checkpoint"):
        assert_true(token in review or token in rules, f"Review rules are missing token: {token}")

    for token in ("https://docs.langchain.com/llms.txt", "subagent", "official-sources.yaml", "multiple independent questions", "multi-agent"):
        assert_true(token in docs, f"Docs skill is missing token: {token}")

    sources = (PLUGIN_ROOT / "docs" / "official-sources.yaml").read_text()
    for token in (
        "langchain-multi-agent",
        "langchain-subagents",
        "deepagents-deep-research",
        "langchain-multi-agent-handoffs",
        "langchain-multi-agent-skills",
        "langchain-multi-agent-router",
        "langchain-multi-agent-custom-workflow",
        "langchain-subagents-tutorial",
        "langchain-router-tutorial",
        "langchain-skills-tutorial",
        "langgraph-persistence",
        "langgraph-streaming",
        "langchain-tools",
        "langchain-middleware-overview",
        "langchain-middleware-built-in",
        "langchain-middleware-integrations",
        "deepagents-skills",
    ):
        assert_true(token in sources, f"Official sources are missing token: {token}")

    for token in ("hitl", "memory", "skills", "streaming", "tools", "middleware", "examples", "handoffs", "router", "subagents", "multi-agent-skills"):
        assert_true(token in topics, f"Topic map is missing token: {token}")


def main() -> int:
    validate_json_links()
    validate_required_files()
    validate_smoke_tokens()
    print("Harness validation passed.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
