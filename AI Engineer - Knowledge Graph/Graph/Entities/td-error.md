---
type: kg-entity
kg_id: td-error
entity_kind: concept
aliases: ["Temporal-difference error"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Temporal-difference error

Target minus current prediction on the sampled transition.

## Outgoing

- **has constraint** δₜ is available only at time t+1, when next reward and state have been observed. · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-aed3e39288ad|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** δ(t) = R(t+1) + γV(S(t+1)) − V(S(t)) · definition · condition = Use the corresponding current estimates; set terminal state value to zero. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-5b7dd2deb683|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** δₜ₋₁ = Rₜ + γV(Sₜ) − V(Sₜ₋₁) · definition · scope = This is the TD error available at time t under the book’s indexing. Some neuroscience papers label it δₜ. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-8789dfdba23d|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reinforcement-signal|Reinforcement signal]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-54041dcd31da|Sutton and Barto · Psychology (PDF 361–398)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-prediction-error|Reward prediction error]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-94e28b1f17fb|Sutton and Barto · Neuroscience (PDF 399–442)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-rpe-hypothesis|Dopamine reward prediction error hypothesis]] **uses** this entity · hypothesis · scope = The comparison is to deviations from baseline firing in the studied dopamine cells, rather than to absolute firing rate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-c68a4f711bac|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **uses** this entity · description · scope = Use centered TD error including the change in assessed value, rather than centering the immediate reward alone, to update the running reward rate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-4946bf9fdebe|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-td-error|Mean square TD error]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch11#^a-e9c3a2e0c25b|Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-redish-addiction-model|Redish's TD model of addictive behavior]] **uses** this entity · hypothesis · caveat = The textbook presents a simplified model, with multiple empirical and mechanistic limitations. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-3f5ca5748dce|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-error-telescoping|Return error as a sum of TD errors]] **uses** this entity · definition · condition = Fixed value estimates and zero terminal value · scope = With online changes the simple identity is approximate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-ac777dcd73ef|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-8909ec86f9c0|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-c0431cf6b576|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
