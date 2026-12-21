---
type: kg-entity
kg_id: zazen-factory-build
entity_kind: step
aliases: ["Implement the specification"]
tags: ["kg/step", "topic/software-factories", "topic/software-design"]
---
# Implement the specification

Build the change within the designated checkout.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-e185e59649fd|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-fecce6d79f85|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Review requests changes and the rework cap has not been reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-f10a751e5b52|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-spec|Write a feature specification]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-445b2247003b|Build Your Own AI Software Factory with Claude Code]]
