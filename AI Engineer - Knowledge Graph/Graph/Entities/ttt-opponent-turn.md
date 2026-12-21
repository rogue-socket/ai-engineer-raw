---
type: kg-entity
kg_id: ttt-opponent-turn
entity_kind: step
aliases: ["Apply opponent move"]
tags: ["kg/step", "topic/rl-environments"]
---
# Apply opponent move

Move the opponent and update the game state.

## Outgoing

- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-board|Tic-tac-toe board]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-427a620ed096|Let LLMs Wander]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-eacd1077c75c|Let LLMs Wander]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-check-move|Validate tic-tac-toe move]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] · condition = The game can continue after the player's move. · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-6d43171af07d|Let LLMs Wander]]
