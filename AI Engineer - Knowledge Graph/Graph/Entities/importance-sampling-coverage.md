---
type: kg-entity
kg_id: importance-sampling-coverage
entity_kind: rule
aliases: ["Off-policy coverage condition"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Off-policy coverage condition

A behavior policy must give positive probability to actions the target can choose in relevant states.

## Outgoing

- **has constraint** π(a∣s) > 0 implies b(a∣s) > 0 · definition · reason = Behavior returns otherwise have the wrong expectation for the target and missing trajectories cannot be reweighted into the sample. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-61b14f79e261|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a44b23ec7423|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] **uses** this entity · description · limitation = Ratios of joint actions can yield high variance and force small learning steps. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a6197811a747|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **has constraint** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-268bc1319ea4|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
