---
type: kg-entity
kg_id: swiggy-serving-latency-budget
entity_kind: rule
aliases: ["Swiggy food search latency budget"]
tags: ["kg/rule", "topic/model-serving"]
---
# Swiggy food search latency budget

Keep retrieval within the stated 100 ms CPU-service constraint.

## Outgoing

- **has value** 100 milliseconds · reported · metric = per-query serving budget · execution = CPU · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-d6809a4ce642|How Swiggy Uses SLMs to Improve Search]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-search|Swiggy food search]] **has constraint** this entity · requirement · hardware = Existing CPU servers. · [[AI Engineer - Knowledge Graph/Graph/Sources/sen-swiggy-slm-search#^a-2107ba358e52|How Swiggy Uses SLMs to Improve Search]]
