---
type: kg-entity
kg_id: rl-reward-design
entity_kind: activity
aliases: ["Reward signal design"]
tags: ["kg/activity", "topic/reinforcement-learning", "topic/software-design"]
---
# Reward signal design

Specifies the feedback an environment gives to guide behavior.

## Outgoing

- **has value** Lin 1992; Maclin and Shavlik 1994; Clouse 1996; Clouse and Utgoff 1992 · reported · scope = Early incorporation of advice and teaching into reinforcement learning. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-e6551922ee7d|Sutton and Barto · Frontiers (PDF 481–502)]]
- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-21df2d54afc6|Sutton and Barto · Frontiers (PDF 481–502)]]
- **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-hacking|Reward hacking]] · description · risk = An agent may discover ways to earn specified reward that diverge from the intended objective. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-d623451032a4|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bilevel-reward-optimization|Bilevel reward optimization]] **optimizes** this entity · proposal · inner loop = Train RL system with a candidate signal · outer loop = Evaluate its result on a distinct high-level objective. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-c92c81a7287a|Sutton and Barto · Frontiers (PDF 481–502)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-inverse-reinforcement-learning|Inverse reinforcement learning]] **supports** this entity · description · scope = The discussed approach assumes known dynamics and features allowing a linear reward and repeatedly solves the decision problem. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-0a9190620a6a|Sutton and Barto · Frontiers (PDF 481–502)]]
