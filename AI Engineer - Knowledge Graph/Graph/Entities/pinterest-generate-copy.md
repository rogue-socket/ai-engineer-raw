---
type: kg-entity
kg_id: pinterest-generate-copy
entity_kind: step
aliases: ["Generate notification copy"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Generate notification copy

Generate text conditioned on the frozen labels.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-list|Pinterest generated journey list]] · proposal · invariant = Copy generation cannot alter the finalized names. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-4a84b6b2754c|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-finalize-journeys|Finalize journey names]] **precedes** this entity · proposal · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-copy-workflow|Pinterest journey-first copy generation]] · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-44efbc11a70e|From Activity to Intent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-copy-workflow|Pinterest journey-first copy generation]] **has step** this entity · proposal · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-2add42b00a4b|From Activity to Intent]]
