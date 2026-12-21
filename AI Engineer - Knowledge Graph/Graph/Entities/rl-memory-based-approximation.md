---
type: kg-entity
kg_id: rl-memory-based-approximation
entity_kind: method
aliases: ["Memory-based function approximation"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation", "topic/agent-memory"]
---
# Memory-based function approximation

Store training observations and make query-time predictions from nearby cases.

## Outgoing

- **has value** Store examples and retrieve relevant neighbors at query time. Nearest-neighbor prediction, locally weighted averaging, and locally weighted regression use increasing local structure. The memory cost follows the number and dimensions of remembered examples, while query costs depend on neighborhood search and the local fit. · description · section = 9.9 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-ea148d5b6bd8|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-0a01713742e3|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-kernel-approximation|Kernel-based function approximation]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-cf178a732226|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
