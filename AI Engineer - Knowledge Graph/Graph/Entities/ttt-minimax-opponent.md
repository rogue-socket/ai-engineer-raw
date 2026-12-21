---
type: kg-entity
kg_id: ttt-minimax-opponent
entity_kind: agent
aliases: ["Optimal minimax opponent"]
tags: ["kg/agent", "topic/rl-environments"]
---
# Optimal minimax opponent

An opponent using minimax to choose optimal moves in the evaluated game.

## Outgoing

- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-predictable-opponent|Deterministic minimax tie-break]] · observation · condition = Earlier opponent implementation used first optimal move as a tie-breaker. · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-331e3dcc80a5|Let LLMs Wander]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-predictable-opponent|Deterministic minimax tie-break]] · recommendation · condition = Vary which equally optimal move is chosen and inspect trajectories. · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-66496bbabb39|Let LLMs Wander]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-optimal-opponent-experiment|Tic-tac-toe optimal opponent comparison]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-bed1c74e45e4|Let LLMs Wander]]
