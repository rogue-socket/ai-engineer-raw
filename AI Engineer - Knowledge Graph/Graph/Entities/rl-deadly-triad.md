---
type: kg-entity
kg_id: rl-deadly-triad
entity_kind: concept
aliases: ["The deadly triad"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/rl-function-approximation"]
---
# The deadly triad

Combination of function approximation, bootstrapping and off-policy learning under which unstable updates can arise.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-f281b1e9bf14|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-37cb45a79067|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-9a73674bad9a|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **has value** Sutton 1995b and 2015a; Tsitsiklis and Van Roy 1997 · reported · history = Initial identification, later naming, and linear analysis respectively. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-0ba3f36fd096|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **has value** The interaction of approximation, bootstrapping and an off-policy update distribution can destabilize weight updates. Uniform sweeps and replay can change update distributions. Each component supports an important capability, including scalable generalization, data-efficient backups and parallel learning about multiple target policies. · description · section = 11.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-bd8bb43c124b|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] · description · contrast = Projected Bellman error can be optimized with auxiliary Gradient-TD weights. Emphasis instead reweights state updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-8a81ef32fe26|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-averaging-approximation|Averaging function approximation]] **mitigates** this entity · description · scope = The source guarantees stability for methods avoiding extrapolation, such as nearest-neighbor or local averaging; ordinary neural approximation is outside this guarantee. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-564ad9e6212e|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/tsitsiklis-van-roy-counterexample|Tsitsiklis and Van Roy's counterexample]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-4c52b9ecadde|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
