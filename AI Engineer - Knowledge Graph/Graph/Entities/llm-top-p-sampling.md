---
type: kg-entity
kg_id: llm-top-p-sampling
entity_kind: method
aliases: ["Top-p (nucleus) sampling"]
tags: ["kg/method", "topic/inference-time-scaling"]
---
# Top-p (nucleus) sampling

Select the smallest high-probability token set with cumulative mass at least p and sample within that set.

## Outgoing

- **has value** Sort probabilities descending; compute cumulative mass; select the smallest prefix reaching the probability threshold (include the crossing token); zero the remainder, restore original vocabulary index order and renormalize. In the ten-token toy example with p=.8 the second cumulative mass is .7290 and third .8119, so keep three token IDs 4,8,9. · description · listings = 4.9–4.14 · figures = 4.12–4.15 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-c6d74b5deb80|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-sample-response|sample_response]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-7f56136445e0|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-inference-scaling-experiment|MATH-500 inference-time scaling comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-ae94c6a7ddb9|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-top-p-filter|top_p_filter]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-a951fb340eab|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
