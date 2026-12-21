---
type: kg-entity
kg_id: multi-agent-orchestration
entity_kind: process
aliases: ["Multi-agent orchestration"]
tags: ["kg/process", "topic/orchestration"]
---
# Multi-agent orchestration

Coordinate distinct agent roles, information, and artifacts toward a joint task.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-latency|Agent latency]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-2f9814be71f9|7 Agent Orchestration Patterns Backed by Research]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/per-task-cost|Cost per task]] · recommendation · include = Review and retries · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-102ed9aec4b9|7 Agent Orchestration Patterns Backed by Research]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/task-success-rate|Task success rate]] · recommendation · comparison = Single-agent baseline · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-3f6ac3aa735d|7 Agent Orchestration Patterns Backed by Research]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-lanes|Parallel lanes]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-031300bae766|7 Agent Orchestration Patterns Backed by Research]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-agent-state|Shared agent state]] · description · condition = Workers share stores or invoke external services. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-8c3caa8382ca|Your Sub-Agents Are a Distributed System]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code-projects|Claude Code Projects]] **implements** this entity · reported · status at talk = Beta · roles = Decompose, spawn workers, track results, compact and clear context. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-55c079c4e9e6|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **supports** this entity · reported · interfaces = Paired agents and independently opened chats or threads. · [[AI Engineer - Knowledge Graph/Graph/Sources/kundel-guo-codex-workflows-2026#^a-8e5597f21fa7|New Ways of Working with Codex]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dominik-kundel|Dominik Kundel]] **performs** this entity · reported · scope = Talk describes Codex workflows and product snapshot from roughly July to November 2026. · [[AI Engineer - Knowledge Graph/Graph/Sources/kundel-guo-codex-workflows-2026#^a-abe3e4296046|New Ways of Working with Codex]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/lance-martin|Lance Martin]] **performs** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/martin-agent-coordination-memory-2026#^a-c560efff1e09|1,000 Claude Agents Formalized Fermat’s Last Theorem]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/lydia-hallie|Lydia Hallie]] **performs** this entity · reported · scope = Describes Anthropic shifting from steering short runs to overseeing concurrent long sessions. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-1b4941148f3c|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/safe-agent-consistency|SAFE agent consistency framework]] **has constraint** this entity · recommendation · condition = May be unnecessary for text drafts reviewed before action or workflows without a single orchestrator. · [[AI Engineer - Knowledge Graph/Graph/Sources/konda-distributed-agents-2026#^a-d0a2dd979cc9|Your Sub-Agents Are a Distributed System]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/yk-sugi|YK Sugi]] **proposes** this entity · recommendation · choice = Consider task decomposability, evaluator quality, and coordination cost. · [[AI Engineer - Knowledge Graph/Graph/Sources/sugi-seven-orchestration-patterns-2026#^a-fe6fa1852e31|7 Agent Orchestration Patterns Backed by Research]]
