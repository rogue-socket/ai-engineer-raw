---
type: kg-entity
kg_id: rl-continuing-policy-gradient
entity_kind: method
aliases: ["Continuing reward-rate policy gradient"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Continuing reward-rate policy gradient

Optimizes the average reward under the steady-state policy distribution.

## Outgoing

- **has value** J(θ)=r(π)=Σ_s μ(s) Σ_a π(a∣s) Σ_{s′,r}p(s′,r∣s,a)r · definition · equation = 13.15 · condition = Policy's steady-state distribution exists and is independent of the start state. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-323ef9fa49a1|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-21f5a562b096|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · description · objective = Continuing average reward rate as in Chapter 10. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-ca1c94655e5e|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-steady-state-distribution|Stationary state distribution]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-87f99b3dffa6|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
