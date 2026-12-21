---
type: kg-entity
kg_id: rl-random-sample-q-planning
entity_kind: method
aliases: ["Random-sample Q-planning"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Random-sample Q-planning

Samples experienced state–action pairs through a model and applies one-step Q-law updates.

## Outgoing

- **has value** Sample a state–action pair S,A, obtain (R,S′) from the model, then Q(S,A) ← Q(S,A)+α[R+γmaxₐQ(S′,a)−Q(S,A)]. · definition · listing = Random-sample one-step tabular Q-planning · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-aa8687d55db8|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-4c961794340a|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **uses** this entity · description · scope = Act, learn directly, update the model, and plan interleaved. The conceptual processes can operate concurrently. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-5e2d9d4161e3|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
