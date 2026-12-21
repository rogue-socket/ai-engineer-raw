---
type: kg-entity
kg_id: rl-environment-respond
entity_kind: step
aliases: ["Produce next state and reward"]
tags: ["kg/step", "topic/reinforcement-learning", "topic/rl-environments"]
---
# Produce next state and reward

Use the transition and reward dynamics to respond to the selected action.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-receive-feedback|Observe successor and scalar feedback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f3023f926fcc|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-b2a11a0cabbc|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-2dc107ea3522|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-794f01e31629|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-0eca22aa4225|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
