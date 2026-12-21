---
type: kg-entity
kg_id: pinterest-journey-production-metrics
entity_kind: result
aliases: ["Pinterest online journey serving measurements"]
tags: ["kg/result", "topic/evaluation", "topic/search-recommendations", "topic/model-serving"]
---
# Pinterest online journey serving measurements

Reported GPU footprint, request rate, and latency percentiles.

## Outgoing

- **has value** 1.2 seconds · reported · metric = median latency · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-d947e16de485|From Activity to Intent]]
- **has value** 100 GPUs · reported · metric = hardware footprint · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-962d00200083|From Activity to Intent]]
- **has value** 3 seconds · reported · metric = p95 latency · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-98eba5a0df9a|From Activity to Intent]]
- **has value** 775 requests per second · reported · metric = sustained requests · scope = Reported approximate production measurements, NVIDIA Dynamo plus vLLM on L40S. · approximate = True · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-cb050f387c2f|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-serving|Pinterest online journey serving stack]] **has outcome** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-4cfdfe706915|From Activity to Intent]]
