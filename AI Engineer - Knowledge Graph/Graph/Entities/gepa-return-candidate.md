---
type: kg-entity
kg_id: gepa-return-candidate
entity_kind: step
aliases: ["GEPA final candidate selection"]
tags: ["kg/step", "topic/prompt-optimization"]
---
# GEPA final candidate selection

Return the retained candidate with the highest average score on the Pareto set.

## Outgoing

- **selects** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · criterion = The returned candidate system has the highest average score on the Pareto set. · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-0649377abe93|Beating RL With Reflection]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Evaluation budget exhausted · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-4e1f07ddc272|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-0b057e566b17|Beating RL With Reflection]]
