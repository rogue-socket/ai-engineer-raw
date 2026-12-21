---
type: kg-entity
kg_id: rl-discounted-continuing-limitation
entity_kind: problem
aliases: ["State distribution issue for discounting in continuing approximation"]
tags: ["kg/problem", "topic/reinforcement-learning"]
---
# State distribution issue for discounting in continuing approximation

In a stream of ongoing states, distinguishing decisions by time from an artificial start lacks a stable interpretation.

## Outgoing

- **has constraint** With function approximation, single-state discounted value improvement can fail to improve the policy overall. · description · scope = With function approximation local discounted improvement can fail to yield policy-level improvement. Averaging discounted values under each policy's own stationary distribution gives the same ordering as average reward. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-58ca9eaab2dc|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **has value** J(π)=Σₛ μ_π(s)vᵞ_π(s)=r(π)+γJ(π)=r(π)/(1−γ) · definition · result = Under stationary weighting the discounted objective orders policies the same way as average reward. · reason = Stationarity leaves the successor-state weighted value unchanged. Shared weights can undermine local policy improvement. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-651291c41446|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-dcb010e45ceb|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-control|Sutton and Barto Chapter 10 on approximate control]] **warns about** this entity · description · scope = Authors motivate average reward for continuing approximation; distinguish that from episodic discounting. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch10#^a-29708a90e36e|Sutton and Barto · On-policy Control with Approximation (PDF 265–278)]]
