---
type: kg-entity
kg_id: rl-agent-receive-feedback
entity_kind: step
aliases: ["Observe successor and scalar feedback"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Observe successor and scalar feedback

Advance the interaction using the new state and reward.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-7c79522c4878|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-choose-action|Choose an action under current policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · condition = Interaction continues with the successor state. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d0b805aef4d2|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-d8b8d93db153|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-respond|Produce next state and reward]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-agent-environment-cycle|MDP agent–environment interaction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch03#^a-f3023f926fcc|Sutton and Barto · Finite Markov Decision Processes (PDF 69–94)]]
