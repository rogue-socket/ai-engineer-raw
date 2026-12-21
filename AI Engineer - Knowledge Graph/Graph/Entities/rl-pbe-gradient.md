---
type: kg-entity
kg_id: rl-pbe-gradient
entity_kind: rule
aliases: ["Projected Bellman error gradient"]
tags: ["kg/rule", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Projected Bellman error gradient

The derivative of the projected squared Bellman error for linear value approximation expressed through three expectation factors.

## Outgoing

- **has value** PBE(w)=δ̄_wᵀΠᵀDΠδ̄_w=(XᵀDδ̄_w)ᵀ(XᵀDX)⁻¹(XᵀDδ̄_w); ∇PBE(w)=2J_zᵀC⁻¹z, z=XᵀDδ̄_w, C=XᵀDX · definition · equations = 11.25–11.26 · meaning = J_z is the Jacobian of z with respect to the weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-01f0fd7d0d9b|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** ∇PBE(w) = 2 E[ρₜ(γxₜ₊₁−xₜ)xₜᵀ] E[xₜxₜᵀ]⁻¹ E[ρₜδₜxₜ] · definition · equation = 11.27 · condition = Sampled left and right factors share xₜ₊₁ and cannot naively be multiplied into an unbiased estimate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-04d2b7a1eb5d|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** ∇PBE(w) = 2 ∇[XᵀDδ̄_w]ᵀ (XᵀDX)⁻¹ (XᵀDδ̄_w) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-01a6ee0e0590|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-td-update-vector|Expected importance-weighted TD update vector]] · definition · distribution = μ is the distribution of visited states under the behavior policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-109707b08184|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-second-moment|Feature second-moment matrix]] · definition · operation = Inverse of the feature second-moment matrix. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-11b2462f4209|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **uses** this entity · description · scope = Gradient methods seek linear per-step cost in the parameter count. The book compares them with quadratic-cost least-squares methods and reports a rough doubling of compute relative to semi-gradient methods. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-7e0ee1815e33|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
