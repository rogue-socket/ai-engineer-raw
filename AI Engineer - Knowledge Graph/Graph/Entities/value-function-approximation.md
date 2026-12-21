---
type: kg-entity
kg_id: value-function-approximation
entity_kind: method
aliases: ["Value function approximation"]
tags: ["kg/method", "topic/value-estimation", "topic/rl-function-approximation"]
---
# Value function approximation

Use parameterized or nonparametric generalization to estimate values across states and actions.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-approximate-optimality|Approximate optimality]] · description · constraint = Too many states for one estimate per state. Rarely visited states may have less effect on achieved return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-2572232ef753|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has value** Large state spaces require the learned estimate to generalize from visited states. A shared parameter vector can approximate a value function and couple estimates across states, introducing an approximation and stability problem even when the task dynamics remain unchanged. · description · section = Part II introduction and 9.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-8bc5a6c1265a|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **has value** wₜ₊₁=wₜ−(α/2)∇[vπ(Sₜ)−v̂(Sₜ,wₜ)]²=wₜ+α[vπ(Sₜ)−v̂(Sₜ,wₜ)]∇v̂(Sₜ,wₜ) · definition · equations = 9.4–9.6 · notation = The gradient is the column vector of partial derivatives by parameter. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-bc4d70e3c5c6|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-b52f076d7608|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **has part** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-9a73674bad9a|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-memory-based-approximation|Memory-based function approximation]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-0a01713742e3|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-a3b44db3ec02|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-prediction|Sutton and Barto Chapter 9 on approximate prediction]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-7102e6653529|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-9cdb6938d930|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
