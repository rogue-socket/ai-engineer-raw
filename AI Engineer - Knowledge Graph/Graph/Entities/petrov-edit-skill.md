---
type: kg-entity
kg_id: petrov-edit-skill
entity_kind: step
aliases: ["Revise or trim skill content"]
tags: ["kg/step", "topic/agent-skills"]
---
# Revise or trim skill content

Address harmful, redundant or insufficient instructions according to results.

## Outgoing

- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · recommendation · requirement = Check task outcomes still hold before accepting pruning. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-63a07caa1b57|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-confirm|Confirm skill behavior after edits]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-70c36555ce24|Your SKILL.md Is 70% Stuff the Model Already Knows]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-a707aaaeb47d|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] **branches to** this entity · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · condition = Diagnostics identify instructions to fix or material worth testing for removal. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-d033df7913fc|Your SKILL.md Is 70% Stuff the Model Already Knows]]
