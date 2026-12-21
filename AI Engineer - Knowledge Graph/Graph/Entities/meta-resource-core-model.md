---
type: kg-entity
kg_id: meta-resource-core-model
entity_kind: model
aliases: ["Meta Resource Core Model"]
tags: ["kg/model", "topic/model-serving"]
---
# Meta Resource Core Model

Shared model run before candidate retrieval, supporting specialized predictions for outcome, compute and delay.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/meta-marginal-compute-utility|Marginal request compute value]] · description · specializations = ['outcome', 'compute consumption', 'latency impact'] · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-65698c6ba072|Intelligent Delivery]]
- **has value** 20000000 parameters · reported · metric = dense parameter count · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-7ccba65fd475|Intelligent Delivery]]
- **has value** 6000000000 parameters · reported · metric = sparse parameter count · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-c1641d1afc63|Intelligent Delivery]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-core-model-offline-eval|Meta Resource Core Model offline benchmark]] **evaluates** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-f769cb99a893|Intelligent Delivery]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/meta-intelligent-delivery|Meta Intelligent Delivery]] **uses** this entity · reported · baseline = Hand-written segment rules struggle with nonlinear interactions and growing signals. · [[AI Engineer - Knowledge Graph/Graph/Sources/meta-intelligent-delivery#^a-0606ca21d655|Intelligent Delivery]]
