---
type: kg-entity
kg_id: ttt-predictable-opponent
entity_kind: problem
aliases: ["Deterministic minimax tie-break"]
tags: ["kg/problem", "topic/rl-environments"]
---
# Deterministic minimax tie-break

Choosing the first of equally good moves permits learning a predictable move sequence.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-manual-play|Manual tic-tac-toe play test]] **exposes** this entity · observation · result = Found a brittle policy despite strong automated scores. · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-9802aabf101d|Let LLMs Wander]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-minimax-opponent|Optimal minimax opponent]] **has outcome** this entity · observation · condition = Earlier opponent implementation used first optimal move as a tie-breaker. · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-331e3dcc80a5|Let LLMs Wander]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-minimax-opponent|Optimal minimax opponent]] **mitigates** this entity · recommendation · condition = Vary which equally optimal move is chosen and inspect trajectories. · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-66496bbabb39|Let LLMs Wander]]
