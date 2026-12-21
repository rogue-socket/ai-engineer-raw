---
type: kg-entity
kg_id: td-lambda
entity_kind: method
aliases: ["TD(λ)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# TD(λ)

Temporal-difference prediction with backward allocation of each TD error through an eligibility trace.

## Outgoing

- **has constraint** On-policy linear convergence under appropriate step-size conditions · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-e56fe5bee972|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Sutton 1984 and 1988; Tsitsiklis and Van Roy 1997 · reported · scope = Accumulating trace method and linear asymptotic error bound, respectively. The history also names several early convergence analyses. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-a8f4738ce414|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** VE(w_∞) ≤ [(1−γλ)/(1−γ)] min_w VE(w) · definition · equation = 12.8 · scope = On-policy linear function approximation, continuing discounted case, and usual step-size conditions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-ffa2b2424a09|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** δₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · equations = 12.6 and 12.7 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-63581e65dad2|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = At λ=1 traces preserve the discount. The online algorithm can learn before episode end and apply to discounted continuing tasks. Intermediate λ can balance speed, compute cost and imperfect state representations. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-d693d4be5b7c|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · description · condition = λ = 0 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-3946a580df28|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] · reported · history = The first semi-gradient example was linear TD(λ), Sutton 1988; the book distinguishes subsequent action-value importance-sampling forms attributed to Precup, Sutton and Singh 2000. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11-cont#^a-33e35d116849|Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-d83c3a16767b|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-accumulating-trace|Accumulating trace]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-166a37e51c96|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-forward-backward-views|Forward and backward views of learning updates]] · description · backward view = A current error acts through the fading eligibility of the preceding states or features. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c4e05cc0f8fd|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8909ec86f9c0|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/htd-lambda|HTD(λ)]] **implements** this entity · definition · condition = Identical behavior and target policy imply ratio one and equal traces, so the correction vanishes. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-79687e5954ba|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-trace-random-walk-comparison|TD(λ) and offline λ-return random walk comparison]] **compares** this entity · observation · metric = RMS error at episode end across the first ten episodes. · observation = Near-identical below the optimal step size; TD(λ) had higher error at large α. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-b72c3b0fa8c0|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-conditioning-model|TD model of classical conditioning]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-737390878309|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **applies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-8c5baf1ce621|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
