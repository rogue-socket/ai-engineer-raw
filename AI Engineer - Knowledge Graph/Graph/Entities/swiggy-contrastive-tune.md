---
type: kg-entity
kg_id: swiggy-contrastive-tune
entity_kind: step
aliases: ["Fine-tune against positive dishes and negatives"]
tags: ["kg/step", "topic/post-training"]
---
# Fine-tune against positive dishes and negatives

Bring query and correct dish embeddings together and separate in-batch negatives.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/contrastive-embedding-learning|Contrastive embedding training]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-b51f80f77883|How Swiggy Uses SLMs to Improve Search]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curated-query-pairs|Swiggy curated query–dish pairs]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-8a95242ae594|How Swiggy Uses SLMs to Improve Search]]
- **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] · reported · criterion = Combining stages gives stronger MAP. Stage 2 alone can place more relevant results first. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-a251c8b2a8db|How Swiggy Uses SLMs to Improve Search]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-aa3c665efeef|How Swiggy Uses SLMs to Improve Search]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-d423557efa8d|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-f76c13d5fa01|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-460460a7aeaa|How Swiggy Uses SLMs to Improve Search]]
