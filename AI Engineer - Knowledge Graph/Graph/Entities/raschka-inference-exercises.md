---
type: kg-entity
kg_id: raschka-inference-exercises
entity_kind: task
aliases: ["Inference-time scaling exercises"]
tags: ["kg/task", "topic/reasoning-models", "topic/inference-time-scaling", "topic/model-serving"]
---
# Inference-time scaling exercises

Evaluate CoT, sampling and voting on MATH-500, including ties and early stopping.

## Outgoing

- **has value** Implement CoT through a prompt suffix; use a pluggable sampled generator with temperature and p, then replace generation with self_consistency_vote. Resolve ties with the first item in majority_winners and recover a matching full response. In early stopping, exit as soon as a count >num_samples/2, which guarantees the same unique winner no matter how unsampled answers turn out. · description · solutions = 4.1–4.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-f39d3d3e8c72|Raschka · Exercise solutions (PDF 339–360)]]
- **has value** Test CoT on MATH-500, add sampling at T=p=.9, test voting with three samples, break ties by first sample appearance, and stop at an absolute majority of the intended sample count. · description · exercises = 4.1–4.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch04#^a-c3abde0db9c0|Raschka · Improving reasoning with inference-time scaling (PDF 119–160)]]
