---
type: kg-entity
kg_id: petrov-itemize
entity_kind: step
aliases: ["Itemize skill instructions"]
tags: ["kg/step", "topic/agent-skills"]
---
# Itemize skill instructions

Generate testable question–answer items covering general propositions and exact contracts.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-run-both-arms|Run skill comparison arms]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-a75553774446|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] · description · scope = Itemized general and exact questions define what gets classified after the arms complete. · inspiration = FActScore-style itemization. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-0d5ac14ac6ef|Your SKILL.md Is 70% Stuff the Model Already Knows]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-e466245497e5|Your SKILL.md Is 70% Stuff the Model Already Knows]]
