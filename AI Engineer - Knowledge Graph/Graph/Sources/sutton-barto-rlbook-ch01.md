---
type: kg-source
kg_id: sutton-barto-rlbook-ch01
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 6ebaefa9a8cbcc8c8a280f18c8206bab1f1792ae6c9ec50945c7a0c81a66687d
summary_sha256: cb428eb6f32c8cad2f78c52e3e2318c6487706146bf1be0bd6d96f45fbd73c57
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-environments"]
source_url: null
published: "2018"
---
# Sutton and Barto · Introduction (PDF 23–44)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH01 Introduction|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=23|PDF pages 23–44]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] · description · [[#Evidence r01|r01]] [[#Evidence r02|r02]] ^a-8e54fd27052a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · definition · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r06|r06]] [[#Evidence r08|r08]] [[#Evidence r142|r142]] ^a-bccb45731fa1
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/markov-decision-process|Markov decision process]] · description · scope = The book uses the optimal control of incompletely known MDPs to formalize the problem. · [[#Evidence r09|r09]] [[#Evidence r143|r143]] ^a-77ccc62a71ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · definition · exploitation = Choose actions estimated to pay well. · exploration = Try actions to learn whether they pay better. · [[#Evidence r16|r16]] ^a-605d775b09d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-learning-agent|Reinforcement learning decision-making agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment|Reinforcement learning environment]] · description · [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r23|r23]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r41|r41]] ^a-599683f605d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-learning-agent|Reinforcement learning decision-making agent]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-68a90fb0f43d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · definition · [[#Evidence r44|r44]] [[#Evidence r54|r54]] ^a-360cc482f9d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · definition · [[#Evidence r06|r06]] [[#Evidence r45|r45]] ^a-b575e3748e60
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r51|r51]] [[#Evidence r144|r144]] ^a-16d3c06fe3c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state|State]] · definition · [[#Evidence r54|r54]] ^a-368c012fb2fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-based|Model-based reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · definition · [[#Evidence r52|r52]] [[#Evidence r130|r130]] ^a-ea36cb82708d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-free|Model-free reinforcement learning]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · definition · [[#Evidence r131|r131]] ^a-9993546f0470
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-based|Model-based reinforcement learning]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · definition · [[#Evidence r52|r52]] ^a-34857f2c1ff5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · illustration · scope = A fixed opponent gives a simple setting for learning through interaction. · [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r66|r66]] [[#Evidence r70|r70]] [[#Evidence r122|r122]] ^a-362816208068
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-board|Tic-tac-toe board]] · illustration · [[#Evidence r66|r66]] [[#Evidence r67|r67]] ^a-67af0d56c46f
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] · illustration · [[#Evidence r72|r72]] [[#Evidence r121|r121]] ^a-5792bfef289a
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · illustration · [[#Evidence r73|r73]] [[#Evidence r110|r110]] ^a-7ca1a7b10cae
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · illustration · [[#Evidence r74|r74]] [[#Evidence r110|r110]] [[#Evidence r117|r117]] ^a-7dae9953471b
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] **has value** V(S) ← V(S) + α[V(S′) − V(S)] · illustration · conditions = One update over successive visited positions after greedy, non-exploratory moves in the example. · [[#Evidence r74|r74]] [[#Evidence r117|r117]] ^a-80a7e2e2187c
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · illustration · scope = Lookahead of the player's own legal moves is available. It does not require a model of the opponent. · [[#Evidence r130|r130]] ^a-3007473f48fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] · description · [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r149|r149]] ^a-e99671c2d060
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thorndike-law-of-effect|Thorndike's law of effect]] · reported · [[#Evidence r150|r150]] [[#Evidence r164|r164]] ^a-bffcef61b01e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/menace-tic-tac-toe|MENACE tic-tac-toe learning machine]] · reported · [[#Evidence r181|r181]] ^a-e409ad393a24
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · description · [[#Evidence r193|r193]] [[#Evidence r200|r200]] ^a-a8048c7bda39
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-init|Seed tic-tac-toe state values]] · illustration · [[#Evidence r72|r72]] ^a-6011724178c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] · illustration · [[#Evidence r73|r73]] ^a-e30cc6bf6619
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] · illustration · [[#Evidence r74|r74]] ^a-09598b006250
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-end|End game at a terminal outcome]] · illustration · [[#Evidence r66|r66]] ^a-8f0af9754ad3
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-init|Seed tic-tac-toe state values]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · [[#Evidence r72|r72]] [[#Evidence r73|r73]] ^a-86d12438a21d
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = Greedy move supplies the next state prediction. · [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r110|r110]] ^a-77ff50cf7f0a
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = Continue playing before a terminal outcome. · [[#Evidence r73|r73]] [[#Evidence r74|r74]] ^a-d9ff11082b12
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-pick|Select the next game move]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-end|End game at a terminal outcome]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · condition = The game reaches a terminal win or draw. · [[#Evidence r66|r66]] ^a-a87df1960c39
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-learning|Supervised learning]] · description · distinction = A supervisor provides labeled behavior. In interactive learning experience must be gathered under the learner’s behavior. · [[#Evidence r10|r10]] ^a-0a342c9aebd6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/unsupervised-learning|Unsupervised learning]] · description · distinction = RL maximizes a reward signal while unsupervised learning searches for hidden structure. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-8b696b5853b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-evolutionary-policy-search|Evolutionary search over policies]] · description · scope = Can solve some reinforcement learning problems by evaluating static candidate policies; the book focuses on learning from interaction. · [[#Evidence r55|r55]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] ^a-53be0858fb1d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-evolutionary-policy-search|Evolutionary search over policies]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · description · feedback = Aggregate reward per policy over extended interactions · [[#Evidence r55|r55]] [[#Evidence r71|r71]] ^a-57fbe838f8f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-optimal-policy|Optimal policy for a finite MDP]] · reported · condition = Fixed opponent and appropriately reduced step size · scope = Optimal against that opponent, with possible exploratory actions during learning · [[#Evidence r118|r118]] ^a-9a7eced31e31
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **has constraint** Keep the step size nonzero to track gradual opponent changes. · description · scope = A nonvanishing step size allows tracking when the opponent slowly changes. · [[#Evidence r118|r118]] ^a-2d2b3f55ec1e
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · reported · [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r204|r204]] ^a-1d641d495327
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] · reported · [[#Evidence r124|r124]] [[#Evidence r125|r125]] ^a-a044d6d2dfa5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · description · example = Backgammon has approximately 10²⁰ states · [[#Evidence r125|r125]] [[#Evidence r128|r128]] ^a-2f01fb61f5f0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-learning|Supervised learning]] · description · scope = A supervised learner can fit a value approximator to the experience collected by the RL system. · [[#Evidence r128|r128]] ^a-ca5566627b2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-hierarchical-actions|Hierarchical reinforcement learning actions]] · description · [[#Evidence r132|r132]] ^a-d2dd5ae61bb8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-turing-pleasure-pain|Turing's pleasure-pain system]] · reported · year = 1948 · [[#Evidence r166|r166]] [[#Evidence r167|r167]] ^a-53cfd77cbff7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-temporal-credit-assignment|Temporal credit assignment]] · reported · attribution = Minsky’s 1961 paper discussed assigning credit for outcomes across sequences of decisions. · [[#Evidence r174|r174]] ^a-657c09e138ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-secondary-reinforcement|Secondary reinforcement]] · reported · [[#Evidence r193|r193]] ^a-f906d1a6eb81
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-secondary-reinforcement|Secondary reinforcement]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · reported · scope = Historical influence discussed by the authors, including Minsky and Arthur Samuel. · [[#Evidence r193|r193]] ^a-f8086d2e64e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · reported · attribution = The authors cite Ian Witten’s published adaptive controller as an early tabular TD(0) algorithm. · publication year = 1977 · [[#Evidence r201|r201]] [[#Evidence r202|r202]] ^a-90bd289cc45b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · reported · attribution = Chris Watkins · year = 1989 · scope = Combined temporal-difference learning, trial and error, and optimal control. · [[#Evidence r203|r203]] [[#Evidence r204|r204]] ^a-bd691df4a55d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-intro-applications|Introductory examples of sequential behavior]] · description · [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] ^a-f07af43ac4cd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-intro-applications|Introductory examples of sequential behavior]] **has value** Chess: combine lookahead with position evaluation. Process control: optimize yield, cost and quality against marginal costs. A mobile robot trades continued collection against recharging. Breakfast preparation illustrates interdependent goals and conditional actions. · illustration · scope = The gazelle example illustrates how quickly coordinated action can emerge. · [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] ^a-99fd5b4f89f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-introduction|Sutton and Barto Chapter 1 introduction]] **has value** Reinforcement learning is a goal-directed learning problem linked to AI, statistics, optimization and animal behavior. · description · scope = It applies in adversarial or single-agent settings, and prior knowledge can be encoded in the learning system. · [[#Evidence r13|r13]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r123|r123]] [[#Evidence r129|r129]] ^a-b0a01d03bd4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] · illustration · figure = 1.1 · legend = Solid edges are chosen moves, dashed alternatives, and asterisks the current greedy move. The unmarked e move is exploratory, so its predecessor is not backed up by the described update. · [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r119|r119]] ^a-37263cdc714b
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-ttt-update|Update value toward successor]] **has value** V(Sₜ) ← V(Sₜ)+α[V(Sₜ₊₁)−V(Sₜ)] · definition · scope = Applies on the game's nonexploratory moves; the TD update shifts the preceding value toward the later estimate. · [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r213|r213]] ^a-71729a3207eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-ttt-exercises|Tic-tac-toe learning exercises]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · description · prompts = Compare self-play against a learning opponent, test when board symmetry is valid, consider all-greedy play, distinguish learning from exploratory moves, and propose alternative solutions. · [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] ^a-e171a85dbed7
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/optimal-control|Optimal control]] · reported · history = Bellman's dynamic programming, Howard's treatment of MDPs, and Watkins' integration of MDP and learning ideas. Cost grows quickly with state dimension. · [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] ^a-1a500794550b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-thorndike-law-of-effect|Thorndike's law of effect]] **has value** Consequences can strengthen or weaken the learned connection between a situation and a response. · reported · history = Morgan wrote about trial and error before Thorndike; the authors trace 'reinforcement' terminology to Pavlov's English translation. · [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r165|r165]] ^a-5783c35f3058
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-early-history|Early history of reinforcement learning]] **has value** Ross's maze machine, Walter's electromechanical models, and Farley and Clark's digital neural simulation · reported · scope = Early trial-and-error examples and subsequent shift toward supervised recognition. · [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r175|r175]] ^a-d07cc7e4bec1
- [[AI Engineer - Knowledge Graph/Graph/Entities/stella-learning-system|STeLLA]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · reported · history = The later monologue addressed hidden state; a leakback process redistributed reinforcement among earlier choices. · [[#Evidence r176|r176]] [[#Evidence r177|r177]] ^a-83b88eb38a69
- [[AI Engineer - Knowledge Graph/Graph/Entities/menace-tic-tac-toe|MENACE tic-tac-toe learning machine]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tic-tac-toe-board|Tic-tac-toe board]] · reported · scope = MENACE is an early machine that learns actions from tic-tac-toe board positions. · [[#Evidence r178|r178]] [[#Evidence r182|r182]] ^a-7d583d4db2bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/widrow-selective-bootstrap|Selective bootstrap adaptation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/least-mean-squares-rule|Least mean squares update]] · reported · history = Widrow, Gupta and Maitra (1973) described learning with a critic based on success and failure. · [[#Evidence r183|r183]] ^a-2ad94601d1a0
- [[AI Engineer - Knowledge Graph/Graph/Entities/learning-automata|Learning automata]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] · reported · scope = Parallel developments touched statistics, learning automata, psychology, and economic models. · [[#Evidence r184|r184]] [[#Evidence r187|r187]] ^a-7b15de8ae6b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/holland-classifier-systems|Holland's classifier systems]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-temporal-credit-assignment|Temporal credit assignment]] · reported · scope = Classifier systems extended selectional ideas to associative learning and rule-based credit assignment. · [[#Evidence r188|r188]] ^a-e567032b3897
- [[AI Engineer - Knowledge Graph/Graph/Entities/harry-klopf|A. Harry Klopf]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · reported · scope = The book distinguishes Samuel's approximate backup ideas, Klopf's trial-and-error and prediction work, and later formulations and dopamine connections. · [[#Evidence r189|r189]] [[#Evidence r192|r192]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r199|r199]] [[#Evidence r205|r205]] [[#Evidence r208|r208]] ^a-bf03ce942ed7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-intro-applications|Introductory examples of sequential behavior]] **has value** Agre (1988) inspired the breakfast example. Chapter 6 develops its tic-tac-toe temporal-difference method. · reported · scope = The same passage gives further textbook and survey references. · [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] ^a-98e26bbe4c00

## Coverage

- r01 · Raw 5–7 · PDF page 23 · book page 1 · b01 · [[#Evidence r01|evidence]] for [[#^a-8e54fd27052a|a-8e54fd27052a]]
- r02 · Raw 11–13 · PDF page 23 · book page 1 · b02 · [[#Evidence r02|evidence]] for [[#^a-8e54fd27052a|a-8e54fd27052a]]
- r03 · Raw 17–29 · PDF page 23 · book page 1 · b03 · [[#Evidence r03|evidence]] for [[#^a-bccb45731fa1|a-bccb45731fa1]]
- r04 · Raw 33–44 · PDF page 23 · book page 1 · b04 · [[#Evidence r04|evidence]] for [[#^a-bccb45731fa1|a-bccb45731fa1]]
- r05 · Raw 48–51 · PDF page 23 · book page 1 · b05 · navigation · Section, summary, or bibliography heading.
- r06 · Raw 55–63 · PDF page 23 · book page 1 · b06 · [[#Evidence r06|evidence]] for [[#^a-bccb45731fa1|a-bccb45731fa1]] [[#^a-b575e3748e60|a-b575e3748e60]]
- r07 · Raw 67–70 · PDF page 24 · book page 2 · b01 · navigation · Running heading or folio retained at its original page.
- r08 · Raw 74–82 · PDF page 24 · book page 2 · b02 · [[#Evidence r08|evidence]] for [[#^a-bccb45731fa1|a-bccb45731fa1]]
- r09 · Raw 86–98 · PDF page 24 · book page 2 · b03 · [[#Evidence r09|evidence]] for [[#^a-77ccc62a71ee|a-77ccc62a71ee]]
- r10 · Raw 102–115 · PDF page 24 · book page 2 · b04 · [[#Evidence r10|evidence]] for [[#^a-0a342c9aebd6|a-0a342c9aebd6]]
- r11 · Raw 119–122 · PDF page 24 · book page 2 · b05 · [[#Evidence r11|evidence]] for [[#^a-8b696b5853b5|a-8b696b5853b5]]
- r12 · Raw 126–135 · PDF page 24 · book page 2 · b06 · [[#Evidence r12|evidence]] for [[#^a-8b696b5853b5|a-8b696b5853b5]]
- r13 · Raw 139–141 · PDF page 24 · book page 2 · b07 · [[#Evidence r13|evidence]] for [[#^a-b0a01d03bd4b|a-b0a01d03bd4b]]
- r14 · Raw 145–145 · PDF page 24 · book page 2 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r15 · Raw 149–152 · PDF page 25 · book page 3 · b01 · navigation · Running heading or folio retained at its original page.
- r16 · Raw 156–171 · PDF page 25 · book page 3 · b02 · [[#Evidence r16|evidence]] for [[#^a-605d775b09d3|a-605d775b09d3]]
- r17 · Raw 175–186 · PDF page 25 · book page 3 · b03 · [[#Evidence r17|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r18 · Raw 190–199 · PDF page 25 · book page 3 · b04 · [[#Evidence r18|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r19 · Raw 203–208 · PDF page 25 · book page 3 · b05 · [[#Evidence r19|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r20 · Raw 212–220 · PDF page 25 · book page 3 · b06 · [[#Evidence r20|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r21 · Raw 224–224 · PDF page 25 · book page 3 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r22 · Raw 228–231 · PDF page 26 · book page 4 · b01 · navigation · Running heading or folio retained at its original page.
- r23 · Raw 235–238 · PDF page 26 · book page 4 · b02 · [[#Evidence r23|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r24 · Raw 242–259 · PDF page 26 · book page 4 · b03 · [[#Evidence r24|evidence]] for [[#^a-b0a01d03bd4b|a-b0a01d03bd4b]]
- r25 · Raw 263–278 · PDF page 26 · book page 4 · b04 · [[#Evidence r25|evidence]] for [[#^a-b0a01d03bd4b|a-b0a01d03bd4b]]
- r26 · Raw 282–285 · PDF page 26 · book page 4 · b05 · navigation · Section, summary, or bibliography heading.
- r27 · Raw 289–292 · PDF page 26 · book page 4 · b06 · [[#Evidence r27|evidence]] for [[#^a-f07af43ac4cd|a-f07af43ac4cd]]
- r28 · Raw 296–300 · PDF page 26 · book page 4 · b07 · [[#Evidence r28|evidence]] for [[#^a-f07af43ac4cd|a-f07af43ac4cd]] [[#^a-99fd5b4f89f9|a-99fd5b4f89f9]]
- r29 · Raw 304–307 · PDF page 26 · book page 4 · b08 · [[#Evidence r29|evidence]] for [[#^a-f07af43ac4cd|a-f07af43ac4cd]] [[#^a-99fd5b4f89f9|a-99fd5b4f89f9]]
- r30 · Raw 311–311 · PDF page 26 · book page 4 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r31 · Raw 315–318 · PDF page 27 · book page 5 · b01 · navigation · Running heading or folio retained at its original page.
- r32 · Raw 322–325 · PDF page 27 · book page 5 · b02 · [[#Evidence r32|evidence]] for [[#^a-f07af43ac4cd|a-f07af43ac4cd]] [[#^a-99fd5b4f89f9|a-99fd5b4f89f9]]
- r33 · Raw 329–332 · PDF page 27 · book page 5 · b03 · [[#Evidence r33|evidence]] for [[#^a-f07af43ac4cd|a-f07af43ac4cd]] [[#^a-99fd5b4f89f9|a-99fd5b4f89f9]]
- r34 · Raw 336–341 · PDF page 27 · book page 5 · b04 · [[#Evidence r34|evidence]] for [[#^a-f07af43ac4cd|a-f07af43ac4cd]] [[#^a-99fd5b4f89f9|a-99fd5b4f89f9]]
- r35 · Raw 345–359 · PDF page 27 · book page 5 · b05 · [[#Evidence r35|evidence]] for [[#^a-f07af43ac4cd|a-f07af43ac4cd]] [[#^a-99fd5b4f89f9|a-99fd5b4f89f9]]
- r36 · Raw 363–372 · PDF page 27 · book page 5 · b06 · [[#Evidence r36|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r37 · Raw 376–385 · PDF page 27 · book page 5 · b07 · [[#Evidence r37|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r38 · Raw 389–395 · PDF page 27 · book page 5 · b08 · [[#Evidence r38|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r39 · Raw 399–399 · PDF page 27 · book page 5 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r40 · Raw 403–406 · PDF page 28 · book page 6 · b01 · navigation · Running heading or folio retained at its original page.
- r41 · Raw 410–413 · PDF page 28 · book page 6 · b02 · [[#Evidence r41|evidence]] for [[#^a-599683f605d3|a-599683f605d3]]
- r42 · Raw 417–420 · PDF page 28 · book page 6 · b03 · navigation · Section, summary, or bibliography heading.
- r43 · Raw 424–428 · PDF page 28 · book page 6 · b04 · [[#Evidence r43|evidence]] for [[#^a-68a90fb0f43d|a-68a90fb0f43d]]
- r44 · Raw 432–441 · PDF page 28 · book page 6 · b05 · [[#Evidence r44|evidence]] for [[#^a-68a90fb0f43d|a-68a90fb0f43d]] [[#^a-360cc482f9d5|a-360cc482f9d5]]
- r45 · Raw 445–456 · PDF page 28 · book page 6 · b06 · [[#Evidence r45|evidence]] for [[#^a-b575e3748e60|a-b575e3748e60]]
- r46 · Raw 460–472 · PDF page 28 · book page 6 · b07 · [[#Evidence r46|evidence]] for [[#^a-16d3c06fe3c4|a-16d3c06fe3c4]]
- r47 · Raw 476–479 · PDF page 28 · book page 6 · b08 · [[#Evidence r47|evidence]] for [[#^a-16d3c06fe3c4|a-16d3c06fe3c4]]
- r48 · Raw 483–490 · PDF page 28 · book page 6 · b09 · [[#Evidence r48|evidence]] for [[#^a-16d3c06fe3c4|a-16d3c06fe3c4]]
- r49 · Raw 494–494 · PDF page 28 · book page 6 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r50 · Raw 498–501 · PDF page 29 · book page 7 · b01 · navigation · Running heading or folio retained at its original page.
- r51 · Raw 505–511 · PDF page 29 · book page 7 · b02 · [[#Evidence r51|evidence]] for [[#^a-16d3c06fe3c4|a-16d3c06fe3c4]]
- r52 · Raw 515–529 · PDF page 29 · book page 7 · b03 · [[#Evidence r52|evidence]] for [[#^a-ea36cb82708d|a-ea36cb82708d]] [[#^a-34857f2c1ff5|a-34857f2c1ff5]]
- r53 · Raw 533–536 · PDF page 29 · book page 7 · b04 · navigation · Section, summary, or bibliography heading.
- r54 · Raw 540–555 · PDF page 29 · book page 7 · b05 · [[#Evidence r54|evidence]] for [[#^a-360cc482f9d5|a-360cc482f9d5]] [[#^a-368c012fb2fe|a-368c012fb2fe]]
- r55 · Raw 559–569 · PDF page 29 · book page 7 · b06 · [[#Evidence r55|evidence]] for [[#^a-53be0858fb1d|a-53be0858fb1d]] [[#^a-57fbe838f8f3|a-57fbe838f8f3]]
- r56 · Raw 573–573 · PDF page 29 · book page 7 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r57 · Raw 577–580 · PDF page 30 · book page 8 · b01 · navigation · Running heading or folio retained at its original page.
- r58 · Raw 584–590 · PDF page 30 · book page 8 · b02 · [[#Evidence r58|evidence]] for [[#^a-53be0858fb1d|a-53be0858fb1d]]
- r59 · Raw 594–607 · PDF page 30 · book page 8 · b03 · [[#Evidence r59|evidence]] for [[#^a-53be0858fb1d|a-53be0858fb1d]]
- r60 · Raw 611–614 · PDF page 30 · book page 8 · b04 · [[#Evidence r60|evidence]] for [[#^a-362816208068|a-362816208068]]
- r61 · Raw 618–621 · PDF page 30 · book page 8 · b05 · [[#Evidence r61|evidence]] for [[#^a-362816208068|a-362816208068]] [[#^a-37263cdc714b|a-37263cdc714b]]
- r62 · Raw 625–627 · PDF page 30 · book page 8 · b06 · [[#Evidence r62|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r63 · Raw 631–636 · PDF page 30 · book page 8 · b07 · [[#Evidence r63|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r64 · Raw 640–642 · PDF page 30 · book page 8 · b08 · [[#Evidence r64|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r65 · Raw 646–648 · PDF page 30 · book page 8 · b09 · [[#Evidence r65|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r66 · Raw 652–665 · PDF page 30 · book page 8 · b10 · [[#Evidence r66|evidence]] for [[#^a-362816208068|a-362816208068]] [[#^a-67af0d56c46f|a-67af0d56c46f]] [[#^a-8f0af9754ad3|a-8f0af9754ad3]] [[#^a-a87df1960c39|a-a87df1960c39]] [[#^a-37263cdc714b|a-37263cdc714b]]
- r67 · Raw 669–680 · PDF page 30 · book page 8 · b11 · [[#Evidence r67|evidence]] for [[#^a-67af0d56c46f|a-67af0d56c46f]] [[#^a-37263cdc714b|a-37263cdc714b]]
- r68 · Raw 684–684 · PDF page 30 · book page 8 · visual evidence · [[#Evidence r68|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r69 · Raw 688–691 · PDF page 31 · book page 9 · b01 · navigation · Running heading or folio retained at its original page.
- r70 · Raw 695–702 · PDF page 31 · book page 9 · b02 · [[#Evidence r70|evidence]] for [[#^a-362816208068|a-362816208068]]
- r71 · Raw 706–718 · PDF page 31 · book page 9 · b03 · [[#Evidence r71|evidence]] for [[#^a-57fbe838f8f3|a-57fbe838f8f3]]
- r72 · Raw 722–734 · PDF page 31 · book page 9 · b04 · [[#Evidence r72|evidence]] for [[#^a-5792bfef289a|a-5792bfef289a]] [[#^a-6011724178c3|a-6011724178c3]] [[#^a-86d12438a21d|a-86d12438a21d]]
- r73 · Raw 738–747 · PDF page 31 · book page 9 · b05 · [[#Evidence r73|evidence]] for [[#^a-7ca1a7b10cae|a-7ca1a7b10cae]] [[#^a-e30cc6bf6619|a-e30cc6bf6619]] [[#^a-86d12438a21d|a-86d12438a21d]] [[#^a-77ff50cf7f0a|a-77ff50cf7f0a]] [[#^a-d9ff11082b12|a-d9ff11082b12]]
- r74 · Raw 751–760 · PDF page 31 · book page 9 · b06 · [[#Evidence r74|evidence]] for [[#^a-7dae9953471b|a-7dae9953471b]] [[#^a-80a7e2e2187c|a-80a7e2e2187c]] [[#^a-09598b006250|a-09598b006250]] [[#^a-77ff50cf7f0a|a-77ff50cf7f0a]] [[#^a-d9ff11082b12|a-d9ff11082b12]]
- r75 · Raw 764–764 · PDF page 31 · book page 9 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r76 · Raw 768–771 · PDF page 32 · book page 10 · b01 · navigation · Running heading or folio retained at its original page.
- r77 · Raw 775–777 · PDF page 32 · book page 10 · b02 · [[#Evidence r77|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r78 · Raw 781–783 · PDF page 32 · book page 10 · b03 · [[#Evidence r78|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r79 · Raw 787–789 · PDF page 32 · book page 10 · b04 · [[#Evidence r79|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r80 · Raw 793–795 · PDF page 32 · book page 10 · b05 · [[#Evidence r80|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r81 · Raw 799–801 · PDF page 32 · book page 10 · b06 · [[#Evidence r81|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r82 · Raw 805–807 · PDF page 32 · book page 10 · b07 · [[#Evidence r82|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r83 · Raw 811–813 · PDF page 32 · book page 10 · b08 · [[#Evidence r83|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r84 · Raw 817–819 · PDF page 32 · book page 10 · b09 · [[#Evidence r84|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r85 · Raw 823–825 · PDF page 32 · book page 10 · b10 · [[#Evidence r85|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r86 · Raw 829–831 · PDF page 32 · book page 10 · b11 · [[#Evidence r86|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r87 · Raw 835–837 · PDF page 32 · book page 10 · b12 · [[#Evidence r87|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r88 · Raw 841–843 · PDF page 32 · book page 10 · b13 · [[#Evidence r88|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r89 · Raw 847–849 · PDF page 32 · book page 10 · b14 · [[#Evidence r89|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r90 · Raw 853–855 · PDF page 32 · book page 10 · b15 · [[#Evidence r90|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r91 · Raw 859–861 · PDF page 32 · book page 10 · b16 · [[#Evidence r91|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r92 · Raw 865–867 · PDF page 32 · book page 10 · b17 · [[#Evidence r92|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r93 · Raw 871–873 · PDF page 32 · book page 10 · b18 · [[#Evidence r93|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r94 · Raw 877–879 · PDF page 32 · book page 10 · b19 · [[#Evidence r94|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r95 · Raw 883–885 · PDF page 32 · book page 10 · b20 · [[#Evidence r95|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r96 · Raw 889–891 · PDF page 32 · book page 10 · b21 · [[#Evidence r96|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r97 · Raw 895–898 · PDF page 32 · book page 10 · b22 · [[#Evidence r97|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r98 · Raw 902–905 · PDF page 32 · book page 10 · b23 · [[#Evidence r98|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r99 · Raw 909–911 · PDF page 32 · book page 10 · b24 · [[#Evidence r99|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r100 · Raw 915–917 · PDF page 32 · book page 10 · b25 · [[#Evidence r100|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r101 · Raw 921–923 · PDF page 32 · book page 10 · b26 · [[#Evidence r101|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r102 · Raw 927–929 · PDF page 32 · book page 10 · b27 · [[#Evidence r102|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r103 · Raw 933–935 · PDF page 32 · book page 10 · b28 · [[#Evidence r103|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r104 · Raw 939–941 · PDF page 32 · book page 10 · b29 · [[#Evidence r104|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r105 · Raw 945–947 · PDF page 32 · book page 10 · b30 · [[#Evidence r105|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r106 · Raw 951–954 · PDF page 32 · book page 10 · b31 · [[#Evidence r106|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r107 · Raw 958–960 · PDF page 32 · book page 10 · b32 · [[#Evidence r107|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r108 · Raw 964–966 · PDF page 32 · book page 10 · b33 · [[#Evidence r108|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r109 · Raw 970–972 · PDF page 32 · book page 10 · b34 · [[#Evidence r109|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r110 · Raw 976–984 · PDF page 32 · book page 10 · b35 · [[#Evidence r110|evidence]] for [[#^a-7ca1a7b10cae|a-7ca1a7b10cae]] [[#^a-7dae9953471b|a-7dae9953471b]] [[#^a-77ff50cf7f0a|a-77ff50cf7f0a]] [[#^a-37263cdc714b|a-37263cdc714b]] [[#^a-71729a3207eb|a-71729a3207eb]]
- r111 · Raw 988–990 · PDF page 32 · book page 10 · b36 · [[#Evidence r111|evidence]] for [[#^a-71729a3207eb|a-71729a3207eb]]
- r112 · Raw 994–996 · PDF page 32 · book page 10 · b37 · [[#Evidence r112|evidence]] for [[#^a-71729a3207eb|a-71729a3207eb]]
- r113 · Raw 1000–1002 · PDF page 32 · book page 10 · b38 · [[#Evidence r113|evidence]] for [[#^a-71729a3207eb|a-71729a3207eb]]
- r114 · Raw 1006–1008 · PDF page 32 · book page 10 · b39 · [[#Evidence r114|evidence]] for [[#^a-71729a3207eb|a-71729a3207eb]]
- r115 · Raw 1012–1014 · PDF page 32 · book page 10 · b40 · [[#Evidence r115|evidence]] for [[#^a-71729a3207eb|a-71729a3207eb]]
- r116 · Raw 1018–1020 · PDF page 32 · book page 10 · b41 · [[#Evidence r116|evidence]] for [[#^a-71729a3207eb|a-71729a3207eb]]
- r117 · Raw 1024–1029 · PDF page 32 · book page 10 · b42 · [[#Evidence r117|evidence]] for [[#^a-7dae9953471b|a-7dae9953471b]] [[#^a-80a7e2e2187c|a-80a7e2e2187c]] [[#^a-71729a3207eb|a-71729a3207eb]]
- r118 · Raw 1033–1042 · PDF page 32 · book page 10 · b43 · [[#Evidence r118|evidence]] for [[#^a-9a7eced31e31|a-9a7eced31e31]] [[#^a-2d2b3f55ec1e|a-2d2b3f55ec1e]] [[#^a-71729a3207eb|a-71729a3207eb]]
- r119 · Raw 1046–1046 · PDF page 32 · book page 10 · visual evidence · [[#Evidence r119|evidence]] for [[#^a-37263cdc714b|a-37263cdc714b]]
- r120 · Raw 1050–1053 · PDF page 33 · book page 11 · b01 · navigation · Running heading or folio retained at its original page.
- r121 · Raw 1057–1070 · PDF page 33 · book page 11 · b02 · [[#Evidence r121|evidence]] for [[#^a-5792bfef289a|a-5792bfef289a]]
- r122 · Raw 1074–1084 · PDF page 33 · book page 11 · b03 · [[#Evidence r122|evidence]] for [[#^a-362816208068|a-362816208068]]
- r123 · Raw 1088–1101 · PDF page 33 · book page 11 · b04 · [[#Evidence r123|evidence]] for [[#^a-b0a01d03bd4b|a-b0a01d03bd4b]]
- r124 · Raw 1105–1109 · PDF page 33 · book page 11 · b05 · [[#Evidence r124|evidence]] for [[#^a-1d641d495327|a-1d641d495327]] [[#^a-a044d6d2dfa5|a-a044d6d2dfa5]]
- r125 · Raw 1113–1122 · PDF page 33 · book page 11 · b06 · [[#Evidence r125|evidence]] for [[#^a-1d641d495327|a-1d641d495327]] [[#^a-a044d6d2dfa5|a-a044d6d2dfa5]] [[#^a-2f01fb61f5f0|a-2f01fb61f5f0]]
- r126 · Raw 1126–1126 · PDF page 33 · book page 11 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r127 · Raw 1130–1133 · PDF page 34 · book page 12 · b01 · navigation · Running heading or folio retained at its original page.
- r128 · Raw 1137–1141 · PDF page 34 · book page 12 · b02 · [[#Evidence r128|evidence]] for [[#^a-2f01fb61f5f0|a-2f01fb61f5f0]] [[#^a-ca5566627b2d|a-ca5566627b2d]]
- r129 · Raw 1145–1153 · PDF page 34 · book page 12 · b03 · [[#Evidence r129|evidence]] for [[#^a-b0a01d03bd4b|a-b0a01d03bd4b]]
- r130 · Raw 1157–1165 · PDF page 34 · book page 12 · b04 · [[#Evidence r130|evidence]] for [[#^a-ea36cb82708d|a-ea36cb82708d]] [[#^a-3007473f48fe|a-3007473f48fe]]
- r131 · Raw 1169–1180 · PDF page 34 · book page 12 · b05 · [[#Evidence r131|evidence]] for [[#^a-9993546f0470|a-9993546f0470]]
- r132 · Raw 1184–1190 · PDF page 34 · book page 12 · b06 · [[#Evidence r132|evidence]] for [[#^a-d2dd5ae61bb8|a-d2dd5ae61bb8]]
- r133 · Raw 1194–1201 · PDF page 34 · book page 12 · b07 · [[#Evidence r133|evidence]] for [[#^a-e171a85dbed7|a-e171a85dbed7]]
- r134 · Raw 1205–1214 · PDF page 34 · book page 12 · b08 · [[#Evidence r134|evidence]] for [[#^a-e171a85dbed7|a-e171a85dbed7]]
- r135 · Raw 1218–1222 · PDF page 34 · book page 12 · b09 · [[#Evidence r135|evidence]] for [[#^a-e171a85dbed7|a-e171a85dbed7]]
- r136 · Raw 1226–1226 · PDF page 34 · book page 12 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r137 · Raw 1230–1233 · PDF page 35 · book page 13 · b01 · navigation · Running heading or folio retained at its original page.
- r138 · Raw 1237–1239 · PDF page 35 · book page 13 · b02 · [[#Evidence r138|evidence]] for [[#^a-e171a85dbed7|a-e171a85dbed7]]
- r139 · Raw 1243–1253 · PDF page 35 · book page 13 · b03 · [[#Evidence r139|evidence]] for [[#^a-e171a85dbed7|a-e171a85dbed7]]
- r140 · Raw 1257–1263 · PDF page 35 · book page 13 · b04 · [[#Evidence r140|evidence]] for [[#^a-e171a85dbed7|a-e171a85dbed7]]
- r141 · Raw 1267–1270 · PDF page 35 · book page 13 · b05 · navigation · Section, summary, or bibliography heading.
- r142 · Raw 1274–1282 · PDF page 35 · book page 13 · b06 · [[#Evidence r142|evidence]] for [[#^a-bccb45731fa1|a-bccb45731fa1]]
- r143 · Raw 1286–1293 · PDF page 35 · book page 13 · b07 · [[#Evidence r143|evidence]] for [[#^a-77ccc62a71ee|a-77ccc62a71ee]]
- r144 · Raw 1297–1304 · PDF page 35 · book page 13 · b08 · [[#Evidence r144|evidence]] for [[#^a-16d3c06fe3c4|a-16d3c06fe3c4]]
- r145 · Raw 1308–1311 · PDF page 35 · book page 13 · b09 · [[#Evidence r145|evidence]] for [[#^a-e99671c2d060|a-e99671c2d060]]
- r146 · Raw 1315–1324 · PDF page 35 · book page 13 · b10 · [[#Evidence r146|evidence]] for [[#^a-e99671c2d060|a-e99671c2d060]]
- r147 · Raw 1328–1328 · PDF page 35 · book page 13 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r148 · Raw 1332–1335 · PDF page 36 · book page 14 · b01 · navigation · Running heading or folio retained at its original page.
- r149 · Raw 1339–1343 · PDF page 36 · book page 14 · b02 · [[#Evidence r149|evidence]] for [[#^a-e99671c2d060|a-e99671c2d060]]
- r150 · Raw 1347–1351 · PDF page 36 · book page 14 · b03 · [[#Evidence r150|evidence]] for [[#^a-bffcef61b01e|a-bffcef61b01e]]
- r151 · Raw 1355–1368 · PDF page 36 · book page 14 · b04 · [[#Evidence r151|evidence]] for [[#^a-1a500794550b|a-1a500794550b]]
- r152 · Raw 1372–1384 · PDF page 36 · book page 14 · b05 · [[#Evidence r152|evidence]] for [[#^a-1a500794550b|a-1a500794550b]]
- r153 · Raw 1388–1404 · PDF page 36 · book page 14 · b06 · [[#Evidence r153|evidence]] for [[#^a-1a500794550b|a-1a500794550b]]
- r154 · Raw 1408–1408 · PDF page 36 · book page 14 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r155 · Raw 1412–1415 · PDF page 37 · book page 15 · b01 · navigation · Running heading or folio retained at its original page.
- r156 · Raw 1419–1428 · PDF page 37 · book page 15 · b02 · [[#Evidence r156|evidence]] for [[#^a-1a500794550b|a-1a500794550b]]
- r157 · Raw 1432–1447 · PDF page 37 · book page 15 · b03 · [[#Evidence r157|evidence]] for [[#^a-1a500794550b|a-1a500794550b]]
- r158 · Raw 1451–1458 · PDF page 37 · book page 15 · b04 · [[#Evidence r158|evidence]] for [[#^a-5783c35f3058|a-5783c35f3058]]
- r159 · Raw 1462–1466 · PDF page 37 · book page 15 · b05 · [[#Evidence r159|evidence]] for [[#^a-5783c35f3058|a-5783c35f3058]]
- r160 · Raw 1470–1479 · PDF page 37 · book page 15 · b06 · [[#Evidence r160|evidence]] for [[#^a-5783c35f3058|a-5783c35f3058]]
- r161 · Raw 1483–1489 · PDF page 37 · book page 15 · b07 · [[#Evidence r161|evidence]] for [[#^a-5783c35f3058|a-5783c35f3058]]
- r162 · Raw 1493–1493 · PDF page 37 · book page 15 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r163 · Raw 1497–1500 · PDF page 38 · book page 16 · b01 · navigation · Running heading or folio retained at its original page.
- r164 · Raw 1504–1510 · PDF page 38 · book page 16 · b02 · [[#Evidence r164|evidence]] for [[#^a-bffcef61b01e|a-bffcef61b01e]]
- r165 · Raw 1514–1526 · PDF page 38 · book page 16 · b03 · [[#Evidence r165|evidence]] for [[#^a-5783c35f3058|a-5783c35f3058]]
- r166 · Raw 1530–1535 · PDF page 38 · book page 16 · b04 · [[#Evidence r166|evidence]] for [[#^a-53cfd77cbff7|a-53cfd77cbff7]]
- r167 · Raw 1539–1545 · PDF page 38 · book page 16 · b05 · [[#Evidence r167|evidence]] for [[#^a-53cfd77cbff7|a-53cfd77cbff7]]
- r168 · Raw 1549–1566 · PDF page 38 · book page 16 · b06 · [[#Evidence r168|evidence]] for [[#^a-d07cc7e4bec1|a-d07cc7e4bec1]]
- r169 · Raw 1570–1574 · PDF page 38 · book page 16 · b07 · [[#Evidence r169|evidence]] for [[#^a-d07cc7e4bec1|a-d07cc7e4bec1]]
- r170 · Raw 1578–1578 · PDF page 38 · book page 16 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r171 · Raw 1582–1585 · PDF page 39 · book page 17 · b01 · navigation · Running heading or folio retained at its original page.
- r172 · Raw 1589–1606 · PDF page 39 · book page 17 · b02 · [[#Evidence r172|evidence]] for [[#^a-d07cc7e4bec1|a-d07cc7e4bec1]]
- r173 · Raw 1610–1616 · PDF page 39 · book page 17 · b03 · [[#Evidence r173|evidence]] for [[#^a-d07cc7e4bec1|a-d07cc7e4bec1]]
- r174 · Raw 1620–1628 · PDF page 39 · book page 17 · b04 · [[#Evidence r174|evidence]] for [[#^a-657c09e138ad|a-657c09e138ad]]
- r175 · Raw 1632–1636 · PDF page 39 · book page 17 · b05 · [[#Evidence r175|evidence]] for [[#^a-d07cc7e4bec1|a-d07cc7e4bec1]]
- r176 · Raw 1640–1645 · PDF page 39 · book page 17 · b06 · [[#Evidence r176|evidence]] for [[#^a-83b88eb38a69|a-83b88eb38a69]]
- r177 · Raw 1649–1658 · PDF page 39 · book page 17 · b07 · [[#Evidence r177|evidence]] for [[#^a-83b88eb38a69|a-83b88eb38a69]]
- r178 · Raw 1662–1665 · PDF page 39 · book page 17 · b08 · [[#Evidence r178|evidence]] for [[#^a-7d583d4db2bb|a-7d583d4db2bb]]
- r179 · Raw 1669–1669 · PDF page 39 · book page 17 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r180 · Raw 1673–1676 · PDF page 40 · book page 18 · b01 · navigation · Running heading or folio retained at its original page.
- r181 · Raw 1680–1698 · PDF page 40 · book page 18 · b02 · [[#Evidence r181|evidence]] for [[#^a-e409ad393a24|a-e409ad393a24]]
- r182 · Raw 1702–1704 · PDF page 40 · book page 18 · b03 · [[#Evidence r182|evidence]] for [[#^a-7d583d4db2bb|a-7d583d4db2bb]]
- r183 · Raw 1708–1720 · PDF page 40 · book page 18 · b04 · [[#Evidence r183|evidence]] for [[#^a-2ad94601d1a0|a-2ad94601d1a0]]
- r184 · Raw 1724–1742 · PDF page 40 · book page 18 · b05 · [[#Evidence r184|evidence]] for [[#^a-7b15de8ae6b1|a-7b15de8ae6b1]]
- r185 · Raw 1746–1746 · PDF page 40 · book page 18 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r186 · Raw 1750–1753 · PDF page 41 · book page 19 · b01 · navigation · Running heading or folio retained at its original page.
- r187 · Raw 1757–1774 · PDF page 41 · book page 19 · b02 · [[#Evidence r187|evidence]] for [[#^a-7b15de8ae6b1|a-7b15de8ae6b1]]
- r188 · Raw 1778–1794 · PDF page 41 · book page 19 · b03 · [[#Evidence r188|evidence]] for [[#^a-e567032b3897|a-e567032b3897]]
- r189 · Raw 1798–1813 · PDF page 41 · book page 19 · b04 · [[#Evidence r189|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r190 · Raw 1817–1817 · PDF page 41 · book page 19 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r191 · Raw 1821–1824 · PDF page 42 · book page 20 · b01 · navigation · Running heading or folio retained at its original page.
- r192 · Raw 1828–1839 · PDF page 42 · book page 20 · b02 · [[#Evidence r192|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r193 · Raw 1843–1852 · PDF page 42 · book page 20 · b03 · [[#Evidence r193|evidence]] for [[#^a-a8048c7bda39|a-a8048c7bda39]] [[#^a-f906d1a6eb81|a-f906d1a6eb81]] [[#^a-f8086d2e64e5|a-f8086d2e64e5]]
- r194 · Raw 1856–1864 · PDF page 42 · book page 20 · b04 · [[#Evidence r194|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r195 · Raw 1868–1882 · PDF page 42 · book page 20 · b05 · [[#Evidence r195|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r196 · Raw 1886–1893 · PDF page 42 · book page 20 · b06 · [[#Evidence r196|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r197 · Raw 1897–1897 · PDF page 42 · book page 20 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r198 · Raw 1901–1904 · PDF page 43 · book page 21 · b01 · navigation · Running heading or folio retained at its original page.
- r199 · Raw 1908–1913 · PDF page 43 · book page 21 · b02 · [[#Evidence r199|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r200 · Raw 1917–1934 · PDF page 43 · book page 21 · b03 · [[#Evidence r200|evidence]] for [[#^a-a8048c7bda39|a-a8048c7bda39]]
- r201 · Raw 1938–1945 · PDF page 43 · book page 21 · b04 · [[#Evidence r201|evidence]] for [[#^a-90bd289cc45b|a-90bd289cc45b]]
- r202 · Raw 1949–1953 · PDF page 43 · book page 21 · b05 · [[#Evidence r202|evidence]] for [[#^a-90bd289cc45b|a-90bd289cc45b]]
- r203 · Raw 1957–1963 · PDF page 43 · book page 21 · b06 · [[#Evidence r203|evidence]] for [[#^a-bd691df4a55d|a-bd691df4a55d]]
- r204 · Raw 1967–1973 · PDF page 43 · book page 21 · b07 · [[#Evidence r204|evidence]] for [[#^a-1d641d495327|a-1d641d495327]] [[#^a-bd691df4a55d|a-bd691df4a55d]]
- r205 · Raw 1977–1986 · PDF page 43 · book page 21 · b08 · [[#Evidence r205|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r206 · Raw 1990–1990 · PDF page 43 · book page 21 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r207 · Raw 1994–1997 · PDF page 44 · book page 22 · b01 · navigation · Running heading or folio retained at its original page.
- r208 · Raw 2001–2005 · PDF page 44 · book page 22 · b02 · [[#Evidence r208|evidence]] for [[#^a-bf03ce942ed7|a-bf03ce942ed7]]
- r209 · Raw 2009–2011 · PDF page 44 · book page 22 · b03 · navigation · Section, summary, or bibliography heading.
- r210 · Raw 2015–2026 · PDF page 44 · book page 22 · b04 · [[#Evidence r210|evidence]] for [[#^a-98e26bbe4c00|a-98e26bbe4c00]]
- r211 · Raw 2030–2032 · PDF page 44 · book page 22 · b05 · [[#Evidence r211|evidence]] for [[#^a-98e26bbe4c00|a-98e26bbe4c00]]
- r212 · Raw 2036–2039 · PDF page 44 · book page 22 · b06 · [[#Evidence r212|evidence]] for [[#^a-98e26bbe4c00|a-98e26bbe4c00]]
- r213 · Raw 2043–2047 · PDF page 44 · book page 22 · b07 · [[#Evidence r213|evidence]] for [[#^a-71729a3207eb|a-71729a3207eb]] [[#^a-98e26bbe4c00|a-98e26bbe4c00]]
- r214 · Raw 2051–2051 · PDF page 44 · book page 22 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- s01 · Structured 3–3 · Introduction · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Introduction · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 23 · book page 1 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=23|PDF page 23]]

> ````text
> Chapter 1
> ````

### Evidence r02

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 23 · book page 1 · b02 · lines 11–13 · [[AI Engineer - Attachments/RLbook2020.pdf#page=23|PDF page 23]]

> ````text
> Introduction
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 23 · book page 1 · b03 · lines 17–29 · [[AI Engineer - Attachments/RLbook2020.pdf#page=23|PDF page 23]]

> ````text
> The idea that we learn by interacting with our environment is probably the ﬁrst to occur
> to us when we think about the nature of learning. When an infant plays, waves its arms,
> or looks about, it has no explicit teacher, but it does have a direct sensorimotor connection
> to its environment. Exercising this connection produces a wealth of information about
> cause and e↵ect, about the consequences of actions, and about what to do in order to
> achieve goals. Throughout our lives, such interactions are undoubtedly a major source
> of knowledge about our environment and ourselves. Whether we are learning to drive
> a car or to hold a conversation, we are acutely aware of how our environment responds
> to what we do, and we seek to inﬂuence what happens through our behavior. Learning
> from interaction is a foundational idea underlying nearly all theories of learning and
> intelligence.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 23 · book page 1 · b04 · lines 33–44 · [[AI Engineer - Attachments/RLbook2020.pdf#page=23|PDF page 23]]

> ````text
> In this book we explore a computational approach to learning from interaction. Rather
> than directly theorizing about how people or animals learn, we primarily explore idealized
> learning situations and evaluate the e↵ectiveness of various learning methods. That
> is, we adopt the perspective of an artiﬁcial intelligence researcher or engineer.
> We
> explore designs for machines that are e↵ective in solving learning problems of scientiﬁc or
> economic interest, evaluating the designs through mathematical analysis or computational
> experiments. The approach we explore, called reinforcement learning, is much more
> focused on goal-directed learning from interaction than are other approaches to machine
> learning.
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 23 · book page 1 · b06 · lines 55–63 · [[AI Engineer - Attachments/RLbook2020.pdf#page=23|PDF page 23]]

> ````text
> Reinforcement learning is learning what to do—how to map situations to actions—so
> as to maximize a numerical reward signal. The learner is not told which actions to
> take, but instead must discover which actions yield the most reward by trying them. In
> the most interesting and challenging cases, actions may a↵ect not only the immediate
> reward but also the next situation and, through that, all subsequent rewards. These two
> characteristics—trial-and-error search and delayed reward—are the two most important
> distinguishing features of reinforcement learning.
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 24 · book page 2 · b02 · lines 74–82 · [[AI Engineer - Attachments/RLbook2020.pdf#page=24|PDF page 24]]

> ````text
> Reinforcement learning, like many topics whose names end with “ing,” such as machine
> learning and mountaineering, is simultaneously a problem, a class of solution methods
> that work well on the problem, and the ﬁeld that studies this problem and its solution
> methods. It is convenient to use a single name for all three things, but at the same time
> essential to keep the three conceptually separate. In particular, the distinction between
> problems and solution methods is very important in reinforcement learning; failing to
> make this distinction is the source of many confusions.
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 24 · book page 2 · b03 · lines 86–98 · [[AI Engineer - Attachments/RLbook2020.pdf#page=24|PDF page 24]]

> ````text
> We formalize the problem of reinforcement learning using ideas from dynamical sys-
> tems theory, speciﬁcally, as the optimal control of incompletely-known Markov decision
> processes. The details of this formalization must wait until Chapter 3, but the basic idea
> is simply to capture the most important aspects of the real problem facing a learning
> agent interacting over time with its environment to achieve a goal. A learning agent
> must be able to sense the state of its environment to some extent and must be able to
> take actions that a↵ect the state. The agent also must have a goal or goals relating to
> the state of the environment. Markov decision processes are intended to include just
> these three aspects—sensation, action, and goal—in their simplest possible forms without
> trivializing any of them. Any method that is well suited to solving such problems we
> consider to be a reinforcement learning method.
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 24 · book page 2 · b04 · lines 102–115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=24|PDF page 24]]

> ````text
> Reinforcement learning is di↵erent from supervised learning, the kind of learning studied
> in most current research in the ﬁeld of machine learning. Supervised learning is learning
> from a training set of labeled examples provided by a knowledgable external supervisor.
> Each example is a description of a situation together with a speciﬁcation—the label—of
> the correct action the system should take in that situation, which is often to identify a
> category to which the situation belongs. The object of this kind of learning is for the
> system to extrapolate, or generalize, its responses so that it acts correctly in situations
> not present in the training set. This is an important kind of learning, but alone it is not
> adequate for learning from interaction. In interactive problems it is often impractical to
> obtain examples of desired behavior that are both correct and representative of all the
> situations in which the agent has to act. In uncharted territory—where one would expect
> learning to be most beneﬁcial—an agent must be able to learn from its own experience.
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 24 · book page 2 · b05 · lines 119–122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=24|PDF page 24]]

> ````text
> Reinforcement learning is also di↵erent from what machine learning researchers call
> unsupervised learning, which is typically about ﬁnding structure hidden in collections of
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 24 · book page 2 · b06 · lines 126–135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=24|PDF page 24]]

> ````text
> unlabeled data. The terms supervised learning and unsupervised learning would seem
> to exhaustively classify machine learning paradigms, but they do not. Although one
> might be tempted to think of reinforcement learning as a kind of unsupervised learning
> because it does not rely on examples of correct behavior, reinforcement learning is trying
> to maximize a reward signal instead of trying to ﬁnd hidden structure. Uncovering
> structure in an agent’s experience can certainly be useful in reinforcement learning, but by
> itself does not address the reinforcement learning problem of maximizing a reward signal.
> We therefore consider reinforcement learning to be a third machine learning paradigm,
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 24 · book page 2 · b07 · lines 139–141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=24|PDF page 24]]

> ````text
> alongside supervised learning and unsupervised learning and perhaps other paradigms.
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 25 · book page 3 · b02 · lines 156–171 · [[AI Engineer - Attachments/RLbook2020.pdf#page=25|PDF page 25]]

> ````text
> One of the challenges that arise in reinforcement learning, and not in other kinds
> of learning, is the trade-o↵between exploration and exploitation. To obtain a lot of
> reward, a reinforcement learning agent must prefer actions that it has tried in the past
> and found to be e↵ective in producing reward. But to discover such actions, it has to
> try actions that it has not selected before. The agent has to exploit what it has already
> experienced in order to obtain reward, but it also has to explore in order to make better
> action selections in the future. The dilemma is that neither exploration nor exploitation
> can be pursued exclusively without failing at the task. The agent must try a variety of
> actions and progressively favor those that appear to be best. On a stochastic task, each
> action must be tried many times to gain a reliable estimate of its expected reward. The
> exploration–exploitation dilemma has been intensively studied by mathematicians for
> many decades, yet remains unresolved. For now, we simply note that the entire issue of
> balancing exploration and exploitation does not even arise in supervised and unsupervised
> learning, at least in the purest forms of these paradigms.
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 25 · book page 3 · b03 · lines 175–186 · [[AI Engineer - Attachments/RLbook2020.pdf#page=25|PDF page 25]]

> ````text
> Another key feature of reinforcement learning is that it explicitly considers the whole
> problem of a goal-directed agent interacting with an uncertain environment. This is in
> contrast to many approaches that consider subproblems without addressing how they
> might ﬁt into a larger picture. For example, we have mentioned that many machine
> learning researchers have studied supervised learning without specifying how such an
> ability would ultimately be useful. Other researchers have developed theories of planning
> with general goals, but without considering planning’s role in real-time decision making,
> or the question of where the predictive models necessary for planning would come from.
> Although these approaches have yielded many useful results, their focus on isolated
> subproblems is a signiﬁcant limitation.
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 25 · book page 3 · b04 · lines 190–199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=25|PDF page 25]]

> ````text
> Reinforcement learning takes the opposite tack, starting with a complete, interactive,
> goal-seeking agent. All reinforcement learning agents have explicit goals, can sense
> aspects of their environments, and can choose actions to inﬂuence their environments.
> Moreover, it is usually assumed from the beginning that the agent has to operate despite
> signiﬁcant uncertainty about the environment it faces. When reinforcement learning
> involves planning, it has to address the interplay between planning and real-time action
> selection, as well as the question of how environment models are acquired and improved.
> When reinforcement learning involves supervised learning, it does so for speciﬁc reasons
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 25 · book page 3 · b05 · lines 203–208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=25|PDF page 25]]

> ````text
> that determine which capabilities are critical and which are not. For learning research to
> make progress, important subproblems have to be isolated and studied, but they should
> be subproblems that play clear roles in complete, interactive, goal-seeking agents, even if
> all the details of the complete agent cannot yet be ﬁlled in.
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 25 · book page 3 · b06 · lines 212–220 · [[AI Engineer - Attachments/RLbook2020.pdf#page=25|PDF page 25]]

> ````text
> By a complete, interactive, goal-seeking agent we do not always mean something like
> a complete organism or robot. These are clearly examples, but a complete, interactive,
> goal-seeking agent can also be a component of a larger behaving system. In this case, the
> agent directly interacts with the rest of the larger system and indirectly interacts with
> the larger system’s environment. A simple example is an agent that monitors the charge
> level of robot’s battery and sends commands to the robot’s control architecture. This
> agent’s environment is the rest of the robot together with the robot’s environment. It is
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 26 · book page 4 · b02 · lines 235–238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=26|PDF page 26]]

> ````text
> important to look beyond the most obvious examples of agents and their environments
> to appreciate the generality of the reinforcement learning framework.
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 26 · book page 4 · b03 · lines 242–259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=26|PDF page 26]]

> ````text
> One of the most exciting aspects of modern reinforcement learning is its substantive
> and fruitful interactions with other engineering and scientiﬁc disciplines. Reinforcement
> learning is part of a decades-long trend within artiﬁcial intelligence and machine learning
> toward greater integration with statistics, optimization, and other mathematical subjects.
> For example, the ability of some reinforcement learning methods to learn with parameter-
> ized approximators addresses the classical “curse of dimensionality” in operations research
> and control theory. More distinctively, reinforcement learning has also interacted strongly
> with psychology and neuroscience, with substantial beneﬁts going both ways. Of all the
> forms of machine learning, reinforcement learning is the closest to the kind of learning
> that humans and other animals do, and many of the core algorithms of reinforcement
> learning were originally inspired by biological learning systems. Reinforcement learning
> has also given back, both through a psychological model of animal learning that better
> matches some of the empirical data, and through an inﬂuential model of parts of the
> brain’s reward system. The body of this book develops the ideas of reinforcement learning
> that pertain to engineering and artiﬁcial intelligence, with connections to psychology and
> neuroscience summarized in Chapters 14 and 15.
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 26 · book page 4 · b04 · lines 263–278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=26|PDF page 26]]

> ````text
> Finally, reinforcement learning is also part of a larger trend in artiﬁcial intelligence
> back toward simple general principles. Since the late 1960s, many artiﬁcial intelligence re-
> searchers presumed that there are no general principles to be discovered, that intelligence is
> instead due to the possession of a vast number of special purpose tricks, procedures, and
> heuristics. It was sometimes said that if we could just get enough relevant facts into a
> machine, say one million, or one billion, then it would become intelligent. Methods based
> on general principles, such as search or learning, were characterized as “weak methods,”
> whereas those based on speciﬁc knowledge were called “strong methods.” This view is
> uncommon today. From our point of view, it was premature: too little e↵ort had been
> put into the search for general principles to conclude that there were none. Modern
> artiﬁcial intelligence now includes much research looking for general principles of learning,
> search, and decision making. It is not clear how far back the pendulum will swing, but
> reinforcement learning research is certainly part of the swing back toward simpler and
> fewer general principles of artiﬁcial intelligence.
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 26 · book page 4 · b06 · lines 289–292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=26|PDF page 26]]

> ````text
> A good way to understand reinforcement learning is to consider some of the examples
> and possible applications that have guided its development.
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 26 · book page 4 · b07 · lines 296–300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=26|PDF page 26]]

> ````text
> • A master chess player makes a move. The choice is informed both by planning—
> anticipating possible replies and counterreplies—and by immediate, intuitive judg-
> ments of the desirability of particular positions and moves.
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 26 · book page 4 · b08 · lines 304–307 · [[AI Engineer - Attachments/RLbook2020.pdf#page=26|PDF page 26]]

> ````text
> • An adaptive controller adjusts parameters of a petroleum reﬁnery’s operation in
> real time. The controller optimizes the yield/cost/quality trade-o↵on the basis
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 27 · book page 5 · b02 · lines 322–325 · [[AI Engineer - Attachments/RLbook2020.pdf#page=27|PDF page 27]]

> ````text
> of speciﬁed marginal costs without sticking strictly to the set points originally
> suggested by engineers.
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 27 · book page 5 · b03 · lines 329–332 · [[AI Engineer - Attachments/RLbook2020.pdf#page=27|PDF page 27]]

> ````text
> • A gazelle calf struggles to its feet minutes after being born. Half an hour later it is
> running at 20 miles per hour.
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 27 · book page 5 · b04 · lines 336–341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=27|PDF page 27]]

> ````text
> • A mobile robot decides whether it should enter a new room in search of more trash
> to collect or start trying to ﬁnd its way back to its battery recharging station. It
> makes its decision based on the current charge level of its battery and how quickly
> and easily it has been able to ﬁnd the recharger in the past.
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 27 · book page 5 · b05 · lines 345–359 · [[AI Engineer - Attachments/RLbook2020.pdf#page=27|PDF page 27]]

> ````text
> • Phil prepares his breakfast. Closely examined, even this apparently mundane
> activity reveals a complex web of conditional behavior and interlocking goal–subgoal
> relationships: walking to the cupboard, opening it, selecting a cereal box, then
> reaching for, grasping, and retrieving the box. Other complex, tuned, interactive
> sequences of behavior are required to obtain a bowl, spoon, and milk carton. Each
> step involves a series of eye movements to obtain information and to guide reaching
> and locomotion. Rapid judgments are continually made about how to carry the
> objects or whether it is better to ferry some of them to the dining table before
> obtaining others. Each step is guided by goals, such as grasping a spoon or getting
> to the refrigerator, and is in service of other goals, such as having the spoon to eat
> with once the cereal is prepared and ultimately obtaining nourishment. Whether
> he is aware of it or not, Phil is accessing information about the state of his body
> that determines his nutritional needs, level of hunger, and food preferences.
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 27 · book page 5 · b06 · lines 363–372 · [[AI Engineer - Attachments/RLbook2020.pdf#page=27|PDF page 27]]

> ````text
> These examples share features that are so basic that they are easy to overlook. All
> involve interaction between an active decision-making agent and its environment, within
> which the agent seeks to achieve a goal despite uncertainty about its environment. The
> agent’s actions are permitted to a↵ect the future state of the environment (e.g., the
> next chess position, the level of reservoirs of the reﬁnery, the robot’s next location and
> the future charge level of its battery), thereby a↵ecting the actions and opportunities
> available to the agent at later times. Correct choice requires taking into account indirect,
> delayed consequences of actions, and thus may require foresight or planning.
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 27 · book page 5 · b07 · lines 376–385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=27|PDF page 27]]

> ````text
> At the same time, in all of these examples the e↵ects of actions cannot be fully predicted;
> thus the agent must monitor its environment frequently and react appropriately. For
> example, Phil must watch the milk he pours into his cereal bowl to keep it from overﬂowing.
> All these examples involve goals that are explicit in the sense that the agent can judge
> progress toward its goal based on what it can sense directly. The chess player knows
> whether or not he wins, the reﬁnery controller knows how much petroleum is being
> produced, the gazelle calf knows when it falls, the mobile robot knows when its batteries
> run down, and Phil knows whether or not he is enjoying his breakfast.
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 27 · book page 5 · b08 · lines 389–395 · [[AI Engineer - Attachments/RLbook2020.pdf#page=27|PDF page 27]]

> ````text
> In all of these examples the agent can use its experience to improve its performance
> over time. The chess player reﬁnes the intuition he uses to evaluate positions, thereby
> improving his play; the gazelle calf improves the eﬃciency with which it can run; Phil
> learns to streamline making his breakfast. The knowledge the agent brings to the task at
> the start—either from previous experience with related tasks or built into it by design or
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 28 · book page 6 · b02 · lines 410–413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=28|PDF page 28]]

> ````text
> evolution—inﬂuences what is useful or easy to learn, but interaction with the environment
> is essential for adjusting behavior to exploit speciﬁc features of the task.
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 28 · book page 6 · b04 · lines 424–428 · [[AI Engineer - Attachments/RLbook2020.pdf#page=28|PDF page 28]]

> ````text
> Beyond the agent and the environment, one can identify four main subelements of a
> reinforcement learning system: a policy, a reward signal, a value function, and, optionally,
> a model of the environment.
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 28 · book page 6 · b05 · lines 432–441 · [[AI Engineer - Attachments/RLbook2020.pdf#page=28|PDF page 28]]

> ````text
> A policy deﬁnes the learning agent’s way of behaving at a given time. Roughly speaking,
> a policy is a mapping from perceived states of the environment to actions to be taken
> when in those states. It corresponds to what in psychology would be called a set of
> stimulus–response rules or associations. In some cases the policy may be a simple function
> or lookup table, whereas in others it may involve extensive computation such as a search
> process. The policy is the core of a reinforcement learning agent in the sense that it alone
> is suﬃcient to determine behavior. In general, policies may be stochastic, specifying
> probabilities for each action.
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 28 · book page 6 · b06 · lines 445–456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=28|PDF page 28]]

> ````text
> A reward signal deﬁnes the goal of a reinforcement learning problem. On each time
> step, the environment sends to the reinforcement learning agent a single number called
> the reward. The agent’s sole objective is to maximize the total reward it receives over
> the long run. The reward signal thus deﬁnes what are the good and bad events for the
> agent. In a biological system, we might think of rewards as analogous to the experiences
> of pleasure or pain. They are the immediate and deﬁning features of the problem faced
> by the agent. The reward signal is the primary basis for altering the policy; if an action
> selected by the policy is followed by low reward, then the policy may be changed to
> select some other action in that situation in the future. In general, reward signals may
> be stochastic functions of the state of the environment and the actions taken.
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 28 · book page 6 · b07 · lines 460–472 · [[AI Engineer - Attachments/RLbook2020.pdf#page=28|PDF page 28]]

> ````text
> Whereas the reward signal indicates what is good in an immediate sense, a value
> function speciﬁes what is good in the long run. Roughly speaking, the value of a state is
> the total amount of reward an agent can expect to accumulate over the future, starting
> from that state. Whereas rewards determine the immediate, intrinsic desirability of
> environmental states, values indicate the long-term desirability of states after taking into
> account the states that are likely to follow and the rewards available in those states. For
> example, a state might always yield a low immediate reward but still have a high value
> because it is regularly followed by other states that yield high rewards. Or the reverse
> could be true. To make a human analogy, rewards are somewhat like pleasure (if high)
> and pain (if low), whereas values correspond to a more reﬁned and farsighted judgment
> of how pleased or displeased we are that our environment is in a particular state.
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 28 · book page 6 · b08 · lines 476–479 · [[AI Engineer - Attachments/RLbook2020.pdf#page=28|PDF page 28]]

> ````text
> Rewards are in a sense primary, whereas values, as predictions of rewards, are secondary.
> Without rewards there could be no values, and the only purpose of estimating values is to
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 28 · book page 6 · b09 · lines 483–490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=28|PDF page 28]]

> ````text
> achieve more reward. Nevertheless, it is values with which we are most concerned when
> making and evaluating decisions. Action choices are made based on value judgments. We
> seek actions that bring about states of highest value, not highest reward, because these
> actions obtain the greatest amount of reward for us over the long run. Unfortunately, it
> is much harder to determine values than it is to determine rewards. Rewards are basically
> given directly by the environment, but values must be estimated and re-estimated from
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 29 · book page 7 · b02 · lines 505–511 · [[AI Engineer - Attachments/RLbook2020.pdf#page=29|PDF page 29]]

> ````text
> the sequences of observations an agent makes over its entire lifetime. In fact, the most
> important component of almost all reinforcement learning algorithms we consider is a
> method for eﬃciently estimating values. The central role of value estimation is arguably
> the most important thing that has been learned about reinforcement learning over the
> last six decades.
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 29 · book page 7 · b03 · lines 515–529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=29|PDF page 29]]

> ````text
> The fourth and ﬁnal element of some reinforcement learning systems is a model of
> the environment. This is something that mimics the behavior of the environment, or
> more generally, that allows inferences to be made about how the environment will behave.
> For example, given a state and action, the model might predict the resultant next state
> and next reward. Models are used for planning, by which we mean any way of deciding
> on a course of action by considering possible future situations before they are actually
> experienced. Methods for solving reinforcement learning problems that use models and
> planning are called model-based methods, as opposed to simpler model-free methods that
> are explicitly trial-and-error learners—viewed as almost the opposite of planning. In
> Chapter 8 we explore reinforcement learning systems that simultaneously learn by trial
> and error, learn a model of the environment, and use the model for planning. Modern
> reinforcement learning spans the spectrum from low-level, trial-and-error learning to
> high-level, deliberative planning.
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 29 · book page 7 · b05 · lines 540–555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=29|PDF page 29]]

> ````text
> Reinforcement learning relies heavily on the concept of state—as input to the policy and
> value function, and as both input to and output from the model. Informally, we can
> think of the state as a signal conveying to the agent some sense of “how the environment
> is” at a particular time. The formal deﬁnition of state as we use it here is given by
> the framework of Markov decision processes presented in Chapter 3. More generally,
> however, we encourage the reader to follow the informal meaning and think of the state
> as whatever information is available to the agent about its environment. In e↵ect, we
> assume that the state signal is produced by some preprocessing system that is nominally
> part of the agent’s environment. We do not address the issues of constructing, changing,
> or learning the state signal in this book (other than brieﬂy in Section 17.3). We take this
> approach not because we consider state representation to be unimportant, but in order
> to focus fully on the decision-making issues. In other words, our concern in this book is
> not with designing the state signal, but with deciding what action to take as a function
> of whatever state signal is available.
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 29 · book page 7 · b06 · lines 559–569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=29|PDF page 29]]

> ````text
> Most of the reinforcement learning methods we consider in this book are structured
> around estimating value functions, but it is not strictly necessary to do this to solve
> reinforcement learning problems. For example, solution methods such as genetic algo-
> rithms, genetic programming, simulated annealing, and other optimization methods never
> estimate value functions. These methods apply multiple static policies each interacting
> over an extended period of time with a separate instance of the environment. The policies
> that obtain the most reward, and random variations of them, are carried over to the
> next generation of policies, and the process repeats. We call these evolutionary methods
> because their operation is analogous to the way biological evolution produces organisms
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b02 · lines 584–590 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> with skilled behavior even if they do not learn during their individual lifetimes. If the
> space of policies is suﬃciently small, or can be structured so that good policies are
> common or easy to ﬁnd—or if a lot of time is available for the search—then evolutionary
> methods can be e↵ective. In addition, evolutionary methods have advantages on problems
> in which the learning agent cannot sense the complete state of its environment.
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b03 · lines 594–607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> Our focus is on reinforcement learning methods that learn while interacting with the
> environment, which evolutionary methods do not do. Methods able to take advantage
> of the details of individual behavioral interactions can be much more eﬃcient than
> evolutionary methods in many cases. Evolutionary methods ignore much of the useful
> structure of the reinforcement learning problem: they do not use the fact that the policy
> they are searching for is a function from states to actions; they do not notice which states
> an individual passes through during its lifetime, or which actions it selects. In some cases
> such information can be misleading (e.g., when states are misperceived), but more often it
> should enable more eﬃcient search. Although evolution and learning share many features
> and naturally work together, we do not consider evolutionary methods by themselves to
> be especially well suited to reinforcement learning problems and, accordingly, we do not
> cover them in this book.
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b04 · lines 611–614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> 1.5
> An Extended Example: Tic-Tac-Toe
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b05 · lines 618–621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> To illustrate the general idea of reinforcement learning and contrast it with other ap-
> proaches, we next consider a single example in more detail.
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b06 · lines 625–627 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> X
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b07 · lines 631–636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> O
> O
> X
> O
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b08 · lines 640–642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> X
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b09 · lines 646–648 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> X
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b10 · lines 652–665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> Consider the familiar child’s game of tic-tac-toe. Two players
> take turns playing on a three-by-three board. One player plays
> Xs and the other Os until one player wins by placing three marks
> in a row, horizontally, vertically, or diagonally, as the X player
> has in the game shown to the right. If the board ﬁlls up with
> neither player getting three in a row, then the game is a draw.
> Because a skilled player can play so as never to lose, let us assume
> that we are playing against an imperfect player, one whose play
> is sometimes incorrect and allows us to win. For the moment, in
> fact, let us consider draws and losses to be equally bad for us. How might we construct a
> player that will ﬁnd the imperfections in its opponent’s play and learn to maximize its
> chances of winning?
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · b11 · lines 669–680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> ````text
> Although this is a simple problem, it cannot readily be solved in a satisfactory way
> through classical techniques. For example, the classical “minimax” solution from game
> theory is not correct here because it assumes a particular way of playing by the opponent.
> For example, a minimax player would never reach a game state from which it could
> lose, even if in fact it always won from that state because of incorrect play by the
> opponent. Classical optimization methods for sequential decision problems, such as
> dynamic programming, can compute an optimal solution for any opponent, but require
> as input a complete speciﬁcation of that opponent, including the probabilities with which
> the opponent makes each move in each board state. Let us assume that this information
> is not available a priori for this problem, as it is not for the vast majority of problems of
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 30 · book page 8 · visual evidence · lines 684–684 · [[AI Engineer - Attachments/RLbook2020.pdf#page=30|PDF page 30]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=30|View original page]]

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 31 · book page 9 · b02 · lines 695–702 · [[AI Engineer - Attachments/RLbook2020.pdf#page=31|PDF page 31]]

> ````text
> practical interest. On the other hand, such information can be estimated from experience,
> in this case by playing many games against the opponent. About the best one can do
> on this problem is ﬁrst to learn a model of the opponent’s behavior, up to some level of
> conﬁdence, and then apply dynamic programming to compute an optimal solution given
> the approximate opponent model. In the end, this is not that di↵erent from some of the
> reinforcement learning methods we examine later in this book.
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 31 · book page 9 · b03 · lines 706–718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=31|PDF page 31]]

> ````text
> An evolutionary method applied to this problem would directly search the space
> of possible policies for one with a high probability of winning against the opponent.
> Here, a policy is a rule that tells the player what move to make for every state of the
> game—every possible conﬁguration of Xs and Os on the three-by-three board. For each
> policy considered, an estimate of its winning probability would be obtained by playing
> some number of games against the opponent. This evaluation would then direct which
> policy or policies were considered next. A typical evolutionary method would hill-climb
> in policy space, successively generating and evaluating policies in an attempt to obtain
> incremental improvements. Or, perhaps, a genetic-style algorithm could be used that
> would maintain and evaluate a population of policies. Literally hundreds of di↵erent
> optimization methods could be applied.
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 31 · book page 9 · b04 · lines 722–734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=31|PDF page 31]]

> ````text
> Here is how the tic-tac-toe problem would be approached with a method making use
> of a value function. First we would set up a table of numbers, one for each possible state
> of the game. Each number will be the latest estimate of the probability of our winning
> from that state. We treat this estimate as the state’s value, and the whole table is the
> learned value function. State A has higher value than state B, or is considered “better”
> than state B, if the current estimate of the probability of our winning from A is higher
> than it is from B. Assuming we always play Xs, then for all states with three Xs in a row
> the probability of winning is 1, because we have already won. Similarly, for all states
> with three Os in a row, or that are ﬁlled up, the correct probability is 0, as we cannot
> win from them. We set the initial values of all the other states to 0.5, representing a
> guess that we have a 50% chance of winning.
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 31 · book page 9 · b05 · lines 738–747 · [[AI Engineer - Attachments/RLbook2020.pdf#page=31|PDF page 31]]

> ````text
> We then play many games against the opponent. To select our moves we examine the
> states that would result from each of our possible moves (one for each blank space on the
> board) and look up their current values in the table. Most of the time we move greedily,
> selecting the move that leads to the state with greatest value, that is, with the highest
> estimated probability of winning. Occasionally, however, we select randomly from among
> the other moves instead. These are called exploratory moves because they cause us to
> experience states that we might otherwise never see. A sequence of moves made and
> considered during a game can be diagrammed as in Figure 1.1.
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 31 · book page 9 · b06 · lines 751–760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=31|PDF page 31]]

> ````text
> While we are playing, we change the values of the states in which we ﬁnd ourselves
> during the game. We attempt to make them more accurate estimates of the probabilities
> of winning. To do this, we “back up” the value of the state after each greedy move to
> the state before the move, as suggested by the arrows in Figure 1.1. More precisely, the
> current value of the earlier state is updated to be closer to the value of the later state.
> This can be done by moving the earlier state’s value a fraction of the way toward the
> value of the later state. If we let St denote the state before the greedy move, and St+1
> the state after that move, then the update to the estimated value of St, denoted V (St),
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b02 · lines 775–777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> starting position
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b03 · lines 781–783 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> starting position
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b04 · lines 787–789 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> a
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b05 · lines 793–795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> a
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b06 · lines 799–801 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> •
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b07 · lines 805–807 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> opponent's move{
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b08 · lines 811–813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> b
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b09 · lines 817–819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> b
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b10 · lines 823–825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> •
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b11 · lines 829–831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> our move{
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b12 · lines 835–837 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> c
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b13 · lines 841–843 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> c*
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b14 · lines 847–849 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> c*
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b15 · lines 853–855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> c
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b16 · lines 859–861 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> •
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b17 · lines 865–867 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> d
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b18 · lines 871–873 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> opponent's move{
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b19 · lines 877–879 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> d
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b20 · lines 883–885 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> •
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b21 · lines 889–891 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> our move{
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b22 · lines 895–898 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> e*
> e
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b23 · lines 902–905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> e
> e*
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b24 · lines 909–911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> •
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b25 · lines 915–917 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> f
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b26 · lines 921–923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> opponent's move{
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b27 · lines 927–929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> •f
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b28 · lines 933–935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> our move{
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b29 · lines 939–941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> g
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b30 · lines 945–947 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> g*
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b31 · lines 951–954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> •g*
> g
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b32 · lines 958–960 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> …
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b33 · lines 964–966 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> .
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b34 · lines 970–972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> ..
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b35 · lines 976–984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> Figure 1.1: A sequence of tic-tac-toe moves. The solid black lines represent the moves taken
> during a game; the dashed lines represent moves that we (our reinforcement learning player)
> considered but did not make. The * indicates the move currently estimated to be the best. Our
> second move was an exploratory move, meaning that it was taken even though another sibling
> move, the one leading to e⇤, was ranked higher. Exploratory moves do not result in any learning,
> but each of our other moves does, causing updates as suggested by the red arrows in which
> estimated values are moved up the tree from later nodes to earlier nodes as detailed in the text.
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b36 · lines 988–990 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> can be written as
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b37 · lines 994–996 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> ,
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b38 · lines 1000–1002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> V (St) V (St) + ↵
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b39 · lines 1006–1008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> V (St+1) −V (St)
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b40 · lines 1012–1014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> h
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b41 · lines 1018–1020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> i
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b42 · lines 1024–1029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> where ↵is a small positive fraction called the step-size parameter, which inﬂuences
> the rate of learning. This update rule is an example of a temporal-di↵erence learning
> method, so called because its changes are based on a di↵erence, V (St+1)−V (St), between
> estimates at two successive times.
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · b43 · lines 1033–1042 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> ````text
> The method described above performs quite well on this task. For example, if the
> step-size parameter is reduced properly over time, then this method converges, for any
> ﬁxed opponent, to the true probabilities of winning from each state given optimal play
> by our player. Furthermore, the moves then taken (except on exploratory moves) are in
> fact the optimal moves against this (imperfect) opponent. In other words, the method
> converges to an optimal policy for playing the game against this opponent. If the step-size
> parameter is not reduced all the way to zero over time, then this player also plays well
> against opponents that slowly change their way of playing.
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 32 · book page 10 · visual evidence · lines 1046–1046 · [[AI Engineer - Attachments/RLbook2020.pdf#page=32|PDF page 32]]

> Page inventory records 0 embedded image placements and 101 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=32|View original page]]

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 33 · book page 11 · b02 · lines 1057–1070 · [[AI Engineer - Attachments/RLbook2020.pdf#page=33|PDF page 33]]

> ````text
> This example illustrates the di↵erences between evolutionary methods and methods
> that learn value functions. To evaluate a policy, an evolutionary method holds the policy
> ﬁxed and plays many games against the opponent or simulates many games using a model
> of the opponent. The frequency of wins gives an unbiased estimate of the probability
> of winning with that policy, and can be used to direct the next policy selection. But
> each policy change is made only after many games, and only the ﬁnal outcome of each
> game is used: what happens during the games is ignored. For example, if the player wins,
> then all of its behavior in the game is given credit, independently of how speciﬁc moves
> might have been critical to the win. Credit is even given to moves that never occurred!
> Value function methods, in contrast, allow individual states to be evaluated. In the end,
> evolutionary and value function methods both search the space of policies, but learning a
> value function takes advantage of information available during the course of play.
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 33 · book page 11 · b03 · lines 1074–1084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=33|PDF page 33]]

> ````text
> This simple example illustrates some of the key features of reinforcement learning
> methods. First, there is the emphasis on learning while interacting with an environment,
> in this case with an opponent player. Second, there is a clear goal, and correct behavior
> requires planning or foresight that takes into account delayed e↵ects of one’s choices. For
> example, the simple reinforcement learning player would learn to set up multi-move traps
> for a shortsighted opponent. It is a striking feature of the reinforcement learning solution
> that it can achieve the e↵ects of planning and lookahead without using a model of the
> opponent and without conducting an explicit search over possible sequences of future
> states and actions.
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 33 · book page 11 · b04 · lines 1088–1101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=33|PDF page 33]]

> ````text
> While this example illustrates some of the key features of reinforcement learning, it is
> so simple that it might give the impression that reinforcement learning is more limited
> than it really is. Although tic-tac-toe is a two-person game, reinforcement learning
> also applies in the case in which there is no external adversary, that is, in the case of
> a “game against nature.” Reinforcement learning also is not restricted to problems in
> which behavior breaks down into separate episodes, like the separate games of tic-tac-toe,
> with reward only at the end of each episode. It is just as applicable when behavior
> continues indeﬁnitely and when rewards of various magnitudes can be received at any
> time. Reinforcement learning is also applicable to problems that do not even break down
> into discrete time steps like the plays of tic-tac-toe. The general principles apply to
> continuous-time problems as well, although the theory gets more complicated and we
> omit it from this introductory treatment.
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 33 · book page 11 · b05 · lines 1105–1109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=33|PDF page 33]]

> ````text
> Tic-tac-toe has a relatively small, ﬁnite state set, whereas reinforcement learning can
> be used when the state set is very large, or even inﬁnite. For example, Gerry Tesauro
> (1992, 1995) combined the algorithm described above with an artiﬁcial neural network to
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 33 · book page 11 · b06 · lines 1113–1122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=33|PDF page 33]]

> ````text
> learn to play backgammon, which has approximately 1020 states. With this many states
> it is impossible ever to experience more than a small fraction of them. Tesauro’s program
> learned to play far better than any previous program and eventually better than the
> world’s best human players (see Section 16.1). The artiﬁcial neural network provides the
> program with the ability to generalize from its experience, so that in new states it selects
> moves based on information saved from similar states faced in the past, as determined
> by the network. How well a reinforcement learning system can work in problems with
> such large state sets is intimately tied to how appropriately it can generalize from past
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b02 · lines 1137–1141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> experience. It is in this role that we have the greatest need for supervised learning
> methods within reinforcement learning. Artiﬁcial neural networks and deep learning
> (Section 9.7) are not the only, or necessarily the best, way to do this.
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b03 · lines 1145–1153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> In this tic-tac-toe example, learning started with no prior knowledge beyond the
> rules of the game, but reinforcement learning by no means entails a tabula rasa view of
> learning and intelligence. On the contrary, prior information can be incorporated into
> reinforcement learning in a variety of ways that can be critical for eﬃcient learning (e.g.,
> see Sections 9.5, 17.4, and 13.1). We also have access to the true state in the tic-tac-toe
> example, whereas reinforcement learning can also be applied when part of the state is
> hidden, or when di↵erent states appear to the learner to be the same.
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b04 · lines 1157–1165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> Finally, the tic-tac-toe player was able to look ahead and know the states that would
> result from each of its possible moves. To do this, it had to have a model of the game
> that allowed it to foresee how its environment would change in response to moves that it
> might never make. Many problems are like this, but in others even a short-term model
> of the e↵ects of actions is lacking. Reinforcement learning can be applied in either case.
> A model is not required, but models can easily be used if they are available or can be
> learned (Chapter 8).
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b05 · lines 1169–1180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> On the other hand, there are reinforcement learning methods that do not need any
> kind of environment model at all. Model-free systems cannot even think about how
> their environments will change in response to a single action. The tic-tac-toe player is
> model-free in this sense with respect to its opponent: it has no model of its opponent
> of any kind. Because models have to be reasonably accurate to be useful, model-free
> methods can have advantages over more complex methods when the real bottleneck in
> solving a problem is the diﬃculty of constructing a suﬃciently accurate environment
> model. Model-free methods are also important building blocks for model-based methods.
> In this book we devote several chapters to model-free methods before we discuss how
> they can be used as components of more complex model-based methods.
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b06 · lines 1184–1190 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> Reinforcement learning can be used at both high and low levels in a system. Although
> the tic-tac-toe player learned only about the basic moves of the game, nothing prevents
> reinforcement learning from working at higher levels where each of the “actions” may
> itself be the application of a possibly elaborate problem-solving method. In hierarchical
> learning systems, reinforcement learning can work simultaneously on several levels.
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b07 · lines 1194–1201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> Exercise 1.1: Self-Play
> Suppose, instead of playing against a random opponent, the
> reinforcement learning algorithm described above played against itself, with both sides
> learning. What do you think would happen in this case? Would it learn a di↵erent policy
> for selecting moves?
> ⇤
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b08 · lines 1205–1214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> Exercise 1.2: Symmetries
> Many tic-tac-toe positions appear di↵erent but are really
> the same because of symmetries. How might we amend the learning process described
> above to take advantage of this? In what ways would this change improve the learning
> process? Now think again. Suppose the opponent did not take advantage of symmetries.
> In that case, should we? Is it true, then, that symmetrically equivalent positions should
> necessarily have the same value?
> ⇤
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 34 · book page 12 · b09 · lines 1218–1222 · [[AI Engineer - Attachments/RLbook2020.pdf#page=34|PDF page 34]]

> ````text
> Exercise 1.3: Greedy Play
> Suppose the reinforcement learning player was greedy, that is,
> it always played the move that brought it to the position that it rated the best. Might it
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b02 · lines 1237–1239 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> learn to play better, or worse, than a nongreedy player? What problems might occur? ⇤
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b03 · lines 1243–1253 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> Exercise 1.4: Learning from Exploration
> Suppose learning updates occurred after all
> moves, including exploratory moves. If the step-size parameter is appropriately reduced
> over time (but not the tendency to explore), then the state values would converge to
> a di↵erent set of probabilities. What (conceptually) are the two sets of probabilities
> computed when we do, and when we do not, learn from exploratory moves? Assuming
> that we do continue to make exploratory moves, which set of probabilities might be better
> to learn? Which would result in more wins?
> ⇤
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b04 · lines 1257–1263 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> Exercise 1.5: Other Improvements
> Can you think of other ways to improve the reinforce-
> ment learning player? Can you think of any better way to solve the tic-tac-toe problem
> as posed?
> ⇤
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b06 · lines 1274–1282 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> Reinforcement learning is a computational approach to understanding and automating
> goal-directed learning and decision making. It is distinguished from other computational
> approaches by its emphasis on learning by an agent from direct interaction with its
> environment, without requiring exemplary supervision or complete models of the envi-
> ronment. In our opinion, reinforcement learning is the ﬁrst ﬁeld to seriously address the
> computational issues that arise when learning from interaction with an environment in
> order to achieve long-term goals.
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b07 · lines 1286–1293 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> Reinforcement learning uses the formal framework of Markov decision processes to
> deﬁne the interaction between a learning agent and its environment in terms of states,
> actions, and rewards. This framework is intended to be a simple way of representing
> essential features of the artiﬁcial intelligence problem. These features include a sense of
> cause and e↵ect, a sense of uncertainty and nondeterminism, and the existence of explicit
> goals.
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b08 · lines 1297–1304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> The concepts of value and value function are key to most of the reinforcement learning
> methods that we consider in this book.
> We take the position that value functions
> are important for eﬃcient search in the space of policies. The use of value functions
> distinguishes reinforcement learning methods from evolutionary methods that search
> directly in policy space guided by evaluations of entire policies.
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b09 · lines 1308–1311 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> 1.7
> Early History of Reinforcement Learning
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 35 · book page 13 · b10 · lines 1315–1324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=35|PDF page 35]]

> ````text
> The early history of reinforcement learning has two main threads, both long and rich, that
> were pursued independently before intertwining in modern reinforcement learning. One
> thread concerns learning by trial and error, and originated in the psychology of animal
> learning. This thread runs through some of the earliest work in artiﬁcial intelligence
> and led to the revival of reinforcement learning in the early 1980s. The second thread
> concerns the problem of optimal control and its solution using value functions and
> dynamic programming. For the most part, this thread did not involve learning. The
> two threads were mostly independent, but became interrelated to some extent around a
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 36 · book page 14 · b02 · lines 1339–1343 · [[AI Engineer - Attachments/RLbook2020.pdf#page=36|PDF page 36]]

> ````text
> third, less distinct thread concerning temporal-di↵erence methods such as that used in
> the tic-tac-toe example in this chapter. All three threads came together in the late 1980s
> to produce the modern ﬁeld of reinforcement learning as we present it in this book.
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 36 · book page 14 · b03 · lines 1347–1351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=36|PDF page 36]]

> ````text
> The thread focusing on trial-and-error learning is the one with which we are most
> familiar and about which we have the most to say in this brief history. Before doing that,
> however, we brieﬂy discuss the optimal control thread.
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 36 · book page 14 · b04 · lines 1355–1368 · [[AI Engineer - Attachments/RLbook2020.pdf#page=36|PDF page 36]]

> ````text
> The term “optimal control” came into use in the late 1950s to describe the problem of
> designing a controller to minimize or maximize a measure of a dynamical system’s behavior
> over time. One of the approaches to this problem was developed in the mid-1950s by
> Richard Bellman and others through extending a nineteenth century theory of Hamilton
> and Jacobi. This approach uses the concepts of a dynamical system’s state and of a
> value function, or “optimal return function,” to deﬁne a functional equation, now often
> called the Bellman equation. The class of methods for solving optimal control problems
> by solving this equation came to be known as dynamic programming (Bellman, 1957a).
> Bellman (1957b) also introduced the discrete stochastic version of the optimal control
> problem known as Markov decision processes (MDPs). Ronald Howard (1960) devised
> the policy iteration method for MDPs. All of these are essential elements underlying the
> theory and algorithms of modern reinforcement learning.
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 36 · book page 14 · b05 · lines 1372–1384 · [[AI Engineer - Attachments/RLbook2020.pdf#page=36|PDF page 36]]

> ````text
> Dynamic programming is widely considered the only feasible way of solving general
> stochastic optimal control problems. It su↵ers from what Bellman called “the curse of
> dimensionality,” meaning that its computational requirements grow exponentially with
> the number of state variables, but it is still far more eﬃcient and more widely applicable
> than any other general method. Dynamic programming has been extensively developed
> since the late 1950s, including extensions to partially observable MDPs (surveyed by
> Lovejoy, 1991), many applications (surveyed by White, 1985, 1988, 1993), approximation
> methods (surveyed by Rust, 1996), and asynchronous methods (Bertsekas, 1982, 1983).
> Many excellent modern treatments of dynamic programming are available (e.g., Bertsekas,
> 2005, 2012; Puterman, 1994; Ross, 1983; Whittle, 1982, 1983). Bryson (1996) provides
> an authoritative history of optimal control.
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 36 · book page 14 · b06 · lines 1388–1404 · [[AI Engineer - Attachments/RLbook2020.pdf#page=36|PDF page 36]]

> ````text
> Connections between optimal control and dynamic programming, on the one hand,
> and learning, on the other, were slow to be recognized. We cannot be sure about what
> accounted for this separation, but its main cause was likely the separation between
> the disciplines involved and their di↵erent goals. Also contributing may have been the
> prevalent view of dynamic programming as an o↵-line computation depending essentially
> on accurate system models and analytic solutions to the Bellman equation. Further,
> the simplest form of dynamic programming is a computation that proceeds backwards
> in time, making it diﬃcult to see how it could be involved in a learning process that
> must proceed in a forward direction. Some of the earliest work in dynamic programming,
> such as that by Bellman and Dreyfus (1959), might now be classiﬁed as following
> a learning approach. Witten’s (1977) work (discussed below) certainly qualiﬁes as a
> combination of learning and dynamic-programming ideas. Werbos (1987) argued explicitly
> for greater interrelation of dynamic programming and learning methods and for dynamic
> programming’s relevance to understanding neural and cognitive mechanisms. For us the
> full integration of dynamic programming methods with online learning did not occur
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 37 · book page 15 · b02 · lines 1419–1428 · [[AI Engineer - Attachments/RLbook2020.pdf#page=37|PDF page 37]]

> ````text
> until the work of Chris Watkins in 1989, whose treatment of reinforcement learning using
> the MDP formalism has been widely adopted. Since then these relationships have been
> extensively developed by many researchers, most particularly by Dimitri Bertsekas and
> John Tsitsiklis (1996), who coined the term “neurodynamic programming” to refer to
> the combination of dynamic programming and artiﬁcial neural networks. Another term
> currently in use is “approximate dynamic programming.” These various approaches
> emphasize di↵erent aspects of the subject, but they all share with reinforcement learning
> an interest in circumventing the classical shortcomings of dynamic programming.
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 37 · book page 15 · b03 · lines 1432–1447 · [[AI Engineer - Attachments/RLbook2020.pdf#page=37|PDF page 37]]

> ````text
> We consider all of the work in optimal control also to be, in a sense, work in reinforce-
> ment learning. We deﬁne a reinforcement learning method as any e↵ective way of solving
> reinforcement learning problems, and it is now clear that these problems are closely
> related to optimal control problems, particularly stochastic optimal control problems
> such as those formulated as MDPs. Accordingly, we must consider the solution methods
> of optimal control, such as dynamic programming, also to be reinforcement learning
> methods. Because almost all of the conventional methods require complete knowledge
> of the system to be controlled, it feels a little unnatural to say that they are part of
> reinforcement learning. On the other hand, many dynamic programming algorithms are
> incremental and iterative. Like learning methods, they gradually reach the correct answer
> through successive approximations. As we show in the rest of this book, these similarities
> are far more than superﬁcial. The theories and solution methods for the cases of complete
> and incomplete knowledge are so closely related that we feel they must be considered
> together as part of the same subject matter.
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 37 · book page 15 · b04 · lines 1451–1458 · [[AI Engineer - Attachments/RLbook2020.pdf#page=37|PDF page 37]]

> ````text
> Let us return now to the other major thread leading to the modern ﬁeld of reinforcement
> learning, the thread centered on the idea of trial-and-error learning. We only touch on
> the major points of contact here, taking up this topic in more detail in Section 14.3.
> According to American psychologist R. S. Woodworth (1938) the idea of trial-and-error
> learning goes as far back as the 1850s to Alexander Bain’s discussion of learning by
> “groping and experiment” and more explicitly to the British ethologist and psychologist
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 37 · book page 15 · b05 · lines 1462–1466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=37|PDF page 37]]

> ````text
> Conway Lloyd Morgan’s 1894 use of the term to describe his observations of animal
> behavior. Perhaps the ﬁrst to succinctly express the essence of trial-and-error learning as
> a principle of learning was Edward Thorndike:
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 37 · book page 15 · b06 · lines 1470–1479 · [[AI Engineer - Attachments/RLbook2020.pdf#page=37|PDF page 37]]

> ````text
> Of several responses made to the same situation, those which are accompanied
> or closely followed by satisfaction to the animal will, other things being
> equal, be more ﬁrmly connected with the situation, so that, when it recurs,
> they will be more likely to recur; those which are accompanied or closely
> followed by discomfort to the animal will, other things being equal, have their
> connections with that situation weakened, so that, when it recurs, they will
> be less likely to occur. The greater the satisfaction or discomfort, the greater
> the strengthening or weakening of the bond. (Thorndike, 1911, p. 244)
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 37 · book page 15 · b07 · lines 1483–1489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=37|PDF page 37]]

> ````text
> Thorndike called this the “Law of E↵ect” because it describes the e↵ect of reinforcing
> events on the tendency to select actions. Thorndike later modiﬁed the law to better
> account for subsequent data on animal learning (such as di↵erences between the e↵ects
> of reward and punishment), and the law in its various forms has generated considerable
> controversy among learning theorists (e.g., see Gallistel, 2005; Herrnstein, 1970; Kimble,
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 38 · book page 16 · b02 · lines 1504–1510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=38|PDF page 38]]

> ````text
> 1961, 1967; Mazur, 1994). Despite this, the Law of E↵ect—in one form or another—is
> widely regarded as a basic principle underlying much behavior (e.g., Hilgard and Bower,
> 1975; Dennett, 1978; Campbell, 1960; Cziko, 1995). It is the basis of the inﬂuential
> learning theories of Clark Hull (1943, 1952) and the inﬂuential experimental methods of
> B. F. Skinner (1938).
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 38 · book page 16 · b03 · lines 1514–1526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=38|PDF page 38]]

> ````text
> The term “reinforcement” in the context of animal learning came into use well after
> Thorndike’s expression of the Law of E↵ect, ﬁrst appearing in this context (to the best of
> our knowledge) in the 1927 English translation of Pavlov’s monograph on conditioned
> reﬂexes. Pavlov described reinforcement as the strengthening of a pattern of behavior due
> to an animal receiving a stimulus—a reinforcer—in an appropriate temporal relationship
> with another stimulus or with a response. Some psychologists extended the idea of
> reinforcement to include weakening as well as strengthening of behavior, and extended
> the idea of a reinforcer to include possibly the omission or termination of stimulus. To be
> considered a reinforcer, the strengthening or weakening must persist after the reinforcer
> is withdrawn; a stimulus that merely attracts an animal’s attention or that energizes its
> behavior without producing lasting changes would not be considered a reinforcer.
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 38 · book page 16 · b04 · lines 1530–1535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=38|PDF page 38]]

> ````text
> The idea of implementing trial-and-error learning in a computer appeared among the
> earliest thoughts about the possibility of artiﬁcial intelligence. In a 1948 report, Alan
> Turing described a design for a “pleasure-pain system” that worked along the lines of the
> Law of E↵ect:
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 38 · book page 16 · b05 · lines 1539–1545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=38|PDF page 38]]

> ````text
> When a conﬁguration is reached for which the action is undetermined, a
> random choice for the missing data is made and the appropriate entry is made
> in the description, tentatively, and is applied. When a pain stimulus occurs
> all tentative entries are cancelled, and when a pleasure stimulus occurs they
> are all made permanent. (Turing, 1948)
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 38 · book page 16 · b06 · lines 1549–1566 · [[AI Engineer - Attachments/RLbook2020.pdf#page=38|PDF page 38]]

> ````text
> Many ingenious electro-mechanical machines were constructed that demonstrated trial-
> and-error learning. The earliest may have been a machine built by Thomas Ross (1933)
> that was able to ﬁnd its way through a simple maze and remember the path through
> the settings of switches. In 1951 W. Grey Walter built a version of his “mechanical
> tortoise” (Walter, 1950) capable of a simple form of learning. In 1952 Claude Shannon
> demonstrated a maze-running mouse named Theseus that used trial and error to ﬁnd
> its way through a maze, with the maze itself remembering the successful directions
> via magnets and relays under its ﬂoor (see also Shannon, 1951). J. A. Deutsch (1954)
> described a maze-solving machine based on his behavior theory (Deutsch, 1953) that
> has some properties in common with model-based reinforcement learning (Chapter 8).
> In his PhD dissertation, Marvin Minsky (1954) discussed computational models of
> reinforcement learning and described his construction of an analog machine composed of
> components he called SNARCs (Stochastic Neural-Analog Reinforcement Calculators)
> meant to resemble modiﬁable synaptic connections in the brain (Chapter 15). The
> web site cyberneticzoo.com contains a wealth of information on these and many other
> electro-mechanical learning machines.
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 38 · book page 16 · b07 · lines 1570–1574 · [[AI Engineer - Attachments/RLbook2020.pdf#page=38|PDF page 38]]

> ````text
> Building electro-mechanical learning machines gave way to programming digital com-
> puters to perform various types of learning, some of which implemented trial-and-error
> learning. Farley and Clark (1954) described a digital simulation of a neural-network
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 39 · book page 17 · b02 · lines 1589–1606 · [[AI Engineer - Attachments/RLbook2020.pdf#page=39|PDF page 39]]

> ````text
> learning machine that learned by trial and error. But their interests soon shifted from
> trial-and-error learning to generalization and pattern recognition, that is, from reinforce-
> ment learning to supervised learning (Clark and Farley, 1955). This began a pattern
> of confusion about the relationship between these types of learning. Many researchers
> seemed to believe that they were studying reinforcement learning when they were actually
> studying supervised learning. For example, artiﬁcial neural network pioneers such as
> Rosenblatt (1962) and Widrow and Ho↵(1960) were clearly motivated by reinforcement
> learning—they used the language of rewards and punishments—but the systems they
> studied were supervised learning systems suitable for pattern recognition and perceptual
> learning. Even today, some researchers and textbooks minimize or blur the distinction
> between these types of learning. For example, some textbooks have used the term “trial-
> and-error” to describe artiﬁcial neural networks that learn from training examples. This
> is an understandable confusion because these networks use error information to update
> connection weights, but this misses the essential character of trial-and-error learning as
> selecting actions on the basis of evaluative feedback that does not rely on knowledge of
> what the correct action should be.
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 39 · book page 17 · b03 · lines 1610–1616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=39|PDF page 39]]

> ````text
> Partly as a result of these confusions, research into genuine trial-and-error learning
> became rare in the 1960s and 1970s, although there were notable exceptions. In the 1960s
> the terms “reinforcement” and “reinforcement learning” were used in the engineering
> literature for the ﬁrst time to describe engineering uses of trial-and-error learning (e.g.,
> Waltz and Fu, 1965; Mendel, 1966; Fu, 1970; Mendel and McClaren, 1970). Particularly
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 39 · book page 17 · b04 · lines 1620–1628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=39|PDF page 39]]

> ````text
> inﬂuential was Minsky’s paper “Steps Toward Artiﬁcial Intelligence” (Minsky, 1961),
> which discussed several issues relevant to trial-and-error learning, including prediction,
> expectation, and what he called the basic credit-assignment problem for complex rein-
> forcement learning systems: How do you distribute credit for success among the many
> decisions that may have been involved in producing it? All of the methods we discuss in
> this book are, in a sense, directed toward solving this problem. Minsky’s paper is well
> worth reading today.
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 39 · book page 17 · b05 · lines 1632–1636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=39|PDF page 39]]

> ````text
> In the next few paragraphs we discuss some of the other exceptions and partial
> exceptions to the relative neglect of computational and theoretical study of genuine
> trial-and-error learning in the 1960s and 1970s.
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 39 · book page 17 · b06 · lines 1640–1645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=39|PDF page 39]]

> ````text
> One exception was the work of the New Zealand researcher John Andreae, who
> developed a system called STeLLA that learned by trial and error in interaction with
> its environment. This system included an internal model of the world and, later, an
> “internal monologue” to deal with problems of hidden state (Andreae, 1963, 1969; Andreae
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 39 · book page 17 · b07 · lines 1649–1658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=39|PDF page 39]]

> ````text
> and Cashin, 1969).
> Andreae’s later work (1977) placed more emphasis on learning
> from a teacher, but still included learning by trial and error, with the generation of
> novel events being one of the system’s goals. A feature of this work was a “leakback
> process,” elaborated more fully in Andreae (1998), that implemented a credit-assignment
> mechanism similar to the backing-up update operations that we describe. Unfortunately,
> his pioneering research was not well known and did not greatly impact subsequent
> reinforcement learning research. Recent summaries are available (Andreae, 2017a,b).
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 39 · book page 17 · b08 · lines 1662–1665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=39|PDF page 39]]

> ````text
> More inﬂuential was the work of Donald Michie. In 1961 and 1963 he described a
> simple trial-and-error learning system for learning how to play tic-tac-toe (or naughts
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 40 · book page 18 · b02 · lines 1680–1698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=40|PDF page 40]]

> ````text
> and crosses) called MENACE (for Matchbox Educable Naughts and Crosses Engine). It
> consisted of a matchbox for each possible game position, each matchbox containing a
> number of colored beads, a di↵erent color for each possible move from that position. By
> drawing a bead at random from the matchbox corresponding to the current game position,
> one could determine MENACE’s move. When a game was over, beads were added to
> or removed from the boxes used during play to reward or punish MENACE’s decisions.
> Michie and Chambers (1968) described another tic-tac-toe reinforcement learner called
> GLEE (Game Learning Expectimaxing Engine) and a reinforcement learning controller
> called BOXES. They applied BOXES to the task of learning to balance a pole hinged to
> a movable cart on the basis of a failure signal occurring only when the pole fell or the
> cart reached the end of a track. This task was adapted from the earlier work of Widrow
> and Smith (1964), who used supervised learning methods, assuming instruction from a
> teacher already able to balance the pole. Michie and Chambers’s version of pole-balancing
> is one of the best early examples of a reinforcement learning task under conditions of
> incomplete knowledge. It inﬂuenced much later work in reinforcement learning, beginning
> with some of our own studies (Barto, Sutton, and Anderson, 1983; Sutton, 1984). Michie
> (1974) consistently emphasized trial and error and learning as essential aspects of artiﬁcial
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 40 · book page 18 · b03 · lines 1702–1704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=40|PDF page 40]]

> ````text
> intelligence.
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 40 · book page 18 · b04 · lines 1708–1720 · [[AI Engineer - Attachments/RLbook2020.pdf#page=40|PDF page 40]]

> ````text
> Widrow, Gupta, and Maitra (1973) modiﬁed the Least-Mean-Square (LMS) algorithm
> of Widrow and Ho↵(1960) to produce a reinforcement learning rule that could learn
> from success and failure signals instead of from training examples. They called this form
> of learning “selective bootstrap adaptation” and described it as “learning with a critic”
> instead of “learning with a teacher.” They analyzed this rule and showed how it could
> learn to play blackjack. This was an isolated foray into reinforcement learning by Widrow,
> whose contributions to supervised learning were much more inﬂuential. Our use of the
> term “critic” is derived from Widrow, Gupta, and Maitra’s paper. Buchanan, Mitchell,
> Smith, and Johnson (1978) independently used the term critic in the context of machine
> learning (see also Dietterich and Buchanan, 1984), but for them a critic was an expert
> system able to do more than evaluate performance.
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 40 · book page 18 · b05 · lines 1724–1742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=40|PDF page 40]]

> ````text
> Research on learning automata had a more direct inﬂuence on the trial-and-error
> thread leading to modern reinforcement learning research. These are methods for solving
> a nonassociative, purely selectional learning problem known as the k-armed bandit by
> analogy to a slot machine, or “one-armed bandit,” except with k levers (see Chapter 2).
> Learning automata are simple, low-memory machines for improving the probability
> of reward in these problems. Learning automata originated with work in the 1960s
> of the Russian mathematician and physicist M. L. Tsetlin and colleagues (published
> posthumously in Tsetlin, 1973) and has been extensively developed since then within
> engineering (see Narendra and Thathachar, 1974, 1989). These developments included the
> study of stochastic learning automata, which are methods for updating action probabilities
> on the basis of reward signals. Although not developed in the tradition of stochastic
> learning automata, Harth and Tzanakou’s (1974) Alopex algorithm (for Algorithm of
> pattern extraction) is a stochastic method for detecting correlations between actions and
> reinforcement that inﬂuenced some of our early research (Barto, Sutton, and Brouwer,
> 1981). Stochastic learning automata were foreshadowed by earlier work in psychology,
> beginning with William Estes’ (1950) e↵ort toward a statistical theory of learning and
> further developed by others (e.g., Bush and Mosteller, 1955; Sternberg, 1963).
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 41 · book page 19 · b02 · lines 1757–1774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=41|PDF page 41]]

> ````text
> The statistical learning theories developed in psychology were adopted by researchers in
> economics, leading to a thread of research in that ﬁeld devoted to reinforcement learning.
> This work began in 1973 with the application of Bush and Mosteller’s learning theory to
> a collection of classical economic models (Cross, 1973). One goal of this research was to
> study artiﬁcial agents that act more like real people than do traditional idealized economic
> agents (Arthur, 1991). This approach expanded to the study of reinforcement learning
> in the context of game theory. Reinforcement learning in economics developed largely
> independently of the early work in reinforcement learning in artiﬁcial intelligence, though
> game theory remains a topic of interest in both ﬁelds (beyond the scope of this book).
> Camerer (2011) discusses the reinforcement learning tradition in economics, and Now´e,
> Vrancx, and De Hauwere (2012) provide an overview of the subject from the point of view
> of multi-agent extensions to the approach that we introduce in this book. Reinforcement
> learning in the context of game theory is a much di↵erent subject than reinforcement
> learning used in programs to play tic-tac-toe, checkers, and other recreational games. See,
> for example, Szita (2012) for an overview of this aspect of reinforcement learning and
> games.
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 41 · book page 19 · b03 · lines 1778–1794 · [[AI Engineer - Attachments/RLbook2020.pdf#page=41|PDF page 41]]

> ````text
> John Holland (1975) outlined a general theory of adaptive systems based on selectional
> principles.
> His early work concerned trial and error primarily in its nonassociative
> form, as in evolutionary methods and the k-armed bandit. In 1976 and more fully in
> 1986, he introduced classiﬁer systems, true reinforcement learning systems including
> association and value functions. A key component of Holland’s classiﬁer systems was
> the “bucket-brigade algorithm” for credit assignment, which is closely related to the
> temporal di↵erence algorithm used in our tic-tac-toe example and discussed in Chapter 6.
> Another key component was a genetic algorithm, an evolutionary method whose role was
> to evolve useful representations. Classiﬁer systems have been extensively developed by
> many researchers to form a major branch of reinforcement learning research (reviewed by
> Urbanowicz and Moore, 2009), but genetic algorithms—which we do not consider to be
> reinforcement learning systems by themselves—have received much more attention, as
> have other approaches to evolutionary computation (e.g., Fogel, Owens and Walsh, 1966;
> Koza, 1992).
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 41 · book page 19 · b04 · lines 1798–1813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=41|PDF page 41]]

> ````text
> The individual most responsible for reviving the trial-and-error thread of reinforcement
> learning within artiﬁcial intelligence was Harry Klopf (1972, 1975, 1982). Klopf recognized
> that essential aspects of adaptive behavior were being lost as learning researchers came
> to focus almost exclusively on supervised learning. What was missing, according to
> Klopf, were the hedonic aspects of behavior: the drive to achieve some result from the
> environment, to control the environment toward desired ends and away from undesired
> ends (see Section 15.9). This is the essential idea of trial-and-error learning. Klopf’s
> ideas were especially inﬂuential on the authors because our assessment of them (Barto
> and Sutton, 1981a) led to our appreciation of the distinction between supervised and
> reinforcement learning, and to our eventual focus on reinforcement learning. Much of
> the early work that we and colleagues accomplished was directed toward showing that
> reinforcement learning and supervised learning were indeed di↵erent (Barto, Sutton, and
> Brouwer, 1981; Barto and Sutton, 1981b; Barto and Anandan, 1985). Other studies
> showed how reinforcement learning could address important problems in artiﬁcial neural
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 42 · book page 20 · b02 · lines 1828–1839 · [[AI Engineer - Attachments/RLbook2020.pdf#page=42|PDF page 42]]

> ````text
> network learning, in particular, how it could produce learning algorithms for multilayer
> networks (Barto, Anderson, and Sutton, 1982; Barto and Anderson, 1985; Barto, 1985,
> 1986; Barto and Jordan, 1987; see Section 15.10).
> We turn now to the third thread to the history of reinforcement learning, that concerning
> temporal-di↵erence learning. Temporal-di↵erence learning methods are distinctive in
> being driven by the di↵erence between temporally successive estimates of the same
> quantity—for example, of the probability of winning in the tic-tac-toe example. This
> thread is smaller and less distinct than the other two, but it has played a particularly
> important role in the ﬁeld, in part because temporal-di↵erence methods seem to be new
> and unique to reinforcement learning.
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 42 · book page 20 · b03 · lines 1843–1852 · [[AI Engineer - Attachments/RLbook2020.pdf#page=42|PDF page 42]]

> ````text
> The origins of temporal-di↵erence learning are in part in animal learning psychology,
> in particular, in the notion of secondary reinforcers. A secondary reinforcer is a stimulus
> that has been paired with a primary reinforcer such as food or pain and, as a result, has
> come to take on similar reinforcing properties. Minsky (1954) may have been the ﬁrst to
> realize that this psychological principle could be important for artiﬁcial learning systems.
> Arthur Samuel (1959) was the ﬁrst to propose and implement a learning method that
> included temporal-di↵erence ideas, as part of his celebrated checkers-playing program
> (Section 16.2).
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 42 · book page 20 · b04 · lines 1856–1864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=42|PDF page 42]]

> ````text
> Samuel made no reference to Minsky’s work or to possible connections to animal
> learning. His inspiration apparently came from Claude Shannon’s (1950) suggestion that
> a computer could be programmed to use an evaluation function to play chess, and that it
> might be able to improve its play by modifying this function online. (It is possible that
> these ideas of Shannon’s also inﬂuenced Bellman, but we know of no evidence for this.)
> Minsky (1961) extensively discussed Samuel’s work in his “Steps” paper, suggesting the
> connection to secondary reinforcement theories, both natural and artiﬁcial.
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 42 · book page 20 · b05 · lines 1868–1882 · [[AI Engineer - Attachments/RLbook2020.pdf#page=42|PDF page 42]]

> ````text
> As we have discussed, in the decade following the work of Minsky and Samuel, little
> computational work was done on trial-and-error learning, and apparently no computational
> work at all was done on temporal-di↵erence learning. In 1972, Klopf brought trial-and-
> error learning together with an important component of temporal-di↵erence learning.
> Klopf was interested in principles that would scale to learning in large systems, and thus
> was intrigued by notions of local reinforcement, whereby subcomponents of an overall
> learning system could reinforce one another. He developed the idea of “generalized
> reinforcement,” whereby every component (nominally, every neuron) views all of its
> inputs in reinforcement terms: excitatory inputs as rewards and inhibitory inputs as
> punishments. This is not the same idea as what we now know as temporal-di↵erence
> learning, and in retrospect it is farther from it than was Samuel’s work. On the other
> hand, Klopf linked the idea with trial-and-error learning and related it to the massive
> empirical database of animal learning psychology.
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 42 · book page 20 · b06 · lines 1886–1893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=42|PDF page 42]]

> ````text
> Sutton (1978a,b,c) developed Klopf’s ideas further, particularly the links to animal
> learning theories, describing learning rules driven by changes in temporally successive
> predictions. He and Barto reﬁned these ideas and developed a psychological model of
> classical conditioning based on temporal-di↵erence learning (Sutton and Barto, 1981a;
> Barto and Sutton, 1982). There followed several other inﬂuential psychological models of
> classical conditioning based on temporal-di↵erence learning (e.g., Klopf, 1988; Moore et al.,
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 43 · book page 21 · b02 · lines 1908–1913 · [[AI Engineer - Attachments/RLbook2020.pdf#page=43|PDF page 43]]

> ````text
> 1986; Sutton and Barto, 1987, 1990). Some neuroscience models developed at this time
> are well interpreted in terms of temporal-di↵erence learning (Hawkins and Kandel, 1984;
> Byrne, Gingrich, and Baxter, 1990; Gelperin, Hopﬁeld, and Tank, 1985; Tesauro, 1986;
> Friston et al., 1994), although in most cases there was no historical connection.
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 43 · book page 21 · b03 · lines 1917–1934 · [[AI Engineer - Attachments/RLbook2020.pdf#page=43|PDF page 43]]

> ````text
> Our early work on temporal-di↵erence learning was strongly inﬂuenced by animal
> learning theories and by Klopf’s work. Relationships to Minsky’s “Steps” paper and to
> Samuel’s checkers players were recognized only afterward. By 1981, however, we were
> fully aware of all the prior work mentioned above as part of the temporal-di↵erence and
> trial-and-error threads. At this time we developed a method for using temporal-di↵erence
> learning combined with trial-and-error learning, known as the actor–critic architecture,
> and applied this method to Michie and Chambers’s pole-balancing problem (Barto,
> Sutton, and Anderson, 1983). This method was extensively studied in Sutton’s (1984)
> PhD dissertation and extended to use backpropagation neural networks in Anderson’s
> (1986) PhD dissertation.
> Around this time, Holland (1986) incorporated temporal-
> di↵erence ideas explicitly into his classiﬁer systems in the form of his bucket-brigade
> algorithm. A key step was taken by Sutton (1988) by separating temporal-di↵erence
> learning from control, treating it as a general prediction method.
> That paper also
> introduced the TD(λ) algorithm and proved some of its convergence properties.
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 43 · book page 21 · b04 · lines 1938–1945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=43|PDF page 43]]

> ````text
> As we were ﬁnalizing our work on the actor–critic architecture in 1981, we discovered
> a paper by Ian Witten (1977, 1976a) which appears to be the earliest publication of a
> temporal-di↵erence learning rule. He proposed the method that we now call tabular TD(0)
> for use as part of an adaptive controller for solving MDPs. This work was ﬁrst submitted
> for journal publication in 1974 and also appeared in Witten’s 1976 PhD dissertation.
> Witten’s work was a descendant of Andreae’s early experiments with STeLLA and other
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 43 · book page 21 · b05 · lines 1949–1953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=43|PDF page 43]]

> ````text
> trial-and-error learning systems. Thus, Witten’s 1977 paper spanned both major threads
> of reinforcement learning research—trial-and-error learning and optimal control—while
> making a distinct early contribution to temporal-di↵erence learning.
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 43 · book page 21 · b06 · lines 1957–1963 · [[AI Engineer - Attachments/RLbook2020.pdf#page=43|PDF page 43]]

> ````text
> The temporal-di↵erence and optimal control threads were fully brought together
> in 1989 with Chris Watkins’s development of Q-learning.
> This work extended and
> integrated prior work in all three threads of reinforcement learning research. Paul Werbos
> (1987) contributed to this integration by arguing for the convergence of trial-and-error
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 43 · book page 21 · b07 · lines 1967–1973 · [[AI Engineer - Attachments/RLbook2020.pdf#page=43|PDF page 43]]

> ````text
> learning and dynamic programming since 1977. By the time of Watkins’s work there had
> been tremendous growth in reinforcement learning research, primarily in the machine
> learning subﬁeld of artiﬁcial intelligence, but also in artiﬁcial neural networks and artiﬁcial
> intelligence more broadly. In 1992, the remarkable success of Gerry Tesauro’s backgammon
> playing program, TD-Gammon, brought additional attention to the ﬁeld.
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 43 · book page 21 · b08 · lines 1977–1986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=43|PDF page 43]]

> ````text
> In the time since publication of the ﬁrst edition of this book, a ﬂourishing subﬁeld of
> neuroscience developed that focuses on the relationship between reinforcement learning
> algorithms and reinforcement learning in the nervous system. Most responsible for this is
> an uncanny similarity between the behavior of temporal-di↵erence algorithms and the
> activity of dopamine producing neurons in the brain, as pointed out by a number of
> researchers (Friston et al., 1994; Barto, 1995a; Houk, Adams, and Barto, 1995; Montague,
> Dayan, and Sejnowski, 1996; and Schultz, Dayan, and Montague, 1997). Chapter 15
> provides an introduction to this exciting aspect of reinforcement learning. Other important
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 44 · book page 22 · b02 · lines 2001–2005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=44|PDF page 44]]

> ````text
> contributions made in the recent history of reinforcement learning are too numerous to
> mention in this brief account; we cite many of these at the end of the individual chapters
> in which they arise.
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 44 · book page 22 · b04 · lines 2015–2026 · [[AI Engineer - Attachments/RLbook2020.pdf#page=44|PDF page 44]]

> ````text
> For additional general coverage of reinforcement learning, we refer the reader to the
> books by Szepesv´ari (2010), Bertsekas and Tsitsiklis (1996), Kaelbling (1993a), and
> Sugiyama, Hachiya, and Morimura (2013). Books that take a control or operations research
> perspective include those of Si, Barto, Powell, and Wunsch (2004), Powell (2011), Lewis
> and Liu (2012), and Bertsekas (2012). Cao’s (2009) review places reinforcement learning
> in the context of other approaches to learning and optimization of stochastic dynamic
> systems. Three special issues of the journal Machine Learning focus on reinforcement
> learning: Sutton (1992a), Kaelbling (1996), and Singh (2002). Useful surveys are provided
> by Barto (1995b); Kaelbling, Littman, and Moore (1996); and Keerthi and Ravindran
> (1997). The volume edited by Weiring and van Otterlo (2012) provides an excellent
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 44 · book page 22 · b05 · lines 2030–2032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=44|PDF page 44]]

> ````text
> overview of recent developments.
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 44 · book page 22 · b06 · lines 2036–2039 · [[AI Engineer - Attachments/RLbook2020.pdf#page=44|PDF page 44]]

> ````text
> 1.2
> The example of Phil’s breakfast in this chapter was inspired by Agre (1988).
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH01 Introduction|Source note]] · PDF page 44 · book page 22 · b07 · lines 2043–2047 · [[AI Engineer - Attachments/RLbook2020.pdf#page=44|PDF page 44]]

> ````text
> 1.5
> The temporal-di↵erence method used in the tic-tac-toe example is developed in
> Chapter 6.
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch01",
  "raw": "Sutton and Barto — RLbook — CH01 Introduction.md",
  "title": "Sutton and Barto · Introduction (PDF 23–44)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 23,
    "last": 44
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-introduction": [
      "Sutton and Barto Chapter 1 introduction",
      "artifact",
      "Textbook introduction to the problem, systems, applications and early history of reinforcement learning."
    ],
    "rlbook-learning-agent": [
      "Reinforcement learning decision-making agent",
      "agent",
      "The learner that receives observations and reward feedback and chooses actions."
    ],
    "finite-markov-decision-process": [
      "Finite Markov decision process",
      "concept",
      "Discrete controlled process with finite state, action, and reward sets and Markov transition dynamics."
    ],
    "rl-exploration-exploitation": [
      "Exploration–exploitation trade-off",
      "concept",
      "Choose between leveraging what experience currently indicates is best and gathering evidence about alternatives."
    ],
    "rl-model-based": [
      "Model-based reinforcement learning",
      "method",
      "Use a model of environment behavior to plan or improve how actions are chosen."
    ],
    "rl-model-free": [
      "Model-free reinforcement learning",
      "method",
      "Learn estimates or policies from experience without requiring a transition and reward model."
    ],
    "rl-environment-model": [
      "Environment model used for planning",
      "artifact",
      " predicts consequences of actions, including next states and rewards."
    ],
    "temporal-difference-learning": [
      "Temporal-difference learning",
      "method",
      "Update a prediction toward a later prediction and observed feedback rather than waiting for an entire outcome."
    ],
    "sutton-barto-tictactoe": [
      "Sutton and Barto tic-tac-toe value learning",
      "process",
      "Learn a table of win probabilities from repeated games and propagate better predictions along in-game transitions."
    ],
    "sutton-ttt-init": [
      "Seed tic-tac-toe state values",
      "step",
      "Set win states to one, loss or draw states to zero and initial intermediate estimates to one half."
    ],
    "sutton-ttt-pick": [
      "Select the next game move",
      "step",
      "Normally choose the available successor with the largest estimated win probability; sometimes choose an exploratory move."
    ],
    "sutton-ttt-update": [
      "Update value toward successor",
      "step",
      "After a greedy move, update the earlier state's estimate toward the later state's estimate."
    ],
    "sutton-ttt-end": [
      "End game at a terminal outcome",
      "step",
      "Use terminal outcome as the end of the episode and restart for further experience."
    ],
    "rl-early-history": [
      "Early history of reinforcement learning",
      "artifact",
      "Authors' historical account of trial-and-error learning, optimal control and temporal-difference origins."
    ],
    "rl-thorndike-law-of-effect": [
      "Thorndike's law of effect",
      "concept",
      "Behavioral regularity relating consequences to likelihood of repeating an action in a similar situation."
    ],
    "menace-tic-tac-toe": [
      "MENACE tic-tac-toe learning machine",
      "implementation",
      "Michie's matchbox-based learner with action-selection bead counts per board position."
    ],
    "markov-decision-process": [
      "Markov decision process",
      "environment",
      "A sequential decision model in which current state and action determine the distribution over the next state and reward."
    ],
    "supervised-learning": [
      "Supervised learning",
      "method",
      "Fits a mapping from examples paired with desired outputs supplied by a supervisor."
    ],
    "unsupervised-learning": [
      "Unsupervised learning",
      "method",
      "Infers structure from unlabeled data."
    ],
    "rl-evolutionary-policy-search": [
      "Evolutionary search over policies",
      "method",
      "Evaluates whole static policies by the reward earned over extended interaction, then selects and varies successful policies."
    ],
    "rl-state-generalization": [
      "Generalization across states",
      "concept",
      "A learned approximator transfers information from observed states to related unseen states."
    ],
    "rl-hierarchical-actions": [
      "Hierarchical reinforcement learning actions",
      "concept",
      "At an abstract decision level an action may run a lower-level sequence or a full problem-solving procedure."
    ],
    "td-gammon": [
      "TD-Gammon",
      "system",
      "Tesauro's backgammon player combining temporal-difference learning with a learned neural-network value approximator."
    ],
    "rl-temporal-credit-assignment": [
      "Temporal credit assignment",
      "problem",
      "Identifying which earlier decisions helped produce a later result."
    ],
    "rl-secondary-reinforcement": [
      "Secondary reinforcement",
      "concept",
      "A stimulus acquires reinforcing properties through association with a primary reinforcer."
    ],
    "rl-turing-pleasure-pain": [
      "Turing's pleasure-pain system",
      "system",
      "Tentative random choices become permanent in response to a pleasure signal and are cancelled in response to pain."
    ],
    "rlbook-intro-applications": [
      "Introductory examples of sequential behavior",
      "artifact",
      "Examples connecting planning, learning and delayed consequences across engineered and biological settings."
    ],
    "rlbook-ttt-exercises": [
      "Tic-tac-toe learning exercises",
      "task",
      "Questions about self-play, symmetry, greedy actions, exploration and improving a learned player."
    ],
    "optimal-control": [
      "Optimal control",
      "method",
      "Selects control actions to maximize or minimize a performance criterion for a dynamical system over time."
    ],
    "stella-learning-system": [
      "STeLLA",
      "system",
      "Andreae's trial-and-error learning system using a model and later an internal monologue."
    ],
    "widrow-selective-bootstrap": [
      "Selective bootstrap adaptation",
      "method",
      "A modification of least-mean-square learning driven by success and failure feedback."
    ],
    "learning-automata": [
      "Learning automata",
      "method",
      "Adaptive action selection systems historically studied for bandit problems."
    ],
    "holland-classifier-systems": [
      "Holland's classifier systems",
      "method",
      "Adaptive rule-based systems that associate actions with situations and assign credit across interacting rules."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-introduction",
      "description",
      [
        "r01",
        "r02"
      ]
    ],
    [
      "rlbook-introduction",
      "uses",
      "reinforcement-learning",
      "definition",
      [
        "r03",
        "r04",
        "r06",
        "r08",
        "r142"
      ]
    ],
    [
      "reinforcement-learning",
      "uses",
      "markov-decision-process",
      "description",
      [
        "r09",
        "r143"
      ],
      {
        "scope": "The book uses the optimal control of incompletely known MDPs to formalize the problem."
      }
    ],
    [
      "reinforcement-learning",
      "uses",
      "rl-exploration-exploitation",
      "definition",
      [
        "r16"
      ],
      {
        "exploitation": "Choose actions estimated to pay well.",
        "exploration": "Try actions to learn whether they pay better."
      }
    ],
    [
      "rlbook-learning-agent",
      "uses",
      "rl-environment",
      "description",
      [
        "r17",
        "r18",
        "r19",
        "r20",
        "r23",
        "r36",
        "r37",
        "r38",
        "r41"
      ]
    ],
    [
      "rlbook-learning-agent",
      "uses",
      "rl-policy",
      "definition",
      [
        "r43",
        "r44"
      ]
    ],
    [
      "rl-policy",
      "consumes",
      "rl-state",
      "definition",
      [
        "r44",
        "r54"
      ]
    ],
    [
      "reinforcement-learning",
      "requires",
      "rl-reward-signal",
      "definition",
      [
        "r06",
        "r45"
      ]
    ],
    [
      "rl-state-value",
      "uses",
      "rl-return",
      "definition",
      [
        "r46",
        "r47",
        "r48",
        "r51",
        "r144"
      ]
    ],
    [
      "rl-state-value",
      "consumes",
      "rl-state",
      "definition",
      [
        "r54"
      ]
    ],
    [
      "rl-model-based",
      "uses",
      "rl-environment-model",
      "definition",
      [
        "r52",
        "r130"
      ]
    ],
    [
      "rl-model-free",
      "subtype_of",
      "reinforcement-learning",
      "definition",
      [
        "r131"
      ]
    ],
    [
      "rl-model-based",
      "subtype_of",
      "reinforcement-learning",
      "definition",
      [
        "r52"
      ]
    ],
    [
      "rlbook-introduction",
      "uses",
      "sutton-barto-tictactoe",
      "illustration",
      [
        "r60",
        "r61",
        "r66",
        "r70",
        "r122"
      ],
      {
        "scope": "A fixed opponent gives a simple setting for learning through interaction."
      }
    ],
    [
      "sutton-barto-tictactoe",
      "uses",
      "tic-tac-toe-board",
      "illustration",
      [
        "r66",
        "r67"
      ],
      {}
    ],
    [
      "sutton-barto-tictactoe",
      "uses",
      "rl-state-value",
      "illustration",
      [
        "r72",
        "r121"
      ]
    ],
    [
      "sutton-ttt-pick",
      "applies",
      "rl-exploration-exploitation",
      "illustration",
      [
        "r73",
        "r110"
      ]
    ],
    [
      "sutton-ttt-update",
      "applies",
      "temporal-difference-learning",
      "illustration",
      [
        "r74",
        "r110",
        "r117"
      ]
    ],
    [
      "sutton-ttt-update",
      "has_value",
      {
        "value": "V(S) ← V(S) + α[V(S′) − V(S)]",
        "datatype": "math"
      },
      "illustration",
      [
        "r74",
        "r117"
      ],
      {
        "conditions": "One update over successive visited positions after greedy, non-exploratory moves in the example."
      }
    ],
    [
      "sutton-barto-tictactoe",
      "has_constraint",
      "rl-environment-model",
      "illustration",
      [
        "r130"
      ],
      {
        "scope": "Lookahead of the player's own legal moves is available. It does not require a model of the opponent."
      }
    ],
    [
      "rlbook-introduction",
      "uses",
      "rl-early-history",
      "description",
      [
        "r145",
        "r146",
        "r149"
      ]
    ],
    [
      "rl-early-history",
      "contains",
      "rl-thorndike-law-of-effect",
      "reported",
      [
        "r150",
        "r164"
      ]
    ],
    [
      "rl-early-history",
      "contains",
      "menace-tic-tac-toe",
      "reported",
      [
        "r181"
      ]
    ],
    [
      "rl-early-history",
      "contains",
      "temporal-difference-learning",
      "description",
      [
        "r193",
        "r200"
      ]
    ],
    [
      "sutton-barto-tictactoe",
      "has_step",
      "sutton-ttt-init",
      "illustration",
      [
        "r72"
      ]
    ],
    [
      "sutton-barto-tictactoe",
      "has_step",
      "sutton-ttt-pick",
      "illustration",
      [
        "r73"
      ]
    ],
    [
      "sutton-barto-tictactoe",
      "has_step",
      "sutton-ttt-update",
      "illustration",
      [
        "r74"
      ]
    ],
    [
      "sutton-barto-tictactoe",
      "has_step",
      "sutton-ttt-end",
      "illustration",
      [
        "r66"
      ]
    ],
    [
      "sutton-ttt-init",
      "precedes",
      "sutton-ttt-pick",
      "description",
      [
        "r72",
        "r73"
      ],
      {
        "workflow": "sutton-barto-tictactoe"
      }
    ],
    [
      "sutton-ttt-pick",
      "branches_to",
      "sutton-ttt-update",
      "description",
      [
        "r73",
        "r74",
        "r110"
      ],
      {
        "workflow": "sutton-barto-tictactoe",
        "condition": "Greedy move supplies the next state prediction."
      }
    ],
    [
      "sutton-ttt-update",
      "repeats",
      "sutton-ttt-pick",
      "description",
      [
        "r73",
        "r74"
      ],
      {
        "workflow": "sutton-barto-tictactoe",
        "condition": "Continue playing before a terminal outcome."
      }
    ],
    [
      "sutton-ttt-pick",
      "branches_to",
      "sutton-ttt-end",
      "description",
      [
        "r66"
      ],
      {
        "workflow": "sutton-barto-tictactoe",
        "condition": "The game reaches a terminal win or draw."
      }
    ],
    [
      "rlbook-introduction",
      "compares",
      "supervised-learning",
      "description",
      [
        "r10"
      ],
      {
        "distinction": "A supervisor provides labeled behavior. In interactive learning experience must be gathered under the learner’s behavior."
      }
    ],
    [
      "rlbook-introduction",
      "compares",
      "unsupervised-learning",
      "description",
      [
        "r11",
        "r12"
      ],
      {
        "distinction": "RL maximizes a reward signal while unsupervised learning searches for hidden structure."
      }
    ],
    [
      "reinforcement-learning",
      "uses",
      "rl-evolutionary-policy-search",
      "description",
      [
        "r55",
        "r58",
        "r59"
      ],
      {
        "scope": "Can solve some reinforcement learning problems by evaluating static candidate policies; the book focuses on learning from interaction."
      }
    ],
    [
      "rl-evolutionary-policy-search",
      "optimizes",
      "rl-policy",
      "description",
      [
        "r55",
        "r71"
      ],
      {
        "feedback": "Aggregate reward per policy over extended interactions"
      }
    ],
    [
      "sutton-barto-tictactoe",
      "has_outcome",
      "rl-optimal-policy",
      "reported",
      [
        "r118"
      ],
      {
        "condition": "Fixed opponent and appropriately reduced step size",
        "scope": "Optimal against that opponent, with possible exploratory actions during learning"
      }
    ],
    [
      "sutton-barto-tictactoe",
      "has_constraint",
      {
        "value": "Keep the step size nonzero to track gradual opponent changes.",
        "datatype": "text"
      },
      "description",
      [
        "r118"
      ],
      {
        "scope": "A nonvanishing step size allows tracking when the opponent slowly changes."
      }
    ],
    [
      "td-gammon",
      "uses",
      "temporal-difference-learning",
      "reported",
      [
        "r124",
        "r125",
        "r204"
      ]
    ],
    [
      "td-gammon",
      "uses",
      "rl-neural-function-approximation",
      "reported",
      [
        "r124",
        "r125"
      ]
    ],
    [
      "rl-neural-function-approximation",
      "supports",
      "rl-state-generalization",
      "description",
      [
        "r125",
        "r128"
      ],
      {
        "example": "Backgammon has approximately 10²⁰ states"
      }
    ],
    [
      "rl-state-generalization",
      "uses",
      "supervised-learning",
      "description",
      [
        "r128"
      ],
      {
        "scope": "A supervised learner can fit a value approximator to the experience collected by the RL system."
      }
    ],
    [
      "reinforcement-learning",
      "supports",
      "rl-hierarchical-actions",
      "description",
      [
        "r132"
      ]
    ],
    [
      "rl-early-history",
      "contains",
      "rl-turing-pleasure-pain",
      "reported",
      [
        "r166",
        "r167"
      ],
      {
        "year": 1948
      }
    ],
    [
      "rl-early-history",
      "contains",
      "rl-temporal-credit-assignment",
      "reported",
      [
        "r174"
      ],
      {
        "attribution": "Minsky’s 1961 paper discussed assigning credit for outcomes across sequences of decisions."
      }
    ],
    [
      "rl-early-history",
      "contains",
      "rl-secondary-reinforcement",
      "reported",
      [
        "r193"
      ]
    ],
    [
      "rl-secondary-reinforcement",
      "contributes_to",
      "temporal-difference-learning",
      "reported",
      [
        "r193"
      ],
      {
        "scope": "Historical influence discussed by the authors, including Minsky and Arthur Samuel."
      }
    ],
    [
      "rl-early-history",
      "contains",
      "td-zero",
      "reported",
      [
        "r201",
        "r202"
      ],
      {
        "attribution": "The authors cite Ian Witten’s published adaptive controller as an early tabular TD(0) algorithm.",
        "publication_year": 1977
      }
    ],
    [
      "rl-early-history",
      "contains",
      "q-learning",
      "reported",
      [
        "r203",
        "r204"
      ],
      {
        "attribution": "Chris Watkins",
        "year": 1989,
        "scope": "Combined temporal-difference learning, trial and error, and optimal control."
      }
    ],
    [
      "rlbook-introduction",
      "contains",
      "rlbook-intro-applications",
      "description",
      [
        "r27",
        "r28",
        "r29",
        "r32",
        "r33",
        "r34",
        "r35"
      ],
      {}
    ],
    [
      "rlbook-intro-applications",
      "has_value",
      {
        "value": "Chess: combine lookahead with position evaluation. Process control: optimize yield, cost and quality against marginal costs. A mobile robot trades continued collection against recharging. Breakfast preparation illustrates interdependent goals and conditional actions.",
        "datatype": "text"
      },
      "illustration",
      [
        "r28",
        "r29",
        "r32",
        "r33",
        "r34",
        "r35"
      ],
      {
        "scope": "The gazelle example illustrates how quickly coordinated action can emerge."
      }
    ],
    [
      "rlbook-introduction",
      "has_value",
      {
        "value": "Reinforcement learning is a goal-directed learning problem linked to AI, statistics, optimization and animal behavior.",
        "datatype": "text"
      },
      "description",
      [
        "r13",
        "r24",
        "r25",
        "r123",
        "r129"
      ],
      {
        "scope": "It applies in adversarial or single-agent settings, and prior knowledge can be encoded in the learning system."
      }
    ],
    [
      "sutton-barto-tictactoe",
      "uses",
      "rl-afterstate",
      "illustration",
      [
        "r61",
        "r62",
        "r63",
        "r64",
        "r65",
        "r66",
        "r67",
        "r68",
        "r77",
        "r78",
        "r79",
        "r80",
        "r81",
        "r82",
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
        "r107",
        "r108",
        "r109",
        "r110",
        "r119"
      ],
      {
        "figure": "1.1",
        "legend": "Solid edges are chosen moves, dashed alternatives, and asterisks the current greedy move. The unmarked e move is exploratory, so its predecessor is not backed up by the described update."
      }
    ],
    [
      "sutton-ttt-update",
      "has_value",
      {
        "value": "V(Sₜ) ← V(Sₜ)+α[V(Sₜ₊₁)−V(Sₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r110",
        "r111",
        "r112",
        "r113",
        "r114",
        "r115",
        "r116",
        "r117",
        "r118",
        "r213"
      ],
      {
        "scope": "Applies on the game's nonexploratory moves; the TD update shifts the preceding value toward the later estimate."
      }
    ],
    [
      "rlbook-ttt-exercises",
      "addresses",
      "sutton-barto-tictactoe",
      "description",
      [
        "r133",
        "r134",
        "r135",
        "r138",
        "r139",
        "r140"
      ],
      {
        "prompts": "Compare self-play against a learning opponent, test when board symmetry is valid, consider all-greedy play, distinguish learning from exploratory moves, and propose alternative solutions."
      }
    ],
    [
      "dynamic-programming-rl",
      "addresses",
      "optimal-control",
      "reported",
      [
        "r151",
        "r152",
        "r153",
        "r156",
        "r157"
      ],
      {
        "history": "Bellman's dynamic programming, Howard's treatment of MDPs, and Watkins' integration of MDP and learning ideas. Cost grows quickly with state dimension."
      }
    ],
    [
      "rl-thorndike-law-of-effect",
      "has_value",
      {
        "value": "Consequences can strengthen or weaken the learned connection between a situation and a response.",
        "datatype": "text"
      },
      "reported",
      [
        "r158",
        "r159",
        "r160",
        "r161",
        "r165"
      ],
      {
        "history": "Morgan wrote about trial and error before Thorndike; the authors trace 'reinforcement' terminology to Pavlov's English translation."
      }
    ],
    [
      "rl-early-history",
      "has_value",
      {
        "value": "Ross's maze machine, Walter's electromechanical models, and Farley and Clark's digital neural simulation",
        "datatype": "text"
      },
      "reported",
      [
        "r168",
        "r169",
        "r172",
        "r173",
        "r175"
      ],
      {
        "scope": "Early trial-and-error examples and subsequent shift toward supervised recognition."
      }
    ],
    [
      "stella-learning-system",
      "uses",
      "rl-environment-model",
      "reported",
      [
        "r176",
        "r177"
      ],
      {
        "history": "The later monologue addressed hidden state; a leakback process redistributed reinforcement among earlier choices."
      }
    ],
    [
      "menace-tic-tac-toe",
      "uses",
      "tic-tac-toe-board",
      "reported",
      [
        "r178",
        "r182"
      ],
      {
        "scope": "MENACE is an early machine that learns actions from tic-tac-toe board positions."
      }
    ],
    [
      "widrow-selective-bootstrap",
      "uses",
      "least-mean-squares-rule",
      "reported",
      [
        "r183"
      ],
      {
        "history": "Widrow, Gupta and Maitra (1973) described learning with a critic based on success and failure."
      }
    ],
    [
      "learning-automata",
      "addresses",
      "k-armed-bandit",
      "reported",
      [
        "r184",
        "r187"
      ],
      {
        "scope": "Parallel developments touched statistics, learning automata, psychology, and economic models."
      }
    ],
    [
      "holland-classifier-systems",
      "uses",
      "rl-temporal-credit-assignment",
      "reported",
      [
        "r188"
      ],
      {
        "scope": "Classifier systems extended selectional ideas to associative learning and rule-based credit assignment."
      }
    ],
    [
      "harry-klopf",
      "contributes_to",
      "temporal-difference-learning",
      "reported",
      [
        "r189",
        "r192",
        "r194",
        "r195",
        "r196",
        "r199",
        "r205",
        "r208"
      ],
      {
        "scope": "The book distinguishes Samuel's approximate backup ideas, Klopf's trial-and-error and prediction work, and later formulations and dopamine connections."
      }
    ],
    [
      "rlbook-intro-applications",
      "has_value",
      {
        "value": "Agre (1988) inspired the breakfast example. Chapter 6 develops its tic-tac-toe temporal-difference method.",
        "datatype": "text"
      },
      "reported",
      [
        "r210",
        "r211",
        "r212",
        "r213"
      ],
      {
        "scope": "The same passage gives further textbook and survey references."
      }
    ]
  ],
  "dispositions": {
    "r05": [
      "navigation",
      "Section, summary, or bibliography heading."
    ],
    "r07": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r14": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r15": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r21": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r22": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r26": [
      "navigation",
      "Section, summary, or bibliography heading."
    ],
    "r30": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r31": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r39": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r40": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r42": [
      "navigation",
      "Section, summary, or bibliography heading."
    ],
    "r49": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r50": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r53": [
      "navigation",
      "Section, summary, or bibliography heading."
    ],
    "r56": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r57": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r69": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r75": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r76": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r120": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r126": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r127": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r136": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r137": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r141": [
      "navigation",
      "Section, summary, or bibliography heading."
    ],
    "r147": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r148": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r154": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r155": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r162": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r163": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r170": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r171": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r179": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r180": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r185": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r186": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r190": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r191": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r197": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r198": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r206": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r207": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r209": [
      "navigation",
      "Section, summary, or bibliography heading."
    ],
    "r214": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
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
  "raw_sha256": "6ebaefa9a8cbcc8c8a280f18c8206bab1f1792ae6c9ec50945c7a0c81a66687d",
  "summary_sha256": "cb428eb6f32c8cad2f78c52e3e2318c6487706146bf1be0bd6d96f45fbd73c57"
}
-->
