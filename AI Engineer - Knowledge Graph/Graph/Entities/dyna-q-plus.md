---
type: kg-entity
kg_id: dyna-q-plus
entity_kind: method
aliases: ["Dyna-Q+"]
tags: ["kg/method", "topic/reinforcement-learning", "topic/rl-planning"]
---
# Dyna-Q+

Give simulated exploration a recency bonus for state–action pairs that have not been tried in the real environment recently.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · scope = Blocking and shortcut experiments illustrate repairing an inaccurate or outdated model. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-e155cc6b362a|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** For a modeled action last tried τ steps ago, the planning reward adds κ√τ. At newly seen states the model can also represent actions never tried as self-transitions with zero reward. The bonus rewards checking stale model predictions. · description · condition = Exploration bonus used for simulated updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-e3d488cb4482|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-model-error|Planning model error]] · description · mechanism = Admit untried actions to planning, initialized as zero-reward self-transitions before adding the exploration bonus. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-f929925c8964|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blocking-maze|Blocking maze]] **compares** this entity · observation · outcome = Both agents pause in cumulative reward and eventually find the new route · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-f304bdece584|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
