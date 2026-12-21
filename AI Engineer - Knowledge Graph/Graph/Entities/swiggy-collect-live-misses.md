---
type: kg-entity
kg_id: swiggy-collect-live-misses
entity_kind: step
aliases: ["Collect misses from live food search"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Collect misses from live food search

Record poorly served production queries for new labeled training pairs.

## Outgoing

- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curated-query-pairs|Swiggy curated query–dish pairs]] · reported · scope = Fresh misses are labeled and returned to training. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-796782866960|How Swiggy Uses SLMs to Improve Search]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · condition = Live misses are selected for additional human-verified pairs. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-2d32c3ee2120|How Swiggy Uses SLMs to Improve Search]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-aa3c665efeef|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-8ee6e6ed08da|How Swiggy Uses SLMs to Improve Search]]
