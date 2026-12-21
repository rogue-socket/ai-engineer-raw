---
type: concept
status: active
aliases:
  - scoped agents
  - composable agents
  - specialist agents
tags: ["kg/topic", "topic/orchestration", "topic/software-design"]
---
# Domain-Scoped and Composable Agents

## Definition

Agents designed around a bounded business process, explicit authority, and a composable interface, rather than a broad agent with unrestricted tools.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-specialist-agent|Domain-specialist agent]]. Use the bounded specialist concept to inspect scope, interfaces and authority.
- [[AI Engineer - Knowledge Graph/Graph/Entities/domain-agent-composition|Domain-agent composition]]. Follow how specialized agents cooperate through contracts and handoffs.
- [[AI Engineer - Knowledge Graph/Graph/Entities/ontology-semantic-layer|Ontology-based semantic layer]]. A governed shared substrate covers domain semantics and changing source mappings.

## Design principles

- Scope an agent by its process, tools, model, and allowed effects.
- Select models and evaluations for the task rather than assuming one model fits every role.
- Compose specialized agents as tools or collaborating workers with explicit contracts.
- Package agent behavior so it can be shared, tested, and hosted independently.

## Connected concepts

- [[Agent Harnesses and Runtime]]
- [[Agent Autonomy and Safety]]
- [[Multi-Agent Reliability]]

## Evidence

- [[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Standard Agents]] is the primary source for typed, scoped, portable agents.
- [[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Schroeder on domain-specific agents]] illustrates coordination across complete specialists with local context and tools.
- [[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Codex]] describes tiered and paired specialist agents.
- [[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Cognition]] shows agents assigned sustained, metric-driven jobs.
