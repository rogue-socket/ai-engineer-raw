---
type: kg-entity
kg_id: rl-agent-environment-cycle
entity_kind: process
aliases: ["MDP agent–environment interaction"]
tags: ["kg/process", "topic/reinforcement-learning"]
---
# MDP agent–environment interaction

Choose an action given state, draw next state and reward, and repeat.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-c2ceb6c2d15d|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-receive-feedback|Observe successor and scalar feedback]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d8b8d93db153|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-0eca22aa4225|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-trajectory|Agent–environment trajectory]] · definition · alternation = The agent receives state and reward, selects an action and the environment responds with the following state and reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-5677dab57060|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-54bad32c3410|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
