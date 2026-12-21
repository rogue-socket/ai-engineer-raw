---
type: kg-entity
kg_id: ttt-supervised-warmup
entity_kind: step
aliases: ["Tic-tac-toe supervised warm-up"]
tags: ["kg/step", "topic/rl-environments"]
---
# Tic-tac-toe supervised warm-up

Train the base model using non-losing demonstration games before RL.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-81dcd6b45e89|Let LLMs Wander]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-warmup-demonstrations|Tic-tac-toe warm-up demonstrations]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-70c0531e4886|Let LLMs Wander]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/ttt-rl-round-one|Tic-tac-toe RL round one]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-f105ae74af75|Let LLMs Wander]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-training|Fiorucci’s tic-tac-toe training run]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/fiorucci-let-llms-wander-2026#^a-a50b4cf592bb|Let LLMs Wander]]
