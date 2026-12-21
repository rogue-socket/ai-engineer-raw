---
type: kg-entity
kg_id: ttt-check-move
entity_kind: step
aliases: ["Validate tic-tac-toe move"]
tags: ["kg/step", "topic/rl-environments", "topic/verification"]
---
# Validate tic-tac-toe move

Check the model’s proposed move against the state and game rules.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-opponent-turn|Apply opponent move]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] · condition = The game can continue after the player's move. · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-6d43171af07d|Let LLMs Wander]]
- **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-move-legality|Tic-tac-toe move legality]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-9795c7c37c48|Let LLMs Wander]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-0aeb006a0959|Let LLMs Wander]]
