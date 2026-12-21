---
type: kg-entity
kg_id: rlbook-importance-variance-counterexample
entity_kind: experiment
aliases: ["Infinite-variance importance-sampling example"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/verification"]
---
# Infinite-variance importance-sampling example

Repeated self-transition produces unbounded estimator variance for ordinary importance sampling.

## Outgoing

- **has value** At the single nonterminal state, right terminates at reward 0 and left returns to the state with probability .9 at reward 0 or terminates with probability .1 at reward +1. The target always chooses left, the behavior chooses either action equally, γ=1, and true value is 1. Figure 5.4 shows ten unstable ordinary runs after millions of episodes. Weighted estimates equal 1 after the first episode that ends with left. · illustration · example = 5.5 · figure = 5.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-e8bcf337d4c6|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-importance-weight-variance|Importance weight variance]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-83b11a79f254|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] **has outcome** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-367f41d652c7|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
