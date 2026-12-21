---
type: kg-entity
kg_id: rl-episodic-policy-gradient-proof
entity_kind: artifact
aliases: ["Episodic policy gradient proof"]
tags: ["kg/artifact", "topic/reinforcement-learning", "topic/rl-policy-optimization", "topic/verification"]
---
# Episodic policy gradient proof

Unrolls the derivative of state value, then expresses visitation counts as a normalized state distribution.

## Outgoing

- **has value** ∇v_π(s)=Σₐ[q_π(s,a)∇π(a∣s)+π(a∣s)Σ_s′p(s′∣s,a)∇v_π(s′)] · definition · scope = Undiscounted episodic proof · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-413e74d7b88c|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · description · mechanism = Differentiate v_π as a policy-weighted q_π sum, then apply the product rule and differentiate successor values through the transition model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-badf940fc24d|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-episode-occupancy|Episodic state occupancy]] · description · mechanism = Repeated unrolling makes successor terms weighted by k-step transition probabilities. Their sum is expected occupancy, which normalizes to μ. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-6b93204a526b|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-14f3b04079a9|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
