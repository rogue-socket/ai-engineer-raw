---
type: kg-entity
kg_id: rl-kernel-approximation
entity_kind: method
aliases: ["Kernel-based function approximation"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Kernel-based function approximation

Use a similarity function to weight how stored examples affect predictions.

## Outgoing

- **has value** v̂(s,D)=Σₛ′∈D k(s,s′)g(s′); k(s,s′)=x(s)ᵀx(s′) for an inner-product kernel · definition · equations = 9.23–9.24 · notes = The kernel measures relevance, with normalized weights for a local average. Kernel evaluation may avoid explicitly computing a high-dimensional feature vector. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-f18a74557597|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-memory-based-approximation|Memory-based function approximation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-cf178a732226|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
