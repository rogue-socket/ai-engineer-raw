---
type: kg-entity
kg_id: rl-lambda-return
entity_kind: concept
aliases: ["λ-return"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# λ-return

A geometrically weighted mixture of n-step returns.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-compound-backup|Compound backup]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-223bbb67fbf3|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Gₜ^λ = (1−λ) Σ_{n=1}^{T−t−1} λⁿ⁻¹Gₜ:ₜ₊ₙ + λ^(T−t−1)Gₜ · definition · equation = 12.3 · scope = Finite episode ending at T · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-7b50e144f896|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Gₜ^λ=(1−λ)Σ_{n=1}^∞ λⁿ⁻¹Gₜ:ₜ₊ₙ · definition · equation = 12.2 · condition = 0 ≤ λ < 1. The terminal tail combines as in 12.3. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-523a5b93120c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Watkins 1989; Jaakkola, Jordan and Singh 1994 · reported · history = Early λ-return and error reduction, plus the later treatment with van Seijen. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-6dfebe508d10|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-compound-backup|Compound backup]] · description · weights = Weight the first backup by 1−λ, each subsequent term by an extra factor of λ, and put remaining terminal mass on the full return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-a6d49695439f|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · condition = In the episodic case with λ=1 only the full return survives. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-cfb493cbd878|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-a17b9c0e744c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-5c1bcda91272|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] **uses** this entity · description · view = At each state, look forward to the rewards and successor states needed for the update. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e9f0cfd284bb|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-1e45af3be4d5|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-bootstrap-depth|Variable λ]] **uses** this entity · definition · scope = Changes the solution method, while discounting can change what return is being predicted. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c730bfdea067|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **uses** this entity · illustration · scope = Use n-step action-value returns at each leaf and reserve the last λ-tail weight for full return. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-b821ca276ace|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
