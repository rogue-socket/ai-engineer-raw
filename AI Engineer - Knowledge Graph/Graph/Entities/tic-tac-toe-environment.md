---
type: kg-entity
kg_id: tic-tac-toe-environment
entity_kind: environment
aliases: ["Fiorucci’s tic-tac-toe environment"]
tags: ["kg/environment", "topic/rl-environments"]
---
# Fiorucci’s tic-tac-toe environment

The experiment environment that keeps board state, plays opponent moves, validates actions and grades outcomes.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-check-move|Validate tic-tac-toe move]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-0aeb006a0959|Let LLMs Wander]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-opponent-turn|Apply opponent move]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-eacd1077c75c|Let LLMs Wander]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-score-game|Score the tic-tac-toe rollout]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-f98b58db86ee|Let LLMs Wander]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-2e99e3b6eea6|Let LLMs Wander]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-board|Tic-tac-toe board]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-ca9c636f6107|Let LLMs Wander]]
