---
type: kg-entity
kg_id: pinterest-serving
entity_kind: implementation
aliases: ["Pinterest online journey serving stack"]
tags: ["kg/implementation", "topic/search-recommendations", "topic/model-serving"]
---
# Pinterest online journey serving stack

NVIDIA Dynamo routes requests to vLLM decode workers on L40S GPUs.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-decode-gate|Pinterest journey decode gate]] · description · valid empty list = True · persist partial = False · on failed decode = retry · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-c576a01d74e3|From Activity to Intent]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-privacy-policy|Pinterest journey data and output safety policy]] · description · scope = Block sensitive-trait inference, bucket ages, filter terms at both ends, exclude under-18 EEA, Swiss and UK users. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-0deca0adfddf|From Activity to Intent]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-refresh-policy|Journey refresh cadence policy]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-d6a75f828ce9|From Activity to Intent]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-production-metrics|Pinterest online journey serving measurements]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-4cfdfe706915|From Activity to Intent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/nvidia-dynamo|NVIDIA Dynamo]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-5735e1555575|From Activity to Intent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/vllm|vLLM]] · description · environment = L40S GPUs. PagedAttention, continuous batching, KV-aware routing, prefix caching, and chunked prefill reuse a stable prompt. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-21729721fc9c|From Activity to Intent]]
