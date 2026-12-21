---
type: kg-entity
kg_id: swiggy-denoise-order-history
entity_kind: step
aliases: ["Adapt model from order history"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Adapt model from order history

Make documents from query-to-order events and train reconstruction from noisy text.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/tsdae|Transformer-based sequential denoising autoencoder]] · reported · supervision = Derived from order events with no hand labeling. · noise = Delete or swap words before reconstruction. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-2b421eb4dc8b|How Swiggy Uses SLMs to Improve Search]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-order-history-docs|Swiggy query-to-order documents]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-ae07ae2363cb|How Swiggy Uses SLMs to Improve Search]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-relative-dish-similarity|Swiggy dish similarity gap example]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-6af06378db48|How Swiggy Uses SLMs to Improve Search]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-f76c13d5fa01|How Swiggy Uses SLMs to Improve Search]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-contrastive-tune|Fine-tune against positive dishes and negatives]] **depends on** this entity · reported · criterion = Combining stages gives stronger MAP. Stage 2 alone can place more relevant results first. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-a251c8b2a8db|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy two-stage food embedding training]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-c35f5faabd59|How Swiggy Uses SLMs to Improve Search]]
