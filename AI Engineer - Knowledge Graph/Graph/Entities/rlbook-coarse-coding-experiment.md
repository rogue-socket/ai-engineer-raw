---
type: kg-entity
kg_id: rlbook-coarse-coding-experiment
entity_kind: experiment
aliases: ["Coarse coding receptive-field comparison"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/evaluation"]
---
# Coarse coding receptive-field comparison

Fits a one-dimensional square wave using different receptive-field sizes.

## Outgoing

- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] · observation · dependent variable = Learned fit to a one-dimensional square wave · independent variable = Receptive-field size · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-ee38b4b2f116|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · observation · finding = Wide receptive fields produced wider generalization early in learning; same feature density across the three interval sizes. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-4ce47a57f5f9|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** Approximate a square wave with narrow, medium and broad interval features at equal densities of about 50. Sampling x uniformly and taking α=.2/n for n active features produces noticeably different curves at 10 examples and much more similar fits after 10,240. · illustration · example = 9.3 · figure = 9.8 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-86fd6e2f0be6|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-prediction|Sutton and Barto Chapter 9 on approximate prediction]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-e8a76b07dd1a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
