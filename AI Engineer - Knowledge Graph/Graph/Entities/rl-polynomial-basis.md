---
type: kg-entity
kg_id: rl-polynomial-basis
entity_kind: method
aliases: ["Polynomial features for linear approximation"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Polynomial features for linear approximation

Use products of state variables raised to selected powers.

## Outgoing

- **has value** xᵢ(s)=∏ⱼ₌₁ᵏsⱼ^{cᵢⱼ}, cᵢⱼ∈{0,…,n}, with (n+1)ᵏ combinations · definition · equation = 9.17 · examples = Constant, single-variable powers, and cross terms model different interactions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-30a61ef6d841|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · illustration · example = (1, s₁, s₂, s₁s₂) includes an intercept and a pairwise interaction · cost = The number of features grows exponentially in state dimension for the full fixed per-dimension degree family. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-f8efe8783bcc|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-d44b89d3f1cf|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-fourier-polynomial-comparison|Fourier and polynomial random-walk comparison]] **compares** this entity · illustration · figure = 9.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a56dd9515ff9|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-c7acacb6fb15|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
