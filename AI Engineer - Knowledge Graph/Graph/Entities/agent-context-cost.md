---
type: kg-entity
kg_id: agent-context-cost
entity_kind: metric
aliases: ["Agent context cost"]
tags: ["kg/metric", "topic/context-engineering"]
---
# Agent context cost

Token consumption and expense of supplying context during agent execution.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-configuration-decay|Agent configuration decay]] **contributes to** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-d6bd125a23bd|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]] **modifies** this entity · description · scope = Too much always-loaded context raises spend and can obscure signal. Too little can omit required rules. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-new-software-lifecycle#^a-d5491e0a4c2e|The New Software Lifecycle]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]] **addresses** this entity · proposal · scope = Avoid expensive idle resources during delayed inference and allow discounted scheduling. · [[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-systems#^a-2d252d039b55|Build the Workshop Before the Software Factory (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-edit-skill|Revise or trim skill content]] **optimizes** this entity · recommendation · requirement = Check task outcomes still hold before accepting pruning. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-63a07caa1b57|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] **uses** this entity · definition · tradeoff = Model-discoverable metadata costs active context but reduces human effort. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-bb48af368ab9|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] **has metric** this entity · recommendation · other metrics = ['task pass rate', 'completion time'] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-64f8eb10dae4|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/uber-gateway-code-mode|Uber gateway Code Mode]] **optimizes** this entity · reported · result = Avoid loading the full catalog for fixed query, message, code search and other deterministic workflows. · [[AI Engineer - Knowledge Graph/Graph/Sources/uber-agent-skill-evaluation#^a-df8cc0884aa8|How Uber Evals 1 Million Agent Skill Invocations a Month]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-cost-tradeoff|ZazenCodes factory cost trade-off]] **uses** this entity · description · driver = Extra contexts and information passed between specialists use tokens. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-1aa6cd7f1c33|Build Your Own AI Software Factory with Claude Code]]
