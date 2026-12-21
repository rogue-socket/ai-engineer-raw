---
type: kg-source
kg_id: sutton-barto-rlbook-ch16
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: e214940e024ab7b6a47dc9bd2b1f0bed66de75949c9b4a10419feab152bf46b2
summary_sha256: 36ac68e9562d70ead1674cd33a21bb6621ecf6805f82340faf05de47813e69c9
source_kind: book
tags: ["kg/source", "source/book", "topic/rl-case-studies", "topic/reinforcement-learning", "topic/rl-environments"]
source_url: null
published: "2018"
---
# Sutton and Barto · Applications and Case Studies (PDF 443–480)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=443|PDF pages 443–480]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-case-studies|Sutton and Barto Chapter 16 case studies]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-37d97953ff90
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] · reported · [[#Evidence r32|r32]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r56|r56]] ^a-8c5baf1ce621
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-self-play|Self-play]] · reported · versions = 0.0 learned from game encodings and self-play; 1.0 added specialized features without substituting the learning procedure. · [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] ^a-54ee476e3cb7
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/decision-time-planning|Decision-time planning]] · reported · scope = 2.0 and 2.1 added selective two-ply search; 3.0 and 3.1 added selective three-ply search to move selection. · [[#Evidence r65|r65]] [[#Evidence r66|r66]] ^a-3bb63f7abbd5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-tournament|TD-Gammon results table]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] · reported · [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] ^a-dfbee5e098ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/samuel-checkers|Samuel's checkers player]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-minimax-search|Minimax game search]] · reported · [[#Evidence r75|r75]] [[#Evidence r83|r83]] [[#Evidence r91|r91]] ^a-a5a310735054
- [[AI Engineer - Knowledge Graph/Graph/Entities/samuel-checkers|Samuel's checkers player]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · reported · scope = An early precursor that backed up its own estimates and fixed a feature weight, with limitations discussed by the authors. · [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r97|r97]] ^a-20ffaf82e600
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] · reported · metric = Estimated probability of winning the game for each legal bet. · [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] ^a-01c9075c56cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] · reported · [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] ^a-3226549e3e08
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/watson-opponent-model|Watson opponent simulation]] · reported · training models = Average contestant, champion based on top 100, grand champion based on top 10; nearly 300,000 archived clues. · [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] ^a-7e6c27e5b671
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · reported · [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r136|r136]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] ^a-eacb4548e5b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · reported · [[#Evidence r141|r141]] [[#Evidence r148|r148]] ^a-7ceeabb5d953
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · reported · [[#Evidence r141|r141]] [[#Evidence r148|r148]] ^a-4dfb11521071
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-benchmark|DRAM controller simulation benchmark]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] · reported · metric = Inverse execution time normalized to FR-FCFS · comparison = In-order scheduler, FR-FCFS, RL scheduler, and optimistic upper bound · scope = Simulation across nine applications. · [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] ^a-3cddd68c5302
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · reported · [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] ^a-4dbddc34c5a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-experience-replay|Experience replay]] · reported · transition = (state, action, reward, successor state) · sampling = Uniform mini-batches of stored transitions break the immediate sequence of training updates. · [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] ^a-d6e94ad0041e
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-frozen-target-network|Frozen Q-learning target network]] · reported · cadence = Copy the online weights after every C updates and use the copy for targets while the online weights continue learning. · [[#Evidence r194|r194]] [[#Evidence r195|r195]] ^a-a6c839908243
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **has constraint** Clip the TD update error to [−1,1]. · reported · [[#Evidence r202|r202]] ^a-fa29f79700fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-atari-ablation|DQN Atari ablation studies]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] · observation · scope = Fifty million frames per game in main evaluation. On five games, replay and target networks each helped, with greater gains together. Deep convolutional features improved all five in the reported comparison. · [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] ^a-711d14fc7218
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] · reported · [[#Evidence r212|r212]] [[#Evidence r223|r223]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r238|r238]] [[#Evidence r254|r254]] ^a-7b1d33d8f7cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · definition · expansion = Learned supervised priors · leaf evaluation = Mix Monte Carlo rollout return and value network output. · [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] ^a-43dfd88d9339
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-learning|Supervised learning]] · reported · scope = Use human moves for supervised policy training. · [[#Evidence r229|r229]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r262|r262]] ^a-acb97aa00d04
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · reported · scope = Evaluate the reinforcement-learned policy using outcomes and sparsely sampled positions from self-play. · [[#Evidence r260|r260]] [[#Evidence r261|r261]] ^a-3c22f8233504
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **has value** 5–0 against Fan Hui; 4–1 against Lee Sedol with a similar version · reported · [[#Evidence r212|r212]] ^a-90205038e714
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero|AlphaGo Zero]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · definition · [[#Evidence r271|r271]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r283|r283]] ^a-57aaec0fc7b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] · description · [[#Evidence r280|r280]] [[#Evidence r283|r283]] ^a-7e9ebeda26e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] · description · [[#Evidence r280|r280]] [[#Evidence r283|r283]] ^a-eec79c2f062d
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-train|Train policy and value heads]] · description · [[#Evidence r280|r280]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r283|r283]] ^a-915de5a0bac9
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-select|Evaluate and select self-play policy]] · description · [[#Evidence r287|r287]] ^a-d39cc6809c48
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-tree-search|Monte Carlo tree search]] · description · [[#Evidence r280|r280]] ^a-9847b2b174fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · [[#Evidence r280|r280]] ^a-71aea1094a39
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = Continue the game until terminal. · [[#Evidence r280|r280]] ^a-e2760ff59a34
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-generate|Generate self-play examples]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-train|Train policy and value heads]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · [[#Evidence r280|r280]] [[#Evidence r287|r287]] ^a-daebc7896940
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-train|Train policy and value heads]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-select|Evaluate and select self-play policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = At a 1,000-training-step checkpoint in the cited configuration. · [[#Evidence r287|r287]] ^a-33caf324a524
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-select|Evaluate and select self-play policy]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-search|Run network-guided tree search]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] · condition = Continue self-play with the accepted policy or previous incumbent. · [[#Evidence r287|r287]] ^a-6e2cdd7c241e
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero|AlphaGo Zero]] **has value** 89 wins in 100 games · reported · opponent = AlphaGo Master · scope = Larger-network AlphaGo Zero after more training. · [[#Evidence r293|r293]] ^a-570b67b46642
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/fitted-q-iteration|Fitted Q-iteration]] · reported · [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r311|r311]] [[#Evidence r314|r314]] ^a-d77a571909fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/fitted-q-iteration|Fitted Q-iteration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-learning|Supervised learning]] · definition · setup = Fixed batch data and repeated regression of Q-learning targets. · [[#Evidence r314|r314]] ^a-bf552ced76a0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/click-through-rate|Click-through rate]] · description · result = Greedy optimization performed best on CTR in the reported evaluation. · [[#Evidence r312|r312]] [[#Evidence r320|r320]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] ^a-de45fb01c780
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-user-lifetime-value|User lifetime value]] · description · result = LTV optimization performed best on the LTV metric in off-policy evaluation. · [[#Evidence r320|r320]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] ^a-bf95f6f9c261
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-model|Sample model]] · reported · [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r331|r331]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] ^a-cb15593e208e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · reported · learning = Softmax action selection and aggregated features. Dense reward used wind velocity and acceleration. Reported maximum altitude gain at γ=0.99. · [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r356|r356]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r368|r368]] ^a-abbc8e527b4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-tournament|TD-Gammon results table]] **has value** 300000 training games · reported · version = 0.0 · hidden units = 40 · opponent = Other programs · result = Tied for best · [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] ^a-0bd69b971f43
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-tournament|TD-Gammon results table]] **has value** 300000 training games · reported · version = 1.0 · hidden units = 80 · opponent = Robertie, Magriel and others · result = −13 points in 51 games · [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] ^a-10affdcf0d53
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-tournament|TD-Gammon results table]] **has value** 800000 training games · reported · version = 2.0 · hidden units = 40 · opponent = Various grandmasters · result = −7 points in 38 games · [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] ^a-97c61467e2e4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-tournament|TD-Gammon results table]] **has value** 1500000 training games · reported · version = 2.1 · hidden units = 80 · opponent = Robertie · result = −1 point in 40 games · [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] ^a-257afdc048d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-tournament|TD-Gammon results table]] **has value** 1500000 training games · reported · version = 3.0 · hidden units = 80 · opponent = Kazaros · result = +6 points in 20 games · [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] ^a-22a7a8ebab37
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **has value** 160 hidden units · reported · versions = 3.0 and 3.1 in the body text · scope = For 3.0 the same page's Table 16.1 instead lists 80; the discrepancy is retained. · [[#Evidence r66|r66]] ^a-2d432d861e53
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] · reported · mechanism = Score candidate afterstates following the current dice choice; terminal wins supply the reward. · [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] ^a-df976eb01ad9
- [[AI Engineer - Knowledge Graph/Graph/Entities/samuel-checkers|Samuel's checkers player]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] · reported · scope = Historical precursor using learned evaluation and lookahead search. · [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] ^a-3ed18513eeb0
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero-learning-loop|AlphaGo Zero self-play training]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-self-play|Self-play]] · reported · reported training runs = 4.9 million games for the smaller run, and 29 million games for the larger later evaluation. · [[#Evidence r271|r271]] [[#Evidence r280|r280]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] ^a-3d679943d100
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphazero|AlphaZero]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-self-play|Self-play]] · reported · scope = Extension across Go, chess, and shogi cited by the authors. · [[#Evidence r297|r297]] ^a-80788eca7190
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/contextual-bandit|Contextual bandit]] · reported · distinction = Greedy immediate click objective resembles contextual bandits. FQI targets repeated visits and longer-term effects. · [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r313|r313]] [[#Evidence r315|r315]] ^a-a759bea21452
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] · reported · scope = Simulated training used time-limited runs, with continuing control modeled through discounting. The book also cites a later field application. · [[#Evidence r328|r328]] [[#Evidence r346|r346]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r369|r369]] [[#Evidence r371|r371]] ^a-a16609c8e56e
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/backgammon-environment|Backgammon as a decision task]] · reported · scope = Fifteen pieces per player, 24 board points. The dice and both players’ moves determine position transitions. Opposing routes, blocking and hitting affect choices. · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r18|r18]] ^a-29b51382d576
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-gammon-board-encoder|TD-Gammon 198-input encoder]] · reported · features = Four units per side per point: first piece, at least two, at least three, and (n−3)/2 beyond three. Plus count on bar over two, count borne off over 15, and indicators of side to play. · [[#Evidence r32|r32]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] ^a-78878d850a30
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] · reported · figure = 16.1 · architecture = 198 inputs pass to sigmoid hidden units and a win-probability estimate. A finite terminal result supplies the training reward and TD differences adjust shared weights. · [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r41|r41]] [[#Evidence r49|r49]] ^a-8845a2f6b775
- [[AI Engineer - Knowledge Graph/Graph/Entities/samuel-checkers|Samuel's checkers player]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-minimax-search|Minimax game search]] · illustration · figure = 16.2 · scope = Back up the outcome of a hypothetical lookahead branch to a position encountered earlier in actual play. · [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r95|r95]] ^a-a99df3557783
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **has constraint** A Daily Double wager is selected before the clue, and correct and incorrect responses add or subtract the bet. · description · scope = The rules are as described in the book. Final Jeopardy uses sealed wagers and simultaneous responses. · [[#Evidence r101|r101]] [[#Evidence r105|r105]] ^a-dcdf72149a65
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-watson-wager-risk|Watson wager downside control]] · reported · mechanism = Subtract a fraction of the variation in correct/incorrect afterstate estimates and reject bets putting the worse afterstate below a floor. · [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r123|r123]] ^a-1ca5a7580a45
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dram-row-locality|DRAM row locality]] · description · components = DRAM stores bits in cells requiring refresh. Activate opens a row into the buffer; read/write can reuse the open row. The controller acts on a transaction queue under timing constraints. · [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] ^a-1ea7b37f0b9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **has constraint** Feasible commands depend on resources and timing beyond the transaction features used to estimate value. · description · settings = Six integer state features, 32 hashed tilings × 256 16-bit action-value entries; ε=.05. Two five-stage pipelines calculated and compared action values in the proposed hardware. · [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] ^a-c72b9855b863
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-benchmark|DRAM controller simulation benchmark]] **has value** 19 percent average improvement · reported · baseline = FR-FCFS · range = 7–33% on nine simulated workloads · metric = Normalized inverse execution time · upper bound = The controller closed 27% of the gap to the unconstrained upper bound. · [[#Evidence r149|r149]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] ^a-3235c99197d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-atari-learning-environment|Atari Arcade Learning Environment]] · reported · scope = Separate training per title with common architecture and preprocessing, average score over 30 sessions ending by five minutes; comparison to human tester, random actions and prior algorithm. · [[#Evidence r158|r158]] [[#Evidence r161|r161]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r173|r173]] ^a-dc41a8d0ba0e
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dqn-frame-stack|DQN luminance frame stack]] · reported · input = Original frames 210×160 pixels, 128 colors, 60 Hz. Four 84×84 luminance images give 84×84×4 input, improving state information without ensuring observability. · [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] ^a-b6c75a8e8bb5
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **has value** h(j)=σ(Σᵢwᵢⱼxᵢ); δₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); zₜ=γλzₜ₋₁+∇v̂(Sₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · equation = 16.1 and adjacent network/trace rules · scope = Backpropagation gives gradients. γ=1 and intermediate reward is zero for most moves. · [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r62|r62]] ^a-f8f6c3793280
- [[AI Engineer - Knowledge Graph/Graph/Entities/watson-daily-double|Watson Daily Double wagering]] **has value** q̂(s,bet)=p_DD v̂(S_W+bet,…)+(1−p_DD)v̂(S_W−bet,…) · definition · equation = 16.2 · scope = Confidence p_DD estimated from historical accuracy conditional on prior right and wrong answers in the category. · [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] ^a-676471330f01
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · reported · settings = Reward is sign of score change; actions selected ε-greedily with decaying ε. Emulator response updates the four-frame stack, and backpropagation adjusts the estimate for the selected action. · [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] ^a-d0420acf04fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/go-board-environment|Go board decision task]] · reported · rules = 19×19 grid, area objective, capture when the opposing group has no empty adjacent liberties. Figure 16.5 shows two outcomes depending on who plays at X. · [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r225|r225]] ^a-840cf60b5985
- [[AI Engineer - Knowledge Graph/Graph/Entities/go-board-environment|Go board decision task]] **has value** About 250 choices per position and 150 moves per game versus about 35 and 80 in chess · reported · scope = The book emphasizes the difficulty of evaluating positions for truncated search, in addition to size. · [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] ^a-866580481c1c
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-zero|AlphaGo Zero]] · reported · distinction = The Zero variant learns from a shared two-head network and search-guided self-play without human examples. Its simulations stop at leaves, whose estimates replace full rollouts. The earlier pipeline trains separate models before MCTS live play. · [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r269|r269]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] ^a-841c17375701
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-rollout-planning|Rollout planning]] · reported · scope = A fast policy simulates beyond the leaf, and a separately learned value approximator also estimates it. At the root choose the most visited edge. · [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r237|r237]] ^a-43b42e9a81a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago|AlphaGo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-training-pipeline|AlphaGo network training pipeline]] · reported · dataflow = Human positions train rollout and supervised policy networks. Policy gradient and self-play improve the policy; game positions and outcomes fit the value network by Monte Carlo evaluation. Supervised accuracy was 57% versus 44.4% cited prior work. · [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] ^a-5178c6699cd1
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-leaf-evaluation-comparison|AlphaGo leaf evaluation comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] · observation · result = Value only beat rollout only, and their half-and-half mixture played best. The supervised prior played better than the trained RL prior during expansion against human opponents in their reported comparison. · [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r268|r268]] ^a-2bbf7d09a0bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-personalized-offers|RL personalization of web offers]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-user-lifetime-value|User lifetime value]] · description · distinction = Reward per visitor reflects repeat engagement; a per-visit metric can favor a different policy. · [[#Evidence r301|r301]] [[#Evidence r323|r323]] ^a-d036755bdc9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring-state-aggregation|Thermal soaring state aggregation]] · reported · setup = Simulated turbulent one-kilometer cube, action choices changing bank and angle of attack independently, nine joint choices, measurements binned into positive high, negative high or small. · [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r349|r349]] ^a-aa2fe546db14
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **has value** Post-learning spiral gains height; pre-learning sample descends · reported · scope = Representative trajectories from the same starting point at shifted altitude scales. Vertical acceleration and differential lift/torque informed the learned policies and the comparison to bird behavior. · [[#Evidence r362|r362]] [[#Evidence r365|r365]] [[#Evidence r367|r367]] [[#Evidence r370|r370]] ^a-374581960130
- [[AI Engineer - Knowledge Graph/Graph/Entities/deep-q-network|Deep Q-network]] **has value** wₜ₊₁=wₜ+α[Rₜ₊₁+γ maxₐq̂(Sₜ₊₁,a,wₜ)−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ) · definition · equation = 16.3 · scope = Base semi-gradient Q-learning update before replay and target freezing. · [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] ^a-1d606b770c72
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-frozen-target-network|Frozen Q-learning target network]] **has value** wₜ₊₁=wₜ+α[Rₜ₊₁+γ maxₐq̃(Sₜ₊₁,a)−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ) · definition · scope = q̃ uses a fixed copy within a block of C updates. · [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] ^a-055339320237
- [[AI Engineer - Knowledge Graph/Graph/Entities/alphago-apv-mcts|AlphaGo policy and value MCTS]] **has value** v(s)=(1−η)v_θ(s)+ηG · definition · equation = 16.4 · scope = G is the rollout return at the selected leaf. · [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] ^a-d6119476b1d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/click-through-rate|Click-through rate]] **has value** CTR = number of clicks / number of visits · definition · scope = The case study's definition. Figure 16.8 illustrates six clicks in 17 visits (approximately 0.35). · [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r321|r321]] [[#Evidence r324|r324]] [[#Evidence r329|r329]] ^a-adb1e7225846
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-user-lifetime-value|User lifetime value]] **has value** LTV = number of clicks / number of visitors · definition · scope = The case study's definition. Figure 16.8 illustrates six clicks from four visitors (1.5). · [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r321|r321]] [[#Evidence r324|r324]] [[#Evidence r329|r329]] ^a-d7f0d6909bbe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thermal-soaring|Reinforcement learning for thermal soaring]] **has value** h(s,a,θ)=[q̂(s,a,θ)−min_b q̂(s,b,θ)]/[τ(max_b q̂(s,b,θ)−min_b q̂(s,b,θ))] · definition · scope = Softmax preference uses normalized action values where the range is nonzero. The reported temperature is annealed from 2.0 to 0.2; α=.1 and γ=.98 for training. · [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] ^a-0283036f1581

## Coverage

