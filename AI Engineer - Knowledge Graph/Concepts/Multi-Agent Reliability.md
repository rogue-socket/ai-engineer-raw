---
type: concept
status: active
aliases:
  - multi-agent systems
  - distributed agents
  - SAFE
---
# Multi-Agent Reliability

## Definition

The engineering discipline of coordinating multiple agents that share state and interact with real external systems under uncertainty.

## Design principles

- Treat agent handoffs as distributed-systems interactions, not trusted text passing.
- Preserve evidence, freshness, and provenance with observations.
- Make side effects idempotent and confirm them with read-back.
- Bound fan-out and represent failure, partial completion, staleness, and unknown outcomes explicitly.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Agent Memory and Knowledge Consolidation|Agent Memory and Knowledge Consolidation]]
- [[Agent Autonomy and Safety]]
- [[Agent Harnesses and Runtime]]
- [[Agent Evaluation and Observability]]

## Evidence

- [[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Microsoft]] defines SAFE: Source feeds, At-most-once effects, Fan-out budgets, Explicit outcomes.
- [[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Anthropic]] describes orchestrator/worker session patterns.
- [[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Codex]] describes tiered and paired sub-agent patterns.
- [[AI Engineer - Structured/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|Lance Martin]] reports 1,000 agents in the Lean formalization run: one lead and 999 helpers. The case illustrates coordination using shared Git and database state under sandboxing and monitoring.
