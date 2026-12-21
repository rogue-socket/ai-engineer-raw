---
type: kg-entity
kg_id: rl-expected-td-update-vector
entity_kind: concept
aliases: ["Expected importance-weighted TD update vector"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Expected importance-weighted TD update vector

The expected feature-weighted TD error with the immediate behavior-to-target action ratio.

## Outgoing

- **has value** XᵀDδ̄_w = Σ_s μ(s)x(s)δ̄_w(s) = E[ρₜδₜxₜ] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-5ecd18d907a9|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** z=XᵀDδ̄_w=E_b[ρₜδₜxₜ]; J_zᵀ=E_b[ρₜ(γxₜ₊₁−xₜ)xₜᵀ] · definition · scope = Off-policy expectations for the projected Bellman-error gradient · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-589f867e1357|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** ∇E[ρₜδₜxₜ]ᵀ = E[ρₜ(γxₜ₊₁ − xₜ)xₜᵀ] · definition · condition = Episodic δₜ = Rₜ₊₁ + γwᵀxₜ₊₁ − wᵀxₜ · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-c4ef6d150d18|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] **uses** this entity · definition · distribution = μ is the distribution of visited states under the behavior policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-109707b08184|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
