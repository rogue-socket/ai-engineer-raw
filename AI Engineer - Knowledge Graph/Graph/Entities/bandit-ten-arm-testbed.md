---
type: kg-entity
kg_id: bandit-ten-arm-testbed
entity_kind: experiment
aliases: ["Sutton and Barto 10-armed testbed"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/bandits"]
---
# Sutton and Barto 10-armed testbed

Averages 2,000 independently generated normal-reward bandit tasks using repeated steps per task.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-59a43942e523|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-daf9b8e1a79b|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-average-reward-baseline|Gradient bandit reward baseline]] · observation · figure = 2.5 · scope = When true values are shifted by +4, the mean baseline gives better optimal-arm rates than a zero baseline at α=.1 and .4. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-10267bd82331|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · observation · figure = 2.2 · metric = Mean reward and percent selecting the true best arm · result = Greedy rises quickly but can become stuck. ε=.1 has larger reward and optimal-arm frequency over the displayed horizon than ε=.01, which continues improving. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-58e7efacba70|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/optimistic-initial-values|Optimistic initial action values]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-3feb96feb425|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] · observation · figure = 2.4 · scope = UCB c=2 outperforms ε=.1 after its initial untried-arm phase in this test. The book asks why the spike at step 11 reverses. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-9a6622c1dec0|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** 10 arms per task · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-62094d54b72a|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** 2000 independent bandit tasks · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-ee4605dbba66|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **has value** q*(a) sampled independently from Normal(0,1); rewards sampled from Normal(q*(a),1) · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-a2e49a2cb329|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · observation · figure = 2.1 · scope = Ten true means independently sampled from N(0,1); each observed reward drawn from N(q*(Aₜ),1), in 2,000 independent problems with 1,000 steps each. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-14f629a287ee|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-parameter-comparison|Bandit parameter study]] **evaluates** this entity · observation · scope = Log-scale parameter sweep compares ε-greedy, optimistic actions, UCB and gradient bandit. Compare best performance and sensitivity; intermediate settings gave best first-1,000-step reward in the plotted study. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-18a6d47e4882|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-chapter|Sutton and Barto Chapter 2 on bandits]] **uses** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch02#^a-59f550baf6fe|Sutton and Barto · Multi-armed Bandits (PDF 45–68)]]
