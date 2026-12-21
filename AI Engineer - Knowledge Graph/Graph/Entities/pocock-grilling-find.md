---
type: kg-entity
kg_id: pocock-grilling-find
entity_kind: step
aliases: ["Look up discoverable facts"]
tags: ["kg/step", "topic/software-design"]
---
# Look up discoverable facts

Use a fresh-context worker to learn facts the user need not supply.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/explorer-subagent|Explorer subagent]] · description · scope = Use a fresh context to look up facts the user need not supply. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-453aaf9af711|Skills for Real Engineers: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-ask|Ask numbered decision round]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-6f6a1022995e|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-ed2b928e7c29|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-f876c7d4ab7c|Skills for Real Engineers: A Bottom-Up Analysis]]
