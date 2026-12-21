---
type: kg-entity
kg_id: rl-bernoulli-logistic-actor
entity_kind: model
aliases: ["Bernoulli-logistic actor unit"]
tags: ["kg/model", "topic/reinforcement-learning"]
---
# Bernoulli-logistic actor unit

An illustrative actor whose binary action is sampled from a logistic policy.

## Outgoing

- **has value** π(1∣s,θ)=1−π(0∣s,θ)=1/(1+exp(−θᵀx(s))) · definition · equation = 15.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-46e76962b9ea|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-actor|Policy actor]] · description · scope = Neural network analogy, where the two actions can be interpreted as firing and not firing. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-c050a7d43c0c|Sutton and Barto · Neuroscience (PDF 399–442)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/shared-reward-team-learning|Shared-reward team learning]] **uses** this entity · description · scope = Units share a signal reflecting joint behavior, while each needs its contingent trace and variation. Williams showed gradient ascent for a multilayer arrangement under the policy-gradient conditions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-3e9f28be7071|Sutton and Barto · Neuroscience (PDF 399–442)]]
