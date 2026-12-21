---
type: kg-entity
kg_id: rl-thermal-soaring
entity_kind: experiment
aliases: ["Reinforcement learning for thermal soaring"]
tags: ["kg/experiment", "topic/reinforcement-learning", "topic/rl-case-studies"]
---
# Reinforcement learning for thermal soaring

Learns glider control in a simulated atmosphere with rising thermals and turbulence.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · reported · learning = Softmax action selection and aggregated features. Dense reward used wind velocity and acceleration. Reported maximum altitude gain at γ=0.99. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-abbc8e527b4b|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** Post-learning spiral gains height; pre-learning sample descends · reported · scope = Representative trajectories from the same starting point at shifted altitude scales. Vertical acceleration and differential lift/torque informed the learned policies and the comparison to bird behavior. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-374581960130|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **has value** h(s,a,θ)=[q̂(s,a,θ)−min_b q̂(s,b,θ)]/[τ(max_b q̂(s,b,θ)−min_b q̂(s,b,θ))] · definition · scope = Softmax preference uses normalized action values where the range is nonzero. The reported temperature is annealed from 2.0 to 0.2; α=.1 and γ=.98 for training. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-0283036f1581|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] · reported · scope = Simulated training used time-limited runs, with continuing control modeled through discounting. The book also cites a later field application. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-a16609c8e56e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-cb15593e208e|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring-state-aggregation|Thermal soaring state aggregation]] · reported · setup = Simulated turbulent one-kilometer cube, action choices changing bank and angle of attack independently, nine joint choices, measurements binned into positive high, negative high or small. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-aa2fe546db14|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
