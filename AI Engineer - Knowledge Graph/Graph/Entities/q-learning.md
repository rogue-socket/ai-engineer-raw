---
type: kg-entity
kg_id: q-learning
entity_kind: process
aliases: ["Q-learning"]
tags: ["kg/process", "topic/reinforcement-learning"]
---
# Q-learning

Off-policy one-step control using the largest action value estimate in the successor state.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-38a0be71392f|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/maximization-bias|Maximization bias]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-3a292e4adc09|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-act|Take action under behavior policy]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-bfb062327f93|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-target|Compute max-action target]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-e2d124e4bdf5|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-update|Update the visited pair]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-ff04df8a6924|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γmaxₐQ(Sₜ₊₁,a)−Q(Sₜ,Aₜ)] · definition · equation = 6.8 · listing = Q-learning · behavior = Act using a policy derived from Q while estimating greedy target values. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-67af6f4087a2|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **has value** The backup branches to all actions at the sampled successor and maximizes over them. · description · diagram = Q-learning backup · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-6df189db9c7e|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-05ef0381cde4|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **subtype of** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-4dbddc34c5a8|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-2ad71be5d35c|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] **applies** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-802b3aec8441|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** this entity · reported · attribution = Chris Watkins · year = 1989 · scope = Combined temporal-difference learning, trial and error, and optimal control. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch01#^a-bd691df4a55d|Sutton and Barto · Introduction (PDF 23–44)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **compares** this entity · description · scope = Direct policy parameterization can express stochastic or continuous actions, and the gradient theorem does not require differentiating visitation. Baselines can reduce variance; critic methods can trade some bias for convenient and lower-variance updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-fe3d589759fb|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-1274516a0417|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch06#^a-06971f6b3a92|Sutton and Barto · Temporal-Difference Learning (PDF 141–162)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/watkins-q-lambda|Watkins’s Q(λ)]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-4b86934d0b56|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
