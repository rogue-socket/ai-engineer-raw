---
type: kg-entity
kg_id: meta-intelligent-delivery
entity_kind: system
aliases: ["Meta Intelligent Delivery"]
tags: ["kg/system", "topic/model-serving"]
---
# Meta Intelligent Delivery

Predicts value of compute and allocates ads requests under capacity and latency constraints.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-fleet-constraint|Meta ads fleet and latency constraint]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-f003d93c7cae|Intelligent Delivery]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-marginal-compute-utility|Marginal request compute value]] · description · scope = Estimate varies with surface, intent, candidate quality, and system state, within milliseconds. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-23dcd00462b8|Intelligent Delivery]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-delivery-reported-ranking-gain|Meta cumulative ads ranking gain]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-c07d9f28aa43|Intelligent Delivery]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-agentic-allocation-optimization|Meta agentic delivery optimization workflow]] · reported · history = Earlier search was slow, tried few knobs, and could not incorporate engineering priors. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-8f1e546399dc|Intelligent Delivery]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-hardware-assignment|Meta workload-to-hardware assignment]] · reported · mapping = Retrieval is often memory-bound, ranking compute-bound, serving accelerator-throughput-bound. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-79ccdd4bf75b|Intelligent Delivery]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-host-slo-allocation|Meta intra-host latency-aware allocation]] · reported · enforcement = Kernel scheduler through application thread pools. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-2a5f39f95d3e|Intelligent Delivery]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-region-routing|Meta region traffic routing]] · reported · frequency = Several-minute cycle; targets comparable marginal efficiency. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-63641ae72af9|Intelligent Delivery]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-resource-core-model|Meta Resource Core Model]] · reported · baseline = Hand-written segment rules struggle with nonlinear interactions and growing signals. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-0606ca21d655|Intelligent Delivery]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery-article|Intelligent Delivery engineering article]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-882756d19e22|Intelligent Delivery]]
