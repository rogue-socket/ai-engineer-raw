---
type: kg-entity
kg_id: rl-action-log-probability-gradient
entity_kind: concept
aliases: ["Action log-probability gradient"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Action log-probability gradient

The derivative of the log of the policy's probability or density of an observed action.

## Outgoing

- **has value** ∇ ln π(a∣s,θ)=x(s,a)−Σ_b π(b∣s,θ)x(s,b) · definition · equation = 13.9 · condition = Linear preferences with softmax. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-c282d10f2e26|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-06ebff7dca37|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-33cc2deab2d8|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gaussian-policy|Gaussian continuous-action policy]] **uses** this entity · description · scope = The density is normalized over continuous actions and does not give the probability of an exact single action. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-3da1ed03b6c0|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
