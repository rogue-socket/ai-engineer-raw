---
type: kg-entity
kg_id: rl-general-value-function
entity_kind: concept
aliases: ["General value function"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# General value function

Expected accumulation of an arbitrary signal under a target policy and state-dependent continuation factors.

## Outgoing

- **has value** Sutton 1995a; Sutton et al. 2011; Modayil, White and Sutton 2013 · reported · scope = Early GVF identification and Ring's influential forecast thought experiment. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-e8fad530defe|Sutton and Barto · Frontiers (PDF 481–502)]]
- **has value** v_{π,γ,C}(s)=E[Σ_{k=t}^∞ (∏_{i=t+1}^k γ(Sᵢ)) Cₖ₊₁ ∣ Sₜ=s, Aₜ:∞∼π] · definition · equation = 17.1 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-c95e886dd641|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-cumulant|Cumulant signal]] · definition · scope = The signal may be sound, color, another prediction or another real-valued input. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-8f97844d2383|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-target-policy|Target policy]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-78204838a6d1|Sutton and Barto · Frontiers (PDF 481–502)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-discount|State-dependent discounting]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-cc81c7f8b271|Sutton and Barto · Frontiers (PDF 481–502)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-auxiliary-task|Auxiliary reinforcement-learning task]] **uses** this entity · proposal · mechanisms = Shared representation learning, anticipatory responses, and learning the state representation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-798975a23fa7|Sutton and Barto · Frontiers (PDF 481–502)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] **uses** this entity · proposal · construction = Use reward as the cumulant for the reward model. For each destination state use a termination-weighted indicator as the transition cumulant. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-6f309d95b341|Sutton and Barto · Frontiers (PDF 481–502)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pavlovian-control|Pavlovian control]] **uses** this entity · proposal · attribution = Modayil and Sutton 2014, using built-in responses triggered by learned predictions. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-ad488276bbf1|Sutton and Barto · Frontiers (PDF 481–502)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-frontiers|Sutton and Barto Chapter 17 on frontiers]] **contains** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch17#^a-713f70abeda4|Sutton and Barto · Frontiers (PDF 481–502)]]
