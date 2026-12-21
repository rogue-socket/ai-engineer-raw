---
type: kg-entity
kg_id: petrov-run-both-arms
entity_kind: step
aliases: ["Run skill comparison arms"]
tags: ["kg/step", "topic/agent-skills"]
---
# Run skill comparison arms

Run the matched cases with and without the skill for each target configuration.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-f7835465a98a|Your SKILL.md Is 70% Stuff the Model Already Knows]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-4a9be90b315b|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-itemize|Itemize skill instructions]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-a75553774446|Your SKILL.md Is 70% Stuff the Model Already Knows]]
