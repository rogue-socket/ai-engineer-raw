---
type: kg-entity
kg_id: uber-gateway-code-mode
entity_kind: implementation
aliases: ["Uber gateway Code Mode"]
tags: ["kg/implementation", "topic/agent-harnesses"]
---
# Uber gateway Code Mode

Shared deterministic utilities call a governed gateway and return needed output without exposing every tool definition.

## Outgoing

- **has value** 50000 tokens · reported · metric = earlier MCP context overhead · scope = Example of 100+ installed tools in Uber's earlier setup. · bound = lower · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-c0d6c8f56ab8|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **has value** 70000 tokens · reported · metric = earlier MCP context overhead · scope = Example of 100+ installed tools in Uber's earlier setup. · bound = upper · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-299245741332|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/code-mode|Code mode for tool orchestration]] · reported · inspiration = Cloudflare Code Mode. · mechanism = Deterministic utility scripts call tools via a managed gateway and return slices of outputs. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-465b4ce42648|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · reported · result = Avoid loading the full catalog for fixed query, message, code search and other deterministic workflows. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-df8cc0884aa8|How Uber Evals 1 Million Agent Skill Invocations a Month]]
