---
type: kg-entity
kg_id: zazen-factory-feature-loop
entity_kind: process
aliases: ["ZazenCodes feature change workflow"]
tags: ["kg/process", "topic/software-factories"]
---
# ZazenCodes feature change workflow

Specify a feature, build it, run specialist review, bound rework, and enforce risk-dependent merge authority.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-653df1ecf338|Build Your Own AI Software Factory with Claude Code]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-build|Implement the specification]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-fecce6d79f85|Build Your Own AI Software Factory with Claude Code]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|Escalate a sensitive change]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-2aa951b405f6|Build Your Own AI Software Factory with Claude Code]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-merge|Merge an approved change]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-46d030fd628c|Build Your Own AI Software Factory with Claude Code]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-48a27ac2b3f7|Build Your Own AI Software Factory with Claude Code]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-spec|Write a feature specification]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-e450d087adc1|Build Your Own AI Software Factory with Claude Code]]
- **has value** 2 review rework rounds · illustration · metric = illustrative rework cap · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-1b91ce2ddac6|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-command|ZazenCodes /factory skill]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-aff44d97bb1b|Build Your Own AI Software Factory with Claude Code]]
