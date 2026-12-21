---
type: kg-entity
kg_id: rl-n-step-return
entity_kind: artifact
aliases: ["n-step return"]
tags: ["kg/artifact", "topic/reinforcement-learning"]
---
# n-step return

Sum of up to n observed rewards with a discounted estimate at the cutoff when the episode continues.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-nstep-error-reduction|n-step return error reduction]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-2aaa8032d983|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** G(t:t+n) = Σ_{k=0}^{n−1} γ^k R(t+k+1) + γ^n V(t+n−1,S(t+n)) · definition · condition = When t+n<T; otherwise truncate rewards at termination and omit the bootstrap value. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-e2ac28343039|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₜ₊ₙ = Σᵢ₌₁ᵐ γ^{i−1}Rₜ₊ᵢ + 𝟙[t+n<T]γⁿVₜ₊ₙ₋₁(Sₜ₊ₙ), m=min(n,T−t) · definition · equation = 7.1 · checks = One- and two-step examples, truncation at episode termination. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a9d0a7d6f415|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- **has value** Gₜ:ₜ₊ₙ=Σ_{j=1}ⁿγʲ⁻¹Rₜ₊ⱼ+γⁿv̂(Sₜ₊ₙ,wₜ₊ₙ₋₁) · definition · equation = 12.1 · condition = 0 ≤ t ≤ T−n. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8a9ef2c480db|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · scope = After n observed rewards, bootstrap once. At or after episode termination the target is the full episodic return with no excess terms. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-a618627e3370|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-expected-sarsa|n-step Expected Sarsa]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-87fb1e2c46c9|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-8443fb030669|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-e3ea8ea39cae|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-0814bd2089c4|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-compound-backup|Compound backup]] **uses** this entity · definition · example = Equal mixture of two-step and four-step returns, first available at t+4. Positive weights sum to one; error-reduction results carry across convex mixtures. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-742ec7b02f83|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-a17b9c0e744c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-sarsa|Episodic semi-gradient n-step Sarsa]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-3924c08db74d|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-td|n-step semi-gradient TD]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-acc56a4cca5d|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch09#^a-858585d18de0|Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)]]
