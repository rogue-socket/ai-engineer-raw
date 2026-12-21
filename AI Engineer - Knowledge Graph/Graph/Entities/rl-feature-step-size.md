---
type: kg-entity
kg_id: rl-feature-step-size
entity_kind: method
aliases: ["Feature-dependent step size"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Feature-dependent step size

Scale learning rate by feature representation and an estimate of input magnitude or active features.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-049dd256fff6|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** α≈[τ E(xᵀx)]⁻¹ · definition · equation = 9.19 · meaning = τ is the intended number of comparable examples for substantial learning. · condition = Features have similar lengths. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-8a97a6e79a98|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · illustration · example = 56 independent stripe tilings and 42 pairwise tilings give 98 active features. A target time constant of about 10 examples motivates α approximately 1/(10×98). · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-3f4529482a00|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
