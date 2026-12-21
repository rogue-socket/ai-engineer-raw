---
type: kg-entity
kg_id: real-time-dynamic-programming
entity_kind: method
aliases: ["Real-time dynamic programming"]
tags: ["kg/method", "topic/rl-planning"]
---
# Real-time dynamic programming

Asynchronous value iteration focused on states experienced along trajectories.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/asynchronous-rl-dp|Asynchronous dynamic programming]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-9921d86c87d1|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** For undiscounted stochastic optimal paths, the stated probability-one convergence result assumes absorbing zero-value goals, a policy reaching a goal almost surely from every start, strictly negative rewards on non-goal transitions, and initial estimates at least as large as the optimal values. Each episode starts within the designated start set. · description · result = Convergence on relevant states · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-01ea07c64d1a|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- **has value** Update the visited state with the expected value-iteration backup and select a greedy action along a real or simulated trajectory. A relevant state is reachable from the start set under some optimal policy. An optimal partial policy specifies optimal decisions on that set. · description · diagram = Start, relevant, and irrelevant states · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-8ff465c1d20e|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rtpd-racetrack|RTDP racetrack experiment]] **compares** this entity · illustration · example = 8.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-fa56aff97334|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
