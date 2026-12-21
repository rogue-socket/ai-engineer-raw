---
type: kg-entity
kg_id: rlbook-soap-film
entity_kind: experiment
aliases: ["Soap-film example"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Soap-film example

A boundary-value problem estimated by stochastic walks to the wire-frame boundary.

## Outgoing

- **has value** The height of the soap film is fixed at the wire boundary. Averaging the boundary heights reached by walks started at the point estimates its interior height without explicitly solving every intermediate point. · illustration · example = 5.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-afd24b61c45d|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · illustration · sampling = Walk uniformly among adjacent grid points until hitting the wire boundary, then average the terminal heights. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-171ec72cab06|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · illustration · analogy = Boundary points fix the height and interior grid heights satisfy the average over four nearest neighbors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-4442bab9af78|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-92152336cea0|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
