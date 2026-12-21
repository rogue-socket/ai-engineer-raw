---
type: kg-entity
kg_id: rl-agent-choose-action
entity_kind: step
aliases: ["Choose an action under current policy"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Choose an action under current policy

Use the observed current state as the conditioning input for the policy.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-794f01e31629|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-1d296ac85452|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-c2ceb6c2d15d|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-receive-feedback|Observe successor and scalar feedback]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · condition = Interaction continues with the successor state. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d0b805aef4d2|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
