---
type: kg-entity
kg_id: pinterest-journey-copy-workflow
entity_kind: process
aliases: ["Pinterest journey-first copy generation"]
tags: ["kg/process", "topic/search-recommendations"]
---
# Pinterest journey-first copy generation

Finalize journey labels before using them to generate notification copy.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-finalize-journeys|Finalize journey names]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-8c3d88093f0c|From Activity to Intent]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-generate-copy|Generate notification copy]] · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-2add42b00a4b|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-generation|Pinterest generative journey inference]] **supports** this entity · proposal · other output = Journey labels at multiple granularities in one call. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-d805c6f02dcc|From Activity to Intent]]
