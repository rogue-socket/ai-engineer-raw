---
type: kg-entity
kg_id: rl-softmax-policy-parameterization
entity_kind: implementation
aliases: ["Softmax action-preference policy"]
tags: ["kg/implementation", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Softmax action-preference policy

Normalizes exponentiated action preferences to obtain differentiable action probabilities.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · description · scope = Learned preferences can approach determinism or learn a specific stochastic mix; fixed ε soaks up probability and argmax switches can be discontinuous. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-365330680ce6|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** π(a∣s,θ)=exp h(s,a,θ) / Σ_b exp h(s,b,θ); h(s,a,θ)=θᵀx(s,a) in the linear example · definition · equations = 13.2 and 13.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-81f434882ba7|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-92da13d249dc|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-short-corridor|Short-corridor switched-actions task]] **uses** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-00dbc6921485|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
