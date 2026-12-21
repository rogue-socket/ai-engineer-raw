---
type: kg-entity
kg_id: rl-average-reward
entity_kind: metric
aliases: ["Average reward objective"]
tags: ["kg/metric", "topic/reinforcement-learning"]
---
# Average reward objective

Long-run rate of reward under a policy in the continuing setting.

## Outgoing

- **has value** r(π)=limₕ→∞h⁻¹Σₜ₌₁ʰEπ[Rₜ]=limₜ→∞Eπ[Rₜ]=Σₛ μ_π(s)Σₐπ(a∣s)Σₛ′,ᵣ p(s′,r∣s,a)r · definition · equations = 10.6–10.7 · condition = The limiting reward and stationary forms use the ergodicity assumptions specified in the text. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-0c7c9ab24142|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-steady-state-distribution|Stationary state distribution]] · definition · condition = For long-run policies using the policy’s steady-state distribution. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-308e5ba9fb6e|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] **has metric** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-064d959841bc|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient|Continuing reward-rate policy gradient]] **optimizes** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-21f5a562b096|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-e213e1a9143b|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discounted-continuing-limitation|State distribution issue for discounting in continuing approximation]] **supports** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-dcb010e45ceb|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **uses** this entity · definition · scope = The continuing algorithm box uses average reward and separate traces. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-afe459c25fc0|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
