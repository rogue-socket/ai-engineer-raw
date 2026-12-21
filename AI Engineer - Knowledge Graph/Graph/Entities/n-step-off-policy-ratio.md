---
type: kg-entity
kg_id: n-step-off-policy-ratio
entity_kind: method
aliases: ["n-step off-policy correction"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# n-step off-policy correction

Weight a multi-step update by target-to-behavior probabilities for sampled choices affecting the update.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · definition · scope = The action-value ratio excludes the action already conditioned on; Expected Sarsa omits the analytically averaged final action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-fd76848267ce|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Generate and store transitions under a covering b. At τ multiply α by the product of ratios for successor actions through the bootstrap or boundary. In Expected Sarsa the last action is averaged under π, so the last factor can be omitted. · description · listing = Off-policy n-step Sarsa · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-1e6fe038de26|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** ρₜ:ₕ=∏ₖ₌ₜ^{min(h,T−1)}π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ). Scale the n-step TD error by ρₜ:t+n−1 and the n-step Sarsa error by ρₜ₊₁:t+n. · definition · equations = 7.9–7.11 · reason = For action values the initial action is conditioned on and the bootstrap uses a sampled final action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-b692ea4fb505|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling-coverage|Off-policy coverage condition]] · description · limitation = Ratios of joint actions can yield high variance and force small learning steps. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a6197811a747|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] **uses** this entity · description · case = A zero ratio makes the target equal to the current estimate, cancelling the update. · scope = Correction is embedded in the return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a28ca38f11a1|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
