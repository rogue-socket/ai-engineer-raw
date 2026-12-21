---
type: kg-entity
kg_id: swiggy-food-dual-training
entity_kind: process
aliases: ["Swiggy two-stage food embedding training"]
tags: ["kg/process", "topic/post-training", "topic/search-recommendations"]
---
# Swiggy two-stage food embedding training

Adapt a small embedding model to food vocabulary, then sharpen correspondence on rare curated requests.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-collect-live-misses|Collect misses from live food search]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-8ee6e6ed08da|How Swiggy Uses SLMs to Improve Search]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-460460a7aeaa|How Swiggy Uses SLMs to Improve Search]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-curate-difficult-pairs|Curate difficult query–dish pairs]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-b2c54455e0e9|How Swiggy Uses SLMs to Improve Search]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-denoise-order-history|Adapt model from order history]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-c35f5faabd59|How Swiggy Uses SLMs to Improve Search]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-embedding-model|Swiggy fine-tuned food embedding model]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-f3f9bb609c7b|How Swiggy Uses SLMs to Improve Search]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/minilm-l6-v2|all-MiniLM-L6-v2]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-ca20038362c2|How Swiggy Uses SLMs to Improve Search]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mpnet-base-v2|all-mpnet-base-v2]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-38268d2ba102|How Swiggy Uses SLMs to Improve Search]]
