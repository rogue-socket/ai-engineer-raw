---
type: kg-entity
kg_id: petrov-item-diagnose
entity_kind: step
aliases: ["Classify before-and-after outcome"]
tags: ["kg/step", "topic/agent-skills"]
---
# Classify before-and-after outcome

Check matched results with a judge against expected behavior.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-edit-skill|Revise or trim skill content]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · condition = Diagnostics identify instructions to fix or material worth testing for removal. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-d033df7913fc|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] · recommendation · scope = Prefer a distinct model family or panel and hold the tool configuration appropriate to the question. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-3e4c670d6fad|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-3197ac249a27|Your SKILL.md Is 70% Stuff the Model Already Knows]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-5d28578ff2c1|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-run-both-arms|Run skill comparison arms]] **precedes** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-f7835465a98a|Your SKILL.md Is 70% Stuff the Model Already Knows]]
