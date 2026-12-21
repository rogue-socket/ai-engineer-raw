---
type: kg-entity
kg_id: importance-sampling
entity_kind: method
aliases: ["Importance sampling for policy evaluation"]
tags: ["kg/method", "topic/value-estimation", "topic/evaluation"]
---
# Importance sampling for policy evaluation

Correct expectation under a behavior policy by weighting by the probability ratio for the target.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling-coverage|Off-policy coverage condition]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-a44b23ec7423|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** ρ(t:T−1) = ∏_{k=t}^{T−1} π(A_k given S_k)/b(A_k given S_k) · definition · scope = For a fixed environment the common transition probabilities cancel. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-0f363d488253|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- **has value** ρₜ:T−1 = ∏ₖ₌ₜ^{T−1} π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ); E_b[ρₜ:T−1Gₜ ∣ Sₜ=s] = vπ(s) · definition · equations = 5.3–5.4 · reason = State transition probabilities cancel between the target and behavior trajectory likelihoods. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f7494bc6758e|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/discounting-aware-importance-sampling|Discounting-aware importance sampling]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-f081afc1811c|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-importance-weight-truncation|Truncated importance weights]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-41905df3616f|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-kl-importance-weighting|Importance-weighted KL surrogate]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-d3d1f273b1d2|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-policy-ratio|Policy probability ratio]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-5f4fb91500d8|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] **applies** this entity · definition · scope = The action-value ratio excludes the action already conditioned on; Expected Sarsa omits the analytically averaged final action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-fd76848267ce|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **uses** this entity · description · scope = A one-step ratio corrects the update target; it does not by itself correct the distribution of visited states. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-0066e050f256|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-d4bc2d4dad4e|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/per-decision-importance-sampling|Per-decision importance sampling]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-bae915e28c01|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch05#^a-04198e9348da|Sutton and Barto · Monte Carlo Methods (PDF 113–140)]]
