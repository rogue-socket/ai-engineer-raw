---
type: kg-entity
kg_id: rl-state-generalization
entity_kind: concept
aliases: ["Generalization across states"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Generalization across states

A learned approximator transfers information from observed states to related unseen states.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-learning|Supervised learning]] · description · scope = A supervised learner can fit a value approximator to the experience collected by the RL system. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-ca5566627b2d|Sutton and Barto · Introduction (PDF 23–44)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] **supports** this entity · illustration · mechanism = Share a value between different state–action pairs with the same immediate effect, before unknown environmental dynamics. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-6596e2bf8067|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] **supports** this entity · description · example = Backgammon has approximately 10²⁰ states · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-2f01fb61f5f0|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] **supports** this entity · description · mechanism = Each offset tiling contributes one active feature. Generalization depends on tiles shared and can vary with offsets. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a0c8a1605044|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-coarse-coding-experiment|Coarse coding receptive-field comparison]] **has outcome** this entity · observation · finding = Wide receptive fields produced wider generalization early in learning; same feature density across the three interval sizes. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-4ce47a57f5f9|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
