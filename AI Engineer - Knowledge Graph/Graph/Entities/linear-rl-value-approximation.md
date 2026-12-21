---
type: kg-entity
kg_id: linear-rl-value-approximation
entity_kind: method
aliases: ["Linear value function approximation"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/value-estimation", "topic/rl-function-approximation"]
---
# Linear value function approximation

Represent the value as a linear combination of features.

## Outgoing

- **has value** v̂(s,w) = wᵀx(s) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-b97546327b9f|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** v̂(s,w)=wᵀx(s)=Σᵢwᵢxᵢ(s); ∇v̂(s,w)=x(s); wₜ₊₁=wₜ+α[Uₜ−v̂(Sₜ,wₜ)]x(Sₜ) · definition · equation = 9.8 and linear SGD · property = A linear model has a quadratic prediction loss, and any local minimum is global. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-bb0e5f7cff18|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-0c4257930596|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-d44b89d3f1cf|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-8f41f9ff9408|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rescorla-wagner-model|Rescorla–Wagner model]] **uses** this entity · description · condition = Use binary cue-component features and additive associative strength. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-9359fdd4dcf0|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-step-size|Feature-dependent step size]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-049dd256fff6|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-aggregation|State aggregation]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e3996118e71f|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
