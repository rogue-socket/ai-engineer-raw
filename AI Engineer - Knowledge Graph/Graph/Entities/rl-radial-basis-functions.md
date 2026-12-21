---
type: kg-entity
kg_id: rl-radial-basis-functions
entity_kind: method
aliases: ["Radial basis function features"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Radial basis function features

Use smooth features that decrease with distance from a center.

## Outgoing

- **has value** xᵢ(s)=exp(−‖s−cᵢ‖²/(2σᵢ²)) · definition · figure = 9.13 · meaning = Centers cᵢ and widths σᵢ set graded receptive fields. Fixing them gives a model linear in the output weights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-07740c21f3bc|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] · description · generalization = Continuous activation in [0,1], often Gaussian in distance to a feature center. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-32cebe99cbdf|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e673a4697e8c|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
