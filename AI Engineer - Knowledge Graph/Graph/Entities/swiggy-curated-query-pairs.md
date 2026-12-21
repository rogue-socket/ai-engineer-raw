---
type: kg-entity
kg_id: swiggy-curated-query-pairs
entity_kind: dataset
aliases: ["Swiggy curated query–dish pairs"]
tags: ["kg/dataset", "topic/search-recommendations"]
---
# Swiggy curated query–dish pairs

Human-verified matches for food requests rarely represented in purchase history.

## Outgoing

- **has value** 300000 pairs · reported · metric = training pairs · comparison = at least · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-031f488ab1b0|How Swiggy Uses SLMs to Improve Search]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] **produces** this entity · reported · scope = Fresh misses are labeled and returned to training. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-796782866960|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] **consumes** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-8a95242ae594|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] **produces** this entity · reported · attributes = Cuisine, ingredient and preparation style; LLM-enriched and human-verified. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-3e8bc7f1c85a|How Swiggy Uses SLMs to Improve Search]]
