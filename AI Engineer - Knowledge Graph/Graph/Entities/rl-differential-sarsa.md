---
type: kg-entity
kg_id: rl-differential-sarsa
entity_kind: process
aliases: ["Differential semi-gradient Sarsa"]
tags: ["kg/process", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Differential semi-gradient Sarsa

Track average reward alongside a differential action-value function.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-act|Sample on-policy action and transition]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-3b18c90dca91|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-centered-error|Compute reward-centered TD error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-8269f1e95b92|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-rate|Update average reward estimate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-263d7459890b|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-weights|Update differential action-value weights]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-d62d5f8bcc92|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** δₜ=Rₜ₊₁−R̄ₜ+q̂(Sₜ₊₁,Aₜ₊₁,wₜ)−q̂(Sₜ,Aₜ,wₜ); wₜ₊₁=wₜ+αδₜ∇q̂(Sₜ,Aₜ,wₜ); R̄ₜ₊₁=R̄ₜ+βδₜ · definition · equations = 10.10–10.12 · listing = Differential semi-gradient Sarsa · state value version = Replace action values by state values in the TD error. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-ede53347179a|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-6cd49728e9e6|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · description · scope = Use centered TD error including the change in assessed value, rather than centering the immediate reward alone, to update the running reward rate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-4946bf9fdebe|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-access-control-queue|Sutton and Barto access-control queuing example]] **evaluates** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-4546c9c0055c|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-access-control-queue|Sutton and Barto access-control queuing example]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-8e1246d61b42|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
