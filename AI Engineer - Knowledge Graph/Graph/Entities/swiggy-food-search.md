---
type: kg-entity
kg_id: swiggy-food-search
entity_kind: implementation
aliases: ["Swiggy food search"]
tags: ["kg/implementation", "topic/search-recommendations"]
---
# Swiggy food search

Hybrid search preserves literal matching and uses fine-tuned embedding models for semantic requests.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-serving-latency-budget|Swiggy food search latency budget]] · requirement · hardware = Existing CPU servers. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-2107ba358e52|How Swiggy Uses SLMs to Improve Search]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/lexical-food-search|Literal food-name search]] · reported · scope = Retained for exact dish terms. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-c430c2ce2c4b|How Swiggy Uses SLMs to Improve Search]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/semantic-search|Semantic search]] · reported · scope = Compositional dietary and intent queries with little token overlap. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-907afa29c217|How Swiggy Uses SLMs to Improve Search]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-embedding-model|Swiggy fine-tuned food embedding model]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-cd33acbf9fed|How Swiggy Uses SLMs to Improve Search]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-post-gym-comparison|Swiggy post-gym query comparison]] **observed in** this entity · illustration · before = Generic meals. · after = Weight-loss smoothie, fig shake and whey protein. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-2ea155ccea56|How Swiggy Uses SLMs to Improve Search]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy|Swiggy]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-1122a73f15c0|How Swiggy Uses SLMs to Improve Search]]
