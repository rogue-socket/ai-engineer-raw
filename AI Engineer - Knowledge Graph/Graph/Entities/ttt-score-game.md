---
type: kg-entity
kg_id: ttt-score-game
entity_kind: step
aliases: ["Score the tic-tac-toe rollout"]
tags: ["kg/step", "topic/rl-environments", "topic/evaluation"]
---
# Score the tic-tac-toe rollout

Evaluate game outcome and behavior after an attempted game.

## Outgoing

- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-draw-rate|Tic-tac-toe draw rate]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-94f0c2eb947e|Let LLMs Wander]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-move-legality|Tic-tac-toe move legality]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-403c896c4d75|Let LLMs Wander]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-output-format-compliance|Tic-tac-toe output format compliance]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-895d4141e74d|Let LLMs Wander]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-98e43930e74c|Let LLMs Wander]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-environment|Fiorucci’s tic-tac-toe environment]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-f98b58db86ee|Let LLMs Wander]]
