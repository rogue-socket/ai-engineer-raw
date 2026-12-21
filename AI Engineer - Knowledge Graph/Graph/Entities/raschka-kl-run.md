---
type: kg-entity
kg_id: raschka-kl-run
entity_kind: experiment
aliases: ["Raschka’s KL-surrogate training run"]
tags: ["kg/experiment", "topic/post-training"]
---
# Raschka’s KL-surrogate training run

Illustrates failure modes of an unnormalized sampled KL surrogate.

## Outgoing

- **has value** Illustrated run improves from ~15% to ~40% around 50 steps, then loss explodes and rewards collapse. Responses lengthen to the cap and may become random or nonsensical. The surrogate’s unnormalized magnitude grows with length, and after equal-zero rewards only the KL-gradient contribution persists. Lower β, normalize by token count, apply importance correction, or omit KL in relevant math settings. · reported · figure = 7.16 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-62bf1a0fdc24|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-kl-surrogate|Sampled sequence-level KL surrogate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-d23c97e10359|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
