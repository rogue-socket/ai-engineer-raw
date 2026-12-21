---
type: concept
status: active
tags: ["kg/topic", "topic/agent-skills", "topic/orchestration"]
---
# Skill Pack Architecture and Orchestration

## Core idea

Skill packs organize reusable instructions, route decisions, coordinate workers, and collect evidence. Their architecture differs in what each pack treats as the unit of work and where an instruction becomes an enforced check.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]]. Pstack composes named principles with an explicit worker, role, and playbook policy.
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]]. Osmani's catalog organizes complete workflows and links them to separate routing and behavior checks.
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]]. Pocock's planning loop advances an eligible frontier of linked decisions across sessions.
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]]. GSD's phase workflow joins dependency waves with typed state transitions.

## AI Engineering

| Pack | Organizing unit | How work moves | Where evidence comes from |
| --- | --- | --- | --- |
| Osmani’s Agent Skills | Complete skills grouped by delivery phase | Commands dispatch focused skills or reviewer personas | Structural lint, routing evals, behavioral traces, and checkable constraints |
| GSD Core | Workflow phases and file-backed state | Thin coordinators dispatch plans in dependency waves with fresh worker contexts | Phase gates, persisted state changes, and role-specific artifacts |
| Pstack | Small principles composed into skills and playbooks | A router selects a playbook and applies worker and model policy | Reproductions on the running app, checked model diagrams, and scoped review |
| Pocock’s Skills for Real Engineers | Questions, decisions, and composable skills | A flow map guides handoffs and linked tracker tickets carry dependencies across sessions | Shared design records, tracer-bullet tickets, tests, and verified triage |

- [[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Agent Skills architecture]] traces the separate evaluation tiers and the adapter maintenance cost.
- [[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|GSD Core architecture]] shows how a state transaction contract keeps workflow records consistent across sessions.
- [[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Pstack architecture]] traces how small principles become playbooks and tools that can check their output.
- [[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Pocock skill-pack architecture]] shows how human decisions become durable artifacts that agents can build from.

## Developer Guide

- For work in an unfamiliar codebase, begin by understanding the current behavior. Use design comparison when the shape of the change is unsettled, then collect runtime evidence that reflects what reviewers need to judge. See [[AI Engineer - Structured/Pstack- How a Cursor Engineer Ships Code With AI — Eric Tech|Eric Tech’s Pstack walkthrough]].

## Choosing what to borrow

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Theo Browne’s cross-runtime example]] shows why portability also depends on configuration. A shared front end can switch runtimes while a skill remains installed for only one of them. Check discovery, tool access, and permission behavior in each runtime you support.

The design trade-off is how much structure a team needs across sessions. A small set of skills can cover recurring local tasks. A workflow that spans multiple workers or days also needs shared state, ownership, and explicit gates. For repeated failures, identify whether the problem is loading the wrong instruction, losing state during a handoff, or accepting insufficient evidence. Each calls for a different fix.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