- r01 · Raw 5–7 · PDF page 443 · book page 421 · b01 · [[#Evidence r01|evidence]] for [[#^a-37d97953ff90|a-37d97953ff90]]
- r02 · Raw 11–13 · PDF page 443 · book page 421 · b02 · navigation · Chapter title.
- r03 · Raw 17–29 · PDF page 443 · book page 421 · b03 · [[#Evidence r03|evidence]] for [[#^a-37d97953ff90|a-37d97953ff90]]
- r04 · Raw 33–36 · PDF page 443 · book page 421 · b04 · [[#Evidence r04|evidence]] for [[#^a-37d97953ff90|a-37d97953ff90]]
- r05 · Raw 40–49 · PDF page 443 · book page 421 · b05 · [[#Evidence r05|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r06 · Raw 53–62 · PDF page 443 · book page 421 · b06 · [[#Evidence r06|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r07 · Raw 66–69 · PDF page 444 · book page 422 · b01 · navigation · Running heading or folio retained at its original page.
- r08 · Raw 73–84 · PDF page 444 · book page 422 · b02 · [[#Evidence r08|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r09 · Raw 88–91 · PDF page 444 · book page 422 · b03 · [[#Evidence r09|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r10 · Raw 95–107 · PDF page 444 · book page 422 · b04 · [[#Evidence r10|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r11 · Raw 111–114 · PDF page 444 · book page 422 · b05 · [[#Evidence r11|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r12 · Raw 118–120 · PDF page 444 · book page 422 · b06 · [[#Evidence r12|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r13 · Raw 124–139 · PDF page 444 · book page 422 · b07 · [[#Evidence r13|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r14 · Raw 143–151 · PDF page 444 · book page 422 · b08 · [[#Evidence r14|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r15 · Raw 155–166 · PDF page 444 · book page 422 · b09 · [[#Evidence r15|evidence]] for [[#^a-df976eb01ad9|a-df976eb01ad9]] [[#^a-29b51382d576|a-29b51382d576]]
- r16 · Raw 170–179 · PDF page 444 · book page 422 · b10 · [[#Evidence r16|evidence]] for [[#^a-df976eb01ad9|a-df976eb01ad9]] [[#^a-29b51382d576|a-29b51382d576]]
- r17 · Raw 183–189 · PDF page 444 · book page 422 · b11 · [[#Evidence r17|evidence]] for [[#^a-df976eb01ad9|a-df976eb01ad9]]
- r18 · Raw 193–193 · PDF page 444 · book page 422 · visual evidence · [[#Evidence r18|evidence]] for [[#^a-29b51382d576|a-29b51382d576]]
- r19 · Raw 197–200 · PDF page 445 · book page 423 · b01 · navigation · Running heading or folio retained at its original page.
- r20 · Raw 204–206 · PDF page 445 · book page 423 · b02 · [[#Evidence r20|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r21 · Raw 210–212 · PDF page 445 · book page 423 · b03 · [[#Evidence r21|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r22 · Raw 216–218 · PDF page 445 · book page 423 · b04 · [[#Evidence r22|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r23 · Raw 222–224 · PDF page 445 · book page 423 · b05 · [[#Evidence r23|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r24 · Raw 228–230 · PDF page 445 · book page 423 · b06 · [[#Evidence r24|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r25 · Raw 234–236 · PDF page 445 · book page 423 · b07 · [[#Evidence r25|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r26 · Raw 240–242 · PDF page 445 · book page 423 · b08 · [[#Evidence r26|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r27 · Raw 246–249 · PDF page 445 · book page 423 · b09 · [[#Evidence r27|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r28 · Raw 253–255 · PDF page 445 · book page 423 · b10 · [[#Evidence r28|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r29 · Raw 259–262 · PDF page 445 · book page 423 · b11 · [[#Evidence r29|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r30 · Raw 266–268 · PDF page 445 · book page 423 · b12 · [[#Evidence r30|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r31 · Raw 272–274 · PDF page 445 · book page 423 · b13 · [[#Evidence r31|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r32 · Raw 278–289 · PDF page 445 · book page 423 · b14 · [[#Evidence r32|evidence]] for [[#^a-8c5baf1ce621|a-8c5baf1ce621]] [[#^a-78878d850a30|a-78878d850a30]]
- r33 · Raw 293–296 · PDF page 445 · book page 423 · b15 · [[#Evidence r33|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r34 · Raw 300–302 · PDF page 445 · book page 423 · b16 · [[#Evidence r34|evidence]] for [[#^a-78878d850a30|a-78878d850a30]] [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r35 · Raw 306–308 · PDF page 445 · book page 423 · b17 · [[#Evidence r35|evidence]] for [[#^a-8c5baf1ce621|a-8c5baf1ce621]] [[#^a-78878d850a30|a-78878d850a30]] [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r36 · Raw 312–333 · PDF page 445 · book page 423 · b18 · [[#Evidence r36|evidence]] for [[#^a-8c5baf1ce621|a-8c5baf1ce621]] [[#^a-78878d850a30|a-78878d850a30]]
- r37 · Raw 337–349 · PDF page 445 · book page 423 · b19 · [[#Evidence r37|evidence]] for [[#^a-8c5baf1ce621|a-8c5baf1ce621]] [[#^a-78878d850a30|a-78878d850a30]]
- r38 · Raw 353–357 · PDF page 445 · book page 423 · b20 · [[#Evidence r38|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r39 · Raw 361–361 · PDF page 445 · book page 423 · visual evidence · [[#Evidence r39|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]]
- r40 · Raw 365–368 · PDF page 446 · book page 424 · b01 · navigation · Running heading or folio retained at its original page.
- r41 · Raw 372–375 · PDF page 446 · book page 424 · b02 · [[#Evidence r41|evidence]] for [[#^a-8845a2f6b775|a-8845a2f6b775]] [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r42 · Raw 379–381 · PDF page 446 · book page 424 · b03 · [[#Evidence r42|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r43 · Raw 385–387 · PDF page 446 · book page 424 · b04 · [[#Evidence r43|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r44 · Raw 391–393 · PDF page 446 · book page 424 · b05 · [[#Evidence r44|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r45 · Raw 397–399 · PDF page 446 · book page 424 · b06 · [[#Evidence r45|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r46 · Raw 403–405 · PDF page 446 · book page 424 · b07 · [[#Evidence r46|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r47 · Raw 409–413 · PDF page 446 · book page 424 · b08 · [[#Evidence r47|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r48 · Raw 417–419 · PDF page 446 · book page 424 · b09 · [[#Evidence r48|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r49 · Raw 423–431 · PDF page 446 · book page 424 · b10 · [[#Evidence r49|evidence]] for [[#^a-8c5baf1ce621|a-8c5baf1ce621]] [[#^a-8845a2f6b775|a-8845a2f6b775]] [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r50 · Raw 435–439 · PDF page 446 · book page 424 · b11 · [[#Evidence r50|evidence]] for [[#^a-8c5baf1ce621|a-8c5baf1ce621]] [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r51 · Raw 443–446 · PDF page 446 · book page 424 · b12 · [[#Evidence r51|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r52 · Raw 450–452 · PDF page 446 · book page 424 · b13 · [[#Evidence r52|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r53 · Raw 456–458 · PDF page 446 · book page 424 · b14 · [[#Evidence r53|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r54 · Raw 462–464 · PDF page 446 · book page 424 · b15 · [[#Evidence r54|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r55 · Raw 468–470 · PDF page 446 · book page 424 · b16 · [[#Evidence r55|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r56 · Raw 474–477 · PDF page 446 · book page 424 · b17 · [[#Evidence r56|evidence]] for [[#^a-8c5baf1ce621|a-8c5baf1ce621]] [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r57 · Raw 481–483 · PDF page 446 · book page 424 · b18 · [[#Evidence r57|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r58 · Raw 487–492 · PDF page 446 · book page 424 · b19 · [[#Evidence r58|evidence]] for [[#^a-df976eb01ad9|a-df976eb01ad9]] [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r59 · Raw 496–508 · PDF page 446 · book page 424 · b20 · [[#Evidence r59|evidence]] for [[#^a-df976eb01ad9|a-df976eb01ad9]]
- r60 · Raw 512–518 · PDF page 446 · book page 424 · b21 · [[#Evidence r60|evidence]] for [[#^a-df976eb01ad9|a-df976eb01ad9]]
- r61 · Raw 522–525 · PDF page 446 · book page 424 · b22 · [[#Evidence r61|evidence]] for [[#^a-df976eb01ad9|a-df976eb01ad9]]
- r62 · Raw 529–529 · PDF page 446 · book page 424 · visual evidence · [[#Evidence r62|evidence]] for [[#^a-f8f6c3793280|a-f8f6c3793280]]
- r63 · Raw 533–536 · PDF page 447 · book page 425 · b01 · navigation · Running heading or folio retained at its original page.
- r64 · Raw 540–553 · PDF page 447 · book page 425 · b02 · [[#Evidence r64|evidence]] for [[#^a-54ee476e3cb7|a-54ee476e3cb7]]
- r65 · Raw 557–564 · PDF page 447 · book page 425 · b03 · [[#Evidence r65|evidence]] for [[#^a-54ee476e3cb7|a-54ee476e3cb7]] [[#^a-3bb63f7abbd5|a-3bb63f7abbd5]]
- r66 · Raw 568–583 · PDF page 447 · book page 425 · b04 · [[#Evidence r66|evidence]] for [[#^a-54ee476e3cb7|a-54ee476e3cb7]] [[#^a-3bb63f7abbd5|a-3bb63f7abbd5]] [[#^a-2d432d861e53|a-2d432d861e53]]
- r67 · Raw 587–590 · PDF page 447 · book page 425 · b05 · [[#Evidence r67|evidence]] for [[#^a-dfbee5e098ed|a-dfbee5e098ed]]
- r68 · Raw 594–627 · PDF page 447 · book page 425 · b06 · [[#Evidence r68|evidence]] for [[#^a-dfbee5e098ed|a-dfbee5e098ed]] [[#^a-0bd69b971f43|a-0bd69b971f43]] [[#^a-10affdcf0d53|a-10affdcf0d53]] [[#^a-97c61467e2e4|a-97c61467e2e4]] [[#^a-257afdc048d9|a-257afdc048d9]] [[#^a-22a7a8ebab37|a-22a7a8ebab37]]
- r69 · Raw 631–633 · PDF page 447 · book page 425 · b07 · [[#Evidence r69|evidence]] for [[#^a-dfbee5e098ed|a-dfbee5e098ed]] [[#^a-0bd69b971f43|a-0bd69b971f43]] [[#^a-10affdcf0d53|a-10affdcf0d53]] [[#^a-97c61467e2e4|a-97c61467e2e4]] [[#^a-257afdc048d9|a-257afdc048d9]] [[#^a-22a7a8ebab37|a-22a7a8ebab37]]
- r70 · Raw 637–637 · PDF page 447 · book page 425 · visual evidence · [[#Evidence r70|evidence]] for [[#^a-dfbee5e098ed|a-dfbee5e098ed]] [[#^a-0bd69b971f43|a-0bd69b971f43]] [[#^a-10affdcf0d53|a-10affdcf0d53]] [[#^a-97c61467e2e4|a-97c61467e2e4]] [[#^a-257afdc048d9|a-257afdc048d9]] [[#^a-22a7a8ebab37|a-22a7a8ebab37]]
- r71 · Raw 641–644 · PDF page 448 · book page 426 · b01 · navigation · Running heading or folio retained at its original page.
- r72 · Raw 648–656 · PDF page 448 · book page 426 · b02 · [[#Evidence r72|evidence]] for [[#^a-dfbee5e098ed|a-dfbee5e098ed]]
- r73 · Raw 660–666 · PDF page 448 · book page 426 · b03 · [[#Evidence r73|evidence]] for [[#^a-dfbee5e098ed|a-dfbee5e098ed]]
- r74 · Raw 670–675 · PDF page 448 · book page 426 · b04 · [[#Evidence r74|evidence]] for [[#^a-dfbee5e098ed|a-dfbee5e098ed]]
- r75 · Raw 679–682 · PDF page 448 · book page 426 · b05 · [[#Evidence r75|evidence]] for [[#^a-a5a310735054|a-a5a310735054]]
- r76 · Raw 686–689 · PDF page 448 · book page 426 · b06 · [[#Evidence r76|evidence]] for [[#^a-3ed18513eeb0|a-3ed18513eeb0]]
- r77 · Raw 693–699 · PDF page 448 · book page 426 · b07 · [[#Evidence r77|evidence]] for [[#^a-3ed18513eeb0|a-3ed18513eeb0]]
- r78 · Raw 703–706 · PDF page 448 · book page 426 · b08 · [[#Evidence r78|evidence]] for [[#^a-3ed18513eeb0|a-3ed18513eeb0]]
- r79 · Raw 710–717 · PDF page 448 · book page 426 · b09 · [[#Evidence r79|evidence]] for [[#^a-3ed18513eeb0|a-3ed18513eeb0]]
- r80 · Raw 721–732 · PDF page 448 · book page 426 · b10 · [[#Evidence r80|evidence]] for [[#^a-3ed18513eeb0|a-3ed18513eeb0]]
- r81 · Raw 736–736 · PDF page 448 · book page 426 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r82 · Raw 740–743 · PDF page 449 · book page 427 · b01 · navigation · Running heading or folio retained at its original page.
- r83 · Raw 747–771 · PDF page 449 · book page 427 · b02 · [[#Evidence r83|evidence]] for [[#^a-a5a310735054|a-a5a310735054]]
- r84 · Raw 775–791 · PDF page 449 · book page 427 · b03 · [[#Evidence r84|evidence]] for [[#^a-20ffaf82e600|a-20ffaf82e600]]
- r85 · Raw 795–802 · PDF page 449 · book page 427 · b04 · [[#Evidence r85|evidence]] for [[#^a-20ffaf82e600|a-20ffaf82e600]]
- r86 · Raw 806–806 · PDF page 449 · book page 427 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r87 · Raw 810–813 · PDF page 450 · book page 428 · b01 · navigation · Running heading or folio retained at its original page.
- r88 · Raw 817–819 · PDF page 450 · book page 428 · b02 · [[#Evidence r88|evidence]] for [[#^a-a99df3557783|a-a99df3557783]]
- r89 · Raw 823–825 · PDF page 450 · book page 428 · b03 · [[#Evidence r89|evidence]] for [[#^a-a99df3557783|a-a99df3557783]]
- r90 · Raw 829–831 · PDF page 450 · book page 428 · b04 · [[#Evidence r90|evidence]] for [[#^a-a99df3557783|a-a99df3557783]]
- r91 · Raw 835–837 · PDF page 450 · book page 428 · b05 · [[#Evidence r91|evidence]] for [[#^a-a5a310735054|a-a5a310735054]] [[#^a-a99df3557783|a-a99df3557783]]
- r92 · Raw 841–854 · PDF page 450 · book page 428 · b06 · [[#Evidence r92|evidence]] for [[#^a-20ffaf82e600|a-20ffaf82e600]]
- r93 · Raw 858–867 · PDF page 450 · book page 428 · b07 · [[#Evidence r93|evidence]] for [[#^a-20ffaf82e600|a-20ffaf82e600]]
- r94 · Raw 871–879 · PDF page 450 · book page 428 · b08 · [[#Evidence r94|evidence]] for [[#^a-20ffaf82e600|a-20ffaf82e600]]
- r95 · Raw 883–883 · PDF page 450 · book page 428 · visual evidence · [[#Evidence r95|evidence]] for [[#^a-a99df3557783|a-a99df3557783]]
- r96 · Raw 887–890 · PDF page 451 · book page 429 · b01 · navigation · Running heading or folio retained at its original page.
- r97 · Raw 894–901 · PDF page 451 · book page 429 · b02 · [[#Evidence r97|evidence]] for [[#^a-20ffaf82e600|a-20ffaf82e600]]
- r98 · Raw 905–908 · PDF page 451 · book page 429 · b03 · [[#Evidence r98|evidence]] for [[#^a-01c9075c56cb|a-01c9075c56cb]]
- r99 · Raw 912–927 · PDF page 451 · book page 429 · b04 · [[#Evidence r99|evidence]] for [[#^a-01c9075c56cb|a-01c9075c56cb]]
- r100 · Raw 931–937 · PDF page 451 · book page 429 · b05 · [[#Evidence r100|evidence]] for [[#^a-01c9075c56cb|a-01c9075c56cb]]
- r101 · Raw 941–955 · PDF page 451 · book page 429 · b06 · [[#Evidence r101|evidence]] for [[#^a-dcdf72149a65|a-dcdf72149a65]]
- r102 · Raw 959–962 · PDF page 451 · book page 429 · b07 · metadata · Trademark footnotes and rules. Game mechanics are represented in the surrounding claims.
- r103 · Raw 966–966 · PDF page 451 · book page 429 · visual evidence · metadata · Trademark footnotes and rules. Game mechanics are represented in the surrounding claims.
- r104 · Raw 970–973 · PDF page 452 · book page 430 · b01 · navigation · Running heading or folio retained at its original page.
- r105 · Raw 977–980 · PDF page 452 · book page 430 · b02 · [[#Evidence r105|evidence]] for [[#^a-dcdf72149a65|a-dcdf72149a65]]
- r106 · Raw 984–992 · PDF page 452 · book page 430 · b03 · [[#Evidence r106|evidence]] for [[#^a-01c9075c56cb|a-01c9075c56cb]] [[#^a-3226549e3e08|a-3226549e3e08]]
- r107 · Raw 996–1001 · PDF page 452 · book page 430 · b04 · [[#Evidence r107|evidence]] for [[#^a-01c9075c56cb|a-01c9075c56cb]] [[#^a-3226549e3e08|a-3226549e3e08]]
- r108 · Raw 1005–1014 · PDF page 452 · book page 430 · b05 · [[#Evidence r108|evidence]] for [[#^a-3226549e3e08|a-3226549e3e08]]
- r109 · Raw 1018–1023 · PDF page 452 · book page 430 · b06 · [[#Evidence r109|evidence]] for [[#^a-676471330f01|a-676471330f01]]
- r110 · Raw 1027–1030 · PDF page 452 · book page 430 · b07 · [[#Evidence r110|evidence]] for [[#^a-676471330f01|a-676471330f01]]
- r111 · Raw 1034–1037 · PDF page 452 · book page 430 · b08 · [[#Evidence r111|evidence]] for [[#^a-676471330f01|a-676471330f01]]
- r112 · Raw 1041–1048 · PDF page 452 · book page 430 · b09 · [[#Evidence r112|evidence]] for [[#^a-1ca5a7580a45|a-1ca5a7580a45]] [[#^a-676471330f01|a-676471330f01]]
- r113 · Raw 1052–1063 · PDF page 452 · book page 430 · b10 · [[#Evidence r113|evidence]] for [[#^a-1ca5a7580a45|a-1ca5a7580a45]] [[#^a-676471330f01|a-676471330f01]]
- r114 · Raw 1067–1067 · PDF page 452 · book page 430 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r115 · Raw 1071–1074 · PDF page 453 · book page 431 · b01 · navigation · Running heading or folio retained at its original page.
- r116 · Raw 1078–1089 · PDF page 453 · book page 431 · b02 · [[#Evidence r116|evidence]] for [[#^a-7e6c27e5b671|a-7e6c27e5b671]]
- r117 · Raw 1093–1110 · PDF page 453 · book page 431 · b03 · [[#Evidence r117|evidence]] for [[#^a-7e6c27e5b671|a-7e6c27e5b671]]
- r118 · Raw 1114–1127 · PDF page 453 · book page 431 · b04 · [[#Evidence r118|evidence]] for [[#^a-7e6c27e5b671|a-7e6c27e5b671]]
- r119 · Raw 1131–1136 · PDF page 453 · book page 431 · b05 · [[#Evidence r119|evidence]] for [[#^a-1ca5a7580a45|a-1ca5a7580a45]]
- r120 · Raw 1140–1143 · PDF page 453 · book page 431 · b06 · [[#Evidence r120|evidence]] for [[#^a-1ca5a7580a45|a-1ca5a7580a45]]
- r121 · Raw 1147–1147 · PDF page 453 · book page 431 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r122 · Raw 1151–1154 · PDF page 454 · book page 432 · b01 · navigation · Running heading or folio retained at its original page.
- r123 · Raw 1158–1162 · PDF page 454 · book page 432 · b02 · [[#Evidence r123|evidence]] for [[#^a-1ca5a7580a45|a-1ca5a7580a45]]
- r124 · Raw 1166–1169 · PDF page 454 · book page 432 · b03 · [[#Evidence r124|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]]
- r125 · Raw 1173–1183 · PDF page 454 · book page 432 · b04 · [[#Evidence r125|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]]
- r126 · Raw 1187–1197 · PDF page 454 · book page 432 · b05 · [[#Evidence r126|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]]
- r127 · Raw 1201–1208 · PDF page 454 · book page 432 · b06 · [[#Evidence r127|evidence]] for [[#^a-1ea7b37f0b9b|a-1ea7b37f0b9b]]
- r128 · Raw 1212–1224 · PDF page 454 · book page 432 · b07 · [[#Evidence r128|evidence]] for [[#^a-1ea7b37f0b9b|a-1ea7b37f0b9b]]
- r129 · Raw 1228–1232 · PDF page 454 · book page 432 · b08 · [[#Evidence r129|evidence]] for [[#^a-1ea7b37f0b9b|a-1ea7b37f0b9b]]
- r130 · Raw 1236–1236 · PDF page 454 · book page 432 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r131 · Raw 1240–1243 · PDF page 455 · book page 433 · b01 · navigation · Running heading or folio retained at its original page.
- r132 · Raw 1247–1252 · PDF page 455 · book page 433 · b02 · [[#Evidence r132|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]]
- r133 · Raw 1256–1272 · PDF page 455 · book page 433 · b03 · [[#Evidence r133|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]]
- r134 · Raw 1276–1282 · PDF page 455 · book page 433 · b04 · [[#Evidence r134|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]] [[#^a-1ea7b37f0b9b|a-1ea7b37f0b9b]]
- r135 · Raw 1286–1290 · PDF page 455 · book page 433 · b05 · [[#Evidence r135|evidence]] for [[#^a-1ea7b37f0b9b|a-1ea7b37f0b9b]]
- r136 · Raw 1294–1300 · PDF page 455 · book page 433 · b06 · [[#Evidence r136|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]] [[#^a-1ea7b37f0b9b|a-1ea7b37f0b9b]]
- r137 · Raw 1304–1304 · PDF page 455 · book page 433 · visual evidence · [[#Evidence r137|evidence]] for [[#^a-1ea7b37f0b9b|a-1ea7b37f0b9b]]
- r138 · Raw 1308–1311 · PDF page 456 · book page 434 · b01 · navigation · Running heading or folio retained at its original page.
- r139 · Raw 1315–1323 · PDF page 456 · book page 434 · b02 · [[#Evidence r139|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]]
- r140 · Raw 1327–1336 · PDF page 456 · book page 434 · b03 · [[#Evidence r140|evidence]] for [[#^a-eacb4548e5b8|a-eacb4548e5b8]]
- r141 · Raw 1340–1345 · PDF page 456 · book page 434 · b04 · [[#Evidence r141|evidence]] for [[#^a-7ceeabb5d953|a-7ceeabb5d953]] [[#^a-4dfb11521071|a-4dfb11521071]]
- r142 · Raw 1349–1351 · PDF page 456 · book page 434 · b05 · [[#Evidence r142|evidence]] for [[#^a-c72b9855b863|a-c72b9855b863]]
- r143 · Raw 1355–1367 · PDF page 456 · book page 434 · b06 · [[#Evidence r143|evidence]] for [[#^a-c72b9855b863|a-c72b9855b863]]
- r144 · Raw 1371–1381 · PDF page 456 · book page 434 · b07 · [[#Evidence r144|evidence]] for [[#^a-c72b9855b863|a-c72b9855b863]]
- r145 · Raw 1385–1390 · PDF page 456 · book page 434 · b08 · [[#Evidence r145|evidence]] for [[#^a-c72b9855b863|a-c72b9855b863]]
- r146 · Raw 1394–1394 · PDF page 456 · book page 434 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r147 · Raw 1398–1401 · PDF page 457 · book page 435 · b01 · navigation · Running heading or folio retained at its original page.
- r148 · Raw 1405–1415 · PDF page 457 · book page 435 · b02 · [[#Evidence r148|evidence]] for [[#^a-7ceeabb5d953|a-7ceeabb5d953]] [[#^a-4dfb11521071|a-4dfb11521071]]
- r149 · Raw 1419–1435 · PDF page 457 · book page 435 · b03 · [[#Evidence r149|evidence]] for [[#^a-3cddd68c5302|a-3cddd68c5302]] [[#^a-3235c99197d6|a-3235c99197d6]]
- r150 · Raw 1439–1443 · PDF page 457 · book page 435 · b04 · [[#Evidence r150|evidence]] for [[#^a-3cddd68c5302|a-3cddd68c5302]]
- r151 · Raw 1447–1456 · PDF page 457 · book page 435 · b05 · [[#Evidence r151|evidence]] for [[#^a-3cddd68c5302|a-3cddd68c5302]] [[#^a-3235c99197d6|a-3235c99197d6]]
- r152 · Raw 1460–1460 · PDF page 457 · book page 435 · visual evidence · [[#Evidence r152|evidence]] for [[#^a-3235c99197d6|a-3235c99197d6]]
- r153 · Raw 1464–1467 · PDF page 458 · book page 436 · b01 · navigation · Running heading or folio retained at its original page.
- r154 · Raw 1471–1477 · PDF page 458 · book page 436 · b02 · [[#Evidence r154|evidence]] for [[#^a-3cddd68c5302|a-3cddd68c5302]]
- r155 · Raw 1481–1495 · PDF page 458 · book page 436 · b03 · [[#Evidence r155|evidence]] for [[#^a-3cddd68c5302|a-3cddd68c5302]]
- r156 · Raw 1499–1502 · PDF page 458 · book page 436 · b04 · [[#Evidence r156|evidence]] for [[#^a-4dbddc34c5a8|a-4dbddc34c5a8]]
- r157 · Raw 1506–1516 · PDF page 458 · book page 436 · b05 · [[#Evidence r157|evidence]] for [[#^a-4dbddc34c5a8|a-4dbddc34c5a8]]
- r158 · Raw 1520–1535 · PDF page 458 · book page 436 · b06 · [[#Evidence r158|evidence]] for [[#^a-dc41a8d0ba0e|a-dc41a8d0ba0e]]
- r159 · Raw 1539–1539 · PDF page 458 · book page 436 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r160 · Raw 1543–1546 · PDF page 459 · book page 437 · b01 · navigation · Running heading or folio retained at its original page.
- r161 · Raw 1550–1554 · PDF page 459 · book page 437 · b02 · [[#Evidence r161|evidence]] for [[#^a-dc41a8d0ba0e|a-dc41a8d0ba0e]]
- r162 · Raw 1558–1565 · PDF page 459 · book page 437 · b03 · [[#Evidence r162|evidence]] for [[#^a-4dbddc34c5a8|a-4dbddc34c5a8]]
- r163 · Raw 1569–1585 · PDF page 459 · book page 437 · b04 · [[#Evidence r163|evidence]] for [[#^a-4dbddc34c5a8|a-4dbddc34c5a8]]
- r164 · Raw 1589–1600 · PDF page 459 · book page 437 · b05 · [[#Evidence r164|evidence]] for [[#^a-dc41a8d0ba0e|a-dc41a8d0ba0e]]
- r165 · Raw 1604–1616 · PDF page 459 · book page 437 · b06 · [[#Evidence r165|evidence]] for [[#^a-dc41a8d0ba0e|a-dc41a8d0ba0e]]
- r166 · Raw 1620–1620 · PDF page 459 · book page 437 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r167 · Raw 1624–1627 · PDF page 460 · book page 438 · b01 · navigation · Running heading or folio retained at its original page.
- r168 · Raw 1631–1640 · PDF page 460 · book page 438 · b02 · [[#Evidence r168|evidence]] for [[#^a-711d14fc7218|a-711d14fc7218]]
- r169 · Raw 1644–1666 · PDF page 460 · book page 438 · b03 · [[#Evidence r169|evidence]] for [[#^a-711d14fc7218|a-711d14fc7218]] [[#^a-dc41a8d0ba0e|a-dc41a8d0ba0e]]
- r170 · Raw 1670–1676 · PDF page 460 · book page 438 · b04 · [[#Evidence r170|evidence]] for [[#^a-711d14fc7218|a-711d14fc7218]] [[#^a-dc41a8d0ba0e|a-dc41a8d0ba0e]]
- r171 · Raw 1680–1687 · PDF page 460 · book page 438 · b05 · [[#Evidence r171|evidence]] for [[#^a-b6c75a8e8bb5|a-b6c75a8e8bb5]]
- r172 · Raw 1691–1694 · PDF page 460 · book page 438 · b06 · [[#Evidence r172|evidence]] for [[#^a-b6c75a8e8bb5|a-b6c75a8e8bb5]]
- r173 · Raw 1698–1702 · PDF page 460 · book page 438 · b07 · [[#Evidence r173|evidence]] for [[#^a-dc41a8d0ba0e|a-dc41a8d0ba0e]] [[#^a-b6c75a8e8bb5|a-b6c75a8e8bb5]]
- r174 · Raw 1706–1706 · PDF page 460 · book page 438 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r175 · Raw 1710–1713 · PDF page 461 · book page 439 · b01 · navigation · Running heading or folio retained at its original page.
- r176 · Raw 1717–1722 · PDF page 461 · book page 439 · b02 · [[#Evidence r176|evidence]] for [[#^a-4dbddc34c5a8|a-4dbddc34c5a8]]
- r177 · Raw 1726–1737 · PDF page 461 · book page 439 · b03 · [[#Evidence r177|evidence]] for [[#^a-4dbddc34c5a8|a-4dbddc34c5a8]]
- r178 · Raw 1741–1750 · PDF page 461 · book page 439 · b04 · [[#Evidence r178|evidence]] for [[#^a-4dbddc34c5a8|a-4dbddc34c5a8]]
- r179 · Raw 1754–1764 · PDF page 461 · book page 439 · b05 · [[#Evidence r179|evidence]] for [[#^a-d0420acf04fc|a-d0420acf04fc]] [[#^a-1d606b770c72|a-1d606b770c72]]
- r180 · Raw 1768–1774 · PDF page 461 · book page 439 · b06 · [[#Evidence r180|evidence]] for [[#^a-d0420acf04fc|a-d0420acf04fc]] [[#^a-1d606b770c72|a-1d606b770c72]]
- r181 · Raw 1778–1780 · PDF page 461 · book page 439 · b07 · [[#Evidence r181|evidence]] for [[#^a-1d606b770c72|a-1d606b770c72]]
- r182 · Raw 1784–1786 · PDF page 461 · book page 439 · b08 · [[#Evidence r182|evidence]] for [[#^a-1d606b770c72|a-1d606b770c72]]
- r183 · Raw 1790–1793 · PDF page 461 · book page 439 · b09 · [[#Evidence r183|evidence]] for [[#^a-1d606b770c72|a-1d606b770c72]]
- r184 · Raw 1797–1799 · PDF page 461 · book page 439 · b10 · [[#Evidence r184|evidence]] for [[#^a-1d606b770c72|a-1d606b770c72]]
- r185 · Raw 1803–1805 · PDF page 461 · book page 439 · b11 · [[#Evidence r185|evidence]] for [[#^a-1d606b770c72|a-1d606b770c72]]
- r186 · Raw 1809–1811 · PDF page 461 · book page 439 · b12 · [[#Evidence r186|evidence]] for [[#^a-1d606b770c72|a-1d606b770c72]]
- r187 · Raw 1815–1819 · PDF page 461 · book page 439 · b13 · [[#Evidence r187|evidence]] for [[#^a-d0420acf04fc|a-d0420acf04fc]] [[#^a-1d606b770c72|a-1d606b770c72]]
- r188 · Raw 1823–1828 · PDF page 461 · book page 439 · b14 · [[#Evidence r188|evidence]] for [[#^a-d0420acf04fc|a-d0420acf04fc]] [[#^a-1d606b770c72|a-1d606b770c72]]
- r189 · Raw 1832–1832 · PDF page 461 · book page 439 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r190 · Raw 1836–1839 · PDF page 462 · book page 440 · b01 · navigation · Running heading or folio retained at its original page.
- r191 · Raw 1843–1850 · PDF page 462 · book page 440 · b02 · [[#Evidence r191|evidence]] for [[#^a-d6e94ad0041e|a-d6e94ad0041e]]
- r192 · Raw 1854–1867 · PDF page 462 · book page 440 · b03 · [[#Evidence r192|evidence]] for [[#^a-d6e94ad0041e|a-d6e94ad0041e]]
- r193 · Raw 1871–1878 · PDF page 462 · book page 440 · b04 · [[#Evidence r193|evidence]] for [[#^a-d6e94ad0041e|a-d6e94ad0041e]]
- r194 · Raw 1882–1892 · PDF page 462 · book page 440 · b05 · [[#Evidence r194|evidence]] for [[#^a-a6c839908243|a-a6c839908243]] [[#^a-055339320237|a-055339320237]]
- r195 · Raw 1896–1904 · PDF page 462 · book page 440 · b06 · [[#Evidence r195|evidence]] for [[#^a-a6c839908243|a-a6c839908243]] [[#^a-055339320237|a-055339320237]]
- r196 · Raw 1908–1910 · PDF page 462 · book page 440 · b07 · [[#Evidence r196|evidence]] for [[#^a-055339320237|a-055339320237]]
- r197 · Raw 1914–1916 · PDF page 462 · book page 440 · b08 · [[#Evidence r197|evidence]] for [[#^a-055339320237|a-055339320237]]
- r198 · Raw 1920–1923 · PDF page 462 · book page 440 · b09 · [[#Evidence r198|evidence]] for [[#^a-055339320237|a-055339320237]]
- r199 · Raw 1927–1929 · PDF page 462 · book page 440 · b10 · [[#Evidence r199|evidence]] for [[#^a-055339320237|a-055339320237]]
- r200 · Raw 1933–1935 · PDF page 462 · book page 440 · b11 · [[#Evidence r200|evidence]] for [[#^a-055339320237|a-055339320237]]
- r201 · Raw 1939–1941 · PDF page 462 · book page 440 · b12 · [[#Evidence r201|evidence]] for [[#^a-055339320237|a-055339320237]]
- r202 · Raw 1945–1949 · PDF page 462 · book page 440 · b13 · [[#Evidence r202|evidence]] for [[#^a-fa29f79700fb|a-fa29f79700fb]] [[#^a-055339320237|a-055339320237]]
- r203 · Raw 1953–1953 · PDF page 462 · book page 440 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r204 · Raw 1957–1960 · PDF page 463 · book page 441 · b01 · navigation · Running heading or folio retained at its original page.
- r205 · Raw 1964–1976 · PDF page 463 · book page 441 · b02 · [[#Evidence r205|evidence]] for [[#^a-711d14fc7218|a-711d14fc7218]]
- r206 · Raw 1980–2002 · PDF page 463 · book page 441 · b03 · [[#Evidence r206|evidence]] for [[#^a-711d14fc7218|a-711d14fc7218]]
- r207 · Raw 2006–2009 · PDF page 463 · book page 441 · b04 · [[#Evidence r207|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r208 · Raw 2013–2020 · PDF page 463 · book page 441 · b05 · [[#Evidence r208|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r209 · Raw 2024–2027 · PDF page 463 · book page 441 · b06 · [[#Evidence r209|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r210 · Raw 2031–2031 · PDF page 463 · book page 441 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r211 · Raw 2035–2038 · PDF page 464 · book page 442 · b01 · navigation · Running heading or folio retained at its original page.
- r212 · Raw 2042–2052 · PDF page 464 · book page 442 · b02 · [[#Evidence r212|evidence]] for [[#^a-7b1d33d8f7cb|a-7b1d33d8f7cb]] [[#^a-90205038e714|a-90205038e714]]
- r213 · Raw 2056–2062 · PDF page 464 · book page 442 · b03 · [[#Evidence r213|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r214 · Raw 2066–2069 · PDF page 464 · book page 442 · b04 · [[#Evidence r214|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r215 · Raw 2073–2080 · PDF page 464 · book page 442 · b05 · [[#Evidence r215|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r216 · Raw 2084–2086 · PDF page 464 · book page 442 · b06 · [[#Evidence r216|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r217 · Raw 2090–2113 · PDF page 464 · book page 442 · b07 · [[#Evidence r217|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r218 · Raw 2117–2117 · PDF page 464 · book page 442 · visual evidence · [[#Evidence r218|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r219 · Raw 2121–2124 · PDF page 465 · book page 443 · b01 · navigation · Running heading or folio retained at its original page.
- r220 · Raw 2128–2130 · PDF page 465 · book page 443 · b02 · [[#Evidence r220|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r221 · Raw 2134–2138 · PDF page 465 · book page 443 · b03 · [[#Evidence r221|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r222 · Raw 2142–2157 · PDF page 465 · book page 443 · b04 · [[#Evidence r222|evidence]] for [[#^a-866580481c1c|a-866580481c1c]]
- r223 · Raw 2161–2165 · PDF page 465 · book page 443 · b05 · [[#Evidence r223|evidence]] for [[#^a-7b1d33d8f7cb|a-7b1d33d8f7cb]] [[#^a-866580481c1c|a-866580481c1c]]
- r224 · Raw 2169–2190 · PDF page 465 · book page 443 · b06 · [[#Evidence r224|evidence]] for [[#^a-866580481c1c|a-866580481c1c]]
- r225 · Raw 2194–2194 · PDF page 465 · book page 443 · visual evidence · [[#Evidence r225|evidence]] for [[#^a-840cf60b5985|a-840cf60b5985]]
- r226 · Raw 2198–2201 · PDF page 466 · book page 444 · b01 · navigation · Running heading or folio retained at its original page.
- r227 · Raw 2205–2208 · PDF page 466 · book page 444 · b02 · navigation · Case-study subsection heading.
- r228 · Raw 2212–2219 · PDF page 466 · book page 444 · b03 · [[#Evidence r228|evidence]] for [[#^a-7b1d33d8f7cb|a-7b1d33d8f7cb]] [[#^a-43dfd88d9339|a-43dfd88d9339]] [[#^a-d6119476b1d9|a-d6119476b1d9]]
- r229 · Raw 2223–2233 · PDF page 466 · book page 444 · b04 · [[#Evidence r229|evidence]] for [[#^a-7b1d33d8f7cb|a-7b1d33d8f7cb]] [[#^a-43dfd88d9339|a-43dfd88d9339]] [[#^a-acb97aa00d04|a-acb97aa00d04]] [[#^a-d6119476b1d9|a-d6119476b1d9]]
- r230 · Raw 2237–2242 · PDF page 466 · book page 444 · b05 · [[#Evidence r230|evidence]] for [[#^a-7b1d33d8f7cb|a-7b1d33d8f7cb]] [[#^a-43dfd88d9339|a-43dfd88d9339]] [[#^a-d6119476b1d9|a-d6119476b1d9]]
- r231 · Raw 2246–2249 · PDF page 466 · book page 444 · b06 · [[#Evidence r231|evidence]] for [[#^a-d6119476b1d9|a-d6119476b1d9]]
- r232 · Raw 2253–2257 · PDF page 466 · book page 444 · b07 · [[#Evidence r232|evidence]] for [[#^a-43b42e9a81a6|a-43b42e9a81a6]] [[#^a-d6119476b1d9|a-d6119476b1d9]]
- r233 · Raw 2261–2268 · PDF page 466 · book page 444 · b08 · [[#Evidence r233|evidence]] for [[#^a-43b42e9a81a6|a-43b42e9a81a6]] [[#^a-d6119476b1d9|a-d6119476b1d9]]
- r234 · Raw 2272–2286 · PDF page 466 · book page 444 · b09 · [[#Evidence r234|evidence]] for [[#^a-43b42e9a81a6|a-43b42e9a81a6]] [[#^a-d6119476b1d9|a-d6119476b1d9]]
- r235 · Raw 2290–2290 · PDF page 466 · book page 444 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r236 · Raw 2294–2297 · PDF page 467 · book page 445 · b01 · navigation · Running heading or folio retained at its original page.
- r237 · Raw 2301–2304 · PDF page 467 · book page 445 · b02 · [[#Evidence r237|evidence]] for [[#^a-43b42e9a81a6|a-43b42e9a81a6]] [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r238 · Raw 2308–2313 · PDF page 467 · book page 445 · b03 · [[#Evidence r238|evidence]] for [[#^a-7b1d33d8f7cb|a-7b1d33d8f7cb]] [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r239 · Raw 2317–2319 · PDF page 467 · book page 445 · b04 · [[#Evidence r239|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r240 · Raw 2323–2325 · PDF page 467 · book page 445 · b05 · [[#Evidence r240|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r241 · Raw 2329–2331 · PDF page 467 · book page 445 · b06 · [[#Evidence r241|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r242 · Raw 2335–2337 · PDF page 467 · book page 445 · b07 · [[#Evidence r242|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r243 · Raw 2341–2343 · PDF page 467 · book page 445 · b08 · [[#Evidence r243|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r244 · Raw 2347–2349 · PDF page 467 · book page 445 · b09 · [[#Evidence r244|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r245 · Raw 2353–2355 · PDF page 467 · book page 445 · b10 · [[#Evidence r245|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r246 · Raw 2359–2361 · PDF page 467 · book page 445 · b11 · [[#Evidence r246|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r247 · Raw 2365–2367 · PDF page 467 · book page 445 · b12 · [[#Evidence r247|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r248 · Raw 2371–2373 · PDF page 467 · book page 445 · b13 · [[#Evidence r248|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r249 · Raw 2377–2379 · PDF page 467 · book page 445 · b14 · [[#Evidence r249|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r250 · Raw 2383–2385 · PDF page 467 · book page 445 · b15 · [[#Evidence r250|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r251 · Raw 2389–2392 · PDF page 467 · book page 445 · b16 · [[#Evidence r251|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r252 · Raw 2396–2398 · PDF page 467 · book page 445 · b17 · [[#Evidence r252|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r253 · Raw 2402–2405 · PDF page 467 · book page 445 · b18 · [[#Evidence r253|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r254 · Raw 2409–2412 · PDF page 467 · book page 445 · b19 · [[#Evidence r254|evidence]] for [[#^a-7b1d33d8f7cb|a-7b1d33d8f7cb]] [[#^a-acb97aa00d04|a-acb97aa00d04]] [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r255 · Raw 2416–2426 · PDF page 467 · book page 445 · b20 · [[#Evidence r255|evidence]] for [[#^a-acb97aa00d04|a-acb97aa00d04]]
- r256 · Raw 2430–2434 · PDF page 467 · book page 445 · b21 · [[#Evidence r256|evidence]] for [[#^a-acb97aa00d04|a-acb97aa00d04]]
- r257 · Raw 2438–2446 · PDF page 467 · book page 445 · b22 · [[#Evidence r257|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r258 · Raw 2450–2450 · PDF page 467 · book page 445 · visual evidence · [[#Evidence r258|evidence]] for [[#^a-5178c6699cd1|a-5178c6699cd1]]
- r259 · Raw 2454–2457 · PDF page 468 · book page 446 · b01 · navigation · Running heading or folio retained at its original page.
- r260 · Raw 2461–2469 · PDF page 468 · book page 446 · b02 · [[#Evidence r260|evidence]] for [[#^a-3c22f8233504|a-3c22f8233504]]
- r261 · Raw 2473–2484 · PDF page 468 · book page 446 · b03 · [[#Evidence r261|evidence]] for [[#^a-3c22f8233504|a-3c22f8233504]]
- r262 · Raw 2488–2500 · PDF page 468 · book page 446 · b04 · [[#Evidence r262|evidence]] for [[#^a-acb97aa00d04|a-acb97aa00d04]]
- r263 · Raw 2504–2515 · PDF page 468 · book page 446 · b05 · [[#Evidence r263|evidence]] for [[#^a-2bbf7d09a0bc|a-2bbf7d09a0bc]]
- r264 · Raw 2519–2525 · PDF page 468 · book page 446 · b06 · [[#Evidence r264|evidence]] for [[#^a-2bbf7d09a0bc|a-2bbf7d09a0bc]]
- r265 · Raw 2529–2531 · PDF page 468 · book page 446 · b07 · [[#Evidence r265|evidence]] for [[#^a-2bbf7d09a0bc|a-2bbf7d09a0bc]]
- r266 · Raw 2535–2535 · PDF page 468 · book page 446 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r267 · Raw 2539–2542 · PDF page 469 · book page 447 · b01 · navigation · Running heading or folio retained at its original page.
- r268 · Raw 2546–2554 · PDF page 469 · book page 447 · b02 · [[#Evidence r268|evidence]] for [[#^a-2bbf7d09a0bc|a-2bbf7d09a0bc]]
- r269 · Raw 2558–2562 · PDF page 469 · book page 447 · b03 · [[#Evidence r269|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r270 · Raw 2566–2569 · PDF page 469 · book page 447 · b04 · navigation · Case-study subsection heading.
- r271 · Raw 2573–2577 · PDF page 469 · book page 447 · b05 · [[#Evidence r271|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]] [[#^a-3d679943d100|a-3d679943d100]]
- r272 · Raw 2581–2587 · PDF page 469 · book page 447 · b06 · [[#Evidence r272|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r273 · Raw 2591–2596 · PDF page 469 · book page 447 · b07 · [[#Evidence r273|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r274 · Raw 2600–2612 · PDF page 469 · book page 447 · b08 · [[#Evidence r274|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r275 · Raw 2616–2619 · PDF page 469 · book page 447 · b09 · [[#Evidence r275|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r276 · Raw 2623–2629 · PDF page 469 · book page 447 · b10 · [[#Evidence r276|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r277 · Raw 2633–2635 · PDF page 469 · book page 447 · b11 · [[#Evidence r277|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r278 · Raw 2639–2639 · PDF page 469 · book page 447 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r279 · Raw 2643–2646 · PDF page 470 · book page 448 · b01 · navigation · Running heading or folio retained at its original page.
- r280 · Raw 2650–2664 · PDF page 470 · book page 448 · b02 · [[#Evidence r280|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]] [[#^a-7e9ebeda26e7|a-7e9ebeda26e7]] [[#^a-eec79c2f062d|a-eec79c2f062d]] [[#^a-915de5a0bac9|a-915de5a0bac9]] [[#^a-9847b2b174fe|a-9847b2b174fe]] [[#^a-71aea1094a39|a-71aea1094a39]] [[#^a-e2760ff59a34|a-e2760ff59a34]] [[#^a-daebc7896940|a-daebc7896940]] [[#^a-3d679943d100|a-3d679943d100]]
- r281 · Raw 2668–2679 · PDF page 470 · book page 448 · b03 · [[#Evidence r281|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]]
- r282 · Raw 2683–2687 · PDF page 470 · book page 448 · b04 · [[#Evidence r282|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]]
- r283 · Raw 2691–2691 · PDF page 470 · book page 448 · visual evidence · [[#Evidence r283|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]] [[#^a-7e9ebeda26e7|a-7e9ebeda26e7]] [[#^a-eec79c2f062d|a-eec79c2f062d]] [[#^a-915de5a0bac9|a-915de5a0bac9]]
- r284 · Raw 2695–2698 · PDF page 471 · book page 449 · b01 · navigation · Running heading or folio retained at its original page.
- r285 · Raw 2702–2709 · PDF page 471 · book page 449 · b02 · [[#Evidence r285|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]]
- r286 · Raw 2713–2716 · PDF page 471 · book page 449 · b03 · [[#Evidence r286|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]] [[#^a-915de5a0bac9|a-915de5a0bac9]]
- r287 · Raw 2720–2732 · PDF page 471 · book page 449 · b04 · [[#Evidence r287|evidence]] for [[#^a-57aaec0fc7b8|a-57aaec0fc7b8]] [[#^a-915de5a0bac9|a-915de5a0bac9]] [[#^a-d39cc6809c48|a-d39cc6809c48]] [[#^a-daebc7896940|a-daebc7896940]] [[#^a-33caf324a524|a-33caf324a524]] [[#^a-6e2cdd7c241e|a-6e2cdd7c241e]] [[#^a-3d679943d100|a-3d679943d100]]
- r288 · Raw 2736–2752 · PDF page 471 · book page 449 · b05 · [[#Evidence r288|evidence]] for [[#^a-3d679943d100|a-3d679943d100]]
- r289 · Raw 2756–2765 · PDF page 471 · book page 449 · b06 · [[#Evidence r289|evidence]] for [[#^a-3d679943d100|a-3d679943d100]]
- r290 · Raw 2769–2772 · PDF page 471 · book page 449 · b07 · [[#Evidence r290|evidence]] for [[#^a-3d679943d100|a-3d679943d100]]
- r291 · Raw 2776–2776 · PDF page 471 · book page 449 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r292 · Raw 2780–2783 · PDF page 472 · book page 450 · b01 · navigation · Running heading or folio retained at its original page.
- r293 · Raw 2787–2795 · PDF page 472 · book page 450 · b02 · [[#Evidence r293|evidence]] for [[#^a-570b67b46642|a-570b67b46642]]
- r294 · Raw 2799–2801 · PDF page 472 · book page 450 · b03 · [[#Evidence r294|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r295 · Raw 2805–2810 · PDF page 472 · book page 450 · b04 · [[#Evidence r295|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r296 · Raw 2814–2816 · PDF page 472 · book page 450 · b05 · [[#Evidence r296|evidence]] for [[#^a-841c17375701|a-841c17375701]]
- r297 · Raw 2820–2825 · PDF page 472 · book page 450 · b06 · [[#Evidence r297|evidence]] for [[#^a-80788eca7190|a-80788eca7190]]
- r298 · Raw 2829–2832 · PDF page 472 · book page 450 · b07 · navigation · Case-study subsection heading.
- r299 · Raw 2836–2847 · PDF page 472 · book page 450 · b08 · [[#Evidence r299|evidence]] for [[#^a-a759bea21452|a-a759bea21452]]
- r300 · Raw 2851–2865 · PDF page 472 · book page 450 · b09 · [[#Evidence r300|evidence]] for [[#^a-a759bea21452|a-a759bea21452]]
- r301 · Raw 2869–2871 · PDF page 472 · book page 450 · b10 · [[#Evidence r301|evidence]] for [[#^a-d036755bdc9b|a-d036755bdc9b]]
- r302 · Raw 2875–2875 · PDF page 472 · book page 450 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r303 · Raw 2879–2882 · PDF page 473 · book page 451 · b01 · navigation · Running heading or folio retained at its original page.
- r304 · Raw 2886–2895 · PDF page 473 · book page 451 · b02 · [[#Evidence r304|evidence]] for [[#^a-d77a571909fc|a-d77a571909fc]]
- r305 · Raw 2899–2910 · PDF page 473 · book page 451 · b03 · [[#Evidence r305|evidence]] for [[#^a-d77a571909fc|a-d77a571909fc]]
- r306 · Raw 2914–2928 · PDF page 473 · book page 451 · b04 · [[#Evidence r306|evidence]] for [[#^a-d77a571909fc|a-d77a571909fc]]
- r307 · Raw 2932–2943 · PDF page 473 · book page 451 · b05 · [[#Evidence r307|evidence]] for [[#^a-a759bea21452|a-a759bea21452]]
- r308 · Raw 2947–2951 · PDF page 473 · book page 451 · b06 · [[#Evidence r308|evidence]] for [[#^a-a759bea21452|a-a759bea21452]]
- r309 · Raw 2955–2955 · PDF page 473 · book page 451 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r310 · Raw 2959–2962 · PDF page 474 · book page 452 · b01 · navigation · Running heading or folio retained at its original page.
- r311 · Raw 2966–2974 · PDF page 474 · book page 452 · b02 · [[#Evidence r311|evidence]] for [[#^a-d77a571909fc|a-d77a571909fc]]
- r312 · Raw 2978–2988 · PDF page 474 · book page 452 · b03 · [[#Evidence r312|evidence]] for [[#^a-de45fb01c780|a-de45fb01c780]]
- r313 · Raw 2992–2995 · PDF page 474 · book page 452 · b04 · [[#Evidence r313|evidence]] for [[#^a-a759bea21452|a-a759bea21452]]
- r314 · Raw 2999–3014 · PDF page 474 · book page 452 · b05 · [[#Evidence r314|evidence]] for [[#^a-d77a571909fc|a-d77a571909fc]] [[#^a-bf552ced76a0|a-bf552ced76a0]]
- r315 · Raw 3018–3023 · PDF page 474 · book page 452 · b06 · [[#Evidence r315|evidence]] for [[#^a-a759bea21452|a-a759bea21452]] [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r316 · Raw 3027–3029 · PDF page 474 · book page 452 · b07 · [[#Evidence r316|evidence]] for [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r317 · Raw 3033–3035 · PDF page 474 · book page 452 · b08 · [[#Evidence r317|evidence]] for [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r318 · Raw 3039–3041 · PDF page 474 · book page 452 · b09 · [[#Evidence r318|evidence]] for [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r319 · Raw 3045–3047 · PDF page 474 · book page 452 · b10 · [[#Evidence r319|evidence]] for [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r320 · Raw 3051–3056 · PDF page 474 · book page 452 · b11 · [[#Evidence r320|evidence]] for [[#^a-de45fb01c780|a-de45fb01c780]] [[#^a-bf95f6f9c261|a-bf95f6f9c261]]
- r321 · Raw 3060–3060 · PDF page 474 · book page 452 · visual evidence · [[#Evidence r321|evidence]] for [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r322 · Raw 3064–3067 · PDF page 475 · book page 453 · b01 · navigation · Running heading or folio retained at its original page.
- r323 · Raw 3071–3074 · PDF page 475 · book page 453 · b02 · [[#Evidence r323|evidence]] for [[#^a-d036755bdc9b|a-d036755bdc9b]]
- r324 · Raw 3078–3082 · PDF page 475 · book page 453 · b03 · [[#Evidence r324|evidence]] for [[#^a-de45fb01c780|a-de45fb01c780]] [[#^a-bf95f6f9c261|a-bf95f6f9c261]] [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r325 · Raw 3086–3100 · PDF page 475 · book page 453 · b04 · [[#Evidence r325|evidence]] for [[#^a-de45fb01c780|a-de45fb01c780]] [[#^a-bf95f6f9c261|a-bf95f6f9c261]]
- r326 · Raw 3104–3107 · PDF page 475 · book page 453 · b05 · [[#Evidence r326|evidence]] for [[#^a-cb15593e208e|a-cb15593e208e]]
- r327 · Raw 3111–3124 · PDF page 475 · book page 453 · b06 · [[#Evidence r327|evidence]] for [[#^a-cb15593e208e|a-cb15593e208e]]
- r328 · Raw 3128–3131 · PDF page 475 · book page 453 · b07 · [[#Evidence r328|evidence]] for [[#^a-a16609c8e56e|a-a16609c8e56e]]
- r329 · Raw 3135–3135 · PDF page 475 · book page 453 · visual evidence · [[#Evidence r329|evidence]] for [[#^a-adb1e7225846|a-adb1e7225846]] [[#^a-d7f0d6909bbe|a-d7f0d6909bbe]]
- r330 · Raw 3139–3142 · PDF page 476 · book page 454 · b01 · navigation · Running heading or folio retained at its original page.
- r331 · Raw 3146–3158 · PDF page 476 · book page 454 · b02 · [[#Evidence r331|evidence]] for [[#^a-cb15593e208e|a-cb15593e208e]] [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r332 · Raw 3162–3164 · PDF page 476 · book page 454 · b03 · [[#Evidence r332|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r333 · Raw 3168–3170 · PDF page 476 · book page 454 · b04 · [[#Evidence r333|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r334 · Raw 3174–3176 · PDF page 476 · book page 454 · b05 · [[#Evidence r334|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r335 · Raw 3180–3182 · PDF page 476 · book page 454 · b06 · [[#Evidence r335|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r336 · Raw 3186–3188 · PDF page 476 · book page 454 · b07 · [[#Evidence r336|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r337 · Raw 3192–3195 · PDF page 476 · book page 454 · b08 · [[#Evidence r337|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r338 · Raw 3199–3201 · PDF page 476 · book page 454 · b09 · [[#Evidence r338|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r339 · Raw 3205–3207 · PDF page 476 · book page 454 · b10 · [[#Evidence r339|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r340 · Raw 3211–3214 · PDF page 476 · book page 454 · b11 · [[#Evidence r340|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r341 · Raw 3218–3220 · PDF page 476 · book page 454 · b12 · [[#Evidence r341|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r342 · Raw 3224–3226 · PDF page 476 · book page 454 · b13 · [[#Evidence r342|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r343 · Raw 3230–3232 · PDF page 476 · book page 454 · b14 · [[#Evidence r343|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r344 · Raw 3236–3243 · PDF page 476 · book page 454 · b15 · [[#Evidence r344|evidence]] for [[#^a-cb15593e208e|a-cb15593e208e]] [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r345 · Raw 3247–3255 · PDF page 476 · book page 454 · b16 · [[#Evidence r345|evidence]] for [[#^a-cb15593e208e|a-cb15593e208e]] [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r346 · Raw 3259–3268 · PDF page 476 · book page 454 · b17 · [[#Evidence r346|evidence]] for [[#^a-a16609c8e56e|a-a16609c8e56e]] [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r347 · Raw 3272–3272 · PDF page 476 · book page 454 · visual evidence · [[#Evidence r347|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r348 · Raw 3276–3279 · PDF page 477 · book page 455 · b01 · navigation · Running heading or folio retained at its original page.
- r349 · Raw 3283–3286 · PDF page 477 · book page 455 · b02 · [[#Evidence r349|evidence]] for [[#^a-aa2fe546db14|a-aa2fe546db14]]
- r350 · Raw 3290–3300 · PDF page 477 · book page 455 · b03 · [[#Evidence r350|evidence]] for [[#^a-abbc8e527b4b|a-abbc8e527b4b]]
- r351 · Raw 3304–3308 · PDF page 477 · book page 455 · b04 · [[#Evidence r351|evidence]] for [[#^a-abbc8e527b4b|a-abbc8e527b4b]] [[#^a-0283036f1581|a-0283036f1581]]
- r352 · Raw 3312–3316 · PDF page 477 · book page 455 · b05 · [[#Evidence r352|evidence]] for [[#^a-0283036f1581|a-0283036f1581]]
- r353 · Raw 3320–3322 · PDF page 477 · book page 455 · b06 · [[#Evidence r353|evidence]] for [[#^a-0283036f1581|a-0283036f1581]]
- r354 · Raw 3326–3328 · PDF page 477 · book page 455 · b07 · [[#Evidence r354|evidence]] for [[#^a-0283036f1581|a-0283036f1581]]
- r355 · Raw 3332–3334 · PDF page 477 · book page 455 · b08 · [[#Evidence r355|evidence]] for [[#^a-0283036f1581|a-0283036f1581]]
- r356 · Raw 3338–3352 · PDF page 477 · book page 455 · b09 · [[#Evidence r356|evidence]] for [[#^a-abbc8e527b4b|a-abbc8e527b4b]] [[#^a-0283036f1581|a-0283036f1581]]
- r357 · Raw 3356–3368 · PDF page 477 · book page 455 · b10 · [[#Evidence r357|evidence]] for [[#^a-a16609c8e56e|a-a16609c8e56e]] [[#^a-0283036f1581|a-0283036f1581]]
- r358 · Raw 3372–3375 · PDF page 477 · book page 455 · b11 · [[#Evidence r358|evidence]] for [[#^a-a16609c8e56e|a-a16609c8e56e]] [[#^a-0283036f1581|a-0283036f1581]]
- r359 · Raw 3379–3381 · PDF page 477 · book page 455 · b12 · [[#Evidence r359|evidence]] for [[#^a-0283036f1581|a-0283036f1581]]
- r360 · Raw 3385–3385 · PDF page 477 · book page 455 · visual evidence · [[#Evidence r360|evidence]] for [[#^a-0283036f1581|a-0283036f1581]]
- r361 · Raw 3389–3392 · PDF page 478 · book page 456 · b01 · navigation · Running heading or folio retained at its original page.
- r362 · Raw 3396–3404 · PDF page 478 · book page 456 · b02 · [[#Evidence r362|evidence]] for [[#^a-abbc8e527b4b|a-abbc8e527b4b]] [[#^a-374581960130|a-374581960130]]
- r363 · Raw 3408–3418 · PDF page 478 · book page 456 · b03 · [[#Evidence r363|evidence]] for [[#^a-abbc8e527b4b|a-abbc8e527b4b]]
- r364 · Raw 3422–3436 · PDF page 478 · book page 456 · b04 · [[#Evidence r364|evidence]] for [[#^a-abbc8e527b4b|a-abbc8e527b4b]]
- r365 · Raw 3440–3440 · PDF page 478 · book page 456 · visual evidence · [[#Evidence r365|evidence]] for [[#^a-374581960130|a-374581960130]]
- r366 · Raw 3444–3447 · PDF page 479 · book page 457 · b01 · navigation · Running heading or folio retained at its original page.
- r367 · Raw 3451–3454 · PDF page 479 · book page 457 · b02 · [[#Evidence r367|evidence]] for [[#^a-374581960130|a-374581960130]]
- r368 · Raw 3458–3464 · PDF page 479 · book page 457 · b03 · [[#Evidence r368|evidence]] for [[#^a-abbc8e527b4b|a-abbc8e527b4b]]
- r369 · Raw 3468–3476 · PDF page 479 · book page 457 · b04 · [[#Evidence r369|evidence]] for [[#^a-a16609c8e56e|a-a16609c8e56e]]
- r370 · Raw 3480–3482 · PDF page 479 · book page 457 · b05 · [[#Evidence r370|evidence]] for [[#^a-374581960130|a-374581960130]]
- r371 · Raw 3486–3489 · PDF page 479 · book page 457 · b06 · [[#Evidence r371|evidence]] for [[#^a-a16609c8e56e|a-a16609c8e56e]]
- r372 · Raw 3493–3493 · PDF page 479 · book page 457 · visual evidence · metadata · The graphics layer contains the running rule and a separator over the note about the field experiment.
- r373 · Raw 3497–3497 · PDF page 480 · book page 458 · visual evidence · metadata · The original rendered page was visually verified as blank.
- s01 · Structured 3–3 · Applications and Case Studies · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Applications and Case Studies · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 443 · book page 421 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=443|PDF page 443]]

> ````text
> Chapter 16
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 443 · book page 421 · b03 · lines 17–29 · [[AI Engineer - Attachments/RLbook2020.pdf#page=443|PDF page 443]]

> ````text
> In this chapter we present a few case studies of reinforcement learning. Several of these
> are substantial applications of potential economic signiﬁcance. One, Samuel’s checkers
> player, is primarily of historical interest. Our presentations are intended to illustrate some
> of the trade-o↵s and issues that arise in real applications. For example, we emphasize how
> domain knowledge is incorporated into the formulation and solution of the problem. We
> also highlight the representation issues that are so often critical to successful applications.
> The algorithms used in some of these case studies are substantially more complex than
> those we have presented in the rest of the book. Applications of reinforcement learning
> are still far from routine and typically require as much art as science. Making applications
> easier and more straightforward is one of the goals of current research in reinforcement
> learning.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 443 · book page 421 · b04 · lines 33–36 · [[AI Engineer - Attachments/RLbook2020.pdf#page=443|PDF page 443]]

> ````text
> 16.1
> TD-Gammon
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 443 · book page 421 · b05 · lines 40–49 · [[AI Engineer - Attachments/RLbook2020.pdf#page=443|PDF page 443]]

> ````text
> One of the most impressive applications of reinforcement learning to date is that by
> Gerald Tesauro to the game of backgammon (Tesauro, 1992, 1994, 1995, 2002). Tesauro’s
> program, TD-Gammon, required little backgammon knowledge, yet learned to play
> extremely well, near the level of the world’s strongest grandmasters.
> The learning
> algorithm in TD-Gammon was a straightforward combination of the TD(λ) algorithm
> and nonlinear function approximation using a multilayer artiﬁcial neural network (ANN)
> trained by backpropagating TD errors.
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 443 · book page 421 · b06 · lines 53–62 · [[AI Engineer - Attachments/RLbook2020.pdf#page=443|PDF page 443]]

> ````text
> Backgammon is a major game in the sense that it is played throughout the world,
> with numerous tournaments and regular world championship matches. It is in part a
> game of chance, and it is a popular vehicle for waging signiﬁcant sums of money. There
> are probably more professional backgammon players than there are professional chess
> players. The game is played with 15 white and 15 black pieces on a board of 24 locations,
> called points. To the right on the next page is shown a typical position early in the game,
> seen from the perspective of the white player. White here has just rolled the dice and
> obtained a 5 and a 2. This means that he can move one of his pieces 5 steps and one
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b02 · lines 73–84 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> 18
> 17 16
> 15 14
> 13
> 19
> 20
> 21
> 22
> 23
> 24
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b03 · lines 88–91 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> white pieces move 
>    counterclockwise
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b04 · lines 95–107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> 1
> 2
> 3
> 4
> 5
> 6
> 7
> 8
> 9
> 10
> 11 12
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b05 · lines 111–114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
>     black pieces 
> move clockwise
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b06 · lines 118–120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> A backgammon position
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b07 · lines 124–139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> (possibly the same piece) 2 steps. For
> example, he could move two pieces from
> the 12 point, one to the 17 point, and
> one to the 14 point. White’s objective is
> to advance all of his pieces into the last
> quadrant (points 19–24) and then o↵
> the board. The ﬁrst player to remove
> all his pieces wins. One complication
> is that the pieces interact as they pass
> each other going in di↵erent directions.
> For example, if it were black’s move, he
> could use the dice roll of 2 to move a
> piece from the 24 point to the 22 point,
> “hitting” the white piece there. Pieces that have been hit are placed on the “bar” in the
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b08 · lines 143–151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> middle of the board (where we already see one previously hit black piece), from whence
> they reenter the race from the start. However, if there are two pieces on a point, then
> the opponent cannot move to that point; the pieces are protected from being hit. Thus,
> white cannot use his 5–2 dice roll to move either of his pieces on the 1 point, because
> their possible resulting points are occupied by groups of black pieces. Forming contiguous
> blocks of occupied points to block the opponent is one of the elementary strategies of the
> game.
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b09 · lines 155–166 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> Backgammon involves several further complications, but the above description gives
> the basic idea. With 30 pieces and 24 possible locations (26, counting the bar and
> o↵-the-board) it should be clear that the number of possible backgammon positions is
> enormous, far more than the number of memory elements one could have in any physically
> realizable computer. The number of moves possible from each position is also large. For a
> typical dice roll there might be 20 di↵erent ways of playing. In considering future moves,
> such as the response of the opponent, one must consider the possible dice rolls as well.
> The result is that the game tree has an e↵ective branching factor of about 400. This is
> far too large to permit e↵ective use of the conventional heuristic search methods that
> have proved so e↵ective in games like chess and checkers.
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b10 · lines 170–179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> On the other hand, the game is a good match to the capabilities of TD learning
> methods. Although the game is highly stochastic, a complete description of the game’s
> state is available at all times. The game evolves over a sequence of moves and positions
> until ﬁnally ending in a win for one player or the other, ending the game. The outcome
> can be interpreted as a ﬁnal reward to be predicted. On the other hand, the theoretical
> results we have described so far cannot be usefully applied to this task. The number of
> states is so large that a lookup table cannot be used, and the opponent is a source of
> uncertainty and time variation.
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · b11 · lines 183–189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> ````text
> TD-Gammon used a nonlinear form of TD(λ). The estimated value, ˆv(s,w), of any
> state (board position) s was meant to estimate the probability of winning starting from
> state s. To achieve this, rewards were deﬁned as zero for all time steps except those
> on which the game is won. To implement the value function, TD-Gammon used a
> standard multilayer ANN, much like that shown to the right on the next page. (The real
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 444 · book page 422 · visual evidence · lines 193–193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=444|PDF page 444]]

> Page inventory records 0 embedded image placements and 131 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=444|View original page]]

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b02 · lines 204–206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> predicted probability
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b03 · lines 210–212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> ˆv(St,w)
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b04 · lines 216–218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> of winning, Vt
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b05 · lines 222–224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> TD error
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b06 · lines 228–230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> TD error,
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b07 · lines 234–236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> Vt+1! Vt
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b08 · lines 240–242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> ˆv(St+1,w) −ˆv(St,w)
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b09 · lines 246–249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> . . .
> . . .
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b10 · lines 253–255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> hidden units
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b11 · lines 259–262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> . . .
> . . .
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b12 · lines 266–268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> hidden unit
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b13 · lines 272–274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> (40-80)
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b14 · lines 278–289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> network had two additional units in its
> ﬁnal layer to estimate the probability of
> each player’s winning in a special way
> called a “gammon” or “backgammon.”)
> The network consisted of a layer of input
> units, a layer of hidden units, and a ﬁnal
> output unit. The input to the network
> was a representation of a backgammon
> position, and the output was an estimate
> of the value of that position.
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b15 · lines 293–296 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> . . .
> . . .
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b16 · lines 300–302 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> backgammon position (198 input units)
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b17 · lines 306–308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> Figure 16.1: The TD-Gammon ANN
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b18 · lines 312–333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> In the ﬁrst version of TD-Gammon,
> TD-Gammon 0.0, backgammon posi-
> tions were represented to the network
> in a relatively direct way that involved
> little backgammon knowledge. It did,
> however, involve substantial knowledge of how ANNs work and how information is best
> presented to them. It is instructive to note the exact representation Tesauro chose. There
> were a total of 198 input units to the network. For each point on the backgammon board,
> four units indicated the number of white pieces on the point. If there were no white
> pieces, then all four units took on the value zero. If there was one piece, then the ﬁrst
> unit took on the value 1. This encoded the elementary concept of a “blot,” i.e., a piece
> that can be hit by the opponent. If there were two or more pieces, then the second unit
> was set to 1. This encoded the basic concept of a “made point” on which the opponent
> cannot land. If there were exactly three pieces on the point, then the third unit was set
> to 1. This encoded the basic concept of a “single spare,” i.e., an extra piece in addition
> to the two pieces that made the point. Finally, if there were more than three pieces, the
> fourth unit was set to a value proportionate to the number of additional pieces beyond
> three. Letting n denote the total number of pieces on the point, if n > 3, then the fourth
> unit took on the value (n−3)/2. This encoded a linear representation of “multiple spares”
> at the given point.
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b19 · lines 337–349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> With four units for white and four for black at each of the 24 points, that made a
> total of 192 units. Two additional units encoded the number of white and black pieces on
> the bar (each took the value n/2, where n is the number of pieces on the bar), and two
> more encoded the number of black and white pieces already successfully removed from
> the board (these took the value n/15, where n is the number of pieces already borne
> o↵). Finally, two units indicated in a binary fashion whether it was white’s or black’s
> turn to move. The general logic behind these choices should be clear. Basically, Tesauro
> tried to represent the position in a straightforward way, while keeping the number of
> units relatively small. He provided one unit for each conceptually distinct possibility that
> seemed likely to be relevant, and he scaled them to roughly the same range, in this case
> between 0 and 1.
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · b20 · lines 353–357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> ````text
> Given a representation of a backgammon position, the network computed its estimated
> value in the standard way. Corresponding to each connection from an input unit to a
> hidden unit was a real-valued weight. Signals from each input unit were multiplied by
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 445 · book page 423 · visual evidence · lines 361–361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=445|PDF page 445]]

> Page inventory records 0 embedded image placements and 72 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=445|View original page]]

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b02 · lines 372–375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> their corresponding weights and summed at the hidden unit. The output, h(j), of hidden
> unit j was a nonlinear sigmoid function of the weighted sum:
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b03 · lines 379–381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> h(j) = σ
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b04 · lines 385–387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> wijxi
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b05 · lines 391–393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> i wijxi ,
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b06 · lines 397–399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> !
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b07 · lines 403–405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> i
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b08 · lines 409–413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> =
> 1
> 1 + e−P
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b09 · lines 417–419 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
>  X
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b10 · lines 423–431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> where xi is the value of the ith input unit and wij is the weight of its connection to the
> jth hidden unit (all the weights in the network together make up the parameter vector w).
> The output of the sigmoid is always between 0 and 1, and has a natural interpretation as
> a probability based on a summation of evidence. The computation from hidden units
> to the output unit was entirely analogous. Each connection from a hidden unit to the
> output unit had a separate weight. The output unit formed the weighted sum and then
> passed it through the same sigmoid nonlinearity.
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b11 · lines 435–439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> TD-Gammon used the semi-gradient form of the TD(λ) algorithm described in Sec-
> tion 12.2, with the gradients computed by the error backpropagation algorithm (Rumel-
> hart, Hinton, and Williams, 1986). Recall that the general update rule for this case is
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b12 · lines 443–446 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> zt,
> (16.1)
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b13 · lines 450–452 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b14 · lines 456–458 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> Rt+1 + γˆv(St+1,wt) −ˆv(St,wt)
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b15 · lines 462–464 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> h
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b16 · lines 468–470 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> i
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b17 · lines 474–477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> where wt is the vector of all modiﬁable parameters (in this case, the weights of the
> network) and zt is a vector of eligibility traces, one for each component of wt, updated by
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b18 · lines 481–483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> zt .= γλzt−1 + rˆv(St,wt),
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b19 · lines 487–492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> with z0 .= 0. The gradient in this equation can be computed eﬃciently by the backpropa-
> gation procedure. For the backgammon application, in which γ = 1 and the reward is
> always zero except upon winning, the TD error portion of the learning rule is usually
> just ˆv(St+1,w) −ˆv(St,w), as suggested in Figure 16.1.
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b20 · lines 496–508 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> To apply the learning rule we need a source of backgammon games. Tesauro obtained
> an unending sequence of games by playing his learning backgammon player against itself.
> To choose its moves, TD-Gammon considered each of the 20 or so ways it could play
> its dice roll and the corresponding positions that would result. The resulting positions
> are afterstates as discussed in Section 6.8. The network was consulted to estimate each
> of their values. The move was then selected that would lead to the position with the
> highest estimated value. Continuing in this way, with TD-Gammon making the moves
> for both sides, it was possible to easily generate large numbers of backgammon games.
> Each game was treated as an episode, with the sequence of positions acting as the states,
> S0, S1, S2, . . .. Tesauro applied the nonlinear TD rule (16.1) fully incrementally, that is,
> after each individual move.
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b21 · lines 512–518 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> The weights of the network were set initially to small random values. The initial
> evaluations were thus entirely arbitrary. Because the moves were selected on the basis
> of these evaluations, the initial moves were inevitably poor, and the initial games often
> lasted hundreds or thousands of moves before one side or the other won, almost by
> accident. After a few dozen games however, performance improved rapidly.
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · b22 · lines 522–525 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> ````text
> After playing about 300,000 games against itself, TD-Gammon 0.0 as described above
> learned to play approximately as well as the best previous backgammon computer
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 446 · book page 424 · visual evidence · lines 529–529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=446|PDF page 446]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=446|View original page]]

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 447 · book page 425 · b02 · lines 540–553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=447|PDF page 447]]

> ````text
> programs. This was a striking result because all the previous high-performance computer
> programs had used extensive backgammon knowledge. For example, the reigning champion
> program at the time was, arguably, Neurogammon, another program written by Tesauro
> that used an ANN but not TD learning. Neurogammon’s network was trained on a
> large training corpus of exemplary moves provided by backgammon experts, and, in
> addition, started with a set of features specially crafted for backgammon. Neurogammon
> was a highly tuned, highly e↵ective backgammon program that decisively won the
> World Backgammon Olympiad in 1989.
> TD-Gammon 0.0, on the other hand, was
> constructed with essentially zero backgammon knowledge. That it was able to do as
> well as Neurogammon and all other approaches is striking testimony to the potential of
> self-play learning methods.
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 447 · book page 425 · b03 · lines 557–564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=447|PDF page 447]]

> ````text
> The tournament success of TD-Gammon 0.0 with zero expert backgammon knowledge
> suggested an obvious modiﬁcation: add the specialized backgammon features but keep
> the self-play TD learning method. This produced TD-Gammon 1.0. TD-Gammon 1.0 was
> clearly substantially better than all previous backgammon programs and found serious
> competition only among human experts. Later versions of the program, TD-Gammon 2.0
> (40 hidden units) and TD-Gammon 2.1 (80 hidden units), were augmented with a selective
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 447 · book page 425 · b04 · lines 568–583 · [[AI Engineer - Attachments/RLbook2020.pdf#page=447|PDF page 447]]

> ````text
> two-ply search procedure. To select moves, these programs looked ahead not just to the
> positions that would immediately result, but also to the opponent’s possible dice rolls
> and moves. Assuming the opponent always took the move that appeared immediately
> best for him, the expected value of each candidate move was computed and the best
> was selected. To save computer time, the second ply of search was conducted only for
> candidate moves that were ranked highly after the ﬁrst ply, about four or ﬁve moves on
> average. Two-ply search a↵ected only the moves selected; the learning process proceeded
> exactly as before. The ﬁnal versions of the program, TD-Gammon 3.0 and 3.1, used 160
> hidden units and a selective three-ply search. TD-Gammon illustrates the combination
> of learned value functions and decision-time search as in heuristic search and MCTS
> methods. In follow-on work, Tesauro and Galperin (1997) explored trajectory sampling
> methods as an alternative to full-width search, which reduced the error rate of live play
> by large numerical factors (4x–6x) while keeping the think time reasonable at ⇠5–10
> seconds per move.
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 447 · book page 425 · b05 · lines 587–590 · [[AI Engineer - Attachments/RLbook2020.pdf#page=447|PDF page 447]]

> ````text
> During the 1990s, Tesauro was able to play his programs in a signiﬁcant number of
> games against world-class human players. A summary of the results is given in Table 16.1.
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 447 · book page 425 · b06 · lines 594–627 · [[AI Engineer - Attachments/RLbook2020.pdf#page=447|PDF page 447]]

> ````text
> Program
> Hidden
> Training
> Opponents
> Results
> Units
> Games
> TD-Gammon 0.0
> 40
> 300,000
> other programs
> tied for best
> TD-Gammon 1.0
> 80
> 300,000
> Robertie, Magriel, ...
> −13 pts / 51 games
> TD-Gammon 2.0
> 40
> 800,000
> various Grandmasters
> −7 pts / 38 games
> TD-Gammon 2.1
> 80
> 1,500,000
> Robertie
> −1 pt / 40 games
> TD-Gammon 3.0
> 80
> 1,500,000
> Kazaros
> +6 pts / 20 games
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 447 · book page 425 · b07 · lines 631–633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=447|PDF page 447]]

> ````text
> Table 16.1: Summary of TD-Gammon Results
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 447 · book page 425 · visual evidence · lines 637–637 · [[AI Engineer - Attachments/RLbook2020.pdf#page=447|PDF page 447]]

> Page inventory records 0 embedded image placements and 51 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=447|View original page]]

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b02 · lines 648–656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> Based on these results and analyses by backgammon grandmasters (Robertie, 1992; see
> Tesauro, 1995), TD-Gammon 3.0 appeared to play at close to, or possibly better than,
> the playing strength of the best human players in the world. Tesauro reported in a
> subsequent article (Tesauro, 2002) the results of an extensive rollout analysis of the move
> decisions and doubling decisions of TD-Gammon relative to top human players. The
> conclusion was that TD-Gammon 3.1 had a “lopsided advantage” in piece-movement
> decisions, and a “slight edge” in doubling decisions, over top humans.
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b03 · lines 660–666 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> TD-Gammon had a signiﬁcant impact on the way the best human players play the
> game. For example, it learned to play certain opening positions di↵erently than was
> the convention among the best human players. Based on TD-Gammon’s success and
> further analysis, the best human players now play these positions as TD-Gammon does
> (Tesauro, 1995). The impact on human play was greatly accelerated when several other
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b04 · lines 670–675 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> self-teaching ANN backgammon programs inspired by TD-Gammon, such as Jellyﬁsh,
> Snowie, and GNUBackgammon, became widely available. These programs enabled wide
> dissemination of new knowledge generated by the ANNs, resulting in great improvements
> in the overall caliber of human tournament play (Tesauro, 2002).
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b05 · lines 679–682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> 16.2
> Samuel’s Checkers Player
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b06 · lines 686–689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> An important precursor to Tesauro’s TD-Gammon was the seminal work of Arthur Samuel
> (1959, 1967) in constructing programs for learning to play checkers. Samuel was one of
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b07 · lines 693–699 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> the ﬁrst to make e↵ective use of heuristic search methods and of what we would now call
> temporal-di↵erence learning. His checkers players are instructive case studies in addition
> to being of historical interest. We emphasize the relationship of Samuel’s methods to
> modern reinforcement learning methods and try to convey some of Samuel’s motivation
> for using them.
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b08 · lines 703–706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> Samuel ﬁrst wrote a checkers-playing program for the IBM 701 in 1952. His ﬁrst
> learning program was completed in 1955 and was demonstrated on television in 1956.
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b09 · lines 710–717 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> Later versions of the program achieved good, though not expert, playing skill. Samuel
> was attracted to game-playing as a domain for studying machine learning because games
> are less complicated than problems “taken from life” while still allowing fruitful study of
> how heuristic procedures and learning can be used together. He chose to study checkers
> instead of chess because its relative simplicity made it possible to focus more strongly on
> learning.
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 448 · book page 426 · b10 · lines 721–732 · [[AI Engineer - Attachments/RLbook2020.pdf#page=448|PDF page 448]]

> ````text
> Samuel’s programs played by performing a lookahead search from each current position.
> They used what we now call heuristic search methods to determine how to expand the
> search tree and when to stop searching. The terminal board positions of each search were
> evaluated, or “scored,” by a value function, or “scoring polynomial,” using linear function
> approximation. In this and other respects Samuel’s work seems to have been inspired
> by the suggestions of Shannon (1950). In particular, Samuel’s program was based on
> Shannon’s minimax procedure to ﬁnd the best move from the current position. Working
> backward through the search tree from the scored terminal positions, each position was
> given the score of the position that would result from the best move, assuming that the
> machine would always try to maximize the score, while the opponent would always try to
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 449 · book page 427 · b02 · lines 747–771 · [[AI Engineer - Attachments/RLbook2020.pdf#page=449|PDF page 449]]

> ````text
> minimize it. Samuel called this the “backed-up score” of the position. When the minimax
> procedure reached the search tree’s root—the current position—it yielded the best move
> under the assumption that the opponent would be using the same evaluation criterion,
> shifted to its point of view. Some versions of Samuel’s programs used sophisticated search
> control methods analogous to what are known as “alpha-beta” cuto↵s (e.g., see Pearl,
> 1984).
> Samuel used two main learning methods, the simplest of which he called rote learning.
> It consisted simply of saving a description of each board position encountered during play
> together with its backed-up value determined by the minimax procedure. The result was
> that if a position that had already been encountered were to occur again as a terminal
> position of a search tree, the depth of the search was e↵ectively ampliﬁed because this
> position’s stored value cached the results of one or more searches conducted earlier. One
> initial problem was that the program was not encouraged to move along the most direct
> path to a win. Samuel gave it a “a sense of direction” by decreasing a position’s value
> a small amount each time it was backed up a level (called a ply) during the minimax
> analysis. “If the program is now faced with a choice of board positions whose scores
> di↵er only by the ply number, it will automatically make the most advantageous choice,
> choosing a low-ply alternative if winning and a high-ply alternative if losing” (Samuel,
> 1959, p. 80). Samuel found this discounting-like technique essential to successful learning.
> Rote learning produced slow but continual improvement that was most e↵ective for
> opening and endgame play. His program became a “better-than-average novice” after
> learning from many games against itself, a variety of human opponents, and from book
> games in a supervised learning mode.
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 449 · book page 427 · b03 · lines 775–791 · [[AI Engineer - Attachments/RLbook2020.pdf#page=449|PDF page 449]]

> ````text
> Rote learning and other aspects of Samuel’s work strongly suggest the essential idea
> of temporal-di↵erence learning—that the value of a state should equal the value of
> likely following states. Samuel came closest to this idea in his second learning method,
> his “learning by generalization” procedure for modifying the parameters of the value
> function. Samuel’s method was the same in concept as that used much later by Tesauro
> in TD-Gammon. He played his program many games against another version of itself and
> performed an update after each move. The idea of Samuel’s update is suggested by the
> backup diagram in Figure 16.2. Each open circle represents a position where the program
> moves next, an on-move position, and each solid circle represents a position where the
> opponent moves next. An update was made to the value of each on-move position after a
> move by each side, resulting in a second on-move position. The update was toward the
> minimax value of a search launched from the second on-move position. Thus, the overall
> e↵ect was that of a backing-up over one full move of real events and then a search over
> possible events, as suggested by Figure 16.2. Samuel’s actual algorithm was signiﬁcantly
> more complex than this for computational reasons, but this was the basic idea.
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 449 · book page 427 · b04 · lines 795–802 · [[AI Engineer - Attachments/RLbook2020.pdf#page=449|PDF page 449]]

> ````text
> Samuel did not include explicit rewards. Instead, he ﬁxed the weight of the most
> important feature, the piece advantage feature, which measured the number of pieces
> the program had relative to how many its opponent had, giving higher weight to kings,
> and including reﬁnements so that it was better to trade pieces when winning than when
> losing. Thus, the goal of Samuel’s program was to improve its piece advantage, which in
> checkers is highly correlated with winning.
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · b02 · lines 817–819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> ````text
> actual events
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · b03 · lines 823–825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> ````text
> hypothetical events
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · b04 · lines 829–831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> ````text
> backup
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · b05 · lines 835–837 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> ````text
> Figure 16.2: The backup diagram for Samuel’s checkers player.
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · b06 · lines 841–854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> ````text
> However, Samuel’s learning method may have been missing an essential part of a sound
> temporal-di↵erence algorithm. Temporal-di↵erence learning can be viewed as a way of
> making a value function consistent with itself, and this we can clearly see in Samuel’s
> method. But also needed is a way of tying the value function to the true value of the
> states. We have enforced this via rewards and by discounting or giving a ﬁxed value to
> the terminal state. But Samuel’s method included no rewards and no special treatment of
> the terminal positions of games. As Samuel himself pointed out, his value function could
> have become consistent merely by giving a constant value to all positions. He hoped to
> discourage such solutions by giving his piece-advantage term a large, nonmodiﬁable weight.
> But although this may decrease the likelihood of ﬁnding useless evaluation functions,
> it does not prohibit them. For example, a constant function could still be attained by
> setting the modiﬁable weights so as to cancel the e↵ect of the nonmodiﬁable one.
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · b07 · lines 858–867 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> ````text
> Because Samuel’s learning procedure was not constrained to ﬁnd useful evaluation
> functions, it should have been possible for it to become worse with experience. In fact,
> Samuel reported observing this during extensive self-play training sessions. To get the
> program improving again, Samuel had to intervene and set the weight with the largest
> absolute value back to zero. His interpretation was that this drastic intervention jarred
> the program out of local optima, but another possibility is that it jarred the program out
> of evaluation functions that were consistent but had little to do with winning or losing
> the game.
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · b08 · lines 871–879 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> ````text
> Despite these potential problems, Samuel’s checkers player using the generalization
> learning method approached “better-than-average” play. Fairly good amateur opponents
> characterized it as “tricky but beatable” (Samuel, 1959). In contrast to the rote-learning
> version, this version was able to develop a good middle game but remained weak in
> opening and endgame play. This program also included an ability to search through sets of
> features to ﬁnd those that were most useful in forming the value function. A later version
> (Samuel, 1967) included reﬁnements in its search procedure, such as alpha-beta pruning,
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 450 · book page 428 · visual evidence · lines 883–883 · [[AI Engineer - Attachments/RLbook2020.pdf#page=450|PDF page 450]]

> Page inventory records 0 embedded image placements and 76 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=450|View original page]]

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 451 · book page 429 · b02 · lines 894–901 · [[AI Engineer - Attachments/RLbook2020.pdf#page=451|PDF page 451]]

> ````text
> extensive use of a supervised learning mode called “book learning,” and hierarchical
> lookup tables called signature tables (Griﬃth, 1966) to represent the value function
> instead of linear function approximation. This version learned to play much better than
> the 1959 program, though still not at a master level. Samuel’s checkers-playing program
> was widely recognized as a signiﬁcant achievement in artiﬁcial intelligence and machine
> learning.
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 451 · book page 429 · b03 · lines 905–908 · [[AI Engineer - Attachments/RLbook2020.pdf#page=451|PDF page 451]]

> ````text
> 16.3
> Watson’s Daily-Double Wagering
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 451 · book page 429 · b04 · lines 912–927 · [[AI Engineer - Attachments/RLbook2020.pdf#page=451|PDF page 451]]

> ````text
> IBM Watson1 is the system developed by a team of IBM researchers to play the popular
> TV quiz show Jeopardy!.2 It gained fame in 2011 by winning ﬁrst prize in an exhibition
> match against human champions. Although the main technical achievement demonstrated
> by Watson was its ability to quickly and accurately answer natural language questions
> over broad areas of general knowledge, its winning Jeopardy! performance also relied on
> sophisticated decision-making strategies for critical parts of the game. Tesauro, Gondek,
> Lechner, Fan, and Prager (2012, 2013) adapted Tesauro’s TD-Gammon system described
> above to create the strategy used by Watson in “Daily-Double” (DD) wagering in its
> celebrated winning performance against human champions. These authors report that the
> e↵ectiveness of this wagering strategy went well beyond what human players are able to
> do in live game play, and that it, along with other advanced strategies, was an important
> contributor to Watson’s impressive winning performance. Here we focus only on DD
> wagering because it is the component of Watson that owes the most to reinforcement
> learning.
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 451 · book page 429 · b05 · lines 931–937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=451|PDF page 451]]

> ````text
> Jeopardy! is played by three contestants who face a board showing 30 squares, each of
> which hides a clue and has a dollar value. The squares are arranged in six columns, each
> corresponding to a di↵erent category. A contestant selects a square, the host reads the
> square’s clue, and each contestant may choose to respond to the clue by sounding a buzzer
> (“buzzing in”). The ﬁrst contestant to buzz in gets to try responding to the clue. If this
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 451 · book page 429 · b06 · lines 941–955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=451|PDF page 451]]

> ````text
> contestant’s response is correct, their score increases by the dollar value of the square; if
> their response is not correct, or if they do not respond within ﬁve seconds, their score
> decreases by that amount, and the other contestants get a chance to buzz in to respond
> to the same clue. One or two squares (depending on the game’s current round) are
> special DD squares. A contestant who selects one of these gets an exclusive opportunity
> to respond to the square’s clue and has to decide—before the clue is revealed—on how
> much to wager, or bet. The bet has to be greater than ﬁve dollars but not greater than
> the contestant’s current score. If the contestant responds correctly to the DD clue, their
> score increases by the bet amount; otherwise it decreases by the bet amount. At the end
> of each game is a “Final Jeopardy” (FJ) round in which each contestant writes down
> a sealed bet and then writes an answer after the clue is read. The contestant with the
> highest score after three rounds of play (where a round consists of revealing all 30 clues)
> is the winner. The game has many other details, but these are enough to appreciate
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b02 · lines 977–980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> the importance of DD wagering. Winning or losing often depends on a contestant’s DD
> wagering strategy.
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b03 · lines 984–992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> Whenever Watson selected a DD square, it chose its bet by comparing action values,
> ˆq(s, bet), that estimated the probability of a win from the current game state, s, for
> each round-dollar legal bet. Except for some risk-abatement measures described below,
> Watson selected the bet with the maximum action value. Action values were computed
> whenever a betting decision was needed by using two types of estimates that were learned
> before any live game play took place. The ﬁrst were estimated values of the afterstates
> (Section 6.8) that would result from selecting each legal bet. These estimates were obtained
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b04 · lines 996–1001 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> from a state-value function, ˆv(·,w), deﬁned by parameters w, that gave estimates of the
> probability of a win for Watson from any game state. The second estimates used to
> compute action values gave the “in-category DD conﬁdence,” pDD, which estimated the
> likelihood that Watson would respond correctly to the as-yet unrevealed DD clue.
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b05 · lines 1005–1014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> Tesauro et al. used the reinforcement learning approach of TD-Gammon described above
> to learn ˆv(·,w): a straightforward combination of nonlinear TD(λ) using a multilayer
> ANN with weights w trained by backpropagating TD errors during many simulated
> games. States were represented to the network by feature vectors speciﬁcally designed
> for Jeopardy!. Features included the current scores of the three players, how many DDs
> remained, the total dollar value of the remaining clues, and other information related to
> the amount of play left in the game. Unlike TD-Gammon, which learned by self-play,
> Watson’s ˆv was learned over millions of simulated games against carefully-crafted models
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b06 · lines 1018–1023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> of human players. In-category conﬁdence estimates were conditioned on the number of
> right responses r and wrong responses w that Watson gave in previously-played clues in
> the current category. The dependencies on (r, w) were estimated from Watson’s actual
> accuracies over many thousands of historical categories.
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b07 · lines 1027–1030 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> With the previously learned value function ˆv and in-category DD conﬁdence pDD,
> Watson computed ˆq(s, bet) for each legal round-dollar bet as follows:
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b08 · lines 1034–1037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> ˆq(s, bet) = pDD ⇥ˆv(SW + bet,. . .) + (1 −pDD) ⇥ˆv(SW −bet,. . .),
> (16.2)
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b09 · lines 1041–1048 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> where SW is Watson’s current score, and ˆv gives the estimated value for the game state
> after Watson’s response to the DD clue, which is either correct or incorrect. Computing
> an action value this way corresponds to the insight from Exercise 3.19 that an action
> value is the expected next state value given the action (except that here it is the expected
> next afterstate value because the full next state of the entire game depends on the next
> square selection).
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 452 · book page 430 · b10 · lines 1052–1063 · [[AI Engineer - Attachments/RLbook2020.pdf#page=452|PDF page 452]]

> ````text
> Tesauro et al. found that selecting bets by maximizing action values incurred “a
> frightening amount of risk,” meaning that if Watson’s response to the clue happened to
> be wrong, the loss could be disastrous for its chances of winning. To decrease the downside
> risk of a wrong answer, Tesauro et al. adjusted (16.2) by subtracting a small fraction of
> the standard deviation over Watson’s correct/incorrect afterstate evaluations. They
> further reduced risk by prohibiting bets that would cause the wrong-answer afterstate
> value to decrease below a certain limit. These measures slightly reduced Watson’s
> expectation of winning, but they signiﬁcantly reduced downside risk, not only in terms of
> average risk per DD bet, but even more so in extreme-risk scenarios where a risk-neutral
> Watson would bet most or all of its bankroll.
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 453 · book page 431 · b02 · lines 1078–1089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=453|PDF page 453]]

> ````text
> Why was the TD-Gammon method of self-play not used to learn the critical value
> function ˆv? Learning from self-play in Jeopardy! would not have worked very well
> because Watson was so di↵erent from any human contestant. Self-play would have led to
> exploration of state space regions that are not typical for play against human opponents,
> particularly human champions. In addition, unlike backgammon, Jeopardy! is a game
> of imperfect information because contestants do not have access to all the information
> inﬂuencing their opponents’ play. In particular, Jeopardy! contestants do not know how
> much conﬁdence their opponents have for responding to clues in the various categories.
> Self-play would have been something like playing poker with someone who is holding the
> same cards that you hold.
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 453 · book page 431 · b03 · lines 1093–1110 · [[AI Engineer - Attachments/RLbook2020.pdf#page=453|PDF page 453]]

> ````text
> As a result of these complications, much of the e↵ort in developing Watson’s DD-
> wagering strategy was devoted to creating good models of human opponents. The models
> did not address the natural language aspect of the game, but were instead stochastic
> process models of events that can occur during play. Statistics were extracted from an
> extensive fan-created archive of game information from the beginning of the show to the
> present day. The archive includes information such as the ordering of the clues, right and
> wrong contestant answers, DD locations, and DD and FJ bets for nearly 300,000 clues.
> Three models were constructed: an Average Contestant model (based on all the data), a
> Champion model (based on statistics from games with the 100 best players), and a Grand
> Champion model (based on statistics from games with the 10 best players). In addition
> to serving as opponents during learning, the models were used to assess the beneﬁts
> produced by the learned DD-wagering strategy. Watson’s win rate in simulation when it
> used a baseline heuristic DD-wagering strategy was 61%; when it used the learned values
> and a default conﬁdence value, its win rate increased to 64%; and with live in-category
> conﬁdence, it was 67%. Tesauro et al. regarded this as a signiﬁcant improvement, given
> that the DD wagering was needed only about 1.5 to 2 times in each game.
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 453 · book page 431 · b04 · lines 1114–1127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=453|PDF page 453]]

> ````text
> Because Watson had only a few seconds to bet, as well as to select squares and decide
> whether or not to buzz in, the computation time needed to make these decisions was
> a critical factor. The ANN implementation of ˆv allowed DD bets to be made quickly
> enough to meet the time constraints of live play. However, once games could be simulated
> fast enough through improvements in the simulation software, near the end of a game
> it was feasible to estimate the value of bets by averaging over many Monte-Carlo trials
> in which the consequence of each bet was determined by simulating play to the game’s
> end. Selecting endgame DD bets in live play based on Monte-Carlo trials instead of the
> ANN signiﬁcantly improved Watson’s performance because errors in value estimates
> in endgames could seriously a↵ect its chances of winning. Making all the decisions via
> Monte-Carlo trials might have led to better wagering decisions, but this was simply
> impossible given the complexity of the game and the time constraints of live play.
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 453 · book page 431 · b05 · lines 1131–1136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=453|PDF page 453]]

> ````text
> Although its ability to quickly and accurately answer natural language questions
> stands out as Watson’s major achievement, all of its sophisticated decision strategies
> contributed to its impressive defeat of human champions. According to Tesauro et al.
> (2012):
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 453 · book page 431 · b06 · lines 1140–1143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=453|PDF page 453]]

> ````text
> ... it is plainly evident that our strategy algorithms achieve a level of quanti-
> tative precision and real-time performance that exceeds human capabilities.
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 454 · book page 432 · b02 · lines 1158–1162 · [[AI Engineer - Attachments/RLbook2020.pdf#page=454|PDF page 454]]

> ````text
> This is particularly true in the cases of DD wagering and endgame buzzing,
> where humans simply cannot come close to matching the precise equity and
> conﬁdence estimates and complex decision calculations performed by Watson.
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 454 · book page 432 · b03 · lines 1166–1169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=454|PDF page 454]]

> ````text
> 16.4
> Optimizing Memory Control
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 454 · book page 432 · b04 · lines 1173–1183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=454|PDF page 454]]

> ````text
> Most computers use dynamic random access memory (DRAM) as their main memory
> because of its low cost and high capacity. The job of a DRAM memory controller is to
> eﬃciently use the interface between the processor chip and an o↵-chip DRAM system
> to provide the high-bandwidth and low-latency data transfer necessary for high-speed
> program execution.
> A memory controller needs to deal with dynamically changing
> patterns of read/write requests while adhering to a large number of timing and resource
> constraints required by the hardware. This is a formidable scheduling problem, especially
> with modern processors with multiple cores sharing the same DRAM.
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 454 · book page 432 · b05 · lines 1187–1197 · [[AI Engineer - Attachments/RLbook2020.pdf#page=454|PDF page 454]]

> ````text
> ˙Ipek, Mutlu, Mart´ınez, and Caruana (2008) (also Mart´ınez and ˙Ipek, 2009) designed
> a reinforcement learning memory controller and demonstrated that it can signiﬁcantly
> improve the speed of program execution over what was possible with conventional
> controllers at the time of their research. They were motivated by limitations of existing
> state-of-the-art controllers that used policies that did not take advantage of past scheduling
> experience and did not account for long-term consequences of scheduling decisions. ˙Ipek
> et al.’s project was carried out by means of simulation, but they designed the controller
> at the detailed level of the hardware needed to implement it—including the learning
> algorithm—directly on a processor chip.
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 454 · book page 432 · b06 · lines 1201–1208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=454|PDF page 454]]

> ````text
> Accessing DRAM involves a number of steps that have to be done according to strict
> time constraints. DRAM systems consist of multiple DRAM chips, each containing
> multiple rectangular arrays of storage cells arranged in rows and columns. Each cell
> stores a bit as the charge on a capacitor. Because the charge decreases over time, each
> DRAM cell needs to be recharged—refreshed—every few milliseconds to prevent memory
> content from being lost. This need to refresh the cells is why DRAM is called “dynamic.”
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 454 · book page 432 · b07 · lines 1212–1224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=454|PDF page 454]]

> ````text
> Each cell array has a row bu↵er that holds a row of bits that can be transferred into
> or out of one of the array’s rows. An activate command “opens a row,” which means
> moving the contents of the row whose address is indicated by the command into the
> row bu↵er. With a row open, the controller can issue read and write commands to the
> cell array. Each read command transfers a word (a short sequence of consecutive bits)
> in the row bu↵er to the external data bus, and each write command transfers a word
> in the external data bus to the row bu↵er. Before a di↵erent row can be opened, a
> precharge command must be issued which transfers the (possibly updated) data in the
> row bu↵er back into the addressed row of the cell array. After this, another activate
> command can open a new row to be accessed. Read and write commands are column
> commands because they sequentially transfer bits into or out of columns of the row bu↵er;
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 454 · book page 432 · b08 · lines 1228–1232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=454|PDF page 454]]

> ````text
> multiple bits can be transferred without re-opening the row. Read and write commands
> to the currently-open row can be carried out more quickly than accessing a di↵erent row,
> which would involve additional row commands: precharge and activate; this is sometimes
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 455 · book page 433 · b02 · lines 1247–1252 · [[AI Engineer - Attachments/RLbook2020.pdf#page=455|PDF page 455]]

> ````text
> referred to as “row locality.” A memory controller maintains a memory transaction queue
> that stores memory-access requests from the processors sharing the memory system. The
> controller has to process requests by issuing commands to the memory system while
> adhering to a large number of timing constraints.
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 455 · book page 433 · b03 · lines 1256–1272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=455|PDF page 455]]

> ````text
> A controller’s policy for scheduling access requests can have a large e↵ect on the
> performance of the memory system, such as the average latency with which requests
> can be satisﬁed and the throughput the system is capable of achieving. The simplest
> scheduling strategy handles access requests in the order in which they arrive by issuing
> all the commands required by the request before beginning to service the next one. But if
> the system is not ready for one of these commands, or executing a command would result
> in resources being underutilized (e.g., due to timing constraints arising from servicing
> that one command), it makes sense to begin servicing a newer request before ﬁnishing
> the older one. Policies can gain eﬃciency by reordering requests, for example, by giving
> priority to read requests over write requests, or by giving priority to read/write commands
> to already open rows. The policy called First-Ready, First-Come-First-Serve (FR-FCFS),
> gives priority to column commands (read and write) over row commands (activate and
> precharge), and in case of a tie gives priority to the oldest command. FR-FCFS was
> shown to outperform other scheduling policies in terms of average memory-access latency
> under conditions commonly encountered (Rixner, 2004).
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 455 · book page 433 · b04 · lines 1276–1282 · [[AI Engineer - Attachments/RLbook2020.pdf#page=455|PDF page 455]]

> ````text
> Figure 16.3 is a high-level view of ˙Ipek et al.’s reinforcement learning memory controller.
> They modeled the DRAM access process as an MDP whose states are the contents of the
> transaction queue and whose actions are commands to the DRAM system: precharge,
> activate, read, write, and NoOp. The reward signal is 1 whenever the action is read or
> write, and otherwise it is 0. State transitions were considered to be stochastic because
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 455 · book page 433 · b05 · lines 1286–1290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=455|PDF page 455]]

> ````text
> the next state of the system not only depends on the scheduler’s command, but also on
> aspects of the system’s behavior that the scheduler cannot control, such as the workloads
> of the processor cores accessing the DRAM system.
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 455 · book page 433 · b06 · lines 1294–1300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=455|PDF page 455]]

> ````text
> Figure 16.3: High-level view of the reinforcement learning DRAM controller. The scheduler is
> the reinforcement learning agent. Its environment is represented by features of the transaction
> queue, and its actions are commands to the DRAM system. ©2009 IEEE. Reprinted, with
> permission, from J. F. Mart´ınez and E. ˙Ipek, Dynamic multicore resource management: A
> machine learning approach, Micro, IEEE, 29(5), p. 12.
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 455 · book page 433 · visual evidence · lines 1304–1304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=455|PDF page 455]]

> Page inventory records 1 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=455|View original page]]

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 456 · book page 434 · b02 · lines 1315–1323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=456|PDF page 456]]

> ````text
> Critical to this MDP are constraints on the actions available in each state. Recall from
> Chapter 3 that the set of available actions can depend on the state: At 2 A(St), where
> At is the action at time step t and A(St) is the set of actions available in state St. In
> this application, the integrity of the DRAM system was assured by not allowing actions
> that would violate timing or resource constraints. Although ˙Ipek et al. did not make it
> explicit, they e↵ectively accomplished this by pre-deﬁning the sets A(St) for all possible
> states St.
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 456 · book page 434 · b03 · lines 1327–1336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=456|PDF page 456]]

> ````text
> These constraints explain why the MDP has a NoOp action and why the reward signal
> is 0 except when a read or write command is issued. NoOp is issued when it is the sole
> legal action in a state. To maximize utilization of the memory system, the controller’s
> task is to drive the system to states in which either a read or a write action can be
> selected: only these actions result in sending data over the external data bus, so it is only
> these that contribute to the throughput of the system. Although precharge and activate
> produce no immediate reward, the agent needs to select these actions to make it possible
> to later select the rewarded read and write actions.
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 456 · book page 434 · b04 · lines 1340–1345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=456|PDF page 456]]

> ````text
> The scheduling agent used Sarsa (Section 6.4) to learn an action-value function. States
> were represented by six integer-valued features. To approximate the action-value function,
> the algorithm used linear function approximation implemented by tile coding with hashing
> (Section 9.5.4). The tile coding had 32 tilings, each storing 256 action values as 16-bit
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 456 · book page 434 · b05 · lines 1349–1351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=456|PDF page 456]]

> ````text
> ﬁxed point numbers. Exploration was "-greedy with " = 0.05.
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 456 · book page 434 · b06 · lines 1355–1367 · [[AI Engineer - Attachments/RLbook2020.pdf#page=456|PDF page 456]]

> ````text
> State features included the number of read requests in the transaction queue, the
> number of write requests in the transaction queue, the number of write requests in the
> transaction queue waiting for their row to be opened, and the number of read requests in
> the transaction queue waiting for their row to be opened that are the oldest issued by
> their requesting processors. (The other features depended on how the DRAM interacts
> with cache memory, details we omit here.) The selection of the state features was based
> on ˙Ipek et al.’s understanding of factors that impact DRAM performance. For example,
> balancing the rate of servicing reads and writes based on how many of each are in the
> transaction queue can help avoid stalling the DRAM system’s interaction with cache
> memory. The authors in fact generated a relatively long list of potential features, and
> then pared them down to a handful using simulations guided by stepwise feature selection.
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 456 · book page 434 · b07 · lines 1371–1381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=456|PDF page 456]]

> ````text
> An interesting aspect of this formulation of the scheduling problem as an MDP is
> that the features input to the tile coding for deﬁning the action-value function were
> di↵erent from the features used to specify the action-constraint sets A(St). Whereas the
> tile coding input was derived from the contents of the transaction queue, the constraint
> sets depended on a host of other features related to timing and resource constraints that
> had to be satisﬁed by the hardware implementation of the entire system. In this way, the
> action constraints ensured that the learning algorithm’s exploration could not endanger
> the integrity of the physical system, while learning was e↵ectively limited to a “safe”
> region of the much larger state space of the hardware implementation.
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 456 · book page 434 · b08 · lines 1385–1390 · [[AI Engineer - Attachments/RLbook2020.pdf#page=456|PDF page 456]]

> ````text
> Because an objective of this work was that the learning controller could be implemented
> on a chip so that learning could occur online while a computer is running, hardware
> implementation details were important considerations. The design included two ﬁve-stage
> pipelines to calculate and compare two action values at every processor clock cycle, and
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 457 · book page 435 · b02 · lines 1405–1415 · [[AI Engineer - Attachments/RLbook2020.pdf#page=457|PDF page 457]]

> ````text
> to update the appropriate action value. This included accessing the tile coding which
> was stored on-chip in static RAM. For the conﬁguration ˙Ipek et al. simulated, which was
> a 4GHz 4-core chip typical of high-end workstations at the time of their research, there
> were 10 processor cycles for every DRAM cycle. Considering the cycles needed to ﬁll
> the pipes, up to 12 actions could be evaluated in each DRAM cycle. ˙Ipek et al. found
> that the number of legal commands for any state was rarely greater than this, and that
> performance loss was negligible if enough time was not always available to consider all
> legal commands. These and other clever design details made it feasible to implement the
> complete controller and learning algorithm on a multi-processor chip.
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 457 · book page 435 · b03 · lines 1419–1435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=457|PDF page 457]]

> ````text
> ˙Ipek et al. evaluated their learning controller in simulation by comparing it with three
> other controllers: (1) the FR-FCFS controller mentioned above that produces the best
> on-average performance, (2) a conventional controller that processes each request in
> order, and (3) an unrealizable ideal controller, called the Optimistic controller, able
> to sustain 100% DRAM throughput if given enough demand by ignoring all timing
> and resource constraints, but otherwise modeling DRAM latency (as row bu↵er hits)
> and bandwidth. They simulated nine memory-intensive parallel workloads consisting of
> scientiﬁc and data-mining applications. Figure 16.4 shows the performance (the inverse
> of execution time normalized to the performance of FR-FCFS) of each controller for
> the nine applications, together with the geometric mean of their performances over the
> applications. The learning controller, labeled RL in the ﬁgure, improved over that of
> FR-FCFS by from 7% to 33% over the nine applications, with an average improvement of
> 19%. Of course, no realizable controller can match the performance of Optimistic, which
> ignores all timing and resource constraints, but the learning controller’s performance
> closed the gap with Optimistic’s upper bound by an impressive 27%.
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 457 · book page 435 · b04 · lines 1439–1443 · [[AI Engineer - Attachments/RLbook2020.pdf#page=457|PDF page 457]]

> ````text
> Because the rationale for on-chip implementation of the learning algorithm was to
> allow the scheduling policy to adapt online to changing workloads, ˙Ipek et al. analyzed
> the impact of online learning compared to a previously-learned ﬁxed policy. They trained
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 457 · book page 435 · b05 · lines 1447–1456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=457|PDF page 457]]

> ````text
> Figure 16.4: Performances of four controllers over a suite of 9 simulated benchmark applications.
> The controllers are: the simplest ‘in-order’ controller, FR-FCFS, the learning controller RL,
> and the unrealizable Optimistic controller which ignores all timing and resource constraints to
> provide a performance upper bound. Performance, normalized to that of FR-FCFS, is the inverse
> of execution time. At far right is the geometric mean of performances over the 9 benchmark
> applications for each controller. Controller RL comes closest to the ideal performance. ©2009
> IEEE. Reprinted, with permission, from J. F. Mart´ınez and E. ˙Ipek, Dynamic multicore resource
> management: A machine learning approach, Micro, IEEE, 29(5), p. 13.
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 457 · book page 435 · visual evidence · lines 1460–1460 · [[AI Engineer - Attachments/RLbook2020.pdf#page=457|PDF page 457]]

> Page inventory records 1 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=457|View original page]]

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 458 · book page 436 · b02 · lines 1471–1477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=458|PDF page 458]]

> ````text
> their controller with data from all nine benchmark applications and then held the resulting
> action values ﬁxed throughout the simulated execution of the applications. They found
> that the average performance of the controller that learned online was 8% better than
> that of the controller using the ﬁxed policy, leading them to conclude that online learning
> is an important feature of their approach.
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 458 · book page 436 · b03 · lines 1481–1495 · [[AI Engineer - Attachments/RLbook2020.pdf#page=458|PDF page 458]]

> ````text
> This learning memory controller was never committed to physical hardware because of
> the large cost of fabrication. Nevertheless, ˙Ipek et al. could convincingly argue on the basis
> of their simulation results that a memory controller that learns online via reinforcement
> learning has the potential to improve performance to levels that would otherwise require
> more complex and more expensive memory systems, while removing from human designers
> some of the burden required to manually design eﬃcient scheduling policies. Mukundan
> and Mart´ınez (2012) took this project forward by investigating learning controllers with
> additional actions, other performance criteria, and more complex reward functions derived
> using genetic algorithms. They considered additional performance criteria related to
> energy eﬃciency. The results of these studies surpassed the earlier results described
> above and signiﬁcantly surpassed the 2012 state-of-the-art for all of the performance
> criteria they considered. The approach is especially promising for developing sophisticated
> power-aware DRAM interfaces.
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 458 · book page 436 · b04 · lines 1499–1502 · [[AI Engineer - Attachments/RLbook2020.pdf#page=458|PDF page 458]]

> ````text
> 16.5
> Human-level Video Game Play
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 458 · book page 436 · b05 · lines 1506–1516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=458|PDF page 458]]

> ````text
> One of the greatest challenges in applying reinforcement learning to real-world problems
> is deciding how to represent and store value functions and/or policies. Unless the state
> set is ﬁnite and small enough to allow exhaustive representation by a lookup table—as in
> many of our illustrative examples—one must use a parameterized function approximation
> scheme. Whether linear or nonlinear, function approximation relies on features that
> have to be readily accessible to the learning system and able to convey the information
> necessary for skilled performance. Most successful applications of reinforcement learning
> owe much to sets of features carefully handcrafted based on human knowledge and
> intuition about the speciﬁc problem to be tackled.
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 458 · book page 436 · b06 · lines 1520–1535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=458|PDF page 458]]

> ````text
> A team of researchers at Google DeepMind developed an impressive demonstration that
> a deep multi-layer ANN can automate the feature design process (Mnih et al., 2013, 2015).
> Multi-layer ANNs have been used for function approximation in reinforcement learning
> ever since the 1986 popularization of the backpropagation algorithm as a method for
> learning internal representations (Rumelhart, Hinton, and Williams, 1986; see Section 9.7).
> Striking results have been obtained by coupling reinforcement learning with backpropa-
> gation. The results obtained by Tesauro and colleagues with TD-Gammon and Watson
> discussed above are notable examples. These and other applications beneﬁted from the
> ability of multi-layer ANNs to learn task-relevant features. However, in all the examples
> of which we are aware, the most impressive demonstrations required the network’s input
> to be represented in terms of specialized features handcrafted for the given problem.
> This is vividly apparent in the TD-Gammon results. TD-Gammon 0.0, whose network
> input was essentially a “raw” representation of the backgammon board, meaning that it
> involved very little knowledge of backgammon, learned to play approximately as well as
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 459 · book page 437 · b02 · lines 1550–1554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=459|PDF page 459]]

> ````text
> the best previous backgammon computer programs. Adding specialized backgammon
> features produced TD-Gammon 1.0 which was substantially better than all previous
> backgammon programs and competed well against human experts.
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 459 · book page 437 · b03 · lines 1558–1565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=459|PDF page 459]]

> ````text
> Mnih et al. developed a reinforcement learning agent called deep Q-network (DQN)
> that combined Q-learning with a deep convolutional ANN, a many-layered, or deep,
> ANN specialized for processing spatial arrays of data such as images. We describe deep
> convolutional ANNs in Section 9.7. By the time of Mnih et al.’s work with DQN, deep
> ANNs, including deep convolutional ANNs, had produced impressive results in many
> applications, but they had not been widely used in reinforcement learning.
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 459 · book page 437 · b04 · lines 1569–1585 · [[AI Engineer - Attachments/RLbook2020.pdf#page=459|PDF page 459]]

> ````text
> Mnih et al. used DQN to show how a reinforcement learning agent can achieve a high
> level of performance on any of a collection of di↵erent problems without having to use
> di↵erent problem-speciﬁc feature sets. To demonstrate this, they let DQN learn to play
> 49 di↵erent Atari 2600 video games by interacting with a game emulator. DQN learned a
> di↵erent policy for each of the 49 games (because the weights of its ANN were reset to
> random values before learning on each game), but it used the same raw input, network
> architecture, and parameter values (e.g., step size, discount rate, exploration parameters,
> and many more speciﬁc to the implementation) for all the games. DQN achieved levels
> of play at or beyond human level on a large fraction of these games. Although the games
> were alike in being played by watching streams of video images, they varied widely in other
> respects. Their actions had di↵erent e↵ects, they had di↵erent state-transition dynamics,
> and they needed di↵erent policies for learning high scores. The deep convolutional ANN
> learned to transform the raw input common to all the games into features specialized for
> representing the action values required for playing at the high level DQN achieved for
> most of the games.
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 459 · book page 437 · b05 · lines 1589–1600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=459|PDF page 459]]

> ````text
> The Atari 2600 is a home video game console that was sold in various versions by Atari
> Inc. from 1977 to 1992. It introduced or popularized many arcade video games that are
> now considered classics, such as Pong, Breakout, Space Invaders, and Asteroids. Although
> much simpler than modern video games, Atari 2600 games are still entertaining and
> challenging for human players, and they have been attractive as testbeds for developing
> and evaluating reinforcement learning methods (Diuk, Cohen, Littman, 2008; Naddaf,
> 2010; Cobo, Zang, Isbell, and Thomaz, 2011; Bellemare, Veness, and Bowling, 2013).
> Bellemare, Naddaf, Veness, and Bowling (2012) developed the publicly available Arcade
> Learning Environment (ALE) to encourage and simplify using Atari 2600 games to study
> learning and planning algorithms.
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 459 · book page 437 · b06 · lines 1604–1616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=459|PDF page 459]]

> ````text
> These previous studies and the availability of ALE made the Atari 2600 game collection
> a good choice for Mnih et al.’s demonstration, which was also inﬂuenced by the impressive
> human-level performance that TD-Gammon was able to achieve in backgammon. DQN
> is similar to TD-Gammon in using a multi-layer ANN as the function approximation
> method for a semi-gradient form of a TD algorithm, with the gradients computed by
> the backpropagation algorithm. However, instead of using TD(λ) as TD-Gammon did,
> DQN used the semi-gradient form of Q-learning. TD-Gammon estimated the values of
> afterstates, which were easily obtained from the rules for making backgammon moves.
> To use the same algorithm for the Atari games would have required generating the next
> states for each possible action (which would not have been afterstates in that case).
> This could have been done by using the game emulator to run single-step simulations
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 460 · book page 438 · b02 · lines 1631–1640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=460|PDF page 460]]

> ````text
> for all the possible actions (which ALE makes possible). Or a model of each game’s
> state-transition function could have been learned and used to predict next states (Oh,
> Guo, Lee, Lewis, and Singh, 2015). While these methods might have produced results
> comparable to DQN’s, they would have been more complicated to implement and would
> have signiﬁcantly increased the time needed for learning. Another motivation for using
> Q-learning was that DQN used the experience replay method, described below, which
> requires an o↵-policy algorithm. Being model-free and o↵-policy made Q-learning a
> natural choice.
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 460 · book page 438 · b03 · lines 1644–1666 · [[AI Engineer - Attachments/RLbook2020.pdf#page=460|PDF page 460]]

> ````text
> Before describing the details of DQN and how the experiments were conducted, we look
> at the skill levels DQN was able to achieve. Mnih et al. compared the scores of DQN with
> the scores of the best performing learning system in the literature at the time, the scores
> of a professional human games tester, and the scores of an agent that selected actions at
> random. The best system from the literature used linear function approximation with
> features designed using some knowledge about Atari 2600 games (Bellemare, Naddaf,
> Veness, and Bowling, 2013). DQN learned on each game by interacting with the game
> emulator for 50 million frames, which corresponds to about 38 days of experience with
> the game. At the start of learning on each game, the weights of DQN’s network were reset
> to random values. To evaluate DQN’s skill level after learning, its score was averaged
> over 30 sessions on each game, each lasting up to 5 minutes and beginning with a random
> initial game state. The professional human tester played using the same emulator (with
> the sound turned o↵to remove any possible advantage over DQN which did not process
> audio). After 2 hours of practice, the human played about 20 episodes of each game for up
> to 5 minutes each and was not allowed to take any break during this time. DQN learned
> to play better than the best previous reinforcement learning systems on all but 6 of the
> games, and played better than the human player on 22 of the games. By considering any
> performance that scored at or above 75% of the human score to be comparable to, or
> better than, human-level play, Mnih et al. concluded that the levels of play DQN learned
> reached or exceeded human level on 29 of the 46 games. See Mnih et al. (2015) for a
> more detailed account of these results.
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 460 · book page 438 · b04 · lines 1670–1676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=460|PDF page 460]]

> ````text
> For an artiﬁcial learning system to achieve these levels of play would be impressive
> enough, but what makes these results remarkable—and what many at the time considered
> to be breakthrough results for artiﬁcial intelligence—is that the very same learning system
> achieved these levels of play on widely varying games without relying on any game-speciﬁc
> modiﬁcations.
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 460 · book page 438 · b05 · lines 1680–1687 · [[AI Engineer - Attachments/RLbook2020.pdf#page=460|PDF page 460]]

> ````text
> A human playing any of these 49 Atari games sees 210⇥160 pixel image frames with
> 128 colors at 60Hz. In principle, exactly these images could have formed the raw input to
> DQN, but to reduce memory and processing requirements, Mnih et al. preprocessed each
> frame to produce an 84⇥84 array of luminance values. Because the full states of many
> of the Atari games are not completely observable from the image frames, Mnih et al.
> “stacked” the four most recent frames so that the inputs to the network had dimension
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 460 · book page 438 · b06 · lines 1691–1694 · [[AI Engineer - Attachments/RLbook2020.pdf#page=460|PDF page 460]]

> ````text
> 84⇥84⇥4. This did not eliminate partial observability for all of the games, but it was
> helpful in making many of them more Markovian.
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 460 · book page 438 · b07 · lines 1698–1702 · [[AI Engineer - Attachments/RLbook2020.pdf#page=460|PDF page 460]]

> ````text
> An essential point here is that these preprocessing steps were exactly the same for all 46
> games. No game-speciﬁc prior knowledge was involved beyond the general understanding
> that it should still be possible to learn good policies with this reduced dimension and
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b02 · lines 1717–1722 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> that stacking adjacent frames should help with the partial observability of some of the
> games. Because no game-speciﬁc prior knowledge beyond this minimal amount was used
> in preprocessing the image frames, we can think of the 84⇥84⇥4 input vectors as being
> “raw” input to DQN.
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b03 · lines 1726–1737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> The basic architecture of DQN is similar to the deep convolutional ANN illustrated in
> Figure 9.15 (though unlike that network, subsampling in DQN is treated as part of each
> convolutional layer, with feature maps consisting of units having only a selection of the
> possible receptive ﬁelds). DQN has three hidden convolutional layers, followed by one
> fully connected hidden layer, followed by the output layer. The three successive hidden
> convolutional layers of DQN produce 32 20⇥20 feature maps, 64 9⇥9 feature maps,
> and 64 7⇥7 feature maps. The activation function of the units of each feature map is a
> rectiﬁer nonlinearity (max(0, x)). The 3,136 (64⇥7⇥7) units in this third convolutional
> layer all connect to each of 512 units in the fully connected hidden layer, which then each
> connect to all 18 units in the output layer, one for each possible action in an Atari game.
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b04 · lines 1741–1750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> The activation levels of DQN’s output units were the estimated optimal action values
> of the corresponding state–action pairs, for the state represented by the network’s input.
> The assignment of output units to a game’s actions varied from game to game, and
> because the number of valid actions varied between 4 and 18 for the games, not all output
> units had functional roles in all of the games. It helps to think of the network as if it
> were 18 separate networks, one for estimating the optimal action value of each possible
> action. In reality, these networks shared their initial layers, but the output units learned
> to use the features extracted by these layers in di↵erent ways.
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b05 · lines 1754–1764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> DQN’s reward signal indicated how a games’s score changed from one time step to
> the next: +1 whenever it increased, −1 whenever it decreased, and 0 otherwise. This
> standardized the reward signal across the games and made a single step-size parameter
> work well for all the games despite their varying ranges of scores. DQN used an "-greedy
> policy, with " decreasing linearly over the ﬁrst million frames and remaining at a low
> value for the rest of the learning session. The values of the various other parameters,
> such as the learning step size, discount rate, and others speciﬁc to the implementation,
> were selected by performing informal searches to see which values worked best for a small
> selection of the games. These values were then held ﬁxed for all of the games.
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b06 · lines 1768–1774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> After DQN selected an action, the action was executed by the game emulator, which
> returned a reward and the next video frame. The frame was preprocessed and added
> to the four-frame stack that became the next input to the network. Skipping for the
> moment the changes to the basic Q-learning procedure made by Mnih et al., DQN used
> the following semi-gradient form of Q-learning to update the network’s weights:
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b07 · lines 1778–1780 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> wt+1 = wt + ↵
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b08 · lines 1784–1786 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> Rt+1 + γ max
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b09 · lines 1790–1793 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> a
> ˆq(St+1, a, wt) −ˆq(St, At, wt)
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b10 · lines 1797–1799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> rˆq(St, At, wt), (16.3)
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b11 · lines 1803–1805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> h
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b12 · lines 1809–1811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> i
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b13 · lines 1815–1819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> where wt is the vector of the network’s weights, At is the action selected at time step t,
> and St and St+1 are respectively the preprocessed image stacks input to the network at
> time steps t and t + 1.
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 461 · book page 439 · b14 · lines 1823–1828 · [[AI Engineer - Attachments/RLbook2020.pdf#page=461|PDF page 461]]

> ````text
> The gradient in (16.3) was computed by backpropagation. Imagining again that there
> was a separate network for each action, for the update at time step t, backpropagation
> was applied only to the network corresponding to At. Mnih et al. took advantage of
> techniques shown to improve the basic backpropagation algorithm when applied to large
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b02 · lines 1843–1850 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> networks. They used a mini-batch method that updated weights only after accumulating
> gradient information over a small batch of images (here after 32 images). This yielded
> smoother sample gradients compared to the usual procedure that updates weights after
> each action. They also used a gradient-ascent algorithm called RMSProp (Tieleman and
> Hinton, 2012) that accelerates learning by adjusting the step-size parameter for each
> weight based on a running average of the magnitudes of recent gradients for that weight.
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b03 · lines 1854–1867 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> Mnih et al. modiﬁed the basic Q-learning procedure in three ways. First, they used
> a method called experience replay ﬁrst studied by Lin (1992). This method stores the
> agent’s experience at each time step in a replay memory that is accessed to perform the
> weight updates. It worked like this in DQN. After the game emulator executed action
> At in a state represented by the image stack St, and returned reward Rt+1 and image
> stack St+1, it added the tuple (St, At, Rt+1, St+1) to the replay memory. This memory
> accumulated experiences over many plays of the same game. At each time step multiple Q-
> learning updates—a mini-batch—were performed based on experiences sampled uniformly
> at random from the replay memory. Instead of St+1 becoming the new St for the next
> update as it would in the usual form of Q-learning, a new unconnected experience was
> drawn from the replay memory to supply data for the next update. Because Q-learning
> is an o↵-policy algorithm, it does not need to be applied along connected trajectories.
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b04 · lines 1871–1878 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> Q-learning with experience replay provided several advantages over the usual form of
> Q-learning. The ability to use each stored experience for many updates allowed DQN to
> learn more eﬃciently from its experiences. Experience replay reduced the variance of the
> updates because successive updates were not correlated with one another as they would
> be with standard Q-learning. And by removing the dependence of successive experiences
> on the current weights, experience replay eliminated one source of instability.
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b05 · lines 1882–1892 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> Mnih et al. modiﬁed standard Q-learning in a second way to improve its stability. As
> in other methods that bootstrap, the target for a Q-learning update depends on the
> current action-value function estimate. When a parameterized function approximation
> method is used to represent action values, the target is a function of the same parameters
> that are being updated.
> For example, the target in the update given by (16.3) is
> γ maxa ˆq(St+1, a, wt). Its dependence on wt complicates the process compared to the
> simpler supervised-learning situation in which the targets do not depend on the parameters
> being updated. As discussed in Chapter 11 this can lead to oscillations and/or divergence.
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b06 · lines 1896–1904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> To address this problem Mnih et al. used a technique that brought Q-learning closer
> to the simpler supervised-learning case while still allowing it to bootstrap. Whenever
> a certain number, C, of updates had been done to the weights w of the action-value
> network, they inserted the network’s current weights into another network and held
> these duplicate weights ﬁxed for the next C updates of w. The outputs of this duplicate
> network over the next C updates of w were used as the Q-learning targets. Letting ˜q
> denote the output of this duplicate network, then instead of (16.3) the update rule was:
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b07 · lines 1908–1910 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> wt+1 = wt + ↵
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b08 · lines 1914–1916 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> Rt+1 + γ max
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b09 · lines 1920–1923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> a
> ˜q(St+1, a, wt) −ˆq(St, At, wt)
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b10 · lines 1927–1929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> rˆq(St, At, wt).
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b11 · lines 1933–1935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> h
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b12 · lines 1939–1941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> i
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 462 · book page 440 · b13 · lines 1945–1949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=462|PDF page 462]]

> ````text
> A ﬁnal modiﬁcation of standard Q-learning was also found to improve stability. They
> clipped the error term Rt+1 + γ maxa ˜q(St+1, a, wt) −ˆq(St, At, wt) so that it remained in
> the interval [−1, 1].
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 463 · book page 441 · b02 · lines 1964–1976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=463|PDF page 463]]

> ````text
> Mnih et al. conducted a large number of learning runs on 5 of the games to gain
> insight into the e↵ect that various of DQN’s design features had on its performance.
> They ran DQN with the four combinations of experience replay and the duplicate
> target network being included or not included. Although the results varied from game
> to game, each of these features alone signiﬁcantly improved performance, and very
> dramatically improved performance when used together. Mnih et al. also studied the role
> played by the deep convolutional ANN in DQN’s learning ability by comparing the deep
> convolutional version of DQN with a version having a network of just one linear layer, both
> receiving the same stacked preprocessed video frames. Here, the improvement of the deep
> convolutional version over the linear version was particularly striking across all 5 of the test
> games.
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 463 · book page 441 · b03 · lines 1980–2002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=463|PDF page 463]]

> ````text
> Creating artiﬁcial agents that excel over a diverse collection of challenging tasks has
> been an enduring goal of artiﬁcial intelligence. The promise of machine learning as
> a means for achieving this has been frustrated by the need to craft problem-speciﬁc
> representations. DeepMind’s DQN stands as a major step forward by demonstrating
> that a single agent can learn problem-speciﬁc features enabling it to acquire human-
> competitive skills over a range of tasks. This demonstration did not produce one agent
> that simultaneously excelled at all the tasks (because learning occurred separately for
> each task), but it showed that deep learning can reduce, and possibly eliminate, the need
> for problem-speciﬁc design and tuning. As Mnih et al. point out, however, DQN is not
> a complete solution to the problem of task-independent learning. Although the skills
> needed to excel on the Atari games were markedly diverse, all the games were played by
> observing video images, which made a deep convolutional ANN a natural choice for this
> collection of tasks. In addition, DQN’s performance on some of the Atari 2600 games
> fell considerably short of human skill levels on these games. The games most diﬃcult
> for DQN—especially Montezuma’s Revenge on which DQN learned to perform about as
> well as the random player—require deep planning beyond what DQN was designed to
> do. Further, learning control skills through extensive practice, like DQN learned how to
> play the Atari games, is just one of the types of learning humans routinely accomplish.
> Despite these limitations, DQN advanced the state-of-the-art in machine learning by
> impressively demonstrating the promise of combining reinforcement learning with modern
> methods of deep learning.
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 463 · book page 441 · b04 · lines 2006–2009 · [[AI Engineer - Attachments/RLbook2020.pdf#page=463|PDF page 463]]

> ````text
> 16.6
> Mastering the Game of Go
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 463 · book page 441 · b05 · lines 2013–2020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=463|PDF page 463]]

> ````text
> The ancient Chinese game of Go has challenged artiﬁcial intelligence researchers for many
> decades. Methods that achieve human-level skill, or even superhuman-level skill, in other
> games have not been successful in producing strong Go programs. Thanks to a very
> active community of Go programmers and international competitions, the level of Go
> program play has improved signiﬁcantly over the years. Until recently, however, no Go
> program had been able to play anywhere near the level of a human Go master.
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 463 · book page 441 · b06 · lines 2024–2027 · [[AI Engineer - Attachments/RLbook2020.pdf#page=463|PDF page 463]]

> ````text
> A team at DeepMind (Silver et al., 2016) developed the program AlphaGo that broke
> this barrier by combining deep ANNs (Section 9.7), supervised learning, Monte Carlo
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 464 · book page 442 · b02 · lines 2042–2052 · [[AI Engineer - Attachments/RLbook2020.pdf#page=464|PDF page 464]]

> ````text
> tree search (MCTS, Section 8.11), and reinforcement learning. By the time of Silver et
> al.’s 2016 publication, AlphaGo had been shown to be decisively stronger than other Go
> programs, and it had defeated the European Go champion Fan Hui 5 games to 0. These
> were the ﬁrst victories of a Go program over a professional human Go player without
> handicap in full Go games. Shortly thereafter, a similar version of AlphaGo won stunning
> victories over the 18-time world champion Lee Sedol, winning 4 out of a 5 games in
> a challenge match, making worldwide headline news. Artiﬁcial intelligence researchers
> thought that it would be many more years, perhaps decades, before a program reached
> this level of play.
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 464 · book page 442 · b03 · lines 2056–2062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=464|PDF page 464]]

> ````text
> Here we describe AlphaGo and a successor program called AlphaGo Zero (Silver et al.
> 2017a). Where in addition to reinforcement learning, AlphaGo relied on supervised learn-
> ing from a large database of expert human moves, AlphaGo Zero used only reinforcement
> learning and no human data or guidance beyond the basic rules of the game (hence the
> Zero in its name). We ﬁrst describe AlphaGo in some detail in order to highlight the
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 464 · book page 442 · b04 · lines 2066–2069 · [[AI Engineer - Attachments/RLbook2020.pdf#page=464|PDF page 464]]

> ````text
> relative simplicity of AlphaGo Zero, which is both higher-performing and more of a pure
> reinforcement learning program.
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 464 · book page 442 · b05 · lines 2073–2080 · [[AI Engineer - Attachments/RLbook2020.pdf#page=464|PDF page 464]]

> ````text
> In many ways, both AlphaGo and AlphaGo Zero are descendants of Tesauro’s TD-
> Gammon (Section 16.1), itself a descendant of Samuel’s checkers player (Section 16.2).
> All these programs included reinforcement learning over simulated games of self-play.
> AlphaGo and AlphaGo Zero also built upon the progress made by DeepMind on playing
> Atari games with the program DQN (Section 16.5) that used deep convolutional ANNs
> to approximate optimal value functions.
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 464 · book page 442 · b06 · lines 2084–2086 · [[AI Engineer - Attachments/RLbook2020.pdf#page=464|PDF page 464]]

> ````text
> A Go board conﬁguration
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 464 · book page 442 · b07 · lines 2090–2113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=464|PDF page 464]]

> ````text
> Go is a game between two players who alter-
> nately place black and white ‘stones’ on unoccu-
> pied intersections, or ‘points,’ on a board with
> a grid of 19 horizontal and 19 vertical lines to
> produce positions like that shown to the right.
> The game’s goal is to capture an area of the
> board larger than that captured by the oppo-
> nent. Stones are captured according to simple
> rules. A player’s stones are captured if they
> are completely surrounded by the other player’s
> stones, meaning that there is no horizontally
> or vertically adjacent point that is unoccupied.
> For example, the left panel of Figure 16.5 (on
> the next page) shows three white stones with
> an unoccupied adjacent point (labeled X). If
> black were to place a stone on X, then the three
> white stones would be captured and taken o↵
> the board (middle panel). However, if white were to place a stone on point X ﬁrst, then
> the possibility of this capture would be blocked (right panel). Other rules are needed to
> prevent inﬁnite capturing/recapturing loops. The game ends when neither player wishes
> to place another stone. These rules are simple, but they produce a very complex game
> that has had wide appeal for thousands of years.
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 464 · book page 442 · visual evidence · lines 2117–2117 · [[AI Engineer - Attachments/RLbook2020.pdf#page=464|PDF page 464]]

> Page inventory records 0 embedded image placements and 142 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=464|View original page]]

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 465 · book page 443 · b02 · lines 2128–2130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=465|PDF page 465]]

> ````text
> X
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 465 · book page 443 · b03 · lines 2134–2138 · [[AI Engineer - Attachments/RLbook2020.pdf#page=465|PDF page 465]]

> ````text
> Figure 16.5: Go capturing rule. Left: the three white stones are not surrounded because point
> X is unoccupied. Middle: if black places a stone on X, the three white stones are captured and
> removed from the board. Right: if white places a stone on point X ﬁrst, the capture is blocked.
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 465 · book page 443 · b04 · lines 2142–2157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=465|PDF page 465]]

> ````text
> Methods that produce strong play for other games, such as chess, have not worked as
> well for Go. The search space for Go is signiﬁcantly larger than that of chess because
> Go has a larger number of legal moves per position than chess (⇡250 versus ⇡35) and
> Go games tend to involve more moves than chess games (⇡150 versus ⇡80). But the
> size of the search space is not the major factor that makes Go so diﬃcult. Exhaustive
> search is infeasible for both chess and Go, and Go on smaller boards (e.g., 9 ⇥9) has
> proven to be exceedingly diﬃcult as well. Experts agree that the major stumbling block
> to creating stronger-than-amateur Go programs is the diﬃculty of deﬁning an adequate
> position evaluation function. A good evaluation function allows search to be truncated at
> a feasible depth by providing relatively easy-to-compute predictions of what deeper search
> would likely yield. According to M¨uller (2002): “No simple yet reasonable evaluation
> function will ever be found for Go.” A major step forward was the introduction of MCTS
> to Go programs. The strongest programs at the time of AlphaGo’s development all
> included MCTS, but master-level skill remained elusive.
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 465 · book page 443 · b05 · lines 2161–2165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=465|PDF page 465]]

> ````text
> Recall from Section 8.11 that MCTS is a decision-time planning procedure that does
> not attempt to learn and store a global evaluation function. Like a rollout algorithm
> (Section 8.10), it runs many Monte Carlo simulations of entire episodes (here, entire
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 465 · book page 443 · b06 · lines 2169–2190 · [[AI Engineer - Attachments/RLbook2020.pdf#page=465|PDF page 465]]

> ````text
> Go games) to select each action (here, each Go move: where to place a stone or to
> resign). Unlike a simple rollout algorithm, however, MCTS is an iterative procedure that
> incrementally extends a search tree whose root node represents the current environment
> state.
> As illustrated in Figure 8.10, each iteration traverses the tree by simulating
> actions guided by statistics associated with the tree’s edges. In its basic version, when
> a simulation reaches a leaf node of the search tree, MCTS expands the tree by adding
> some, or all, of the leaf node’s children to the tree. From the leaf node, or one of its
> newly added child nodes, a rollout is executed: a simulation that typically proceeds all
> the way to a terminal state, with actions selected by a rollout policy. When the rollout
> completes, the statistics associated with the search tree’s edges that were traversed in
> this iteration are updated by backing up the return produced by the rollout. MCTS
> continues this process, starting each time at the search tree’s root at the current state, for
> as many iterations as possible given the time constraints. Then, ﬁnally, an action from
> the root node (which still represents the current environment state) is selected according
> to statistics accumulated in the root node’s outgoing edges. This is the action the agent
> takes. After the environment transitions to its next state, MCTS is executed again with
> the root node set to represent the new current state. The search tree at the start of this
> next execution might be just this new root node, or it might include descendants of this
> node left over from MCTS’s previous execution. The remainder of the tree is discarded.
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 465 · book page 443 · visual evidence · lines 2194–2194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=465|PDF page 465]]

> Page inventory records 0 embedded image placements and 100 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=465|View original page]]

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 466 · book page 444 · b03 · lines 2212–2219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=466|PDF page 466]]

> ````text
> The main innovation that made AlphaGo such a strong player is that it selected moves by
> a novel version of MCTS that was guided by both a policy and a value function learned
> by reinforcement learning with function approximation provided by deep convolutional
> ANNs. Another key feature is that instead of reinforcement learning starting from random
> network weights, it started from weights that were the result of previous supervised
> learning from a large collection of human expert moves.
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 466 · book page 444 · b04 · lines 2223–2233 · [[AI Engineer - Attachments/RLbook2020.pdf#page=466|PDF page 466]]

> ````text
> The DeepMind team called AlphaGo’s modiﬁcation of basic MCTS “asynchronous
> policy and value MCTS,” or APV-MCTS. It selected actions via basic MCTS as described
> above but with some twists in how it extended its search tree and how it evaluated action
> edges. In contrast to basic MCTS, which expands its current search tree by using stored
> action values to select an unexplored edge from a leaf node, APV-MCTS, as implemented
> in AlphaGo, expanded its tree by choosing an edge according to probabilities supplied by
> a 13-layer deep convolutional ANN, called the SL-policy network, trained previously by
> supervised learning to predict moves contained in a database of nearly 30 million human
> expert moves.
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 466 · book page 444 · b05 · lines 2237–2242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=466|PDF page 466]]

> ````text
> Then, also in contrast to basic MCTS, which evaluates the newly-added state node
> solely by the return of a rollout initiated from it, APV-MCTS evaluated the node in two
> ways: by this return of the rollout, but also by a value function, v✓, learned previously by
> a reinforcement learning method. If s was the newly-added node, its value became
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 466 · book page 444 · b06 · lines 2246–2249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=466|PDF page 466]]

> ````text
> v(s) = (1 −⌘)v✓(s) + ⌘G,
> (16.4)
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 466 · book page 444 · b07 · lines 2253–2257 · [[AI Engineer - Attachments/RLbook2020.pdf#page=466|PDF page 466]]

> ````text
> where G was the return of the rollout and ⌘controlled the mixing of the values resulting
> from these two evaluation methods. In AlphaGo, these values were supplied by the
> value network, another 13-layer deep convolutional ANN that was trained as we describe
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 466 · book page 444 · b08 · lines 2261–2268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=466|PDF page 466]]

> ````text
> below to output estimated values of board positions. APV-MCTS’s rollouts in AlphaGo
> were simulated games with both players using a fast rollout policy provided by a simple
> linear network, also trained by supervised learning before play. Throughout its execution,
> APV-MCTS kept track of how many simulations passed through each edge of the search
> tree, and when its execution completed, the most-visited edge from the root node was
> selected as the action to take, here the move AlphaGo actually made in a game.
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 466 · book page 444 · b09 · lines 2272–2286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=466|PDF page 466]]

> ````text
> The value network had the same structure as the deep convolutional SL policy network
> except that it had a single output unit that gave estimated values of game positions
> instead of the SL policy network’s probability distributions over legal actions. Ideally,
> the value network would output optimal state values, and it might have been possible to
> approximate the optimal value function along the lines of TD-Gammon described above:
> self-play with nonlinear TD(λ) coupled to a deep convolutional ANN. But the DeepMind
> team took a di↵erent approach that held more promise for a game as complex as Go.
> They divided the process of training the value network into two stages. In the ﬁrst stage,
> they created the best policy they could by using reinforcement learning to train an RL
> policy network. This was a deep convolutional ANN with the same structure as the SL
> policy network. It was initialized with the ﬁnal weights of the SL policy network that
> were learned via supervised learning, and then policy-gradient reinforcement learning was
> used to improve upon the SL policy. In the second stage of training the value network,
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b02 · lines 2301–2304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> the team used Monte Carlo policy evaluation on data obtained from a large number of
> simulated self-play games with moves selected by the RL policy network.
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b03 · lines 2308–2313 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Figure 16.6 illustrates the networks used by AlphaGo and the steps taken to train them
> in what the DeepMind team called the “AlphaGo pipeline.” All these networks were
> trained before any live game play took place, and their weights remained ﬁxed throughout
> live play.
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b04 · lines 2317–2319 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Rollout Policy         SL policy network                       RL policy Network          Value Network
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b05 · lines 2323–2325 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Policy gradient
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b06 · lines 2329–2331 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Policy gradient
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b07 · lines 2335–2337 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> ]
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b08 · lines 2341–2343 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Self Play
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b09 · lines 2347–2349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Self Play
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b10 · lines 2353–2355 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Classiﬁcation
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b11 · lines 2359–2361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Regression
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b12 · lines 2365–2367 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Supervised Learning
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b13 · lines 2371–2373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Supervised Learning
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b14 · lines 2377–2379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Classiﬁcation
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b15 · lines 2383–2385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> MC Policy Evaluation
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b16 · lines 2389–2392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Networks
> Data
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b17 · lines 2396–2398 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> ]
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b18 · lines 2402–2405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Human expert positions
> Self-play positions
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b19 · lines 2409–2412 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Figure 16.6: AlphaGo pipeline. Adapted with permission from Macmillan Publishers Ltd:
> Nature, vol. 529(7587), p. 485, ©2016.
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b20 · lines 2416–2426 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Here is some more detail about AlphaGo’s ANNs and their training. The identically-
> structured SL and RL policy networks were similar to DQN’s deep convolutional network
> described in Section 16.5 for playing Atari games, except that they had 13 convolutional
> layers with the ﬁnal layer consisting of a soft-max unit for each point on the 19 ⇥19
> Go board. The networks’ input was a 19 ⇥19 ⇥48 image stack in which each point
> on the Go board was represented by the values of 48 binary or integer-valued features.
> For example, for each point, one feature indicated if the point was occupied by one of
> AlphaGo’s stones, one of its opponent’s stones, or was unoccupied, thus providing the
> “raw” representation of the board conﬁguration. Other features were based on the rules
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b21 · lines 2430–2434 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> of Go, such as the number of adjacent points that were empty, the number of opponent
> stones that would be captured by placing a stone there, the number of turns since a stone
> was placed there, and other features that the design team considered to be important.
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · b22 · lines 2438–2446 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> ````text
> Training the SL policy network took approximately 3 weeks using a distributed
> implementation of stochastic gradient ascent on 50 processors. The network achieved 57%
> accuracy, where the best accuracy achieved by other groups at the time of publication
> was 44.4%. Training the RL policy network was done by policy gradient reinforcement
> learning over simulated games between the RL policy network’s current policy and
> opponents using policies randomly selected from policies produced by earlier iterations
> of the learning algorithm. Playing against a randomly selected collection of opponents
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 467 · book page 445 · visual evidence · lines 2450–2450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=467|PDF page 467]]

> Page inventory records 32 embedded image placements and 5112 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=467|View original page]]

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 468 · book page 446 · b02 · lines 2461–2469 · [[AI Engineer - Attachments/RLbook2020.pdf#page=468|PDF page 468]]

> ````text
> prevented overﬁtting to the current policy. The reward signal was +1 if the current
> policy won, −1 if it lost, and zero otherwise. These games directly pitted the two policies
> against one another without involving MCTS. By simulating many games in parallel on
> 50 processors, the DeepMind team trained the RL policy network on a million games
> in a single day. In testing the ﬁnal RL policy, they found that it won more than 80%
> of games played against the SL policy, and it won 85% of games played against a Go
> program using MCTS that simulated 100,000 games per move.
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 468 · book page 446 · b03 · lines 2473–2484 · [[AI Engineer - Attachments/RLbook2020.pdf#page=468|PDF page 468]]

> ````text
> The value network, whose structure was similar to that of the SL and RL policy
> networks except for its single output unit, received the same input as the SL and RL
> policy networks with the exception that there was an additional binary feature giving
> the current color to play. Monte Carlo policy evaluation was used to train the network
> from data obtained from a large number of self-play games played using the RL policy.
> To avoid overﬁtting and instability due to the strong correlations between positions
> encountered in self-play, the DeepMind team constructed a data set of 30 million positions
> each chosen randomly from a unique self-play game. Then training was done using 50
> million mini-batches each of 32 positions drawn from this data set. Training took one
> week on 50 GPUs.
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 468 · book page 446 · b04 · lines 2488–2500 · [[AI Engineer - Attachments/RLbook2020.pdf#page=468|PDF page 468]]

> ````text
> The rollout policy was learned prior to play by a simple linear network trained by
> supervised learning from a corpus of 8 million human moves. The rollout policy network
> had to output actions quickly while still being reasonably accurate. In principle, the SL
> or RL policy networks could have been used in the rollouts, but the forward propagation
> through these deep networks took too much time for either of them to be used in rollout
> simulations, a great many of which had to be carried out for each move decision during
> live play. For this reason, the rollout policy network was less complex than the other
> policy networks, and its input features could be computed more quickly than the features
> used for the policy networks. The rollout policy network allowed approximately 1,000
> complete game simulations per second to be run on each of the processing threads that
> AlphaGo used.
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 468 · book page 446 · b05 · lines 2504–2515 · [[AI Engineer - Attachments/RLbook2020.pdf#page=468|PDF page 468]]

> ````text
> One may wonder why the SL policy was used instead of the better RL policy to select
> actions in the expansion phase of APV-MCTS. These policies took the same amount of
> time to compute because they used the same network architecture. The team actually
> found that AlphaGo played better against human opponents when APV-MCTS used as
> the SL policy instead of the RL policy. They conjectured that the reason for this was
> that the latter was tuned to respond to optimal moves rather than to the broader set
> of moves characteristic of human play. Interestingly, the situation was reversed for the
> value function used by APV-MCTS. They found that when APV-MCTS used the value
> function derived from the RL policy, it performed better than if it used the value function
> derived from the SL policy.
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 468 · book page 446 · b06 · lines 2519–2525 · [[AI Engineer - Attachments/RLbook2020.pdf#page=468|PDF page 468]]

> ````text
> Several methods worked together to produce AlphaGo’s impressive playing skill. The
> DeepMind team evaluated di↵erent versions of AlphaGo in order to assess the contributions
> made by these various components. The parameter ⌘in (16.4) controlled the mixing
> of game state evaluations produced by the value network and by rollouts. With ⌘= 0,
> AlphaGo used just the value network without rollouts, and with ⌘= 1, evaluation
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 468 · book page 446 · b07 · lines 2529–2531 · [[AI Engineer - Attachments/RLbook2020.pdf#page=468|PDF page 468]]

> ````text
> relied just on rollouts. They found that AlphaGo using just the value network played
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b02 · lines 2546–2554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> better than the rollout-only AlphaGo, and in fact played better than the strongest of all
> other Go programs existing at the time. The best play resulted from setting ⌘= 0.5,
> indicating that combining the value network with rollouts was particularly important
> to AlphaGo’s success. These evaluation methods complemented one another: the value
> network evaluated the high-performance RL policy that was too slow to be used in live
> play, while rollouts using the weaker but much faster rollout policy were able to add
> precision to the value network’s evaluations for speciﬁc states that occurred during games.
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b03 · lines 2558–2562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> Overall, AlphaGo’s remarkable success fueled a new round of enthusiasm for the promise
> of artiﬁcial intelligence, speciﬁcally for systems combining reinforcement learning with
> deep ANNs, to address problems in other challenging domains.
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b05 · lines 2573–2577 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> Building upon the experience with AlphaGo, a DeepMind team developed AlphaGo Zero
> (Silver et al. 2017a). In contrast to AlphaGo, this program used no human data or
> guidance beyond the basic rules of the game (hence the Zero in its name). It learned
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b06 · lines 2581–2587 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> exclusively from self-play reinforcement learning, with input giving just “raw” descriptions
> of the placements of stones on the Go board. AlphaGo Zero implemented a form of
> policy iteration (Section 4.3), interleaving policy evaluation with policy improvement.
> Figure 16.7 is an overview of AlphaGo Zero’s algorithm. A signiﬁcant di↵erence between
> AlphaGo Zero and AlphaGo is that AlphaGo Zero used MCTS to select moves throughout
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b07 · lines 2591–2596 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> self-play reinforcement learning, whereas AlphaGo used MCTS for live play after—but not
> during—learning. Other di↵erences besides not using any human data or human-crafted
> features are that AlphaGo Zero used only one deep convolutional ANN and used a simpler
> version of MCTS.
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b08 · lines 2600–2612 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> AlphaGo Zero’s MCTS was simpler than the version used by AlphaGo in that it did
> not include rollouts of complete games, and therefore did not need a rollout policy. Each
> iteration of AlphaGo Zero’s MCTS ran a simulation that ended at a leaf node of the
> current search tree instead of at the terminal position of a complete game simulation.
> But as in AlphaGo, each iteration of MCTS in AlphaGo Zero was guided by the output of
> a deep convolutional network, labeled f✓in Figure 16.7, where ✓is the network’s weight
> vector. The input to the network, whose architecture we describe below, consisted of raw
> representations of board positions, and its output had two parts: a scalar value, v, an
> estimate of the probability that the current player will win from from the current board
> position, and a vector, p, of move probabilities, one for each possible stone placement on
> the current board, plus the pass, or resign, move.
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b09 · lines 2616–2619 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> Instead of selecting self-play actions according to the probabilities p, however, AlphaGo
> Zero used these probabilities, together with the network’s value output, to direct each
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b10 · lines 2623–2629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> execution of MCTS, which returned new move probabilities, shown in Figure 16.7 as the
> policies ⇡i. These policies beneﬁtted from the many simulations that MCTS conducted
> each time it executed. The result was that the policy actually followed by AlphaGo
> Zero was an improvement over the policy given by the network’s outputs p. Silver et al.
> (2017a) wrote that “MCTS may therefore be viewed as a powerful policy improvement
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 469 · book page 447 · b11 · lines 2633–2635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=469|PDF page 469]]

> ````text
> operator.”
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 470 · book page 448 · b02 · lines 2650–2664 · [[AI Engineer - Attachments/RLbook2020.pdf#page=470|PDF page 470]]

> ````text
> Figure 16.7: AlphaGo Zero self-play reinforcement learning. a) The program played many
> games against itself, one shown here as a sequence of board positions si, i = 1, 2, . . . , T, with
> moves ai, i = 1, 2, . . . , T, and winner z. Each move ai was determined by action probabilities ⇡i
> returned by MCTS executed from root node si and guided by a deep convolutional network,
> here labeled f✓, with latest weights ✓. Shown here for just one position s but repeated for all
> si, the network’s inputs were raw representations of board positions si (together with several
> past positions, though not shown here), and its outputs were vectors p of move probabilities
> that guided MCTS’s forward searches, and scalar values v that estimated the probability of the
> current player winning from each position si. b) Deep convolutional network training. Training
> examples were randomly sampled steps from recent self-play games. Weights ✓were updated
> to move the policy vector p toward the probabilities ⇡returned by MCTS, and to include the
> winners z in the estimated win probability v. Reprinted from draft of Silver et al. (2017a) with
> permission of the authors and DeepMind.
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 470 · book page 448 · b03 · lines 2668–2679 · [[AI Engineer - Attachments/RLbook2020.pdf#page=470|PDF page 470]]

> ````text
> Here is more detail about AlphaGo Zero’s ANN and how it was trained. The network
> took as input a 19 ⇥19 ⇥17 image stack consisting of 17 binary feature planes. The ﬁrst
> 8 feature planes were raw representations of the positions of the current player’s stones in
> the current and seven past board conﬁgurations: a feature value was 1 if a player’s stone
> was on the corresponding point, and was 0 otherwise. The next 8 feature planes similarly
> coded the positions of the opponent’s stones. A ﬁnal input feature plane had a constant
> value indicating the color of the current play: 1 for black; 0 for white. Because repetition
> is not allowed in Go and one player is given some number of “compensation points” for
> not getting the ﬁrst move, the current board position is not a Markov state of Go. This
> is why features describing past board positions and the color feature were needed.
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 470 · book page 448 · b04 · lines 2683–2687 · [[AI Engineer - Attachments/RLbook2020.pdf#page=470|PDF page 470]]

> ````text
> The network was “two-headed,” meaning that after a number of initial layers, the
> network split into two separate “heads” of additional layers that separately fed into two
> sets of output units. In this case, one head fed 362 output units producing 192 + 1 move
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 470 · book page 448 · visual evidence · lines 2691–2691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=470|PDF page 470]]

> Page inventory records 1 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=470|View original page]]

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 471 · book page 449 · b02 · lines 2702–2709 · [[AI Engineer - Attachments/RLbook2020.pdf#page=471|PDF page 471]]

> ````text
> probabilities p, one for each possible stone placement plus pass; the other head fed just
> one output unit producing the scalar v, an estimate of the probability that the current
> player will win from the current board position. The network before the split consisted of
> 41 convolutional layers, each followed by batch normalization, and with skip connections
> added to implement residual learning by pairs of layers (see Section 9.7). Overall, move
> probabilities and values were computed by 43 and 44 layers respectively.
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 471 · book page 449 · b03 · lines 2713–2716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=471|PDF page 471]]

> ````text
> Starting with random weights, the network was trained by stochastic gradient descent
> (with momentum, regularization, and step-size parameter decreasing as training continues)
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 471 · book page 449 · b04 · lines 2720–2732 · [[AI Engineer - Attachments/RLbook2020.pdf#page=471|PDF page 471]]

> ````text
> using batches of examples sampled uniformly at random from all the steps of the most
> recent 500,000 games of self-play with the current best policy. Extra noise was added
> to the network’s output p to encourage exploration of all possible moves. At periodic
> checkpoints during training, which Silver et al. (2017a) chose to be at every 1,000 training
> steps, the policy output by the ANN with the latest weights was evaluated by simulating
> 400 games (using MCTS with 1,600 iterations to select each move) against the current
> best policy. If the new policy won (by a margin set to reduce noise in the outcome), then
> it became the best policy to be used in subsequent self-play. The network’s weights were
> updated to make the network’s policy output p more closely match the policy returned
> by MCTS, and to make its value output, v, more closely match the probability that the
> current best policy wins from the board position represented by the network’s input.
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 471 · book page 449 · b05 · lines 2736–2752 · [[AI Engineer - Attachments/RLbook2020.pdf#page=471|PDF page 471]]

> ````text
> The DeepMind team trained AlphaGo Zero over 4.9 million games of self-play, which
> took about 3 days. Each move of each game was selected by running MCTS for 1,600
> iterations, taking approximately 0.4 second per move. Network weights were updated over
> 700,000 batches each consisting of 2,048 board conﬁgurations. They then ran tournaments
> with the trained AlphaGo Zero playing against the version of AlphaGo that defeated Fan
> Hui by 5 games to 0, and against the version that defeated Lee Sedol by 4 games to 1.
> They used the Elo rating system to evaluate the relative performances of the programs.
> The di↵erence between two Elo ratings is meant to predict the outcome of games between
> the players. The Elo ratings of AlphaGo Zero, the version of AlphaGo that played against
> Fan Hui, and the version that played against Lee Sedol were respectively 4,308, 3,144,
> and 3,739. The gaps in these Elo ratings translate into predictions that AlphaGo Zero
> would defeat these other programs with probabilities very close to one. In a match of 100
> games between AlphaGo Zero, trained as described, and the exact version of AlphaGo
> that defeated Lee Sedol held under the same conditions that were used in that match,
> AlphaGo Zero defeated AlphaGo in all 100 games.
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 471 · book page 449 · b06 · lines 2756–2765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=471|PDF page 471]]

> ````text
> The DeepMind team also compared AlphaGo Zero with a program using an ANN with
> the same architecture but trained by supervised learning to predict human moves in a
> data set containing nearly 30 million positions from 160,000 games. They found that the
> supervised-learning player initially played better than AlphaGo Zero, and was better at
> predicting human expert moves, but played less well after AlphaGo Zero was trained for
> a day. This suggested that AlphaGo Zero had discovered a strategy for playing that was
> di↵erent from how humans play. In fact, AlphaGo Zero discovered, and came to prefer,
> some novel variations of classical move sequences.
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 471 · book page 449 · b07 · lines 2769–2772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=471|PDF page 471]]

> ````text
> Final tests of AlphaGo Zero’s algorithm were conducted with a version having a larger
> ANN and trained over 29 million self-play games, which took about 40 days, again starting
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b02 · lines 2787–2795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> with random weights. This version achieved an Elo rating of 5,185. The team pitted
> this version of AlphaGo Zero against a program called AlphaGo Master, the strongest
> program at the time, that was identical to AlphaGo Zero but, like AlphaGo, used human
> data and features. AlphaGo Master’s Elo rating was 4,858, and it had defeated the
> strongest human professional players 60 to 0 in online games. In a 100 game match,
> AlphaGo Zero with the larger network and more extensive learning defeated AlphaGo
> Master 89 games to 11, thus providing a convincing demonstration of the problem-solving
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b03 · lines 2799–2801 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> power of AlphaGo Zero’s algorithm.
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b04 · lines 2805–2810 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> AlphaGo Zero soundly demonstrated that superhuman performance can be achieved
> by pure reinforcement learning, augmented by a simple version of MCTS, and deep ANNs
> with very minimal knowledge of the domain and no reliance on human data or guidance.
> We will surely see systems inspired by the DeepMind accomplishments of both AlphaGo
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b05 · lines 2814–2816 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> and AlphaGo Zero applied to challenging problems in other domains.
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b06 · lines 2820–2825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> Recently, yet a better program, AlphaZero, was described by Silver et al. (2017b) that
> does not even incorporate knowledge of Go. AlphaZero is a general reinforcement learning
> algorithm that improves over the world’s hitherto best programs in the diverse games of
> Go, chess, and shogi.
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b08 · lines 2836–2847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> Personalizing web services such as the delivery of news articles or advertisements is one
> approach to increasing users’ satisfaction with a website or to increase the yield of a
> marketing campaign. A policy can recommend content considered to be the best for each
> particular user based on a proﬁle of that user’s interests and preferences inferred from
> their history of online activity. This is a natural domain for machine learning, and in
> particular, for reinforcement learning. A reinforcement learning system can improve a
> recommendation policy by making adjustments in response to user feedback. One way
> to obtain user feedback is by means of website satisfaction surveys, but for acquiring
> feedback in real time it is common to monitor user clicks as indicators of interest in a
> link.
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b09 · lines 2851–2865 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> A method long used in marketing called A/B testing is a simple type of reinforcement
> learning used to decide which of two versions, A or B, of a website users prefer. Because
> it is non-associative, like a two-armed bandit problem, this approach does not personalize
> content delivery. Adding context consisting of features describing individual users and
> the content to be delivered allows personalizing service. This has been formalized as a
> contextual bandit problem (or an associative reinforcement learning problem, Section 2.9)
> with the objective of maximizing the total number of user clicks. Li, Chu, Langford, and
> Schapire (2010) applied a contextual bandit algorithm to the problem of personalizing
> the Yahoo! Front Page Today webpage (one of the most visited pages on the internet at
> the time of their research) by selecting the news story to feature. Their objective was to
> maximize the click-through rate (CTR), which is the ratio of the total number of clicks
> all users make on a webpage to the total number of visits to the page. Their contextual
> bandit algorithm improved over a standard non-associative bandit algorithm by 12.5%.
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 472 · book page 450 · b10 · lines 2869–2871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=472|PDF page 472]]

> ````text
> Theocharous, Thomas, and Ghavamzadeh (2015) argued that better results are possible
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 473 · book page 451 · b02 · lines 2886–2895 · [[AI Engineer - Attachments/RLbook2020.pdf#page=473|PDF page 473]]

> ````text
> by formulating personalized recommendation as a Markov decision problem (MDP) with
> the objective of maximizing the total number of clicks users make over repeated visits to
> a website. Policies derived from the contextual bandit formulation are greedy in the sense
> that they do not take long-term e↵ects of actions into account. These policies e↵ectively
> treat each visit to a website as if it were made by a new visitor uniformly sampled from
> the population of the website’s visitors. By not using the fact that many users repeatedly
> visit the same websites, greedy policies do not take advantage of possibilities provided by
> long-term interactions with individual users.
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 473 · book page 451 · b03 · lines 2899–2910 · [[AI Engineer - Attachments/RLbook2020.pdf#page=473|PDF page 473]]

> ````text
> As an example of how a marketing strategy might take advantage of long-term user
> interaction, Theocharous et al. contrasted a greedy policy with a longer-term policy for
> displaying ads for buying a product, say a car. The ad displayed by the greedy policy
> might o↵er a discount if the user buys the car immediately. A user either takes the o↵er
> or leaves the website, and if they ever return to the site, they would likely see the same
> o↵er. A longer-term policy, on the other hand, can transition the user “down a sales
> funnel” before presenting the ﬁnal deal. It might start by describing the availability of
> favorable ﬁnancing terms, then praise an excellent service department, and then, on the
> next visit, o↵er the ﬁnal discount. This type of policy can result in more clicks by a user
> over repeated visits to the site, and if the policy is suitably designed, more eventual sales.
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 473 · book page 451 · b04 · lines 2914–2928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=473|PDF page 473]]

> ````text
> Working at Adobe Systems Incorporated, Theocharous et al. conducted experiments
> to see if policies designed to maximize clicks over the long term could in fact improve
> over short-term greedy policies. The Adobe Marketing Cloud, a set of tools that many
> companies use to run digital marketing campaigns, provides infrastructure for automating
> user-targeted advertising and fund-raising campaigns. Actually deploying novel policies
> using these tools entails signiﬁcant risk because a new policy may end up performing
> poorly. For this reason, the research team needed to assess what a policy’s performance
> would be if it were to be actually deployed, but to do so on the basis of data collected
> under the execution of other policies. A critical aspect of this research, then, was o↵-policy
> evaluation. Further, the team wanted to do this with high conﬁdence to reduce the
> risk of deploying a new policy. Although high conﬁdence o↵-policy evaluation was a
> central component of this research (see also Thomas, 2015; Thomas, Theocharous, and
> Ghavamzadeh, 2015), here we focus only on the algorithms and their results.
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 473 · book page 451 · b05 · lines 2932–2943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=473|PDF page 473]]

> ````text
> Theocharous et al. compared the results of two algorithms for learning ad recommen-
> dation policies. The ﬁrst algorithm, which they called greedy optimization, had the goal
> of maximizing only the probability of immediate clicks. As in the standard contextual
> bandit formulation, this algorithm did not take the long-term e↵ects of recommendations
> into account. The other algorithm, a reinforcement learning algorithm based on an MDP
> formulation, aimed at improving the number of clicks users made over multiple visits to
> a website. They called this latter algorithm life-time value (LTV) optimization. Both
> algorithms faced challenging problems because the reward signal in this domain is very
> sparse because users usually do not click on ads, and user clicking is very random so that
> returns have high variance.
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 473 · book page 451 · b06 · lines 2947–2951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=473|PDF page 473]]

> ````text
> Data sets from the banking industry were used for training and testing these algorithms.
> The data sets consisted of many complete trajectories of customer interaction with a
> bank’s website that showed each customer one out of a collection of possible o↵ers. If
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b02 · lines 2966–2974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> a customer clicked, the reward was 1, and otherwise it was 0. One data set contained
> approximately 200,000 interactions from a month of a bank’s campaign that randomly
> o↵ered one of 7 o↵ers. The other data set from another bank’s campaign contained
> 4,000,000 interactions involving 12 possible o↵ers. All interactions included customer
> features such as the time since the customer’s last visit to the website, the number of their
> visits so far, the last time the customer clicked, geographic location, one of a collection of
> interests, and features giving demographic information.
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b03 · lines 2978–2988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> Greedy optimization was based on a mapping estimating the probability of a click
> as a function of user features. The mapping was learned via supervised learning from
> one of the data sets by means of a random forest (RF) algorithm (Breiman, 2001). RF
> algorithms have been widely used for large-scale applications in industry because they are
> e↵ective predictive tools that tend not to overﬁt and are relatively insensitive to outliers
> and noise. Theocharous et al. then used the mapping to deﬁne an "-greedy policy that
> selected with probability 1-" the o↵er predicted by the RF algorithm to have the highest
> probability of producing a click, and otherwise selected from the other o↵ers uniformly at
> random.
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b04 · lines 2992–2995 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> LTV optimization used a batch-mode reinforcement learning algorithm called ﬁtted
> Q iteration (FQI). It is a variant of ﬁtted value iteration (Gordon, 1999) adapted to
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b05 · lines 2999–3014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> Q-learning. Batch mode means that the entire data set for learning is available from
> the start, as opposed to the online mode of the algorithms we focus on in this book in
> which data are acquired sequentially while the learning algorithm executes. Batch-mode
> reinforcement learning algorithms are sometimes necessary when online learning is not
> practical, and they can use any batch-mode supervised learning regression algorithm,
> including algorithms known to scale well to high-dimensional spaces. The convergence of
> FQI depends on properties of the function approximation algorithm (Gordon, 1999). For
> their application to LTV optimization, Theocharous et al. used the same RF algorithm
> they used for the greedy optimization approach. Because in this case FQI convergence
> is not monotonic, Theocharous et al. kept track of the best FQI policy by o↵-policy
> evaluation using a validation training set. The ﬁnal policy for testing the LTV approach
> was the "-greedy policy based on the best policy produced by FQI with the initial
> action-value function set to the mapping produced by the RF for the greedy optimization
> approach.
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b06 · lines 3018–3023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> To measure the performance of the policies produced by the greedy and LTV approaches,
> Theocharous et al. used the CTR metric and a metric they called the LTV metric. These
> metrics are similar, except that the LTV metric critically distinguishes between individual
> website visitors:
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b07 · lines 3027–3029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> CTR = Total # of Clicks
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b08 · lines 3033–3035 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> Total # of Visits ,
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b09 · lines 3039–3041 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> LTV = Total # of Clicks
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b10 · lines 3045–3047 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> Total # of Visitors.
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · b11 · lines 3051–3056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> ````text
> Figure 16.8 illustrates how these metrics di↵er. Each circle represents a user visit to
> the site; black circles are visits at which the user clicks. Each row represents visits by
> a particular user. By not distinguishing between visitors, the CTR for these sequences
> is 0.35, whereas the LTV is 1.5. Because LTV is larger than CTR to the extent that
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 474 · book page 452 · visual evidence · lines 3060–3060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=474|PDF page 474]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=474|View original page]]

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 475 · book page 453 · b02 · lines 3071–3074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=475|PDF page 475]]

> ````text
> individual users revisit the site, it is an indicator of how successful a policy is in encouraging
> users to engage in extended interactions with the site.
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 475 · book page 453 · b03 · lines 3078–3082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=475|PDF page 475]]

> ````text
> Figure 16.8: Click through rate (CTR) versus life-time value (LTV). Each circle represents
> a user visit; black circles are visits at which the user clicks. Adapted from Theocharous et
> al. (2015).
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 475 · book page 453 · b04 · lines 3086–3100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=475|PDF page 475]]

> ````text
> Testing the policies produced by the greedy and LTV approaches was done using
> a high conﬁdence o↵-policy evaluation method on a test data set consisting of real-
> world interactions with a bank website served by a random policy. As expected, results
> showed that greedy optimization performed best as measured by the CTR metric, while
> LTV optimization performed best as measured by the LTV metric.
> Furthermore—
> although we have omitted its details—the high conﬁdence o↵-policy evaluation method
> provided probabilistic guarantees that the LTV optimization method would, with high
> probability, produce policies that improve upon policies currently deployed. Assured by
> these probabilistic guarantees, Adobe announced in 2016 that the new LTV algorithm
> would be a standard component of the Adobe Marketing Cloud so that a retailer could
> issue a sequence of o↵ers following a policy likely to yield higher return than a policy
> that is insensitive to long-term results.
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 475 · book page 453 · b05 · lines 3104–3107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=475|PDF page 475]]

> ````text
> 16.8
> Thermal Soaring
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 475 · book page 453 · b06 · lines 3111–3124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=475|PDF page 475]]

> ````text
> Birds and gliders take advantage of upward air currents—thermals—to gain altitude in
> order to maintain ﬂight while expending little, or no, energy. Thermal soaring, as this
> behavior is called, is a complex skill requiring responding to subtle environmental cues
> to increase altitude by exploiting a rising column of air for as long as possible. Reddy,
> Celani, Sejnowski, and Vergassola (2016) used reinforcement learning to investigate
> thermal soaring policies that are e↵ective in the strong atmospheric turbulence usually
> accompanying rising air currents. Their primary goal was to provide insight into the
> cues birds sense and how they use them to achieve their impressive thermal soaring
> performance, but the results also contribute to technology relevant to autonomous gliders.
> Reinforcement learning had previously been applied to the problem of navigating eﬃciently
> to the vicinity of a thermal updraft (Woodbury, Dunn, and Valasek, 2014) but not to the
> more challenging problem of soaring within the turbulence of the updraft itself.
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 475 · book page 453 · b07 · lines 3128–3131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=475|PDF page 475]]

> ````text
> Reddy et al. modeled the soaring problem as a continuing MDP with discounting.
> The agent interacted with a detailed model of a glider ﬂying in turbulent air. They
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 475 · book page 453 · visual evidence · lines 3135–3135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=475|PDF page 475]]

> Page inventory records 1 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=475|View original page]]

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b02 · lines 3146–3158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> devoted signiﬁcant e↵ort toward making the model generate realistic thermal soaring
> conditions, including investigating several di↵erent approaches to atmospheric modeling.
> For the learning experiments, air ﬂow in a three-dimensional box with one kilometer
> sides, one of which was at ground level, was modeled by a sophisticated physics-based
> set of partial di↵erential equations involving air velocity, temperature, and pressure.
> Introducing small random perturbations into the numerical simulation caused the model
> to produce analogs of thermal updrafts and accompanying turbulence (Figure 16.9 Left)
> Glider ﬂight was modeled by aerodynamic equations involving velocity, lift, drag, and
> other factors governing powerless ﬂight of a ﬁxed-wing aircraft. Maneuvering the glider
> involved changing its angle of attack (the angle between the glider’s wing and the direction
> of air ﬂow) and its bank angle (Figure 16.9 Right).
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b03 · lines 3162–3164 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> Lift L
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b04 · lines 3168–3170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> z
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b05 · lines 3174–3176 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> A
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b06 · lines 3180–3182 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> bank angle
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b07 · lines 3186–3188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> y
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b08 · lines 3192–3195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> Lift L
> Drag D
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b09 · lines 3199–3201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> glide angle
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b10 · lines 3205–3207 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> z
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b11 · lines 3211–3214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> angle of attack
> ↵
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b12 · lines 3218–3220 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> wing direction
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b13 · lines 3224–3226 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> velocity direction
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b14 · lines 3230–3232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> x
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b15 · lines 3236–3243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> Figure 16.9:
> Thermal soaring model: Left: snapshot of the vertical velocity ﬁeld of the
> simulated cube of air: in red (blue) is a region of large upward (downward) ﬂow. Right: diagram
> of powerless ﬂight showing bank angle µ and angle of attack ↵. Adapted with permission From
> PNAS vol. 113(22), p. E4879, 2016, Reddy, Celani, Sejnowski, and Vergassola, Learning to Soar
> in Turbulent Environments.
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b16 · lines 3247–3255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> The interface between the agent and the environment required deﬁning the agent’s
> actions, the state information the agent receives from the environment, and the reward
> signal. By experimenting with various possibilities, Reddy et al. decided that three actions
> each for the angle of attack and the bank angle were enough for their purposes: increment
> or decrement the current bank angle and angle of attack by 5◦and 2.5◦, respectively, or
> leave them unchanged. This resulted in 32 possible actions. The bank angle was bounded
> to remain between −15◦and +15◦.
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · b17 · lines 3259–3268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> ````text
> Because a goal of their study was to try to determine what minimal set of sensory
> cues are necessary for e↵ective soaring, both to shed light on the cues birds might use for
> soaring and to minimize the sensing complexity required for automated glider soaring,
> the authors tried various sets of signals as input to the reinforcement learning agent.
> They started by using state aggregation (Section 9.3) of a four-dimensional state space
> with dimensions giving local vertical wind speed, local vertical wind acceleration, torque
> depending on the di↵erence between the vertical wind velocities at the left and right wing
> tips, and the local temperature. Each dimension was discretized into three bins: positive
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 476 · book page 454 · visual evidence · lines 3272–3272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=476|PDF page 476]]

> Page inventory records 4 embedded image placements and 791 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=476|View original page]]

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b02 · lines 3283–3286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> high, negative high, and small. Results, described below, showed that only two of these
> dimensions were critical for e↵ective soaring behavior.
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b03 · lines 3290–3300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> The overall objective of thermal soaring is to gain as much altitude as possible from
> each rising column of air. Reddy et al. tried a straightforward reward signal that rewarded
> the agent at the end of each episode based on the altitude gained over the episode, a
> large negative reward signal if the glider touched the ground, and zero otherwise. They
> found that learning was not successful with this reward signal for episodes of realistic
> duration and that eligibility traces did not help. By experimenting with various reward
> signals, they found that learning was best with a reward signal that at each time step
> linearly combined the vertical wind velocity and vertical wind acceleration observed on
> the previous time step.
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b04 · lines 3304–3308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> Learning was by one-step Sarsa, with actions selected according to a soft-max dis-
> tribution based on normalized action values. Speciﬁcally, the action probabilities were
> computed according to (13.2) with action preferences:
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b05 · lines 3312–3316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> h(s, a, ✓) =
> ˆq(s, a, ✓) −minb ˆq(s, b, ✓)
> ⌧
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b06 · lines 3320–3322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> maxb ˆq(s, b, ✓) −minb ˆq(s, b, ✓)
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b07 · lines 3326–3328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> #
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b08 · lines 3332–3334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> $,
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b09 · lines 3338–3352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> where ✓is a parameter vector with one component for each action and aggregated group
> of states, and ˆq(s, a, ✓) merely returned the component corresponding to s, a in the usual
> way for state aggregation methods. The above equation forms the action preferences
> by normalizing the approximate action values to the interval [0, 1] then dividing by ⌧, a
> positive “temperature parameter.”3 As ⌧increases, the probability of selecting an action
> becomes less dependent on its preference; as ⌧decreases toward zero, the probability of
> selecting the most highly-preferred action approaches one, making the policy approach
> the greedy policy. The temperature parameter ⌧was initialized to 2.0 and incrementally
> decreased to 0.2 during learning. Action preferences were computed from the current
> estimates of the action values: the action with the maximum estimated action value was
> given preference 1/⌧, the action with the minimum estimated action value was given
> preference 0, and the preferences of the other actions were scaled between these extremes.
> The step-size and discount-rate parameters were ﬁxed at 0.1 and 0.98 respectively.
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b10 · lines 3356–3368 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> Each learning episode took place with the agent controlling simulated ﬂight in an
> independently generated period of simulated turbulent air currents. Each episode lasted
> 2.5 minutes simulated with a 1 second time step. Learning e↵ectively converged after a
> few hundred episodes. The left panel of Figure 16.10 shows a sample trajectory before
> learning where the agent selects actions randomly. Starting at the top of the volume
> shown, the glider’s trajectory is in the direction indicated by the arrow and quickly loses
> altitude. Figure 16.10’s right panel is a trajectory after learning. The glider starts at the
> same place (here appearing at the bottom of the volume) and gains altitude by spiraling
> within the rising column of air. Although Reddy et al. found that performance varied
> widely over di↵erent simulated periods of air ﬂow, the number of times the glider touched
> the ground consistently decreased to nearly zero as learning progressed.
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b11 · lines 3372–3375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> After experimenting with di↵erent sets of features available to the learning agent, it
> turned out that the combination of just vertical wind acceleration and torques worked
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · b12 · lines 3379–3381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> ````text
> 3Reddy et al. described this slightly di↵erently, but our version is equivalent to theirs.
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 477 · book page 455 · visual evidence · lines 3385–3385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=477|PDF page 477]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=477|View original page]]

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 478 · book page 456 · b02 · lines 3396–3404 · [[AI Engineer - Attachments/RLbook2020.pdf#page=478|PDF page 478]]

> ````text
> Figure 16.10:
> Sample thermal soaring trajectories, with arrows showing the direction of
> ﬂight from the same starting point (note that the altitude scales are shifted). Left: before
> learning: the agent selects actions randomly and the glider descends. Right: after learning:
> the glider gains altitude by following a spiral trajectory. Adapted with permission from PNAS
> vol. 113(22), p. E4879, 2016, Reddy, Celani, Sejnowski, and Vergassola, Learning to Soar in
> Turbulent Environments.
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 478 · book page 456 · b03 · lines 3408–3418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=478|PDF page 478]]

> ````text
> best. The authors conjectured that because these features give information about the
> gradient of vertical wind velocity in two di↵erent directions, they allow the controller to
> select between turning by changing the bank angle or continuing along the same course
> by leaving the bank angle alone. This allows the glider to stay within a rising column of
> air. Vertical wind velocity is indicative of the strength of the thermal but does not help
> in staying within the ﬂow. They found that sensitivity to temperature was of little help.
> They also found that controlling the angle of attack is not helpful in staying within a
> particular thermal, being useful instead for traveling between thermals when covering
> large distances, as in cross-country gliding and bird migration.
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 478 · book page 456 · b04 · lines 3422–3436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=478|PDF page 478]]

> ````text
> Due to the fact that soaring in di↵erent levels of turbulence requires di↵erent policies,
> training was done in conditions ranging from weak to strong turbulence. In strong
> turbulence the rapidly changing wind and glider velocities allowed less time for the
> controller to react. This reduced the amount of control possible compared to what
> was possible for maneuvering when ﬂuctuations were weak. Reddy et al. examined the
> policies Sarsa learned under these di↵erent conditions. Common to policies learned in all
> regimes were these features: when sensing negative wind acceleration, bank sharply in the
> direction of the wing with the higher lift; when sensing large positive wind acceleration
> and no torque, do nothing. However, di↵erent levels of turbulence led to policy di↵erences.
> Policies learned in strong turbulence were more conservative in that they preferred small
> bank angles, whereas in weak turbulence, the best action was to turn as much as possible
> by banking sharply. Systematic study of the bank angles preferred by the policies learned
> under the di↵erent conditions led the authors to suggest that by detecting when vertical
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 478 · book page 456 · visual evidence · lines 3440–3440 · [[AI Engineer - Attachments/RLbook2020.pdf#page=478|PDF page 478]]

> Page inventory records 1 embedded image placements and 13 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=478|View original page]]

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 479 · book page 457 · b02 · lines 3451–3454 · [[AI Engineer - Attachments/RLbook2020.pdf#page=479|PDF page 479]]

> ````text
> wind acceleration crosses a certain threshold the controller can adjust its policy to cope
> with di↵erent turbulence regimes.
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 479 · book page 457 · b03 · lines 3458–3464 · [[AI Engineer - Attachments/RLbook2020.pdf#page=479|PDF page 479]]

> ````text
> Reddy et al. also conducted experiments to investigate the e↵ect of the discount-rate
> parameter γ on the performance of the learned policies. They found that the altitude
> gained in an episode increased as γ increased, reaching a maximum for γ = .99, suggesting
> that e↵ective thermal soaring requires taking into account long-term e↵ects of control
> decisions.
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 479 · book page 457 · b04 · lines 3468–3476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=479|PDF page 479]]

> ````text
> This computational study of thermal soaring illustrates how reinforcement learning
> can further progress toward di↵erent kinds of objectives.
> Learning policies having
> access to di↵erent sets of environmental cues and control actions contributes to both
> the engineering objective of designing autonomous gliders and the scientiﬁc objective of
> improving understanding of the soaring skills of birds. In both cases, hypotheses resulting
> from the learning experiments can be tested in the ﬁeld by instrumenting real gliders4
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 479 · book page 457 · b05 · lines 3480–3482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=479|PDF page 479]]

> ````text
> and by comparing predictions with observed bird soaring behavior.
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH16 Applications and Case Studies|Source note]] · PDF page 479 · book page 457 · b06 · lines 3486–3489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=479|PDF page 479]]

> ````text
> 4This work has recently been applied to real gliders. See Reddy, Wong-Ng, Celani, Sejnowski, and
> Vergassola, “Glider soaring via reinforcement learning in the ﬁeld.” Nature 562:236–239, 2018.
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch16",
  "raw": "Sutton and Barto — RLbook — CH16 Applications and Case Studies.md",
  "title": "Sutton and Barto · Applications and Case Studies (PDF 443–480)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 443,
    "last": 480
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-case-studies": [
      "Sutton and Barto Chapter 16 case studies",
      "artifact",
      "Examples of reinforcement learning in games, memory systems, recommendations and flight."
    ],
    "rl-self-play": [
      "Self-play",
      "process",
      "Generates learning experience by playing versions of the agent against each other."
    ],
    "rl-td-gammon-tournament": [
      "TD-Gammon results table",
      "experiment",
      "Training counts and evaluations of TD-Gammon program versions against software and human experts."
    ],
    "samuel-checkers": [
      "Samuel's checkers player",
      "system",
      "Early checkers program using search, position evaluation, rote memory and learned generalization."
    ],
    "rl-minimax-search": [
      "Minimax game search",
      "method",
      "Backs up values by maximizing for the player and minimizing for its opponent."
    ],
    "watson-daily-double": [
      "Watson Daily Double wagering",
      "system",
      "Chooses a legal Jeopardy! wager using modeled opponents and estimates of the probability of winning."
    ],
    "watson-opponent-model": [
      "Watson opponent simulation",
      "model",
      "Stochastic models of clue results, choices and wagers for opponents with differing strength."
    ],
    "rl-dram-scheduler": [
      "RL DRAM scheduler",
      "system",
      "A simulated Sarsa controller chooses memory commands under real scheduling and resource constraints."
    ],
    "rl-dram-benchmark": [
      "DRAM controller simulation benchmark",
      "experiment",
      "Comparative performance over nine simulated memory workloads."
    ],
    "deep-q-network": [
      "Deep Q-network",
      "method",
      "Fits a convolutional action-value function using Q-learning and stabilized targets."
    ],
    "rl-experience-replay": [
      "Experience replay",
      "method",
      "Stores observed transitions and reuses randomly sampled transitions for training updates."
    ],
    "rl-frozen-target-network": [
      "Frozen Q-learning target network",
      "implementation",
      "Copies action-value model weights and holds the copy fixed for a block of training updates."
    ],
    "rl-atari-ablation": [
      "DQN Atari ablation studies",
      "experiment",
      "Tests separate and combined effects of replay, a target network and deep convolutional features."
    ],
    "alphago": [
      "AlphaGo",
      "system",
      "Combines learned policy and value functions with rollout estimates and Monte Carlo tree search for Go."
    ],
    "alphago-apv-mcts": [
      "AlphaGo policy and value MCTS",
      "method",
      "Guides search expansion with learned policy priors and blends rollout and value-network estimates of leaf state value."
    ],
    "alphago-zero": [
      "AlphaGo Zero",
      "system",
      "Learns Go by self-play with network-guided MCTS and a shared policy and value network."
    ],
    "alphago-zero-learning-loop": [
      "AlphaGo Zero self-play training",
      "process",
      "Iterates search-guided self-play, joint policy/value learning and periodic policy selection."
    ],
    "alphago-zero-search": [
      "Run network-guided tree search",
      "step",
      "Compute a distribution over moves from MCTS using neural policy and value outputs."
    ],
    "alphago-zero-generate": [
      "Generate self-play examples",
      "step",
      "Sample moves from tree-search probabilities and record the eventual outcome."
    ],
    "alphago-zero-train": [
      "Train policy and value heads",
      "step",
      "Use sampled history to fit the policy head to search and the value head to outcomes."
    ],
    "alphago-zero-select": [
      "Evaluate and select self-play policy",
      "step",
      "At a checkpoint, compare a new network against the incumbent and adopt it if it meets the threshold."
    ],
    "rl-personalized-offers": [
      "RL personalization of web offers",
      "system",
      "Treats a sequence of offers and customer returns as a long-term decision problem."
    ],
    "click-through-rate": [
      "Click-through rate",
      "metric",
      "Fraction of offer impressions that receive a click."
    ],
    "rl-user-lifetime-value": [
      "User lifetime value",
      "metric",
      "Long-run aggregate response per user, capturing repeated visits and offers."
    ],
    "fitted-q-iteration": [
      "Fitted Q-iteration",
      "method",
      "Fits Q-learning targets over a fixed batch of experience using supervised regression."
    ],
    "rl-thermal-soaring": [
      "Reinforcement learning for thermal soaring",
      "experiment",
      "Learns glider control in a simulated atmosphere with rising thermals and turbulence."
    ],
    "alphazero": [
      "AlphaZero",
      "system",
      "Later self-play system evaluated across Go, chess and shogi under their game rules."
    ],
    "backgammon-environment": [
      "Backgammon as a decision task",
      "environment",
      "A stochastic, fully observable board game with dice-dependent actions and terminal outcomes."
    ],
    "rl-td-gammon-board-encoder": [
      "TD-Gammon 198-input encoder",
      "implementation",
      "Represents positions through piece counts, bar and borne-off counts, and side to move."
    ],
    "rl-watson-wager-risk": [
      "Watson wager downside control",
      "rule",
      "Penalizes spread between possible afterstate values and prevents bets exceeding a downside limit."
    ],
    "dram-row-locality": [
      "DRAM row locality",
      "concept",
      "Consecutive requests to an open memory row avoid additional precharge and activation."
    ],
    "rl-atari-learning-environment": [
      "Atari Arcade Learning Environment",
      "environment",
      "An emulator-based interface for evaluating learning agents across Atari games."
    ],
    "rl-dqn-frame-stack": [
      "DQN luminance frame stack",
      "implementation",
      "Reduces a stream of Atari video frames to a stack of four 84-by-84 luminance images."
    ],
    "go-board-environment": [
      "Go board decision task",
      "environment",
      "Alternating placement of black and white stones on a grid with capture through loss of liberties and terminal area comparison."
    ],
    "alphago-training-pipeline": [
      "AlphaGo network training pipeline",
      "process",
      "Pretrains supervised move predictors, improves a policy with self-play, and trains a value network on resulting game outcomes."
    ],
    "alphago-leaf-evaluation-comparison": [
      "AlphaGo leaf evaluation comparison",
      "experiment",
      "Ablates the learned value and rollout portions of AlphaGo's leaf evaluator."
    ],
    "rl-thermal-soaring-state-aggregation": [
      "Thermal soaring state aggregation",
      "implementation",
      "Discretizes local airflow, torque, and temperature measurements for the simulated glider."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-case-studies",
      "description",
      [
        "r01",
        "r03",
        "r04"
      ]
    ],
    [
      "td-gammon",
      "applies",
      "td-lambda",
      "reported",
      [
        "r32",
        "r35",
        "r36",
        "r37",
        "r49",
        "r50",
        "r56"
      ]
    ],
    [
      "td-gammon",
      "uses",
      "rl-self-play",
      "reported",
      [
        "r64",
        "r65",
        "r66"
      ],
      {
        "versions": "0.0 learned from game encodings and self-play; 1.0 added specialized features without substituting the learning procedure."
      }
    ],
    [
      "td-gammon",
      "uses",
      "decision-time-planning",
      "reported",
      [
        "r65",
        "r66"
      ],
      {
        "scope": "2.0 and 2.1 added selective two-ply search; 3.0 and 3.1 added selective three-ply search to move selection."
      }
    ],
    [
      "rl-td-gammon-tournament",
      "evaluates",
      "td-gammon",
      "reported",
      [
        "r67",
        "r68",
        "r69",
        "r70",
        "r72",
        "r73",
        "r74"
      ]
    ],
    [
      "samuel-checkers",
      "uses",
      "rl-minimax-search",
      "reported",
      [
        "r75",
        "r83",
        "r91"
      ]
    ],
    [
      "samuel-checkers",
      "uses",
      "temporal-difference-learning",
      "reported",
      [
        "r84",
        "r85",
        "r92",
        "r93",
        "r94",
        "r97"
      ],
      {
        "scope": "An early precursor that backed up its own estimates and fixed a feature weight, with limitations discussed by the authors."
      }
    ],
    [
      "watson-daily-double",
      "uses",
      "rl-action-value",
      "reported",
      [
        "r98",
        "r99",
        "r100",
        "r106",
        "r107"
      ],
      {
        "metric": "Estimated probability of winning the game for each legal bet."
      }
    ],
    [
      "watson-daily-double",
      "uses",
      "rl-afterstate",
      "reported",
      [
        "r106",
        "r107",
        "r108"
      ]
    ],
    [
      "watson-daily-double",
      "uses",
      "watson-opponent-model",
      "reported",
      [
        "r116",
        "r117",
        "r118"
      ],
      {
        "training_models": "Average contestant, champion based on top 100, grand champion based on top 10; nearly 300,000 archived clues."
      }
    ],
    [
      "rl-dram-scheduler",
      "implements",
      "finite-markov-decision-process",
      "reported",
      [
        "r124",
        "r125",
        "r126",
        "r132",
        "r133",
        "r134",
        "r136",
        "r139",
        "r140"
      ]
    ],
    [
      "rl-dram-scheduler",
      "applies",
      "sarsa",
      "reported",
      [
        "r141",
        "r148"
      ]
    ],
    [
      "rl-dram-scheduler",
      "uses",
      "rl-tile-coding",
      "reported",
      [
        "r141",
        "r148"
      ]
    ],
    [
      "rl-dram-benchmark",
      "evaluates",
      "rl-dram-scheduler",
      "reported",
      [
        "r149",
        "r150",
        "r151",
        "r154",
        "r155"
      ],
      {
        "metric": "Inverse execution time normalized to FR-FCFS",
        "comparison": "In-order scheduler, FR-FCFS, RL scheduler, and optimistic upper bound",
        "scope": "Simulation across nine applications."
      }
    ],
    [
      "deep-q-network",
      "subtype_of",
      "q-learning",
      "reported",
      [
        "r156",
        "r157",
        "r162",
        "r163",
        "r176",
        "r177",
        "r178"
      ]
    ],
    [
      "deep-q-network",
      "uses",
      "rl-experience-replay",
      "reported",
      [
        "r191",
        "r192",
        "r193"
      ],
      {
        "transition": "(state, action, reward, successor state)",
        "sampling": "Uniform mini-batches of stored transitions break the immediate sequence of training updates."
      }
    ],
    [
      "deep-q-network",
      "uses",
      "rl-frozen-target-network",
      "reported",
      [
        "r194",
        "r195"
      ],
      {
        "cadence": "Copy the online weights after every C updates and use the copy for targets while the online weights continue learning."
      }
    ],
    [
      "deep-q-network",
      "has_constraint",
      {
        "value": "Clip the TD update error to [−1,1].",
        "datatype": "text"
      },
      "reported",
      [
        "r202"
      ]
    ],
    [
      "rl-atari-ablation",
      "evaluates",
      "deep-q-network",
      "observation",
      [
        "r168",
        "r169",
        "r170",
        "r205",
        "r206"
      ],
      {
        "scope": "Fifty million frames per game in main evaluation. On five games, replay and target networks each helped, with greater gains together. Deep convolutional features improved all five in the reported comparison."
      }
    ],
    [
      "alphago",
      "uses",
      "alphago-apv-mcts",
      "reported",
      [
        "r212",
        "r223",
        "r228",
        "r229",
        "r230",
        "r238",
        "r254"
      ]
    ],
    [
      "alphago-apv-mcts",
      "subtype_of",
      "monte-carlo-tree-search",
      "definition",
      [
        "r228",
        "r229",
        "r230"
      ],
      {
        "expansion": "Learned supervised priors",
        "leaf_evaluation": "Mix Monte Carlo rollout return and value network output."
      }
    ],
    [
      "alphago",
      "uses",
      "supervised-learning",
      "reported",
      [
        "r229",
        "r254",
        "r255",
        "r256",
        "r262"
      ],
      {
        "scope": "Use human moves for supervised policy training."
      }
    ],
    [
      "alphago",
      "uses",
      "monte-carlo-rl",
      "reported",
      [
        "r260",
        "r261"
      ],
      {
        "scope": "Evaluate the reinforcement-learned policy using outcomes and sparsely sampled positions from self-play."
      }
    ],
    [
      "alphago",
      "has_value",
      {
        "value": "5–0 against Fan Hui; 4–1 against Lee Sedol with a similar version",
        "datatype": "text"
      },
      "reported",
      [
        "r212"
      ]
    ],
    [
      "alphago-zero",
      "uses",
      "alphago-zero-learning-loop",
      "definition",
      [
        "r271",
        "r280",
        "r281",
        "r282",
        "r285",
        "r286",
        "r287",
        "r283"
      ]
    ],
    [
      "alphago-zero-learning-loop",
      "has_step",
      "alphago-zero-search",
      "description",
      [
        "r280",
        "r283"
      ]
    ],
    [
      "alphago-zero-learning-loop",
      "has_step",
      "alphago-zero-generate",
      "description",
      [
        "r280",
        "r283"
      ]
    ],
    [
      "alphago-zero-learning-loop",
      "has_step",
      "alphago-zero-train",
      "description",
      [
        "r280",
        "r286",
        "r287",
        "r283"
      ]
    ],
    [
      "alphago-zero-learning-loop",
      "has_step",
      "alphago-zero-select",
      "description",
      [
        "r287"
      ]
    ],
    [
      "alphago-zero-search",
      "invokes",
      "monte-carlo-tree-search",
      "description",
      [
        "r280"
      ]
    ],
    [
      "alphago-zero-search",
      "precedes",
      "alphago-zero-generate",
      "description",
      [
        "r280"
      ],
      {
        "workflow": "alphago-zero-learning-loop"
      }
    ],
    [
      "alphago-zero-generate",
      "repeats",
      "alphago-zero-search",
      "description",
      [
        "r280"
      ],
      {
        "workflow": "alphago-zero-learning-loop",
        "condition": "Continue the game until terminal."
      }
    ],
    [
      "alphago-zero-generate",
      "precedes",
      "alphago-zero-train",
      "description",
      [
        "r280",
        "r287"
      ],
      {
        "workflow": "alphago-zero-learning-loop"
      }
    ],
    [
      "alphago-zero-train",
      "branches_to",
      "alphago-zero-select",
      "description",
      [
        "r287"
      ],
      {
        "workflow": "alphago-zero-learning-loop",
        "condition": "At a 1,000-training-step checkpoint in the cited configuration."
      }
    ],
    [
      "alphago-zero-select",
      "repeats",
      "alphago-zero-search",
      "description",
      [
        "r287"
      ],
      {
        "workflow": "alphago-zero-learning-loop",
        "condition": "Continue self-play with the accepted policy or previous incumbent."
      }
    ],
    [
      "alphago-zero",
      "has_value",
      {
        "value": 89,
        "datatype": "integer",
        "unit": "wins in 100 games"
      },
      "reported",
      [
        "r293"
      ],
      {
        "opponent": "AlphaGo Master",
        "scope": "Larger-network AlphaGo Zero after more training."
      }
    ],
    [
      "rl-personalized-offers",
      "uses",
      "fitted-q-iteration",
      "reported",
      [
        "r304",
        "r305",
        "r306",
        "r311",
        "r314"
      ]
    ],
    [
      "fitted-q-iteration",
      "uses",
      "supervised-learning",
      "definition",
      [
        "r314"
      ],
      {
        "setup": "Fixed batch data and repeated regression of Q-learning targets."
      }
    ],
    [
      "rl-personalized-offers",
      "has_metric",
      "click-through-rate",
      "description",
      [
        "r312",
        "r320",
        "r324",
        "r325"
      ],
      {
        "result": "Greedy optimization performed best on CTR in the reported evaluation."
      }
    ],
    [
      "rl-personalized-offers",
      "has_metric",
      "rl-user-lifetime-value",
      "description",
      [
        "r320",
        "r324",
        "r325"
      ],
      {
        "result": "LTV optimization performed best on the LTV metric in off-policy evaluation."
      }
    ],
    [
      "rl-thermal-soaring",
      "uses",
      "rl-sample-model",
      "reported",
      [
        "r326",
        "r327",
        "r331",
        "r344",
        "r345"
      ]
    ],
    [
      "rl-thermal-soaring",
      "applies",
      "sarsa",
      "reported",
      [
        "r350",
        "r351",
        "r356",
        "r362",
        "r363",
        "r364",
        "r368"
      ],
      {
        "learning": "Softmax action selection and aggregated features. Dense reward used wind velocity and acceleration. Reported maximum altitude gain at γ=0.99."
      }
    ],
    [
      "rl-td-gammon-tournament",
      "has_value",
      {
        "value": 300000,
        "datatype": "integer",
        "unit": "training games"
      },
      "reported",
      [
        "r68",
        "r69",
        "r70"
      ],
      {
        "version": "0.0",
        "hidden_units": 40,
        "opponent": "Other programs",
        "result": "Tied for best"
      }
    ],
    [
      "rl-td-gammon-tournament",
      "has_value",
      {
        "value": 300000,
        "datatype": "integer",
        "unit": "training games"
      },
      "reported",
      [
        "r68",
        "r69",
        "r70"
      ],
      {
        "version": "1.0",
        "hidden_units": 80,
        "opponent": "Robertie, Magriel and others",
        "result": "−13 points in 51 games"
      }
    ],
    [
      "rl-td-gammon-tournament",
      "has_value",
      {
        "value": 800000,
        "datatype": "integer",
        "unit": "training games"
      },
      "reported",
      [
        "r68",
        "r69",
        "r70"
      ],
      {
        "version": "2.0",
        "hidden_units": 40,
        "opponent": "Various grandmasters",
        "result": "−7 points in 38 games"
      }
    ],
    [
      "rl-td-gammon-tournament",
      "has_value",
      {
        "value": 1500000,
        "datatype": "integer",
        "unit": "training games"
      },
      "reported",
      [
        "r68",
        "r69",
        "r70"
      ],
      {
        "version": "2.1",
        "hidden_units": 80,
        "opponent": "Robertie",
        "result": "−1 point in 40 games"
      }
    ],
    [
      "rl-td-gammon-tournament",
      "has_value",
      {
        "value": 1500000,
        "datatype": "integer",
        "unit": "training games"
      },
      "reported",
      [
        "r68",
        "r69",
        "r70"
      ],
      {
        "version": "3.0",
        "hidden_units": 80,
        "opponent": "Kazaros",
        "result": "+6 points in 20 games"
      }
    ],
    [
      "td-gammon",
      "has_value",
      {
        "value": 160,
        "datatype": "integer",
        "unit": "hidden units"
      },
      "reported",
      [
        "r66"
      ],
      {
        "versions": "3.0 and 3.1 in the body text",
        "scope": "For 3.0 the same page's Table 16.1 instead lists 80; the discrepancy is retained."
      }
    ],
    [
      "td-gammon",
      "uses",
      "rl-afterstate",
      "reported",
      [
        "r15",
        "r16",
        "r17",
        "r58",
        "r59",
        "r60",
        "r61"
      ],
      {
        "mechanism": "Score candidate afterstates following the current dice choice; terminal wins supply the reward."
      }
    ],
    [
      "samuel-checkers",
      "compares",
      "td-gammon",
      "reported",
      [
        "r76",
        "r77",
        "r78",
        "r79",
        "r80"
      ],
      {
        "scope": "Historical precursor using learned evaluation and lookahead search."
      }
    ],
    [
      "alphago-zero-learning-loop",
      "uses",
      "rl-self-play",
      "reported",
      [
        "r271",
        "r280",
        "r287",
        "r288",
        "r289",
        "r290"
      ],
      {
        "reported_training_runs": "4.9 million games for the smaller run, and 29 million games for the larger later evaluation."
      }
    ],
    [
      "alphazero",
      "uses",
      "rl-self-play",
      "reported",
      [
        "r297"
      ],
      {
        "scope": "Extension across Go, chess, and shogi cited by the authors."
      }
    ],
    [
      "rl-personalized-offers",
      "compares",
      "contextual-bandit",
      "reported",
      [
        "r299",
        "r300",
        "r307",
        "r308",
        "r313",
        "r315"
      ],
      {
        "distinction": "Greedy immediate click objective resembles contextual bandits. FQI targets repeated visits and longer-term effects."
      }
    ],
    [
      "rl-thermal-soaring",
      "instance_of",
      "continuing-rl-task",
      "reported",
      [
        "r328",
        "r346",
        "r357",
        "r358",
        "r369",
        "r371"
      ],
      {
        "scope": "Simulated training used time-limited runs, with continuing control modeled through discounting. The book also cites a later field application."
      }
    ],
    [
      "td-gammon",
      "runs_in",
      "backgammon-environment",
      "reported",
      [
        "r05",
        "r06",
        "r08",
        "r09",
        "r10",
        "r11",
        "r12",
        "r13",
        "r14",
        "r15",
        "r16",
        "r18"
      ],
      {
        "scope": "Fifteen pieces per player, 24 board points. The dice and both players’ moves determine position transitions. Opposing routes, blocking and hitting affect choices."
      }
    ],
    [
      "td-gammon",
      "uses",
      "rl-td-gammon-board-encoder",
      "reported",
      [
        "r32",
        "r34",
        "r35",
        "r36",
        "r37"
      ],
      {
        "features": "Four units per side per point: first piece, at least two, at least three, and (n−3)/2 beyond three. Plus count on bar over two, count borne off over 15, and indicators of side to play."
      }
    ],
    [
      "td-gammon",
      "uses",
      "rl-neural-function-approximation",
      "reported",
      [
        "r20",
        "r21",
        "r22",
        "r23",
        "r24",
        "r25",
        "r26",
        "r27",
        "r28",
        "r29",
        "r30",
        "r31",
        "r33",
        "r34",
        "r35",
        "r38",
        "r39",
        "r41",
        "r49"
      ],
      {
        "figure": "16.1",
        "architecture": "198 inputs pass to sigmoid hidden units and a win-probability estimate. A finite terminal result supplies the training reward and TD differences adjust shared weights."
      }
    ],
    [
      "samuel-checkers",
      "uses",
      "rl-minimax-search",
      "illustration",
      [
        "r88",
        "r89",
        "r90",
        "r91",
        "r95"
      ],
      {
        "figure": "16.2",
        "scope": "Back up the outcome of a hypothetical lookahead branch to a position encountered earlier in actual play."
      }
    ],
    [
      "watson-daily-double",
      "has_constraint",
      {
        "value": "A Daily Double wager is selected before the clue, and correct and incorrect responses add or subtract the bet.",
        "datatype": "text"
      },
      "description",
      [
        "r101",
        "r105"
      ],
      {
        "scope": "The rules are as described in the book. Final Jeopardy uses sealed wagers and simultaneous responses."
      }
    ],
    [
      "watson-daily-double",
      "uses",
      "rl-watson-wager-risk",
      "reported",
      [
        "r112",
        "r113",
        "r119",
        "r120",
        "r123"
      ],
      {
        "mechanism": "Subtract a fraction of the variation in correct/incorrect afterstate estimates and reject bets putting the worse afterstate below a floor."
      }
    ],
    [
      "rl-dram-scheduler",
      "uses",
      "dram-row-locality",
      "description",
      [
        "r127",
        "r128",
        "r129",
        "r134",
        "r135",
        "r136",
        "r137"
      ],
      {
        "components": "DRAM stores bits in cells requiring refresh. Activate opens a row into the buffer; read/write can reuse the open row. The controller acts on a transaction queue under timing constraints."
      }
    ],
    [
      "rl-dram-scheduler",
      "has_constraint",
      {
        "value": "Feasible commands depend on resources and timing beyond the transaction features used to estimate value.",
        "datatype": "text"
      },
      "description",
      [
        "r142",
        "r143",
        "r144",
        "r145"
      ],
      {
        "settings": "Six integer state features, 32 hashed tilings × 256 16-bit action-value entries; ε=.05. Two five-stage pipelines calculated and compared action values in the proposed hardware."
      }
    ],
    [
      "rl-dram-benchmark",
      "has_value",
      {
        "value": 19,
        "datatype": "integer",
        "unit": "percent average improvement"
      },
      "reported",
      [
        "r149",
        "r151",
        "r152"
      ],
      {
        "baseline": "FR-FCFS",
        "range": "7–33% on nine simulated workloads",
        "metric": "Normalized inverse execution time",
        "upper_bound": "The controller closed 27% of the gap to the unconstrained upper bound."
      }
    ],
    [
      "deep-q-network",
      "runs_in",
      "rl-atari-learning-environment",
      "reported",
      [
        "r158",
        "r161",
        "r164",
        "r165",
        "r169",
        "r170",
        "r173"
      ],
      {
        "scope": "Separate training per title with common architecture and preprocessing, average score over 30 sessions ending by five minutes; comparison to human tester, random actions and prior algorithm."
      }
    ],
    [
      "deep-q-network",
      "uses",
      "rl-dqn-frame-stack",
      "reported",
      [
        "r171",
        "r172",
        "r173"
      ],
      {
        "input": "Original frames 210×160 pixels, 128 colors, 60 Hz. Four 84×84 luminance images give 84×84×4 input, improving state information without ensuring observability."
      }
    ],
    [
      "td-gammon",
      "has_value",
      {
        "value": "h(j)=σ(Σᵢwᵢⱼxᵢ); δₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); zₜ=γλzₜ₋₁+∇v̂(Sₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r41",
        "r42",
        "r43",
        "r44",
        "r45",
        "r46",
        "r47",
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
        "r62"
      ],
      {
        "equation": "16.1 and adjacent network/trace rules",
        "scope": "Backpropagation gives gradients. γ=1 and intermediate reward is zero for most moves."
      }
    ],
    [
      "watson-daily-double",
      "has_value",
      {
        "value": "q̂(s,bet)=p_DD v̂(S_W+bet,…)+(1−p_DD)v̂(S_W−bet,…)",
        "datatype": "math"
      },
      "definition",
      [
        "r109",
        "r110",
        "r111",
        "r112",
        "r113"
      ],
      {
        "equation": "16.2",
        "scope": "Confidence p_DD estimated from historical accuracy conditional on prior right and wrong answers in the category."
      }
    ],
    [
      "deep-q-network",
      "uses",
      "rl-reward-signal",
      "reported",
      [
        "r179",
        "r180",
        "r187",
        "r188"
      ],
      {
        "settings": "Reward is sign of score change; actions selected ε-greedily with decaying ε. Emulator response updates the four-frame stack, and backpropagation adjusts the estimate for the selected action."
      }
    ],
    [
      "alphago",
      "runs_in",
      "go-board-environment",
      "reported",
      [
        "r207",
        "r208",
        "r209",
        "r216",
        "r217",
        "r218",
        "r220",
        "r221",
        "r225"
      ],
      {
        "rules": "19×19 grid, area objective, capture when the opposing group has no empty adjacent liberties. Figure 16.5 shows two outcomes depending on who plays at X."
      }
    ],
    [
      "go-board-environment",
      "has_value",
      {
        "value": "About 250 choices per position and 150 moves per game versus about 35 and 80 in chess",
        "datatype": "text"
      },
      "reported",
      [
        "r222",
        "r223",
        "r224"
      ],
      {
        "scope": "The book emphasizes the difficulty of evaluating positions for truncated search, in addition to size."
      }
    ],
    [
      "alphago",
      "compares",
      "alphago-zero",
      "reported",
      [
        "r213",
        "r214",
        "r215",
        "r269",
        "r272",
        "r273",
        "r274",
        "r275",
        "r276",
        "r277",
        "r294",
        "r295",
        "r296"
      ],
      {
        "distinction": "The Zero variant learns from a shared two-head network and search-guided self-play without human examples. Its simulations stop at leaves, whose estimates replace full rollouts. The earlier pipeline trains separate models before MCTS live play."
      }
    ],
    [
      "alphago-apv-mcts",
      "uses",
      "rl-rollout-planning",
      "reported",
      [
        "r232",
        "r233",
        "r234",
        "r237"
      ],
      {
        "scope": "A fast policy simulates beyond the leaf, and a separately learned value approximator also estimates it. At the root choose the most visited edge."
      }
    ],
    [
      "alphago",
      "uses",
      "alphago-training-pipeline",
      "reported",
      [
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
        "r257",
        "r258"
      ],
      {
        "dataflow": "Human positions train rollout and supervised policy networks. Policy gradient and self-play improve the policy; game positions and outcomes fit the value network by Monte Carlo evaluation. Supervised accuracy was 57% versus 44.4% cited prior work."
      }
    ],
    [
      "alphago-leaf-evaluation-comparison",
      "evaluates",
      "alphago-apv-mcts",
      "observation",
      [
        "r263",
        "r264",
        "r265",
        "r268"
      ],
      {
        "result": "Value only beat rollout only, and their half-and-half mixture played best. The supervised prior played better than the trained RL prior during expansion against human opponents in their reported comparison."
      }
    ],
    [
      "rl-personalized-offers",
      "uses",
      "rl-user-lifetime-value",
      "description",
      [
        "r301",
        "r323"
      ],
      {
        "distinction": "Reward per visitor reflects repeat engagement; a per-visit metric can favor a different policy."
      }
    ],
    [
      "rl-thermal-soaring",
      "uses",
      "rl-thermal-soaring-state-aggregation",
      "reported",
      [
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
        "r349"
      ],
      {
        "setup": "Simulated turbulent one-kilometer cube, action choices changing bank and angle of attack independently, nine joint choices, measurements binned into positive high, negative high or small."
      }
    ],
    [
      "rl-thermal-soaring",
      "has_value",
      {
        "value": "Post-learning spiral gains height; pre-learning sample descends",
        "datatype": "text"
      },
      "reported",
      [
        "r362",
        "r365",
        "r367",
        "r370"
      ],
      {
        "scope": "Representative trajectories from the same starting point at shifted altitude scales. Vertical acceleration and differential lift/torque informed the learned policies and the comparison to bird behavior."
      }
    ],
    [
      "deep-q-network",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+α[Rₜ₊₁+γ maxₐq̂(Sₜ₊₁,a,wₜ)−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r179",
        "r180",
        "r181",
        "r182",
        "r183",
        "r184",
        "r185",
        "r186",
        "r187",
        "r188"
      ],
      {
        "equation": "16.3",
        "scope": "Base semi-gradient Q-learning update before replay and target freezing."
      }
    ],
    [
      "rl-frozen-target-network",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+α[Rₜ₊₁+γ maxₐq̃(Sₜ₊₁,a)−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r194",
        "r195",
        "r196",
        "r197",
        "r198",
        "r199",
        "r200",
        "r201",
        "r202"
      ],
      {
        "scope": "q̃ uses a fixed copy within a block of C updates."
      }
    ],
    [
      "alphago-apv-mcts",
      "has_value",
      {
        "value": "v(s)=(1−η)v_θ(s)+ηG",
        "datatype": "math"
      },
      "definition",
      [
        "r228",
        "r229",
        "r230",
        "r231",
        "r232",
        "r233",
        "r234"
      ],
      {
        "equation": "16.4",
        "scope": "G is the rollout return at the selected leaf."
      }
    ],
    [
      "click-through-rate",
      "has_value",
      {
        "value": "CTR = number of clicks / number of visits",
        "datatype": "math"
      },
      "definition",
      [
        "r315",
        "r316",
        "r317",
        "r318",
        "r319",
        "r321",
        "r324",
        "r329"
      ],
      {
        "scope": "The case study's definition. Figure 16.8 illustrates six clicks in 17 visits (approximately 0.35)."
      }
    ],
    [
      "rl-user-lifetime-value",
      "has_value",
      {
        "value": "LTV = number of clicks / number of visitors",
        "datatype": "math"
      },
      "definition",
      [
        "r315",
        "r316",
        "r317",
        "r318",
        "r319",
        "r321",
        "r324",
        "r329"
      ],
      {
        "scope": "The case study's definition. Figure 16.8 illustrates six clicks from four visitors (1.5)."
      }
    ],
    [
      "rl-thermal-soaring",
      "has_value",
      {
        "value": "h(s,a,θ)=[q̂(s,a,θ)−min_b q̂(s,b,θ)]/[τ(max_b q̂(s,b,θ)−min_b q̂(s,b,θ))]",
        "datatype": "math"
      },
      "definition",
      [
        "r351",
        "r352",
        "r353",
        "r354",
        "r355",
        "r356",
        "r357",
        "r358",
        "r359",
        "r360"
      ],
      {
        "scope": "Softmax preference uses normalized action values where the range is nonzero. The reported temperature is annealed from 2.0 to 0.2; α=.1 and γ=.98 for training."
      }
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Chapter title."
    ],
    "r07": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r19": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r40": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r63": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r71": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r81": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r82": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r86": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r87": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r96": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r102": [
      "metadata",
      "Trademark footnotes and rules. Game mechanics are represented in the surrounding claims."
    ],
    "r103": [
      "metadata",
      "Trademark footnotes and rules. Game mechanics are represented in the surrounding claims."
    ],
    "r104": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r114": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r115": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r121": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r122": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r130": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r131": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r138": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r146": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r147": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r153": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r159": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r160": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r166": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r167": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r174": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r175": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r189": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r190": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r203": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r204": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r210": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r211": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r219": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r226": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r227": [
      "navigation",
      "Case-study subsection heading."
    ],
    "r235": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r236": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r259": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r266": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r267": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r270": [
      "navigation",
      "Case-study subsection heading."
    ],
    "r278": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r279": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r284": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r291": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r292": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r298": [
      "navigation",
      "Case-study subsection heading."
    ],
    "r302": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r303": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r309": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r310": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r322": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r330": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r348": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r361": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r366": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r372": [
      "metadata",
      "The graphics layer contains the running rule and a separator over the note about the field experiment."
    ],
    "r373": [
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
  "raw_sha256": "e214940e024ab7b6a47dc9bd2b1f0bed66de75949c9b4a10419feab152bf46b2",
  "summary_sha256": "36ac68e9562d70ead1674cd33a21bb6621ecf6805f82340faf05de47813e69c9"
}
-->
