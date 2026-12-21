---
type: kg-entity
kg_id: rl-feature-second-moment
entity_kind: concept
aliases: ["Feature second-moment matrix"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Feature second-moment matrix

The behavior-distribution expectation of the outer product of the feature vector with itself.

## Outgoing

- **has value** C=XᵀDX=Σₛ μ(s)x(s)x(s)ᵀ=E_b[xₜxₜᵀ] · definition · scope = Uncentered second moment under the behavior state distribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-1890ae98052c|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** XᵀDX = Σ_s μ(s)x(s)x(s)ᵀ = E[xₜxₜᵀ] · definition · distribution = Behavior-policy state visitation · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-74750d6c8a33|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] **uses** this entity · definition · operation = Inverse of the feature second-moment matrix. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-11b2462f4209|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
