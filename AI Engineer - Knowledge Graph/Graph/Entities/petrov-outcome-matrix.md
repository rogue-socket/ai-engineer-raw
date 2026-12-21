---
type: kg-entity
kg_id: petrov-outcome-matrix
entity_kind: artifact
aliases: ["Petrov four-outcome comparison matrix"]
tags: ["kg/artifact", "topic/agent-skills"]
---
# Petrov four-outcome comparison matrix

Cases distinguished by success or failure in the two skill exposure arms.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-already-known|Already known and unaffected]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-2450727eec6a|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-degraded|Degraded with skill]] · definition · priority = Repair or prune the harmful instruction. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-54b4d5723a4e|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-new-capability|New capability with skill]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-903e95313488|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-still-missed|Not demonstrated in either arm]] · definition · possible reason = Incomplete or unclear instructions. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-35cf1434a5f8|Your SKILL.md Is 70% Stuff the Model Already Knows]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-3197ac249a27|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-itemize|Itemize skill instructions]] **supports** this entity · description · scope = Itemized general and exact questions define what gets classified after the arms complete. · inspiration = FActScore-style itemization. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-0d5ac14ac6ef|Your SKILL.md Is 70% Stuff the Model Already Knows]]
