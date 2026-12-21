---
type: kg-entity
kg_id: grpo-old-policy
entity_kind: role
aliases: ["Old rollout policy"]
tags: ["kg/role", "topic/reinforcement-learning"]
---
# Old rollout policy

Snapshot of the policy used to sample or score rollouts before updates.

## Outgoing

- **has value** Freeze the behavior snapshot while the current model changes across multiple optimization minibatches. The book describes DeepSeek-R1’s illustrative 8192-response pool in 16 minibatches. The companion implementation instead samples eight rollouts under a frozen snapshot for each of two inner updates, computes old and new logprobs, updates current weights, then refreshes snapshot. · description · scope = Textbook account of the two workflows · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-6ab98b0ccfd5|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-policy-ratio|Policy probability ratio]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-4273781e0117|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
