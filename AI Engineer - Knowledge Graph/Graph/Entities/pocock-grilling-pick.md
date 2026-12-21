---
type: kg-entity
kg_id: pocock-grilling-pick
entity_kind: step
aliases: ["Identify ready decision questions"]
tags: ["kg/step", "topic/software-design"]
---
# Identify ready decision questions

Determine which decisions can be asked without guessing prerequisites.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-sharp-decision-tree|Pocock design decision dependency tree]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b0aa77676029|Skills for Real Engineers: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-find|Look up discoverable facts]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-ed2b928e7c29|Skills for Real Engineers: A Bottom-Up Analysis]]
- **selects** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-decision-frontier|Pocock decision frontier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-eb21bb648c83|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-record|Resolve decisions and advance the frontier]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · condition = Further open decisions become eligible. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b7554e180d2b|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b138c181b431|Skills for Real Engineers: A Bottom-Up Analysis]]
