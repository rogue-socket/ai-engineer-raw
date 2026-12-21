---
type: kg-entity
kg_id: rlbook-approximation-control
entity_kind: artifact
aliases: ["Sutton and Barto Chapter 10 on approximate control"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# Sutton and Barto Chapter 10 on approximate control

On-policy value-based control with action-value approximation and continuing average reward.

## Outgoing

- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-control-exercises|Approximate control exercises]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-9be8db2bf501|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** Approximate episodic control can use short or multi-step Sarsa targets. Average-reward differential methods extend those ideas to continuing tasks without a distinguished episode start. · description · section = 10.6 summary · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-d596ea5570e1|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** Extend approximate prediction from state value to action value. Choose actions using the current approximate action values and improve the estimate online. The chapter goes from episodic semi-gradient control to average-reward continuing control. · description · section = Chapter 10 introduction · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-abb674094957|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discounted-continuing-limitation|State distribution issue for discounting in continuing approximation]] · description · scope = Authors motivate average reward for continuing approximation; distinguish that from episodic discounting. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-29708a90e36e|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-e7451a1bf957|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
