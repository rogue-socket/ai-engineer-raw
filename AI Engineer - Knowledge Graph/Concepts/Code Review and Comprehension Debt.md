---
type: concept
status: active
tags: ["kg/topic", "topic/code-review", "topic/verification", "topic/human-judgment"]
---
# Code Review and Comprehension Debt

## Core idea

Agent output can exceed the capacity to understand it. Comprehension debt grows when a team accepts more behavior than it can explain or maintain.

## Entities and claims

- [[AI Engineer - Knowledge Graph/Graph/Entities/comprehension-debt|Comprehension debt]] links to observed examples such as having to relearn a shipped feature and to proposed mitigations such as recording an agent's trajectory.
- [[AI Engineer - Knowledge Graph/Graph/Entities/intent-reconstruction|Reconstructing change intent]] links the work a reviewer has to do to evidence the submitter can supply, including the pull request decision log.
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] connects review depth to change scope, lifespan, and who needs to understand the result.

## Implications and trade-offs

Scale review depth with blast radius; use independent checks and evidence, retain human judgment on intent and architecture, and constrain throughput to verification capacity.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]

## Sources by category

### Developer Guide

- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI]]
- [[AI Engineer - Structured/Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil|Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil]]
- [[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani|Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani]]
- [[AI Engineer - Structured/Brownfield Agentic Engineering — Addy Osmani|Brownfield Agentic Engineering — Addy Osmani]]
- [[AI Engineer - Structured/Agentic Code Review (Developer Guide) — Addy Osmani|Agentic Code Review (Developer Guide) — Addy Osmani]]

### AI Engineering

- [[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani]]
- [[AI Engineer - Structured/Software Factories, Light and Dark — Addy Osmani|Software Factories, Light and Dark — Addy Osmani]]
- [[AI Engineer - Structured/Agentic Code Review (AI Engineering) — Addy Osmani|Agentic Code Review (AI Engineering) — Addy Osmani]]
- [[AI Engineer - Structured/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil]]
- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI]]
- [[AI Engineer - Structured/Agentic Code Quality — Addy Osmani|Agentic Code Quality — Addy Osmani]]

### Source provenance

- [[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Original combined Lauren Tan summary]] is the earlier version of the two categorized notes above. Treat all three as one talk when weighing the evidence.
