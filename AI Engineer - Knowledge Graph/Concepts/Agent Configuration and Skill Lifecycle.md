---
type: concept
status: active
---
# Agent Configuration and Skill Lifecycle

## Core idea

Instructions and skills change in value as models, tools, and codebases evolve. Maintain them as evaluated software.

## Implications and trade-offs

Audit instructions, test removal and ablation, monitor cost and quality, and turn repeated failures into specific changes. Uber describes distribution, evaluation, and feedback at scale.

The repository studies add two ways to keep a pack maintainable. Evaluate structure, discovery, and live behavior as separate layers. Control catalog growth through composition and explicit release promotion.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Memory and Knowledge Consolidation|Agent Memory and Knowledge Consolidation]]

## Sources by category

### Developer Guide

- [[AI Engineer - Structured/Agentic Skill Decay — Addy Osmani|Agentic Skill Decay — Addy Osmani]]
- [[AI Engineer - Structured/Audit Your Agent Files — Addy Osmani|Audit Your Agent Files — Addy Osmani]]

### AI Engineering

- [[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Agent Skills architecture]] separates structural lint, discovery tests, and live behavioral runs.
- [[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Pocock skill-pack architecture]] uses composition and an explicit promotion path to control which skills ship.
- [[AI Engineer - Structured/How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber|How Uber Evals 1 Million Agent Skill Invocations a Month — Andrew Mager, Jason Varbedain, Uday Kiran Medisetty, Uber]]
- [[AI Engineer - Structured/The New Software Lifecycle — Addy Osmani|The New Software Lifecycle — Addy Osmani]]
