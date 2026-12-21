---
type: kg-entity
kg_id: gradient-bandit
entity_kind: method
aliases: ["Gradient bandit"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/bandits"]
---
# Gradient bandit

Learn relative action preferences using stochastic ascent on expected reward and a softmax policy.

## Outgoing

- **has value** πₜ(a)=exp Hₜ(a)/Σ_b exp Hₜ(b); Hₜ₊₁(a)=Hₜ(a)+α(Rₜ−R̄ₜ)(1{a=Aₜ}−πₜ(a)) · definition · equations = 2.11–2.12 · scope = Increase preference for a sampled arm when reward exceeds the baseline, and redistribute through softmax; R̄ₜ is prior reward average, initialized to R₁. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-2c250219fa31|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-average-reward-baseline|Gradient bandit reward baseline]] · definition · property = An action-independent baseline leaves the expected gradient unchanged. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-26d5985d6f92|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit-derivation|Gradient bandit derivation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-43b606b3dab9|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · mechanism = Softmax of preferences, not regression to each arm's reward mean. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-0fc767e0295e|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **uses** this entity · description · connection = The bandit method develops analogous gradient steps before the MDP treatment. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-a8e79c33f96b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
