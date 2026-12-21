---
type: kg-entity
kg_id: rlbook-racetrack
entity_kind: environment
aliases: ["Racetrack task"]
tags: ["kg/environment", "topic/reinforcement-learning"]
---
# Racetrack task

A discrete grid racing problem with velocity, acceleration actions, a finish line and restart after boundary collisions.

## Outgoing

- **has value** Minimize steps to cross the finish from a random starting cell at zero velocity. The nine actions change each velocity component by −1, 0 or 1. Each component must remain between 0 and 4 and both may be zero only at the starting line. Each step costs −1. A nonfinish boundary hit resets to a random start cell at zero velocity. Both intended velocity increments are replaced by zero with probability .1. Show learned-policy trajectories with that noise disabled. · illustration · exercise = 5.12 · figure = 5.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-2ae9e2da97c8|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · illustration · rules = Velocity and position are discrete; a segment crossing the finish terminates the episode and other boundary crossings reset to the start. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-68520862db6a|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rtpd-racetrack|RTDP racetrack experiment]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-f1c947541ef0|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
