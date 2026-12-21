---
type: kg-entity
kg_id: rl-planning
entity_kind: method
aliases: ["Planning in reinforcement learning"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# Planning in reinforcement learning

Compute improved behavior from a model instead of only from real-world transitions.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-backup|Sampled reinforcement learning backup]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-c6adda9013de|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** A model generates predictions or simulated transitions. State-space planning uses those experiences for value backups and derives a policy from the resulting values. Plan-space methods operate on candidates such as plans. · description · diagram = Model, experience, backup, value, policy · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-166429563964|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-481bc14465ee|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · common structure = Incremental updates to value functions support improvements to behavior both from modeled and from actual experience. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-e292abb65236|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-937b13923611|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-7b2c442a0496|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] **applies** this entity · description · mechanism = Prioritize predecessor updates by estimated impact; model can store empirical counts in stochastic settings. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-d496cd13edf2|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trajectory-sampling|Trajectory sampling in planning]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-cb98c9e3278f|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
