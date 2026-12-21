---
type: concept
status: active
tags: ["kg/topic", "topic/orchestration", "topic/software-factories"]
---
# Agent Loops and Factory Operations

## Core idea

Loops repeatedly gather context, act, check outcomes, and stop or escalate; harnesses supply the environment and gates, and factories coordinate multiple loops.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] gives the reusable gather, act, and check cycle. [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based loops]] add a completion check and a turn limit.
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] connects intake and verification. [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes' implementation workflow]] shows bounded rework and a conditional handoff to a person.
- [[AI Engineer - Knowledge Graph/Graph/Entities/verification-capacity|Verification capacity]] connects work arrival, review, and release decisions across the sources.

## Implications and trade-offs

Give each loop a measurable objective, a stopping condition, a verification budget, and bounded authority. Back pressure must keep up with work intake.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]

## Sources by category

### AI Engineering

- [[AI Engineer - Structured/Proactive Agent Engineering — Sydney Runkle, LangChain|Sydney Runkle on proactive agents]] separates a trigger that starts a run from the decision to act, request review, or stay silent. Track useful interruptions and missed opportunities to see whether the loop saves attention.

- [[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|GSD Core architecture]] implements a five-phase delivery loop with explicit artifacts and dependency-aware execution waves.
- [[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani]]
- [[AI Engineer - Structured/Software Factories, Light and Dark — Addy Osmani|Software Factories, Light and Dark — Addy Osmani]]
- [[AI Engineer - Structured/The New Software Lifecycle — Addy Osmani|The New Software Lifecycle — Addy Osmani]]
- [[AI Engineer - Structured/Agentic Code Quality — Addy Osmani|Agentic Code Quality — Addy Osmani]]
- [[AI Engineer - Structured/Loop Engineering — Addy Osmani|Loop Engineering — Addy Osmani]]

### Developer Guide

- [[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani|Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani]]
- [[AI Engineer - Structured/Practical Loop Engineering — Addy Osmani|Practical Loop Engineering — Addy Osmani]]
