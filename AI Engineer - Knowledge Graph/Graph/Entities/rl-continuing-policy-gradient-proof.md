---
type: kg-entity
kg_id: rl-continuing-policy-gradient-proof
entity_kind: artifact
aliases: ["Continuing policy gradient proof"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/rl-policy-optimization", "topic/verification"]
---
# Continuing policy gradient proof

Weights the differential value derivative by the stationary distribution and cancels the two successor-gradient terms.

## Outgoing

- **has value** ∇r(θ)=Σₐ[q_π(s,a)∇π(a∣s)+π(a∣s)Σ_s′p(s′∣s,a)∇v_π(s′)]−∇v_π(s) · definition · condition = q_π and v_π represent differential values as in equation 13.17. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-dd9246dbbfbb|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-steady-state-distribution|Stationary state distribution]] · description · mechanism = Stationarity equates the successor distribution with μ. Thus the weighted current and next value gradients cancel. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-26a8a94791e4|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-71b8e8623813|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
