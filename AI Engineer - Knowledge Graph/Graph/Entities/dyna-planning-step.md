---
type: kg-entity
kg_id: dyna-planning-step
entity_kind: step
aliases: ["Sample previously seen pair and simulate"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Sample previously seen pair and simulate

Retrieve the model output and apply the same update from simulated experience.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-802b3aec8441|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-real-step|Take action and observe a real transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · condition = After the allocated planning updates, return to acting in the environment. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-55f1f7b44f2e|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-679001fc86a4|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-fit-model|Update the transition model]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-15c418479af1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-acb234e4e475|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
