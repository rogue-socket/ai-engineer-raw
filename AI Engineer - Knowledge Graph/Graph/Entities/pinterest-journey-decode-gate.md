---
type: kg-entity
kg_id: pinterest-journey-decode-gate
entity_kind: rule
aliases: ["Pinterest journey decode gate"]
tags: ["kg/rule", "topic/verification", "topic/search-recommendations", "topic/model-serving"]
---
# Pinterest journey decode gate

Retry failed decoding, accept valid empty output, and store only a validated list.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **enforces** this entity · description · valid empty list = True · persist partial = False · on failed decode = retry · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-c576a01d74e3|From Activity to Intent]]
