---
type: concept
status: active
aliases:
  - human-in-the-loop
  - specification layer
  - developer role
tags: ["kg/topic", "topic/human-judgment", "topic/software-design"]
---
# Human Role and Specification Layers

## Definition

The human-owned layer of intent, taste, domain judgment, and legible specifications that guides agent-owned implementation.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/human-readable-domain-specification|Human-readable domain specification]]. The specification node links editable behaviors to a lower-level engine.
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-upstream-judgment|Upstream factory judgment]]. Follow the decisions about intent, architecture and quality that make automation steerable.
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-sharp-decision-tree|Pocock design decision dependency tree]]. Trace unsettled design choices through prerequisites and interviews.

## Design principles

- Maintain an inspectable source of truth for product behavior and domain concepts.
- Delegate implementation primitives without handing over the definition of quality.
- Shift people from repetitive execution toward setting outcomes, constraints, and review criteria.
- Give small teams broader vertical ownership when routine implementation is delegated.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]
- [[Context, Skills, and Prompting]]
- [[Agentic Software Factory]]
- [[Verification and Guardrails]]

## Evidence

- [[AI Engineer - Structured/The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent|Shihipar]] separates agent-owned engine work from a human-readable spec layer.
- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Lauren Tan, Developer Guide]] describes engineers as gardeners and verifiers.
- [[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Cognition]] advocates vertical pods with broad ownership.

## Developer and system examples

- [[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Matt Pocock on deep modules]] treats small public interfaces as delegation boundaries. Developers choose what the module guarantees and how it fits the domain, while agents can change internals within that contract.

- [[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Pocock skill-pack architecture]] captures unresolved decisions and dependencies in artifacts that several sessions can use.
- [[AI Engineer - Structured/Pstack- How a Cursor Engineer Ships Code With AI — Eric Tech|Eric Tech’s developer walkthrough]] uses codebase investigation and competing proposals to support human judgment before implementation.
