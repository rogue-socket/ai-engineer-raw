---
type: kg-entity
kg_id: swiggy-curate-difficult-pairs
entity_kind: step
aliases: ["Curate difficult query–dish pairs"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Curate difficult query–dish pairs

Author category-based queries, enrich dish properties, and have people verify pairs.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-d423557efa8d|How Swiggy Uses SLMs to Improve Search]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curated-query-pairs|Swiggy curated query–dish pairs]] · reported · attributes = Cuisine, ingredient and preparation style; LLM-enriched and human-verified. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-3e8bc7f1c85a|How Swiggy Uses SLMs to Improve Search]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · condition = Live misses are selected for additional human-verified pairs. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-2d32c3ee2120|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-b2c54455e0e9|How Swiggy Uses SLMs to Improve Search]]
