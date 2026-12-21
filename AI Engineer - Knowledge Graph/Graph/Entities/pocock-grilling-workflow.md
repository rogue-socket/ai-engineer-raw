---
type: kg-entity
kg_id: pocock-grilling-workflow
entity_kind: process
aliases: ["Pocock recommendation-first interview"]
tags: ["kg/process", "topic/software-design", "topic/search-recommendations"]
---
# Pocock recommendation-first interview

Select ready questions, gather available facts, ask a prioritized round, and resolve prerequisites before continuing.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-ask|Ask numbered decision round]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-77f8535968bc|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-find|Look up discoverable facts]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-f876c7d4ab7c|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-b138c181b431|Skills for Real Engineers: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-record|Resolve decisions and advance the frontier]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-59f85a82293f|Skills for Real Engineers: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling|Pocock grilling]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-5e6d319f9f6c|Skills for Real Engineers: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-to-questionnaire|Pocock to-questionnaire]] **uses** this entity · description · scope = Adapt interview pattern toward recipient knowledge and evidence needed. Source describes behavioral reuse, without enumerating actual calls in the wrapper. · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture#^a-1b70bfa3993d|Skills for Real Engineers: A Bottom-Up Analysis]]
