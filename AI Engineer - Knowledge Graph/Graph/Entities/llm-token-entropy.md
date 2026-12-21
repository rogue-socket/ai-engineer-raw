---
type: kg-entity
kg_id: llm-token-entropy
entity_kind: metric
aliases: ["Token distribution entropy"]
tags: ["kg/metric", "topic/reasoning-models"]
---
# Token distribution entropy

Entropy of the model’s next-token probability distribution.

## Outgoing

- **has value** H(p)=−Σᵢ pᵢ log pᵢ; 0≤H≤log V. · description · listing = 7.4 · figure = 7.8 · example = Toy distribution over seven tokens with max probability .4912 has entropy ~1.37. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-e4bc3b84adf0|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
