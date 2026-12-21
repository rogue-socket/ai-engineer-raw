---
type: kg-entity
kg_id: raschka-grpo-no-kl-checkpoint
entity_kind: model
aliases: ["Qwen3 0.6B GRPO no-KL checkpoint"]
tags: ["kg/model", "topic/reasoning-models", "topic/reinforcement-learning"]
---
# Qwen3 0.6B GRPO no-KL checkpoint

Checkpoint trained from Qwen3 base via Raschka’s simplified group-relative policy-gradient method.

## Outgoing

- **has value** Load state_dict or fetch a companion checkpoint with download_qwen3_grpo_checkpoints(grpo_type='no_kl', step='00050'). The downloaded example uses 8 rollouts. Evaluate using evaluate_math500.py --dataset_size 500 --which_model base --checkpoint_path qwen3-0.6B-rlvr-grpo-step00050.pth. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-743675dbac0c|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-no-kl-experiment|Qwen3 0.6B simplified GRPO training experiment]] **evaluates** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-c3344275800d|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
