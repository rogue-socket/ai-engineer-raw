---
type: kg-entity
kg_id: rl-policy-gradient-theorem
entity_kind: rule
aliases: ["Policy gradient theorem"]
tags: ["kg/rule", "topic/reinforcement-learning", "topic/rl-policy-optimization"]
---
# Policy gradient theorem

Expresses the performance gradient using state visitation, action values and policy derivatives, avoiding explicit differentiation of visitation frequencies.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient-proof|Continuing policy gradient proof]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-71b8e8623813|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-episodic-policy-gradient-proof|Episodic policy gradient proof]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-14f3b04079a9|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** Marbach and Tsitsiklis 1998 and 2001; Sutton et al. 2000 · reported · scope = Independent early derivations; similar expressions and follow-on proofs are cited. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-9c4f0f8f50e1|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** ∇J(θ) ∝ Σ_s μ(s)Σₐ q_π(s,a)∇π(a∣s,θ) · definition · equation = 13.5 · scope = Episodic theorem. The factor is average episode length when μ is normalized; the continuing average-reward expression has unit factor. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-fc8564b58480|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- **has value** ∇J(θ) ∝ Σ_s μ(s)Σₐ[q_π(s,a)−b(s)]∇π(a∣s,θ) · definition · equation = 13.10 · reason = Σₐb(s)∇π(a∣s,θ)=b(s)∇1=0. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-06b7744fca05|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-18701ce3b0f2|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
