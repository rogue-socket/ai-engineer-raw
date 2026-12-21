---
type: kg-entity
kg_id: rlbook-golf
entity_kind: environment
aliases: ["Golf club-selection example"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Golf club-selection example

An illustrative grid of ball locations with an action choice of driver or putter and a per-stroke cost.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] · illustration · condition = First use the driver, then select the better club for each later stroke · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-8a0c74c8ae53|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-action-value|Optimal action value]] · illustration · figure = 3.3 · scope = Each stroke costs one. Putt-only value is 0 in the hole, −1 on the green, −∞ in sand; farther contours count required strokes. First use the driver and then follow optimal play when evaluating q*. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-8dd8f1d2ce24|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · illustration · reward = −1 per stroke until the hole · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-3673592a663e|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mdp-chapter|Sutton and Barto Chapter 3 on finite MDPs]] **contains** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-9abda8ff5c7d|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
