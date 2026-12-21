---
type: kg-entity
kg_id: grpo-advantage-spread
entity_kind: metric
aliases: ["Group advantage standard deviation"]
tags: ["kg/metric", "topic/reinforcement-learning"]
---
# Group advantage standard deviation

Spread of the group-relative signals, indicating whether mixed reward outcomes occur.

## Outgoing

- **has value** std(Aᵢ) tends toward 1 when reward variance is nonzero relative to ε; std(Aᵢ)=0 for all-identical rewards. · description · listing = 7.3 · interpretation = Inspect jointly with mean reward. All-correct groups and all-incorrect groups both give zero gradient, but mean rewards distinguish them. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-e034011a8c50|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-metric-tracking|GRPO training metric tracking]] **has metric** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-b21c7918cf45|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
