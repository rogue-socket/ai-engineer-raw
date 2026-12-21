---
type: kg-entity
kg_id: rl-coarse-coding
entity_kind: method
aliases: ["Coarse coding"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Coarse coding

Assign overlapping receptive fields so states with shared active features generalize together.

## Outgoing

- **has value** A binary feature indicates membership in a receptive field. Shared active features determine which nearby values move together after a gradient update. The size and shape control initial generalization, and feature density determines available resolution. · description · figures = 9.6–9.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-28482dec6bfc|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-2b8805d3b30d|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-radial-basis-functions|Radial basis function features]] **subtype of** this entity · description · generalization = Continuous activation in [0,1], often Gaussian in distance to a feature center. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-32cebe99cbdf|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-31af38cbdb44|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-coarse-coding-experiment|Coarse coding receptive-field comparison]] **evaluates** this entity · observation · dependent variable = Learned fit to a one-dimensional square wave · independent variable = Receptive-field size · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-ee38b4b2f116|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
