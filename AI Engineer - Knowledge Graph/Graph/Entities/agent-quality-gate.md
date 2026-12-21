---
type: kg-entity
kg_id: agent-quality-gate
entity_kind: rule
aliases: ["Software quality gate"]
tags: ["kg/rule", "topic/verification"]
---
# Software quality gate

Criterion evaluated to give feedback or stop a software change from advancing.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-lint-rule|Architecture lint rule]] · definition · implementation example = ESLint · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-cb36e5d473ec|Agentic Code Quality]]
- **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/review-escalation|Review escalation]] · recommendation · condition = An automated guardrail can no longer dispose of the issue or the issue needs human judgment. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-15ffcc1e6b5a|Agentic Code Quality]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/complexity-metric|Cyclomatic complexity]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-21999a3e92be|Agentic Code Quality]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mutation-testing|Mutation testing]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-80562258f7b3|Agentic Code Quality]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-97affae40cba|Agentic Code Quality]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **enforces** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-144d33f29802|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-code-quality#^a-22a9b53b174e|Agentic Code Quality]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] **uses** this entity · recommendation · scope = Permanent invariants should be executable in tests, hooks, or permissions. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-c375c60705fc|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/brownfield-agentic-delivery|Brownfield agentic delivery]] **uses** this entity · recommendation · trigger = Repeated correction becomes checkable lint, hook, type, test, skill, or permission. Prose retains unenforceable constraints. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-brownfield-agentic-engineering#^a-d86db6f0ae2a|Brownfield Agentic Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/human-practice-codify|Codify the learned lesson]] **produces** this entity · recommendation · scope = Use tests, lint, types or permissions when behavior must hold. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-skill-decay#^a-a7d63fcdefb4|Agentic Skill Decay]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-quality-gate|Osmani scan-completeness gate]] **enforces** this entity · description · mechanism = Reject incomplete scanner output before using a successful status or severity count. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-a8a0fa33c513|Agent Skills Architecture: A Bottom-Up Analysis]]
