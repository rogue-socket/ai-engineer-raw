---
type: concept
status: active
aliases:
  - agent evaluation
  - observability
  - agent metrics
---
# Agent Evaluation and Observability

## Definition

The measurement of agent quality, cost, behavior, evidence, and operational outcomes so that the system can be improved deliberately.

## Design principles

- Measure task outcomes and failure modes, not just activity or token use.
- Compare interventions experimentally, including with/without context or skills.
- Preserve evidence and telemetry so reviewers can distinguish real work from plausible narration.
- Use metrics to identify the next bottleneck in the operating loop.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]
- [[Verification and Guardrails]]
- [[Context, Skills, and Prompting]]
- [[Multi-Agent Reliability]]
- [[Agentic Software Factory]]

## Evidence

- [[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Intel]] evaluates skill value through controlled comparisons.
- [[AI Engineer - Structured/225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo|Duolingo]] tracks coverage, CI failures, review outcomes, and recurring agent failures.
- [[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Standard Agents]] exposes thread-level request and token/cache inspection.
- [[AI Engineer - Structured/Thinner Agents on a Smarter Substrate The Ontology-based Semantic Layer — Emil Eifrem, Neo4j|Neo4j]] treats runtime execution traces as shared learning signals across agents.

- [[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Warp]] combines online scoring, execution traces, and curated task replay to compare quality, speed, and cost.
