---
type: kg-entity
kg_id: petrov-item-audit
entity_kind: process
aliases: ["Petrov skill item audit workflow"]
tags: ["kg/process", "topic/agent-skills"]
---
# Petrov skill item audit workflow

Turn skill text into test items, compare both arms, diagnose outcome, prune and confirm behavior.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-74cf080503ba|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-confirm|Confirm skill behavior after edits]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-bf0f4f507112|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-edit-skill|Revise or trim skill content]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-a707aaaeb47d|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-5d28578ff2c1|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-itemize|Itemize skill instructions]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-e466245497e5|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-run-both-arms|Run skill comparison arms]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-4a9be90b315b|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **has value** 25 evaluation items · reported · metric = typical number per skill · bound = approximate lower · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-def4dc1f213c|Your SKILL.md Is 70% Stuff the Model Already Knows]]
- **has value** 30 evaluation items · reported · metric = typical number per skill · bound = approximate upper · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-d7768d7a5f5b|Your SKILL.md Is 70% Stuff the Model Already Knows]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/document-context-evaluation|Document context evaluation framework]] **implements** this entity · reported · also evaluates = ['AGENTS.md', 'MCP', 'tools', 'routing descriptions'] · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-aadf6175d436|Your SKILL.md Is 70% Stuff the Model Already Knows]]
