---
type: concept
status: active
tags: ["kg/topic", "topic/agent-memory", "topic/context-engineering"]
---
# Agent Memory and Knowledge Consolidation

## Core idea

Persistent memory is useful only when agents can retrieve relevant, reliable information and correct stale or wrong notes.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/memory-consolidation|Agent memory consolidation]]. Trace evaluated notes and reflection into consolidated memory.
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-trajectory-record|Agent trajectory record]]. A persistent trajectory record carries the reasons behind decisions across sessions.
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-memory-feedback|Proactive memory feedback]]. Feedback from later actions can revise memory in proactive workflows.

## Implications and trade-offs

The Fermat and memory source describes a progression from transcripts to notes to later reflection that consolidates and corrects knowledge; this is a reported experimental result, not a universal guarantee.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Ontology-Based Semantic Layers|Ontology-Based Semantic Layers]]

## Sources by category

### AI Engineering

- [[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Sydney Runkle on proactive-agent memory]] links memory quality to fewer unnecessary interruptions. Seed it from existing context, update it with feedback and outcomes, and periodically consolidate, deduplicate, and retire stale entries.

- [[AI Engineer - Structured/1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic|1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic]]
