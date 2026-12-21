---
type: kg-entity
kg_id: sarsa
entity_kind: process
aliases: ["Sarsa"]
tags: ["kg/process", "topic/reinforcement-learning"]
---
# Sarsa

On-policy TD control using the sampled next action and its current estimated value.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-rl|On-policy reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-c7d0dd353a11|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick-next|Choose next action from the same policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-5ae595b3d057|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick|Choose action under the current policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-79925541e4d9|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-transition|Execute action and observe transition]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-6d7cf07bf69b|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-update|Update current state–action pair]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-d66fa2fa2236|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Choose an initial action and each successor action from the behavior policy derived from Q. Observe reward and successor state, update the current pair using the chosen successor pair, then carry that pair forward. · description · listing = Sarsa · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-491638f35c46|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Modified Connectionist Q-learning · reported · attribution = Rummery and Niranjan, 1994 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-785f065c7a35|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γQ(Sₜ₊₁,Aₜ₊₁)−Q(Sₜ,Aₜ)] · definition · equation = 6.7 · terminal = Successor action value is zero. · convergence = Usual diminishing step sizes, infinitely many visits to every pair, and a policy greedy in the limit. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-61910f2200fa|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-windy-gridworld|Windy gridworld]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-c302b4bef5b3|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-9941ad13ed1d|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **applies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-7ceeabb5d953|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **applies** this entity · reported · learning = Softmax action selection and aggregated features. Dense reward used wind velocity and acceleration. Reported maximum altitude gain at γ=0.99. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-abbc8e527b4b|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-59a2db6047f6|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-8ec12b401557|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-windy-gridworld|Windy gridworld]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-35efa3ab75b8|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-a01762b0b9c4|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] **applies** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-e4b7487074c1|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
