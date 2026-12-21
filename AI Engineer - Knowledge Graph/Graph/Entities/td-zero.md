---
type: kg-entity
kg_id: td-zero
entity_kind: method
aliases: ["TD(0)"]
tags: ["kg/method", "topic/reinforcement-learning"]
---
# TD(0)

Update state value after one sampled transition using an observed reward and bootstrap estimate.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-db8b266e2c0b|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] · description · scope = Batch prediction from fixed experience; different target than minimizing squared observed returns in MC. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-03d719c1da78|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Initialize terminal value to 0. In each episode initialize S, choose A under π, observe R,S′, update V(S) toward R+γV(S′), and move S to S′ until terminal. · description · listing = Tabular TD(0) · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-74d850343692|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** TD has no model prerequisite and can update online before termination. Tabular TD(0) converges under the stated sampling and step-size conditions. The chapter gives empirical comparisons and treats relative speed as problem dependent. · description · section = 6.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-47dd25b66f71|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** The backup diagram has a sampled action and sampled successor state feeding the predecessor state’s estimate, with one reward and the successor’s estimated value. · description · diagram = TD(0) backup · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-3d2a9af0e408|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** V(S(t)) ← V(S(t)) + αδ(t) · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-01693a60bba2|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** V(Sₜ) ← V(Sₜ)+α[Rₜ₊₁+γV(Sₜ₊₁)−V(Sₜ)] · definition · equation = 6.2 · timing = Update immediately after the successor and reward are observed. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9baf484b468a|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-50d27d67dfcf|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-c0431cf6b576|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-td-simulation|Temporal-difference dopamine simulation]] **uses** this entity · description · comparison = Positive initial reward errors shift toward earliest predictors with learning; omitted rewards can produce negative errors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-e9e80fa2bee5|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** this entity · reported · attribution = The authors cite Ian Witten’s published adaptive controller as an early tabular TD(0) algorithm. · publication year = 1977 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-90bd289cc45b|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **compares** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-eb376dc51e84|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **compares** this entity · illustration · prediction = TD revises leave-office estimates when a traffic jam raises the estimated time remaining. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-07be11a966ab|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-random-walk|Sutton and Barto random walk prediction comparison]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-14a659907206|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **implements** this entity · description · condition = λ = 0 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-3946a580df28|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
