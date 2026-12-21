---
type: kg-entity
kg_id: rlbook-nstep-exercises
entity_kind: task
aliases: ["n-step bootstrapping exercises"]
tags: ["kg/task", "topic/reinforcement-learning", "topic/value-estimation"]
---
# n-step bootstrapping exercises

Derivations and experiments for n-step prediction and control.

## Outgoing

- **has value** Derive tree backup as a sum of expectation-based TD errors, weighting each by the product of γ and intervening target-policy action probabilities when Q is fixed. · description · exercise = 7.11 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-751d2ab28085|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Explain how walk length and changing the left terminal reward from 0 to −1 could affect the best n. · description · exercise = 7.3 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-9133b79513b8|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Express the n-step error through TD errors using fixed estimates. Then implement and compare using a time-varying sum of TD errors in place of the conventional n-step error. · description · exercises = 7.1–7.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-0bdcfc0ee366|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Prove the n-step return equals the initial Q estimate plus the discounted sum of the specified time-indexed action-value TD errors. · description · exercise = 7.4 · equation = 7.6 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-b70ccbebbf46|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Write state- and action-value prediction pseudocode, prove the control variate has zero expectation, find a TD-error representation, compare the Expected Sarsa form, and run an off-policy prediction experiment. · description · exercises = 7.5–7.10 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-46bdb57e2585|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-chapter|Sutton and Barto Chapter 7 on n-step bootstrapping]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a9fb133a67af|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
