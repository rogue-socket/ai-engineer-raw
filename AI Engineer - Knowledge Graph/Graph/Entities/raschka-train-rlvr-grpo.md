---
type: kg-entity
kg_id: raschka-train-rlvr-grpo
entity_kind: implementation
aliases: ["train_rlvr_grpo"]
tags: ["kg/implementation", "topic/reinforcement-learning"]
---
# train_rlvr_grpo

Run the optimization loop, record metrics and save checkpoints.

## Outgoing

- **has value** Initialize AdamW model optimizer, iterate examples, zero gradients, call compute_grpo_loss, backpropagate loss_tensor, clip large gradients, optimizer.step, compute average reward and response lengths, append CSV, print metrics and checkpoint on schedule or early interrupt. Demo uses seed 0, 50 steps, four rollouts, max_new_tokens=512, T=.8, p=.9, LR=1e−5, checkpoints each five steps (~1.5 GB each). With four rollouts, average reward 0.25 indicates one correct boxed response. Loss magnitude alone is a poor success metric. · description · listings = 6.16–6.17 · figure = 6.20 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-c6ac4ef35ba1|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-compute-grpo-loss|compute_grpo_loss (chapter 6)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-4db0dde075bd|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-update-step|Apply gradient model update]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-9c925cfc4845|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-6-16|Listing 6.16 — Implementing the RLVR training loop]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-aec41615879f|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
