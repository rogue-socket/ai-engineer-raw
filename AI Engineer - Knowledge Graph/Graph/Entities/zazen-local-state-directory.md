---
type: kg-entity
kg_id: zazen-local-state-directory
entity_kind: artifact
aliases: ["ZazenCodes factory state directory"]
tags: ["kg/artifact", "topic/software-factories"]
---
# ZazenCodes factory state directory

Markdown and output artifacts in factory/, including backlog.md, job specs and work results.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-transient-state-policy|ZazenCodes transient factory artifact policy]] · description · purpose = Keep transient text out of application file searches and version history. · backup = Optional cloud storage. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-636bf34ab524|Build Your Own AI Software Factory with Claude Code]]
- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-local-state-durability-limit|Repository-local Markdown state durability limit]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-3210cc4a62f2|Build Your Own AI Software Factory with Claude Code]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-state-artifact|External loop state]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-9ce71ec2331a|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-dashboard|ZazenCodes factory dashboard]] **consumes** this entity · description · displays = ['active jobs', 'rework', 'needs human'] · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-3d790e74bceb|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-ddd2db46f043|Build Your Own AI Software Factory with Claude Code]]
