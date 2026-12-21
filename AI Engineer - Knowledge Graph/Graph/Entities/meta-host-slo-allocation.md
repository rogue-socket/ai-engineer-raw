---
type: kg-entity
kg_id: meta-host-slo-allocation
entity_kind: method
aliases: ["Meta intra-host latency-aware allocation"]
tags: ["kg/method", "topic/model-serving"]
---
# Meta intra-host latency-aware allocation

Trim costlier low-value work as load rises while maximizing request value under a latency SLO.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-fleet-constraint|Meta ads fleet and latency constraint]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-6b04bbe638e7|Intelligent Delivery]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **uses** this entity · reported · enforcement = Kernel scheduler through application thread pools. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-2a5f39f95d3e|Intelligent Delivery]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-region-routing|Meta region traffic routing]] **modifies** this entity · description · scope = Shifting traffic changes load observed by each host controller. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-ac63b7606331|Intelligent Delivery]]
