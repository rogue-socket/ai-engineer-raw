---
type: kg-source
kg_id: sutton-barto-rlbook-ch08
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: c155d12415034535ecad8e1c1e018f7b96fe7272c086e8a915c94f4758703738
summary_sha256: 2c5bdec3e49f0271167d428cbb21a63c65c278d78583ff014592a8da1ba1e081
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-planning", "topic/rl-environments"]
source_url: null
published: "2018"
---
# Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=181|PDF pages 181–216]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-19e64f309a58
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · definition · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r09|r09]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] ^a-481bc14465ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-distribution-model|Distribution model]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · definition · [[#Evidence r07|r07]] [[#Evidence r471|r471]] ^a-214e249d19f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · definition · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r471|r471]] ^a-ec2bbf6b3de1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-backup|Sampled reinforcement learning backup]] · description · [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] ^a-c6adda9013de
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · description · [[#Evidence r28|r28]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r62|r62]] [[#Evidence r66|r66]] ^a-7b2c442a0496
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-direct-learning|Direct reinforcement learning]] · description · [[#Evidence r34|r34]] [[#Evidence r37|r37]] [[#Evidence r108|r108]] ^a-0445edf91550
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-fit-model|Update the transition model]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-learning|Model learning]] · description · [[#Evidence r34|r34]] [[#Evidence r37|r37]] [[#Evidence r66|r66]] ^a-3c375371a830
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · description · [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r66|r66]] ^a-679001fc86a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · [[#Evidence r66|r66]] [[#Evidence r108|r108]] ^a-2ad71be5d35c
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · [[#Evidence r66|r66]] [[#Evidence r108|r108]] ^a-802b3aec8441
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dyna-maze|Sutton and Barto Dyna maze experiment]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · reported · [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r105|r105]] ^a-d14bfa38a120
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q-plus|Dyna-Q+]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · scope = Blocking and shortcut experiments illustrate repairing an inaccurate or outdated model. · [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r114|r114]] [[#Evidence r128|r128]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] ^a-e155cc6b362a
- [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · description · mechanism = Prioritize predecessor updates by estimated impact; model can store empirical counts in stochastic settings. · [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r196|r196]] [[#Evidence r199|r199]] [[#Evidence r201|r201]] ^a-d496cd13edf2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-backup|Expected reinforcement learning backup]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-distribution-model|Distribution model]] · definition · [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r239|r239]] [[#Evidence r258|r258]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r282|r282]] ^a-2a4a1e0f7a97
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-backup|Sampled reinforcement learning backup]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · description · [[#Evidence r200|r200]] [[#Evidence r239|r239]] [[#Evidence r263|r263]] [[#Evidence r284|r284]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] ^a-7551e2ccd9b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trajectory-sampling|Trajectory sampling in planning]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · description · [[#Evidence r308|r308]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r320|r320]] [[#Evidence r335|r335]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r360|r360]] ^a-cb98c9e3278f
- [[AI Engineer - Knowledge Graph/Graph/Entities/real-time-dynamic-programming|Real-time dynamic programming]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/asynchronous-rl-dp|Asynchronous dynamic programming]] · definition · [[#Evidence r365|r365]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r386|r386]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] ^a-9921d86c87d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] · definition · [[#Evidence r398|r398]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] ^a-937b13923611
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-heuristic-search|Heuristic search for action choice]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · definition · [[#Evidence r406|r406]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r426|r426]] ^a-ec1539986f54
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · definition · [[#Evidence r427|r427]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] ^a-8e6aaa3add02
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · scope = Uses sampled cumulative rewards from a base policy for local action comparison. · [[#Evidence r431|r431]] [[#Evidence r432|r432]] ^a-667bef4e5243
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · definition · [[#Evidence r440|r440]] [[#Evidence r442|r442]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r453|r453]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] ^a-9ff95ddc2ce5
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] · definition · [[#Evidence r442|r442]] [[#Evidence r447|r447]] [[#Evidence r468|r468]] ^a-d890fa65aa7d
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · [[#Evidence r446|r446]] [[#Evidence r463|r463]] ^a-e62aaf073d40
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · description · [[#Evidence r462|r462]] ^a-748d56df9522
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-backup|Expected reinforcement learning backup]] · description · [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r502|r502]] [[#Evidence r508|r508]] [[#Evidence r514|r514]] ^a-ca91194f7e83
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-real-step|Take action and observe a real transition]] · description · [[#Evidence r66|r66]] ^a-7c08c0620759
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] · description · [[#Evidence r34|r34]] [[#Evidence r66|r66]] ^a-22c7dc7a6bb5
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-fit-model|Update the transition model]] · description · [[#Evidence r34|r34]] [[#Evidence r66|r66]] ^a-34601956eff5
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] · description · [[#Evidence r48|r48]] [[#Evidence r66|r66]] ^a-acb234e4e475
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-real-step|Take action and observe a real transition]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[#Evidence r66|r66]] ^a-eaf5841e7520
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-direct-update|Update values from real experience]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-fit-model|Update the transition model]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[#Evidence r66|r66]] ^a-02dcfbe8e386
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-fit-model|Update the transition model]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · [[#Evidence r48|r48]] [[#Evidence r66|r66]] ^a-15c418479af1
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-planning-step|Sample previously seen pair and simulate]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-real-step|Take action and observe a real transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · condition = After the allocated planning updates, return to acting in the environment. · [[#Evidence r66|r66]] ^a-55f1f7b44f2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] · description · [[#Evidence r453|r453]] [[#Evidence r463|r463]] ^a-0ac976ddc173
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-expand|Expand selected leaf when allowed]] · description · [[#Evidence r459|r459]] ^a-e665f9707582
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-simulate|Simulate from selected state using a rollout policy]] · description · [[#Evidence r447|r447]] [[#Evidence r453|r453]] ^a-490968b25cd5
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] · description · [[#Evidence r462|r462]] ^a-a9febafaa479
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-act|Select the real action at the root]] · description · [[#Evidence r453|r453]] [[#Evidence r463|r463]] ^a-6f45787e4128
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-expand|Expand selected leaf when allowed]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[#Evidence r453|r453]] [[#Evidence r459|r459]] ^a-0e531478f040
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-expand|Expand selected leaf when allowed]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-simulate|Simulate from selected state using a rollout policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[#Evidence r453|r453]] [[#Evidence r459|r459]] ^a-58d2e0857efb
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-simulate|Simulate from selected state using a rollout policy]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · [[#Evidence r462|r462]] ^a-76413ddd1710
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-act|Select the real action at the root]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · condition = Decision-time budget or planning stopping rule is reached. · [[#Evidence r463|r463]] ^a-03da8f87cc52
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · condition = Budget remains; begin another iteration at the root. · [[#Evidence r463|r463]] ^a-51ffa6304d48
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blocking-maze|Blocking maze]] · illustration · [[#Evidence r114|r114]] ^a-7d3c0e525186
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blocking-maze|Blocking maze]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · observation · change = Original short path is blocked after 1000 time steps · [[#Evidence r114|r114]] ^a-79b55c9c4014
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blocking-maze|Blocking maze]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q-plus|Dyna-Q+]] · observation · outcome = Both agents pause in cumulative reward and eventually find the new route · [[#Evidence r114|r114]] ^a-f304bdece584
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-shortcut-maze|Shortcut maze]] · illustration · [[#Evidence r140|r140]] ^a-a37e28641d3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-shortcut-maze|Shortcut maze]] · observation · condition = The shorter path opens after 3000 steps, without disturbing the known path · outcome = Regular Dyna-Q never switched to the shortcut in the reported test · [[#Evidence r140|r140]] ^a-11d819aa7bde
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sweeping-maze-test|Prioritized sweeping maze comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] · observation · [[#Evidence r191|r191]] ^a-a3302767ece1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sweeping-maze-test|Prioritized sweeping maze comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] · observation · condition = Both systems make at most five updates per environmental interaction · [[#Evidence r191|r191]] ^a-02814896f401
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · common structure = Incremental updates to value functions support improvements to behavior both from modeled and from actual experience. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r14|r14]] [[#Evidence r472|r472]] [[#Evidence r481|r481]] ^a-e292abb65236
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-random-sample-q-planning|Random-sample Q-planning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · description · [[#Evidence r22|r22]] [[#Evidence r45|r45]] ^a-4c961794340a
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-random-sample-q-planning|Random-sample Q-planning]] · description · scope = Act, learn directly, update the model, and plan interleaved. The conceptual processes can operate concurrently. · [[#Evidence r27|r27]] [[#Evidence r30|r30]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r63|r63]] ^a-5e2d9d4161e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-model-error|Planning model error]] · description · conditions = An overly optimistic wrong model may be disproven during exploitation. A previously adequate model may never lead to a new shortcut. · [[#Evidence r113|r113]] [[#Evidence r115|r115]] ^a-be161f18a129
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q-plus|Dyna-Q+]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-model-error|Planning model error]] · description · mechanism = Admit untried actions to planning, initialized as zero-reward self-transitions before adding the exploration bonus. · [[#Evidence r158|r158]] ^a-f929925c8964
- [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · description · priority = Spend planning effort on predecessors with promising value changes instead of uniformly picking already observed pairs. · [[#Evidence r157|r157]] [[#Evidence r161|r161]] [[#Evidence r164|r164]] ^a-1306988ce96a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-backup|Sampled reinforcement learning backup]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-backup|Expected reinforcement learning backup]] · description · tradeoff = A full expected update removes sampling error but costs more at large branching factor. A sample can be completed within a smaller fixed budget. · [[#Evidence r259|r259]] [[#Evidence r283|r283]] ^a-9a2e1c8a5a0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trajectory-sampling|Trajectory sampling in planning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] · description · tradeoff = Concentrates effort on likely states, with possible overinvestment in repeatedly traversed areas. · [[#Evidence r309|r309]] [[#Evidence r315|r315]] [[#Evidence r317|r317]] [[#Evidence r357|r357]] ^a-0bc2b5079ef1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] **has constraint** More expensive rollout policies can reduce the number of simulated trajectories that fit the decision-time budget. · description · [[#Evidence r435|r435]] ^a-9f5356110c09
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = At each real decision, collect complete or truncated simulated trajectories from the current root and use their returns to update the tree. · [[#Evidence r443|r443]] [[#Evidence r458|r458]] [[#Evidence r460|r460]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r537|r537]] ^a-eb1688ac3915
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning|Planning in reinforcement learning]] **has value** A model generates predictions or simulated transitions. State-space planning uses those experiences for value backups and derives a policy from the resulting values. Plan-space methods operate on candidates such as plans. · description · diagram = Model, experience, backup, value, policy · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] ^a-166429563964
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-random-sample-q-planning|Random-sample Q-planning]] **has value** Sample a state–action pair S,A, obtain (R,S′) from the model, then Q(S,A) ← Q(S,A)+α[R+γmaxₐQ(S′,a)−Q(S,A)]. · definition · listing = Random-sample one-step tabular Q-planning · [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r31|r31]] ^a-aa8687d55db8
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has value** Act using the current policy, update from the real transition, train the model on it, and use the model for additional simulated updates. Search control chooses the simulated starting pairs. The feedback diagrams distinguish the real and simulated pathways feeding the same value function. · description · figure = 8.1 · [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] ^a-55660ab4bc9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **has value** Each real step chooses ε-greedily, takes the action, updates Q toward the real one-step Q target and stores reward and successor in the deterministic model. Repeat n times by uniformly sampling a previously seen state then a previously taken action there, retrieving the model transition and applying the same update. · description · listing = Tabular Dyna-Q · [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r81|r81]] ^a-83be5966ff31
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dyna-maze|Sutton and Barto Dyna maze experiment]] **has value** In a 47-state maze with four deterministic moves, transitions into the goal yield +1 and others 0, with γ=.95, α=.1, ε=.1, and Q=0 initially. Across 30 runs, n=0,5,50 reach near-optimal performance after about 25,5,3 episodes respectively. In the second episode planning has already propagated useful values far from the goal. · illustration · example = 8.1 · figures = 8.2–8.3 · [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r108|r108]] ^a-f7b9eff8acf8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-exercises|Planning and learning exercises]] **has value** Compare multi-step bootstrapping with one-step direct RL and with Dyna in the maze. · description · exercise = 8.1 · [[#Evidence r109|r109]] [[#Evidence r110|r110]] ^a-d2e2267c35b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blocking-maze|Blocking maze]] **has value** At step 1000, a barrier blocks the formerly short route and opens a passage on the other side. The cumulative-reward curves show a flat period while the agents find the new route. Dyna-Q+ recovers sooner and draws more reward. · illustration · example = 8.2 · figure = 8.4 · [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r142|r142]] ^a-d4a07e4e42cd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-shortcut-maze|Shortcut maze]] **has value** At step 3000 a shorter route opens on the right without invalidating the existing left route. Ordinary Dyna-Q keeps using the old path. Dyna-Q+ discovers the shortcut. · illustration · example = 8.3 · figure = 8.5 · [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] ^a-ab8382af49a0
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q-plus|Dyna-Q+]] **has value** For a modeled action last tried τ steps ago, the planning reward adds κ√τ. At newly seen states the model can also represent actions never tried as self-transitions with zero reward. The bonus rewards checking stale model predictions. · description · condition = Exploration bonus used for simulated updates. · [[#Evidence r146|r146]] [[#Evidence r158|r158]] ^a-e3d488cb4482
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-exercises|Planning and learning exercises]] **has value** Explain performance before the model changes and late narrowing of the curves, test a bonus only in action selection, and adapt the model to stochastic and changing environments. · description · exercises = 8.2–8.5 · [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r159|r159]] ^a-6e5906250d4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] **has value** After a surprising transition, back up its value and expand the search backward to its modeled predecessors. Queue a pair whenever its absolute one-step update error exceeds θ. Pop the highest priority pair and recompute the priorities of its predecessors after updating it. · description · listing = Prioritized sweeping for a deterministic environment · [[#Evidence r157|r157]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r194|r194]] ^a-10dd762ae891
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sweeping-maze-test|Prioritized sweeping maze comparison]] **has value** Dyna-Q and prioritized sweeping each use at most five updates per interaction across mazes of increasing resolution. Prioritized sweeping needs roughly five to ten times fewer updates in this family to get an optimal solution. · illustration · example = 8.4 · [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r194|r194]] ^a-a9852b8594d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] **has value** For stochastic dynamics one can track transition counts and take a full expected backup. Computing per-transition probability-weighted small backups allows finer control of where computation is spent. Forward prioritization instead emphasizes states reachable from the current policy or state. · description · extension = Stochastic and forward-focused planning · [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] ^a-bd31a6032e97
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rod-maneuvering|Prioritized sweeping for rod maneuvering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/prioritized-sweeping|Prioritized sweeping]] · illustration · example = 8.5 · [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r202|r202]] ^a-6b8b64b9e973
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rod-maneuvering|Prioritized sweeping for rod maneuvering]] **has value** The figure shows a shortest sequence around obstacles with translations and 10° rotations. The deterministic task has 20×20 positions, 36 angles, 14,400 potential states, and four listed actions. · illustration · example = 8.5 · [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r202|r202]] ^a-915567091555
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-backup|Expected reinforcement learning backup]] **has value** Figure 8.6 compares expected policy evaluation with TD(0), q-policy evaluation with Sarsa, and q-value iteration with Q-learning, and shows state-value iteration for state-optimal values. Branching can occur at actions, successor transitions, and the successor’s actions. · description · figure = 8.6 · [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] ^a-fc4b1f5e4908
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-backup|Expected reinforcement learning backup]] **has value** Q(s,a) ← Σₛ′,ᵣ p̂(s′,r∣s,a)[r+γmaxₐ′Q(s′,a′)] · definition · equation = 8.1 · [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] ^a-95686c18244a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-backup|Sampled reinforcement learning backup]] **has value** Q(s,a) ← Q(s,a)+α[R+γmaxₐ′Q(S′,a′)−Q(s,a)] · definition · equation = 8.2 · condition = Draw the successor and reward from the model. · [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] ^a-cf83f8dbf314
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-backup|Sampled reinforcement learning backup]] **has value** The simulated comparison has b equiprobable successors. One expected update costs b successor computations, while after t samples the depicted normalized RMS term is √[(b−1)/(bt)]. Sampling is particularly competitive when b is large and updates can be spread across many pairs. · description · figure = 8.7 · [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r310|r310]] ^a-017709bf31a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-exercises|Planning and learning exercises]] **has value** Assess how highly skewed successor probabilities change the computation tradeoff between expected and sample updates. · description · exercise = 8.6 · [[#Evidence r307|r307]] ^a-12ec9989f630
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trajectory-sampling|Trajectory sampling in planning]] **has value** Uniform expected updates sweep all pairs, while on-policy sampling follows trajectories and visits the states emphasized by the policy. In the comparison, updates themselves remain expected, isolating where the updates occur. · description · section = 8.6 · [[#Evidence r309|r309]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r320|r320]] ^a-f5be19f79143
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trajectory-sampling|Trajectory sampling in planning]] **has value** The model uses two actions, b equally likely random successors for each pair, .1 probability of termination, and Gaussian rewards of mean 0 and variance 1. Figure 8.8 evaluates greedy start-state value against expected-backup count, with ε=.1 rollouts. On-policy planning leads initially, especially at b=1 and with 10,000 states, while uniform sweeps sometimes catch up or do better late. · illustration · figure = 8.8 · [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r360|r360]] ^a-5b8ba3bca411
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-exercises|Planning and learning exercises]] **has value** Explain nonmonotone start-state value under uniform sweeps and rerun the large-task comparison with sample updates and varied step sizes. · description · exercises = 8.7–8.8 · [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] ^a-9cbec6047e6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/real-time-dynamic-programming|Real-time dynamic programming]] **has value** Update the visited state with the expected value-iteration backup and select a greedy action along a real or simulated trajectory. A relevant state is reachable from the start set under some optimal policy. An optimal partial policy specifies optimal decisions on that set. · description · diagram = Start, relevant, and irrelevant states · [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] ^a-8ff465c1d20e
- [[AI Engineer - Knowledge Graph/Graph/Entities/real-time-dynamic-programming|Real-time dynamic programming]] **has value** For undiscounted stochastic optimal paths, the stated probability-one convergence result assumes absorbing zero-value goals, a policy reaching a goal almost surely from every start, strictly negative rewards on non-goal transitions, and initial estimates at least as large as the optimal values. Each episode starts within the designated start set. · description · result = Convergence on relevant states · [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] ^a-01ea07c64d1a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rtpd-racetrack|RTDP racetrack experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/real-time-dynamic-programming|Real-time dynamic programming]] · illustration · example = 8.6 · [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] ^a-fa56aff97334
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rtpd-racetrack|RTDP racetrack experiment]] **has value** Of 9,115 reachable states, about 599 are relevant. Across 25 runs, DP averages 28 sweeps and 252,784 updates, RTDP averages 4,000 episodes and 127,600 updates. Both yield roughly 14–15 steps to finish. RTDP leaves 3.18% of states entirely unupdated and can be interrupted to use its current policy. · illustration · example = 8.6 · [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r400|r400]] ^a-779df3386287
- [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] **has value** Background planning stores improving global estimates or policy parameters. Decision-time planning simulates from the present state, spends computation on its candidate actions, and can discard the temporary values after acting. · description · section = 8.8 · [[#Evidence r399|r399]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] ^a-5dad51a02762
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-heuristic-search|Heuristic search for action choice]] **has value** Apply a heuristic value estimate at leaf states and back up the values to decide at the root. Figure 8.9 shows a selective depth-first order of ten local one-step backups. More lookahead concentrates updates on likely downstream states and can improve decision quality. · description · figure = 8.9 · [[#Evidence r407|r407]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r429|r429]] ^a-3206dd630a4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] **has value** For each candidate first action from the present state, average returns of simulated trajectories generated thereafter by a rollout policy. Act using the highest estimated rollout value and repeat from the next state. Accuracy, simulation cost and the strength of the rollout policy trade off. · description · section = 8.10 · [[#Evidence r428|r428]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] ^a-1516eee22af8
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has value** The tree policy balances trying unexplored actions and extending actions with high estimated returns, for example via UCB. Below the frontier, choose actions using a cheaper rollout policy. The tree is rooted at the current state and can retain useful estimates for the next decision. · description · figure = 8.10 · [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r456|r456]] ^a-08847ccb9199
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-select|Select descent through the current tree]] **has value** Follow the tree policy from the root to a leaf. · description · section = 8.11 · [[#Evidence r458|r458]] ^a-7f0e0aa4ee1e
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-expand|Expand selected leaf when allowed]] **has value** Optionally add a successor node and its action edge. · description · section = 8.11 · [[#Evidence r459|r459]] ^a-5f0981c82d27
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-simulate|Simulate from selected state using a rollout policy]] **has value** Simulate the remainder from the selected frontier using the rollout policy. · description · section = 8.11 · [[#Evidence r460|r460]] [[#Evidence r461|r461]] ^a-1d3cdbf0687a
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-backup|Back up simulated return]] **has value** Use the simulated return to update the action-value averages on the traversed tree edges. · description · section = 8.11 · [[#Evidence r462|r462]] ^a-22a1a081a8e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/mcts-act|Select the real action at the root]] **has value** Repeat within the time budget and select an action at the root, often using the highest visit count. · description · section = 8.11 · [[#Evidence r463|r463]] ^a-a31f832a9993
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] **has value** The chapter links the method to computer Go, Monte Carlo control and heuristic search. Branching search control adapts to observed returns rather than extending all continuations to equal depth. · description · section = 8.11 · [[#Evidence r457|r457]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] ^a-fc0947c97381
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **has value** Planning uses a model, learning uses real observations, and Dyna uses both. Small backups improve incremental use of computation. Backward and forward focus control which states or actions are updated. · description · section = 8.12 summary · [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] ^a-ed7fb21216c8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-backup-design|Dimensions of tabular backup design]] **has value** Width ranges from sampled to expected backups, depth ranges from one-step to full trajectories. The four extremes illustrated are TD, DP, Monte Carlo, and exhaustive search. Intermediate settings include truncated heuristic search and methods mixing samples with expectations. · description · figure = 8.11 · [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r493|r493]] [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r500|r500]] ^a-8b34dc6cbb77
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-backup-design|Dimensions of tabular backup design]] **has value** The additional dimensions are on/off-policy learning, return definition, action versus state values, exploration, synchronous versus asynchronous scheduling, real/simulated experience, location and timing of updates, memory, and degree of function approximation. · description · section = 8.13 summary · [[#Evidence r499|r499]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] [[#Evidence r520|r520]] ^a-b34b820d5083
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-history|Planning chapter historical notes]] **has value** The notes trace planning to work by Sutton, Barto and collaborators, direct and indirect methods to adaptive control, and prioritized sweeping independently to Moore–Atkeson and Peng–Williams. They discuss optimistic exploration, sample backup analyses, and the relationship of RTDP to Korf’s LRTA* and asynchronous DP. · reported · record = Sections 8.1–8.7 bibliography · [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] [[#Evidence r527|r527]] [[#Evidence r528|r528]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] ^a-9abce743e6f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-history|Planning chapter historical notes]] **has value** The notes cite Russell–Norvig and Korf for heuristic search, Abramson’s expected-outcome model and backgammon for rollout methods, and Coulom and Kocsis–Szepesvári for MCTS and UCT. · reported · record = Sections 8.9–8.11 bibliography · [[#Evidence r535|r535]] [[#Evidence r536|r536]] [[#Evidence r537|r537]] ^a-8c799bd019f2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-backup-design|Dimensions of tabular backup design]] · description · [[#Evidence r479|r479]] [[#Evidence r482|r482]] [[#Evidence r495|r495]] ^a-4dc961b1668b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-chapter|Sutton and Barto Chapter 8 on planning and learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-planning-exercises|Planning and learning exercises]] · description · [[#Evidence r109|r109]] [[#Evidence r307|r307]] ^a-9ba6cf0d0e6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rtpd-racetrack|RTDP racetrack experiment]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trajectory-sampling|Trajectory sampling in planning]] · description · [[#Evidence r391|r391]] [[#Evidence r394|r394]] ^a-3b05bd30aaac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-rtpd-racetrack|RTDP racetrack experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-racetrack|Racetrack task]] · description · [[#Evidence r386|r386]] [[#Evidence r388|r388]] ^a-f1c947541ef0

## Coverage

- r01 · Raw 5–7 · PDF page 181 · book page 159 · b01 · [[#Evidence r01|evidence]] for [[#^a-19e64f309a58|a-19e64f309a58]]
- r02 · Raw 11–14 · PDF page 181 · book page 159 · b02 · navigation · Chapter or section heading.
- r03 · Raw 18–33 · PDF page 181 · book page 159 · b03 · [[#Evidence r03|evidence]] for [[#^a-19e64f309a58|a-19e64f309a58]]
- r04 · Raw 37–40 · PDF page 181 · book page 159 · b04 · [[#Evidence r04|evidence]] for [[#^a-481bc14465ee|a-481bc14465ee]]
- r05 · Raw 44–54 · PDF page 181 · book page 159 · b05 · [[#Evidence r05|evidence]] for [[#^a-481bc14465ee|a-481bc14465ee]]
- r06 · Raw 58–61 · PDF page 182 · book page 160 · b01 · navigation · Running heading or folio retained at its original page.
- r07 · Raw 65–74 · PDF page 182 · book page 160 · b02 · [[#Evidence r07|evidence]] for [[#^a-214e249d19f7|a-214e249d19f7]] [[#^a-ec2bbf6b3de1|a-ec2bbf6b3de1]] [[#^a-166429563964|a-166429563964]]
- r08 · Raw 78–85 · PDF page 182 · book page 160 · b03 · [[#Evidence r08|evidence]] for [[#^a-ec2bbf6b3de1|a-ec2bbf6b3de1]] [[#^a-166429563964|a-166429563964]]
- r09 · Raw 89–93 · PDF page 182 · book page 160 · b04 · [[#Evidence r09|evidence]] for [[#^a-481bc14465ee|a-481bc14465ee]] [[#^a-166429563964|a-166429563964]]
- r10 · Raw 97–101 · PDF page 182 · book page 160 · b05 · [[#Evidence r10|evidence]] for [[#^a-166429563964|a-166429563964]]
- r11 · Raw 105–118 · PDF page 182 · book page 160 · b06 · [[#Evidence r11|evidence]] for [[#^a-e292abb65236|a-e292abb65236]] [[#^a-166429563964|a-166429563964]]
- r12 · Raw 122–130 · PDF page 182 · book page 160 · b07 · [[#Evidence r12|evidence]] for [[#^a-e292abb65236|a-e292abb65236]] [[#^a-166429563964|a-166429563964]]
- r13 · Raw 134–143 · PDF page 182 · book page 160 · b08 · [[#Evidence r13|evidence]] for [[#^a-166429563964|a-166429563964]]
- r14 · Raw 147–151 · PDF page 182 · book page 160 · b09 · [[#Evidence r14|evidence]] for [[#^a-e292abb65236|a-e292abb65236]] [[#^a-166429563964|a-166429563964]]
- r15 · Raw 155–155 · PDF page 182 · book page 160 · visual evidence · [[#Evidence r15|evidence]] for [[#^a-166429563964|a-166429563964]]
- r16 · Raw 159–162 · PDF page 183 · book page 161 · b01 · navigation · Running heading or folio retained at its original page.
- r17 · Raw 166–171 · PDF page 183 · book page 161 · b02 · [[#Evidence r17|evidence]] for [[#^a-c6adda9013de|a-c6adda9013de]] [[#^a-166429563964|a-166429563964]]
- r18 · Raw 175–190 · PDF page 183 · book page 161 · b03 · [[#Evidence r18|evidence]] for [[#^a-c6adda9013de|a-c6adda9013de]] [[#^a-166429563964|a-166429563964]]
- r19 · Raw 194–198 · PDF page 183 · book page 161 · b04 · [[#Evidence r19|evidence]] for [[#^a-c6adda9013de|a-c6adda9013de]] [[#^a-166429563964|a-166429563964]]
- r20 · Raw 202–204 · PDF page 183 · book page 161 · b05 · [[#Evidence r20|evidence]] for [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r21 · Raw 208–210 · PDF page 183 · book page 161 · b06 · [[#Evidence r21|evidence]] for [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r22 · Raw 214–218 · PDF page 183 · book page 161 · b07 · [[#Evidence r22|evidence]] for [[#^a-4c961794340a|a-4c961794340a]] [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r23 · Raw 222–225 · PDF page 183 · book page 161 · b08 · [[#Evidence r23|evidence]] for [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r24 · Raw 229–231 · PDF page 183 · book page 161 · b09 · [[#Evidence r24|evidence]] for [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r25 · Raw 235–237 · PDF page 183 · book page 161 · b10 · [[#Evidence r25|evidence]] for [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r26 · Raw 241–243 · PDF page 183 · book page 161 · b11 · [[#Evidence r26|evidence]] for [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r27 · Raw 247–254 · PDF page 183 · book page 161 · b12 · [[#Evidence r27|evidence]] for [[#^a-5e2d9d4161e3|a-5e2d9d4161e3]] [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r28 · Raw 258–261 · PDF page 183 · book page 161 · b13 · [[#Evidence r28|evidence]] for [[#^a-7b2c442a0496|a-7b2c442a0496]]
- r29 · Raw 265–267 · PDF page 183 · book page 161 · b14 · [[#Evidence r29|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r30 · Raw 271–275 · PDF page 183 · book page 161 · b15 · [[#Evidence r30|evidence]] for [[#^a-5e2d9d4161e3|a-5e2d9d4161e3]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r31 · Raw 279–279 · PDF page 183 · book page 161 · visual evidence · [[#Evidence r31|evidence]] for [[#^a-aa8687d55db8|a-aa8687d55db8]]
- r32 · Raw 283–286 · PDF page 184 · book page 162 · b01 · navigation · Running heading or folio retained at its original page.
- r33 · Raw 290–298 · PDF page 184 · book page 162 · b02 · [[#Evidence r33|evidence]] for [[#^a-7b2c442a0496|a-7b2c442a0496]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r34 · Raw 302–306 · PDF page 184 · book page 162 · b03 · [[#Evidence r34|evidence]] for [[#^a-7b2c442a0496|a-7b2c442a0496]] [[#^a-0445edf91550|a-0445edf91550]] [[#^a-3c375371a830|a-3c375371a830]] [[#^a-22c7dc7a6bb5|a-22c7dc7a6bb5]] [[#^a-34601956eff5|a-34601956eff5]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r35 · Raw 310–312 · PDF page 184 · book page 162 · b04 · [[#Evidence r35|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r36 · Raw 316–318 · PDF page 184 · book page 162 · b05 · [[#Evidence r36|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r37 · Raw 322–327 · PDF page 184 · book page 162 · b06 · [[#Evidence r37|evidence]] for [[#^a-0445edf91550|a-0445edf91550]] [[#^a-3c375371a830|a-3c375371a830]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r38 · Raw 331–333 · PDF page 184 · book page 162 · b07 · [[#Evidence r38|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r39 · Raw 337–339 · PDF page 184 · book page 162 · b08 · [[#Evidence r39|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r40 · Raw 343–345 · PDF page 184 · book page 162 · b09 · [[#Evidence r40|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r41 · Raw 349–352 · PDF page 184 · book page 162 · b10 · [[#Evidence r41|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r42 · Raw 356–359 · PDF page 184 · book page 162 · b11 · [[#Evidence r42|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r43 · Raw 363–372 · PDF page 184 · book page 162 · b12 · [[#Evidence r43|evidence]] for [[#^a-5e2d9d4161e3|a-5e2d9d4161e3]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r44 · Raw 376–391 · PDF page 184 · book page 162 · b13 · [[#Evidence r44|evidence]] for [[#^a-5e2d9d4161e3|a-5e2d9d4161e3]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r45 · Raw 395–404 · PDF page 184 · book page 162 · b14 · [[#Evidence r45|evidence]] for [[#^a-4c961794340a|a-4c961794340a]] [[#^a-5e2d9d4161e3|a-5e2d9d4161e3]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r46 · Raw 408–408 · PDF page 184 · book page 162 · visual evidence · [[#Evidence r46|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r47 · Raw 412–415 · PDF page 185 · book page 163 · b01 · navigation · Running heading or folio retained at its original page.
- r48 · Raw 419–423 · PDF page 185 · book page 163 · b02 · [[#Evidence r48|evidence]] for [[#^a-7b2c442a0496|a-7b2c442a0496]] [[#^a-679001fc86a4|a-679001fc86a4]] [[#^a-acb234e4e475|a-acb234e4e475]] [[#^a-15c418479af1|a-15c418479af1]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r49 · Raw 427–442 · PDF page 185 · book page 163 · b03 · [[#Evidence r49|evidence]] for [[#^a-7b2c442a0496|a-7b2c442a0496]] [[#^a-679001fc86a4|a-679001fc86a4]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r50 · Raw 446–448 · PDF page 185 · book page 163 · b04 · [[#Evidence r50|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r51 · Raw 452–454 · PDF page 185 · book page 163 · b05 · [[#Evidence r51|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r52 · Raw 458–460 · PDF page 185 · book page 163 · b06 · [[#Evidence r52|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r53 · Raw 464–467 · PDF page 185 · book page 163 · b07 · [[#Evidence r53|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r54 · Raw 471–473 · PDF page 185 · book page 163 · b08 · [[#Evidence r54|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r55 · Raw 477–479 · PDF page 185 · book page 163 · b09 · [[#Evidence r55|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r56 · Raw 483–485 · PDF page 185 · book page 163 · b10 · [[#Evidence r56|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r57 · Raw 489–491 · PDF page 185 · book page 163 · b11 · [[#Evidence r57|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r58 · Raw 495–498 · PDF page 185 · book page 163 · b12 · [[#Evidence r58|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r59 · Raw 502–504 · PDF page 185 · book page 163 · b13 · [[#Evidence r59|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r60 · Raw 508–510 · PDF page 185 · book page 163 · b14 · [[#Evidence r60|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r61 · Raw 514–516 · PDF page 185 · book page 163 · b15 · [[#Evidence r61|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r62 · Raw 520–524 · PDF page 185 · book page 163 · b16 · [[#Evidence r62|evidence]] for [[#^a-7b2c442a0496|a-7b2c442a0496]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r63 · Raw 528–536 · PDF page 185 · book page 163 · b17 · [[#Evidence r63|evidence]] for [[#^a-5e2d9d4161e3|a-5e2d9d4161e3]] [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r64 · Raw 540–540 · PDF page 185 · book page 163 · visual evidence · [[#Evidence r64|evidence]] for [[#^a-55660ab4bc9b|a-55660ab4bc9b]]
- r65 · Raw 544–547 · PDF page 186 · book page 164 · b01 · navigation · Running heading or folio retained at its original page.
- r66 · Raw 551–557 · PDF page 186 · book page 164 · b02 · [[#Evidence r66|evidence]] for [[#^a-7b2c442a0496|a-7b2c442a0496]] [[#^a-3c375371a830|a-3c375371a830]] [[#^a-679001fc86a4|a-679001fc86a4]] [[#^a-2ad71be5d35c|a-2ad71be5d35c]] [[#^a-802b3aec8441|a-802b3aec8441]] [[#^a-7c08c0620759|a-7c08c0620759]] [[#^a-22c7dc7a6bb5|a-22c7dc7a6bb5]] [[#^a-34601956eff5|a-34601956eff5]] [[#^a-acb234e4e475|a-acb234e4e475]] [[#^a-eaf5841e7520|a-eaf5841e7520]] [[#^a-02dcfbe8e386|a-02dcfbe8e386]] [[#^a-15c418479af1|a-15c418479af1]] [[#^a-55f1f7b44f2e|a-55f1f7b44f2e]] [[#^a-83be5966ff31|a-83be5966ff31]]
- r67 · Raw 561–563 · PDF page 186 · book page 164 · b03 · [[#Evidence r67|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r68 · Raw 567–570 · PDF page 186 · book page 164 · b04 · [[#Evidence r68|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r69 · Raw 574–578 · PDF page 186 · book page 164 · b05 · [[#Evidence r69|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r70 · Raw 582–584 · PDF page 186 · book page 164 · b06 · [[#Evidence r70|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r71 · Raw 588–590 · PDF page 186 · book page 164 · b07 · [[#Evidence r71|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r72 · Raw 594–596 · PDF page 186 · book page 164 · b08 · [[#Evidence r72|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r73 · Raw 600–602 · PDF page 186 · book page 164 · b09 · [[#Evidence r73|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r74 · Raw 606–609 · PDF page 186 · book page 164 · b10 · [[#Evidence r74|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r75 · Raw 613–618 · PDF page 186 · book page 164 · b11 · [[#Evidence r75|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r76 · Raw 622–624 · PDF page 186 · book page 164 · b12 · [[#Evidence r76|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r77 · Raw 628–630 · PDF page 186 · book page 164 · b13 · [[#Evidence r77|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r78 · Raw 634–636 · PDF page 186 · book page 164 · b14 · [[#Evidence r78|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r79 · Raw 640–648 · PDF page 186 · book page 164 · b15 · [[#Evidence r79|evidence]] for [[#^a-d14bfa38a120|a-d14bfa38a120]] [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r80 · Raw 652–669 · PDF page 186 · book page 164 · b16 · [[#Evidence r80|evidence]] for [[#^a-d14bfa38a120|a-d14bfa38a120]] [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r81 · Raw 673–673 · PDF page 186 · book page 164 · visual evidence · [[#Evidence r81|evidence]] for [[#^a-83be5966ff31|a-83be5966ff31]]
- r82 · Raw 677–680 · PDF page 187 · book page 165 · b01 · navigation · Running heading or folio retained at its original page.
- r83 · Raw 684–686 · PDF page 187 · book page 165 · b02 · [[#Evidence r83|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r84 · Raw 690–692 · PDF page 187 · book page 165 · b03 · [[#Evidence r84|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r85 · Raw 696–698 · PDF page 187 · book page 165 · b04 · [[#Evidence r85|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r86 · Raw 702–704 · PDF page 187 · book page 165 · b05 · [[#Evidence r86|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r87 · Raw 708–710 · PDF page 187 · book page 165 · b06 · [[#Evidence r87|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r88 · Raw 714–716 · PDF page 187 · book page 165 · b07 · [[#Evidence r88|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r89 · Raw 720–725 · PDF page 187 · book page 165 · b08 · [[#Evidence r89|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r90 · Raw 729–731 · PDF page 187 · book page 165 · b09 · [[#Evidence r90|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r91 · Raw 735–739 · PDF page 187 · book page 165 · b10 · [[#Evidence r91|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r92 · Raw 743–747 · PDF page 187 · book page 165 · b11 · [[#Evidence r92|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r93 · Raw 751–753 · PDF page 187 · book page 165 · b12 · [[#Evidence r93|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r94 · Raw 757–759 · PDF page 187 · book page 165 · b13 · [[#Evidence r94|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r95 · Raw 763–765 · PDF page 187 · book page 165 · b14 · [[#Evidence r95|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r96 · Raw 769–775 · PDF page 187 · book page 165 · b15 · [[#Evidence r96|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r97 · Raw 779–781 · PDF page 187 · book page 165 · b16 · [[#Evidence r97|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r98 · Raw 785–789 · PDF page 187 · book page 165 · b17 · [[#Evidence r98|evidence]] for [[#^a-d14bfa38a120|a-d14bfa38a120]] [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r99 · Raw 793–799 · PDF page 187 · book page 165 · b18 · [[#Evidence r99|evidence]] for [[#^a-d14bfa38a120|a-d14bfa38a120]] [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r100 · Raw 803–808 · PDF page 187 · book page 165 · b19 · [[#Evidence r100|evidence]] for [[#^a-d14bfa38a120|a-d14bfa38a120]] [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r101 · Raw 812–818 · PDF page 187 · book page 165 · b20 · [[#Evidence r101|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r102 · Raw 822–824 · PDF page 187 · book page 165 · b21 · [[#Evidence r102|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r103 · Raw 828–830 · PDF page 187 · book page 165 · b22 · [[#Evidence r103|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r104 · Raw 834–836 · PDF page 187 · book page 165 · b23 · [[#Evidence r104|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r105 · Raw 840–845 · PDF page 187 · book page 165 · b24 · [[#Evidence r105|evidence]] for [[#^a-d14bfa38a120|a-d14bfa38a120]] [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r106 · Raw 849–849 · PDF page 187 · book page 165 · visual evidence · [[#Evidence r106|evidence]] for [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r107 · Raw 853–856 · PDF page 188 · book page 166 · b01 · navigation · Running heading or folio retained at its original page.
- r108 · Raw 860–870 · PDF page 188 · book page 166 · b02 · [[#Evidence r108|evidence]] for [[#^a-0445edf91550|a-0445edf91550]] [[#^a-2ad71be5d35c|a-2ad71be5d35c]] [[#^a-802b3aec8441|a-802b3aec8441]] [[#^a-f7b9eff8acf8|a-f7b9eff8acf8]]
- r109 · Raw 874–876 · PDF page 188 · book page 166 · b03 · [[#Evidence r109|evidence]] for [[#^a-d2e2267c35b0|a-d2e2267c35b0]] [[#^a-9ba6cf0d0e6d|a-9ba6cf0d0e6d]]
- r110 · Raw 880–885 · PDF page 188 · book page 166 · b04 · [[#Evidence r110|evidence]] for [[#^a-d2e2267c35b0|a-d2e2267c35b0]]
- r111 · Raw 889–892 · PDF page 188 · book page 166 · b05 · [[#Evidence r111|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]]
- r112 · Raw 896–905 · PDF page 188 · book page 166 · b06 · [[#Evidence r112|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r113 · Raw 909–915 · PDF page 188 · book page 166 · b07 · [[#Evidence r113|evidence]] for [[#^a-be161f18a129|a-be161f18a129]] [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r114 · Raw 919–932 · PDF page 188 · book page 166 · b08 · [[#Evidence r114|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-7d3c0e525186|a-7d3c0e525186]] [[#^a-79b55c9c4014|a-79b55c9c4014]] [[#^a-f304bdece584|a-f304bdece584]] [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r115 · Raw 936–940 · PDF page 188 · book page 166 · b09 · [[#Evidence r115|evidence]] for [[#^a-be161f18a129|a-be161f18a129]] [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r116 · Raw 944–944 · PDF page 188 · book page 166 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r117 · Raw 948–951 · PDF page 189 · book page 167 · b01 · navigation · Running heading or folio retained at its original page.
- r118 · Raw 955–958 · PDF page 189 · book page 167 · b02 · [[#Evidence r118|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r119 · Raw 962–964 · PDF page 189 · book page 167 · b03 · [[#Evidence r119|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r120 · Raw 968–970 · PDF page 189 · book page 167 · b04 · [[#Evidence r120|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r121 · Raw 974–976 · PDF page 189 · book page 167 · b05 · [[#Evidence r121|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r122 · Raw 980–982 · PDF page 189 · book page 167 · b06 · [[#Evidence r122|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r123 · Raw 986–988 · PDF page 189 · book page 167 · b07 · [[#Evidence r123|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r124 · Raw 992–994 · PDF page 189 · book page 167 · b08 · [[#Evidence r124|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r125 · Raw 998–1000 · PDF page 189 · book page 167 · b09 · [[#Evidence r125|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r126 · Raw 1004–1006 · PDF page 189 · book page 167 · b10 · [[#Evidence r126|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r127 · Raw 1010–1016 · PDF page 189 · book page 167 · b11 · [[#Evidence r127|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r128 · Raw 1020–1024 · PDF page 189 · book page 167 · b12 · [[#Evidence r128|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]]
- r129 · Raw 1028–1031 · PDF page 189 · book page 167 · b13 · [[#Evidence r129|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r130 · Raw 1035–1037 · PDF page 189 · book page 167 · b14 · [[#Evidence r130|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r131 · Raw 1041–1043 · PDF page 189 · book page 167 · b15 · [[#Evidence r131|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r132 · Raw 1047–1049 · PDF page 189 · book page 167 · b16 · [[#Evidence r132|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r133 · Raw 1053–1055 · PDF page 189 · book page 167 · b17 · [[#Evidence r133|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r134 · Raw 1059–1061 · PDF page 189 · book page 167 · b18 · [[#Evidence r134|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r135 · Raw 1065–1067 · PDF page 189 · book page 167 · b19 · [[#Evidence r135|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r136 · Raw 1071–1073 · PDF page 189 · book page 167 · b20 · [[#Evidence r136|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r137 · Raw 1077–1079 · PDF page 189 · book page 167 · b21 · [[#Evidence r137|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r138 · Raw 1083–1088 · PDF page 189 · book page 167 · b22 · [[#Evidence r138|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r139 · Raw 1092–1096 · PDF page 189 · book page 167 · b23 · [[#Evidence r139|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r140 · Raw 1100–1122 · PDF page 189 · book page 167 · b24 · [[#Evidence r140|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-a37e28641d3c|a-a37e28641d3c]] [[#^a-11d819aa7bde|a-11d819aa7bde]] [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r141 · Raw 1126–1130 · PDF page 189 · book page 167 · b25 · [[#Evidence r141|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r142 · Raw 1134–1134 · PDF page 189 · book page 167 · visual evidence · [[#Evidence r142|evidence]] for [[#^a-d4a07e4e42cd|a-d4a07e4e42cd]] [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r143 · Raw 1138–1141 · PDF page 190 · book page 168 · b01 · navigation · Running heading or folio retained at its original page.
- r144 · Raw 1145–1147 · PDF page 190 · book page 168 · b02 · [[#Evidence r144|evidence]] for [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r145 · Raw 1151–1155 · PDF page 190 · book page 168 · b03 · [[#Evidence r145|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-ab8382af49a0|a-ab8382af49a0]]
- r146 · Raw 1159–1172 · PDF page 190 · book page 168 · b04 · [[#Evidence r146|evidence]] for [[#^a-e155cc6b362a|a-e155cc6b362a]] [[#^a-e3d488cb4482|a-e3d488cb4482]]
- r147 · Raw 1176–1182 · PDF page 190 · book page 168 · b05 · [[#Evidence r147|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r148 · Raw 1186–1188 · PDF page 190 · book page 168 · b06 · [[#Evidence r148|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r149 · Raw 1192–1196 · PDF page 190 · book page 168 · b07 · [[#Evidence r149|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r150 · Raw 1200–1202 · PDF page 190 · book page 168 · b08 · [[#Evidence r150|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r151 · Raw 1206–1210 · PDF page 190 · book page 168 · b09 · [[#Evidence r151|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r152 · Raw 1214–1216 · PDF page 190 · book page 168 · b10 · [[#Evidence r152|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r153 · Raw 1220–1225 · PDF page 190 · book page 168 · b11 · [[#Evidence r153|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r154 · Raw 1229–1231 · PDF page 190 · book page 168 · b12 · [[#Evidence r154|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r155 · Raw 1235–1240 · PDF page 190 · book page 168 · b13 · [[#Evidence r155|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r156 · Raw 1244–1247 · PDF page 190 · book page 168 · b14 · navigation · Chapter or section heading.
- r157 · Raw 1251–1256 · PDF page 190 · book page 168 · b15 · [[#Evidence r157|evidence]] for [[#^a-1306988ce96a|a-1306988ce96a]] [[#^a-10dd762ae891|a-10dd762ae891]]
- r158 · Raw 1260–1265 · PDF page 190 · book page 168 · b16 · [[#Evidence r158|evidence]] for [[#^a-f929925c8964|a-f929925c8964]] [[#^a-e3d488cb4482|a-e3d488cb4482]]
- r159 · Raw 1269–1269 · PDF page 190 · book page 168 · visual evidence · [[#Evidence r159|evidence]] for [[#^a-6e5906250d4f|a-6e5906250d4f]]
- r160 · Raw 1273–1276 · PDF page 191 · book page 169 · b01 · navigation · Running heading or folio retained at its original page.
- r161 · Raw 1280–1293 · PDF page 191 · book page 169 · b02 · [[#Evidence r161|evidence]] for [[#^a-1306988ce96a|a-1306988ce96a]] [[#^a-10dd762ae891|a-10dd762ae891]]
- r162 · Raw 1297–1301 · PDF page 191 · book page 169 · b03 · [[#Evidence r162|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-10dd762ae891|a-10dd762ae891]]
- r163 · Raw 1305–1319 · PDF page 191 · book page 169 · b04 · [[#Evidence r163|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-10dd762ae891|a-10dd762ae891]]
- r164 · Raw 1323–1340 · PDF page 191 · book page 169 · b05 · [[#Evidence r164|evidence]] for [[#^a-1306988ce96a|a-1306988ce96a]] [[#^a-10dd762ae891|a-10dd762ae891]]
- r165 · Raw 1344–1344 · PDF page 191 · book page 169 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r166 · Raw 1348–1351 · PDF page 192 · book page 170 · b01 · navigation · Running heading or folio retained at its original page.
- r167 · Raw 1355–1357 · PDF page 192 · book page 170 · b02 · [[#Evidence r167|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r168 · Raw 1361–1364 · PDF page 192 · book page 170 · b03 · [[#Evidence r168|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r169 · Raw 1368–1372 · PDF page 192 · book page 170 · b04 · [[#Evidence r169|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r170 · Raw 1376–1378 · PDF page 192 · book page 170 · b05 · [[#Evidence r170|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r171 · Raw 1382–1386 · PDF page 192 · book page 170 · b06 · [[#Evidence r171|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r172 · Raw 1390–1394 · PDF page 192 · book page 170 · b07 · [[#Evidence r172|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r173 · Raw 1398–1400 · PDF page 192 · book page 170 · b08 · [[#Evidence r173|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r174 · Raw 1404–1406 · PDF page 192 · book page 170 · b09 · [[#Evidence r174|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r175 · Raw 1410–1412 · PDF page 192 · book page 170 · b10 · [[#Evidence r175|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r176 · Raw 1416–1418 · PDF page 192 · book page 170 · b11 · [[#Evidence r176|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r177 · Raw 1422–1426 · PDF page 192 · book page 170 · b12 · [[#Evidence r177|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]]
- r178 · Raw 1430–1432 · PDF page 192 · book page 170 · b13 · [[#Evidence r178|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r179 · Raw 1436–1438 · PDF page 192 · book page 170 · b14 · [[#Evidence r179|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r180 · Raw 1442–1444 · PDF page 192 · book page 170 · b15 · [[#Evidence r180|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r181 · Raw 1448–1450 · PDF page 192 · book page 170 · b16 · [[#Evidence r181|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r182 · Raw 1454–1456 · PDF page 192 · book page 170 · b17 · [[#Evidence r182|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r183 · Raw 1460–1462 · PDF page 192 · book page 170 · b18 · [[#Evidence r183|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r184 · Raw 1466–1468 · PDF page 192 · book page 170 · b19 · [[#Evidence r184|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r185 · Raw 1472–1474 · PDF page 192 · book page 170 · b20 · [[#Evidence r185|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r186 · Raw 1478–1482 · PDF page 192 · book page 170 · b21 · [[#Evidence r186|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r187 · Raw 1486–1488 · PDF page 192 · book page 170 · b22 · [[#Evidence r187|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r188 · Raw 1492–1494 · PDF page 192 · book page 170 · b23 · [[#Evidence r188|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r189 · Raw 1498–1500 · PDF page 192 · book page 170 · b24 · [[#Evidence r189|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r190 · Raw 1504–1512 · PDF page 192 · book page 170 · b25 · [[#Evidence r190|evidence]] for [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r191 · Raw 1516–1532 · PDF page 192 · book page 170 · b26 · [[#Evidence r191|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-a3302767ece1|a-a3302767ece1]] [[#^a-02814896f401|a-02814896f401]] [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r192 · Raw 1536–1542 · PDF page 192 · book page 170 · b27 · [[#Evidence r192|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-bd31a6032e97|a-bd31a6032e97]]
- r193 · Raw 1546–1551 · PDF page 192 · book page 170 · b28 · [[#Evidence r193|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-bd31a6032e97|a-bd31a6032e97]]
- r194 · Raw 1555–1555 · PDF page 192 · book page 170 · visual evidence · [[#Evidence r194|evidence]] for [[#^a-10dd762ae891|a-10dd762ae891]] [[#^a-a9852b8594d7|a-a9852b8594d7]]
- r195 · Raw 1559–1562 · PDF page 193 · book page 171 · b01 · navigation · Running heading or folio retained at its original page.
- r196 · Raw 1566–1569 · PDF page 193 · book page 171 · b02 · [[#Evidence r196|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-6b8b64b9e973|a-6b8b64b9e973]] [[#^a-915567091555|a-915567091555]]
- r197 · Raw 1573–1575 · PDF page 193 · book page 171 · b03 · [[#Evidence r197|evidence]] for [[#^a-6b8b64b9e973|a-6b8b64b9e973]] [[#^a-915567091555|a-915567091555]]
- r198 · Raw 1579–1581 · PDF page 193 · book page 171 · b04 · [[#Evidence r198|evidence]] for [[#^a-6b8b64b9e973|a-6b8b64b9e973]] [[#^a-915567091555|a-915567091555]]
- r199 · Raw 1585–1609 · PDF page 193 · book page 171 · b05 · [[#Evidence r199|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-6b8b64b9e973|a-6b8b64b9e973]] [[#^a-915567091555|a-915567091555]]
- r200 · Raw 1613–1624 · PDF page 193 · book page 171 · b06 · [[#Evidence r200|evidence]] for [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-bd31a6032e97|a-bd31a6032e97]]
- r201 · Raw 1628–1638 · PDF page 193 · book page 171 · b07 · [[#Evidence r201|evidence]] for [[#^a-d496cd13edf2|a-d496cd13edf2]] [[#^a-bd31a6032e97|a-bd31a6032e97]]
- r202 · Raw 1642–1642 · PDF page 193 · book page 171 · visual evidence · [[#Evidence r202|evidence]] for [[#^a-6b8b64b9e973|a-6b8b64b9e973]] [[#^a-915567091555|a-915567091555]]
- r203 · Raw 1646–1649 · PDF page 194 · book page 172 · b01 · navigation · Running heading or folio retained at its original page.
- r204 · Raw 1653–1656 · PDF page 194 · book page 172 · b02 · [[#Evidence r204|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]]
- r205 · Raw 1660–1665 · PDF page 194 · book page 172 · b03 · [[#Evidence r205|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]] [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r206 · Raw 1669–1676 · PDF page 194 · book page 172 · b04 · [[#Evidence r206|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]] [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r207 · Raw 1680–1682 · PDF page 194 · book page 172 · b05 · [[#Evidence r207|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r208 · Raw 1686–1688 · PDF page 194 · book page 172 · b06 · [[#Evidence r208|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r209 · Raw 1692–1695 · PDF page 194 · book page 172 · b07 · [[#Evidence r209|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r210 · Raw 1699–1701 · PDF page 194 · book page 172 · b08 · [[#Evidence r210|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r211 · Raw 1705–1707 · PDF page 194 · book page 172 · b09 · [[#Evidence r211|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r212 · Raw 1711–1713 · PDF page 194 · book page 172 · b10 · [[#Evidence r212|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r213 · Raw 1717–1719 · PDF page 194 · book page 172 · b11 · [[#Evidence r213|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r214 · Raw 1723–1725 · PDF page 194 · book page 172 · b12 · [[#Evidence r214|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r215 · Raw 1729–1731 · PDF page 194 · book page 172 · b13 · [[#Evidence r215|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r216 · Raw 1735–1737 · PDF page 194 · book page 172 · b14 · [[#Evidence r216|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r217 · Raw 1741–1743 · PDF page 194 · book page 172 · b15 · [[#Evidence r217|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r218 · Raw 1747–1749 · PDF page 194 · book page 172 · b16 · [[#Evidence r218|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r219 · Raw 1753–1756 · PDF page 194 · book page 172 · b17 · [[#Evidence r219|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r220 · Raw 1760–1762 · PDF page 194 · book page 172 · b18 · [[#Evidence r220|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r221 · Raw 1766–1769 · PDF page 194 · book page 172 · b19 · [[#Evidence r221|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r222 · Raw 1773–1775 · PDF page 194 · book page 172 · b20 · [[#Evidence r222|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r223 · Raw 1779–1781 · PDF page 194 · book page 172 · b21 · [[#Evidence r223|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r224 · Raw 1785–1787 · PDF page 194 · book page 172 · b22 · [[#Evidence r224|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r225 · Raw 1791–1793 · PDF page 194 · book page 172 · b23 · [[#Evidence r225|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r226 · Raw 1797–1799 · PDF page 194 · book page 172 · b24 · [[#Evidence r226|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r227 · Raw 1803–1805 · PDF page 194 · book page 172 · b25 · [[#Evidence r227|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r228 · Raw 1809–1811 · PDF page 194 · book page 172 · b26 · [[#Evidence r228|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r229 · Raw 1815–1818 · PDF page 194 · book page 172 · b27 · [[#Evidence r229|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r230 · Raw 1822–1824 · PDF page 194 · book page 172 · b28 · [[#Evidence r230|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r231 · Raw 1828–1830 · PDF page 194 · book page 172 · b29 · [[#Evidence r231|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r232 · Raw 1834–1836 · PDF page 194 · book page 172 · b30 · [[#Evidence r232|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r233 · Raw 1840–1842 · PDF page 194 · book page 172 · b31 · [[#Evidence r233|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r234 · Raw 1846–1848 · PDF page 194 · book page 172 · b32 · [[#Evidence r234|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r235 · Raw 1852–1854 · PDF page 194 · book page 172 · b33 · [[#Evidence r235|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r236 · Raw 1858–1860 · PDF page 194 · book page 172 · b34 · [[#Evidence r236|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r237 · Raw 1864–1866 · PDF page 194 · book page 172 · b35 · [[#Evidence r237|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r238 · Raw 1870–1872 · PDF page 194 · book page 172 · b36 · [[#Evidence r238|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r239 · Raw 1876–1899 · PDF page 194 · book page 172 · b37 · [[#Evidence r239|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]] [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r240 · Raw 1903–1906 · PDF page 194 · book page 172 · b38 · [[#Evidence r240|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r241 · Raw 1910–1912 · PDF page 194 · book page 172 · b39 · [[#Evidence r241|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r242 · Raw 1916–1918 · PDF page 194 · book page 172 · b40 · [[#Evidence r242|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r243 · Raw 1922–1924 · PDF page 194 · book page 172 · b41 · [[#Evidence r243|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r244 · Raw 1928–1930 · PDF page 194 · book page 172 · b42 · [[#Evidence r244|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r245 · Raw 1934–1936 · PDF page 194 · book page 172 · b43 · [[#Evidence r245|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r246 · Raw 1940–1942 · PDF page 194 · book page 172 · b44 · [[#Evidence r246|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r247 · Raw 1946–1948 · PDF page 194 · book page 172 · b45 · [[#Evidence r247|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r248 · Raw 1952–1954 · PDF page 194 · book page 172 · b46 · [[#Evidence r248|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r249 · Raw 1958–1960 · PDF page 194 · book page 172 · b47 · [[#Evidence r249|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r250 · Raw 1964–1966 · PDF page 194 · book page 172 · b48 · [[#Evidence r250|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r251 · Raw 1970–1972 · PDF page 194 · book page 172 · b49 · [[#Evidence r251|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r252 · Raw 1976–1978 · PDF page 194 · book page 172 · b50 · [[#Evidence r252|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r253 · Raw 1982–1984 · PDF page 194 · book page 172 · b51 · [[#Evidence r253|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r254 · Raw 1988–1990 · PDF page 194 · book page 172 · b52 · [[#Evidence r254|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r255 · Raw 1994–1996 · PDF page 194 · book page 172 · b53 · [[#Evidence r255|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r256 · Raw 2000–2002 · PDF page 194 · book page 172 · b54 · [[#Evidence r256|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r257 · Raw 2006–2008 · PDF page 194 · book page 172 · b55 · [[#Evidence r257|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r258 · Raw 2012–2015 · PDF page 194 · book page 172 · b56 · [[#Evidence r258|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]] [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r259 · Raw 2019–2031 · PDF page 194 · book page 172 · b57 · [[#Evidence r259|evidence]] for [[#^a-9a2e1c8a5a0c|a-9a2e1c8a5a0c]] [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r260 · Raw 2035–2035 · PDF page 194 · book page 172 · visual evidence · [[#Evidence r260|evidence]] for [[#^a-fc4b1f5e4908|a-fc4b1f5e4908]]
- r261 · Raw 2039–2042 · PDF page 195 · book page 173 · b01 · navigation · Running heading or folio retained at its original page.
- r262 · Raw 2046–2051 · PDF page 195 · book page 173 · b02 · [[#Evidence r262|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]] [[#^a-95686c18244a|a-95686c18244a]]
- r263 · Raw 2055–2059 · PDF page 195 · book page 173 · b03 · [[#Evidence r263|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]] [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-95686c18244a|a-95686c18244a]]
- r264 · Raw 2063–2065 · PDF page 195 · book page 173 · b04 · [[#Evidence r264|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r265 · Raw 2069–2071 · PDF page 195 · book page 173 · b05 · [[#Evidence r265|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r266 · Raw 2075–2078 · PDF page 195 · book page 173 · b06 · [[#Evidence r266|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r267 · Raw 2082–2084 · PDF page 195 · book page 173 · b07 · [[#Evidence r267|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r268 · Raw 2088–2090 · PDF page 195 · book page 173 · b08 · [[#Evidence r268|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r269 · Raw 2094–2096 · PDF page 195 · book page 173 · b09 · [[#Evidence r269|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r270 · Raw 2100–2102 · PDF page 195 · book page 173 · b10 · [[#Evidence r270|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r271 · Raw 2106–2108 · PDF page 195 · book page 173 · b11 · [[#Evidence r271|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r272 · Raw 2112–2114 · PDF page 195 · book page 173 · b12 · [[#Evidence r272|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r273 · Raw 2118–2120 · PDF page 195 · book page 173 · b13 · [[#Evidence r273|evidence]] for [[#^a-95686c18244a|a-95686c18244a]]
- r274 · Raw 2124–2127 · PDF page 195 · book page 173 · b14 · [[#Evidence r274|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r275 · Raw 2131–2133 · PDF page 195 · book page 173 · b15 · [[#Evidence r275|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r276 · Raw 2137–2140 · PDF page 195 · book page 173 · b16 · [[#Evidence r276|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r277 · Raw 2144–2146 · PDF page 195 · book page 173 · b17 · [[#Evidence r277|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r278 · Raw 2150–2152 · PDF page 195 · book page 173 · b18 · [[#Evidence r278|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r279 · Raw 2156–2158 · PDF page 195 · book page 173 · b19 · [[#Evidence r279|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r280 · Raw 2162–2164 · PDF page 195 · book page 173 · b20 · [[#Evidence r280|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r281 · Raw 2168–2170 · PDF page 195 · book page 173 · b21 · [[#Evidence r281|evidence]] for [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r282 · Raw 2174–2189 · PDF page 195 · book page 173 · b22 · [[#Evidence r282|evidence]] for [[#^a-2a4a1e0f7a97|a-2a4a1e0f7a97]] [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r283 · Raw 2193–2204 · PDF page 195 · book page 173 · b23 · [[#Evidence r283|evidence]] for [[#^a-9a2e1c8a5a0c|a-9a2e1c8a5a0c]] [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r284 · Raw 2208–2212 · PDF page 195 · book page 173 · b24 · [[#Evidence r284|evidence]] for [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-cf83f8dbf314|a-cf83f8dbf314]]
- r285 · Raw 2216–2216 · PDF page 195 · book page 173 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r286 · Raw 2220–2223 · PDF page 196 · book page 174 · b01 · navigation · Running heading or folio retained at its original page.
- r287 · Raw 2227–2229 · PDF page 196 · book page 174 · b02 · [[#Evidence r287|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r288 · Raw 2233–2236 · PDF page 196 · book page 174 · b03 · [[#Evidence r288|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r289 · Raw 2240–2243 · PDF page 196 · book page 174 · b04 · [[#Evidence r289|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r290 · Raw 2247–2249 · PDF page 196 · book page 174 · b05 · [[#Evidence r290|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r291 · Raw 2253–2255 · PDF page 196 · book page 174 · b06 · [[#Evidence r291|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r292 · Raw 2259–2261 · PDF page 196 · book page 174 · b07 · [[#Evidence r292|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r293 · Raw 2265–2268 · PDF page 196 · book page 174 · b08 · [[#Evidence r293|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r294 · Raw 2272–2274 · PDF page 196 · book page 174 · b09 · [[#Evidence r294|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r295 · Raw 2278–2281 · PDF page 196 · book page 174 · b10 · [[#Evidence r295|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r296 · Raw 2285–2290 · PDF page 196 · book page 174 · b11 · [[#Evidence r296|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r297 · Raw 2294–2297 · PDF page 196 · book page 174 · b12 · [[#Evidence r297|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r298 · Raw 2301–2303 · PDF page 196 · book page 174 · b13 · [[#Evidence r298|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r299 · Raw 2307–2309 · PDF page 196 · book page 174 · b14 · [[#Evidence r299|evidence]] for [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-017709bf31a6|a-017709bf31a6]]
- r300 · Raw 2313–2317 · PDF page 196 · book page 174 · b15 · [[#Evidence r300|evidence]] for [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-017709bf31a6|a-017709bf31a6]]
- r301 · Raw 2321–2323 · PDF page 196 · book page 174 · b16 · [[#Evidence r301|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r302 · Raw 2327–2329 · PDF page 196 · book page 174 · b17 · [[#Evidence r302|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r303 · Raw 2333–2337 · PDF page 196 · book page 174 · b18 · [[#Evidence r303|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r304 · Raw 2341–2343 · PDF page 196 · book page 174 · b19 · [[#Evidence r304|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r305 · Raw 2347–2352 · PDF page 196 · book page 174 · b20 · [[#Evidence r305|evidence]] for [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-017709bf31a6|a-017709bf31a6]]
- r306 · Raw 2356–2364 · PDF page 196 · book page 174 · b21 · [[#Evidence r306|evidence]] for [[#^a-7551e2ccd9b1|a-7551e2ccd9b1]] [[#^a-017709bf31a6|a-017709bf31a6]]
- r307 · Raw 2368–2375 · PDF page 196 · book page 174 · b22 · [[#Evidence r307|evidence]] for [[#^a-12ec9989f630|a-12ec9989f630]] [[#^a-9ba6cf0d0e6d|a-9ba6cf0d0e6d]]
- r308 · Raw 2379–2382 · PDF page 196 · book page 174 · b23 · [[#Evidence r308|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]]
- r309 · Raw 2386–2390 · PDF page 196 · book page 174 · b24 · [[#Evidence r309|evidence]] for [[#^a-0bc2b5079ef1|a-0bc2b5079ef1]] [[#^a-f5be19f79143|a-f5be19f79143]]
- r310 · Raw 2394–2394 · PDF page 196 · book page 174 · visual evidence · [[#Evidence r310|evidence]] for [[#^a-017709bf31a6|a-017709bf31a6]]
- r311 · Raw 2398–2401 · PDF page 197 · book page 175 · b01 · navigation · Running heading or folio retained at its original page.
- r312 · Raw 2405–2415 · PDF page 197 · book page 175 · b02 · [[#Evidence r312|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-f5be19f79143|a-f5be19f79143]]
- r313 · Raw 2419–2433 · PDF page 197 · book page 175 · b03 · [[#Evidence r313|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-f5be19f79143|a-f5be19f79143]]
- r314 · Raw 2437–2449 · PDF page 197 · book page 175 · b04 · [[#Evidence r314|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-f5be19f79143|a-f5be19f79143]]
- r315 · Raw 2453–2461 · PDF page 197 · book page 175 · b05 · [[#Evidence r315|evidence]] for [[#^a-0bc2b5079ef1|a-0bc2b5079ef1]] [[#^a-f5be19f79143|a-f5be19f79143]]
- r316 · Raw 2465–2467 · PDF page 197 · book page 175 · b06 · [[#Evidence r316|evidence]] for [[#^a-f5be19f79143|a-f5be19f79143]]
- r317 · Raw 2471–2475 · PDF page 197 · book page 175 · b07 · [[#Evidence r317|evidence]] for [[#^a-0bc2b5079ef1|a-0bc2b5079ef1]] [[#^a-f5be19f79143|a-f5be19f79143]]
- r318 · Raw 2479–2479 · PDF page 197 · book page 175 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r319 · Raw 2483–2486 · PDF page 198 · book page 176 · b01 · navigation · Running heading or folio retained at its original page.
- r320 · Raw 2490–2502 · PDF page 198 · book page 176 · b02 · [[#Evidence r320|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-f5be19f79143|a-f5be19f79143]]
- r321 · Raw 2506–2509 · PDF page 198 · book page 176 · b03 · [[#Evidence r321|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r322 · Raw 2513–2515 · PDF page 198 · book page 176 · b04 · [[#Evidence r322|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r323 · Raw 2519–2521 · PDF page 198 · book page 176 · b05 · [[#Evidence r323|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r324 · Raw 2525–2527 · PDF page 198 · book page 176 · b06 · [[#Evidence r324|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r325 · Raw 2531–2533 · PDF page 198 · book page 176 · b07 · [[#Evidence r325|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r326 · Raw 2537–2539 · PDF page 198 · book page 176 · b08 · [[#Evidence r326|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r327 · Raw 2543–2545 · PDF page 198 · book page 176 · b09 · [[#Evidence r327|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r328 · Raw 2549–2551 · PDF page 198 · book page 176 · b10 · [[#Evidence r328|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r329 · Raw 2555–2558 · PDF page 198 · book page 176 · b11 · [[#Evidence r329|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r330 · Raw 2562–2564 · PDF page 198 · book page 176 · b12 · [[#Evidence r330|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r331 · Raw 2568–2570 · PDF page 198 · book page 176 · b13 · [[#Evidence r331|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r332 · Raw 2574–2577 · PDF page 198 · book page 176 · b14 · [[#Evidence r332|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r333 · Raw 2581–2583 · PDF page 198 · book page 176 · b15 · [[#Evidence r333|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r334 · Raw 2587–2589 · PDF page 198 · book page 176 · b16 · [[#Evidence r334|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r335 · Raw 2593–2603 · PDF page 198 · book page 176 · b17 · [[#Evidence r335|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r336 · Raw 2607–2609 · PDF page 198 · book page 176 · b18 · [[#Evidence r336|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r337 · Raw 2613–2615 · PDF page 198 · book page 176 · b19 · [[#Evidence r337|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r338 · Raw 2619–2621 · PDF page 198 · book page 176 · b20 · [[#Evidence r338|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r339 · Raw 2625–2627 · PDF page 198 · book page 176 · b21 · [[#Evidence r339|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r340 · Raw 2631–2633 · PDF page 198 · book page 176 · b22 · [[#Evidence r340|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r341 · Raw 2637–2644 · PDF page 198 · book page 176 · b23 · [[#Evidence r341|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r342 · Raw 2648–2651 · PDF page 198 · book page 176 · b24 · [[#Evidence r342|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r343 · Raw 2655–2657 · PDF page 198 · book page 176 · b25 · [[#Evidence r343|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r344 · Raw 2661–2663 · PDF page 198 · book page 176 · b26 · [[#Evidence r344|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r345 · Raw 2667–2669 · PDF page 198 · book page 176 · b27 · [[#Evidence r345|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r346 · Raw 2673–2675 · PDF page 198 · book page 176 · b28 · [[#Evidence r346|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r347 · Raw 2679–2681 · PDF page 198 · book page 176 · b29 · [[#Evidence r347|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r348 · Raw 2685–2688 · PDF page 198 · book page 176 · b30 · [[#Evidence r348|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r349 · Raw 2692–2695 · PDF page 198 · book page 176 · b31 · [[#Evidence r349|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r350 · Raw 2699–2701 · PDF page 198 · book page 176 · b32 · [[#Evidence r350|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r351 · Raw 2705–2707 · PDF page 198 · book page 176 · b33 · [[#Evidence r351|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r352 · Raw 2711–2713 · PDF page 198 · book page 176 · b34 · [[#Evidence r352|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r353 · Raw 2717–2719 · PDF page 198 · book page 176 · b35 · [[#Evidence r353|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r354 · Raw 2723–2730 · PDF page 198 · book page 176 · b36 · [[#Evidence r354|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r355 · Raw 2734–2756 · PDF page 198 · book page 176 · b37 · [[#Evidence r355|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r356 · Raw 2760–2768 · PDF page 198 · book page 176 · b38 · [[#Evidence r356|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r357 · Raw 2772–2777 · PDF page 198 · book page 176 · b39 · [[#Evidence r357|evidence]] for [[#^a-0bc2b5079ef1|a-0bc2b5079ef1]] [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r358 · Raw 2781–2781 · PDF page 198 · book page 176 · visual evidence · [[#Evidence r358|evidence]] for [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r359 · Raw 2785–2788 · PDF page 199 · book page 177 · b01 · navigation · Running heading or folio retained at its original page.
- r360 · Raw 2792–2803 · PDF page 199 · book page 177 · b02 · [[#Evidence r360|evidence]] for [[#^a-cb98c9e3278f|a-cb98c9e3278f]] [[#^a-5b8ba3bca411|a-5b8ba3bca411]]
- r361 · Raw 2807–2809 · PDF page 199 · book page 177 · b03 · [[#Evidence r361|evidence]] for [[#^a-9cbec6047e6d|a-9cbec6047e6d]]
- r362 · Raw 2813–2817 · PDF page 199 · book page 177 · b04 · [[#Evidence r362|evidence]] for [[#^a-9cbec6047e6d|a-9cbec6047e6d]]
- r363 · Raw 2821–2823 · PDF page 199 · book page 177 · b05 · [[#Evidence r363|evidence]] for [[#^a-9cbec6047e6d|a-9cbec6047e6d]]
- r364 · Raw 2827–2831 · PDF page 199 · book page 177 · b06 · [[#Evidence r364|evidence]] for [[#^a-9cbec6047e6d|a-9cbec6047e6d]]
- r365 · Raw 2835–2838 · PDF page 199 · book page 177 · b07 · [[#Evidence r365|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]]
- r366 · Raw 2842–2844 · PDF page 199 · book page 177 · b08 · [[#Evidence r366|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r367 · Raw 2848–2855 · PDF page 199 · book page 177 · b09 · [[#Evidence r367|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r368 · Raw 2859–2863 · PDF page 199 · book page 177 · b10 · [[#Evidence r368|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r369 · Raw 2867–2872 · PDF page 199 · book page 177 · b11 · [[#Evidence r369|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r370 · Raw 2876–2879 · PDF page 199 · book page 177 · b12 · [[#Evidence r370|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r371 · Raw 2883–2885 · PDF page 199 · book page 177 · b13 · [[#Evidence r371|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r372 · Raw 2889–2891 · PDF page 199 · book page 177 · b14 · [[#Evidence r372|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r373 · Raw 2895–2898 · PDF page 199 · book page 177 · b15 · [[#Evidence r373|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r374 · Raw 2902–2904 · PDF page 199 · book page 177 · b16 · [[#Evidence r374|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r375 · Raw 2908–2919 · PDF page 199 · book page 177 · b17 · [[#Evidence r375|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r376 · Raw 2923–2923 · PDF page 199 · book page 177 · visual evidence · [[#Evidence r376|evidence]] for [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r377 · Raw 2927–2930 · PDF page 200 · book page 178 · b01 · navigation · Running heading or folio retained at its original page.
- r378 · Raw 2934–2939 · PDF page 200 · book page 178 · b02 · [[#Evidence r378|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r379 · Raw 2943–2953 · PDF page 200 · book page 178 · b03 · [[#Evidence r379|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r380 · Raw 2957–2964 · PDF page 200 · book page 178 · b04 · [[#Evidence r380|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-8ff465c1d20e|a-8ff465c1d20e]]
- r381 · Raw 2968–2976 · PDF page 200 · book page 178 · b05 · [[#Evidence r381|evidence]] for [[#^a-01ea07c64d1a|a-01ea07c64d1a]]
- r382 · Raw 2980–2991 · PDF page 200 · book page 178 · b06 · [[#Evidence r382|evidence]] for [[#^a-01ea07c64d1a|a-01ea07c64d1a]]
- r383 · Raw 2995–3003 · PDF page 200 · book page 178 · b07 · [[#Evidence r383|evidence]] for [[#^a-01ea07c64d1a|a-01ea07c64d1a]]
- r384 · Raw 3007–3007 · PDF page 200 · book page 178 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r385 · Raw 3011–3014 · PDF page 201 · book page 179 · b01 · navigation · Running heading or folio retained at its original page.
- r386 · Raw 3018–3022 · PDF page 201 · book page 179 · b02 · [[#Evidence r386|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-fa56aff97334|a-fa56aff97334]] [[#^a-779df3386287|a-779df3386287]] [[#^a-f1c947541ef0|a-f1c947541ef0]]
- r387 · Raw 3026–3029 · PDF page 201 · book page 179 · b03 · [[#Evidence r387|evidence]] for [[#^a-fa56aff97334|a-fa56aff97334]] [[#^a-779df3386287|a-779df3386287]]
- r388 · Raw 3033–3045 · PDF page 201 · book page 179 · b04 · [[#Evidence r388|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-fa56aff97334|a-fa56aff97334]] [[#^a-779df3386287|a-779df3386287]] [[#^a-f1c947541ef0|a-f1c947541ef0]]
- r389 · Raw 3049–3068 · PDF page 201 · book page 179 · b05 · [[#Evidence r389|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-fa56aff97334|a-fa56aff97334]] [[#^a-779df3386287|a-779df3386287]]
- r390 · Raw 3072–3093 · PDF page 201 · book page 179 · b06 · [[#Evidence r390|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-fa56aff97334|a-fa56aff97334]] [[#^a-779df3386287|a-779df3386287]]
- r391 · Raw 3097–3101 · PDF page 201 · book page 179 · b07 · [[#Evidence r391|evidence]] for [[#^a-fa56aff97334|a-fa56aff97334]] [[#^a-779df3386287|a-779df3386287]] [[#^a-3b05bd30aaac|a-3b05bd30aaac]]
- r392 · Raw 3105–3105 · PDF page 201 · book page 179 · visual evidence · [[#Evidence r392|evidence]] for [[#^a-fa56aff97334|a-fa56aff97334]] [[#^a-779df3386287|a-779df3386287]]
- r393 · Raw 3109–3112 · PDF page 202 · book page 180 · b01 · navigation · Running heading or folio retained at its original page.
- r394 · Raw 3116–3121 · PDF page 202 · book page 180 · b02 · [[#Evidence r394|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-779df3386287|a-779df3386287]] [[#^a-3b05bd30aaac|a-3b05bd30aaac]]
- r395 · Raw 3125–3139 · PDF page 202 · book page 180 · b03 · [[#Evidence r395|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-779df3386287|a-779df3386287]]
- r396 · Raw 3143–3151 · PDF page 202 · book page 180 · b04 · [[#Evidence r396|evidence]] for [[#^a-9921d86c87d1|a-9921d86c87d1]] [[#^a-779df3386287|a-779df3386287]]
- r397 · Raw 3155–3165 · PDF page 202 · book page 180 · b05 · [[#Evidence r397|evidence]] for [[#^a-779df3386287|a-779df3386287]]
- r398 · Raw 3169–3172 · PDF page 202 · book page 180 · b06 · [[#Evidence r398|evidence]] for [[#^a-937b13923611|a-937b13923611]]
- r399 · Raw 3176–3185 · PDF page 202 · book page 180 · b07 · [[#Evidence r399|evidence]] for [[#^a-5dad51a02762|a-5dad51a02762]]
- r400 · Raw 3189–3189 · PDF page 202 · book page 180 · visual evidence · [[#Evidence r400|evidence]] for [[#^a-779df3386287|a-779df3386287]]
- r401 · Raw 3193–3196 · PDF page 203 · book page 181 · b01 · navigation · Running heading or folio retained at its original page.
- r402 · Raw 3200–3204 · PDF page 203 · book page 181 · b02 · [[#Evidence r402|evidence]] for [[#^a-937b13923611|a-937b13923611]] [[#^a-5dad51a02762|a-5dad51a02762]]
- r403 · Raw 3208–3219 · PDF page 203 · book page 181 · b03 · [[#Evidence r403|evidence]] for [[#^a-937b13923611|a-937b13923611]] [[#^a-5dad51a02762|a-5dad51a02762]]
- r404 · Raw 3223–3229 · PDF page 203 · book page 181 · b04 · [[#Evidence r404|evidence]] for [[#^a-937b13923611|a-937b13923611]] [[#^a-5dad51a02762|a-5dad51a02762]]
- r405 · Raw 3233–3249 · PDF page 203 · book page 181 · b05 · [[#Evidence r405|evidence]] for [[#^a-5dad51a02762|a-5dad51a02762]]
- r406 · Raw 3253–3256 · PDF page 203 · book page 181 · b06 · [[#Evidence r406|evidence]] for [[#^a-ec1539986f54|a-ec1539986f54]]
- r407 · Raw 3260–3270 · PDF page 203 · book page 181 · b07 · [[#Evidence r407|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r408 · Raw 3274–3274 · PDF page 203 · book page 181 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r409 · Raw 3278–3281 · PDF page 204 · book page 182 · b01 · navigation · Running heading or folio retained at its original page.
- r410 · Raw 3285–3299 · PDF page 204 · book page 182 · b02 · [[#Evidence r410|evidence]] for [[#^a-ec1539986f54|a-ec1539986f54]] [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r411 · Raw 3303–3309 · PDF page 204 · book page 182 · b03 · [[#Evidence r411|evidence]] for [[#^a-ec1539986f54|a-ec1539986f54]] [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r412 · Raw 3313–3326 · PDF page 204 · book page 182 · b04 · [[#Evidence r412|evidence]] for [[#^a-ec1539986f54|a-ec1539986f54]] [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r413 · Raw 3330–3343 · PDF page 204 · book page 182 · b05 · [[#Evidence r413|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r414 · Raw 3347–3349 · PDF page 204 · book page 182 · b06 · [[#Evidence r414|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r415 · Raw 3353–3353 · PDF page 204 · book page 182 · visual evidence · [[#Evidence r415|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r416 · Raw 3357–3360 · PDF page 205 · book page 183 · b01 · navigation · Running heading or folio retained at its original page.
- r417 · Raw 3364–3368 · PDF page 205 · book page 183 · b02 · [[#Evidence r417|evidence]] for [[#^a-ec1539986f54|a-ec1539986f54]] [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r418 · Raw 3372–3386 · PDF page 205 · book page 183 · b03 · [[#Evidence r418|evidence]] for [[#^a-ec1539986f54|a-ec1539986f54]] [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r419 · Raw 3390–3392 · PDF page 205 · book page 183 · b04 · [[#Evidence r419|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r420 · Raw 3396–3398 · PDF page 205 · book page 183 · b05 · [[#Evidence r420|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r421 · Raw 3402–3405 · PDF page 205 · book page 183 · b06 · [[#Evidence r421|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r422 · Raw 3409–3411 · PDF page 205 · book page 183 · b07 · [[#Evidence r422|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r423 · Raw 3415–3418 · PDF page 205 · book page 183 · b08 · [[#Evidence r423|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r424 · Raw 3422–3425 · PDF page 205 · book page 183 · b09 · [[#Evidence r424|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r425 · Raw 3429–3431 · PDF page 205 · book page 183 · b10 · [[#Evidence r425|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r426 · Raw 3435–3439 · PDF page 205 · book page 183 · b11 · [[#Evidence r426|evidence]] for [[#^a-ec1539986f54|a-ec1539986f54]] [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r427 · Raw 3443–3446 · PDF page 205 · book page 183 · b12 · [[#Evidence r427|evidence]] for [[#^a-8e6aaa3add02|a-8e6aaa3add02]]
- r428 · Raw 3450–3456 · PDF page 205 · book page 183 · b13 · [[#Evidence r428|evidence]] for [[#^a-1516eee22af8|a-1516eee22af8]]
- r429 · Raw 3460–3460 · PDF page 205 · book page 183 · visual evidence · [[#Evidence r429|evidence]] for [[#^a-3206dd630a4e|a-3206dd630a4e]]
- r430 · Raw 3464–3467 · PDF page 206 · book page 184 · b01 · navigation · Running heading or folio retained at its original page.
- r431 · Raw 3471–3478 · PDF page 206 · book page 184 · b02 · [[#Evidence r431|evidence]] for [[#^a-8e6aaa3add02|a-8e6aaa3add02]] [[#^a-667bef4e5243|a-667bef4e5243]] [[#^a-1516eee22af8|a-1516eee22af8]]
- r432 · Raw 3482–3492 · PDF page 206 · book page 184 · b03 · [[#Evidence r432|evidence]] for [[#^a-8e6aaa3add02|a-8e6aaa3add02]] [[#^a-667bef4e5243|a-667bef4e5243]] [[#^a-1516eee22af8|a-1516eee22af8]]
- r433 · Raw 3496–3509 · PDF page 206 · book page 184 · b04 · [[#Evidence r433|evidence]] for [[#^a-8e6aaa3add02|a-8e6aaa3add02]] [[#^a-1516eee22af8|a-1516eee22af8]]
- r434 · Raw 3513–3524 · PDF page 206 · book page 184 · b05 · [[#Evidence r434|evidence]] for [[#^a-1516eee22af8|a-1516eee22af8]]
- r435 · Raw 3528–3537 · PDF page 206 · book page 184 · b06 · [[#Evidence r435|evidence]] for [[#^a-9f5356110c09|a-9f5356110c09]] [[#^a-1516eee22af8|a-1516eee22af8]]
- r436 · Raw 3541–3541 · PDF page 206 · book page 184 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r437 · Raw 3545–3548 · PDF page 207 · book page 185 · b01 · navigation · Running heading or folio retained at its original page.
- r438 · Raw 3552–3564 · PDF page 207 · book page 185 · b02 · [[#Evidence r438|evidence]] for [[#^a-8e6aaa3add02|a-8e6aaa3add02]] [[#^a-1516eee22af8|a-1516eee22af8]]
- r439 · Raw 3568–3581 · PDF page 207 · book page 185 · b03 · [[#Evidence r439|evidence]] for [[#^a-8e6aaa3add02|a-8e6aaa3add02]] [[#^a-1516eee22af8|a-1516eee22af8]]
- r440 · Raw 3585–3588 · PDF page 207 · book page 185 · b04 · [[#Evidence r440|evidence]] for [[#^a-9ff95ddc2ce5|a-9ff95ddc2ce5]]
- r441 · Raw 3592–3594 · PDF page 207 · book page 185 · b05 · [[#Evidence r441|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r442 · Raw 3598–3611 · PDF page 207 · book page 185 · b06 · [[#Evidence r442|evidence]] for [[#^a-9ff95ddc2ce5|a-9ff95ddc2ce5]] [[#^a-d890fa65aa7d|a-d890fa65aa7d]] [[#^a-08847ccb9199|a-08847ccb9199]]
- r443 · Raw 3615–3622 · PDF page 207 · book page 185 · b07 · [[#Evidence r443|evidence]] for [[#^a-eb1688ac3915|a-eb1688ac3915]] [[#^a-08847ccb9199|a-08847ccb9199]]
- r444 · Raw 3626–3626 · PDF page 207 · book page 185 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r445 · Raw 3630–3633 · PDF page 208 · book page 186 · b01 · navigation · Running heading or folio retained at its original page.
- r446 · Raw 3637–3642 · PDF page 208 · book page 186 · b02 · [[#Evidence r446|evidence]] for [[#^a-9ff95ddc2ce5|a-9ff95ddc2ce5]] [[#^a-e62aaf073d40|a-e62aaf073d40]] [[#^a-08847ccb9199|a-08847ccb9199]]
- r447 · Raw 3646–3661 · PDF page 208 · book page 186 · b03 · [[#Evidence r447|evidence]] for [[#^a-9ff95ddc2ce5|a-9ff95ddc2ce5]] [[#^a-d890fa65aa7d|a-d890fa65aa7d]] [[#^a-490968b25cd5|a-490968b25cd5]] [[#^a-08847ccb9199|a-08847ccb9199]]
- r448 · Raw 3665–3667 · PDF page 208 · book page 186 · b04 · [[#Evidence r448|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r449 · Raw 3671–3676 · PDF page 208 · book page 186 · b05 · [[#Evidence r449|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r450 · Raw 3680–3682 · PDF page 208 · book page 186 · b06 · [[#Evidence r450|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r451 · Raw 3686–3689 · PDF page 208 · book page 186 · b07 · [[#Evidence r451|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r452 · Raw 3693–3695 · PDF page 208 · book page 186 · b08 · [[#Evidence r452|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r453 · Raw 3699–3706 · PDF page 208 · book page 186 · b09 · [[#Evidence r453|evidence]] for [[#^a-9ff95ddc2ce5|a-9ff95ddc2ce5]] [[#^a-0ac976ddc173|a-0ac976ddc173]] [[#^a-490968b25cd5|a-490968b25cd5]] [[#^a-6f45787e4128|a-6f45787e4128]] [[#^a-0e531478f040|a-0e531478f040]] [[#^a-58d2e0857efb|a-58d2e0857efb]] [[#^a-08847ccb9199|a-08847ccb9199]]
- r454 · Raw 3710–3710 · PDF page 208 · book page 186 · visual evidence · [[#Evidence r454|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r455 · Raw 3714–3717 · PDF page 209 · book page 187 · b01 · navigation · Running heading or folio retained at its original page.
- r456 · Raw 3721–3724 · PDF page 209 · book page 187 · b02 · [[#Evidence r456|evidence]] for [[#^a-08847ccb9199|a-08847ccb9199]]
- r457 · Raw 3728–3731 · PDF page 209 · book page 187 · b03 · [[#Evidence r457|evidence]] for [[#^a-fc0947c97381|a-fc0947c97381]]
- r458 · Raw 3735–3738 · PDF page 209 · book page 187 · b04 · [[#Evidence r458|evidence]] for [[#^a-eb1688ac3915|a-eb1688ac3915]] [[#^a-7f0e0aa4ee1e|a-7f0e0aa4ee1e]]
- r459 · Raw 3742–3746 · PDF page 209 · book page 187 · b05 · [[#Evidence r459|evidence]] for [[#^a-e665f9707582|a-e665f9707582]] [[#^a-0e531478f040|a-0e531478f040]] [[#^a-58d2e0857efb|a-58d2e0857efb]] [[#^a-5f0981c82d27|a-5f0981c82d27]]
- r460 · Raw 3750–3753 · PDF page 209 · book page 187 · b06 · [[#Evidence r460|evidence]] for [[#^a-eb1688ac3915|a-eb1688ac3915]] [[#^a-1d3cdbf0687a|a-1d3cdbf0687a]]
- r461 · Raw 3757–3760 · PDF page 209 · book page 187 · b07 · [[#Evidence r461|evidence]] for [[#^a-1d3cdbf0687a|a-1d3cdbf0687a]]
- r462 · Raw 3764–3772 · PDF page 209 · book page 187 · b08 · [[#Evidence r462|evidence]] for [[#^a-748d56df9522|a-748d56df9522]] [[#^a-a9febafaa479|a-a9febafaa479]] [[#^a-76413ddd1710|a-76413ddd1710]] [[#^a-22a1a081a8e6|a-22a1a081a8e6]]
- r463 · Raw 3776–3789 · PDF page 209 · book page 187 · b09 · [[#Evidence r463|evidence]] for [[#^a-e62aaf073d40|a-e62aaf073d40]] [[#^a-0ac976ddc173|a-0ac976ddc173]] [[#^a-6f45787e4128|a-6f45787e4128]] [[#^a-03da8f87cc52|a-03da8f87cc52]] [[#^a-51ffa6304d48|a-51ffa6304d48]] [[#^a-a31f832a9993|a-a31f832a9993]]
- r464 · Raw 3793–3800 · PDF page 209 · book page 187 · b10 · [[#Evidence r464|evidence]] for [[#^a-eb1688ac3915|a-eb1688ac3915]] [[#^a-fc0947c97381|a-fc0947c97381]]
- r465 · Raw 3804–3808 · PDF page 209 · book page 187 · b11 · [[#Evidence r465|evidence]] for [[#^a-eb1688ac3915|a-eb1688ac3915]] [[#^a-fc0947c97381|a-fc0947c97381]]
- r466 · Raw 3812–3812 · PDF page 209 · book page 187 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r467 · Raw 3816–3819 · PDF page 210 · book page 188 · b01 · navigation · Running heading or folio retained at its original page.
- r468 · Raw 3823–3835 · PDF page 210 · book page 188 · b02 · [[#Evidence r468|evidence]] for [[#^a-9ff95ddc2ce5|a-9ff95ddc2ce5]] [[#^a-d890fa65aa7d|a-d890fa65aa7d]] [[#^a-fc0947c97381|a-fc0947c97381]]
- r469 · Raw 3839–3843 · PDF page 210 · book page 188 · b03 · [[#Evidence r469|evidence]] for [[#^a-9ff95ddc2ce5|a-9ff95ddc2ce5]] [[#^a-fc0947c97381|a-fc0947c97381]]
- r470 · Raw 3847–3850 · PDF page 210 · book page 188 · b04 · [[#Evidence r470|evidence]] for [[#^a-481bc14465ee|a-481bc14465ee]]
- r471 · Raw 3854–3864 · PDF page 210 · book page 188 · b05 · [[#Evidence r471|evidence]] for [[#^a-481bc14465ee|a-481bc14465ee]] [[#^a-214e249d19f7|a-214e249d19f7]] [[#^a-ec2bbf6b3de1|a-ec2bbf6b3de1]] [[#^a-ed7fb21216c8|a-ed7fb21216c8]]
- r472 · Raw 3868–3879 · PDF page 210 · book page 188 · b06 · [[#Evidence r472|evidence]] for [[#^a-e292abb65236|a-e292abb65236]] [[#^a-ed7fb21216c8|a-ed7fb21216c8]]
- r473 · Raw 3883–3892 · PDF page 210 · book page 188 · b07 · [[#Evidence r473|evidence]] for [[#^a-ed7fb21216c8|a-ed7fb21216c8]]
- r474 · Raw 3896–3899 · PDF page 210 · book page 188 · b08 · [[#Evidence r474|evidence]] for [[#^a-ed7fb21216c8|a-ed7fb21216c8]]
- r475 · Raw 3903–3903 · PDF page 210 · book page 188 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r476 · Raw 3907–3910 · PDF page 211 · book page 189 · b01 · navigation · Running heading or folio retained at its original page.
- r477 · Raw 3914–3925 · PDF page 211 · book page 189 · b02 · [[#Evidence r477|evidence]] for [[#^a-937b13923611|a-937b13923611]] [[#^a-ed7fb21216c8|a-ed7fb21216c8]]
- r478 · Raw 3929–3936 · PDF page 211 · book page 189 · b03 · [[#Evidence r478|evidence]] for [[#^a-937b13923611|a-937b13923611]] [[#^a-ed7fb21216c8|a-ed7fb21216c8]]
- r479 · Raw 3940–3943 · PDF page 211 · book page 189 · b04 · [[#Evidence r479|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-4dc961b1668b|a-4dc961b1668b]]
- r480 · Raw 3947–3955 · PDF page 211 · book page 189 · b05 · [[#Evidence r480|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r481 · Raw 3959–3968 · PDF page 211 · book page 189 · b06 · [[#Evidence r481|evidence]] for [[#^a-e292abb65236|a-e292abb65236]] [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r482 · Raw 3972–3983 · PDF page 211 · book page 189 · b07 · [[#Evidence r482|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]] [[#^a-4dc961b1668b|a-4dc961b1668b]]
- r483 · Raw 3987–3987 · PDF page 211 · book page 189 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r484 · Raw 3991–3994 · PDF page 212 · book page 190 · b01 · navigation · Running heading or folio retained at its original page.
- r485 · Raw 3998–4001 · PDF page 212 · book page 190 · b02 · [[#Evidence r485|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r486 · Raw 4005–4007 · PDF page 212 · book page 190 · b03 · [[#Evidence r486|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r487 · Raw 4011–4014 · PDF page 212 · book page 190 · b04 · [[#Evidence r487|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r488 · Raw 4018–4020 · PDF page 212 · book page 190 · b05 · [[#Evidence r488|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r489 · Raw 4024–4026 · PDF page 212 · book page 190 · b06 · [[#Evidence r489|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r490 · Raw 4030–4034 · PDF page 212 · book page 190 · b07 · [[#Evidence r490|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r491 · Raw 4038–4040 · PDF page 212 · book page 190 · b08 · [[#Evidence r491|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r492 · Raw 4044–4047 · PDF page 212 · book page 190 · b09 · [[#Evidence r492|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r493 · Raw 4051–4053 · PDF page 212 · book page 190 · b10 · [[#Evidence r493|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r494 · Raw 4057–4059 · PDF page 212 · book page 190 · b11 · [[#Evidence r494|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r495 · Raw 4063–4067 · PDF page 212 · book page 190 · b12 · [[#Evidence r495|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]] [[#^a-4dc961b1668b|a-4dc961b1668b]]
- r496 · Raw 4071–4076 · PDF page 212 · book page 190 · b13 · [[#Evidence r496|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r497 · Raw 4080–4085 · PDF page 212 · book page 190 · b14 · [[#Evidence r497|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r498 · Raw 4089–4097 · PDF page 212 · book page 190 · b15 · [[#Evidence r498|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r499 · Raw 4101–4105 · PDF page 212 · book page 190 · b16 · [[#Evidence r499|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r500 · Raw 4109–4109 · PDF page 212 · book page 190 · visual evidence · [[#Evidence r500|evidence]] for [[#^a-8b34dc6cbb77|a-8b34dc6cbb77]]
- r501 · Raw 4113–4116 · PDF page 213 · book page 191 · b01 · navigation · Running heading or folio retained at its original page.
- r502 · Raw 4120–4125 · PDF page 213 · book page 191 · b02 · [[#Evidence r502|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-b34b820d5083|a-b34b820d5083]]
- r503 · Raw 4129–4132 · PDF page 213 · book page 191 · b03 · [[#Evidence r503|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r504 · Raw 4136–4138 · PDF page 213 · book page 191 · b04 · [[#Evidence r504|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r505 · Raw 4142–4144 · PDF page 213 · book page 191 · b05 · [[#Evidence r505|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r506 · Raw 4148–4151 · PDF page 213 · book page 191 · b06 · [[#Evidence r506|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r507 · Raw 4155–4157 · PDF page 213 · book page 191 · b07 · [[#Evidence r507|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r508 · Raw 4161–4165 · PDF page 213 · book page 191 · b08 · [[#Evidence r508|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-b34b820d5083|a-b34b820d5083]]
- r509 · Raw 4169–4171 · PDF page 213 · book page 191 · b09 · [[#Evidence r509|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r510 · Raw 4175–4177 · PDF page 213 · book page 191 · b10 · [[#Evidence r510|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r511 · Raw 4181–4183 · PDF page 213 · book page 191 · b11 · [[#Evidence r511|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r512 · Raw 4187–4189 · PDF page 213 · book page 191 · b12 · [[#Evidence r512|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r513 · Raw 4193–4195 · PDF page 213 · book page 191 · b13 · [[#Evidence r513|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r514 · Raw 4199–4203 · PDF page 213 · book page 191 · b14 · [[#Evidence r514|evidence]] for [[#^a-ca91194f7e83|a-ca91194f7e83]] [[#^a-b34b820d5083|a-b34b820d5083]]
- r515 · Raw 4207–4209 · PDF page 213 · book page 191 · b15 · [[#Evidence r515|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r516 · Raw 4213–4215 · PDF page 213 · book page 191 · b16 · [[#Evidence r516|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r517 · Raw 4219–4221 · PDF page 213 · book page 191 · b17 · [[#Evidence r517|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r518 · Raw 4225–4228 · PDF page 213 · book page 191 · b18 · [[#Evidence r518|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r519 · Raw 4232–4240 · PDF page 213 · book page 191 · b19 · [[#Evidence r519|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r520 · Raw 4244–4250 · PDF page 213 · book page 191 · b20 · [[#Evidence r520|evidence]] for [[#^a-b34b820d5083|a-b34b820d5083]]
- r521 · Raw 4254–4254 · PDF page 213 · book page 191 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r522 · Raw 4258–4261 · PDF page 214 · book page 192 · b01 · navigation · Running heading or folio retained at its original page.
- r523 · Raw 4265–4267 · PDF page 214 · book page 192 · b02 · navigation · Chapter or section heading.
- r524 · Raw 4271–4284 · PDF page 214 · book page 192 · b03 · [[#Evidence r524|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r525 · Raw 4288–4298 · PDF page 214 · book page 192 · b04 · [[#Evidence r525|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r526 · Raw 4302–4306 · PDF page 214 · book page 192 · b05 · [[#Evidence r526|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r527 · Raw 4310–4320 · PDF page 214 · book page 192 · b06 · [[#Evidence r527|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r528 · Raw 4324–4331 · PDF page 214 · book page 192 · b07 · [[#Evidence r528|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r529 · Raw 4335–4338 · PDF page 214 · book page 192 · b08 · [[#Evidence r529|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r530 · Raw 4342–4347 · PDF page 214 · book page 192 · b09 · [[#Evidence r530|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r531 · Raw 4351–4351 · PDF page 214 · book page 192 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r532 · Raw 4355–4358 · PDF page 215 · book page 193 · b01 · navigation · Running heading or folio retained at its original page.
- r533 · Raw 4362–4364 · PDF page 215 · book page 193 · b02 · [[#Evidence r533|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r534 · Raw 4368–4378 · PDF page 215 · book page 193 · b03 · [[#Evidence r534|evidence]] for [[#^a-9abce743e6f4|a-9abce743e6f4]]
- r535 · Raw 4382–4388 · PDF page 215 · book page 193 · b04 · [[#Evidence r535|evidence]] for [[#^a-8c799bd019f2|a-8c799bd019f2]]
- r536 · Raw 4392–4405 · PDF page 215 · book page 193 · b05 · [[#Evidence r536|evidence]] for [[#^a-8c799bd019f2|a-8c799bd019f2]]
- r537 · Raw 4409–4417 · PDF page 215 · book page 193 · b06 · [[#Evidence r537|evidence]] for [[#^a-eb1688ac3915|a-eb1688ac3915]] [[#^a-8c799bd019f2|a-8c799bd019f2]]
- r538 · Raw 4421–4421 · PDF page 215 · book page 193 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r539 · Raw 4425–4425 · PDF page 216 · book page 194 · visual evidence · metadata · The original rendered page was visually verified as blank.
- s01 · Structured 3–3 · Planning and Learning with Tabular Methods · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Planning and Learning with Tabular Methods · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 181 · book page 159 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=181|PDF page 181]]

> ````text
> Chapter 8
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 181 · book page 159 · b03 · lines 18–33 · [[AI Engineer - Attachments/RLbook2020.pdf#page=181|PDF page 181]]

> ````text
> In this chapter we develop a uniﬁed view of reinforcement learning methods that require
> a model of the environment, such as dynamic programming and heuristic search, and
> methods that can be used without a model, such as Monte Carlo and temporal-di↵erence
> methods. These are respectively called model-based and model-free reinforcement learning
> methods. Model-based methods rely on planning as their primary component, while
> model-free methods primarily rely on learning. Although there are real di↵erences between
> these two kinds of methods, there are also great similarities. In particular, the heart of
> both kinds of methods is the computation of value functions. Moreover, all the methods
> are based on looking ahead to future events, computing a backed-up value, and then
> using it as an update target for an approximate value function. Earlier in this book we
> presented Monte Carlo and temporal-di↵erence methods as distinct alternatives, then
> showed how they can be uniﬁed by n-step methods. Our goal in this chapter is a similar
> integration of model-based and model-free methods. Having established these as distinct
> in earlier chapters, we now explore the extent to which they can be intermixed.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 181 · book page 159 · b04 · lines 37–40 · [[AI Engineer - Attachments/RLbook2020.pdf#page=181|PDF page 181]]

> ````text
> 8.1
> Models and Planning
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 181 · book page 159 · b05 · lines 44–54 · [[AI Engineer - Attachments/RLbook2020.pdf#page=181|PDF page 181]]

> ````text
> By a model of the environment we mean anything that an agent can use to predict how the
> environment will respond to its actions. Given a state and an action, a model produces a
> prediction of the resultant next state and next reward. If the model is stochastic, then
> there are several possible next states and next rewards, each with some probability of
> occurring. Some models produce a description of all possibilities and their probabilities;
> these we call distribution models. Other models produce just one of the possibilities,
> sampled according to the probabilities; these we call sample models. For example, consider
> modeling the sum of a dozen dice. A distribution model would produce all possible sums
> and their probabilities of occurring, whereas a sample model would produce an individual
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b02 · lines 65–74 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> sum drawn according to this probability distribution. The kind of model assumed in
> dynamic programming—estimates of the MDP’s dynamics, p(s0, r|s, a)—is a distribution
> model. The kind of model used in the blackjack example in Chapter 5 is a sample model.
> Distribution models are stronger than sample models in that they can always be used
> to produce samples. However, in many applications it is much easier to obtain sample
> models than distribution models. The dozen dice are a simple example of this. It would
> be easy to write a computer program to simulate the dice rolls and return the sum, but
> harder and more error-prone to ﬁgure out all the possible sums and their probabilities.
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b03 · lines 78–85 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> Models can be used to mimic or simulate experience. Given a starting state and action,
> a sample model produces a possible transition, and a distribution model generates all
> possible transitions weighted by their probabilities of occurring. Given a starting state
> and a policy, a sample model could produce an entire episode, and a distribution model
> could generate all possible episodes and their probabilities. In either case, we say the
> model is used to simulate the environment and produce simulated experience.
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b04 · lines 89–93 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> The word planning is used in several di↵erent ways in di↵erent ﬁelds. We use the
> term to refer to any computational process that takes a model as input and produces or
> improves a policy for interacting with the modeled environment:
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b05 · lines 97–101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> planning
> model
> policy
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b06 · lines 105–118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> In artiﬁcial intelligence, there are two distinct approaches to planning according to our
> deﬁnition. State-space planning, which includes the approach we take in this book,
> is viewed primarily as a search through the state space for an optimal policy or an
> optimal path to a goal. Actions cause transitions from state to state, and value functions
> are computed over states. In what we call plan-space planning, planning is instead a
> search through the space of plans. Operators transform one plan into another, and
> value functions, if any, are deﬁned over the space of plans. Plan-space planning includes
> evolutionary methods and “partial-order planning,” a common kind of planning in artiﬁcial
> intelligence in which the ordering of steps is not completely determined at all stages of
> planning. Plan-space methods are diﬃcult to apply eﬃciently to the stochastic sequential
> decision problems that are the focus in reinforcement learning, and we do not consider
> them further (but see, e.g., Russell and Norvig, 2010).
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b07 · lines 122–130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> The uniﬁed view we present in this chapter is that all state-space planning methods
> share a common structure, a structure that is also present in the learning methods
> presented in this book. It takes the rest of the chapter to develop this view, but there are
> two basic ideas: (1) all state-space planning methods involve computing value functions
> as a key intermediate step toward improving the policy, and (2) they compute value
> functions by updates or backup operations applied to simulated experience. This common
> structure can be diagrammed as follows:
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b08 · lines 134–143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> values
> backups
> model
> simulated
> experience
> policy
> updates
> backups
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · b09 · lines 147–151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> ````text
> Dynamic programming methods clearly ﬁt this structure: they make sweeps through the
> space of states, generating for each state the distribution of possible transitions. Each
> distribution is then used to compute a backed-up value (update target) and update the
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 182 · book page 160 · visual evidence · lines 155–155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=182|PDF page 182]]

> Page inventory records 0 embedded image placements and 11 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=182|View original page]]

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b02 · lines 166–171 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> state’s estimated value. In this chapter we argue that various other state-space planning
> methods also ﬁt this structure, with individual methods di↵ering only in the kinds of
> updates they do, the order in which they do them, and in how long the backed-up
> information is retained.
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b03 · lines 175–190 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> Viewing planning methods in this way emphasizes their relationship to the learning
> methods that we have described in this book. The heart of both learning and planning
> methods is the estimation of value functions by backing-up update operations. The
> di↵erence is that whereas planning uses simulated experience generated by a model,
> learning methods use real experience generated by the environment. Of course this
> di↵erence leads to a number of other di↵erences, for example, in how performance is
> assessed and in how ﬂexibly experience can be generated. But the common structure
> means that many ideas and algorithms can be transferred between planning and learning.
> In particular, in many cases a learning algorithm can be substituted for the key update
> step of a planning method. Learning methods require only experience as input, and in
> many cases they can be applied to simulated experience just as well as to real experience.
> The box below shows a simple example of a planning method based on one-step tabular
> Q-learning and on random samples from a sample model. This method, which we call
> random-sample one-step tabular Q-planning, converges to the optimal policy for the model
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b04 · lines 194–198 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> under the same conditions that one-step tabular Q-learning converges to the optimal
> policy for the real environment (each state–action pair must be selected an inﬁnite number
> of times in Step 1, and ↵must decrease appropriately over time).
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b05 · lines 202–204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> Random-sample one-step tabular Q-planning
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b06 · lines 208–210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> Loop forever:
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b07 · lines 214–218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> 1. Select a state, S 2 S, and an action, A 2 A(S), at random
> 2. Send S, A to a sample model, and obtain
> a sample next reward, R, and a sample next state, S0
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b08 · lines 222–225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> 3. Apply one-step tabular Q-learning to S, A, R, S0:
> Q(S, A) Q(S, A) + ↵
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b09 · lines 229–231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> R + γ maxa Q(S0, a) −Q(S, A)
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b10 · lines 235–237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> ⇥
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b11 · lines 241–243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> ⇤
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b12 · lines 247–254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> In addition to the uniﬁed view of planning and learning methods, a second theme in
> this chapter is the beneﬁts of planning in small, incremental steps. This enables planning
> to be interrupted or redirected at any time with little wasted computation, which appears
> to be a key requirement for eﬃciently intermixing planning with acting and with learning
> of the model. Planning in very small steps may be the most eﬃcient approach even on
> pure planning problems if the problem is too large to be solved exactly.
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b13 · lines 258–261 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> 8.2
> Dyna: Integrated Planning, Acting, and Learning
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b14 · lines 265–267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> When planning is done online, while interacting with the environment, a number of
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · b15 · lines 271–275 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> ````text
> interesting issues arise. New information gained from the interaction may change the
> model and thereby interact with planning. It may be desirable to customize the planning
> process in some way to the states or decisions currently under consideration, or expected
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 183 · book page 161 · visual evidence · lines 279–279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=183|PDF page 183]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=183|View original page]]

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b02 · lines 290–298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> in the near future. If decision making and model learning are both computation-intensive
> processes, then the available computational resources may need to be divided between
> them. To begin exploring these issues, in this section we present Dyna-Q, a simple
> architecture integrating the major functions needed in an online planning agent. Each
> function appears in Dyna-Q in a simple, almost trivial, form. In subsequent sections we
> elaborate some of the alternate ways of achieving each function and the trade-o↵s between
> them. For now, we seek merely to illustrate the ideas and stimulate your intuition.
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b03 · lines 302–306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> Within a planning agent, there are at least two roles for real experience: it can be
> used to improve the model (to make it more accurately match the real environment)
> and it can be used to directly improve the value function and policy using the kinds of
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b04 · lines 310–312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> value/policy
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b05 · lines 316–318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> acting
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b06 · lines 322–327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> reinforcement learning methods we have discussed
> in previous chapters. The former we call model-
> learning, and the latter we call direct reinforcement
> learning (direct RL). The possible relationships
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b07 · lines 331–333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> planning
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b08 · lines 337–339 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> direct
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b09 · lines 343–345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> RL
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b10 · lines 349–352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> experience
> model
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b11 · lines 356–359 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> model
> learning
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b12 · lines 363–372 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> between experience, model, values, and policy are
> summarized in the diagram to the right. Each ar-
> row shows a relationship of inﬂuence and presumed
> improvement. Note how experience can improve
> value functions and policies either directly or in-
> directly via the model. It is the latter, which is
> sometimes called indirect reinforcement learning,
> that is involved in planning.
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b13 · lines 376–391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> Both direct and indirect methods have advantages and disadvantages. Indirect methods
> often make fuller use of a limited amount of experience and thus achieve a better policy
> with fewer environmental interactions. On the other hand, direct methods are much
> simpler and are not a↵ected by biases in the design of the model. Some have argued
> that indirect methods are always superior to direct ones, while others have argued that
> direct methods are responsible for most human and animal learning. Related debates
> in psychology and artiﬁcial intelligence concern the relative importance of cognition as
> opposed to trial-and-error learning, and of deliberative planning as opposed to reactive
> decision making (see Chapter 14 for discussion of some of these issues from the perspective
> of psychology). Our view is that the contrast between the alternatives in all these debates
> has been exaggerated, that more insight can be gained by recognizing the similarities
> between these two sides than by opposing them. For example, in this book we have
> emphasized the deep similarities between dynamic programming and temporal-di↵erence
> methods, even though one was designed for planning and the other for model-free learning.
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · b14 · lines 395–404 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> ````text
> Dyna-Q includes all of the processes shown in the diagram above—planning, acting,
> model-learning, and direct RL—all occurring continually. The planning method is the
> random-sample one-step tabular Q-planning method on page 161. The direct RL method
> is one-step tabular Q-learning. The model-learning method is also table-based and assumes
> the environment is deterministic. After each transition St, At ! Rt+1, St+1, the model
> records in its table entry for St, At the prediction that Rt+1, St+1 will deterministically
> follow. Thus, if the model is queried with a state–action pair that has been experienced
> before, it simply returns the last-observed next state and next reward as its prediction.
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 184 · book page 162 · visual evidence · lines 408–408 · [[AI Engineer - Attachments/RLbook2020.pdf#page=184|PDF page 184]]

> Page inventory records 0 embedded image placements and 15 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=184|View original page]]

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b02 · lines 419–423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> During planning, the Q-planning algorithm randomly samples only from state–action
> pairs that have previously been experienced (in Step 1), so the model is never queried
> with a pair about which it has no information.
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b03 · lines 427–442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> The overall architecture of Dyna agents, of which the Dyna-Q algorithm is one example,
> is shown in Figure 8.1. The central column represents the basic interaction between
> agent and environment, giving rise to a trajectory of real experience. The arrow on the
> left of the ﬁgure represents direct reinforcement learning operating on real experience to
> improve the value function and the policy. On the right are model-based processes. The
> model is learned from real experience and gives rise to simulated experience. We use the
> term search control to refer to the process that selects the starting states and actions
> for the simulated experiences generated by the model. Finally, planning is achieved by
> applying reinforcement learning methods to the simulated experiences just as if they had
> really happened. Typically, as in Dyna-Q, the same reinforcement learning method is
> used both for learning from real experience and for planning from simulated experience.
> The reinforcement learning method is thus the “ﬁnal common path” for both learning
> and planning. Learning and planning are deeply integrated in the sense that they share
> almost all the same machinery, di↵ering only in the source of their experience.
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b04 · lines 446–448 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> Policy/value functions
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b05 · lines 452–454 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> planning update
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b06 · lines 458–460 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> direct RL
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b07 · lines 464–467 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> simulated
> experience
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b08 · lines 471–473 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> update
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b09 · lines 477–479 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> real
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b10 · lines 483–485 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> experience
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b11 · lines 489–491 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> model
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b12 · lines 495–498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> search
> control
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b13 · lines 502–504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> learning
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b14 · lines 508–510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> Model
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b15 · lines 514–516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> Environment
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b16 · lines 520–524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> Figure 8.1: The general Dyna Architecture. Real experience, passing back and forth between
> the environment and the policy, a↵ects policy and value functions in much the same way as does
> simulated experience generated by the model of the environment.
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · b17 · lines 528–536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> ````text
> Conceptually, planning, acting, model-learning, and direct RL occur simultaneously
> and in parallel in Dyna agents. For concreteness and implementation on a serial computer,
> however, we fully specify the order in which they occur within a time step. In Dyna-Q,
> the acting, model-learning, and direct RL processes require little computation, and we
> assume they consume just a fraction of the time. The remaining time in each step can be
> devoted to the planning process, which is inherently computation-intensive. Let us assume
> that there is time in each step, after acting, model-learning, and direct RL, to complete
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 185 · book page 163 · visual evidence · lines 540–540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=185|PDF page 185]]

> Page inventory records 0 embedded image placements and 23 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=185|View original page]]

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b02 · lines 551–557 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> n iterations (Steps 1–3) of the Q-planning algorithm. In the pseudocode algorithm for
> Dyna-Q in the box below, Model(s, a) denotes the contents of the model (predicted
> next state and reward) for state–action pair (s, a). Direct reinforcement learning, model-
> learning, and planning are implemented by steps (d), (e), and (f), respectively. If (e) and
> (f) were omitted, the remaining algorithm would be one-step tabular Q-learning.
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b03 · lines 561–563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> Tabular Dyna-Q
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b04 · lines 567–570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> Initialize Q(s, a) and Model(s, a) for all s 2 S and a 2 A(s)
> Loop forever:
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b05 · lines 574–578 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> (a) S current (nonterminal) state
> (b) A "-greedy(S, Q)
> (c) Take action A; observe resultant reward, R, and state, S0
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b06 · lines 582–584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> (d) Q(S, A) Q(S, A) + ↵
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b07 · lines 588–590 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> R + γ maxa Q(S0, a) −Q(S, A)
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b08 · lines 594–596 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> ⇥
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b09 · lines 600–602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> ⇤
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b10 · lines 606–609 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> (e) Model(S, A) R, S0 (assuming deterministic environment)
> (f) Loop repeat n times:
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b11 · lines 613–618 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> S random previously observed state
> A random action previously taken in S
> R, S0 Model(S, A)
> Q(S, A) Q(S, A) + ↵
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b12 · lines 622–624 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> R + γ maxa Q(S0, a) −Q(S, A)
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b13 · lines 628–630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> ⇥
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b14 · lines 634–636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> ⇤
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b15 · lines 640–648 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> Example 8.1: Dyna Maze Consider the simple maze shown inset in Figure 8.2. In
> each of the 47 states there are four actions, up, down, right, and left, which take the
> agent deterministically to the corresponding neighboring states, except when movement
> is blocked by an obstacle or the edge of the maze, in which case the agent remains where
> it is. Reward is zero on all transitions, except those into the goal state, on which it is +1.
> After reaching the goal state (G), the agent returns to the start state (S) to begin a new
> episode. This is a discounted, episodic task with γ = 0.95.
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · b16 · lines 652–669 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> ````text
> The main part of Figure 8.2 shows average learning curves from an experiment in
> which Dyna-Q agents were applied to the maze task. The initial action values were zero,
> the step-size parameter was ↵= 0.1, and the exploration parameter was " = 0.1. When
> selecting greedily among actions, ties were broken randomly. The agents varied in the
> number of planning steps, n, they performed per real step. For each n, the curves show
> the number of steps taken by the agent to reach the goal in each episode, averaged over 30
> repetitions of the experiment. In each repetition, the initial seed for the random number
> generator was held constant across algorithms. Because of this, the ﬁrst episode was
> exactly the same (about 1700 steps) for all values of n, and its data are not shown in
> the ﬁgure. After the ﬁrst episode, performance improved for all values of n, but much
> more rapidly for larger values. Recall that the n = 0 agent is a nonplanning agent, using
> only direct reinforcement learning (one-step tabular Q-learning). This was by far the
> slowest agent on this problem, despite the fact that the parameter values (↵and ") were
> optimized for it. The nonplanning agent took about 25 episodes to reach ("-)optimal
> performance, whereas the n = 5 agent took about ﬁve episodes, and the n = 50 agent
> took only three episodes.
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 186 · book page 164 · visual evidence · lines 673–673 · [[AI Engineer - Attachments/RLbook2020.pdf#page=186|PDF page 186]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=186|View original page]]

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b02 · lines 684–686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> G
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b03 · lines 690–692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> 800
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b04 · lines 696–698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> S
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b05 · lines 702–704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> actions
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b06 · lines 708–710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> 600
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b07 · lines 714–716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> Steps
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b08 · lines 720–725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
>  
>  
> 0 planning steps
> (direct RL only)
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b09 · lines 729–731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> 400
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b10 · lines 735–739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> per
> episode
> 5 planning steps
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b11 · lines 743–747 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
>  
>  
> 50 planning steps
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b12 · lines 751–753 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> 200
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b13 · lines 757–759 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> 14
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b14 · lines 763–765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> 2
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b15 · lines 769–775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> 20
> 10
> 30
> 40
> 50
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b16 · lines 779–781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> Episodes
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b17 · lines 785–789 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> Figure 8.2: A simple maze (inset) and the average learning curves for Dyna-Q agents varying
> in their number of planning steps (n) per real step. The task is to travel from S to G as quickly
> as possible.
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b18 · lines 793–799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> Figure 8.3 shows why the planning agents found the solution so much faster than
> the nonplanning agent. Shown are the policies found by the n = 0 and n = 50 agents
> halfway through the second episode. Without planning (n = 0), each episode adds only
> one additional step to the policy, and so only one step (the last) has been learned so far.
> With planning, again only one step is learned during the ﬁrst episode, but here during
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b19 · lines 803–808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> the second episode an extensive policy has been developed that by the end of the episode
> will reach almost back to the start state. This policy is built by the planning process
> while the agent is still wandering near the start state. By the end of the third episode a
> complete optimal policy will have been found and perfect performance attained.
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b20 · lines 812–818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> G
> WITHOUT PLANNING ( =0)
> WITH PLANNING ( =50)
> n
> n
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b21 · lines 822–824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> G
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b22 · lines 828–830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> S
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b23 · lines 834–836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> S
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · b24 · lines 840–845 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> ````text
> Figure 8.3: Policies found by planning and nonplanning Dyna-Q agents halfway through the
> second episode. The arrows indicate the greedy action in each state; if no arrow is shown for a
> state, then all of its action values were equal. The black square indicates the location of the
> agent.
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 187 · book page 165 · visual evidence · lines 849–849 · [[AI Engineer - Attachments/RLbook2020.pdf#page=187|PDF page 187]]

> Page inventory records 0 embedded image placements and 157 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=187|View original page]]

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b02 · lines 860–870 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> In Dyna-Q, learning and planning are accomplished by exactly the same algorithm,
> operating on real experience for learning and on simulated experience for planning.
> Because planning proceeds incrementally, it is trivial to intermix planning and acting.
> Both proceed as fast as they can. The agent is always reactive and always deliberative,
> responding instantly to the latest sensory information and yet always planning in the
> background. Also ongoing in the background is the model-learning process. As new
> information is gained, the model is updated to better match reality. As the model changes,
> the ongoing planning process will gradually compute a di↵erent way of behaving to match
> the new model.
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b03 · lines 874–876 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> Exercise 8.1 The nonplanning method looks particularly poor in Figure 8.3 because it is
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b04 · lines 880–885 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> a one-step method; a method using multi-step bootstrapping would do better. Do you
> think one of the multi-step bootstrapping methods from Chapter 7 could do as well as
> the Dyna method? Explain why or why not.
> ⇤
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b05 · lines 889–892 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> 8.3
> When the Model Is Wrong
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b06 · lines 896–905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> In the maze example presented in the previous section, the changes in the model were
> relatively modest. The model started out empty, and was then ﬁlled only with exactly
> correct information. In general, we cannot expect to be so fortunate. Models may be
> incorrect because the environment is stochastic and only a limited number of samples
> have been observed, or because the model was learned using function approximation that
> has generalized imperfectly, or simply because the environment has changed and its new
> behavior has not yet been observed. When the model is incorrect, the planning process is
> likely to compute a suboptimal policy.
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b07 · lines 909–915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> In some cases, the suboptimal policy computed by planning quickly leads to the
> discovery and correction of the modeling error. This tends to happen when the model
> is optimistic in the sense of predicting greater reward or better state transitions than
> are actually possible. The planned policy attempts to exploit these opportunities and in
> doing so discovers that they do not exist.
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b08 · lines 919–932 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> Example 8.2: Blocking Maze
> A maze example illustrating this relatively minor
> kind of modeling error and recovery from it is shown in Figure 8.4. Initially, there is a
> short path from start to goal, to the right of the barrier, as shown in the upper left of the
> ﬁgure. After 1000 time steps, the short path is “blocked,” and a longer path is opened up
> along the left-hand side of the barrier, as shown in upper right of the ﬁgure. The graph
> shows average cumulative reward for a Dyna-Q agent and an enhanced Dyna-Q+ agent
> to be described shortly. The ﬁrst part of the graph shows that both Dyna agents found
> the short path within 1000 steps. When the environment changed, the graphs become
> ﬂat, indicating a period during which the agents obtained no reward because they were
> wandering around behind the barrier. After a while, however, they were able to ﬁnd the
> new opening and the new optimal behavior.
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 188 · book page 166 · b09 · lines 936–940 · [[AI Engineer - Attachments/RLbook2020.pdf#page=188|PDF page 188]]

> ````text
> Greater diﬃculties arise when the environment changes to become better than it was
> before, and yet the formerly correct policy does not reveal the improvement. In these
> cases the modeling error may not be detected for a long time, if ever.
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b02 · lines 955–958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> G
> G
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b03 · lines 962–964 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> S
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b04 · lines 968–970 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> S
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b05 · lines 974–976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> 150
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b06 · lines 980–982 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Dyna-Q+
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b07 · lines 986–988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Cumulative
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b08 · lines 992–994 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> reward
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b09 · lines 998–1000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Dyna-Q
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b10 · lines 1004–1006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> 0
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b11 · lines 1010–1016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> 0
> 1000
> 2000
> 3000
> Time steps
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b12 · lines 1020–1024 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Figure 8.4: Average performance of Dyna agents on a blocking task. The left environment
> was used for the ﬁrst 1000 steps, the right environment for the rest. Dyna-Q+ is Dyna-Q with
> an exploration bonus that encourages exploration.
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b13 · lines 1028–1031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> G
> G
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b14 · lines 1035–1037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> S
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b15 · lines 1041–1043 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> S
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b16 · lines 1047–1049 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> 400
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b17 · lines 1053–1055 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Dyna-Q+
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b18 · lines 1059–1061 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Dyna-Q
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b19 · lines 1065–1067 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Cumulative
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b20 · lines 1071–1073 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> reward
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b21 · lines 1077–1079 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> 0
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b22 · lines 1083–1088 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> 0
> 3000
> 6000
> Time steps
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b23 · lines 1092–1096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Figure 8.5: Average performance of Dyna agents on
> a shortcut task. The left environment was used for the
> ﬁrst 3000 steps, the right environment for the rest.
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b24 · lines 1100–1122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> Example 8.3: Shortcut Maze
> The problem caused by this kind of
> environmental change is illustrated
> by the maze example shown in Fig-
> ure 8.5. Initially, the optimal path is
> to go around the left side of the bar-
> rier (upper left). After 3000 steps,
> however, a shorter path is opened up
> along the right side, without disturb-
> ing the longer path (upper right).
> The graph shows that the regular
> Dyna-Q agent never switched to the
> shortcut. In fact, it never realized
> that it existed. Its model said that
> there was no shortcut, so the more it
> planned, the less likely it was to step
> to the right and discover it. Even
> with an "-greedy policy, it is very
> unlikely that an agent will take so
> many exploratory actions as to dis-
> cover the shortcut.
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · b25 · lines 1126–1130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> ````text
> The general problem here is another version of the conﬂict between exploration and
> exploitation. In a planning context, exploration means trying actions that improve the
> model, whereas exploitation means behaving in the optimal way given the current model.
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 189 · book page 167 · visual evidence · lines 1134–1134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=189|PDF page 189]]

> Page inventory records 0 embedded image placements and 36 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=189|View original page]]

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b02 · lines 1145–1147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> We want the agent to explore to ﬁnd changes in the environment, but not so much that
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b03 · lines 1151–1155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> performance is greatly degraded. As in the earlier exploration/exploitation conﬂict, there
> probably is no solution that is both perfect and practical, but simple heuristics are often
> e↵ective.
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b04 · lines 1159–1172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> The Dyna-Q+ agent that did solve the shortcut maze uses one such heuristic. This
> agent keeps track for each state–action pair of how many time steps have elapsed since
> the pair was last tried in a real interaction with the environment. The more time that
> has elapsed, the greater (we might presume) the chance that the dynamics of this pair
> has changed and that the model of it is incorrect. To encourage behavior that tests
> long-untried actions, a special “bonus reward” is given on simulated experiences involving
> these actions. In particular, if the modeled reward for a transition is r, and the transition
> has not been tried in ⌧time steps, then planning updates are done as if that transition
> produced a reward of r + p⌧, for some small . This encourages the agent to keep
> testing all accessible state transitions and even to ﬁnd long sequences of actions in order
> to carry out such tests.1 Of course all this testing has its cost, but in many cases, as in the
> shortcut maze, this kind of computational curiosity is well worth the extra exploration.
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b05 · lines 1176–1182 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> Exercise 8.2
> Why did the Dyna agent with exploration bonus, Dyna-Q+, perform
> better in the ﬁrst phase as well as in the second phase of the blocking and shortcut
> experiments?
> ⇤
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b06 · lines 1186–1188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> Exercise 8.3 Careful inspection of Figure 8.5 reveals that the di↵erence between Dyna-Q+
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b07 · lines 1192–1196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> and Dyna-Q narrowed slightly over the ﬁrst part of the experiment. What is the reason
> for this?
> ⇤
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b08 · lines 1200–1202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> Exercise 8.4 (programming) The exploration bonus described above actually changes
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b09 · lines 1206–1210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> the estimated values of states and actions. Is this necessary? Suppose the bonus p⌧
> was used not in updates, but solely in action selection. That is, suppose the action
> selected was always that for which Q(St, a) + 
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b10 · lines 1214–1216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> p
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b11 · lines 1220–1225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> ⌧(St, a) was maximal. Carry out a
> gridworld experiment that tests and illustrates the strengths and weaknesses of this
> alternate approach.
> ⇤
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b12 · lines 1229–1231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> Exercise 8.5 How might the tabular Dyna-Q algorithm shown on page 164 be modiﬁed
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b13 · lines 1235–1240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> to handle stochastic environments? How might this modiﬁcation perform poorly on
> changing environments such as considered in this section? How could the algorithm be
> modiﬁed to handle stochastic environments and changing environments?
> ⇤
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b15 · lines 1251–1256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> In the Dyna agents presented in the preceding sections, simulated transitions are started in
> state–action pairs selected uniformly at random from all previously experienced pairs. But
> a uniform selection is usually not the best; planning can be much more eﬃcient if simulated
> transitions and updates are focused on particular state–action pairs. For example, consider
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · b16 · lines 1260–1265 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> ````text
> 1The Dyna-Q+ agent was changed in two other ways as well. First, actions that had never been
> tried before from a state were allowed to be considered in the planning step (f) of the Tabular Dyna-Q
> algorithm in the box above. Second, the initial model for such actions was that they would lead back to
> the same state with a reward of zero.
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 190 · book page 168 · visual evidence · lines 1269–1269 · [[AI Engineer - Attachments/RLbook2020.pdf#page=190|PDF page 190]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=190|View original page]]

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 191 · book page 169 · b02 · lines 1280–1293 · [[AI Engineer - Attachments/RLbook2020.pdf#page=191|PDF page 191]]

> ````text
> what happens during the second episode of the ﬁrst maze task (Figure 8.3). At the
> beginning of the second episode, only the state–action pair leading directly into the goal
> has a positive value; the values of all other pairs are still zero. This means that it is
> pointless to perform updates along almost all transitions, because they take the agent
> from one zero-valued state to another, and thus the updates would have no e↵ect. Only
> an update along a transition into the state just prior to the goal, or from it, will change
> any values. If simulated transitions are generated uniformly, then many wasteful updates
> will be made before stumbling onto one of these useful ones. As planning progresses, the
> region of useful updates grows, but planning is still far less eﬃcient than it would be if
> focused where it would do the most good. In the much larger problems that are our real
> objective, the number of states is so large that an unfocused search would be extremely
> ineﬃcient.
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 191 · book page 169 · b03 · lines 1297–1301 · [[AI Engineer - Attachments/RLbook2020.pdf#page=191|PDF page 191]]

> ````text
> This example suggests that search might be usefully focused by working backward from
> goal states. Of course, we do not really want to use any methods speciﬁc to the idea of
> “goal state.” We want methods that work for general reward functions. Goal states are
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 191 · book page 169 · b04 · lines 1305–1319 · [[AI Engineer - Attachments/RLbook2020.pdf#page=191|PDF page 191]]

> ````text
> just a special case, convenient for stimulating intuition. In general, we want to work back
> not just from goal states but from any state whose value has changed. Suppose that the
> values are initially correct given the model, as they were in the maze example prior to
> discovering the goal. Suppose now that the agent discovers a change in the environment
> and changes its estimated value of one state, either up or down. Typically, this will imply
> that the values of many other states should also be changed, but the only useful one-step
> updates are those of actions that lead directly into the one state whose value has been
> changed. If the values of these actions are updated, then the values of the predecessor
> states may change in turn. If so, then actions leading into them need to be updated, and
> then their predecessor states may have changed. In this way one can work backward
> from arbitrary states that have changed in value, either performing useful updates or
> terminating the propagation. This general idea might be termed backward focusing of
> planning computations.
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 191 · book page 169 · b05 · lines 1323–1340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=191|PDF page 191]]

> ````text
> As the frontier of useful updates propagates backward, it often grows rapidly, producing
> many state–action pairs that could usefully be updated. But not all of these will be
> equally useful. The values of some states may have changed a lot, whereas others may
> have changed little. The predecessor pairs of those that have changed a lot are more
> likely to also change a lot. In a stochastic environment, variations in estimated transition
> probabilities also contribute to variations in the sizes of changes and in the urgency with
> which pairs need to be updated. It is natural to prioritize the updates according to a
> measure of their urgency, and perform them in order of priority. This is the idea behind
> prioritized sweeping. A queue is maintained of every state–action pair whose estimated
> value would change nontrivially if updated , prioritized by the size of the change. When
> the top pair in the queue is updated, the e↵ect on each of its predecessor pairs is computed.
> If the e↵ect is greater than some small threshold, then the pair is inserted in the queue
> with the new priority (if there is a previous entry of the pair in the queue, then insertion
> results in only the higher priority entry remaining in the queue). In this way the e↵ects
> of changes are eﬃciently propagated backward until quiescence. The full algorithm for
> the case of deterministic environments is given in the box on the next page.
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b02 · lines 1355–1357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Prioritized sweeping for a deterministic environment
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b03 · lines 1361–1364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Initialize Q(s, a), Model(s, a), for all s, a, and PQueue to empty
> Loop forever:
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b04 · lines 1368–1372 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> (a) S current (nonterminal) state
> (b) A policy(S, Q)
> (c) Take action A; observe resultant reward, R, and state, S0
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b05 · lines 1376–1378 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> (d) Model(S, A) R, S0
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b06 · lines 1382–1386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> (e) P |R + γ maxa Q(S0, a) −Q(S, A)|.
> (f) if P > ✓, then insert S, A into PQueue with priority P
> (g) Loop repeat n times, while PQueue is not empty:
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b07 · lines 1390–1394 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> S, A first(PQueue)
> R, S0 Model(S, A)
> Q(S, A) Q(S, A) + ↵
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b08 · lines 1398–1400 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> R + γ maxa Q(S0, a) −Q(S, A)
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b09 · lines 1404–1406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Loop for all ¯S, ¯A predicted to lead to S:
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b10 · lines 1410–1412 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> ⇥
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b11 · lines 1416–1418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> ⇤
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b12 · lines 1422–1426 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> ¯R predicted reward for ¯S, ¯A, S
> P | ¯R + γ maxa Q(S, a) −Q( ¯S, ¯A)|.
> if P > ✓then insert ¯S, ¯A into PQueue with priority P
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b13 · lines 1430–1432 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 107
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b14 · lines 1436–1438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Dyna-Q
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b15 · lines 1442–1444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 106
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b16 · lines 1448–1450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 105
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b17 · lines 1454–1456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Updates
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b18 · lines 1460–1462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Prioritized
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b19 · lines 1466–1468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 104
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b20 · lines 1472–1474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> sweeping
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b21 · lines 1478–1482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> until
> optimal
> solution
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b22 · lines 1486–1488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 103
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b23 · lines 1492–1494 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 102
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b24 · lines 1498–1500 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 10
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b25 · lines 1504–1512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> 0
> 47
> 94
> 186
> 376
> 752 1504 3008 6016
> Gridworld size (#states)
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b26 · lines 1516–1532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Example 8.4: Prioritized Sweeping
> on Mazes Prioritized sweeping has been
> found to dramatically increase the speed
> at which optimal solutions are found in
> maze tasks, often by a factor of 5 to 10.
> A typical example is shown to the right.
> These data are for a sequence of maze
> tasks of exactly the same structure as the
> one shown in Figure 8.2, except that they
> vary in the grid resolution. Prioritized
> sweeping maintained a decisive advantage
> over unprioritized Dyna-Q. Both systems
> made at most n = 5 updates per environ-
> mental interaction. Adapted from Peng
> and Williams (1993).
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b27 · lines 1536–1542 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Extensions of prioritized sweeping to stochastic environments are straightforward. The
> model is maintained by keeping counts of the number of times each state–action pair has
> been experienced and of what the next states were. It is natural then to update each pair
> not with a sample update, as we have been using so far, but with an expected update,
> taking into account all possible next states and their probabilities of occurring.
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · b28 · lines 1546–1551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> ````text
> Prioritized sweeping is just one way of distributing computations to improve planning
> eﬃciency, and probably not the best way. One of prioritized sweeping’s limitations is that
> it uses expected updates, which in stochastic environments may waste lots of computation
> on low-probability transitions. As we show in the following section, sample updates
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 192 · book page 170 · visual evidence · lines 1555–1555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=192|PDF page 192]]

> Page inventory records 0 embedded image placements and 9 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=192|View original page]]

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 193 · book page 171 · b02 · lines 1566–1569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=193|PDF page 193]]

> ````text
> Example 8.5
> Prioritized Sweeping for Rod Maneuvering
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 193 · book page 171 · b03 · lines 1573–1575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=193|PDF page 193]]

> ````text
> Goal
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 193 · book page 171 · b04 · lines 1579–1581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=193|PDF page 193]]

> ````text
> Start
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 193 · book page 171 · b05 · lines 1585–1609 · [[AI Engineer - Attachments/RLbook2020.pdf#page=193|PDF page 193]]

> ````text
> The objective in this task is to
> maneuver a rod around some awk-
> wardly placed obstacles within a
> limited rectangular work space to a
> goal position in the fewest number
> of steps. The rod can be translated
> along its long axis or perpendicu-
> lar to that axis, or it can be ro-
> tated in either direction around its
> center. The distance of each move-
> ment is approximately 1/20 of the
> work space, and the rotation incre-
> ment is 10 degrees.
> Translations
> are deterministic and quantized to
> one of 20 ⇥20 positions.
> To the
> right is shown the obstacles and the
> shortest solution from start to goal,
> found by prioritized sweeping. This problem is deterministic, but has four actions
> and 14,400 potential states (some of these are unreachable because of the obstacles).
> This problem is probably too large to be solved with unprioritized methods. Figure
> reprinted from Moore and Atkeson (1993).
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 193 · book page 171 · b06 · lines 1613–1624 · [[AI Engineer - Attachments/RLbook2020.pdf#page=193|PDF page 193]]

> ````text
> can in many cases get closer to the true value function with less computation despite
> the variance introduced by sampling. Sample updates can win because they break the
> overall backing-up computation into smaller pieces—those corresponding to individual
> transitions—which then enables it to be focused more narrowly on the pieces that will
> have the largest impact. This idea was taken to what may be its logical limit in the “small
> backups” introduced by van Seijen and Sutton (2013). These are updates along a single
> transition, like a sample update, but based on the probability of the transition without
> sampling, as in an expected update. By selecting the order in which small updates
> are done it is possible to greatly improve planning eﬃciency beyond that possible with
> prioritized sweeping.
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 193 · book page 171 · b07 · lines 1628–1638 · [[AI Engineer - Attachments/RLbook2020.pdf#page=193|PDF page 193]]

> ````text
> We have suggested in this chapter that all kinds of state-space planning can be viewed
> as sequences of value updates, varying only in the type of update, expected or sample,
> large or small, and in the order in which the updates are done. In this section we have
> emphasized backward focusing, but this is just one strategy. For example, another would
> be to focus on states according to how easily they can be reached from the states that
> are visited frequently under the current policy, which might be called forward focusing.
> Peng and Williams (1993) and Barto, Bradtke and Singh (1995) have explored versions
> of forward focusing, and the methods introduced in the next few sections take it to an
> extreme form.
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 193 · book page 171 · visual evidence · lines 1642–1642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=193|PDF page 193]]

> Page inventory records 0 embedded image placements and 415 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=193|View original page]]

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b02 · lines 1653–1656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> 8.5
> Expected vs. Sample Updates
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b03 · lines 1660–1665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> The examples in the previous sections give some idea of the range of possibilities for
> combining methods of learning and planning. In the rest of this chapter, we analyze some
> of the component ideas involved, starting with the relative advantages of expected and
> sample updates.
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b04 · lines 1669–1676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> Much of this book has been about di↵erent kinds of value-function updates, and we
> have considered a great many varieties. Focusing for the moment on one-step updates,
> they vary primarily along three binary dimensions. The ﬁrst two dimensions are whether
> they update state values or action values and whether they estimate the value for the
> optimal policy or for an arbitrary given policy. These two dimensions give rise to four
> classes of updates for approximating the four value functions, q⇤, v⇤, q⇡, and v⇡. The
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b05 · lines 1680–1682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> Expected updates
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b06 · lines 1686–1688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> Sample updates 
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b07 · lines 1692–1695 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> Value
> estimated
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b08 · lines 1699–1701 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> (DP)
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b09 · lines 1705–1707 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> (one-step TD)
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b10 · lines 1711–1713 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b11 · lines 1717–1719 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b12 · lines 1723–1725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> ⇡
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b13 · lines 1729–1731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> a
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b14 · lines 1735–1737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> ⇡
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b15 · lines 1741–1743 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> A
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b16 · lines 1747–1749 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> v⇡(s)
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b17 · lines 1753–1756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> r
> p
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b18 · lines 1760–1762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s0
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b19 · lines 1766–1769 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> S0
> R
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b20 · lines 1773–1775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> policy evaluation
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b21 · lines 1779–1781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> TD(0)
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b22 · lines 1785–1787 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b23 · lines 1791–1793 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> max
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b24 · lines 1797–1799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> a
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b25 · lines 1803–1805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> p
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b26 · lines 1809–1811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> v⇤(s)
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b27 · lines 1815–1818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s0
> r
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b28 · lines 1822–1824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> value iteration
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b29 · lines 1828–1830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s, a
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b30 · lines 1834–1836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s, a
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b31 · lines 1840–1842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> r
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b32 · lines 1846–1848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> p
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b33 · lines 1852–1854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> R
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b34 · lines 1858–1860 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s0
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b35 · lines 1864–1866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> S0
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b36 · lines 1870–1872 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> q⇡(s, a)
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b37 · lines 1876–1899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> other binary dimension is whether the
> updates are expected updates, consider-
> ing all possible events that might hap-
> pen, or sample updates, considering a
> single sample of what might happen.
> These three binary dimensions give rise
> to eight cases, seven of which corre-
> spond to speciﬁc algorithms, as shown
> in the ﬁgure to the right. (The eighth
> case does not seem to correspond to
> any useful update.) Any of these one-
> step updates can be used in planning
> methods. The Dyna-Q agents discussed
> earlier use q⇤sample updates, but they
> could just as well use q⇤expected up-
> dates, or either expected or sample q⇡
> updates. The Dyna-AC system uses v⇡
> sample updates together with a learning
> policy structure (as in Chapter 13). For
> stochastic problems, prioritized sweep-
> ing is always done using one of the ex-
> pected updates.
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b38 · lines 1903–1906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> a0
> ⇡
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b39 · lines 1910–1912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> A0
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b40 · lines 1916–1918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> q-policy evaluation
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b41 · lines 1922–1924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> Sarsa
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b42 · lines 1928–1930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s, a
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b43 · lines 1934–1936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s, a
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b44 · lines 1940–1942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> r
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b45 · lines 1946–1948 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> p
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b46 · lines 1952–1954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> R
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b47 · lines 1958–1960 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> s0
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b48 · lines 1964–1966 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> S0
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b49 · lines 1970–1972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> max
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b50 · lines 1976–1978 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> max
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b51 · lines 1982–1984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> q⇤(s, a)
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b52 · lines 1988–1990 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> a0
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b53 · lines 1994–1996 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> a0
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b54 · lines 2000–2002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> q-value iteration
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b55 · lines 2006–2008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> Q-learning
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b56 · lines 2012–2015 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> Figure 8.6: Backup diagrams for all the one-step
> updates considered in this book.
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · b57 · lines 2019–2031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> ````text
> When we introduced one-step sam-
> ple updates in Chapter 6, we presented
> them as substitutes for expected up-
> dates. In the absence of a distribution
> model, expected updates are not pos-
> sible, but sample updates can be done
> using sample transitions from the envi-
> ronment or a sample model. Implicit in
> that point of view is that expected up-
> dates, if possible, are preferable to sam-
> ple updates. But are they? Expected
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 194 · book page 172 · visual evidence · lines 2035–2035 · [[AI Engineer - Attachments/RLbook2020.pdf#page=194|PDF page 194]]

> Page inventory records 0 embedded image placements and 209 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=194|View original page]]

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b02 · lines 2046–2051 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> updates certainly yield a better estimate because they are uncorrupted by sampling error,
> but they also require more computation, and computation is often the limiting resource
> in planning. To properly assess the relative merits of expected and sample updates for
> planning we must control for their di↵erent computational requirements.
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b03 · lines 2055–2059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> For concreteness, consider the expected and sample updates for approximating q⇤,
> and the special case of discrete states and actions, a table-lookup representation of
> the approximate value function, Q, and a model in the form of estimated dynamics,
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b04 · lines 2063–2065 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> ˆp(s0, r|s, a). The expected update for a state–action pair, s, a, is:
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b05 · lines 2069–2071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> r + γ max
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b06 · lines 2075–2078 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> .
> (8.1)
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b07 · lines 2082–2084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> a0 Q(s0, a0)
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b08 · lines 2088–2090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> Q(s, a) 
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b09 · lines 2094–2096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> ˆp(s0, r|s, a)
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b10 · lines 2100–2102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> s0,r
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b11 · lines 2106–2108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> h
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b12 · lines 2112–2114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> i
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b13 · lines 2118–2120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> X
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b14 · lines 2124–2127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> The corresponding sample update for s, a, given a sample next state and reward, S0 and
> R (from the model), is the Q-learning-like update:
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b15 · lines 2131–2133 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> R + γ max
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b16 · lines 2137–2140 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> ,
> (8.2)
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b17 · lines 2144–2146 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> Q(s, a) Q(s, a) + ↵
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b18 · lines 2150–2152 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> a0 Q(S0, a0) −Q(s, a)
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b19 · lines 2156–2158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> h
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b20 · lines 2162–2164 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> i
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b21 · lines 2168–2170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> where ↵is the usual positive step-size parameter.
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b22 · lines 2174–2189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> The di↵erence between these expected and sample updates is signiﬁcant to the extent
> that the environment is stochastic, speciﬁcally, to the extent that, given a state and
> action, many possible next states may occur with various probabilities. If only one next
> state is possible, then the expected and sample updates given above are identical (taking
> ↵= 1). If there are many possible next states, then there may be signiﬁcant di↵erences.
> In favor of the expected update is that it is an exact computation, resulting in a new
> Q(s, a) whose correctness is limited only by the correctness of the Q(s0, a0) at successor
> states. The sample update is in addition a↵ected by sampling error. On the other hand,
> the sample update is cheaper computationally because it considers only one next state,
> not all possible next states. In practice, the computation required by update operations
> is usually dominated by the number of state–action pairs at which Q is evaluated. For a
> particular starting pair, s, a, let b be the branching factor (i.e., the number of possible
> next states, s0, for which ˆp(s0|s, a) > 0). Then an expected update of this pair requires
> roughly b times as much computation as a sample update.
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b23 · lines 2193–2204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> If there is enough time to complete an expected update, then the resulting estimate is
> generally better than that of b sample updates because of the absence of sampling error.
> But if there is insuﬃcient time to complete an expected update, then sample updates are
> always preferable because they at least make some improvement in the value estimate
> with fewer than b updates. In a large problem with many state–action pairs, we are often
> in the latter situation. With so many state–action pairs, expected updates of all of them
> would take a very long time. Before that we may be much better o↵with a few sample
> updates at many state–action pairs than with expected updates at a few pairs. Given a
> unit of computational e↵ort, is it better devoted to a few expected updates or to b times
> as many sample updates?
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 195 · book page 173 · b24 · lines 2208–2212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=195|PDF page 195]]

> ````text
> Figure 8.7 shows the results of an analysis that suggests an answer to this question. It
> shows the estimation error as a function of computation time for expected and sample
> updates for a variety of branching factors, b. The case considered is that in which all
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b02 · lines 2227–2229 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> 1
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b03 · lines 2233–2236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> expected
> updates
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b04 · lines 2240–2243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> sample
> updates
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b05 · lines 2247–2249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> b = 2 (branching factor)
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b06 · lines 2253–2255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> RMS error
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b07 · lines 2259–2261 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> b =10
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b08 · lines 2265–2268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> in value
> estimate
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b09 · lines 2272–2274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> b =100
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b10 · lines 2278–2281 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> b =1000
> b =10,000
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b11 · lines 2285–2290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> 0
> 0
> 1b
> 2b
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b12 · lines 2294–2297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> Number of                         computations
> max
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b13 · lines 2301–2303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> a0 Q(s0, a0)
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b14 · lines 2307–2309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> Figure 8.7: Comparison of eﬃciency of expected and sample updates.
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b15 · lines 2313–2317 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> b successor states are equally likely and in which the error in the initial estimate is
> 1. The values at the next states are assumed correct, so the expected update reduces
> the error to zero upon its completion. In this case, sample updates reduce the error
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b16 · lines 2321–2323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> according to
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b17 · lines 2327–2329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> b−1
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b18 · lines 2333–2337 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> bt
> where t is the number of sample updates that have been performed
> (assuming sample averages, i.e., ↵= 1/t). The key observation is that for moderately
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b19 · lines 2341–2343 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> q
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b20 · lines 2347–2352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> large b the error falls dramatically with a tiny fraction of b updates. For these cases,
> many state–action pairs could have their values improved dramatically, to within a few
> percent of the e↵ect of an expected update, in the same time that a single state–action
> pair could undergo an expected update.
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b21 · lines 2356–2364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> The advantage of sample updates shown in Figure 8.7 is probably an underestimate of
> the real e↵ect. In a real problem, the values of the successor states would be estimates
> that are themselves updated. By causing estimates to be more accurate sooner, sample
> updates will have a second advantage in that the values backed up from the successor
> states will be more accurate. These results suggest that sample updates are likely to be
> superior to expected updates on problems with large stochastic branching factors and
> too many states to be solved exactly.
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b22 · lines 2368–2375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> Exercise 8.6
> The analysis above assumed that all of the b possible next states were
> equally likely to occur. Suppose instead that the distribution was highly skewed, that
> some of the b states were much more likely to occur than most. Would this strengthen or
> weaken the case for sample updates over expected updates? Support your answer.
> ⇤
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b23 · lines 2379–2382 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> 8.6
> Trajectory Sampling
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · b24 · lines 2386–2390 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> ````text
> In this section we compare two ways of distributing updates. The classical approach, from
> dynamic programming, is to perform sweeps through the entire state (or state–action)
> space, updating each state (or state–action pair) once per sweep. This is problematic
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 196 · book page 174 · visual evidence · lines 2394–2394 · [[AI Engineer - Attachments/RLbook2020.pdf#page=196|PDF page 196]]

> Page inventory records 0 embedded image placements and 30 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=196|View original page]]

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 197 · book page 175 · b02 · lines 2405–2415 · [[AI Engineer - Attachments/RLbook2020.pdf#page=197|PDF page 197]]

> ````text
> on large tasks because there may not be time to complete even one sweep. In many
> tasks the vast majority of the states are irrelevant because they are visited only under
> very poor policies or with very low probability. Exhaustive sweeps implicitly devote
> equal time to all parts of the state space rather than focusing where it is needed. As we
> discussed in Chapter 4, exhaustive sweeps and the equal treatment of all states that they
> imply are not necessary properties of dynamic programming. In principle, updates can
> be distributed any way one likes (to assure convergence, all states or state–action pairs
> must be visited in the limit an inﬁnite number of times; although an exception to this is
> discussed in Section 8.7 below), but in practice exhaustive sweeps are often used.
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 197 · book page 175 · b03 · lines 2419–2433 · [[AI Engineer - Attachments/RLbook2020.pdf#page=197|PDF page 197]]

> ````text
> The second approach is to sample from the state or state–action space according
> to some distribution. One could sample uniformly, as in the Dyna-Q agent, but this
> would su↵er from some of the same problems as exhaustive sweeps. More appealing
> is to distribute updates according to the on-policy distribution, that is, according to
> the distribution observed when following the current policy. One advantage of this
> distribution is that it is easily generated; one simply interacts with the model, following
> the current policy. In an episodic task, one starts in a start state (or according to the
> starting-state distribution) and simulates until the terminal state. In a continuing task,
> one starts anywhere and just keeps simulating. In either case, sample state transitions
> and rewards are given by the model, and sample actions are given by the current policy.
> In other words, one simulates explicit individual trajectories and performs updates at the
> state or state–action pairs encountered along the way. We call this way of generating
> experience and updates trajectory sampling.
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 197 · book page 175 · b04 · lines 2437–2449 · [[AI Engineer - Attachments/RLbook2020.pdf#page=197|PDF page 197]]

> ````text
> It is hard to imagine any eﬃcient way of distributing updates according to the on-policy
> distribution other than by trajectory sampling. If one had an explicit representation
> of the on-policy distribution, then one could sweep through all states, weighting the
> update of each according to the on-policy distribution, but this leaves us again with all
> the computational costs of exhaustive sweeps. Possibly one could sample and update
> individual state–action pairs from the distribution, but even if this could be done eﬃciently,
> what beneﬁt would this provide over simulating trajectories? Even knowing the on-policy
> distribution in an explicit form is unlikely. The distribution changes whenever the policy
> changes, and computing the distribution requires computation comparable to a complete
> policy evaluation. Consideration of such other possibilities makes trajectory sampling
> seem both eﬃcient and elegant.
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 197 · book page 175 · b05 · lines 2453–2461 · [[AI Engineer - Attachments/RLbook2020.pdf#page=197|PDF page 197]]

> ````text
> Is the on-policy distribution of updates a good one? Intuitively it seems like a good
> choice, at least better than the uniform distribution. For example, if you are learning to
> play chess, you study positions that might arise in real games, not random positions of
> chess pieces. The latter may be valid states, but to be able to accurately value them is a
> di↵erent skill from evaluating positions in real games. We will also see in Part II that the
> on-policy distribution has signiﬁcant advantages when function approximation is used.
> Whether or not function approximation is used, one might expect on-policy focusing to
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 197 · book page 175 · b06 · lines 2465–2467 · [[AI Engineer - Attachments/RLbook2020.pdf#page=197|PDF page 197]]

> ````text
> signiﬁcantly improve the speed of planning.
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 197 · book page 175 · b07 · lines 2471–2475 · [[AI Engineer - Attachments/RLbook2020.pdf#page=197|PDF page 197]]

> ````text
> Focusing on the on-policy distribution could be beneﬁcial because it causes vast,
> uninteresting parts of the space to be ignored, or it could be detrimental because it causes
> the same old parts of the space to be updated over and over. We conducted a small
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b02 · lines 2490–2502 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> experiment to assess the e↵ect empirically. To isolate the e↵ect of the update distribution,
> we used entirely one-step expected tabular updates, as deﬁned by (8.1). In the uniform
> case, we cycled through all state–action pairs, updating each in place, and in the on-policy
> case we simulated episodes, all starting in the same state, updating each state–action pair
> that occurred under the current "-greedy policy ("=0.1). The tasks were undiscounted
> episodic tasks, generated randomly as follows. From each of the |S| states, two actions
> were possible, each of which resulted in one of b next states, all equally likely, with a
> di↵erent random selection of b states for each state–action pair. The branching factor, b,
> was the same for all state–action pairs. In addition, on all transitions there was a 0.1
> probability of transition to the terminal state, ending the episode. The expected reward
> on each transition was selected from a Gaussian distribution with mean 0 and variance 1.
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b03 · lines 2506–2509 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> i
> on-pol cy
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b04 · lines 2513–2515 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> b=1
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b05 · lines 2519–2521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 3
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b06 · lines 2525–2527 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
>  
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b07 · lines 2531–2533 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 1,000 STATES
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b08 · lines 2537–2539 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> uniform
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b09 · lines 2543–2545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 2
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b10 · lines 2549–2551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> uniform
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b11 · lines 2555–2558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> Value of
> start state
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b12 · lines 2562–2564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> b=3
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b13 · lines 2568–2570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> on-policy
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b14 · lines 2574–2577 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> under
> greedy
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b15 · lines 2581–2583 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> policy
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b16 · lines 2587–2589 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 1
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b17 · lines 2593–2603 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> At any point in the planning process
> one can stop and exhaustively compute
> v˜⇡(s0), the true value of the start state
> under the greedy policy, ˜⇡, given the cur-
> rent action-value function Q, as an indi-
> cation of how well the agent would do on
> a new episode on which it acted greed-
> ily (all the while assuming the model is
> correct).
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b18 · lines 2607–2609 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> uniform
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b19 · lines 2613–2615 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> b=10
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b20 · lines 2619–2621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> on-policy
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b21 · lines 2625–2627 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 0
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b22 · lines 2631–2633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> expected updates
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b23 · lines 2637–2644 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 0
> 5,000
> 10,000
> 15,000
> 20,000
> Computation time, in full backups
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b24 · lines 2648–2651 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> i
> on-pol cy
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b25 · lines 2655–2657 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> b=1
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b26 · lines 2661–2663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 3
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b27 · lines 2667–2669 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> uniform
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b28 · lines 2673–2675 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 10,000 STATES
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b29 · lines 2679–2681 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 2
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b30 · lines 2685–2688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> Value of
> start state
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b31 · lines 2692–2695 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> under
> greedy
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b32 · lines 2699–2701 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> policy
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b33 · lines 2705–2707 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 1
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b34 · lines 2711–2713 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 0
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b35 · lines 2717–2719 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> expected updates
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b36 · lines 2723–2730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> 0
> 50,000
> 100,000
> 150,000
> 200,000
> Computation time, in full backups
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b37 · lines 2734–2756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> The upper part of the ﬁgure to
> the right shows results averaged over
> 200 sample tasks with 1000 states and
> branching factors of 1, 3, and 10. The
> quality of the policies found is plotted as
> a function of the number of expected up-
> dates completed. In all cases, sampling
> according to the on-policy distribution
> resulted in faster planning initially and
> retarded planning in the long run. The
> e↵ect was stronger, and the initial pe-
> riod of faster planning was longer, at
> smaller branching factors. In other ex-
> periments, we found that these e↵ects
> also became stronger as the number of
> states increased. For example, the lower
> part of the ﬁgure shows results for a
> branching factor of 1 for tasks with
> 10,000 states. In this case the advan-
> tage of on-policy focusing is large and
> long-lasting.
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b38 · lines 2760–2768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> Figure 8.8:
> Relative eﬃciency of updates dis-
> tributed uniformly across the state space versus
> focused on simulated on-policy trajectories, each
> starting in the same state. Results are for randomly
> generated tasks of two sizes and various branching
> factors, b.
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · b39 · lines 2772–2777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> ````text
> All of these results make sense. In the
> short term, sampling according to the
> on-policy distribution helps by focusing
> on states that are near descendants of
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 198 · book page 176 · visual evidence · lines 2781–2781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=198|PDF page 198]]

> Page inventory records 0 embedded image placements and 15 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=198|View original page]]

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b02 · lines 2792–2803 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> the start state. If there are many states and a small branching factor, this e↵ect will be
> large and long-lasting. In the long run, focusing on the on-policy distribution may hurt
> because the commonly occurring states all already have their correct values. Sampling
> them is useless, whereas sampling other states may actually perform some useful work.
> This presumably is why the exhaustive, unfocused approach does better in the long run,
> at least for small problems. These results are not conclusive because they are only for
> problems generated in a particular, random way, but they do suggest that sampling
> according to the on-policy distribution can be a great advantage for large problems, in
> particular for problems in which a small subset of the state–action space is visited under
> the on-policy distribution.
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b03 · lines 2807–2809 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> Exercise 8.7 Some of the graphs in Figure 8.8 seem to be scalloped in their early portions,
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b04 · lines 2813–2817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> particularly the upper graph for b = 1 and the uniform distribution. Why do you think
> this is? What aspects of the data shown support your hypothesis?
> ⇤
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b05 · lines 2821–2823 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> Exercise 8.8 (programming) Replicate the experiment whose results are shown in the
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b06 · lines 2827–2831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> lower part of Figure 8.8, then try the same experiment but with b = 3. Discuss the
> meaning of your results.
> ⇤
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b07 · lines 2835–2838 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> 8.7
> Real-time Dynamic Programming
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b08 · lines 2842–2844 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> Real-time dynamic programming, or RTDP, is an on-policy trajectory-sampling version of
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b09 · lines 2848–2855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> the value-iteration algorithm of dynamic programming (DP). Because it is closely related
> to conventional sweep-based policy iteration, RTDP illustrates in a particularly clear way
> some of the advantages that on-policy trajectory sampling can provide. RTDP updates
> the values of states visited in actual or simulated trajectories by means of expected
> tabular value-iteration updates as deﬁned by (4.10). It is basically the algorithm that
> produced the on-policy results shown in Figure 8.8.
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b10 · lines 2859–2863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> The close connection between RTDP and conventional DP makes it possible to derive
> some theoretical results by adapting existing theory. RTDP is an example of an asyn-
> chronous DP algorithm as described in Section 4.5. Asynchronous DP algorithms are
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b11 · lines 2867–2872 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> not organized in terms of systematic sweeps of the state set; they update state values in
> any order whatsoever, using whatever values of other states happen to be available. In
> RTDP, the update order is dictated by the order states are visited in real or simulated
> trajectories.
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b12 · lines 2876–2879 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> Irrelevant States: 
> unreachable  from any start state
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b13 · lines 2883–2885 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> under any optimal policy
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b14 · lines 2889–2891 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> Start States
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b15 · lines 2895–2898 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> Relevant States
> reachable from some start state 
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b16 · lines 2902–2904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> under some optimal policy
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · b17 · lines 2908–2919 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> ````text
> If trajectories can start only from a designated
> set of start states, and if you are interested in
> the prediction problem for a given policy, then on-
> policy trajectory sampling allows the algorithm to
> completely skip states that cannot be reached by
> the given policy from any of the start states: such
> states are irrelevant to the prediction problem.
> For a control problem, where the goal is to ﬁnd
> an optimal policy instead of evaluating a given
> policy, there might well be states that cannot be
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 199 · book page 177 · visual evidence · lines 2923–2923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=199|PDF page 199]]

> Page inventory records 0 embedded image placements and 16 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=199|View original page]]

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 200 · book page 178 · b02 · lines 2934–2939 · [[AI Engineer - Attachments/RLbook2020.pdf#page=200|PDF page 200]]

> ````text
> reached by any optimal policy from any of the start states, and there is no need to specify
> optimal actions for these irrelevant states. What is needed is an optimal partial policy,
> meaning a policy that is optimal for the relevant states but can specify arbitrary actions,
> or even be undeﬁned, for the irrelevant states.
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 200 · book page 178 · b03 · lines 2943–2953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=200|PDF page 200]]

> ````text
> But ﬁnding such an optimal partial policy with an on-policy trajectory-sampling
> control method, such as Sarsa (Section 6.4), in general requires visiting all state–action
> pairs—even those that will turn out to be irrelevant—an inﬁnite number of times. This
> can be done, for example, by using exploring starts (Section 5.3). This is true for RTDP
> as well: for episodic tasks with exploring starts, RTDP is an asynchronous value-iteration
> algorithm that converges to optimal policies for discounted ﬁnite MDPs (and for the
> undiscounted case under certain conditions). Unlike the situation for a prediction problem,
> it is generally not possible to stop updating any state or state–action pair if convergence
> to an optimal policy is important.
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 200 · book page 178 · b04 · lines 2957–2964 · [[AI Engineer - Attachments/RLbook2020.pdf#page=200|PDF page 200]]

> ````text
> The most interesting result for RTDP is that for certain types of problems satisfying
> reasonable conditions, RTDP is guaranteed to ﬁnd a policy that is optimal on the relevant
> states without visiting every state inﬁnitely often, or even without visiting some states at
> all. Indeed, in some problems, only a small fraction of the states need to be visited. This
> can be a great advantage for problems with very large state sets, where even a single
> sweep may not be feasible.
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 200 · book page 178 · b05 · lines 2968–2976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=200|PDF page 200]]

> ````text
> The tasks for which this result holds are undiscounted episodic tasks for MDPs with
> absorbing goal states that generate zero rewards, as described in Section 3.4. At every step
> of a real or simulated trajectory, RTDP selects a greedy action (breaking ties randomly)
> and applies the expected value-iteration update operation to the current state. It can
> also update the values of an arbitrary collection of other states at each step; for example,
> it can update the values of states visited in a limited-horizon look-ahead search from the
> current state.
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 200 · book page 178 · b06 · lines 2980–2991 · [[AI Engineer - Attachments/RLbook2020.pdf#page=200|PDF page 200]]

> ````text
> For these problems, with each episode beginning in a state randomly chosen from the
> set of start states and ending at a goal state, RTDP converges with probability one to a
> policy that is optimal for all the relevant states provided: (1) the initial value of every
> goal state is zero, (2) there exists at least one policy that guarantees that a goal state
> will be reached with probability one from any start state, (3) all rewards for transitions
> from non-goal states are strictly negative, and (4) all the initial values are equal to, or
> greater than, their optimal values (which can be satisﬁed by simply setting the initial
> values of all states to zero). This result was proved by Barto, Bradtke, and Singh (1995)
> by combining results for asynchronous DP with results about a heuristic search algorithm
> known as learning real-time A* due to Korf (1990).
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 200 · book page 178 · b07 · lines 2995–3003 · [[AI Engineer - Attachments/RLbook2020.pdf#page=200|PDF page 200]]

> ````text
> Tasks having these properties are examples of stochastic optimal path problems, which
> are usually stated in terms of cost minimization instead of as reward maximization as
> we do here. Maximizing the negative returns in our version is equivalent to minimizing
> the costs of paths from a start state to a goal state. Examples of this kind of task are
> minimum-time control tasks, where each time step required to reach a goal produces a
> reward of −1, or problems like the Golf example in Section 3.5, whose objective is to hit
> the hole with the fewest strokes.
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 201 · book page 179 · b02 · lines 3018–3022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=201|PDF page 201]]

> ````text
> Example 8.6: RTDP on the Racetrack
> The racetrack problem of Exercise 5.12
> (page 111) is a stochastic optimal path problem. Comparing RTDP and the conventional
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 201 · book page 179 · b03 · lines 3026–3029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=201|PDF page 201]]

> ````text
> DP value iteration algorithm on an example racetrack problem illustrates some of the
> advantages of on-policy trajectory sampling.
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 201 · book page 179 · b04 · lines 3033–3045 · [[AI Engineer - Attachments/RLbook2020.pdf#page=201|PDF page 201]]

> ````text
> Recall from the exercise that an agent has to learn how to drive a car around a turn
> like those shown in Figure 5.5 and cross the ﬁnish line as quickly as possible while staying
> on the track. Start states are all the zero-speed states on the starting line; the goal states
> are all the states that can be reached in one time step by crossing the ﬁnish line from
> inside the track. Unlike Exercise 5.12, here there is no limit on the car’s speed, so the
> state set is potentially inﬁnite. However, the set of states that can be reached from the
> set of start states via any policy is ﬁnite and can be considered to be the state set of the
> problem. Each episode begins in a randomly selected start state and ends when the car
> crosses the ﬁnish line. The rewards are −1 for each step until the car crosses the ﬁnish
> line. If the car hits the track boundary, it is moved back to a random start state, and the
> episode continues.
> ````

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 201 · book page 179 · b05 · lines 3049–3068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=201|PDF page 201]]

> ````text
> A racetrack similar to the small racetrack on the left of Figure 5.5 has 9,115 states
> reachable from start states by any policy, only 599 of which are relevant, meaning that
> they are reachable from some start state via some optimal policy. (The number of relevant
> states was estimated by counting the states visited while executing optimal actions for
> 107 episodes.)
> The table below compares solving this task by conventional DP and by RTDP. These
> results are averages over 25 runs, each begun with a di↵erent random number seed.
> Conventional DP in this case is value iteration using exhaustive sweeps of the state set,
> with values updated one state at a time in place, meaning that the update for each state
> uses the most recent values of the other states (This is the Gauss-Seidel version of value
> iteration, which was found to be approximately twice as fast as the Jacobi version on
> this problem. See Section 4.8.) No special attention was paid to the ordering of the
> updates; other orderings could have produced faster convergence. Initial values were all
> zero for each run of both methods. DP was judged to have converged when the maximum
> change in a state value over a sweep was less than 10−4, and RTDP was judged to have
> converged when the average time to cross the ﬁnish line over 20 episodes appeared to
> stabilize at an asymptotic number of steps. This version of RTDP updated only the value
> of the current state on each step.
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 201 · book page 179 · b06 · lines 3072–3093 · [[AI Engineer - Attachments/RLbook2020.pdf#page=201|PDF page 201]]

> ````text
> DP
> RTDP
> Average computation to convergence
> 28 sweeps
> 4000 episodes
> Average number of updates to convergence
> 252,784
> 127,600
> Average number of updates per episode
> —
> 31.9
> % of states updated 100 times
> —
> 98.45
> % of states updated 10 times
> —
> 80.51
> % of states updated 0 times
> —
> 3.18
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 201 · book page 179 · b07 · lines 3097–3101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=201|PDF page 201]]

> ````text
> Both methods produced policies averaging between 14 and 15 steps to cross the ﬁnish
> line, but RTDP required only roughly half of the updates that DP did. This is the result
> of RTDP’s on-policy trajectory sampling. Whereas the value of every state was updated
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 201 · book page 179 · visual evidence · lines 3105–3105 · [[AI Engineer - Attachments/RLbook2020.pdf#page=201|PDF page 201]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=201|View original page]]

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 202 · book page 180 · b02 · lines 3116–3121 · [[AI Engineer - Attachments/RLbook2020.pdf#page=202|PDF page 202]]

> ````text
> in each sweep of DP, RTDP focused updates on fewer states. In an average run, RTDP
> updated the values of 98.45% of the states no more than 100 times and 80.51% of the
> states no more than 10 times; the values of about 290 states were not updated at all in
> an average run.
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 202 · book page 180 · b03 · lines 3125–3139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=202|PDF page 202]]

> ````text
> Another advantage of RTDP is that as the value function approaches the optimal
> value function v⇤, the policy used by the agent to generate trajectories approaches an
> optimal policy because it is always greedy with respect to the current value function.
> This is in contrast to the situation in conventional value iteration. In practice, value
> iteration terminates when the value function changes by only a small amount in a sweep,
> which is how we terminated it to obtain the results in the table above. At this point,
> the value function closely approximates v⇤, and a greedy policy is close to an optimal
> policy. However, it is possible that policies that are greedy with respect to the latest
> value function were optimal, or nearly so, long before value iteration terminates. (Recall
> from Chapter 4 that optimal policies can be greedy with respect to many di↵erent
> value functions, not just v⇤.) Checking for the emergence of an optimal policy before
> value iteration converges is not a part of the conventional DP algorithm and requires
> considerable additional computation.
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 202 · book page 180 · b04 · lines 3143–3151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=202|PDF page 202]]

> ````text
> In the racetrack example, by running many test episodes after each DP sweep, with
> actions selected greedily according to the result of that sweep, it was possible to estimate
> the earliest point in the DP computation at which the approximated optimal evaluation
> function was good enough so that the corresponding greedy policy was nearly optimal.
> For this racetrack, a close-to-optimal policy emerged after 15 sweeps of value iteration, or
> after 136,725 value-iteration updates. This is considerably less than the 252,784 updates
> DP needed to converge to v⇤, but still more than the 127,600 updates RTDP required.
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 202 · book page 180 · b05 · lines 3155–3165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=202|PDF page 202]]

> ````text
> Although these simulations are certainly not deﬁnitive comparisons of the RTDP with
> conventional sweep-based value iteration, they illustrate some of advantages of on-policy
> trajectory sampling. Whereas conventional value iteration continued to update the value
> of all the states, RTDP strongly focused on subsets of the states that were relevant to
> the problem’s objective. This focus became increasingly narrow as learning continued.
> Because the convergence theorem for RTDP applies to the simulations, we know that
> RTDP eventually would have focused only on relevant states, i.e., on states making up
> optimal paths. RTDP achieved nearly optimal control with about 50% of the computation
> required by sweep-based value iteration.
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 202 · book page 180 · b06 · lines 3169–3172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=202|PDF page 202]]

> ````text
> 8.8
> Planning at Decision Time
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 202 · book page 180 · b07 · lines 3176–3185 · [[AI Engineer - Attachments/RLbook2020.pdf#page=202|PDF page 202]]

> ````text
> Planning can be used in at least two ways. The one we have considered so far in this
> chapter, typiﬁed by dynamic programming and Dyna, is to use planning to gradually
> improve a policy or value function on the basis of simulated experience obtained from a
> model (either a sample or a distribution model). Selecting actions is then a matter of
> comparing the current state’s action values obtained from a table in the tabular case we
> have thus far considered, or by evaluating a mathematical expression in the approximate
> methods we consider in Part II below. Well before an action is selected for any current
> state St, planning has played a part in improving the table entries, or the function
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 202 · book page 180 · visual evidence · lines 3189–3189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=202|PDF page 202]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=202|View original page]]

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 203 · book page 181 · b02 · lines 3200–3204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=203|PDF page 203]]

> ````text
> approximation parameters, needed to select actions for many states, including St. Used
> this way, planning is not focused on the current state. We call planning used in this way
> background planning.
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 203 · book page 181 · b03 · lines 3208–3219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=203|PDF page 203]]

> ````text
> The other way to use planning is to begin and complete it after encountering each
> new state St, as a computation whose output is the selection of a single action At; on
> the next step planning begins anew with St+1 to produce At+1, and so on. The simplest,
> and almost degenerate, example of this use of planning is when only state values are
> available, and an action is selected by comparing the values of model-predicted next states
> for each action (or by comparing the values of afterstates as in the tic-tac-toe example
> in Chapter 1). More generally, planning used in this way can look much deeper than
> one-step-ahead and evaluate action choices leading to many di↵erent predicted state and
> reward trajectories. Unlike the ﬁrst use of planning, here planning focuses on a particular
> state. We call this decision-time planning.
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 203 · book page 181 · b04 · lines 3223–3229 · [[AI Engineer - Attachments/RLbook2020.pdf#page=203|PDF page 203]]

> ````text
> These two ways of thinking about planning—using simulated experience to gradually
> improve a policy or value function, or using simulated experience to select an action for
> the current state—can blend together in natural and interesting ways, but they have
> tended to be studied separately, and that is a good way to ﬁrst understand them. Let us
> now take a closer look at decision-time planning.
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 203 · book page 181 · b05 · lines 3233–3249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=203|PDF page 203]]

> ````text
> Even when planning is only done at decision time, we can still view it, as we did
> in Section 8.1, as proceeding from simulated experience to updates and values, and
> ultimately to a policy. It is just that now the values and policy are speciﬁc to the current
> state and the action choices available there, so much so that the values and policy created
> by the planning process are typically discarded after being used to select the current
> action. In many applications this is not a great loss because there are very many states
> and we are unlikely to return to the same state for a long time. In general, one may
> want to do a mix of both: focus planning on the current state and store the results
> of planning so as to be that much farther along should one return to the same state
> later. Decision-time planning is most useful in applications in which fast responses are
> not required. In chess playing programs, for example, one may be permitted seconds or
> minutes of computation for each move, and strong programs may plan dozens of moves
> ahead within this time. On the other hand, if low latency action selection is the priority,
> then one is generally better o↵doing planning in the background to compute a policy
> that can then be rapidly applied to each newly encountered state.
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 203 · book page 181 · b06 · lines 3253–3256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=203|PDF page 203]]

> ````text
> 8.9
> Heuristic Search
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 203 · book page 181 · b07 · lines 3260–3270 · [[AI Engineer - Attachments/RLbook2020.pdf#page=203|PDF page 203]]

> ````text
> The classical state-space planning methods in artiﬁcial intelligence are decision-time
> planning methods collectively known as heuristic search. In heuristic search, for each
> state encountered, a large tree of possible continuations is considered. The approximate
> value function is applied to the leaf nodes and then backed up toward the current state
> at the root. The backing up within the search tree is just the same as in the expected
> updates with maxes (those for v⇤and q⇤) discussed throughout this book. The backing
> up stops at the state–action nodes for the current state. Once the backed-up values of
> these nodes are computed, the best of them is chosen as the current action, and then all
> backed-up values are discarded.
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 204 · book page 182 · b02 · lines 3285–3299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=204|PDF page 204]]

> ````text
> In conventional heuristic search no e↵ort is made to save the backed-up values by
> changing the approximate value function. In fact, the value function is generally designed
> by people and never changed as a result of search. However, it is natural to consider
> allowing the value function to be improved over time, using either the backed-up values
> computed during heuristic search or any of the other methods presented throughout
> this book. In a sense we have taken this approach all along. Our greedy, "-greedy, and
> UCB (Section 2.7) action-selection methods are not unlike heuristic search, albeit on a
> smaller scale. For example, to compute the greedy action given a model and a state-value
> function, we must look ahead from each possible action to each possible next state, take
> into account the rewards and estimated values, and then pick the best action. Just as
> in conventional heuristic search, this process computes backed-up values of the possible
> actions, but does not attempt to save them. Thus, heuristic search can be viewed as an
> extension of the idea of a greedy policy beyond a single step.
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 204 · book page 182 · b03 · lines 3303–3309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=204|PDF page 204]]

> ````text
> The point of searching deeper than one step is to obtain better action selections. If one
> has a perfect model and an imperfect action-value function, then in fact deeper search
> will usually yield better policies.2 Certainly, if the search is all the way to the end of
> the episode, then the e↵ect of the imperfect value function is eliminated, and the action
> determined in this way must be optimal. If the search is of suﬃcient depth k such that γk
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 204 · book page 182 · b04 · lines 3313–3326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=204|PDF page 204]]

> ````text
> is very small, then the actions will be correspondingly near optimal. On the other hand,
> the deeper the search, the more computation is required, usually resulting in a slower
> response time. A good example is provided by Tesauro’s grandmaster-level backgammon
> player, TD-Gammon (Section 16.1). This system used TD learning to learn an afterstate
> value function through many games of self-play, using a form of heuristic search to make
> its moves. As a model, TD-Gammon used a priori knowledge of the probabilities of dice
> rolls and the assumption that the opponent always selected the actions that TD-Gammon
> rated as best for it. Tesauro found that the deeper the heuristic search, the better the
> moves made by TD-Gammon, but the longer it took to make each move. Backgammon
> has a large branching factor, yet moves must be made within a few seconds. It was
> only feasible to search ahead selectively a few steps, but even so the search resulted in
> signiﬁcantly better action selections.
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 204 · book page 182 · b05 · lines 3330–3343 · [[AI Engineer - Attachments/RLbook2020.pdf#page=204|PDF page 204]]

> ````text
> We should not overlook the most obvious way in which heuristic search focuses updates:
> on the current state. Much of the e↵ectiveness of heuristic search is due to its search tree
> being tightly focused on the states and actions that might immediately follow the current
> state. You may spend more of your life playing chess than checkers, but when you play
> checkers, it pays to think about checkers and about your particular checkers position,
> your likely next moves, and successor positions. No matter how you select actions, it
> is these states and actions that are of highest priority for updates and where you most
> urgently want your approximate value function to be accurate. Not only should your
> computation be preferentially devoted to imminent events, but so should your limited
> memory resources. In chess, for example, there are far too many possible positions to
> store distinct value estimates for each of them, but chess programs based on heuristic
> search can easily store distinct estimates for the millions of positions they encounter
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 204 · book page 182 · b06 · lines 3347–3349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=204|PDF page 204]]

> ````text
> 2There are interesting exceptions to this (see Pearl, 1984).
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 204 · book page 182 · visual evidence · lines 3353–3353 · [[AI Engineer - Attachments/RLbook2020.pdf#page=204|PDF page 204]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=204|View original page]]

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b02 · lines 3364–3368 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> looking ahead from a single position. This great focusing of memory and computational
> resources on the current decision is presumably the reason why heuristic search can be so
> e↵ective.
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b03 · lines 3372–3386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> The distribution of updates can be altered in similar ways to focus on the current
> state and its likely successors. As a limiting case we might use exactly the methods of
> heuristic search to construct a search tree, and then perform the individual, one-step
> updates from bottom up, as suggested by Figure 8.9. If the updates are ordered in this
> way and a tabular representation is used, then exactly the same overall update would
> be achieved as in depth-ﬁrst heuristic search. Any state-space search can be viewed in
> this way as the piecing together of a large number of individual one-step updates. Thus,
> the performance improvement observed with deeper searches is not due to the use of
> multistep updates as such. Instead, it is due to the focus and concentration of updates
> on states and actions immediately downstream from the current state. By devoting a
> large amount of computation speciﬁcally relevant to the candidate actions, decision-time
> planning can produce better decisions than can be produced by relying on unfocused
> updates.
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b04 · lines 3390–3392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 3
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b05 · lines 3396–3398 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 10
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b06 · lines 3402–3405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 8
> 9
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b07 · lines 3409–3411 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 6
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b08 · lines 3415–3418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 1
> 2
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b09 · lines 3422–3425 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 4
> 5
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b10 · lines 3429–3431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 7
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b11 · lines 3435–3439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> Figure 8.9: Heuristic search can be implemented as a sequence of one-step updates (shown
> here outlined in blue) backing up values from the leaf nodes toward the root. The ordering
> shown here is for a selective depth-ﬁrst search.
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b12 · lines 3443–3446 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> 8.10
> Rollout Algorithms
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · b13 · lines 3450–3456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> ````text
> Rollout algorithms are decision-time planning algorithms based on Monte Carlo control
> applied to simulated trajectories that all begin at the current environment state. They
> estimate action values for a given policy by averaging the returns of many simulated
> trajectories that start with each possible action and then follow the given policy. When
> the action-value estimates are considered to be accurate enough, the action (or one of the
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 205 · book page 183 · visual evidence · lines 3460–3460 · [[AI Engineer - Attachments/RLbook2020.pdf#page=205|PDF page 205]]

> Page inventory records 0 embedded image placements and 137 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=205|View original page]]

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 206 · book page 184 · b02 · lines 3471–3478 · [[AI Engineer - Attachments/RLbook2020.pdf#page=206|PDF page 206]]

> ````text
> actions) having the highest estimated value is executed, after which the process is carried
> out anew from the resulting next state. As explained by Tesauro and Galperin (1997),
> who experimented with rollout algorithms for playing backgammon, the term “rollout”
> comes from estimating the value of a backgammon position by playing out, i.e., “rolling
> out,” the position many times to the game’s end with randomly generated sequences of
> dice rolls, where the moves of both players are made by some ﬁxed policy.
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 206 · book page 184 · b03 · lines 3482–3492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=206|PDF page 206]]

> ````text
> Unlike the Monte Carlo control algorithms described in Chapter 5, the goal of a
> rollout algorithm is not to estimate a complete optimal action-value function, q⇤, or a
> complete action-value function, q⇡, for a given policy ⇡. Instead, they produce Monte
> Carlo estimates of action values only for each current state and for a given policy usually
> called the rollout policy. As decision-time planning algorithms, rollout algorithms make
> immediate use of these action-value estimates, then discard them. This makes rollout
> algorithms relatively simple to implement because there is no need to sample outcomes
> for every state-action pair, and there is no need to approximate a function over either
> the state space or the state-action space.
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 206 · book page 184 · b04 · lines 3496–3509 · [[AI Engineer - Attachments/RLbook2020.pdf#page=206|PDF page 206]]

> ````text
> What then do rollout algorithms accomplish?
> The policy improvement theorem
> described in Section 4.2 tells us that given any two policies ⇡and ⇡0 that are identical
> except that ⇡0(s) = a 6= ⇡(s) for some state s, if q⇡(s, a) ≥v⇡(s), then policy ⇡0 is as good
> as, or better, than ⇡. Moreover, if the inequality is strict, then ⇡0 is in fact better than ⇡.
> This applies to rollout algorithms where s is the current state and ⇡is the rollout policy.
> Averaging the returns of the simulated trajectories produces estimates of q⇡(s, a0) for
> each action a0 2 A(s). Then the policy that selects an action in s that maximizes these
> estimates and thereafter follows ⇡is a good candidate for a policy that improves over
> ⇡. The result is like one step of the policy-iteration algorithm of dynamic programming
> discussed in Section 4.3 (though it is more like one step of asynchronous value iteration
> described in Section 4.5 because it changes the action for just the current state).
> ````

### Evidence r434

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 206 · book page 184 · b05 · lines 3513–3524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=206|PDF page 206]]

> ````text
> In other words, the aim of a rollout algorithm is to improve upon the rollout policy;
> not to ﬁnd an optimal policy. Experience has shown that rollout algorithms can be
> surprisingly e↵ective. For example, Tesauro and Galperin (1997) were surprised by the
> dramatic improvements in backgammon playing ability produced by the rollout method.
> In some applications, a rollout algorithm can produce good performance even if the
> rollout policy is completely random. But the performance of the improved policy depends
> on properties of the rollout policy and the ranking of actions produced by the Monte
> Carlo value estimates. Intuition suggests that the better the rollout policy and the more
> accurate the value estimates, the better the policy produced by a rollout algorithm is
> likely be (but see Gelly and Silver, 2007).
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 206 · book page 184 · b06 · lines 3528–3537 · [[AI Engineer - Attachments/RLbook2020.pdf#page=206|PDF page 206]]

> ````text
> This involves important tradeo↵s because better rollout policies typically mean that
> more time is needed to simulate enough trajectories to obtain good value estimates.
> As decision-time planning methods, rollout algorithms usually have to meet strict time
> constraints. The computation time needed by a rollout algorithm depends on the number
> of actions that have to be evaluated for each decision, the number of time steps in the
> simulated trajectories needed to obtain useful sample returns, the time it takes the rollout
> policy to make decisions, and the number of simulated trajectories needed to obtain good
> Monte Carlo action-value estimates.
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 207 · book page 185 · b02 · lines 3552–3564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=207|PDF page 207]]

> ````text
> Balancing these factors is important in any application of rollout methods, though there
> are several ways to ease the challenge. Because the Monte Carlo trials are independent of
> one another, it is possible to run many trials in parallel on separate processors. Another
> approach is to truncate the simulated trajectories short of complete episodes, correcting
> the truncated returns by means of a stored evaluation function (which brings into play
> all that we have said about truncated returns and updates in the preceding chapters).
> It is also possible, as Tesauro and Galperin (1997) suggest, to monitor the Monte Carlo
> simulations and prune away candidate actions that are unlikely to turn out to be the
> best, or whose values are close enough to that of the current best that choosing them
> instead would make no real di↵erence (though Tesauro and Galperin point out that this
> would complicate a parallel implementation).
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 207 · book page 185 · b03 · lines 3568–3581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=207|PDF page 207]]

> ````text
> We do not ordinarily think of rollout algorithms as learning algorithms because they
> do not maintain long-term memories of values or policies. However, these algorithms take
> advantage of some of the features of reinforcement learning that we have emphasized
> in this book.
> As instances of Monte Carlo control, they estimate action values by
> averaging the returns of a collection of sample trajectories, in this case trajectories of
> simulated interactions with a sample model of the environment. In this way they are
> like reinforcement learning algorithms in avoiding the exhaustive sweeps of dynamic
> programming by trajectory sampling, and in avoiding the need for distribution models
> by relying on sample, instead of expected, updates. Finally, rollout algorithms take
> advantage of the policy improvement property by acting greedily with respect to the
> estimated action values.
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 207 · book page 185 · b04 · lines 3585–3588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=207|PDF page 207]]

> ````text
> 8.11
> Monte Carlo Tree Search
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 207 · book page 185 · b05 · lines 3592–3594 · [[AI Engineer - Attachments/RLbook2020.pdf#page=207|PDF page 207]]

> ````text
> Monte Carlo Tree Search (MCTS) is a recent and strikingly successful example of decision-
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 207 · book page 185 · b06 · lines 3598–3611 · [[AI Engineer - Attachments/RLbook2020.pdf#page=207|PDF page 207]]

> ````text
> time planning. At its base, MCTS is a rollout algorithm as described above, but enhanced
> by the addition of a means for accumulating value estimates obtained from the Monte
> Carlo simulations in order to successively direct simulations toward more highly-rewarding
> trajectories. MCTS is largely responsible for the improvement in computer Go from
> a weak amateur level in 2005 to a grandmaster level (6 dan or more) in 2015. Many
> variations of the basic algorithm have been developed, including a variant that we discuss
> in Section 16.6 that was critical for the stunning 2016 victories of the program AlphaGo
> over an 18-time world champion Go player. MCTS has proved to be e↵ective in a wide
> variety of competitive settings, including general game playing (e.g., see Finnsson and
> Bj¨ornsson, 2008; Genesereth and Thielscher, 2014), but it is not limited to games; it can
> be e↵ective for single-agent sequential decision problems if there is an environment model
> simple enough for fast multistep simulation.
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 207 · book page 185 · b07 · lines 3615–3622 · [[AI Engineer - Attachments/RLbook2020.pdf#page=207|PDF page 207]]

> ````text
> MCTS is executed after encountering each new state to select the agent’s action for
> that state; it is executed again to select the action for the next state, and so on. As in a
> rollout algorithm, each execution is an iterative process that simulates many trajectories
> starting from the current state and running to a terminal state (or until discounting
> makes any further reward negligible as a contribution to the return). The core idea
> of MCTS is to successively focus multiple simulations starting at the current state by
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b02 · lines 3637–3642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> extending the initial portions of trajectories that have received high evaluations from
> earlier simulations. MCTS does not have to retain approximate value functions or policies
> from one action selection to the next, though in many implementations it retains selected
> action values likely to be useful for its next execution.
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b03 · lines 3646–3661 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> For the most part, the actions in the simulated trajectories are generated using a simple
> policy, usually called a rollout policy as it is for simpler rollout algorithms. When both
> the rollout policy and the model do not require a lot of computation, many simulated
> trajectories can be generated in a short period of time. As in any tabular Monte Carlo
> method, the value of a state–action pair is estimated as the average of the (simulated)
> returns from that pair. Monte Carlo value estimates are maintained only for the subset
> of state–action pairs that are most likely to be reached in a few steps, which form a tree
> rooted at the current state, as illustrated in Figure 8.10. MCTS incrementally extends
> the tree by adding nodes representing states that look promising based on the results
> of the simulated trajectories. Any simulated trajectory will pass through the tree and
> then exit it at some leaf node. Outside the tree and at the leaf nodes the rollout policy is
> used for action selections, but at the states inside the tree something better is possible.
> For these states we have value estimates for at least some of the actions, so we can pick
> among them using an informed policy, called the tree policy, that balances exploration
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b04 · lines 3665–3667 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> Repeat while time remains 
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b05 · lines 3671–3676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> Selection
> Simulation
> Expansion
> Backup
> ````

### Evidence r450

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b06 · lines 3680–3682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> Rollout
> ````

### Evidence r451

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b07 · lines 3686–3689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> Tree
>  Policy
> ````

### Evidence r452

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b08 · lines 3693–3695 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> Policy
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · b09 · lines 3699–3706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> ````text
> Figure 8.10: Monte Carlo Tree Search. When the environment changes to a new state, MCTS
> executes as many iterations as possible before an action needs to be selected, incrementally
> building a tree whose root node represents the current state. Each iteration consists of the four
> operations Selection, Expansion (though possibly skipped on some iterations), Simulation,
> and Backup, as explained in the text and illustrated by the bold arrows in the trees. Adapted
> from Chaslot, Bakkes, Szita, and Spronck (2008).
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 208 · book page 186 · visual evidence · lines 3710–3710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=208|PDF page 208]]

> Page inventory records 0 embedded image placements and 347 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=208|View original page]]

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b02 · lines 3721–3724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> and exploitation. For example, the tree policy could select actions using an "-greedy or
> UCB selection rule (Chapter 2).
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b03 · lines 3728–3731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> In more detail, each iteration of a basic version of MCTS consists of the following four
> steps as illustrated in Figure 8.10:
> ````

### Evidence r458

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b04 · lines 3735–3738 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> 1. Selection. Starting at the root node, a tree policy based on the action values
> attached to the edges of the tree traverses the tree to select a leaf node.
> ````

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b05 · lines 3742–3746 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> 2. Expansion. On some iterations (depending on details of the application), the tree
> is expanded from the selected leaf node by adding one or more child nodes reached
> from the selected node via unexplored actions.
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b06 · lines 3750–3753 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> 3. Simulation. From the selected node, or from one of its newly-added child nodes
> (if any), simulation of a complete episode is run with actions selected by the rollout
> ````

### Evidence r461

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b07 · lines 3757–3760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> policy. The result is a Monte Carlo trial with actions selected ﬁrst by the tree
> policy and beyond the tree by the rollout policy.
> ````

### Evidence r462

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b08 · lines 3764–3772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> 4. Backup. The return generated by the simulated episode is backed up to update,
> or to initialize, the action values attached to the edges of the tree traversed by
> the tree policy in this iteration of MCTS. No values are saved for the states and
> actions visited by the rollout policy beyond the tree. Figure 8.10 illustrates this by
> showing a backup from the terminal state of the simulated trajectory directly to the
> state–action node in the tree where the rollout policy began (though in general, the
> entire return over the simulated trajectory is backed up to this state–action node).
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b09 · lines 3776–3789 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> MCTS continues executing these four steps, starting each time at the tree’s root node,
> until no more time is left, or some other computational resource is exhausted. Then,
> ﬁnally, an action from the root node (which still represents the current state of the
> environment) is selected according to some mechanism that depends on the accumulated
> statistics in the tree; for example, it may be an action having the largest action value
> of all the actions available from the root state, or perhaps the action with the largest
> visit count to avoid selecting outliers. This is the action MCTS actually selects. After
> the environment transitions to a new state, MCTS is run again, sometimes starting
> with a tree of a single root node representing the new state, but often starting with a
> tree containing any descendants of this node left over from the tree constructed by the
> previous execution of MCTS; all the remaining nodes are discarded, along with the action
> values associated with them.
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b10 · lines 3793–3800 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> MCTS was ﬁrst proposed to select moves in programs playing two-person competitive
> games, such as Go. For game playing, each simulated episode is one complete play of the
> game in which both players select actions by the tree and rollout policies. Section 16.6
> describes an extension of MCTS used in the AlphaGo program that combines the Monte
> Carlo evaluations of MCTS with action values learned by a deep artiﬁcial neural network
> via self-play reinforcement learning.
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 209 · book page 187 · b11 · lines 3804–3808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=209|PDF page 209]]

> ````text
> Relating MCTS to the reinforcement learning principles we describe in this book
> provides some insight into how it achieves such impressive results. At its base, MCTS is
> a decision-time planning algorithm based on Monte Carlo control applied to simulations
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 210 · book page 188 · b02 · lines 3823–3835 · [[AI Engineer - Attachments/RLbook2020.pdf#page=210|PDF page 210]]

> ````text
> that start from the root state; that is, it is a kind of rollout algorithm as described in
> the previous section. It therefore beneﬁts from online, incremental, sample-based value
> estimation and policy improvement. Beyond this, it saves action-value estimates attached
> to the tree edges and updates them using reinforcement learning’s sample updates. This
> has the e↵ect of focusing the Monte Carlo trials on trajectories whose initial segments
> are common to high-return trajectories previously simulated. Further, by incrementally
> expanding the tree, MCTS e↵ectively grows a lookup table to store a partial action-value
> function, with memory allocated to the estimated values of state–action pairs visited in
> the initial segments of high-yielding sample trajectories. MCTS thus avoids the problem
> of globally approximating an action-value function while it retains the beneﬁt of using
> past experience to guide exploration.
> ````

### Evidence r469

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 210 · book page 188 · b03 · lines 3839–3843 · [[AI Engineer - Attachments/RLbook2020.pdf#page=210|PDF page 210]]

> ````text
> The striking success of decision-time planning by MCTS has deeply inﬂuenced artiﬁcial
> intelligence, and many researchers are studying modiﬁcations and extensions of the basic
> procedure for use in both games and single-agent applications.
> ````

### Evidence r470

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 210 · book page 188 · b04 · lines 3847–3850 · [[AI Engineer - Attachments/RLbook2020.pdf#page=210|PDF page 210]]

> ````text
> 8.12
> Summary of the Chapter
> ````

### Evidence r471

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 210 · book page 188 · b05 · lines 3854–3864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=210|PDF page 210]]

> ````text
> Planning requires a model of the environment. A distribution model consists of the
> probabilities of next states and rewards for possible actions; a sample model produces
> single transitions and rewards generated according to these probabilities.
> Dynamic
> programming requires a distribution model because it uses expected updates, which involve
> computing expectations over all the possible next states and rewards. A sample model,
> on the other hand, is what is needed to simulate interacting with the environment during
> which sample updates, like those used by many reinforcement learning algorithms, can be
> used. Sample models are generally much easier to obtain than distribution models.
> ````

### Evidence r472

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 210 · book page 188 · b06 · lines 3868–3879 · [[AI Engineer - Attachments/RLbook2020.pdf#page=210|PDF page 210]]

> ````text
> We have presented a perspective emphasizing the surprisingly close relationships be-
> tween planning optimal behavior and learning optimal behavior. Both involve estimating
> the same value functions, and in both cases it is natural to update the estimates incre-
> mentally, in a long series of small backing-up operations. This makes it straightforward
> to integrate learning and planning processes simply by allowing both to update the same
> estimated value function. In addition, any of the learning methods can be converted into
> planning methods simply by applying them to simulated (model-generated) experience
> rather than to real experience. In this case learning and planning become even more
> similar; they are possibly identical algorithms operating on two di↵erent sources of
> experience.
> ````

### Evidence r473

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 210 · book page 188 · b07 · lines 3883–3892 · [[AI Engineer - Attachments/RLbook2020.pdf#page=210|PDF page 210]]

> ````text
> It is straightforward to integrate incremental planning methods with acting and model-
> learning.
> Planning, acting, and model-learning interact in a circular fashion (as in
> the diagram on page 162), each producing what the other needs to improve; no other
> interaction among them is either required or prohibited. The most natural approach
> is for all processes to proceed asynchronously and in parallel. If the processes must
> share computational resources, then the division can be handled almost arbitrarily—by
> whatever organization is most convenient and eﬃcient for the task at hand.
> ````

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 210 · book page 188 · b08 · lines 3896–3899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=210|PDF page 210]]

> ````text
> In this chapter we have touched upon a number of dimensions of variation among
> state-space planning methods. One dimension is the variation in the size of updates. The
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 211 · book page 189 · b02 · lines 3914–3925 · [[AI Engineer - Attachments/RLbook2020.pdf#page=211|PDF page 211]]

> ````text
> smaller the updates, the more incremental the planning methods can be. Among the
> smallest updates are one-step sample updates, as in Dyna. Another important dimension
> is the distribution of updates, that is, of the focus of search. Prioritized sweeping focuses
> backward on the predecessors of states whose values have recently changed. On-policy
> trajectory sampling focuses on states or state–action pairs that the agent is likely to
> encounter when controlling its environment. This can allow computation to skip over
> parts of the state space that are irrelevant to the prediction or control problem. Real-
> time dynamic programming, an on-policy trajectory sampling version of value iteration,
> illustrates some of the advantages this strategy has over conventional sweep-based policy
> iteration.
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 211 · book page 189 · b03 · lines 3929–3936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=211|PDF page 211]]

> ````text
> Planning can also focus forward from pertinent states, such as states actually encoun-
> tered during an agent-environment interaction. The most important form of this is when
> planning is done at decision time, that is, as part of the action-selection process. Classical
> heuristic search as studied in artiﬁcial intelligence is an example of this. Other examples
> are rollout algorithms and Monte Carlo Tree Search that beneﬁt from online, incremental,
> sample-based value estimation and policy improvement.
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 211 · book page 189 · b04 · lines 3940–3943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=211|PDF page 211]]

> ````text
> 8.13
> Summary of Part I: Dimensions
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 211 · book page 189 · b05 · lines 3947–3955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=211|PDF page 211]]

> ````text
> This chapter concludes Part I of this book. In it we have tried to present reinforcement
> learning not as a collection of individual methods, but as a coherent set of ideas cutting
> across methods. Each idea can be viewed as a dimension along which methods vary. The
> set of such dimensions spans a large space of possible methods. By exploring this space
> at the level of dimensions we hope to obtain the broadest and most lasting understanding.
> In this section we use the concept of dimensions in method space to recapitulate the view
> of reinforcement learning developed so far in this book.
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 211 · book page 189 · b06 · lines 3959–3968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=211|PDF page 211]]

> ````text
> All of the methods we have explored so far in this book have three key ideas in common:
> ﬁrst, they all seek to estimate value functions; second, they all operate by backing up
> values along actual or possible state trajectories; and third, they all follow the general
> strategy of generalized policy iteration (GPI), meaning that they maintain an approximate
> value function and an approximate policy, and they continually try to improve each on the
> basis of the other. These three ideas are central to the subjects covered in this book. We
> suggest that value functions, backing up value updates, and GPI are powerful organizing
> principles potentially relevant to any model of intelligence, whether artiﬁcial or natural.
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 211 · book page 189 · b07 · lines 3972–3983 · [[AI Engineer - Attachments/RLbook2020.pdf#page=211|PDF page 211]]

> ````text
> Two of the most important dimensions along which the methods vary are shown in
> Figure 8.11. These dimensions have to do with the kind of update used to improve the
> value function. The horizontal dimension is whether they are sample updates (based on a
> sample trajectory) or expected updates (based on a distribution of possible trajectories).
> Expected updates require a distribution model, whereas sample updates need only a
> sample model, or can be done from actual experience with no model at all (another
> dimension of variation). The vertical dimension of Figure 8.11 corresponds to the depth
> of updates, that is, to the degree of bootstrapping. At three of the four corners of the
> space are the three primary methods for estimating values: dynamic programming, TD,
> and Monte Carlo. Along the left edge of the space are the sample-update methods,
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b02 · lines 3998–4001 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> width
> of update
> ````

### Evidence r486

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b03 · lines 4005–4007 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> Temporal-
> ````

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b04 · lines 4011–4014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> Dynamic
> programming
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b05 · lines 4018–4020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> difference
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b06 · lines 4024–4026 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> learning
> ````

### Evidence r490

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b07 · lines 4030–4034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> depth
> (length)
> of update
> ````

### Evidence r491

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b08 · lines 4038–4040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> Monte
> ````

### Evidence r492

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b09 · lines 4044–4047 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> Exhaustive
> search
> ````

### Evidence r493

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b10 · lines 4051–4053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> Carlo
> ````

### Evidence r494

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b11 · lines 4057–4059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> ...
> ````

### Evidence r495

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b12 · lines 4063–4067 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> Figure 8.11: A slice through the space of reinforcement learning methods, highlighting the
> two of the most important dimensions explored in Part I of this book: the depth and width of
> the updates.
> ````

### Evidence r496

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b13 · lines 4071–4076 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> ranging from one-step TD updates to full-return Monte Carlo updates. Between these
> is a spectrum including methods based on n-step updates (and in Chapter 12 we will
> extend this to mixtures of n-step updates such as the λ-updates implemented by eligibility
> traces).
> ````

### Evidence r497

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b14 · lines 4080–4085 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> Dynamic programming methods are shown in the extreme upper-right corner of the
> space because they involve one-step expected updates. The lower-right corner is the
> extreme case of expected updates so deep that they run all the way to terminal states
> (or, in a continuing task, until discounting has reduced the contribution of any further
> ````

### Evidence r498

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b15 · lines 4089–4097 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> rewards to a negligible level). This is the case of exhaustive search. Intermediate methods
> along this dimension include heuristic search and related methods that search and update
> up to a limited depth, perhaps selectively. There are also methods that are intermediate
> along the horizontal dimension. These include methods that mix expected and sample
> updates, as well as the possibility of methods that mix samples and distributions within
> a single update. The interior of the square is ﬁlled in to represent the space of all such
> intermediate methods.
> ````

### Evidence r499

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · b16 · lines 4101–4105 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> ````text
> A third dimension that we have emphasized in this book is the binary distinction
> between on-policy and o↵-policy methods. In the former case, the agent learns the value
> function for the policy it is currently following, whereas in the latter case it learns the
> ````

### Evidence r500

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 212 · book page 190 · visual evidence · lines 4109–4109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=212|PDF page 212]]

> Page inventory records 6 embedded image placements and 125 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=212|View original page]]

### Evidence r502

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b02 · lines 4120–4125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> value function for the policy for a di↵erent policy, often the one that the agent currently
> thinks is best. The policy generating behavior is typically di↵erent from what is currently
> thought best because of the need to explore. This third dimension might be visualized as
> perpendicular to the plane of the page in Figure 8.11.
> ````

### Evidence r503

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b03 · lines 4129–4132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> In addition to the three dimensions just discussed, we have identiﬁed a number of
> others throughout the book:
> ````

### Evidence r504

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b04 · lines 4136–4138 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Deﬁnition of return Is the task episodic or continuing, discounted or undiscounted?
> ````

### Evidence r505

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b05 · lines 4142–4144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Action values vs. state values vs. afterstate values What kind of values should
> ````

### Evidence r506

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b06 · lines 4148–4151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> be estimated? If only state values are estimated, then either a model or a separate
> policy (as in actor–critic methods) is required for action selection.
> ````

### Evidence r507

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b07 · lines 4155–4157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Action selection/exploration How are actions selected to ensure a suitable trade-o↵
> ````

### Evidence r508

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b08 · lines 4161–4165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> between exploration and exploitation? We have considered only the simplest ways to
> do this: "-greedy, optimistic initialization of values, soft-max, and upper conﬁdence
> bound.
> ````

### Evidence r509

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b09 · lines 4169–4171 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Synchronous vs. asynchronous Are the updates for all states performed simultane-
> ````

### Evidence r510

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b10 · lines 4175–4177 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> ously or one by one in some order?
> ````

### Evidence r511

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b11 · lines 4181–4183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Real vs. simulated Should one update based on real experience or simulated experi-
> ````

### Evidence r512

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b12 · lines 4187–4189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> ence? If both, how much of each?
> ````

### Evidence r513

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b13 · lines 4193–4195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Location of updates What states or state–action pairs should be updated? Model-
> ````

### Evidence r514

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b14 · lines 4199–4203 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> free methods can choose only among the states and state–action pairs actually
> encountered, but model-based methods can choose arbitrarily. There are many
> possibilities here.
> ````

### Evidence r515

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b15 · lines 4207–4209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Timing of updates Should updates be done as part of selecting actions, or only after-
> ````

### Evidence r516

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b16 · lines 4213–4215 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> ward?
> ````

### Evidence r517

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b17 · lines 4219–4221 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Memory for updates How long should updated values be retained? Should they be
> ````

### Evidence r518

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b18 · lines 4225–4228 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> retained permanently, or only while computing an action selection, as in heuristic
> search?
> ````

### Evidence r519

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b19 · lines 4232–4240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> Of course, these dimensions are neither exhaustive nor mutually exclusive. Individual
> algorithms di↵er in many other ways as well, and many algorithms lie in several places
> along several dimensions. For example, Dyna methods use both real and simulated
> experience to a↵ect the same value function. It is also perfectly sensible to maintain
> multiple value functions computed in di↵erent ways or over di↵erent state and action
> representations. These dimensions do, however, constitute a coherent set of ideas for
> describing and exploring a wide space of possible methods.
> ````

### Evidence r520

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 213 · book page 191 · b20 · lines 4244–4250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=213|PDF page 213]]

> ````text
> The most important dimension not mentioned here, and not covered in Part I of
> this book, is that of function approximation. Function approximation can be viewed as
> an orthogonal spectrum of possibilities ranging from tabular methods at one extreme
> through state aggregation, a variety of linear methods, and then a diverse set of nonlinear
> methods. This dimension is explored in Part II.
> ````

### Evidence r524

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 214 · book page 192 · b03 · lines 4271–4284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=214|PDF page 214]]

> ````text
> 8.1
> The overall view of planning and learning presented here has developed gradually
> over a number of years, in part by the authors (Sutton, 1990, 1991a, 1991b;
> Barto, Bradtke, and Singh, 1991, 1995; Sutton and Pinette, 1985; Sutton and
> Barto, 1981b); it has been strongly inﬂuenced by Agre and Chapman (1990; Agre
> 1988), Bertsekas and Tsitsiklis (1989), Singh (1993), and others. The authors
> were also strongly inﬂuenced by psychological studies of latent learning (Tolman,
> 1932) and by psychological views of the nature of thought (e.g., Galanter and
> Gerstenhaber, 1956; Craik, 1943; Campbell, 1960; Dennett, 1978). In Part
> III of the book, Section 14.6 relates model-based and model-free methods to
> psychological theories of learning and behavior, and Section 15.11 discusses ideas
> about how the brain might implement these types of methods.
> ````

### Evidence r525

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 214 · book page 192 · b04 · lines 4288–4298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=214|PDF page 214]]

> ````text
> 8.2
> The terms direct and indirect, which we use to describe di↵erent kinds of
> reinforcement learning, are from the adaptive control literature (e.g., Goodwin
> and Sin, 1984), where they are used to make the same kind of distinction. The
> term system identiﬁcation is used in adaptive control for what we call model-
> learning (e.g., Goodwin and Sin, 1984; Ljung and S¨oderstrom, 1983; Young,
> 1984). The Dyna architecture is due to Sutton (1990), and the results in this
> and the next section are based on results reported there. Barto and Singh
> (1990) consider some of the issues in comparing direct and indirect reinforcement
> ````

### Evidence r526

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 214 · book page 192 · b05 · lines 4302–4306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=214|PDF page 214]]

> ````text
> learning methods. Early work extending Dyna to linear function approximation
> was done by Sutton, Szepesv´ari, Geramifard, and Bowling (2008) and by Parr,
> Li, Taylor, Painter-Wakeﬁeld, and Littman (2008).
> ````

### Evidence r527

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 214 · book page 192 · b06 · lines 4310–4320 · [[AI Engineer - Attachments/RLbook2020.pdf#page=214|PDF page 214]]

> ````text
> 8.3
> There have been several works with model-based reinforcement learning that take
> the idea of exploration bonuses and optimistic initialization to its logical extreme,
> in which all incompletely explored choices are assumed maximally rewarding
> and optimal paths are computed to test them. The E3 algorithm of Kearns and
> Singh (2002) and the R-max algorithm of Brafman and Tennenholtz (2003) are
> guaranteed to ﬁnd a near-optimal solution in time polynomial in the number
> of states and actions. This is usually too slow for practical algorithms but is
> probably the best that can be done in the worst case.
> ````

### Evidence r528

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 214 · book page 192 · b07 · lines 4324–4331 · [[AI Engineer - Attachments/RLbook2020.pdf#page=214|PDF page 214]]

> ````text
> 8.4
> Prioritized sweeping was developed simultaneously and independently by Moore
> and Atkeson (1993) and Peng and Williams (1993). The results in the box on
> page 170 are due to Peng and Williams (1993). The results in the box on page 171
> are due to Moore and Atkeson. Key subsequent work in this area includes that
> by McMahan and Gordon (2005) and by van Seijen and Sutton (2013).
> ````

### Evidence r529

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 214 · book page 192 · b08 · lines 4335–4338 · [[AI Engineer - Attachments/RLbook2020.pdf#page=214|PDF page 214]]

> ````text
> 8.5
> This section was strongly inﬂuenced by the experiments of Singh (1993).
> ````

### Evidence r530

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 214 · book page 192 · b09 · lines 4342–4347 · [[AI Engineer - Attachments/RLbook2020.pdf#page=214|PDF page 214]]

> ````text
> 8.6–7
> Trajectory sampling has implicitly been a part of reinforcement learning from
> the outset, but it was most explicitly emphasized by Barto, Bradtke, and Singh
> (1995) in their introduction of RTDP. They recognized that Korf’s (1990) learning
> ````

### Evidence r533

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 215 · book page 193 · b02 · lines 4362–4364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=215|PDF page 215]]

> ````text
> real-time A* (LRTA*) algorithm is an asynchronous DP algorithm that applies
> ````

### Evidence r534

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 215 · book page 193 · b03 · lines 4368–4378 · [[AI Engineer - Attachments/RLbook2020.pdf#page=215|PDF page 215]]

> ````text
> to stochastic problems as well as the deterministic problems on which Korf
> focused. Beyond LRTA*, RTDP includes the option of updating the values of
> many states in the time intervals between the execution of actions. Barto et
> al. (1995) proved the convergence result described here by combining Korf’s (1990)
> convergence proof for LRTA* with the result of Bertsekas (1982) (also Bertsekas
> and Tsitsiklis, 1989) ensuring convergence of asynchronous DP for stochastic
> shortest path problems in the undiscounted case. Combining model-learning
> with RTDP is called Adaptive RTDP, also presented by Barto et al. (1995) and
> discussed by Barto (2011).
> ````

### Evidence r535

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 215 · book page 193 · b04 · lines 4382–4388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=215|PDF page 215]]

> ````text
> 8.9
> For further reading on heuristic search, the reader is encouraged to consult texts
> and surveys such as those by Russell and Norvig (2009) and Korf (1988). Peng
> and Williams (1993) explored a forward focusing of updates much as is suggested
> in this section.
> ````

### Evidence r536

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 215 · book page 193 · b05 · lines 4392–4405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=215|PDF page 215]]

> ````text
> 8.10
> Abramson’s (1990) expected-outcome model is a rollout algorithm applied to two-
> person games in which the play of both simulated players is random. He argued
> that even with random play, it is a “powerful heuristic” that is “precise, accurate,
> easily estimable, eﬃciently calculable, and domain-independent.” Tesauro and
> Galperin (1997) demonstrated the e↵ectiveness of rollout algorithms for improving
> the play of backgammon programs, adopting the term “rollout” from its use
> in evaluating backgammon positions by playing out positions with di↵erent
> randomly generating sequences of dice rolls. Bertsekas, Tsitsiklis, and Wu (1997)
> examine rollout algorithms applied to combinatorial optimization problems, and
> Bertsekas (2013) surveys their use in discrete deterministic optimization problems,
> remarking that they are “often surprisingly e↵ective.”
> ````

### Evidence r537

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods|Source note]] · PDF page 215 · book page 193 · b06 · lines 4409–4417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=215|PDF page 215]]

> ````text
> 8.11
> The central ideas of MCTS were introduced by Coulom (2006) and by Kocsis
> and Szepesv´ari (2006). They built upon previous research with Monte Carlo
> planning algorithms as reviewed by these authors. Browne, Powley, Whitehouse,
> Lucas, Cowling, Rohlfshagen, Tavener, Perez, Samothrakis, and Colton (2012)
> is an excellent survey of MCTS methods and their applications. David Silver
> contributed to the ideas and presentation in this section.
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch08",
  "raw": "Sutton and Barto — RLbook — CH08 Planning and Learning with Tabular Methods.md",
  "title": "Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 181,
    "last": 216
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-planning-chapter": [
      "Sutton and Barto Chapter 8 on planning and learning",
      "artifact",
      "Combines real experience and model-generated experience for tabular control."
    ],
    "rl-distribution-model": [
      "Distribution model",
      "artifact",
      "Returns probabilities for potential successor states and rewards."
    ],
    "rl-sample-model": [
      "Sample model",
      "artifact",
      "Generates a sampled next state and reward when queried with a state and action."
    ],
    "rl-planning": [
      "Planning in reinforcement learning",
      "method",
      "Compute improved behavior from a model instead of only from real-world transitions."
    ],
    "rl-direct-learning": [
      "Direct reinforcement learning",
      "method",
      "Change value estimates or policy from real experience."
    ],
    "rl-model-learning": [
      "Model learning",
      "method",
      "Fit the environment-response model with real observed experience."
    ],
    "dyna-q": [
      "Tabular Dyna-Q",
      "process",
      "Alternate one real step, real experience learning, model update, and simulated updates."
    ],
    "dyna-real-step": [
      "Take action and observe a real transition",
      "step",
      "Use current policy in the real environment."
    ],
    "dyna-direct-update": [
      "Update values from real experience",
      "step",
      "Apply the one-step Q-learning update to the real sample."
    ],
    "dyna-fit-model": [
      "Update the transition model",
      "step",
      "Retain observed successor and reward for that state–action pair in the deterministic example."
    ],
    "dyna-planning-step": [
      "Sample previously seen pair and simulate",
      "step",
      "Retrieve the model output and apply the same update from simulated experience."
    ],
    "rlbook-dyna-maze": [
      "Sutton and Barto Dyna maze experiment",
      "experiment",
      "Vary planning steps per real action and compare speed of finding an efficient route."
    ],
    "dyna-q-plus": [
      "Dyna-Q+",
      "method",
      "Give simulated exploration a recency bonus for state–action pairs that have not been tried in the real environment recently."
    ],
    "prioritized-sweeping": [
      "Prioritized sweeping",
      "method",
      "Queue large predicted changes and their predecessors to focus planning where changes propagate."
    ],
    "rl-expected-backup": [
      "Expected reinforcement learning backup",
      "method",
      "Compute target across successor possibilities under their probabilities."
    ],
    "rl-sample-backup": [
      "Sampled reinforcement learning backup",
      "method",
      "Use one actual or simulated sampled successor in the update."
    ],
    "rl-trajectory-sampling": [
      "Trajectory sampling in planning",
      "method",
      "Focus simulated updates on states and actions visited from relevant start states."
    ],
    "real-time-dynamic-programming": [
      "Real-time dynamic programming",
      "method",
      "Asynchronous value iteration focused on states experienced along trajectories."
    ],
    "decision-time-planning": [
      "Decision-time planning",
      "method",
      "Use model-guided computation to choose an action for the current state."
    ],
    "rl-heuristic-search": [
      "Heuristic search for action choice",
      "method",
      "Use deeper expected backups from successors with a heuristic value estimate on the boundary."
    ],
    "rl-rollout-planning": [
      "Rollout planning",
      "method",
      "Compare candidate actions via sampled follow-on returns from a base policy for the current decision."
    ],
    "monte-carlo-tree-search": [
      "Monte Carlo tree search",
      "process",
      "Build an adaptive partial search tree with simulated trajectories, using estimates to direct future search."
    ],
    "mcts-select": [
      "Select descent through the current tree",
      "step",
      "Apply a tree policy balancing exploration and exploitation to reach a leaf."
    ],
    "mcts-expand": [
      "Expand selected leaf when allowed",
      "step",
      "Add a node or available successor to the explicit search tree."
    ],
    "mcts-simulate": [
      "Simulate from selected state using a rollout policy",
      "step",
      "Sample subsequent decisions to generate a return."
    ],
    "mcts-backup": [
      "Back up simulated return",
      "step",
      "Update action estimates along the visited tree path."
    ],
    "mcts-act": [
      "Select the real action at the root",
      "step",
      "Choose the root decision once planning time or budget is reached."
    ],
    "rlbook-blocking-maze": [
      "Blocking maze",
      "environment",
      "The original short route closes, forcing its replacement by a longer route."
    ],
    "rlbook-shortcut-maze": [
      "Shortcut maze",
      "environment",
      "A new shorter route opens while the known longer route remains viable."
    ],
    "rlbook-sweeping-maze-test": [
      "Prioritized sweeping maze comparison",
      "experiment",
      "Compares prioritized sweeping and ordinary Dyna-Q across several resolutions of the same maze."
    ],
    "rl-random-sample-q-planning": [
      "Random-sample Q-planning",
      "method",
      "Samples experienced state–action pairs through a model and applies one-step Q-law updates."
    ],
    "rl-planning-model-error": [
      "Planning model error",
      "problem",
      "The learned model can give misleading consequences and cause the planner to choose inferior or stale behavior."
    ],
    "rlbook-planning-exercises": [
      "Planning and learning exercises",
      "task",
      "Chapter 8 planning questions and experiments."
    ],
    "rlbook-planning-history": [
      "Planning chapter historical notes",
      "artifact",
      "References for planning, Dyna, prioritized sweeping, RTDP, and decision-time search."
    ],
    "rlbook-rod-maneuvering": [
      "Prioritized sweeping for rod maneuvering",
      "experiment",
      "A deterministic shortest-path problem with obstacles, translations, and rotations."
    ],
    "rlbook-rtpd-racetrack": [
      "RTDP racetrack experiment",
      "experiment",
      "Comparison of RTDP and exhaustive dynamic programming on a racetrack."
    ],
    "rlbook-backup-design": [
      "Dimensions of tabular backup design",
      "concept",
      "Width, depth, and other dimensions that distinguish tabular reinforcement learning methods."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-planning-chapter",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "rl-planning",
      "requires",
      "rl-environment-model",
      "definition",
      [
        "r04",
        "r05",
        "r09",
        "r470",
        "r471"
      ]
    ],
    [
      "rl-distribution-model",
      "subtype_of",
      "rl-environment-model",
      "definition",
      [
        "r07",
        "r471"
      ]
    ],
    [
      "rl-sample-model",
      "subtype_of",
      "rl-environment-model",
      "definition",
      [
        "r07",
        "r08",
        "r471"
      ]
    ],
    [
      "rl-planning",
      "applies",
      "rl-sample-backup",
      "description",
      [
        "r17",
        "r18",
        "r19"
      ]
    ],
    [
      "dyna-q",
      "implements",
      "rl-planning",
      "description",
      [
        "r28",
        "r33",
        "r34",
        "r48",
        "r49",
        "r62",
        "r66"
      ]
    ],
    [
      "dyna-direct-update",
      "applies",
      "rl-direct-learning",
      "description",
      [
        "r34",
        "r37",
        "r108"
      ]
    ],
    [
      "dyna-fit-model",
      "applies",
      "rl-model-learning",
      "description",
      [
        "r34",
        "r37",
        "r66"
      ]
    ],
    [
      "dyna-planning-step",
      "uses",
      "rl-sample-model",
      "description",
      [
        "r48",
        "r49",
        "r66"
      ]
    ],
    [
      "dyna-direct-update",
      "applies",
      "q-learning",
      "description",
      [
        "r66",
        "r108"
      ]
    ],
    [
      "dyna-planning-step",
      "applies",
      "q-learning",
      "description",
      [
        "r66",
        "r108"
      ]
    ],
    [
      "rlbook-dyna-maze",
      "evaluates",
      "dyna-q",
      "reported",
      [
        "r79",
        "r80",
        "r98",
        "r99",
        "r100",
        "r105"
      ]
    ],
    [
      "dyna-q-plus",
      "addresses",
      "rl-exploration-exploitation",
      "description",
      [
        "r111",
        "r112",
        "r114",
        "r128",
        "r139",
        "r140",
        "r141",
        "r145",
        "r146"
      ],
      {
        "scope": "Blocking and shortcut experiments illustrate repairing an inaccurate or outdated model."
      }
    ],
    [
      "prioritized-sweeping",
      "applies",
      "rl-planning",
      "description",
      [
        "r162",
        "r163",
        "r191",
        "r192",
        "r193",
        "r196",
        "r199",
        "r201"
      ],
      {
        "mechanism": "Prioritize predecessor updates by estimated impact; model can store empirical counts in stochastic settings."
      }
    ],
    [
      "rl-expected-backup",
      "uses",
      "rl-distribution-model",
      "definition",
      [
        "r204",
        "r205",
        "r206",
        "r239",
        "r258",
        "r262",
        "r263",
        "r282"
      ]
    ],
    [
      "rl-sample-backup",
      "uses",
      "rl-sample-model",
      "description",
      [
        "r200",
        "r239",
        "r263",
        "r284",
        "r299",
        "r300",
        "r305",
        "r306"
      ]
    ],
    [
      "rl-trajectory-sampling",
      "applies",
      "rl-planning",
      "description",
      [
        "r308",
        "r312",
        "r313",
        "r314",
        "r320",
        "r335",
        "r355",
        "r356",
        "r360"
      ]
    ],
    [
      "real-time-dynamic-programming",
      "applies",
      "asynchronous-rl-dp",
      "definition",
      [
        "r365",
        "r367",
        "r368",
        "r378",
        "r379",
        "r380",
        "r386",
        "r388",
        "r389",
        "r390",
        "r394",
        "r395",
        "r396"
      ]
    ],
    [
      "decision-time-planning",
      "subtype_of",
      "rl-planning",
      "definition",
      [
        "r398",
        "r402",
        "r403",
        "r404",
        "r477",
        "r478"
      ]
    ],
    [
      "rl-heuristic-search",
      "subtype_of",
      "decision-time-planning",
      "definition",
      [
        "r406",
        "r410",
        "r411",
        "r412",
        "r417",
        "r418",
        "r426"
      ]
    ],
    [
      "rl-rollout-planning",
      "subtype_of",
      "decision-time-planning",
      "definition",
      [
        "r427",
        "r431",
        "r432",
        "r433",
        "r438",
        "r439"
      ]
    ],
    [
      "rl-rollout-planning",
      "applies",
      "score-rollout",
      "description",
      [
        "r431",
        "r432"
      ],
      {
        "scope": "Uses sampled cumulative rewards from a base policy for local action comparison."
      }
    ],
    [
      "monte-carlo-tree-search",
      "subtype_of",
      "decision-time-planning",
      "definition",
      [
        "r440",
        "r442",
        "r446",
        "r447",
        "r453",
        "r468",
        "r469"
      ]
    ],
    [
      "monte-carlo-tree-search",
      "uses",
      "rl-rollout-planning",
      "definition",
      [
        "r442",
        "r447",
        "r468"
      ]
    ],
    [
      "mcts-select",
      "applies",
      "rl-exploration-exploitation",
      "description",
      [
        "r446",
        "r463"
      ]
    ],
    [
      "mcts-backup",
      "uses",
      "rl-return",
      "description",
      [
        "r462"
      ]
    ],
    [
      "rlbook-planning-chapter",
      "uses",
      "rl-expected-backup",
      "description",
      [
        "r479",
        "r480",
        "r495",
        "r496",
        "r497",
        "r502",
        "r508",
        "r514"
      ]
    ],
    [
      "dyna-q",
      "has_step",
      "dyna-real-step",
      "description",
      [
        "r66"
      ]
    ],
    [
      "dyna-q",
      "has_step",
      "dyna-direct-update",
      "description",
      [
        "r34",
        "r66"
      ]
    ],
    [
      "dyna-q",
      "has_step",
      "dyna-fit-model",
      "description",
      [
        "r34",
        "r66"
      ]
    ],
    [
      "dyna-q",
      "has_step",
      "dyna-planning-step",
      "description",
      [
        "r48",
        "r66"
      ]
    ],
    [
      "dyna-real-step",
      "precedes",
      "dyna-direct-update",
      "description",
      [
        "r66"
      ],
      {
        "workflow": "dyna-q"
      }
    ],
    [
      "dyna-direct-update",
      "precedes",
      "dyna-fit-model",
      "description",
      [
        "r66"
      ],
      {
        "workflow": "dyna-q"
      }
    ],
    [
      "dyna-fit-model",
      "precedes",
      "dyna-planning-step",
      "description",
      [
        "r48",
        "r66"
      ],
      {
        "workflow": "dyna-q"
      }
    ],
    [
      "dyna-planning-step",
      "repeats",
      "dyna-real-step",
      "description",
      [
        "r66"
      ],
      {
        "workflow": "dyna-q",
        "condition": "After the allocated planning updates, return to acting in the environment."
      }
    ],
    [
      "monte-carlo-tree-search",
      "has_step",
      "mcts-select",
      "description",
      [
        "r453",
        "r463"
      ]
    ],
    [
      "monte-carlo-tree-search",
      "has_step",
      "mcts-expand",
      "description",
      [
        "r459"
      ]
    ],
    [
      "monte-carlo-tree-search",
      "has_step",
      "mcts-simulate",
      "description",
      [
        "r447",
        "r453"
      ]
    ],
    [
      "monte-carlo-tree-search",
      "has_step",
      "mcts-backup",
      "description",
      [
        "r462"
      ]
    ],
    [
      "monte-carlo-tree-search",
      "has_step",
      "mcts-act",
      "description",
      [
        "r453",
        "r463"
      ]
    ],
    [
      "mcts-select",
      "precedes",
      "mcts-expand",
      "description",
      [
        "r453",
        "r459"
      ],
      {
        "workflow": "monte-carlo-tree-search"
      }
    ],
    [
      "mcts-expand",
      "precedes",
      "mcts-simulate",
      "description",
      [
        "r453",
        "r459"
      ],
      {
        "workflow": "monte-carlo-tree-search"
      }
    ],
    [
      "mcts-simulate",
      "precedes",
      "mcts-backup",
      "description",
      [
        "r462"
      ],
      {
        "workflow": "monte-carlo-tree-search"
      }
    ],
    [
      "mcts-backup",
      "branches_to",
      "mcts-act",
      "description",
      [
        "r463"
      ],
      {
        "workflow": "monte-carlo-tree-search",
        "condition": "Decision-time budget or planning stopping rule is reached."
      }
    ],
    [
      "mcts-backup",
      "repeats",
      "mcts-select",
      "description",
      [
        "r463"
      ],
      {
        "workflow": "monte-carlo-tree-search",
        "condition": "Budget remains; begin another iteration at the root."
      }
    ],
    [
      "rlbook-planning-chapter",
      "contains",
      "rlbook-blocking-maze",
      "illustration",
      [
        "r114"
      ]
    ],
    [
      "rlbook-blocking-maze",
      "compares",
      "dyna-q",
      "observation",
      [
        "r114"
      ],
      {
        "change": "Original short path is blocked after 1000 time steps"
      }
    ],
    [
      "rlbook-blocking-maze",
      "compares",
      "dyna-q-plus",
      "observation",
      [
        "r114"
      ],
      {
        "outcome": "Both agents pause in cumulative reward and eventually find the new route"
      }
    ],
    [
      "rlbook-planning-chapter",
      "contains",
      "rlbook-shortcut-maze",
      "illustration",
      [
        "r140"
      ]
    ],
    [
      "dyna-q",
      "runs_in",
      "rlbook-shortcut-maze",
      "observation",
      [
        "r140"
      ],
      {
        "condition": "The shorter path opens after 3000 steps, without disturbing the known path",
        "outcome": "Regular Dyna-Q never switched to the shortcut in the reported test"
      }
    ],
    [
      "rlbook-sweeping-maze-test",
      "compares",
      "prioritized-sweeping",
      "observation",
      [
        "r191"
      ]
    ],
    [
      "rlbook-sweeping-maze-test",
      "compares",
      "dyna-q",
      "observation",
      [
        "r191"
      ],
      {
        "condition": "Both systems make at most five updates per environmental interaction"
      }
    ],
    [
      "rl-planning",
      "uses",
      "generalized-policy-iteration",
      "description",
      [
        "r11",
        "r12",
        "r14",
        "r472",
        "r481"
      ],
      {
        "common_structure": "Incremental updates to value functions support improvements to behavior both from modeled and from actual experience."
      }
    ],
    [
      "rl-random-sample-q-planning",
      "uses",
      "rl-sample-model",
      "description",
      [
        "r22",
        "r45"
      ]
    ],
    [
      "dyna-q",
      "uses",
      "rl-random-sample-q-planning",
      "description",
      [
        "r27",
        "r30",
        "r43",
        "r44",
        "r45",
        "r63"
      ],
      {
        "scope": "Act, learn directly, update the model, and plan interleaved. The conceptual processes can operate concurrently."
      }
    ],
    [
      "dyna-q",
      "warns_about",
      "rl-planning-model-error",
      "description",
      [
        "r113",
        "r115"
      ],
      {
        "conditions": "An overly optimistic wrong model may be disproven during exploitation. A previously adequate model may never lead to a new shortcut."
      }
    ],
    [
      "dyna-q-plus",
      "mitigates",
      "rl-planning-model-error",
      "description",
      [
        "r158"
      ],
      {
        "mechanism": "Admit untried actions to planning, initialized as zero-reward self-transitions before adding the exploration bonus."
      }
    ],
    [
      "prioritized-sweeping",
      "uses",
      "rl-transition-model",
      "description",
      [
        "r157",
        "r161",
        "r164"
      ],
      {
        "priority": "Spend planning effort on predecessors with promising value changes instead of uniformly picking already observed pairs."
      }
    ],
    [
      "rl-sample-backup",
      "compares",
      "rl-expected-backup",
      "description",
      [
        "r259",
        "r283"
      ],
      {
        "tradeoff": "A full expected update removes sampling error but costs more at large branching factor. A sample can be completed within a smaller fixed budget."
      }
    ],
    [
      "rl-trajectory-sampling",
      "uses",
      "rl-on-policy-state-distribution",
      "description",
      [
        "r309",
        "r315",
        "r317",
        "r357"
      ],
      {
        "tradeoff": "Concentrates effort on likely states, with possible overinvestment in repeatedly traversed areas."
      }
    ],
    [
      "rl-rollout-planning",
      "has_constraint",
      {
        "value": "More expensive rollout policies can reduce the number of simulated trajectories that fit the decision-time budget.",
        "datatype": "text"
      },
      "description",
      [
        "r435"
      ]
    ],
    [
      "monte-carlo-tree-search",
      "applies",
      "monte-carlo-rl",
      "description",
      [
        "r443",
        "r458",
        "r460",
        "r464",
        "r465",
        "r537"
      ],
      {
        "scope": "At each real decision, collect complete or truncated simulated trajectories from the current root and use their returns to update the tree."
      }
    ],
    [
      "rl-planning",
      "has_value",
      {
        "value": "A model generates predictions or simulated transitions. State-space planning uses those experiences for value backups and derives a policy from the resulting values. Plan-space methods operate on candidates such as plans.",
        "datatype": "text"
      },
      "description",
      [
        "r07",
        "r08",
        "r09",
        "r10",
        "r11",
        "r12",
        "r13",
        "r14",
        "r15",
        "r17",
        "r18",
        "r19"
      ],
      {
        "diagram": "Model, experience, backup, value, policy"
      }
    ],
    [
      "rl-random-sample-q-planning",
      "has_value",
      {
        "value": "Sample a state–action pair S,A, obtain (R,S′) from the model, then Q(S,A) ← Q(S,A)+α[R+γmaxₐQ(S′,a)−Q(S,A)].",
        "datatype": "math"
      },
      "definition",
      [
        "r20",
        "r21",
        "r22",
        "r23",
        "r24",
        "r25",
        "r26",
        "r27",
        "r31"
      ],
      {
        "listing": "Random-sample one-step tabular Q-planning"
      }
    ],
    [
      "dyna-q",
      "has_value",
      {
        "value": "Act using the current policy, update from the real transition, train the model on it, and use the model for additional simulated updates. Search control chooses the simulated starting pairs. The feedback diagrams distinguish the real and simulated pathways feeding the same value function.",
        "datatype": "text"
      },
      "description",
      [
        "r29",
        "r30",
        "r33",
        "r34",
        "r35",
        "r36",
        "r37",
        "r38",
        "r39",
        "r40",
        "r41",
        "r42",
        "r43",
        "r44",
        "r45",
        "r46",
        "r48",
        "r49",
        "r50",
        "r51",
        "r52",
        "r53",
        "r54",
        "r55",
        "r56",
        "r57",
        "r58",
        "r59",
        "r60",
        "r61",
        "r62",
        "r63",
        "r64"
      ],
      {
        "figure": "8.1"
      }
    ],
    [
      "dyna-q",
      "has_value",
      {
        "value": "Each real step chooses ε-greedily, takes the action, updates Q toward the real one-step Q target and stores reward and successor in the deterministic model. Repeat n times by uniformly sampling a previously seen state then a previously taken action there, retrieving the model transition and applying the same update.",
        "datatype": "text"
      },
      "description",
      [
        "r66",
        "r67",
        "r68",
        "r69",
        "r70",
        "r71",
        "r72",
        "r73",
        "r74",
        "r75",
        "r76",
        "r77",
        "r78",
        "r81"
      ],
      {
        "listing": "Tabular Dyna-Q"
      }
    ],
    [
      "rlbook-dyna-maze",
      "has_value",
      {
        "value": "In a 47-state maze with four deterministic moves, transitions into the goal yield +1 and others 0, with γ=.95, α=.1, ε=.1, and Q=0 initially. Across 30 runs, n=0,5,50 reach near-optimal performance after about 25,5,3 episodes respectively. In the second episode planning has already propagated useful values far from the goal.",
        "datatype": "text"
      },
      "illustration",
      [
        "r79",
        "r80",
        "r83",
        "r84",
        "r85",
        "r86",
        "r87",
        "r88",
        "r89",
        "r90",
        "r91",
        "r92",
        "r93",
        "r94",
        "r95",
        "r96",
        "r97",
        "r98",
        "r99",
        "r100",
        "r101",
        "r102",
        "r103",
        "r104",
        "r105",
        "r106",
        "r108"
      ],
      {
        "example": "8.1",
        "figures": "8.2–8.3"
      }
    ],
    [
      "rlbook-planning-exercises",
      "has_value",
      {
        "value": "Compare multi-step bootstrapping with one-step direct RL and with Dyna in the maze.",
        "datatype": "text"
      },
      "description",
      [
        "r109",
        "r110"
      ],
      {
        "exercise": "8.1"
      }
    ],
    [
      "rlbook-blocking-maze",
      "has_value",
      {
        "value": "At step 1000, a barrier blocks the formerly short route and opens a passage on the other side. The cumulative-reward curves show a flat period while the agents find the new route. Dyna-Q+ recovers sooner and draws more reward.",
        "datatype": "text"
      },
      "illustration",
      [
        "r112",
        "r113",
        "r114",
        "r115",
        "r118",
        "r119",
        "r120",
        "r121",
        "r122",
        "r123",
        "r124",
        "r125",
        "r126",
        "r127",
        "r128",
        "r142"
      ],
      {
        "example": "8.2",
        "figure": "8.4"
      }
    ],
    [
      "rlbook-shortcut-maze",
      "has_value",
      {
        "value": "At step 3000 a shorter route opens on the right without invalidating the existing left route. Ordinary Dyna-Q keeps using the old path. Dyna-Q+ discovers the shortcut.",
        "datatype": "text"
      },
      "illustration",
      [
        "r129",
        "r130",
        "r131",
        "r132",
        "r133",
        "r134",
        "r135",
        "r136",
        "r137",
        "r138",
        "r139",
        "r140",
        "r141",
        "r142",
        "r144",
        "r145"
      ],
      {
        "example": "8.3",
        "figure": "8.5"
      }
    ],
    [
      "dyna-q-plus",
      "has_value",
      {
        "value": "For a modeled action last tried τ steps ago, the planning reward adds κ√τ. At newly seen states the model can also represent actions never tried as self-transitions with zero reward. The bonus rewards checking stale model predictions.",
        "datatype": "text"
      },
      "description",
      [
        "r146",
        "r158"
      ],
      {
        "condition": "Exploration bonus used for simulated updates."
      }
    ],
    [
      "rlbook-planning-exercises",
      "has_value",
      {
        "value": "Explain performance before the model changes and late narrowing of the curves, test a bonus only in action selection, and adapt the model to stochastic and changing environments.",
        "datatype": "text"
      },
      "description",
      [
        "r147",
        "r148",
        "r149",
        "r150",
        "r151",
        "r152",
        "r153",
        "r154",
        "r155",
        "r159"
      ],
      {
        "exercises": "8.2–8.5"
      }
    ],
    [
      "prioritized-sweeping",
      "has_value",
      {
        "value": "After a surprising transition, back up its value and expand the search backward to its modeled predecessors. Queue a pair whenever its absolute one-step update error exceeds θ. Pop the highest priority pair and recompute the priorities of its predecessors after updating it.",
        "datatype": "text"
      },
      "description",
      [
        "r157",
        "r161",
        "r162",
        "r163",
        "r164",
        "r167",
        "r168",
        "r169",
        "r170",
        "r171",
        "r172",
        "r173",
        "r174",
        "r175",
        "r176",
        "r177",
        "r194"
      ],
      {
        "listing": "Prioritized sweeping for a deterministic environment"
      }
    ],
    [
      "rlbook-sweeping-maze-test",
      "has_value",
      {
        "value": "Dyna-Q and prioritized sweeping each use at most five updates per interaction across mazes of increasing resolution. Prioritized sweeping needs roughly five to ten times fewer updates in this family to get an optimal solution.",
        "datatype": "text"
      },
      "illustration",
      [
        "r178",
        "r179",
        "r180",
        "r181",
        "r182",
        "r183",
        "r184",
        "r185",
        "r186",
        "r187",
        "r188",
        "r189",
        "r190",
        "r191",
        "r194"
      ],
      {
        "example": "8.4"
      }
    ],
    [
      "prioritized-sweeping",
      "has_value",
      {
        "value": "For stochastic dynamics one can track transition counts and take a full expected backup. Computing per-transition probability-weighted small backups allows finer control of where computation is spent. Forward prioritization instead emphasizes states reachable from the current policy or state.",
        "datatype": "text"
      },
      "description",
      [
        "r192",
        "r193",
        "r200",
        "r201"
      ],
      {
        "extension": "Stochastic and forward-focused planning"
      }
    ],
    [
      "rlbook-rod-maneuvering",
      "uses",
      "prioritized-sweeping",
      "illustration",
      [
        "r196",
        "r197",
        "r198",
        "r199",
        "r202"
      ],
      {
        "example": "8.5"
      }
    ],
    [
      "rlbook-rod-maneuvering",
      "has_value",
      {
        "value": "The figure shows a shortest sequence around obstacles with translations and 10° rotations. The deterministic task has 20×20 positions, 36 angles, 14,400 potential states, and four listed actions.",
        "datatype": "text"
      },
      "illustration",
      [
        "r196",
        "r197",
        "r198",
        "r199",
        "r202"
      ],
      {
        "example": "8.5"
      }
    ],
    [
      "rl-expected-backup",
      "has_value",
      {
        "value": "Figure 8.6 compares expected policy evaluation with TD(0), q-policy evaluation with Sarsa, and q-value iteration with Q-learning, and shows state-value iteration for state-optimal values. Branching can occur at actions, successor transitions, and the successor’s actions.",
        "datatype": "text"
      },
      "description",
      [
        "r205",
        "r206",
        "r207",
        "r208",
        "r209",
        "r210",
        "r211",
        "r212",
        "r213",
        "r214",
        "r215",
        "r216",
        "r217",
        "r218",
        "r219",
        "r220",
        "r221",
        "r222",
        "r223",
        "r224",
        "r225",
        "r226",
        "r227",
        "r228",
        "r229",
        "r230",
        "r231",
        "r232",
        "r233",
        "r234",
        "r235",
        "r236",
        "r237",
        "r238",
        "r239",
        "r240",
        "r241",
        "r242",
        "r243",
        "r244",
        "r245",
        "r246",
        "r247",
        "r248",
        "r249",
        "r250",
        "r251",
        "r252",
        "r253",
        "r254",
        "r255",
        "r256",
        "r257",
        "r258",
        "r259",
        "r260"
      ],
      {
        "figure": "8.6"
      }
    ],
    [
      "rl-expected-backup",
      "has_value",
      {
        "value": "Q(s,a) ← Σₛ′,ᵣ p̂(s′,r∣s,a)[r+γmaxₐ′Q(s′,a′)]",
        "datatype": "math"
      },
      "definition",
      [
        "r262",
        "r263",
        "r264",
        "r265",
        "r266",
        "r267",
        "r268",
        "r269",
        "r270",
        "r271",
        "r272",
        "r273"
      ],
      {
        "equation": "8.1"
      }
    ],
    [
      "rl-sample-backup",
      "has_value",
      {
        "value": "Q(s,a) ← Q(s,a)+α[R+γmaxₐ′Q(S′,a′)−Q(s,a)]",
        "datatype": "math"
      },
      "definition",
      [
        "r274",
        "r275",
        "r276",
        "r277",
        "r278",
        "r279",
        "r280",
        "r281",
        "r282",
        "r283",
        "r284"
      ],
      {
        "equation": "8.2",
        "condition": "Draw the successor and reward from the model."
      }
    ],
    [
      "rl-sample-backup",
      "has_value",
      {
        "value": "The simulated comparison has b equiprobable successors. One expected update costs b successor computations, while after t samples the depicted normalized RMS term is √[(b−1)/(bt)]. Sampling is particularly competitive when b is large and updates can be spread across many pairs.",
        "datatype": "text"
      },
      "description",
      [
        "r287",
        "r288",
        "r289",
        "r290",
        "r291",
        "r292",
        "r293",
        "r294",
        "r295",
        "r296",
        "r297",
        "r298",
        "r299",
        "r300",
        "r301",
        "r302",
        "r303",
        "r304",
        "r305",
        "r306",
        "r310"
      ],
      {
        "figure": "8.7"
      }
    ],
    [
      "rlbook-planning-exercises",
      "has_value",
      {
        "value": "Assess how highly skewed successor probabilities change the computation tradeoff between expected and sample updates.",
        "datatype": "text"
      },
      "description",
      [
        "r307"
      ],
      {
        "exercise": "8.6"
      }
    ],
    [
      "rl-trajectory-sampling",
      "has_value",
      {
        "value": "Uniform expected updates sweep all pairs, while on-policy sampling follows trajectories and visits the states emphasized by the policy. In the comparison, updates themselves remain expected, isolating where the updates occur.",
        "datatype": "text"
      },
      "description",
      [
        "r309",
        "r312",
        "r313",
        "r314",
        "r315",
        "r316",
        "r317",
        "r320"
      ],
      {
        "section": "8.6"
      }
    ],
    [
      "rl-trajectory-sampling",
      "has_value",
      {
        "value": "The model uses two actions, b equally likely random successors for each pair, .1 probability of termination, and Gaussian rewards of mean 0 and variance 1. Figure 8.8 evaluates greedy start-state value against expected-backup count, with ε=.1 rollouts. On-policy planning leads initially, especially at b=1 and with 10,000 states, while uniform sweeps sometimes catch up or do better late.",
        "datatype": "text"
      },
      "illustration",
      [
        "r321",
        "r322",
        "r323",
        "r324",
        "r325",
        "r326",
        "r327",
        "r328",
        "r329",
        "r330",
        "r331",
        "r332",
        "r333",
        "r334",
        "r335",
        "r336",
        "r337",
        "r338",
        "r339",
        "r340",
        "r341",
        "r342",
        "r343",
        "r344",
        "r345",
        "r346",
        "r347",
        "r348",
        "r349",
        "r350",
        "r351",
        "r352",
        "r353",
        "r354",
        "r355",
        "r356",
        "r357",
        "r358",
        "r360"
      ],
      {
        "figure": "8.8"
      }
    ],
    [
      "rlbook-planning-exercises",
      "has_value",
      {
        "value": "Explain nonmonotone start-state value under uniform sweeps and rerun the large-task comparison with sample updates and varied step sizes.",
        "datatype": "text"
      },
      "description",
      [
        "r361",
        "r362",
        "r363",
        "r364"
      ],
      {
        "exercises": "8.7–8.8"
      }
    ],
    [
      "real-time-dynamic-programming",
      "has_value",
      {
        "value": "Update the visited state with the expected value-iteration backup and select a greedy action along a real or simulated trajectory. A relevant state is reachable from the start set under some optimal policy. An optimal partial policy specifies optimal decisions on that set.",
        "datatype": "text"
      },
      "description",
      [
        "r366",
        "r367",
        "r368",
        "r369",
        "r370",
        "r371",
        "r372",
        "r373",
        "r374",
        "r375",
        "r376",
        "r378",
        "r379",
        "r380"
      ],
      {
        "diagram": "Start, relevant, and irrelevant states"
      }
    ],
    [
      "real-time-dynamic-programming",
      "has_value",
      {
        "value": "For undiscounted stochastic optimal paths, the stated probability-one convergence result assumes absorbing zero-value goals, a policy reaching a goal almost surely from every start, strictly negative rewards on non-goal transitions, and initial estimates at least as large as the optimal values. Each episode starts within the designated start set.",
        "datatype": "text"
      },
      "description",
      [
        "r381",
        "r382",
        "r383"
      ],
      {
        "result": "Convergence on relevant states"
      }
    ],
    [
      "rlbook-rtpd-racetrack",
      "compares",
      "real-time-dynamic-programming",
      "illustration",
      [
        "r386",
        "r387",
        "r388",
        "r389",
        "r390",
        "r391",
        "r392"
      ],
      {
        "example": "8.6"
      }
    ],
    [
      "rlbook-rtpd-racetrack",
      "has_value",
      {
        "value": "Of 9,115 reachable states, about 599 are relevant. Across 25 runs, DP averages 28 sweeps and 252,784 updates, RTDP averages 4,000 episodes and 127,600 updates. Both yield roughly 14–15 steps to finish. RTDP leaves 3.18% of states entirely unupdated and can be interrupted to use its current policy.",
        "datatype": "text"
      },
      "illustration",
      [
        "r386",
        "r387",
        "r388",
        "r389",
        "r390",
        "r391",
        "r392",
        "r394",
        "r395",
        "r396",
        "r397",
        "r400"
      ],
      {
        "example": "8.6"
      }
    ],
    [
      "decision-time-planning",
      "has_value",
      {
        "value": "Background planning stores improving global estimates or policy parameters. Decision-time planning simulates from the present state, spends computation on its candidate actions, and can discard the temporary values after acting.",
        "datatype": "text"
      },
      "description",
      [
        "r399",
        "r402",
        "r403",
        "r404",
        "r405"
      ],
      {
        "section": "8.8"
      }
    ],
    [
      "rl-heuristic-search",
      "has_value",
      {
        "value": "Apply a heuristic value estimate at leaf states and back up the values to decide at the root. Figure 8.9 shows a selective depth-first order of ten local one-step backups. More lookahead concentrates updates on likely downstream states and can improve decision quality.",
        "datatype": "text"
      },
      "description",
      [
        "r407",
        "r410",
        "r411",
        "r412",
        "r413",
        "r414",
        "r415",
        "r417",
        "r418",
        "r419",
        "r420",
        "r421",
        "r422",
        "r423",
        "r424",
        "r425",
        "r426",
        "r429"
      ],
      {
        "figure": "8.9"
      }
    ],
    [
      "rl-rollout-planning",
      "has_value",
      {
        "value": "For each candidate first action from the present state, average returns of simulated trajectories generated thereafter by a rollout policy. Act using the highest estimated rollout value and repeat from the next state. Accuracy, simulation cost and the strength of the rollout policy trade off.",
        "datatype": "text"
      },
      "description",
      [
        "r428",
        "r431",
        "r432",
        "r433",
        "r434",
        "r435",
        "r438",
        "r439"
      ],
      {
        "section": "8.10"
      }
    ],
    [
      "monte-carlo-tree-search",
      "has_value",
      {
        "value": "The tree policy balances trying unexplored actions and extending actions with high estimated returns, for example via UCB. Below the frontier, choose actions using a cheaper rollout policy. The tree is rooted at the current state and can retain useful estimates for the next decision.",
        "datatype": "text"
      },
      "description",
      [
        "r441",
        "r442",
        "r443",
        "r446",
        "r447",
        "r448",
        "r449",
        "r450",
        "r451",
        "r452",
        "r453",
        "r454",
        "r456"
      ],
      {
        "figure": "8.10"
      }
    ],
    [
      "mcts-select",
      "has_value",
      {
        "value": "Follow the tree policy from the root to a leaf.",
        "datatype": "text"
      },
      "description",
      [
        "r458"
      ],
      {
        "section": "8.11"
      }
    ],
    [
      "mcts-expand",
      "has_value",
      {
        "value": "Optionally add a successor node and its action edge.",
        "datatype": "text"
      },
      "description",
      [
        "r459"
      ],
      {
        "section": "8.11"
      }
    ],
    [
      "mcts-simulate",
      "has_value",
      {
        "value": "Simulate the remainder from the selected frontier using the rollout policy.",
        "datatype": "text"
      },
      "description",
      [
        "r460",
        "r461"
      ],
      {
        "section": "8.11"
      }
    ],
    [
      "mcts-backup",
      "has_value",
      {
        "value": "Use the simulated return to update the action-value averages on the traversed tree edges.",
        "datatype": "text"
      },
      "description",
      [
        "r462"
      ],
      {
        "section": "8.11"
      }
    ],
    [
      "mcts-act",
      "has_value",
      {
        "value": "Repeat within the time budget and select an action at the root, often using the highest visit count.",
        "datatype": "text"
      },
      "description",
      [
        "r463"
      ],
      {
        "section": "8.11"
      }
    ],
    [
      "monte-carlo-tree-search",
      "has_value",
      {
        "value": "The chapter links the method to computer Go, Monte Carlo control and heuristic search. Branching search control adapts to observed returns rather than extending all continuations to equal depth.",
        "datatype": "text"
      },
      "description",
      [
        "r457",
        "r464",
        "r465",
        "r468",
        "r469"
      ],
      {
        "section": "8.11"
      }
    ],
    [
      "rlbook-planning-chapter",
      "has_value",
      {
        "value": "Planning uses a model, learning uses real observations, and Dyna uses both. Small backups improve incremental use of computation. Backward and forward focus control which states or actions are updated.",
        "datatype": "text"
      },
      "description",
      [
        "r471",
        "r472",
        "r473",
        "r474",
        "r477",
        "r478"
      ],
      {
        "section": "8.12 summary"
      }
    ],
    [
      "rlbook-backup-design",
      "has_value",
      {
        "value": "Width ranges from sampled to expected backups, depth ranges from one-step to full trajectories. The four extremes illustrated are TD, DP, Monte Carlo, and exhaustive search. Intermediate settings include truncated heuristic search and methods mixing samples with expectations.",
        "datatype": "text"
      },
      "description",
      [
        "r480",
        "r481",
        "r482",
        "r485",
        "r486",
        "r487",
        "r488",
        "r489",
        "r490",
        "r491",
        "r492",
        "r493",
        "r494",
        "r495",
        "r496",
        "r497",
        "r498",
        "r500"
      ],
      {
        "figure": "8.11"
      }
    ],
    [
      "rlbook-backup-design",
      "has_value",
      {
        "value": "The additional dimensions are on/off-policy learning, return definition, action versus state values, exploration, synchronous versus asynchronous scheduling, real/simulated experience, location and timing of updates, memory, and degree of function approximation.",
        "datatype": "text"
      },
      "description",
      [
        "r499",
        "r502",
        "r503",
        "r504",
        "r505",
        "r506",
        "r507",
        "r508",
        "r509",
        "r510",
        "r511",
        "r512",
        "r513",
        "r514",
        "r515",
        "r516",
        "r517",
        "r518",
        "r519",
        "r520"
      ],
      {
        "section": "8.13 summary"
      }
    ],
    [
      "rlbook-planning-history",
      "has_value",
      {
        "value": "The notes trace planning to work by Sutton, Barto and collaborators, direct and indirect methods to adaptive control, and prioritized sweeping independently to Moore–Atkeson and Peng–Williams. They discuss optimistic exploration, sample backup analyses, and the relationship of RTDP to Korf’s LRTA* and asynchronous DP.",
        "datatype": "text"
      },
      "reported",
      [
        "r524",
        "r525",
        "r526",
        "r527",
        "r528",
        "r529",
        "r530",
        "r533",
        "r534"
      ],
      {
        "record": "Sections 8.1–8.7 bibliography"
      }
    ],
    [
      "rlbook-planning-history",
      "has_value",
      {
        "value": "The notes cite Russell–Norvig and Korf for heuristic search, Abramson’s expected-outcome model and backgammon for rollout methods, and Coulom and Kocsis–Szepesvári for MCTS and UCT.",
        "datatype": "text"
      },
      "reported",
      [
        "r535",
        "r536",
        "r537"
      ],
      {
        "record": "Sections 8.9–8.11 bibliography"
      }
    ],
    [
      "rlbook-planning-chapter",
      "contains",
      "rlbook-backup-design",
      "description",
      [
        "r479",
        "r482",
        "r495"
      ],
      {}
    ],
    [
      "rlbook-planning-chapter",
      "contains",
      "rlbook-planning-exercises",
      "description",
      [
        "r109",
        "r307"
      ],
      {}
    ],
    [
      "rlbook-rtpd-racetrack",
      "applies",
      "rl-trajectory-sampling",
      "description",
      [
        "r391",
        "r394"
      ],
      {}
    ],
    [
      "rlbook-rtpd-racetrack",
      "uses",
      "rlbook-racetrack",
      "description",
      [
        "r386",
        "r388"
      ],
      {}
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Chapter or section heading."
    ],
    "r06": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r16": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r32": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r47": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r65": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r82": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r107": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r116": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r117": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r143": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r156": [
      "navigation",
      "Chapter or section heading."
    ],
    "r160": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r165": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r166": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r195": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r203": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r261": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r285": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r286": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r311": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r318": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r319": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r359": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r377": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r384": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r385": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r393": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r401": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r408": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r409": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r416": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r430": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r436": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r437": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r444": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r445": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r455": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r466": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r467": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r475": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r476": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r483": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r484": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r501": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r521": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r522": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r523": [
      "navigation",
      "Chapter or section heading."
    ],
    "r531": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r532": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r538": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r539": [
      "metadata",
      "The original rendered page was visually verified as blank."
    ],
    "s01": [
      "navigation",
      "Book index or original PDF link."
    ],
    "s02": [
      "navigation",
      "Book index or original PDF link."
    ]
  },
  "raw_sha256": "c155d12415034535ecad8e1c1e018f7b96fe7272c086e8a915c94f4758703738",
  "summary_sha256": "2c5bdec3e49f0271167d428cbb21a63c65c278d78583ff014592a8da1ba1e081"
}
-->
