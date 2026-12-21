---
type: kg-entity
kg_id: rl-fourier-basis
entity_kind: method
aliases: ["Fourier basis features"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Fourier basis features

Represent states by cosine terms at configured frequencies.

## Outgoing

- **has value** xᵢ(s)=cos(iπs) in one dimension; xᵢ(s)=cos(πsᵀcᵢ) for s∈[0,1]ᵏ, cᵢⱼ∈{0,…,n} · definition · equation = 9.18 · figures = 9.3–9.4 · meaning = Coefficient vectors set the frequencies and interactions. A cosine expansion uses an even extension. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a2fbcd4e5dbb|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** αᵢ=α/‖cᵢ‖₂ for nonzero cᵢ, and αᵢ=α for cᵢ=0 · definition · condition = Per-feature step-size scaling · limitations = Global support, ringing around discontinuities, and exponential growth in feature count. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-5abf1f378330|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · domain = Normalize state coordinates to [0,1]. A multivariate cosine feature is associated with an integer coefficient vector. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-9df5c58d9212|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-0c4257930596|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-fourier-polynomial-comparison|Fourier and polynomial random-walk comparison]] **compares** this entity · illustration · figure = 9.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-86148f80861c|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-cede436b566a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
