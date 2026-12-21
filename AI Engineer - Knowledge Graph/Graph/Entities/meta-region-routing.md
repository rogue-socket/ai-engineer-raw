---
type: kg-entity
kg_id: meta-region-routing
entity_kind: method
aliases: ["Meta region traffic routing"]
tags: ["kg/method", "topic/infrastructure"]
---
# Meta region traffic routing

Adjust service traffic across regions according to headroom and marginal efficiency.

## Outgoing

- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-host-slo-allocation|Meta intra-host latency-aware allocation]] · description · scope = Shifting traffic changes load observed by each host controller. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-ac63b7606331|Intelligent Delivery]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **uses** this entity · reported · frequency = Several-minute cycle; targets comparable marginal efficiency. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-63641ae72af9|Intelligent Delivery]]
