---
type: kg-entity
kg_id: rl-differential-return
entity_kind: concept
aliases: ["Differential return"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Differential return

Future reward relative to the policy's long-run average rate.

## Outgoing

- **has value** Gₜ=Σₖ₌₁^∞[Rₜ₊ₖ−r(π)] · definition · equation = 10.9 · meaning = Center by the policy’s long-run reward rate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-72276eee26af|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** In the Bellman equations, replace r by r−r(π) for prediction, add the un-discounted expected successor value, and for optimality use the maximum achievable average reward and the greedy successor contribution. · description · scope = Differential Bellman prediction and optimality equations · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-ada231af4c84|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-e213e1a9143b|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-nstep-sarsa|Differential semi-gradient n-step Sarsa]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-8514e87ffd63|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-6cd49728e9e6|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **uses** this entity · description · scope = Continuing reward-rate variant uses a running reward baseline with differential TD error. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-d769cb3d2cbd|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
