---
type: kg-entity
kg_id: rl-policy-gradient
entity_kind: method
aliases: ["Policy-gradient learning"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Policy-gradient learning

Adjusts policy parameters in the direction of a gradient of expected policy performance.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · scope = Direct policy parameterization can express stochastic or continuous actions, and the gradient theorem does not require differentiating visitation. Baselines can reduce variance; critic methods can trade some bias for convenient and lower-variance updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-fe3d589759fb|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** J(θ)=v_{π_θ}(s₀) in the episodic case · definition · equation = 13.4 · condition = The proof uses a fixed initial state and undiscounted episodic values. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-1e1a1a2fcaac|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** Sutton, McAllester, Singh and Mansour 2000 · reported · scope = Terminology and principal treatment; the history also notes early antecedents, natural and deterministic gradients, off-policy gradients, entropy regularization, and Thomas's (2014) discount factor observation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-1038c739b6a4|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** θₜ₊₁=θₜ+α ĝ(θₜ), with E[ĝ(θₜ)] approximating ∇J(θₜ) · definition · equation = 13.1 · notation = θ for policy parameters; w for an optional value approximator. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-231e596a628c|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-e1ea106b3713|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] · description · connection = The bandit method develops analogous gradient steps before the MDP treatment. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-a8e79c33f96b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-18701ce3b0f2|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-9275ebdfd62c|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-35c4b460d2cb|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-grpo-policy-gradient-loss|Sequence-level GRPO policy-gradient loss]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch06#^a-e3f8040c5195|Raschka · Training reasoning models with reinforcement learning (PDF 204–249)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-9fafbaedf2a8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-all-actions-policy-gradient|All-actions policy gradient]] **subtype of** this entity · definition · condition = Evaluate every available action with approximate q̂. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-7ebf6124975b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient|Continuing reward-rate policy gradient]] **uses** this entity · description · objective = Continuing average reward rate as in Chapter 10. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-ca1c94655e5e|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient-exercises|Policy gradient exercises]] **addresses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-20cc02a00fc9|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient|Sutton and Barto Chapter 13 on policy gradients]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d83ace7026dd|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
