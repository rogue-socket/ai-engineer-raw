---
type: kg-entity
kg_id: agent-configuration-decay
entity_kind: problem
aliases: ["Agent configuration decay"]
tags: ["kg/problem", "topic/context-engineering"]
---
# Agent configuration decay

Instructions lose their marginal value as the model, harness and repository evolve.

## Outgoing

- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-d6bd125a23bd|Audit Your Agent Files]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-accumulation-loop|Accumulating instructions after every error]] **contributes to** this entity · description · cycle = Failure → new rule → higher context volume → declining compliance → another rule. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-3806e094811b|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **warns about** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-audit-agent-files#^a-927a6b97c9a3|Audit Your Agent Files]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-correct|Pstack correct skill]] **addresses** this entity · description · order = ['architecture', 'types', 'actionable lint or CI', 'test', 'prose'] · input = Commit, revert and review patterns. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-a283a8522d96|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-matched-skill-selection|Risk-matched skill selection]] **addresses** this entity · recommendation · scope = Prune redundant prompts and skills as practice and models change. · [[AI Engineer - Knowledge Graph/Graph/Sources/shocks-skill-pack-comparison#^a-b2077b8f9850|Pocock vs Pstack vs Osmani: Which Skill Pack Wins?]]
