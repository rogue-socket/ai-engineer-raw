---
type: kg-entity
kg_id: rl-averaging-approximation
entity_kind: method
aliases: ["Averaging function approximation"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# Averaging function approximation

Approximates using averages of observed targets, avoiding extrapolation outside them.

## Outgoing

- **has value** Restricting generalization to averaging can yield useful stability properties, but gives up approximation flexibility. · description · section = 11.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-b596b052de79|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] · description · scope = The source guarantees stability for methods avoiding extrapolation, such as nearest-neighbor or local averaging; ordinary neural approximation is outside this guarantee. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-564ad9e6212e|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
