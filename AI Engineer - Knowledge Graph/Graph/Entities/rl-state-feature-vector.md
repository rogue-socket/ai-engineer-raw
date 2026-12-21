---
type: kg-entity
kg_id: rl-state-feature-vector
entity_kind: artifact
aliases: ["RL state feature vector"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# RL state feature vector

Numerical representation of a state consumed by an approximate value function.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-8f41f9ff9408|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-2b8805d3b30d|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] **uses** this entity · definition · domain = Normalize state coordinates to [0,1]. A multivariate cosine feature is associated with an integer coefficient vector. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-9df5c58d9212|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] **uses** this entity · illustration · example = (1, s₁, s₂, s₁s₂) includes an intercept and a pairwise interaction · cost = The number of features grows exponentially in state dimension for the full fixed per-dimension degree family. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-f8efe8783bcc|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-radial-basis-functions|Radial basis function features]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e673a4697e8c|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-conditioning-model|TD model of classical conditioning]] **uses** this entity · description · scope = Features can include history-dependent neural or hypothetical timing representations, rather than raw sensory inputs alone. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-ac98d8a144bf|Sutton and Barto · Psychology (PDF 361–398)]]
