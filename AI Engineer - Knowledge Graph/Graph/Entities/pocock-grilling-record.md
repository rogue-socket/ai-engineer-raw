---
type: kg-entity
kg_id: pocock-grilling-record
entity_kind: step
aliases: ["Resolve decisions and advance the frontier"]
tags: ["kg/step", "topic/software-design"]
---
# Resolve decisions and advance the frontier

Record accepted answers and revisit newly unblocked decisions.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-e44cba797b2b|Skills for Real Engineers: A Bottom-Up Analysis]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · condition = Further open decisions become eligible. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b7554e180d2b|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-ask|Ask numbered decision round]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-1f93e1e05a3a|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-59f85a82293f|Skills for Real Engineers: A Bottom-Up Analysis]]
