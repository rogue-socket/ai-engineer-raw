---
type: kg-entity
kg_id: rl-auxiliary-task
entity_kind: task
aliases: ["Auxiliary reinforcement-learning task"]
tags: ["kg/task", "topic/reinforcement-learning"]
---
# Auxiliary reinforcement-learning task

An additional prediction or control objective learned alongside the primary task, possibly from shared experience and representation.

## Outgoing

- **has value** Jaderberg et al. 2017; Bellemare, Dabney and Munos 2017 · reported · scope = Multiheaded auxiliary learning and return-distribution prediction examples. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-4fa610da0928|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] · proposal · mechanisms = Shared representation learning, anticipatory responses, and learning the state representation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-798975a23fa7|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **supports** this entity · description · motivation = Use experience from a single behavior policy to learn many target policies or predictions while separating exploration from each target. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-b6b2ecc68792|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-intrinsic-curiosity|Intrinsic curiosity reward]] **supports** this entity · proposal · mechanism = Steer experience toward learning progress or informative novelty even without an immediate external signal. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-efd3248615ca|Sutton and Barto · Frontiers (PDF 481–502)]]
