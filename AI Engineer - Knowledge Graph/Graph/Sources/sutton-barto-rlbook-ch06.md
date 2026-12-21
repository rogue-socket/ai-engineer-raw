---
type: kg-source
kg_id: sutton-barto-rlbook-ch06
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 490cebf70acf7b59421ac4b722474a79e5b4be0a1f504652d8711e6ef9b61019
summary_sha256: 6da905d652dd99cb998e66f9c516735a1814611443adf80c41c176cfd4f14b19
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/value-estimation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Temporal-Difference Learning (PDF 141–162)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF pages 141–162]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-31cca8a76d4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r39|r39]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] ^a-4562f33f459e
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r14|r14]] [[#Evidence r20|r20]] [[#Evidence r36|r36]] [[#Evidence r41|r41]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] ^a-50d27d67dfcf
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · definition · [[#Evidence r39|r39]] [[#Evidence r111|r111]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] ^a-db8b266e2c0b
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · [[#Evidence r42|r42]] ^a-c0431cf6b576
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] **has value** δ(t) = R(t+1) + γV(S(t+1)) − V(S(t)) · definition · condition = Use the corresponding current estimates; set terminal state value to zero. · [[#Evidence r42|r42]] ^a-5b7dd2deb683
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **has value** V(S(t)) ← V(S(t)) + αδ(t) · definition · [[#Evidence r20|r20]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] ^a-01693a60bba2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · illustration · [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r105|r105]] ^a-eb376dc51e84
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · illustration · [[#Evidence r101|r101]] [[#Evidence r102|r102]] ^a-49a7ee0073a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-random-walk|Sutton and Barto random walk prediction comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · reported · [[#Evidence r118|r118]] [[#Evidence r124|r124]] [[#Evidence r157|r157]] [[#Evidence r189|r189]] ^a-14a659907206
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-random-walk|Sutton and Barto random walk prediction comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · reported · [[#Evidence r189|r189]] [[#Evidence r190|r190]] ^a-cbaa2b8f2b09
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] · description · scope = Batch prediction from fixed experience; different target than minimizing squared observed returns in MC. · [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r193|r193]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] ^a-03d719c1da78
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r216|r216]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r224|r224]] [[#Evidence r239|r239]] ^a-9941ad13ed1d
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-rl|On-policy reinforcement learning]] · definition · [[#Evidence r219|r219]] [[#Evidence r239|r239]] ^a-c7d0dd353a11
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-update|Update current state–action pair]] **has value** Q(s,a) ← Q(s,a) + α[r + γQ(s′,a′) − Q(s,a)] · definition · [[#Evidence r224|r224]] [[#Evidence r239|r239]] ^a-9fad535ffe28
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r267|r267]] [[#Evidence r275|r275]] [[#Evidence r277|r277]] [[#Evidence r289|r289]] ^a-05ef0381cde4
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · definition · [[#Evidence r275|r275]] [[#Evidence r277|r277]] ^a-38a0be71392f
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-target|Compute max-action target]] **has value** r + γ max_a′ Q(s′,a′) · definition · [[#Evidence r275|r275]] [[#Evidence r277|r277]] [[#Evidence r289|r289]] ^a-9c9cb66522aa
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r360|r360]] [[#Evidence r362|r362]] ^a-58ab4ab76fb2
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] **has value** r + γ Σ_a′ π(a′ given s′)Q(s′,a′) · definition · [[#Evidence r316|r316]] [[#Evidence r329|r329]] [[#Evidence r360|r360]] ^a-018835e930d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · reported · [[#Evidence r290|r290]] [[#Evidence r299|r299]] [[#Evidence r309|r309]] [[#Evidence r356|r356]] [[#Evidence r361|r361]] ^a-8ec12b401557
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · reported · [[#Evidence r290|r290]] [[#Evidence r309|r309]] ^a-06971f6b3a92
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] · reported · [[#Evidence r356|r356]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] ^a-923b977f5d8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/maximization-bias|Maximization bias]] · description · [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r386|r386]] ^a-3a292e4adc09
- [[AI Engineer - Knowledge Graph/Graph/Entities/double-q-learning|Double Q-learning]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/maximization-bias|Maximization bias]] · description · [[#Evidence r384|r384]] [[#Evidence r386|r386]] [[#Evidence r400|r400]] [[#Evidence r402|r402]] [[#Evidence r387|r387]] ^a-0374c43eb632
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] · description · [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] ^a-8820426d90b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · illustration · [[#Evidence r431|r431]] [[#Evidence r433|r433]] ^a-1a773e1bcd65
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick|Choose action under the current policy]] · description · [[#Evidence r239|r239]] ^a-79925541e4d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-transition|Execute action and observe transition]] · description · [[#Evidence r224|r224]] [[#Evidence r239|r239]] ^a-6d7cf07bf69b
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick-next|Choose next action from the same policy]] · description · [[#Evidence r224|r224]] [[#Evidence r239|r239]] ^a-5ae595b3d057
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-update|Update current state–action pair]] · description · [[#Evidence r224|r224]] [[#Evidence r239|r239]] ^a-d66fa2fa2236
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick|Choose action under the current policy]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-transition|Execute action and observe transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[#Evidence r239|r239]] ^a-aee394388488
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-transition|Execute action and observe transition]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick-next|Choose next action from the same policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[#Evidence r239|r239]] ^a-7c15f1c7689d
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-pick-next|Choose next action from the same policy]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-update|Update current state–action pair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · [[#Evidence r239|r239]] ^a-83c0aa2dde29
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-update|Update current state–action pair]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-transition|Execute action and observe transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · condition = Episode continues; carry the chosen next action forward. · [[#Evidence r239|r239]] ^a-a64573cc0d46
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-act|Take action under behavior policy]] · description · [[#Evidence r277|r277]] ^a-bfb062327f93
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-target|Compute max-action target]] · description · [[#Evidence r275|r275]] [[#Evidence r289|r289]] ^a-e2d124e4bdf5
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-update|Update the visited pair]] · description · [[#Evidence r277|r277]] ^a-ff04df8a6924
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-act|Take action under behavior policy]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-target|Compute max-action target]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · [[#Evidence r275|r275]] [[#Evidence r277|r277]] ^a-237e04ca8e11
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-target|Compute max-action target]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-update|Update the visited pair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · [[#Evidence r277|r277]] ^a-1504c2981637
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-update|Update the visited pair]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning-act|Take action under behavior policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · condition = Continue from the successor or start the next episode. · [[#Evidence r277|r277]] ^a-3510631f43b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-windy-gridworld|Windy gridworld]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · illustration · model = Column-specific upward displacement modifies the selected move. · [[#Evidence r248|r248]] ^a-a10fef30d594
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-windy-gridworld|Windy gridworld]] · illustration · [[#Evidence r248|r248]] ^a-c302b4bef5b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-choose-predictor|You Are the Predictor example]] · illustration · [[#Evidence r191|r191]] [[#Evidence r209|r209]] ^a-927b8c17c3ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-choose-predictor|You Are the Predictor example]] · illustration · fitted model = Transition frequencies and mean observed rewards conditional on the transitions · [[#Evidence r209|r209]] ^a-98b8c4816b71
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-maximization-bias-mdp|Maximization-bias MDP]] · illustration · [[#Evidence r365|r365]] ^a-eacd0f19c456
- [[AI Engineer - Knowledge Graph/Graph/Entities/maximization-bias|Maximization bias]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-maximization-bias-mdp|Maximization-bias MDP]] · illustration · right = Immediate termination with zero return · left = Transition to B with zero reward, then a terminal reward with mean −0.1 and variance 1 for every action · [[#Evidence r365|r365]] ^a-0f9298dcbe51
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] **has constraint** δₜ is available only at time t+1, when next reward and state have been observed. · description · [[#Evidence r44|r44]] ^a-aed3e39288ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-error-telescoping|Return error as a sum of TD errors]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · condition = Fixed value estimates and zero terminal value · scope = With online changes the simple identity is approximate. · [[#Evidence r44|r44]] [[#Evidence r62|r62]] ^a-ac777dcd73ef
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · illustration · prediction = TD revises leave-office estimates when a traffic jam raises the estimated time remaining. · [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] ^a-07be11a966ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-random-walk|Sutton and Barto random walk prediction comparison]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/markov-reward-process|Markov reward process]] · illustration · [[#Evidence r123|r123]] ^a-f0b5de094d41
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-batch-monte-carlo|Batch Monte Carlo prediction]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · condition = Fixed experience, repeated small steps until convergence · objective = Minimum squared error against observed returns. · [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r209|r209]] ^a-6d887ce51a34
- [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-batch-monte-carlo|Batch Monte Carlo prediction]] · observation · scope = Batch TD fits the maximum-likelihood model's value; direct computation can require quadratic storage in the state count. · [[#Evidence r170|r170]] [[#Evidence r172|r172]] [[#Evidence r209|r209]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] ^a-05d0cb0e1132
- [[AI Engineer - Knowledge Graph/Graph/Entities/double-q-learning|Double Q-learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] · description · scope = A random choice of update table, with one table selecting and the other evaluating the greedy next action. · [[#Evidence r387|r387]] ^a-611d642bbf8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · illustration · mechanism = Share a value between different state–action pairs with the same immediate effect, before unknown environmental dynamics. · [[#Evidence r438|r438]] [[#Evidence r440|r440]] [[#Evidence r441|r441]] ^a-6596e2bf8067
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has value** Modified Connectionist Q-learning · reported · attribution = Rummery and Niranjan, 1994 · [[#Evidence r460|r460]] ^a-785f065c7a35
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] **has value** George John, 1994 · reported · context = Earlier published algorithm called Q-learning by its author · [[#Evidence r465|r465]] ^a-cbd635f4d95c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **has value** Prediction methods distinguish TD from Monte Carlo and dynamic programming even though all three can be used for generalized policy iteration. · description · context = Chapter introduction · [[#Evidence r04|r04]] [[#Evidence r05|r05]] ^a-866143266033
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **has value** V(Sₜ) ← V(Sₜ)+α[Gₜ−V(Sₜ)] · definition · equation = 6.1 · estimator = Constant-α Monte Carlo · [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-33215c6d4354
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **has value** V(Sₜ) ← V(Sₜ)+α[Rₜ₊₁+γV(Sₜ₊₁)−V(Sₜ)] · definition · equation = 6.2 · timing = Update immediately after the successor and reward are observed. · [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] ^a-9baf484b468a
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **has value** Initialize terminal value to 0. In each episode initialize S, choose A under π, observe R,S′, update V(S) toward R+γV(S′), and move S to S′ until terminal. · description · listing = Tabular TD(0) · [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r37|r37]] ^a-74d850343692
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] **has value** vπ(s)=Eπ[Gₜ∣Sₜ=s]=Eπ[Rₜ₊₁+γGₜ₊₁∣Sₜ=s]=Eπ[Rₜ₊₁+γvπ(Sₜ₊₁)∣Sₜ=s] · definition · equations = 6.3–6.4 · contrast = MC samples a completed return. DP takes the model expectation of the bootstrapped target. TD samples the bootstrapped target. · [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] ^a-a57c824fd505
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **has value** The backup diagram has a sampled action and sampled successor state feeding the predecessor state’s estimate, with one reward and the successor’s estimated value. · description · diagram = TD(0) backup · [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r64|r64]] ^a-3d2a9af0e408
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-error-telescoping|Return error as a sum of TD errors]] **has value** δₜ = Rₜ₊₁+γV(Sₜ₊₁)−V(Sₜ); Gₜ−V(Sₜ)=Σₖ₌ₜ^{T−1}γ^{k−t}δₖ · definition · equations = 6.5–6.6 · condition = V is fixed during the episode and V(terminal)=0. · [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] ^a-5711e33a0f5e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Re-derive Equation 6.6 with time-indexed estimates Vₜ and identify the correction when estimates change. · description · exercise = 6.1 · [[#Evidence r63|r63]] ^a-6a8b63291ce9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **has value** Elapsed / time-to-go / predicted total, in minutes, across the six states are (0,30,30), (5,35,40), (20,15,35), (30,10,40), (40,3,43), (43,0,43). Elapsed times are rewards here. The completed return after exiting the highway is 23, so the Monte Carlo error is +8 and the update at α=.5 is +4. · illustration · example = 6.1 · [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] ^a-696ac38efd1c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-driving-home|Driving home prediction example]] **has value** Figure 6.1 contrasts updates toward final time 43 with online updates toward the next prediction, such as 30→40 at the first transition and 40→35 at the second. TD still updates when the journey is unfinished. · illustration · figure = 6.1 · [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r108|r108]] ^a-25e3f8a50890
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Construct an instance of the driving-home example in which the TD update is better on average than Monte Carlo. · description · exercise = 6.2 · [[#Evidence r106|r106]] [[#Evidence r107|r107]] ^a-d4ffd01e6f9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] **has value** TD has no model prerequisite and can update online before termination. Tabular TD(0) converges under the stated sampling and step-size conditions. The chapter gives empirical comparisons and treats relative speed as problem dependent. · description · section = 6.2 · [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] ^a-47dd25b66f71
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-random-walk|Sutton and Barto random walk prediction comparison]] **has value** Five nonterminal states A–E, initialized at C, move left or right equally often. Reward +1 occurs only on right termination, otherwise 0. Exact values A–E are 1/6 through 5/6. TD estimates start at .5, and the graph compares RMS error over all states and 100 runs. TD beats constant-α MC across the plotted values of α. · illustration · example = 6.2 · [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] ^a-a580e67f8d54
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Explain the first walk’s change to V(A), compare step-size sensitivity, explain the late RMS increase at high α, and give two ways to calculate the exact random-walk values. · description · exercises = 6.3–6.6 · [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r173|r173]] ^a-48d510c31027
- [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] **has value** Apply accumulated updates to the fixed dataset repeatedly until convergence. With a small enough step size the converged value is independent of the step size. Figure 6.2 compares methods as new walks enter the batch and shows lower RMS error for batch TD(0). · description · example = 6.3 · figure = 6.2 · [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r206|r206]] ^a-39e6aef2aca1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-choose-predictor|You Are the Predictor example]] **has value** The batch contains one A→B transition at 0, six B terminations with reward 1 and two with reward 0. B has value 3/4. The maximum-likelihood model makes A→B certain and yields V(A)=3/4, whereas the sole observed return from A is 0 and batch Monte Carlo fits that value. · illustration · example = 6.4 · [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r208|r208]] ^a-cc2a0d252be3
- [[AI Engineer - Knowledge Graph/Graph/Entities/batch-td-certainty-equivalence|Batch TD certainty equivalence]] **has value** The fitted Markov model’s value is the batch TD solution. Monte Carlo minimizes squared error to observed returns. TD can approach the certainty-equivalence estimate incrementally with linear computation rather than explicitly solving a model. · description · scope = Tabular batch comparison · [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] ^a-9b7278d77e53
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Design off-policy TD(0) using the one-step importance ratio for a covering behavior policy. · description · exercise = 6.7 · [[#Evidence r213|r213]] ^a-9a1ead6f7bce
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has value** Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γQ(Sₜ₊₁,Aₜ₊₁)−Q(Sₜ,Aₜ)] · definition · equation = 6.7 · terminal = Successor action value is zero. · convergence = Usual diminishing step sizes, infinitely many visits to every pair, and a policy greedy in the limit. · [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r236|r236]] ^a-61910f2200fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] **has value** Choose an initial action and each successor action from the behavior policy derived from Q. Observe reward and successor state, update the current pair using the chosen successor pair, then carry that pair forward. · description · listing = Sarsa · [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r262|r262]] ^a-491638f35c46
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Express the action-value return error as a discounted sum of fixed-estimate TD errors. · description · exercise = 6.8 · [[#Evidence r234|r234]] [[#Evidence r235|r235]] ^a-a649548905c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-windy-gridworld|Windy gridworld]] **has value** The ten columns shift the next position upward by [0,0,0,1,1,1,2,2,1,0]. Reward is −1 per step until the goal, γ=1. With ε=.1, α=.5 and Q=0 initially, the greedy route shown uses 15 steps, while persistent exploration resulted in about 17 steps per episode by step 8000. · illustration · example = 6.5 · [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] ^a-f4fd316bdc3d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Solve the windy grid with eight king moves, optionally include a ninth stay action, then repeat with wind shifted by −1,0,+1 with equal probabilities in windy columns. · description · exercises = 6.9–6.10 · [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] ^a-66de8230e6d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has value** Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γmaxₐQ(Sₜ₊₁,a)−Q(Sₜ,Aₜ)] · definition · equation = 6.8 · listing = Q-learning · behavior = Act using a policy derived from Q while estimating greedy target values. · [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] ^a-67af6f4087a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] **has value** The backup branches to all actions at the sampled successor and maximizes over them. · description · diagram = Q-learning backup · [[#Evidence r289|r289]] ^a-6df189db9c7e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **has value** With ε=.1 and undiscounted return, ordinary steps cost −1 and falling costs −100 and sends the agent to start. The greedy Q-learning path follows the cliff edge, but ε exploration lowers its online reward. Sarsa learns a longer path with safer exploratory outcomes. The graph compares return per episode for 500 episodes. · illustration · example = 6.6 · [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r313|r313]] ^a-9d0b1053d6d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Explain why Q-learning is off-policy and compare its actions and weight updates with Sarsa when selecting actions greedily. · description · exercises = 6.11–6.12 · [[#Evidence r310|r310]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] ^a-0aba62b368b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] **has value** Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γΣₐπ(a∣Sₜ₊₁)Q(Sₜ₊₁,a)−Q(Sₜ,Aₜ)] · definition · equation = 6.9 · effect = Eliminates variance from drawing the successor action, conditional on the observed successor. · [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] ^a-44e3e77b820e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **has value** Figure 6.3 plots interim return over 100 episodes and asymptotic return over 100,000 episodes versus α, with ε=.1. Expected Sarsa avoids the sampled-action variance of Sarsa. In this deterministic-transition task it performs well through α=1. · illustration · figure = 6.3 · [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] ^a-0440311abfe7
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] **has value** The next-action branches are averaged according to π in Expected Sarsa and maximized in Q-learning. A greedy target makes the latter a special case. · description · figure = 6.4 · [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r366|r366]] ^a-846244f24caf
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-maximization-bias-mdp|Maximization-bias MDP]] **has value** At A, right terminates at 0 and left moves to B at 0. Actions at B terminate with reward N(−.1,1). With ε=.1, α=.1, γ=1 and 10,000 runs, Q-learning heavily over-selects left initially. Double Q-learning approaches the 5% exploration floor much faster. · illustration · example = 6.7 · figure = 6.5 · [[#Evidence r365|r365]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r388|r388]] ^a-b7fa07f569fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/maximization-bias|Maximization bias]] **has value** Using the same noisy estimates to select and value a maximizing action creates upward bias. With two independent estimates, select the action with one and evaluate it with the other. · description · condition = An unbiased evaluation estimate independent of the selected action’s selection estimate. · [[#Evidence r386|r386]] [[#Evidence r387|r387]] ^a-974e4dd74cc4
- [[AI Engineer - Knowledge Graph/Graph/Entities/double-q-learning|Double Q-learning]] **has value** If the coin selects i, update Qᵢ(S,A) toward R+γQⱼ(S′,argmaxₐQᵢ(S′,a)), j≠i. Select behavior actions using Q₁+Q₂. · definition · equation = 6.10 · listing = Double Q-learning · frequency = Each estimate receives an update with probability .5. · [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r429|r429]] ^a-0d8f583a5f04
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] **has value** Derive the Double Expected Sarsa update for an ε-greedy target and recast Jack’s Car Rental in afterstate form, explaining the prospective convergence improvement. · description · exercises = 6.13–6.14 · [[#Evidence r426|r426]] [[#Evidence r442|r442]] ^a-ac0507f0ed0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] **has value** Two distinct board-and-move pairs that reach the same position after the move share its afterstate value. The tic-tac-toe diagram depicts immediate transfer between those pairs. In queues, afterstates can represent the known effect of assigning or rejecting a customer. · illustration · example = Games and queuing · [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r441|r441]] [[#Evidence r443|r443]] ^a-3ebb465c7c63
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **has value** Prediction and policy improvement interact during generalized policy iteration. TD makes the prediction update online and applies to long-horizon prediction in dynamical systems as well as control. · description · section = 6.9 summary · [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] ^a-41fe3b18adfa
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-history|Temporal-difference historical notes]] **has value** The bibliography connects TD to Samuel, Klopf, Holland’s prediction consistency and bucket brigade, and Sutton’s 1988 treatment. It attributes convergence extensions to Dayan, Watkins and Dayan, Jaakkola, Jordan and Singh, and Tsitsiklis, and cites Barnard’s incremental model-fitting interpretation. · reported · record = Chapter 6 bibliography · [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] ^a-08ef25e8d19b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-history|Temporal-difference historical notes]] **has value** The notes credit Watkins (1989) with Q-learning and George John (1994) with Expected Sarsa. Van Seijen and coauthors analyzed Expected Sarsa convergence and performance in 2009. Van Hasselt (2010, 2011) studied double learning and maximization bias. Afterstates are also known as post-decision states. · reported · record = Sections 6.5–6.8 bibliography · [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] ^a-b8e5b3693e00
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-chapter|Sutton and Barto Chapter 6 on temporal-difference learning]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-td-exercises|Temporal-difference exercises]] · description · [[#Evidence r164|r164]] [[#Evidence r442|r442]] ^a-f37f57cfd75d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-windy-gridworld|Windy gridworld]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · description · [[#Evidence r261|r261]] ^a-35efa3ab75b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] · description · [[#Evidence r356|r356]] [[#Evidence r361|r361]] ^a-9f1067f4983a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · description · [[#Evidence r290|r290]] [[#Evidence r309|r309]] ^a-59a2db6047f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-cliff-walking|Sutton and Barto cliff-walking comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · [[#Evidence r290|r290]] [[#Evidence r309|r309]] ^a-1274516a0417
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-afterstate|Afterstate]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-tictactoe|Sutton and Barto tic-tac-toe value learning]] · description · [[#Evidence r431|r431]] [[#Evidence r433|r433]] ^a-79753a0790e6

## Coverage

- r01 · Raw 5–7 · PDF page 141 · book page 119 · b01 · [[#Evidence r01|evidence]] for [[#^a-31cca8a76d4b|a-31cca8a76d4b]]
- r02 · Raw 11–13 · PDF page 141 · book page 119 · b02 · navigation · Section or chapter heading.
- r03 · Raw 17–31 · PDF page 141 · book page 119 · b03 · [[#Evidence r03|evidence]] for [[#^a-31cca8a76d4b|a-31cca8a76d4b]] [[#^a-4562f33f459e|a-4562f33f459e]]
- r04 · Raw 35–39 · PDF page 141 · book page 119 · b04 · [[#Evidence r04|evidence]] for [[#^a-4562f33f459e|a-4562f33f459e]] [[#^a-866143266033|a-866143266033]]
- r05 · Raw 43–46 · PDF page 141 · book page 119 · b05 · [[#Evidence r05|evidence]] for [[#^a-866143266033|a-866143266033]]
- r06 · Raw 50–53 · PDF page 141 · book page 119 · b06 · [[#Evidence r06|evidence]] for [[#^a-4562f33f459e|a-4562f33f459e]]
- r07 · Raw 57–64 · PDF page 141 · book page 119 · b07 · [[#Evidence r07|evidence]] for [[#^a-4562f33f459e|a-4562f33f459e]] [[#^a-33215c6d4354|a-33215c6d4354]]
- r08 · Raw 68–71 · PDF page 141 · book page 119 · b08 · [[#Evidence r08|evidence]] for [[#^a-33215c6d4354|a-33215c6d4354]]
- r09 · Raw 75–77 · PDF page 141 · book page 119 · b09 · [[#Evidence r09|evidence]] for [[#^a-33215c6d4354|a-33215c6d4354]]
- r10 · Raw 81–83 · PDF page 141 · book page 119 · b10 · [[#Evidence r10|evidence]] for [[#^a-33215c6d4354|a-33215c6d4354]]
- r11 · Raw 87–89 · PDF page 141 · book page 119 · b11 · [[#Evidence r11|evidence]] for [[#^a-33215c6d4354|a-33215c6d4354]]
- r12 · Raw 93–95 · PDF page 141 · book page 119 · b12 · [[#Evidence r12|evidence]] for [[#^a-33215c6d4354|a-33215c6d4354]]
- r13 · Raw 99–102 · PDF page 142 · book page 120 · b01 · navigation · Running heading or folio retained at its original page.
- r14 · Raw 106–113 · PDF page 142 · book page 120 · b02 · [[#Evidence r14|evidence]] for [[#^a-50d27d67dfcf|a-50d27d67dfcf]] [[#^a-9baf484b468a|a-9baf484b468a]]
- r15 · Raw 117–119 · PDF page 142 · book page 120 · b03 · [[#Evidence r15|evidence]] for [[#^a-9baf484b468a|a-9baf484b468a]]
- r16 · Raw 123–125 · PDF page 142 · book page 120 · b04 · [[#Evidence r16|evidence]] for [[#^a-9baf484b468a|a-9baf484b468a]]
- r17 · Raw 129–131 · PDF page 142 · book page 120 · b05 · [[#Evidence r17|evidence]] for [[#^a-9baf484b468a|a-9baf484b468a]]
- r18 · Raw 135–137 · PDF page 142 · book page 120 · b06 · [[#Evidence r18|evidence]] for [[#^a-9baf484b468a|a-9baf484b468a]]
- r19 · Raw 141–143 · PDF page 142 · book page 120 · b07 · [[#Evidence r19|evidence]] for [[#^a-9baf484b468a|a-9baf484b468a]]
- r20 · Raw 147–153 · PDF page 142 · book page 120 · b08 · [[#Evidence r20|evidence]] for [[#^a-50d27d67dfcf|a-50d27d67dfcf]] [[#^a-01693a60bba2|a-01693a60bba2]] [[#^a-9baf484b468a|a-9baf484b468a]]
- r21 · Raw 157–159 · PDF page 142 · book page 120 · b09 · [[#Evidence r21|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r22 · Raw 163–167 · PDF page 142 · book page 120 · b10 · [[#Evidence r22|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r23 · Raw 171–173 · PDF page 142 · book page 120 · b11 · [[#Evidence r23|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r24 · Raw 177–180 · PDF page 142 · book page 120 · b12 · [[#Evidence r24|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r25 · Raw 184–187 · PDF page 142 · book page 120 · b13 · [[#Evidence r25|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r26 · Raw 191–193 · PDF page 142 · book page 120 · b14 · [[#Evidence r26|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r27 · Raw 197–199 · PDF page 142 · book page 120 · b15 · [[#Evidence r27|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r28 · Raw 203–205 · PDF page 142 · book page 120 · b16 · [[#Evidence r28|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r29 · Raw 209–211 · PDF page 142 · book page 120 · b17 · [[#Evidence r29|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r30 · Raw 215–217 · PDF page 142 · book page 120 · b18 · [[#Evidence r30|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r31 · Raw 221–223 · PDF page 142 · book page 120 · b19 · [[#Evidence r31|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r32 · Raw 227–230 · PDF page 142 · book page 120 · b20 · [[#Evidence r32|evidence]] for [[#^a-a57c824fd505|a-a57c824fd505]]
- r33 · Raw 234–237 · PDF page 142 · book page 120 · b21 · [[#Evidence r33|evidence]] for [[#^a-a57c824fd505|a-a57c824fd505]]
- r34 · Raw 241–244 · PDF page 142 · book page 120 · b22 · [[#Evidence r34|evidence]] for [[#^a-a57c824fd505|a-a57c824fd505]]
- r35 · Raw 248–251 · PDF page 142 · book page 120 · b23 · [[#Evidence r35|evidence]] for [[#^a-a57c824fd505|a-a57c824fd505]]
- r36 · Raw 255–264 · PDF page 142 · book page 120 · b24 · [[#Evidence r36|evidence]] for [[#^a-50d27d67dfcf|a-50d27d67dfcf]] [[#^a-a57c824fd505|a-a57c824fd505]]
- r37 · Raw 268–268 · PDF page 142 · book page 120 · visual evidence · [[#Evidence r37|evidence]] for [[#^a-74d850343692|a-74d850343692]]
- r38 · Raw 272–275 · PDF page 143 · book page 121 · b01 · navigation · Running heading or folio retained at its original page.
- r39 · Raw 279–283 · PDF page 143 · book page 121 · b02 · [[#Evidence r39|evidence]] for [[#^a-4562f33f459e|a-4562f33f459e]] [[#^a-db8b266e2c0b|a-db8b266e2c0b]] [[#^a-3d2a9af0e408|a-3d2a9af0e408]]
- r40 · Raw 287–289 · PDF page 143 · book page 121 · b03 · [[#Evidence r40|evidence]] for [[#^a-3d2a9af0e408|a-3d2a9af0e408]]
- r41 · Raw 293–304 · PDF page 143 · book page 121 · b04 · [[#Evidence r41|evidence]] for [[#^a-50d27d67dfcf|a-50d27d67dfcf]] [[#^a-01693a60bba2|a-01693a60bba2]] [[#^a-3d2a9af0e408|a-3d2a9af0e408]]
- r42 · Raw 308–313 · PDF page 143 · book page 121 · b05 · [[#Evidence r42|evidence]] for [[#^a-c0431cf6b576|a-c0431cf6b576]] [[#^a-5b7dd2deb683|a-5b7dd2deb683]] [[#^a-01693a60bba2|a-01693a60bba2]] [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r43 · Raw 317–320 · PDF page 143 · book page 121 · b06 · [[#Evidence r43|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r44 · Raw 324–330 · PDF page 143 · book page 121 · b07 · [[#Evidence r44|evidence]] for [[#^a-aed3e39288ad|a-aed3e39288ad]] [[#^a-ac777dcd73ef|a-ac777dcd73ef]] [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r45 · Raw 334–337 · PDF page 143 · book page 121 · b08 · [[#Evidence r45|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r46 · Raw 341–343 · PDF page 143 · book page 121 · b09 · [[#Evidence r46|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r47 · Raw 347–349 · PDF page 143 · book page 121 · b10 · [[#Evidence r47|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r48 · Raw 353–355 · PDF page 143 · book page 121 · b11 · [[#Evidence r48|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r49 · Raw 359–361 · PDF page 143 · book page 121 · b12 · [[#Evidence r49|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r50 · Raw 365–367 · PDF page 143 · book page 121 · b13 · [[#Evidence r50|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r51 · Raw 371–373 · PDF page 143 · book page 121 · b14 · [[#Evidence r51|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r52 · Raw 377–379 · PDF page 143 · book page 121 · b15 · [[#Evidence r52|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r53 · Raw 383–385 · PDF page 143 · book page 121 · b16 · [[#Evidence r53|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r54 · Raw 389–391 · PDF page 143 · book page 121 · b17 · [[#Evidence r54|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r55 · Raw 395–397 · PDF page 143 · book page 121 · b18 · [[#Evidence r55|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r56 · Raw 401–403 · PDF page 143 · book page 121 · b19 · [[#Evidence r56|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r57 · Raw 407–410 · PDF page 143 · book page 121 · b20 · [[#Evidence r57|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r58 · Raw 414–416 · PDF page 143 · book page 121 · b21 · [[#Evidence r58|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r59 · Raw 420–423 · PDF page 143 · book page 121 · b22 · [[#Evidence r59|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r60 · Raw 427–429 · PDF page 143 · book page 121 · b23 · [[#Evidence r60|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r61 · Raw 433–436 · PDF page 143 · book page 121 · b24 · [[#Evidence r61|evidence]] for [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r62 · Raw 440–444 · PDF page 143 · book page 121 · b25 · [[#Evidence r62|evidence]] for [[#^a-ac777dcd73ef|a-ac777dcd73ef]] [[#^a-5711e33a0f5e|a-5711e33a0f5e]]
- r63 · Raw 448–455 · PDF page 143 · book page 121 · b26 · [[#Evidence r63|evidence]] for [[#^a-6a8b63291ce9|a-6a8b63291ce9]]
- r64 · Raw 459–459 · PDF page 143 · book page 121 · visual evidence · [[#Evidence r64|evidence]] for [[#^a-3d2a9af0e408|a-3d2a9af0e408]]
- r65 · Raw 463–466 · PDF page 144 · book page 122 · b01 · navigation · Running heading or folio retained at its original page.
- r66 · Raw 470–483 · PDF page 144 · book page 122 · b02 · [[#Evidence r66|evidence]] for [[#^a-eb376dc51e84|a-eb376dc51e84]] [[#^a-696ac38efd1c|a-696ac38efd1c]]
- r67 · Raw 487–519 · PDF page 144 · book page 122 · b03 · [[#Evidence r67|evidence]] for [[#^a-eb376dc51e84|a-eb376dc51e84]] [[#^a-696ac38efd1c|a-696ac38efd1c]]
- r68 · Raw 523–528 · PDF page 144 · book page 122 · b04 · [[#Evidence r68|evidence]] for [[#^a-eb376dc51e84|a-eb376dc51e84]] [[#^a-696ac38efd1c|a-696ac38efd1c]]
- r69 · Raw 532–546 · PDF page 144 · book page 122 · b05 · [[#Evidence r69|evidence]] for [[#^a-07be11a966ab|a-07be11a966ab]] [[#^a-696ac38efd1c|a-696ac38efd1c]]
- r70 · Raw 550–555 · PDF page 144 · book page 122 · b06 · [[#Evidence r70|evidence]] for [[#^a-07be11a966ab|a-07be11a966ab]] [[#^a-696ac38efd1c|a-696ac38efd1c]]
- r71 · Raw 559–563 · PDF page 144 · book page 122 · b07 · [[#Evidence r71|evidence]] for [[#^a-07be11a966ab|a-07be11a966ab]] [[#^a-696ac38efd1c|a-696ac38efd1c]]
- r72 · Raw 567–567 · PDF page 144 · book page 122 · visual evidence · [[#Evidence r72|evidence]] for [[#^a-696ac38efd1c|a-696ac38efd1c]]
- r73 · Raw 571–574 · PDF page 145 · book page 123 · b01 · navigation · Running heading or folio retained at its original page.
- r74 · Raw 578–580 · PDF page 145 · book page 123 · b02 · [[#Evidence r74|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r75 · Raw 584–586 · PDF page 145 · book page 123 · b03 · [[#Evidence r75|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r76 · Raw 590–592 · PDF page 145 · book page 123 · b04 · [[#Evidence r76|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r77 · Raw 596–599 · PDF page 145 · book page 123 · b05 · [[#Evidence r77|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r78 · Raw 603–605 · PDF page 145 · book page 123 · b06 · [[#Evidence r78|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r79 · Raw 609–611 · PDF page 145 · book page 123 · b07 · [[#Evidence r79|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r80 · Raw 615–617 · PDF page 145 · book page 123 · b08 · [[#Evidence r80|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r81 · Raw 621–624 · PDF page 145 · book page 123 · b09 · [[#Evidence r81|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r82 · Raw 628–630 · PDF page 145 · book page 123 · b10 · [[#Evidence r82|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r83 · Raw 634–636 · PDF page 145 · book page 123 · b11 · [[#Evidence r83|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r84 · Raw 640–642 · PDF page 145 · book page 123 · b12 · [[#Evidence r84|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r85 · Raw 646–648 · PDF page 145 · book page 123 · b13 · [[#Evidence r85|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r86 · Raw 652–654 · PDF page 145 · book page 123 · b14 · [[#Evidence r86|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r87 · Raw 658–663 · PDF page 145 · book page 123 · b15 · [[#Evidence r87|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r88 · Raw 667–669 · PDF page 145 · book page 123 · b16 · [[#Evidence r88|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r89 · Raw 673–677 · PDF page 145 · book page 123 · b17 · [[#Evidence r89|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r90 · Raw 681–683 · PDF page 145 · book page 123 · b18 · [[#Evidence r90|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r91 · Raw 687–691 · PDF page 145 · book page 123 · b19 · [[#Evidence r91|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r92 · Raw 695–698 · PDF page 145 · book page 123 · b20 · [[#Evidence r92|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r93 · Raw 702–704 · PDF page 145 · book page 123 · b21 · [[#Evidence r93|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r94 · Raw 708–712 · PDF page 145 · book page 123 · b22 · [[#Evidence r94|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r95 · Raw 716–718 · PDF page 145 · book page 123 · b23 · [[#Evidence r95|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r96 · Raw 722–725 · PDF page 145 · book page 123 · b24 · [[#Evidence r96|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r97 · Raw 729–731 · PDF page 145 · book page 123 · b25 · [[#Evidence r97|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r98 · Raw 735–738 · PDF page 145 · book page 123 · b26 · [[#Evidence r98|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r99 · Raw 742–744 · PDF page 145 · book page 123 · b27 · [[#Evidence r99|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r100 · Raw 748–750 · PDF page 145 · book page 123 · b28 · [[#Evidence r100|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r101 · Raw 754–757 · PDF page 145 · book page 123 · b29 · [[#Evidence r101|evidence]] for [[#^a-eb376dc51e84|a-eb376dc51e84]] [[#^a-49a7ee0073a1|a-49a7ee0073a1]] [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r102 · Raw 761–767 · PDF page 145 · book page 123 · b30 · [[#Evidence r102|evidence]] for [[#^a-eb376dc51e84|a-eb376dc51e84]] [[#^a-49a7ee0073a1|a-49a7ee0073a1]] [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r103 · Raw 771–777 · PDF page 145 · book page 123 · b31 · [[#Evidence r103|evidence]] for [[#^a-eb376dc51e84|a-eb376dc51e84]] [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r104 · Raw 781–783 · PDF page 145 · book page 123 · b32 · [[#Evidence r104|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r105 · Raw 787–792 · PDF page 145 · book page 123 · b33 · [[#Evidence r105|evidence]] for [[#^a-eb376dc51e84|a-eb376dc51e84]] [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r106 · Raw 796–798 · PDF page 145 · book page 123 · b34 · [[#Evidence r106|evidence]] for [[#^a-d4ffd01e6f9d|a-d4ffd01e6f9d]]
- r107 · Raw 802–814 · PDF page 145 · book page 123 · b35 · [[#Evidence r107|evidence]] for [[#^a-d4ffd01e6f9d|a-d4ffd01e6f9d]]
- r108 · Raw 818–818 · PDF page 145 · book page 123 · visual evidence · [[#Evidence r108|evidence]] for [[#^a-25e3f8a50890|a-25e3f8a50890]]
- r109 · Raw 822–825 · PDF page 146 · book page 124 · b01 · navigation · Running heading or folio retained at its original page.
- r110 · Raw 829–832 · PDF page 146 · book page 124 · b02 · [[#Evidence r110|evidence]] for [[#^a-50d27d67dfcf|a-50d27d67dfcf]]
- r111 · Raw 836–842 · PDF page 146 · book page 124 · b03 · [[#Evidence r111|evidence]] for [[#^a-50d27d67dfcf|a-50d27d67dfcf]] [[#^a-db8b266e2c0b|a-db8b266e2c0b]] [[#^a-47dd25b66f71|a-47dd25b66f71]]
- r112 · Raw 846–849 · PDF page 146 · book page 124 · b04 · [[#Evidence r112|evidence]] for [[#^a-47dd25b66f71|a-47dd25b66f71]]
- r113 · Raw 853–865 · PDF page 146 · book page 124 · b05 · [[#Evidence r113|evidence]] for [[#^a-db8b266e2c0b|a-db8b266e2c0b]] [[#^a-47dd25b66f71|a-47dd25b66f71]]
- r114 · Raw 869–879 · PDF page 146 · book page 124 · b06 · [[#Evidence r114|evidence]] for [[#^a-db8b266e2c0b|a-db8b266e2c0b]] [[#^a-47dd25b66f71|a-47dd25b66f71]]
- r115 · Raw 883–892 · PDF page 146 · book page 124 · b07 · [[#Evidence r115|evidence]] for [[#^a-47dd25b66f71|a-47dd25b66f71]]
- r116 · Raw 896–896 · PDF page 146 · book page 124 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r117 · Raw 900–903 · PDF page 147 · book page 125 · b01 · navigation · Running heading or folio retained at its original page.
- r118 · Raw 907–910 · PDF page 147 · book page 125 · b02 · [[#Evidence r118|evidence]] for [[#^a-14a659907206|a-14a659907206]] [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r119 · Raw 914–917 · PDF page 147 · book page 125 · b03 · [[#Evidence r119|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r120 · Raw 921–928 · PDF page 147 · book page 125 · b04 · [[#Evidence r120|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r121 · Raw 932–938 · PDF page 147 · book page 125 · b05 · [[#Evidence r121|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r122 · Raw 942–944 · PDF page 147 · book page 125 · b06 · [[#Evidence r122|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r123 · Raw 948–951 · PDF page 147 · book page 125 · b07 · [[#Evidence r123|evidence]] for [[#^a-f0b5de094d41|a-f0b5de094d41]] [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r124 · Raw 955–965 · PDF page 147 · book page 125 · b08 · [[#Evidence r124|evidence]] for [[#^a-14a659907206|a-14a659907206]] [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r125 · Raw 969–976 · PDF page 147 · book page 125 · b09 · [[#Evidence r125|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r126 · Raw 980–982 · PDF page 147 · book page 125 · b10 · [[#Evidence r126|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r127 · Raw 986–988 · PDF page 147 · book page 125 · b11 · [[#Evidence r127|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r128 · Raw 992–994 · PDF page 147 · book page 125 · b12 · [[#Evidence r128|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r129 · Raw 998–1000 · PDF page 147 · book page 125 · b13 · [[#Evidence r129|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r130 · Raw 1004–1006 · PDF page 147 · book page 125 · b14 · [[#Evidence r130|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r131 · Raw 1010–1013 · PDF page 147 · book page 125 · b15 · [[#Evidence r131|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r132 · Raw 1017–1020 · PDF page 147 · book page 125 · b16 · [[#Evidence r132|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r133 · Raw 1024–1026 · PDF page 147 · book page 125 · b17 · [[#Evidence r133|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r134 · Raw 1030–1032 · PDF page 147 · book page 125 · b18 · [[#Evidence r134|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r135 · Raw 1036–1038 · PDF page 147 · book page 125 · b19 · [[#Evidence r135|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r136 · Raw 1042–1044 · PDF page 147 · book page 125 · b20 · [[#Evidence r136|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r137 · Raw 1048–1050 · PDF page 147 · book page 125 · b21 · [[#Evidence r137|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r138 · Raw 1054–1056 · PDF page 147 · book page 125 · b22 · [[#Evidence r138|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r139 · Raw 1060–1062 · PDF page 147 · book page 125 · b23 · [[#Evidence r139|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r140 · Raw 1066–1069 · PDF page 147 · book page 125 · b24 · [[#Evidence r140|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r141 · Raw 1073–1075 · PDF page 147 · book page 125 · b25 · [[#Evidence r141|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r142 · Raw 1079–1082 · PDF page 147 · book page 125 · b26 · [[#Evidence r142|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r143 · Raw 1086–1088 · PDF page 147 · book page 125 · b27 · [[#Evidence r143|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r144 · Raw 1092–1095 · PDF page 147 · book page 125 · b28 · [[#Evidence r144|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r145 · Raw 1099–1102 · PDF page 147 · book page 125 · b29 · [[#Evidence r145|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r146 · Raw 1106–1109 · PDF page 147 · book page 125 · b30 · [[#Evidence r146|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r147 · Raw 1113–1115 · PDF page 147 · book page 125 · b31 · [[#Evidence r147|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r148 · Raw 1119–1121 · PDF page 147 · book page 125 · b32 · [[#Evidence r148|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r149 · Raw 1125–1128 · PDF page 147 · book page 125 · b33 · [[#Evidence r149|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r150 · Raw 1132–1134 · PDF page 147 · book page 125 · b34 · [[#Evidence r150|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r151 · Raw 1138–1141 · PDF page 147 · book page 125 · b35 · [[#Evidence r151|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r152 · Raw 1145–1147 · PDF page 147 · book page 125 · b36 · [[#Evidence r152|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r153 · Raw 1151–1153 · PDF page 147 · book page 125 · b37 · [[#Evidence r153|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r154 · Raw 1157–1163 · PDF page 147 · book page 125 · b38 · [[#Evidence r154|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r155 · Raw 1167–1169 · PDF page 147 · book page 125 · b39 · [[#Evidence r155|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r156 · Raw 1173–1180 · PDF page 147 · book page 125 · b40 · [[#Evidence r156|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r157 · Raw 1184–1195 · PDF page 147 · book page 125 · b41 · [[#Evidence r157|evidence]] for [[#^a-14a659907206|a-14a659907206]] [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r158 · Raw 1199–1199 · PDF page 147 · book page 125 · visual evidence · [[#Evidence r158|evidence]] for [[#^a-a580e67f8d54|a-a580e67f8d54]]
- r159 · Raw 1203–1206 · PDF page 148 · book page 126 · b01 · navigation · Running heading or folio retained at its original page.
- r160 · Raw 1210–1212 · PDF page 148 · book page 126 · b02 · [[#Evidence r160|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r161 · Raw 1216–1221 · PDF page 148 · book page 126 · b03 · [[#Evidence r161|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r162 · Raw 1225–1227 · PDF page 148 · book page 126 · b04 · [[#Evidence r162|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r163 · Raw 1231–1237 · PDF page 148 · book page 126 · b05 · [[#Evidence r163|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r164 · Raw 1241–1247 · PDF page 148 · book page 126 · b06 · [[#Evidence r164|evidence]] for [[#^a-48d510c31027|a-48d510c31027]] [[#^a-f37f57cfd75d|a-f37f57cfd75d]]
- r165 · Raw 1251–1253 · PDF page 148 · book page 126 · b07 · [[#Evidence r165|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r166 · Raw 1257–1259 · PDF page 148 · book page 126 · b08 · [[#Evidence r166|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r167 · Raw 1263–1271 · PDF page 148 · book page 126 · b09 · [[#Evidence r167|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r168 · Raw 1275–1278 · PDF page 148 · book page 126 · b10 · navigation · Section or chapter heading.
- r169 · Raw 1282–1292 · PDF page 148 · book page 126 · b11 · [[#Evidence r169|evidence]] for [[#^a-6d887ce51a34|a-6d887ce51a34]] [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r170 · Raw 1296–1305 · PDF page 148 · book page 126 · b12 · [[#Evidence r170|evidence]] for [[#^a-6d887ce51a34|a-6d887ce51a34]] [[#^a-05d0cb0e1132|a-05d0cb0e1132]] [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r171 · Raw 1309–1313 · PDF page 148 · book page 126 · b13 · [[#Evidence r171|evidence]] for [[#^a-6d887ce51a34|a-6d887ce51a34]] [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r172 · Raw 1317–1322 · PDF page 148 · book page 126 · b14 · [[#Evidence r172|evidence]] for [[#^a-6d887ce51a34|a-6d887ce51a34]] [[#^a-05d0cb0e1132|a-05d0cb0e1132]] [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r173 · Raw 1326–1326 · PDF page 148 · book page 126 · visual evidence · [[#Evidence r173|evidence]] for [[#^a-48d510c31027|a-48d510c31027]]
- r174 · Raw 1330–1333 · PDF page 149 · book page 127 · b01 · navigation · Running heading or folio retained at its original page.
- r175 · Raw 1337–1340 · PDF page 149 · book page 127 · b02 · [[#Evidence r175|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r176 · Raw 1344–1346 · PDF page 149 · book page 127 · b03 · [[#Evidence r176|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r177 · Raw 1350–1352 · PDF page 149 · book page 127 · b04 · [[#Evidence r177|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r178 · Raw 1356–1358 · PDF page 149 · book page 127 · b05 · [[#Evidence r178|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r179 · Raw 1362–1364 · PDF page 149 · book page 127 · b06 · [[#Evidence r179|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r180 · Raw 1368–1370 · PDF page 149 · book page 127 · b07 · [[#Evidence r180|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r181 · Raw 1374–1376 · PDF page 149 · book page 127 · b08 · [[#Evidence r181|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r182 · Raw 1380–1383 · PDF page 149 · book page 127 · b09 · [[#Evidence r182|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r183 · Raw 1387–1389 · PDF page 149 · book page 127 · b10 · [[#Evidence r183|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r184 · Raw 1393–1395 · PDF page 149 · book page 127 · b11 · [[#Evidence r184|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r185 · Raw 1399–1401 · PDF page 149 · book page 127 · b12 · [[#Evidence r185|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r186 · Raw 1405–1407 · PDF page 149 · book page 127 · b13 · [[#Evidence r186|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r187 · Raw 1411–1417 · PDF page 149 · book page 127 · b14 · [[#Evidence r187|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r188 · Raw 1421–1423 · PDF page 149 · book page 127 · b15 · [[#Evidence r188|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r189 · Raw 1427–1430 · PDF page 149 · book page 127 · b16 · [[#Evidence r189|evidence]] for [[#^a-14a659907206|a-14a659907206]] [[#^a-cbaa2b8f2b09|a-cbaa2b8f2b09]] [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r190 · Raw 1434–1453 · PDF page 149 · book page 127 · b17 · [[#Evidence r190|evidence]] for [[#^a-cbaa2b8f2b09|a-cbaa2b8f2b09]] [[#^a-03d719c1da78|a-03d719c1da78]] [[#^a-39e6aef2aca1|a-39e6aef2aca1]]
- r191 · Raw 1457–1462 · PDF page 149 · book page 127 · b18 · [[#Evidence r191|evidence]] for [[#^a-03d719c1da78|a-03d719c1da78]] [[#^a-927b8c17c3ce|a-927b8c17c3ce]] [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r192 · Raw 1466–1475 · PDF page 149 · book page 127 · b19 · [[#Evidence r192|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r193 · Raw 1479–1485 · PDF page 149 · book page 127 · b20 · [[#Evidence r193|evidence]] for [[#^a-03d719c1da78|a-03d719c1da78]] [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r194 · Raw 1489–1493 · PDF page 149 · book page 127 · b21 · [[#Evidence r194|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r195 · Raw 1497–1499 · PDF page 149 · book page 127 · b22 · [[#Evidence r195|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r196 · Raw 1503–1505 · PDF page 149 · book page 127 · b23 · [[#Evidence r196|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r197 · Raw 1509–1511 · PDF page 149 · book page 127 · b24 · [[#Evidence r197|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r198 · Raw 1515–1520 · PDF page 149 · book page 127 · b25 · [[#Evidence r198|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r199 · Raw 1524–1526 · PDF page 149 · book page 127 · b26 · [[#Evidence r199|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r200 · Raw 1530–1533 · PDF page 149 · book page 127 · b27 · [[#Evidence r200|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r201 · Raw 1537–1539 · PDF page 149 · book page 127 · b28 · [[#Evidence r201|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r202 · Raw 1543–1545 · PDF page 149 · book page 127 · b29 · [[#Evidence r202|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r203 · Raw 1549–1551 · PDF page 149 · book page 127 · b30 · [[#Evidence r203|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r204 · Raw 1555–1562 · PDF page 149 · book page 127 · b31 · [[#Evidence r204|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r205 · Raw 1566–1569 · PDF page 149 · book page 127 · b32 · [[#Evidence r205|evidence]] for [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r206 · Raw 1573–1573 · PDF page 149 · book page 127 · visual evidence · [[#Evidence r206|evidence]] for [[#^a-39e6aef2aca1|a-39e6aef2aca1]] [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r207 · Raw 1577–1580 · PDF page 150 · book page 128 · b01 · navigation · Running heading or folio retained at its original page.
- r208 · Raw 1584–1592 · PDF page 150 · book page 128 · b02 · [[#Evidence r208|evidence]] for [[#^a-03d719c1da78|a-03d719c1da78]] [[#^a-cc2a0d252be3|a-cc2a0d252be3]]
- r209 · Raw 1596–1612 · PDF page 150 · book page 128 · b03 · [[#Evidence r209|evidence]] for [[#^a-03d719c1da78|a-03d719c1da78]] [[#^a-927b8c17c3ce|a-927b8c17c3ce]] [[#^a-98b8c4816b71|a-98b8c4816b71]] [[#^a-6d887ce51a34|a-6d887ce51a34]] [[#^a-05d0cb0e1132|a-05d0cb0e1132]] [[#^a-9b7278d77e53|a-9b7278d77e53]]
- r210 · Raw 1616–1623 · PDF page 150 · book page 128 · b04 · [[#Evidence r210|evidence]] for [[#^a-03d719c1da78|a-03d719c1da78]] [[#^a-9b7278d77e53|a-9b7278d77e53]]
- r211 · Raw 1627–1633 · PDF page 150 · book page 128 · b05 · [[#Evidence r211|evidence]] for [[#^a-05d0cb0e1132|a-05d0cb0e1132]] [[#^a-9b7278d77e53|a-9b7278d77e53]]
- r212 · Raw 1637–1647 · PDF page 150 · book page 128 · b06 · [[#Evidence r212|evidence]] for [[#^a-05d0cb0e1132|a-05d0cb0e1132]] [[#^a-9b7278d77e53|a-9b7278d77e53]]
- r213 · Raw 1651–1656 · PDF page 150 · book page 128 · b07 · [[#Evidence r213|evidence]] for [[#^a-9a1ead6f7bce|a-9a1ead6f7bce]]
- r214 · Raw 1660–1660 · PDF page 150 · book page 128 · visual evidence · restatement · The side rule and page furniture accompany the preserved boxed predictor example.
- r215 · Raw 1664–1667 · PDF page 151 · book page 129 · b01 · navigation · Running heading or folio retained at its original page.
- r216 · Raw 1671–1674 · PDF page 151 · book page 129 · b02 · [[#Evidence r216|evidence]] for [[#^a-9941ad13ed1d|a-9941ad13ed1d]]
- r217 · Raw 1678–1680 · PDF page 151 · book page 129 · b03 · navigation · Transition from prediction to the on-policy control section, whose substantive explanation follows.
- r218 · Raw 1684–1689 · PDF page 151 · book page 129 · b04 · [[#Evidence r218|evidence]] for [[#^a-9941ad13ed1d|a-9941ad13ed1d]]
- r219 · Raw 1693–1699 · PDF page 151 · book page 129 · b05 · [[#Evidence r219|evidence]] for [[#^a-9941ad13ed1d|a-9941ad13ed1d]] [[#^a-c7d0dd353a11|a-c7d0dd353a11]] [[#^a-61910f2200fa|a-61910f2200fa]]
- r220 · Raw 1703–1710 · PDF page 151 · book page 129 · b06 · [[#Evidence r220|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r221 · Raw 1714–1718 · PDF page 151 · book page 129 · b07 · [[#Evidence r221|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r222 · Raw 1722–1724 · PDF page 151 · book page 129 · b08 · [[#Evidence r222|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r223 · Raw 1728–1732 · PDF page 151 · book page 129 · b09 · [[#Evidence r223|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r224 · Raw 1736–1742 · PDF page 151 · book page 129 · b10 · [[#Evidence r224|evidence]] for [[#^a-9941ad13ed1d|a-9941ad13ed1d]] [[#^a-9fad535ffe28|a-9fad535ffe28]] [[#^a-6d7cf07bf69b|a-6d7cf07bf69b]] [[#^a-5ae595b3d057|a-5ae595b3d057]] [[#^a-d66fa2fa2236|a-d66fa2fa2236]] [[#^a-61910f2200fa|a-61910f2200fa]]
- r225 · Raw 1746–1749 · PDF page 151 · book page 129 · b11 · [[#Evidence r225|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r226 · Raw 1753–1755 · PDF page 151 · book page 129 · b12 · [[#Evidence r226|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r227 · Raw 1759–1761 · PDF page 151 · book page 129 · b13 · [[#Evidence r227|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r228 · Raw 1765–1767 · PDF page 151 · book page 129 · b14 · [[#Evidence r228|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r229 · Raw 1771–1773 · PDF page 151 · book page 129 · b15 · [[#Evidence r229|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r230 · Raw 1777–1779 · PDF page 151 · book page 129 · b16 · [[#Evidence r230|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r231 · Raw 1783–1790 · PDF page 151 · book page 129 · b17 · [[#Evidence r231|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r232 · Raw 1794–1799 · PDF page 151 · book page 129 · b18 · [[#Evidence r232|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r233 · Raw 1803–1810 · PDF page 151 · book page 129 · b19 · [[#Evidence r233|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r234 · Raw 1814–1816 · PDF page 151 · book page 129 · b20 · [[#Evidence r234|evidence]] for [[#^a-a649548905c4|a-a649548905c4]]
- r235 · Raw 1820–1824 · PDF page 151 · book page 129 · b21 · [[#Evidence r235|evidence]] for [[#^a-a649548905c4|a-a649548905c4]]
- r236 · Raw 1828–1828 · PDF page 151 · book page 129 · visual evidence · [[#Evidence r236|evidence]] for [[#^a-61910f2200fa|a-61910f2200fa]]
- r237 · Raw 1832–1835 · PDF page 152 · book page 130 · b01 · navigation · Running heading or folio retained at its original page.
- r238 · Raw 1839–1841 · PDF page 152 · book page 130 · b02 · [[#Evidence r238|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r239 · Raw 1845–1848 · PDF page 152 · book page 130 · b03 · [[#Evidence r239|evidence]] for [[#^a-9941ad13ed1d|a-9941ad13ed1d]] [[#^a-c7d0dd353a11|a-c7d0dd353a11]] [[#^a-9fad535ffe28|a-9fad535ffe28]] [[#^a-79925541e4d9|a-79925541e4d9]] [[#^a-6d7cf07bf69b|a-6d7cf07bf69b]] [[#^a-5ae595b3d057|a-5ae595b3d057]] [[#^a-d66fa2fa2236|a-d66fa2fa2236]] [[#^a-aee394388488|a-aee394388488]] [[#^a-7c15f1c7689d|a-7c15f1c7689d]] [[#^a-83c0aa2dde29|a-83c0aa2dde29]] [[#^a-a64573cc0d46|a-a64573cc0d46]] [[#^a-491638f35c46|a-491638f35c46]]
- r240 · Raw 1852–1854 · PDF page 152 · book page 130 · b04 · [[#Evidence r240|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r241 · Raw 1858–1862 · PDF page 152 · book page 130 · b05 · [[#Evidence r241|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r242 · Raw 1866–1868 · PDF page 152 · book page 130 · b06 · [[#Evidence r242|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r243 · Raw 1872–1875 · PDF page 152 · book page 130 · b07 · [[#Evidence r243|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r244 · Raw 1879–1881 · PDF page 152 · book page 130 · b08 · [[#Evidence r244|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r245 · Raw 1885–1887 · PDF page 152 · book page 130 · b09 · [[#Evidence r245|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r246 · Raw 1891–1893 · PDF page 152 · book page 130 · b10 · [[#Evidence r246|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r247 · Raw 1897–1900 · PDF page 152 · book page 130 · b11 · [[#Evidence r247|evidence]] for [[#^a-491638f35c46|a-491638f35c46]]
- r248 · Raw 1904–1910 · PDF page 152 · book page 130 · b12 · [[#Evidence r248|evidence]] for [[#^a-a10fef30d594|a-a10fef30d594]] [[#^a-c302b4bef5b3|a-c302b4bef5b3]] [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r249 · Raw 1914–1916 · PDF page 152 · book page 130 · b13 · [[#Evidence r249|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r250 · Raw 1920–1922 · PDF page 152 · book page 130 · b14 · [[#Evidence r250|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r251 · Raw 1926–1929 · PDF page 152 · book page 130 · b15 · [[#Evidence r251|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r252 · Raw 1933–1935 · PDF page 152 · book page 130 · b16 · [[#Evidence r252|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r253 · Raw 1939–1941 · PDF page 152 · book page 130 · b17 · [[#Evidence r253|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r254 · Raw 1945–1956 · PDF page 152 · book page 130 · b18 · [[#Evidence r254|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r255 · Raw 1960–1962 · PDF page 152 · book page 130 · b19 · [[#Evidence r255|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r256 · Raw 1966–1975 · PDF page 152 · book page 130 · b20 · [[#Evidence r256|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r257 · Raw 1979–1981 · PDF page 152 · book page 130 · b21 · [[#Evidence r257|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r258 · Raw 1985–1987 · PDF page 152 · book page 130 · b22 · [[#Evidence r258|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r259 · Raw 1991–2001 · PDF page 152 · book page 130 · b23 · [[#Evidence r259|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r260 · Raw 2005–2007 · PDF page 152 · book page 130 · b24 · [[#Evidence r260|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r261 · Raw 2011–2027 · PDF page 152 · book page 130 · b25 · [[#Evidence r261|evidence]] for [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]] [[#^a-35efa3ab75b8|a-35efa3ab75b8]]
- r262 · Raw 2031–2031 · PDF page 152 · book page 130 · visual evidence · [[#Evidence r262|evidence]] for [[#^a-491638f35c46|a-491638f35c46]] [[#^a-f4fd316bdc3d|a-f4fd316bdc3d]]
- r263 · Raw 2035–2038 · PDF page 153 · book page 131 · b01 · navigation · Running heading or folio retained at its original page.
- r264 · Raw 2042–2049 · PDF page 153 · book page 131 · b02 · [[#Evidence r264|evidence]] for [[#^a-66de8230e6d9|a-66de8230e6d9]]
- r265 · Raw 2053–2055 · PDF page 153 · book page 131 · b03 · [[#Evidence r265|evidence]] for [[#^a-66de8230e6d9|a-66de8230e6d9]]
- r266 · Raw 2059–2068 · PDF page 153 · book page 131 · b04 · [[#Evidence r266|evidence]] for [[#^a-66de8230e6d9|a-66de8230e6d9]]
- r267 · Raw 2072–2075 · PDF page 153 · book page 131 · b05 · [[#Evidence r267|evidence]] for [[#^a-05ef0381cde4|a-05ef0381cde4]]
- r268 · Raw 2079–2082 · PDF page 153 · book page 131 · b06 · [[#Evidence r268|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r269 · Raw 2086–2089 · PDF page 153 · book page 131 · b07 · [[#Evidence r269|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r270 · Raw 2093–2095 · PDF page 153 · book page 131 · b08 · [[#Evidence r270|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r271 · Raw 2099–2101 · PDF page 153 · book page 131 · b09 · [[#Evidence r271|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r272 · Raw 2105–2108 · PDF page 153 · book page 131 · b10 · [[#Evidence r272|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r273 · Raw 2112–2114 · PDF page 153 · book page 131 · b11 · [[#Evidence r273|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r274 · Raw 2118–2120 · PDF page 153 · book page 131 · b12 · [[#Evidence r274|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r275 · Raw 2124–2136 · PDF page 153 · book page 131 · b13 · [[#Evidence r275|evidence]] for [[#^a-05ef0381cde4|a-05ef0381cde4]] [[#^a-38a0be71392f|a-38a0be71392f]] [[#^a-9c9cb66522aa|a-9c9cb66522aa]] [[#^a-e2d124e4bdf5|a-e2d124e4bdf5]] [[#^a-237e04ca8e11|a-237e04ca8e11]] [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r276 · Raw 2140–2142 · PDF page 153 · book page 131 · b14 · [[#Evidence r276|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r277 · Raw 2146–2149 · PDF page 153 · book page 131 · b15 · [[#Evidence r277|evidence]] for [[#^a-05ef0381cde4|a-05ef0381cde4]] [[#^a-38a0be71392f|a-38a0be71392f]] [[#^a-9c9cb66522aa|a-9c9cb66522aa]] [[#^a-bfb062327f93|a-bfb062327f93]] [[#^a-ff04df8a6924|a-ff04df8a6924]] [[#^a-237e04ca8e11|a-237e04ca8e11]] [[#^a-1504c2981637|a-1504c2981637]] [[#^a-3510631f43b9|a-3510631f43b9]] [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r278 · Raw 2153–2155 · PDF page 153 · book page 131 · b16 · [[#Evidence r278|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r279 · Raw 2159–2162 · PDF page 153 · book page 131 · b17 · [[#Evidence r279|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r280 · Raw 2166–2169 · PDF page 153 · book page 131 · b18 · [[#Evidence r280|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r281 · Raw 2173–2175 · PDF page 153 · book page 131 · b19 · [[#Evidence r281|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r282 · Raw 2179–2181 · PDF page 153 · book page 131 · b20 · [[#Evidence r282|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r283 · Raw 2185–2187 · PDF page 153 · book page 131 · b21 · [[#Evidence r283|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r284 · Raw 2191–2193 · PDF page 153 · book page 131 · b22 · [[#Evidence r284|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r285 · Raw 2197–2199 · PDF page 153 · book page 131 · b23 · [[#Evidence r285|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r286 · Raw 2203–2205 · PDF page 153 · book page 131 · b24 · [[#Evidence r286|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r287 · Raw 2209–2209 · PDF page 153 · book page 131 · visual evidence · [[#Evidence r287|evidence]] for [[#^a-67af6f4087a2|a-67af6f4087a2]]
- r288 · Raw 2213–2216 · PDF page 154 · book page 132 · b01 · navigation · Running heading or folio retained at its original page.
- r289 · Raw 2220–2228 · PDF page 154 · book page 132 · b02 · [[#Evidence r289|evidence]] for [[#^a-05ef0381cde4|a-05ef0381cde4]] [[#^a-9c9cb66522aa|a-9c9cb66522aa]] [[#^a-e2d124e4bdf5|a-e2d124e4bdf5]] [[#^a-6df189db9c7e|a-6df189db9c7e]]
- r290 · Raw 2232–2236 · PDF page 154 · book page 132 · b03 · [[#Evidence r290|evidence]] for [[#^a-8ec12b401557|a-8ec12b401557]] [[#^a-06971f6b3a92|a-06971f6b3a92]] [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]] [[#^a-59a2db6047f6|a-59a2db6047f6]] [[#^a-1274516a0417|a-1274516a0417]]
- r291 · Raw 2240–2242 · PDF page 154 · book page 132 · b04 · [[#Evidence r291|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r292 · Raw 2246–2248 · PDF page 154 · book page 132 · b05 · [[#Evidence r292|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r293 · Raw 2252–2255 · PDF page 154 · book page 132 · b06 · [[#Evidence r293|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r294 · Raw 2259–2261 · PDF page 154 · book page 132 · b07 · [[#Evidence r294|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r295 · Raw 2265–2267 · PDF page 154 · book page 132 · b08 · [[#Evidence r295|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r296 · Raw 2271–2274 · PDF page 154 · book page 132 · b09 · [[#Evidence r296|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r297 · Raw 2278–2280 · PDF page 154 · book page 132 · b10 · [[#Evidence r297|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r298 · Raw 2284–2286 · PDF page 154 · book page 132 · b11 · [[#Evidence r298|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r299 · Raw 2290–2303 · PDF page 154 · book page 132 · b12 · [[#Evidence r299|evidence]] for [[#^a-8ec12b401557|a-8ec12b401557]] [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r300 · Raw 2307–2309 · PDF page 154 · book page 132 · b13 · [[#Evidence r300|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r301 · Raw 2313–2315 · PDF page 154 · book page 132 · b14 · [[#Evidence r301|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r302 · Raw 2319–2321 · PDF page 154 · book page 132 · b15 · [[#Evidence r302|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r303 · Raw 2325–2329 · PDF page 154 · book page 132 · b16 · [[#Evidence r303|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r304 · Raw 2333–2336 · PDF page 154 · book page 132 · b17 · [[#Evidence r304|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r305 · Raw 2340–2342 · PDF page 154 · book page 132 · b18 · [[#Evidence r305|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r306 · Raw 2346–2348 · PDF page 154 · book page 132 · b19 · [[#Evidence r306|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r307 · Raw 2352–2359 · PDF page 154 · book page 132 · b20 · [[#Evidence r307|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r308 · Raw 2363–2365 · PDF page 154 · book page 132 · b21 · [[#Evidence r308|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r309 · Raw 2369–2391 · PDF page 154 · book page 132 · b22 · [[#Evidence r309|evidence]] for [[#^a-8ec12b401557|a-8ec12b401557]] [[#^a-06971f6b3a92|a-06971f6b3a92]] [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]] [[#^a-59a2db6047f6|a-59a2db6047f6]] [[#^a-1274516a0417|a-1274516a0417]]
- r310 · Raw 2395–2398 · PDF page 154 · book page 132 · b23 · [[#Evidence r310|evidence]] for [[#^a-0aba62b368b6|a-0aba62b368b6]]
- r311 · Raw 2402–2404 · PDF page 154 · book page 132 · b24 · [[#Evidence r311|evidence]] for [[#^a-0aba62b368b6|a-0aba62b368b6]]
- r312 · Raw 2408–2412 · PDF page 154 · book page 132 · b25 · [[#Evidence r312|evidence]] for [[#^a-0aba62b368b6|a-0aba62b368b6]]
- r313 · Raw 2416–2416 · PDF page 154 · book page 132 · visual evidence · [[#Evidence r313|evidence]] for [[#^a-9d0b1053d6d9|a-9d0b1053d6d9]]
- r314 · Raw 2420–2423 · PDF page 155 · book page 133 · b01 · navigation · Running heading or folio retained at its original page.
- r315 · Raw 2427–2430 · PDF page 155 · book page 133 · b02 · [[#Evidence r315|evidence]] for [[#^a-58ab4ab76fb2|a-58ab4ab76fb2]]
- r316 · Raw 2434–2439 · PDF page 155 · book page 133 · b03 · [[#Evidence r316|evidence]] for [[#^a-58ab4ab76fb2|a-58ab4ab76fb2]] [[#^a-018835e930d0|a-018835e930d0]] [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r317 · Raw 2443–2445 · PDF page 155 · book page 133 · b04 · [[#Evidence r317|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r318 · Raw 2449–2451 · PDF page 155 · book page 133 · b05 · [[#Evidence r318|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r319 · Raw 2455–2457 · PDF page 155 · book page 133 · b06 · [[#Evidence r319|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r320 · Raw 2461–2463 · PDF page 155 · book page 133 · b07 · [[#Evidence r320|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r321 · Raw 2467–2470 · PDF page 155 · book page 133 · b08 · [[#Evidence r321|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r322 · Raw 2474–2476 · PDF page 155 · book page 133 · b09 · [[#Evidence r322|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r323 · Raw 2480–2482 · PDF page 155 · book page 133 · b10 · [[#Evidence r323|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r324 · Raw 2486–2488 · PDF page 155 · book page 133 · b11 · [[#Evidence r324|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r325 · Raw 2492–2494 · PDF page 155 · book page 133 · b12 · [[#Evidence r325|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r326 · Raw 2498–2500 · PDF page 155 · book page 133 · b13 · [[#Evidence r326|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r327 · Raw 2504–2506 · PDF page 155 · book page 133 · b14 · [[#Evidence r327|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r328 · Raw 2510–2512 · PDF page 155 · book page 133 · b15 · [[#Evidence r328|evidence]] for [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r329 · Raw 2516–2521 · PDF page 155 · book page 133 · b16 · [[#Evidence r329|evidence]] for [[#^a-58ab4ab76fb2|a-58ab4ab76fb2]] [[#^a-018835e930d0|a-018835e930d0]] [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r330 · Raw 2525–2532 · PDF page 155 · book page 133 · b17 · [[#Evidence r330|evidence]] for [[#^a-58ab4ab76fb2|a-58ab4ab76fb2]] [[#^a-44e3e77b820e|a-44e3e77b820e]]
- r331 · Raw 2536–2538 · PDF page 155 · book page 133 · b18 · [[#Evidence r331|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r332 · Raw 2542–2544 · PDF page 155 · book page 133 · b19 · [[#Evidence r332|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r333 · Raw 2548–2550 · PDF page 155 · book page 133 · b20 · [[#Evidence r333|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r334 · Raw 2554–2556 · PDF page 155 · book page 133 · b21 · [[#Evidence r334|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r335 · Raw 2560–2562 · PDF page 155 · book page 133 · b22 · [[#Evidence r335|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r336 · Raw 2566–2568 · PDF page 155 · book page 133 · b23 · [[#Evidence r336|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r337 · Raw 2572–2574 · PDF page 155 · book page 133 · b24 · [[#Evidence r337|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r338 · Raw 2578–2580 · PDF page 155 · book page 133 · b25 · [[#Evidence r338|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r339 · Raw 2584–2586 · PDF page 155 · book page 133 · b26 · [[#Evidence r339|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r340 · Raw 2590–2592 · PDF page 155 · book page 133 · b27 · [[#Evidence r340|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r341 · Raw 2596–2599 · PDF page 155 · book page 133 · b28 · [[#Evidence r341|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r342 · Raw 2603–2605 · PDF page 155 · book page 133 · b29 · [[#Evidence r342|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r343 · Raw 2609–2611 · PDF page 155 · book page 133 · b30 · [[#Evidence r343|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r344 · Raw 2615–2617 · PDF page 155 · book page 133 · b31 · [[#Evidence r344|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r345 · Raw 2621–2623 · PDF page 155 · book page 133 · b32 · [[#Evidence r345|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r346 · Raw 2627–2629 · PDF page 155 · book page 133 · b33 · [[#Evidence r346|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r347 · Raw 2633–2635 · PDF page 155 · book page 133 · b34 · [[#Evidence r347|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r348 · Raw 2639–2641 · PDF page 155 · book page 133 · b35 · [[#Evidence r348|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r349 · Raw 2645–2647 · PDF page 155 · book page 133 · b36 · [[#Evidence r349|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r350 · Raw 2651–2653 · PDF page 155 · book page 133 · b37 · [[#Evidence r350|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r351 · Raw 2657–2664 · PDF page 155 · book page 133 · b38 · [[#Evidence r351|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r352 · Raw 2668–2670 · PDF page 155 · book page 133 · b39 · [[#Evidence r352|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r353 · Raw 2674–2686 · PDF page 155 · book page 133 · b40 · [[#Evidence r353|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r354 · Raw 2690–2701 · PDF page 155 · book page 133 · b41 · [[#Evidence r354|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r355 · Raw 2705–2707 · PDF page 155 · book page 133 · b42 · [[#Evidence r355|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r356 · Raw 2711–2718 · PDF page 155 · book page 133 · b43 · [[#Evidence r356|evidence]] for [[#^a-8ec12b401557|a-8ec12b401557]] [[#^a-923b977f5d8d|a-923b977f5d8d]] [[#^a-0440311abfe7|a-0440311abfe7]] [[#^a-9f1067f4983a|a-9f1067f4983a]]
- r357 · Raw 2722–2722 · PDF page 155 · book page 133 · visual evidence · [[#Evidence r357|evidence]] for [[#^a-0440311abfe7|a-0440311abfe7]]
- r358 · Raw 2726–2729 · PDF page 156 · book page 134 · b01 · navigation · Running heading or folio retained at its original page.
- r359 · Raw 2733–2736 · PDF page 156 · book page 134 · b02 · [[#Evidence r359|evidence]] for [[#^a-846244f24caf|a-846244f24caf]]
- r360 · Raw 2740–2742 · PDF page 156 · book page 134 · b03 · [[#Evidence r360|evidence]] for [[#^a-58ab4ab76fb2|a-58ab4ab76fb2]] [[#^a-018835e930d0|a-018835e930d0]] [[#^a-846244f24caf|a-846244f24caf]]
- r361 · Raw 2746–2753 · PDF page 156 · book page 134 · b04 · [[#Evidence r361|evidence]] for [[#^a-8ec12b401557|a-8ec12b401557]] [[#^a-923b977f5d8d|a-923b977f5d8d]] [[#^a-0440311abfe7|a-0440311abfe7]] [[#^a-846244f24caf|a-846244f24caf]] [[#^a-9f1067f4983a|a-9f1067f4983a]]
- r362 · Raw 2757–2765 · PDF page 156 · book page 134 · b05 · [[#Evidence r362|evidence]] for [[#^a-58ab4ab76fb2|a-58ab4ab76fb2]] [[#^a-923b977f5d8d|a-923b977f5d8d]] [[#^a-0440311abfe7|a-0440311abfe7]] [[#^a-846244f24caf|a-846244f24caf]]
- r363 · Raw 2769–2772 · PDF page 156 · book page 134 · b06 · [[#Evidence r363|evidence]] for [[#^a-3a292e4adc09|a-3a292e4adc09]]
- r364 · Raw 2776–2787 · PDF page 156 · book page 134 · b07 · [[#Evidence r364|evidence]] for [[#^a-3a292e4adc09|a-3a292e4adc09]]
- r365 · Raw 2791–2803 · PDF page 156 · book page 134 · b08 · [[#Evidence r365|evidence]] for [[#^a-3a292e4adc09|a-3a292e4adc09]] [[#^a-eacd0f19c456|a-eacd0f19c456]] [[#^a-0f9298dcbe51|a-0f9298dcbe51]] [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r366 · Raw 2807–2807 · PDF page 156 · book page 134 · visual evidence · [[#Evidence r366|evidence]] for [[#^a-846244f24caf|a-846244f24caf]]
- r367 · Raw 2811–2814 · PDF page 157 · book page 135 · b01 · navigation · Running heading or folio retained at its original page.
- r368 · Raw 2818–2820 · PDF page 157 · book page 135 · b02 · [[#Evidence r368|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r369 · Raw 2824–2826 · PDF page 157 · book page 135 · b03 · [[#Evidence r369|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r370 · Raw 2830–2832 · PDF page 157 · book page 135 · b04 · [[#Evidence r370|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r371 · Raw 2836–2838 · PDF page 157 · book page 135 · b05 · [[#Evidence r371|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r372 · Raw 2842–2844 · PDF page 157 · book page 135 · b06 · [[#Evidence r372|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r373 · Raw 2848–2853 · PDF page 157 · book page 135 · b07 · [[#Evidence r373|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r374 · Raw 2857–2859 · PDF page 157 · book page 135 · b08 · [[#Evidence r374|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r375 · Raw 2863–2865 · PDF page 157 · book page 135 · b09 · [[#Evidence r375|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r376 · Raw 2869–2872 · PDF page 157 · book page 135 · b10 · [[#Evidence r376|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r377 · Raw 2876–2878 · PDF page 157 · book page 135 · b11 · [[#Evidence r377|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r378 · Raw 2882–2884 · PDF page 157 · book page 135 · b12 · [[#Evidence r378|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r379 · Raw 2888–2891 · PDF page 157 · book page 135 · b13 · [[#Evidence r379|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r380 · Raw 2895–2897 · PDF page 157 · book page 135 · b14 · [[#Evidence r380|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r381 · Raw 2901–2905 · PDF page 157 · book page 135 · b15 · [[#Evidence r381|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r382 · Raw 2909–2914 · PDF page 157 · book page 135 · b16 · [[#Evidence r382|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r383 · Raw 2918–2920 · PDF page 157 · book page 135 · b17 · [[#Evidence r383|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r384 · Raw 2924–2931 · PDF page 157 · book page 135 · b18 · [[#Evidence r384|evidence]] for [[#^a-3a292e4adc09|a-3a292e4adc09]] [[#^a-0374c43eb632|a-0374c43eb632]] [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r385 · Raw 2935–2941 · PDF page 157 · book page 135 · b19 · [[#Evidence r385|evidence]] for [[#^a-3a292e4adc09|a-3a292e4adc09]] [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r386 · Raw 2945–2962 · PDF page 157 · book page 135 · b20 · [[#Evidence r386|evidence]] for [[#^a-3a292e4adc09|a-3a292e4adc09]] [[#^a-0374c43eb632|a-0374c43eb632]] [[#^a-974e4dd74cc4|a-974e4dd74cc4]]
- r387 · Raw 2966–2971 · PDF page 157 · book page 135 · b21 · [[#Evidence r387|evidence]] for [[#^a-0374c43eb632|a-0374c43eb632]] [[#^a-611d642bbf8d|a-611d642bbf8d]] [[#^a-974e4dd74cc4|a-974e4dd74cc4]]
- r388 · Raw 2975–2975 · PDF page 157 · book page 135 · visual evidence · [[#Evidence r388|evidence]] for [[#^a-b7fa07f569fe|a-b7fa07f569fe]]
- r389 · Raw 2979–2982 · PDF page 158 · book page 136 · b01 · navigation · Running heading or folio retained at its original page.
- r390 · Raw 2986–2988 · PDF page 158 · book page 136 · b02 · [[#Evidence r390|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r391 · Raw 2992–2994 · PDF page 158 · book page 136 · b03 · [[#Evidence r391|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r392 · Raw 2998–3000 · PDF page 158 · book page 136 · b04 · [[#Evidence r392|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r393 · Raw 3004–3006 · PDF page 158 · book page 136 · b05 · [[#Evidence r393|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r394 · Raw 3010–3012 · PDF page 158 · book page 136 · b06 · [[#Evidence r394|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r395 · Raw 3016–3019 · PDF page 158 · book page 136 · b07 · [[#Evidence r395|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r396 · Raw 3023–3025 · PDF page 158 · book page 136 · b08 · [[#Evidence r396|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r397 · Raw 3029–3031 · PDF page 158 · book page 136 · b09 · [[#Evidence r397|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r398 · Raw 3035–3037 · PDF page 158 · book page 136 · b10 · [[#Evidence r398|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r399 · Raw 3041–3043 · PDF page 158 · book page 136 · b11 · [[#Evidence r399|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r400 · Raw 3047–3056 · PDF page 158 · book page 136 · b12 · [[#Evidence r400|evidence]] for [[#^a-0374c43eb632|a-0374c43eb632]] [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r401 · Raw 3060–3062 · PDF page 158 · book page 136 · b13 · [[#Evidence r401|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r402 · Raw 3066–3069 · PDF page 158 · book page 136 · b14 · [[#Evidence r402|evidence]] for [[#^a-0374c43eb632|a-0374c43eb632]] [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r403 · Raw 3073–3075 · PDF page 158 · book page 136 · b15 · [[#Evidence r403|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r404 · Raw 3079–3082 · PDF page 158 · book page 136 · b16 · [[#Evidence r404|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r405 · Raw 3086–3089 · PDF page 158 · book page 136 · b17 · [[#Evidence r405|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r406 · Raw 3093–3095 · PDF page 158 · book page 136 · b18 · [[#Evidence r406|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r407 · Raw 3099–3101 · PDF page 158 · book page 136 · b19 · [[#Evidence r407|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r408 · Raw 3105–3107 · PDF page 158 · book page 136 · b20 · [[#Evidence r408|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r409 · Raw 3111–3113 · PDF page 158 · book page 136 · b21 · [[#Evidence r409|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r410 · Raw 3117–3119 · PDF page 158 · book page 136 · b22 · [[#Evidence r410|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r411 · Raw 3123–3125 · PDF page 158 · book page 136 · b23 · [[#Evidence r411|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r412 · Raw 3129–3131 · PDF page 158 · book page 136 · b24 · [[#Evidence r412|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r413 · Raw 3135–3137 · PDF page 158 · book page 136 · b25 · [[#Evidence r413|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r414 · Raw 3141–3143 · PDF page 158 · book page 136 · b26 · [[#Evidence r414|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r415 · Raw 3147–3149 · PDF page 158 · book page 136 · b27 · [[#Evidence r415|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r416 · Raw 3153–3155 · PDF page 158 · book page 136 · b28 · [[#Evidence r416|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r417 · Raw 3159–3161 · PDF page 158 · book page 136 · b29 · [[#Evidence r417|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r418 · Raw 3165–3167 · PDF page 158 · book page 136 · b30 · [[#Evidence r418|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r419 · Raw 3171–3173 · PDF page 158 · book page 136 · b31 · [[#Evidence r419|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r420 · Raw 3177–3179 · PDF page 158 · book page 136 · b32 · [[#Evidence r420|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r421 · Raw 3183–3185 · PDF page 158 · book page 136 · b33 · [[#Evidence r421|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r422 · Raw 3189–3191 · PDF page 158 · book page 136 · b34 · [[#Evidence r422|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r423 · Raw 3195–3197 · PDF page 158 · book page 136 · b35 · [[#Evidence r423|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r424 · Raw 3201–3203 · PDF page 158 · book page 136 · b36 · [[#Evidence r424|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r425 · Raw 3207–3209 · PDF page 158 · book page 136 · b37 · [[#Evidence r425|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r426 · Raw 3213–3218 · PDF page 158 · book page 136 · b38 · [[#Evidence r426|evidence]] for [[#^a-ac0507f0ed0c|a-ac0507f0ed0c]]
- r427 · Raw 3222–3225 · PDF page 158 · book page 136 · b39 · [[#Evidence r427|evidence]] for [[#^a-8820426d90b6|a-8820426d90b6]]
- r428 · Raw 3229–3238 · PDF page 158 · book page 136 · b40 · [[#Evidence r428|evidence]] for [[#^a-8820426d90b6|a-8820426d90b6]]
- r429 · Raw 3242–3242 · PDF page 158 · book page 136 · visual evidence · [[#Evidence r429|evidence]] for [[#^a-0d8f583a5f04|a-0d8f583a5f04]]
- r430 · Raw 3246–3249 · PDF page 159 · book page 137 · b01 · navigation · Running heading or folio retained at its original page.
- r431 · Raw 3253–3256 · PDF page 159 · book page 137 · b02 · [[#Evidence r431|evidence]] for [[#^a-8820426d90b6|a-8820426d90b6]] [[#^a-1a773e1bcd65|a-1a773e1bcd65]] [[#^a-3ebb465c7c63|a-3ebb465c7c63]] [[#^a-79753a0790e6|a-79753a0790e6]]
- r432 · Raw 3260–3267 · PDF page 159 · book page 137 · b03 · [[#Evidence r432|evidence]] for [[#^a-8820426d90b6|a-8820426d90b6]] [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r433 · Raw 3271–3277 · PDF page 159 · book page 137 · b04 · [[#Evidence r433|evidence]] for [[#^a-8820426d90b6|a-8820426d90b6]] [[#^a-1a773e1bcd65|a-1a773e1bcd65]] [[#^a-3ebb465c7c63|a-3ebb465c7c63]] [[#^a-79753a0790e6|a-79753a0790e6]]
- r434 · Raw 3281–3283 · PDF page 159 · book page 137 · b05 · [[#Evidence r434|evidence]] for [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r435 · Raw 3287–3289 · PDF page 159 · book page 137 · b06 · [[#Evidence r435|evidence]] for [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r436 · Raw 3293–3300 · PDF page 159 · book page 137 · b07 · [[#Evidence r436|evidence]] for [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r437 · Raw 3304–3306 · PDF page 159 · book page 137 · b08 · [[#Evidence r437|evidence]] for [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r438 · Raw 3310–3323 · PDF page 159 · book page 137 · b09 · [[#Evidence r438|evidence]] for [[#^a-6596e2bf8067|a-6596e2bf8067]] [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r439 · Raw 3327–3329 · PDF page 159 · book page 137 · b10 · [[#Evidence r439|evidence]] for [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r440 · Raw 3333–3340 · PDF page 159 · book page 137 · b11 · [[#Evidence r440|evidence]] for [[#^a-6596e2bf8067|a-6596e2bf8067]] [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r441 · Raw 3344–3351 · PDF page 159 · book page 137 · b12 · [[#Evidence r441|evidence]] for [[#^a-6596e2bf8067|a-6596e2bf8067]] [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r442 · Raw 3355–3361 · PDF page 159 · book page 137 · b13 · [[#Evidence r442|evidence]] for [[#^a-ac0507f0ed0c|a-ac0507f0ed0c]] [[#^a-f37f57cfd75d|a-f37f57cfd75d]]
- r443 · Raw 3365–3365 · PDF page 159 · book page 137 · visual evidence · [[#Evidence r443|evidence]] for [[#^a-3ebb465c7c63|a-3ebb465c7c63]]
- r444 · Raw 3369–3372 · PDF page 160 · book page 138 · b01 · navigation · Running heading or folio retained at its original page.
- r445 · Raw 3376–3379 · PDF page 160 · book page 138 · b02 · [[#Evidence r445|evidence]] for [[#^a-4562f33f459e|a-4562f33f459e]]
- r446 · Raw 3383–3392 · PDF page 160 · book page 138 · b03 · [[#Evidence r446|evidence]] for [[#^a-4562f33f459e|a-4562f33f459e]] [[#^a-41fe3b18adfa|a-41fe3b18adfa]]
- r447 · Raw 3396–3407 · PDF page 160 · book page 138 · b04 · [[#Evidence r447|evidence]] for [[#^a-41fe3b18adfa|a-41fe3b18adfa]]
- r448 · Raw 3411–3426 · PDF page 160 · book page 138 · b05 · [[#Evidence r448|evidence]] for [[#^a-41fe3b18adfa|a-41fe3b18adfa]]
- r449 · Raw 3430–3440 · PDF page 160 · book page 138 · b06 · [[#Evidence r449|evidence]] for [[#^a-41fe3b18adfa|a-41fe3b18adfa]]
- r450 · Raw 3444–3444 · PDF page 160 · book page 138 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r451 · Raw 3448–3451 · PDF page 161 · book page 139 · b01 · navigation · Running heading or folio retained at its original page.
- r452 · Raw 3455–3457 · PDF page 161 · book page 139 · b02 · navigation · Section or chapter heading.
- r453 · Raw 3461–3465 · PDF page 161 · book page 139 · b03 · [[#Evidence r453|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r454 · Raw 3469–3475 · PDF page 161 · book page 139 · b04 · [[#Evidence r454|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r455 · Raw 3479–3486 · PDF page 161 · book page 139 · b05 · [[#Evidence r455|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r456 · Raw 3490–3492 · PDF page 161 · book page 139 · b06 · [[#Evidence r456|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r457 · Raw 3496–3501 · PDF page 161 · book page 139 · b07 · [[#Evidence r457|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r458 · Raw 3505–3508 · PDF page 161 · book page 139 · b08 · [[#Evidence r458|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r459 · Raw 3512–3520 · PDF page 161 · book page 139 · b09 · [[#Evidence r459|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r460 · Raw 3524–3532 · PDF page 161 · book page 139 · b10 · [[#Evidence r460|evidence]] for [[#^a-785f065c7a35|a-785f065c7a35]] [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r461 · Raw 3536–3545 · PDF page 161 · book page 139 · b11 · [[#Evidence r461|evidence]] for [[#^a-08ef25e8d19b|a-08ef25e8d19b]]
- r462 · Raw 3549–3549 · PDF page 161 · book page 139 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r463 · Raw 3553–3556 · PDF page 162 · book page 140 · b01 · navigation · Running heading or folio retained at its original page.
- r464 · Raw 3560–3565 · PDF page 162 · book page 140 · b02 · [[#Evidence r464|evidence]] for [[#^a-b8e5b3693e00|a-b8e5b3693e00]]
- r465 · Raw 3569–3584 · PDF page 162 · book page 140 · b03 · [[#Evidence r465|evidence]] for [[#^a-cbd635f4d95c|a-cbd635f4d95c]] [[#^a-b8e5b3693e00|a-b8e5b3693e00]]
- r466 · Raw 3588–3593 · PDF page 162 · book page 140 · b04 · [[#Evidence r466|evidence]] for [[#^a-b8e5b3693e00|a-b8e5b3693e00]]
- r467 · Raw 3597–3601 · PDF page 162 · book page 140 · b05 · [[#Evidence r467|evidence]] for [[#^a-b8e5b3693e00|a-b8e5b3693e00]]
- r468 · Raw 3605–3605 · PDF page 162 · book page 140 · visual evidence · [[#Evidence r468|evidence]] for [[#^a-b8e5b3693e00|a-b8e5b3693e00]]
- s01 · Structured 3–3 · Temporal-Difference Learning · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Temporal-Difference Learning · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> Chapter 6
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b03 · lines 17–31 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> If one had to identify one idea as central and novel to reinforcement learning, it would
> undoubtedly be temporal-di↵erence (TD) learning. TD learning is a combination of
> Monte Carlo ideas and dynamic programming (DP) ideas. Like Monte Carlo methods,
> TD methods can learn directly from raw experience without a model of the environment’s
> dynamics.
> Like DP, TD methods update estimates based in part on other learned
> estimates, without waiting for a ﬁnal outcome (they bootstrap). The relationship between
> TD, DP, and Monte Carlo methods is a recurring theme in the theory of reinforcement
> learning; this chapter is the beginning of our exploration of it. Before we are done, we
> will see that these ideas and methods blend into each other and can be combined in many
> ways. In particular, in Chapter 7 we introduce n-step algorithms, which provide a bridge
> from TD to Monte Carlo methods, and in Chapter 12 we introduce the TD(λ) algorithm,
> which seamlessly uniﬁes them.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b04 · lines 35–39 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> As usual, we start by focusing on the policy evaluation or prediction problem, the
> problem of estimating the value function v⇡for a given policy ⇡. For the control problem
> (ﬁnding an optimal policy), DP, TD, and Monte Carlo methods all use some variation of
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b05 · lines 43–46 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> generalized policy iteration (GPI). The di↵erences in the methods are primarily di↵erences
> in their approaches to the prediction problem.
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b06 · lines 50–53 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> 6.1
> TD Prediction
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b07 · lines 57–64 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> Both TD and Monte Carlo methods use experience to solve the prediction problem. Given
> some experience following a policy ⇡, both methods update their estimate V of v⇡for
> the nonterminal states St occurring in that experience. Roughly speaking, Monte Carlo
> methods wait until the return following the visit is known, then use that return as a
> target for V (St). A simple every-visit Monte Carlo method suitable for nonstationary
> environments is
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b08 · lines 68–71 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> ,
> (6.1)
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b09 · lines 75–77 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> V (St) V (St) + ↵
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b10 · lines 81–83 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> Gt −V (St)
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b11 · lines 87–89 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> h
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 141 · book page 119 · b12 · lines 93–95 · [[AI Engineer - Attachments/RLbook2020.pdf#page=141|PDF page 141]]

> ````text
> i
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b02 · lines 106–113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> where Gt is the actual return following time t, and ↵is a constant step-size parameter (c.f.,
> Equation 2.4). Let us call this method constant-↵MC. Whereas Monte Carlo methods
> must wait until the end of the episode to determine the increment to V (St) (only then is
> Gt known), TD methods need to wait only until the next time step. At time t + 1 they
> immediately form a target and make a useful update using the observed reward Rt+1 and
> the estimate V (St+1). The simplest TD method makes the update
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b03 · lines 117–119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> (6.2)
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b04 · lines 123–125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> V (St) V (St) + ↵
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b05 · lines 129–131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> Rt+1 + γV (St+1) −V (St)
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b06 · lines 135–137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> h
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b07 · lines 141–143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> i
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b08 · lines 147–153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> immediately on transition to St+1 and receiving Rt+1. In e↵ect, the target for the Monte
> Carlo update is Gt, whereas the target for the TD update is Rt+1 + γV (St+1). This TD
> method is called TD(0), or one-step TD, because it is a special case of the TD(λ) and
> n-step TD methods developed in Chapter 12 and Chapter 7. The box below speciﬁes
> TD(0) completely in procedural form.
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b09 · lines 157–159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> Tabular TD(0) for estimating v⇡
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b10 · lines 163–167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> Input: the policy ⇡to be evaluated
> Algorithm parameter: step size ↵2 (0, 1]
> Initialize V (s), for all s 2 S+, arbitrarily except that V (terminal) = 0
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b11 · lines 171–173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> Loop for each episode:
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b12 · lines 177–180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> Initialize S
> Loop for each step of episode:
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b13 · lines 184–187 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> A action given by ⇡for S
> Take action A, observe R, S0
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b14 · lines 191–193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> V (S) V (S) + ↵
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b15 · lines 197–199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> R + γV (S0) −V (S)
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b16 · lines 203–205 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> ⇥
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b17 · lines 209–211 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> ⇤
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b18 · lines 215–217 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> S S0
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b19 · lines 221–223 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> until S is terminal
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b20 · lines 227–230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> Because TD(0) bases its update in part on an existing estimate, we say that it is a
> bootstrapping method, like DP. We know from Chapter 3 that
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b21 · lines 234–237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> v⇡(s) .= E⇡[Gt | St =s]
> (6.3)
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b22 · lines 241–244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> = E⇡[Rt+1 + γGt+1 | St =s]
> (from (3.9))
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b23 · lines 248–251 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> = E⇡[Rt+1 + γv⇡(St+1) | St =s] .
> (6.4)
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · b24 · lines 255–264 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> ````text
> Roughly speaking, Monte Carlo methods use an estimate of (6.3) as a target, whereas
> DP methods use an estimate of (6.4) as a target. The Monte Carlo target is an estimate
> because the expected value in (6.3) is not known; a sample return is used in place of the
> real expected return. The DP target is an estimate not because of the expected values,
> which are assumed to be completely provided by a model of the environment, but because
> v⇡(St+1) is not known and the current estimate, V (St+1), is used instead. The TD target
> is an estimate for both reasons: it samples the expected values in (6.4) and it uses the
> current estimate V instead of the true v⇡. Thus, TD methods combine the sampling of
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 142 · book page 120 · visual evidence · lines 268–268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=142|PDF page 142]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=142|View original page]]

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b02 · lines 279–283 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Monte Carlo with the bootstrapping of DP. As we shall see, with care and imagination
> this can take us a long way toward obtaining the advantages of both Monte Carlo and
> DP methods.
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b03 · lines 287–289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> TD(0)
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b04 · lines 293–304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Shown to the right is the backup diagram for tabular TD(0). The value
> estimate for the state node at the top of the backup diagram is updated on
> the basis of the one sample transition from it to the immediately following
> state. We refer to TD and Monte Carlo updates as sample updates because
> they involve looking ahead to a sample successor state (or state–action pair),
> using the value of the successor and the reward along the way to compute a
> backed-up value, and then updating the value of the original state (or state–
> action pair) accordingly. Sample updates di↵er from the expected updates
> of DP methods in that they are based on a single sample successor rather than on a
> complete distribution of all possible successors.
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b05 · lines 308–313 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Finally, note that the quantity in brackets in the TD(0) update is a sort of error,
> measuring the di↵erence between the estimated value of St and the better estimate
> Rt+1 + γV (St+1). This quantity, called the TD error, arises in various forms throughout
> reinforcement learning:
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b06 · lines 317–320 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> δt .= Rt+1 + γV (St+1) −V (St).
> (6.5)
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b07 · lines 324–330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Notice that the TD error at each time is the error in the estimate made at that time.
> Because the TD error depends on the next state and next reward, it is not actually
> available until one time step later. That is, δt is the error in V (St), available at time
> t + 1. Also note that if the array V does not change during the episode (as it does not in
> Monte Carlo methods), then the Monte Carlo error can be written as a sum of TD errors:
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b08 · lines 334–337 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Gt −V (St) = Rt+1 + γGt+1 −V (St) + γV (St+1) −γV (St+1)
> (from (3.9))
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b09 · lines 341–343 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> = δt + γ
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b10 · lines 347–349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Gt+1 −V (St+1)
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b11 · lines 353–355 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> #
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b12 · lines 359–361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> $
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b13 · lines 365–367 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Gt+2 −V (St+2)
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b14 · lines 371–373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> = δt + γδt+1 + γ2#
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b15 · lines 377–379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> $
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b16 · lines 383–385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> GT −V (ST )
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b17 · lines 389–391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> = δt + γδt+1 + γ2δt+2 + · · · + γT −t−1δT −1 + γT −t#
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b18 · lines 395–397 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> $
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b19 · lines 401–403 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> = δt + γδt+1 + γ2δt+2 + · · · + γT −t−1δT −1 + γT −t#
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b20 · lines 407–410 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> 0 −0
> $
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b21 · lines 414–416 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> =
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b22 · lines 420–423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> γk−tδk.
> (6.6)
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b23 · lines 427–429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> k=t
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b24 · lines 433–436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> T −1
> X
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b25 · lines 440–444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> This identity is not exact if V is updated during the episode (as it is in TD(0)), but if the
> step size is small then it may still hold approximately. Generalizations of this identity
> play an important role in the theory and algorithms of temporal-di↵erence learning.
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · b26 · lines 448–455 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> ````text
> Exercise 6.1 If V changes during the episode, then (6.6) only holds approximately; what
> would the di↵erence be between the two sides? Let Vt denote the array of state values
> used at time t in the TD error (6.5) and in the TD update (6.2). Redo the derivation
> above to determine the additional amount that must be added to the sum of TD errors
> in order to equal the Monte Carlo error.
> ⇤
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 143 · book page 121 · visual evidence · lines 459–459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=143|PDF page 143]]

> Page inventory records 0 embedded image placements and 14 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=143|View original page]]

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 144 · book page 122 · b02 · lines 470–483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=144|PDF page 144]]

> ````text
> Example 6.1: Driving Home Each day as you drive home from work, you try to
> predict how long it will take to get home. When you leave your oﬃce, you note the time,
> the day of week, the weather, and anything else that might be relevant. Say on this
> Friday you are leaving at exactly 6 o’clock, and you estimate that it will take 30 minutes
> to get home. As you reach your car it is 6:05, and you notice it is starting to rain. Traﬃc
> is often slower in the rain, so you reestimate that it will take 35 minutes from then, or a
> total of 40 minutes. Fifteen minutes later you have completed the highway portion of
> your journey in good time. As you exit onto a secondary road you cut your estimate of
> total travel time to 35 minutes. Unfortunately, at this point you get stuck behind a slow
> truck, and the road is too narrow to pass. You end up having to follow the truck until
> you turn onto the side street where you live at 6:40. Three minutes later you are home.
> The sequence of states, times, and predictions is thus as follows:
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 144 · book page 122 · b03 · lines 487–519 · [[AI Engineer - Attachments/RLbook2020.pdf#page=144|PDF page 144]]

> ````text
> Elapsed Time
> Predicted
> Predicted
> State
> (minutes)
> Time to Go
> Total Time
> leaving oﬃce, friday at 6
> 0
> 30
> 30
> reach car, raining
> 5
> 35
> 40
> exiting highway
> 20
> 15
> 35
> 2ndary road, behind truck
> 30
> 10
> 40
> entering home street
> 40
> 3
> 43
> arrive home
> 43
> 0
> 43
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 144 · book page 122 · b04 · lines 523–528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=144|PDF page 144]]

> ````text
> The rewards in this example are the elapsed times on each leg of the journey.1 We are
> not discounting (γ = 1), and thus the return for each state is the actual time to go from
> that state. The value of each state is the expected time to go. The second column of
> numbers gives the current estimated value for each state encountered.
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 144 · book page 122 · b05 · lines 532–546 · [[AI Engineer - Attachments/RLbook2020.pdf#page=144|PDF page 144]]

> ````text
> A simple way to view the operation of Monte Carlo methods is to plot the predicted
> total time (the last column) over the sequence, as in Figure 6.1 (left). The red arrows
> show the changes in predictions recommended by the constant-↵MC method (6.1), for
> ↵= 1. These are exactly the errors between the estimated value (predicted time to go)
> in each state and the actual return (actual time to go). For example, when you exited
> the highway you thought it would take only 15 minutes more to get home, but in fact it
> took 23 minutes. Equation 6.1 applies at this point and determines an increment in the
> estimate of time to go after exiting the highway. The error, Gt −V (St), at this time is
> eight minutes. Suppose the step-size parameter, ↵, is 1/2. Then the predicted time to go
> after exiting the highway would be revised upward by four minutes as a result of this
> experience. This is probably too large a change in this case; the truck was probably just
> an unlucky break. In any event, the change can only be made o↵-line, that is, after you
> have reached home. Only at this point do you know any of the actual returns.
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 144 · book page 122 · b06 · lines 550–555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=144|PDF page 144]]

> ````text
> Is it necessary to wait until the ﬁnal outcome is known before learning can begin?
> Suppose on another day you again estimate when leaving your oﬃce that it will take 30
> minutes to drive home, but then you become stuck in a massive traﬃc jam. Twenty-ﬁve
> minutes after leaving the oﬃce you are still bumper-to-bumper on the highway. You now
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 144 · book page 122 · b07 · lines 559–563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=144|PDF page 144]]

> ````text
> 1If this were a control problem with the objective of minimizing travel time, then we would of course
> make the rewards the negative of the elapsed time. But because we are concerned here only with
> prediction (policy evaluation), we can keep things simple by using positive numbers.
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 144 · book page 122 · visual evidence · lines 567–567 · [[AI Engineer - Attachments/RLbook2020.pdf#page=144|PDF page 144]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=144|View original page]]

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b02 · lines 578–580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 45
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b03 · lines 584–586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 45
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b04 · lines 590–592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> actual outcome
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b05 · lines 596–599 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> actual
> outcome
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b06 · lines 603–605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 40
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b07 · lines 609–611 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 40
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b08 · lines 615–617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> Predicted
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b09 · lines 621–624 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> total
> travel
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b10 · lines 628–630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 35
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b11 · lines 634–636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 35
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b12 · lines 640–642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> time
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b13 · lines 646–648 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 30
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b14 · lines 652–654 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 30
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b15 · lines 658–663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 2ndary
> home
> arrive
> reach
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b16 · lines 667–669 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> leaving
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b17 · lines 673–677 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> 2ndary
> home
> arrive
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b18 · lines 681–683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> reach
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b19 · lines 687–691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> car
> street
> home
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b20 · lines 695–698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> road
> leaving
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b21 · lines 702–704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> office
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b22 · lines 708–712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> car
> street
> home
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b23 · lines 716–718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> road
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b24 · lines 722–725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> exiting
> highway
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b25 · lines 729–731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> office
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b26 · lines 735–738 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> exiting
> highway
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b27 · lines 742–744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> Situation
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b28 · lines 748–750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> Situation
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b29 · lines 754–757 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> Figure 6.1: Changes recommended in the driving home example by Monte Carlo methods (left)
> and TD methods (right).
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b30 · lines 761–767 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> estimate that it will take another 25 minutes to get home, for a total of 50 minutes. As
> you wait in traﬃc, you already know that your initial estimate of 30 minutes was too
> optimistic. Must you wait until you get home before increasing your estimate for the
> initial state? According to the Monte Carlo approach you must, because you don’t yet
> know the true return.
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b31 · lines 771–777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> According to a TD approach, on the other hand, you would learn immediately, shifting
> your initial estimate from 30 minutes toward 50. In fact, each estimate would be shifted
> toward the estimate that immediately follows it. Returning to our ﬁrst day of driving,
> Figure 6.1 (right) shows the changes in the predictions recommended by the TD rule
> (6.2) (these are the changes made by the rule if ↵= 1). Each error is proportional to the
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b32 · lines 781–783 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> change over time of the prediction, that is, to the temporal di↵erences in predictions.
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b33 · lines 787–792 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> Besides giving you something to do while waiting in traﬃc, there are several computa-
> tional reasons why it is advantageous to learn based on your current predictions rather
> than waiting until termination when you know the actual return. We brieﬂy discuss some
> of these in the next section.
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b34 · lines 796–798 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> Exercise 6.2 This is an exercise to help develop your intuition about why TD methods
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · b35 · lines 802–814 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> ````text
> are often more eﬃcient than Monte Carlo methods. Consider the driving home example
> and how it is addressed by TD and Monte Carlo methods. Can you imagine a scenario
> in which a TD update would be better on average than a Monte Carlo update? Give
> an example scenario—a description of past experience and a current state—in which
> you would expect the TD update to be better. Here’s a hint: Suppose you have lots
> of experience driving home from work. Then you move to a new building and a new
> parking lot (but you still enter the highway at the same place). Now you are starting
> to learn predictions for the new building. Can you see why TD updates are likely to be
> much better, at least initially, in this case? Might the same sort of thing happen in the
> original scenario?
> ⇤
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 145 · book page 123 · visual evidence · lines 818–818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=145|PDF page 145]]

> Page inventory records 0 embedded image placements and 49 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=145|View original page]]

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 146 · book page 124 · b02 · lines 829–832 · [[AI Engineer - Attachments/RLbook2020.pdf#page=146|PDF page 146]]

> ````text
> 6.2
> Advantages of TD Prediction Methods
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 146 · book page 124 · b03 · lines 836–842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=146|PDF page 146]]

> ````text
> TD methods update their estimates based in part on other estimates. They learn a
> guess from a guess—they bootstrap. Is this a good thing to do? What advantages do
> TD methods have over Monte Carlo and DP methods? Developing and answering such
> questions will take the rest of this book and more. In this section we brieﬂy anticipate
> some of the answers.
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 146 · book page 124 · b04 · lines 846–849 · [[AI Engineer - Attachments/RLbook2020.pdf#page=146|PDF page 146]]

> ````text
> Obviously, TD methods have an advantage over DP methods in that they do not
> require a model of the environment, of its reward and next-state probability distributions.
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 146 · book page 124 · b05 · lines 853–865 · [[AI Engineer - Attachments/RLbook2020.pdf#page=146|PDF page 146]]

> ````text
> The next most obvious advantage of TD methods over Monte Carlo methods is that
> they are naturally implemented in an online, fully incremental fashion. With Monte
> Carlo methods one must wait until the end of an episode, because only then is the return
> known, whereas with TD methods one need wait only one time step. Surprisingly often
> this turns out to be a critical consideration. Some applications have very long episodes, so
> that delaying all learning until the end of the episode is too slow. Other applications are
> continuing tasks and have no episodes at all. Finally, as we noted in the previous chapter,
> some Monte Carlo methods must ignore or discount episodes on which experimental
> actions are taken, which can greatly slow learning. TD methods are much less susceptible
> to these problems because they learn from each transition regardless of what subsequent
> actions are taken.
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 146 · book page 124 · b06 · lines 869–879 · [[AI Engineer - Attachments/RLbook2020.pdf#page=146|PDF page 146]]

> ````text
> But are TD methods sound? Certainly it is convenient to learn one guess from the
> next, without waiting for an actual outcome, but can we still guarantee convergence
> to the correct answer? Happily, the answer is yes. For any ﬁxed policy ⇡, TD(0) has
> been proved to converge to v⇡, in the mean for a constant step-size parameter if it is
> suﬃciently small, and with probability 1 if the step-size parameter decreases according to
> the usual stochastic approximation conditions (2.7). Most convergence proofs apply only
> to the table-based case of the algorithm presented above (6.2), but some also apply to
> the case of general linear function approximation. These results are discussed in a more
> general setting in Section 9.4.
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 146 · book page 124 · b07 · lines 883–892 · [[AI Engineer - Attachments/RLbook2020.pdf#page=146|PDF page 146]]

> ````text
> If both TD and Monte Carlo methods converge asymptotically to the correct predictions,
> then a natural next question is “Which gets there ﬁrst?” In other words, which method
> learns faster? Which makes the more eﬃcient use of limited data? At the current time
> this is an open question in the sense that no one has been able to prove mathematically
> that one method converges faster than the other. In fact, it is not even clear what is the
> most appropriate formal way to phrase this question! In practice, however, TD methods
> have usually been found to converge faster than constant-↵MC methods on stochastic
> tasks, as illustrated in Example 6.2.
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b02 · lines 907–910 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> Example 6.2
> Random Walk
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b03 · lines 914–917 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> In this example we empirically compare the prediction abilities of TD(0) and
> constant-↵MC when applied to the following Markov reward process:
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b04 · lines 921–928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 1
> 0
> 0
> 0
> 0
> 0
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b05 · lines 932–938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> A
> B
> C
> D
> E
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b06 · lines 942–944 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> start
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b07 · lines 948–951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> A Markov reward process, or MRP, is a Markov decision process without actions.
> We will often use MRPs when focusing on the prediction problem, in which there is
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b08 · lines 955–965 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> no need to distinguish the dynamics due to the environment from those due to the
> agent. In this MRP, all episodes start in the center state, C, then proceed either left
> or right by one state on each step, with equal probability. Episodes terminate either
> on the extreme left or the extreme right. When an episode terminates on the right,
> a reward of +1 occurs; all other rewards are zero. For example, a typical episode
> might consist of the following state-and-reward sequence: C, 0, B, 0, C, 0, D, 0, E, 1.
> Because this task is undiscounted, the true value of each state is the probability of
> terminating on the right if starting from that state. Thus, the true value of the
> center state is v⇡(C) = 0.5. The true values of all the states, A through E, are
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b09 · lines 969–976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 1
> 6, 2
> 6, 3
> 6, 4
> 6, and 5
> 6.
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b10 · lines 980–982 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.25
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b11 · lines 986–988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.8
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b12 · lines 992–994 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> Estimated
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b13 · lines 998–1000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 100
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b14 · lines 1004–1006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> value
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b15 · lines 1010–1013 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> Empirical RMS error, 
> averaged over states
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b16 · lines 1017–1020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> _
> 
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b17 · lines 1024–1026 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.2
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b18 · lines 1030–1032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 10
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b19 · lines 1036–1038 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.6
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b20 · lines 1042–1044 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> MC
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b21 · lines 1048–1050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b22 · lines 1054–1056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.15
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b23 · lines 1060–1062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 1
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b24 · lines 1066–1069 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> _
> 
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b25 · lines 1073–1075 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.4
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b26 · lines 1079–1082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> _
> 
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b27 · lines 1086–1088 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.1
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b28 · lines 1092–1095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> _
> 
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b29 · lines 1099–1102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> _
> 
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b30 · lines 1106–1109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> True 
> values
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b31 · lines 1113–1115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.2
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b32 · lines 1119–1121 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0.05
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b33 · lines 1125–1128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> _
> 
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b34 · lines 1132–1134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> TD
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b35 · lines 1138–1141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> _
> 
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b36 · lines 1145–1147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b37 · lines 1151–1153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b38 · lines 1157–1163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> A
> B
> C
> D
> E
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b39 · lines 1167–1169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> State
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b40 · lines 1173–1180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> 0
> 25
> 50
> 75
> 100
> Walks / Episodes
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · b41 · lines 1184–1195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> ````text
> The left graph above shows the values learned after various numbers of episodes on
> a single run of TD(0). The estimates after 100 episodes are about as close as they
> ever come to the true values—with a constant step-size parameter (↵= 0.1 in this
> example), the values ﬂuctuate indeﬁnitely in response to the outcomes of the most
> recent episodes. The right graph shows learning curves for the two methods for
> various values of ↵. The performance measure shown is the root mean square (RMS)
> error between the value function learned and the true value function, averaged over
> the ﬁve states, then averaged over 100 runs. In all cases the approximate value
> function was initialized to the intermediate value V (s) = 0.5, for all s. The TD
> method was consistently better than the MC method on this task.
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 147 · book page 125 · visual evidence · lines 1199–1199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=147|PDF page 147]]

> Page inventory records 0 embedded image placements and 67 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=147|View original page]]

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b02 · lines 1210–1212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> Exercise 6.3 From the results shown in the left graph of the random walk example it
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b03 · lines 1216–1221 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> appears that the ﬁrst episode results in a change in only V (A). What does this tell you
> about what happened on the ﬁrst episode? Why was only the estimate for this one state
> changed? By exactly how much was it changed?
> ⇤
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b04 · lines 1225–1227 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> Exercise 6.4 The speciﬁc results shown in the right graph of the random walk example
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b05 · lines 1231–1237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> are dependent on the value of the step-size parameter, ↵. Do you think the conclusions
> about which algorithm is better would be a↵ected if a wider range of ↵values were used?
> Is there a di↵erent, ﬁxed value of ↵at which either algorithm would have performed
> signiﬁcantly better than shown? Why or why not?
> ⇤
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b06 · lines 1241–1247 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> ⇤Exercise 6.5 In the right graph of the random walk example, the RMS error of the
> TD method seems to go down and then up again, particularly at high ↵’s. What could
> have caused this? Do you think this always occurs, or might it be a function of how the
> approximate value function was initialized?
> ⇤
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b07 · lines 1251–1253 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> Exercise 6.6 In Example 6.2 we stated that the true values for the random walk example
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b08 · lines 1257–1259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> are 1
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b09 · lines 1263–1271 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> 6, 2
> 6, 3
> 6, 4
> 6, and 5
> 6, for states A through E. Describe at least two di↵erent ways that
> these could have been computed. Which would you guess we actually used? Why?
> ⇤
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b11 · lines 1282–1292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> Suppose there is available only a ﬁnite amount of experience, say 10 episodes or 100
> time steps. In this case, a common approach with incremental learning methods is to
> present the experience repeatedly until the method converges upon an answer. Given an
> approximate value function, V , the increments speciﬁed by (6.1) or (6.2) are computed
> for every time step t at which a nonterminal state is visited, but the value function is
> changed only once, by the sum of all the increments. Then all the available experience is
> processed again with the new value function to produce a new overall increment, and so
> on, until the value function converges. We call this batch updating because updates are
> made only after processing each complete batch of training data.
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b12 · lines 1296–1305 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> Under batch updating, TD(0) converges deterministically to a single answer independent
> of the step-size parameter, ↵, as long as ↵is chosen to be suﬃciently small. The constant-
> ↵MC method also converges deterministically under the same conditions, but to a
> di↵erent answer. Understanding these two answers will help us understand the di↵erence
> between the two methods. Under normal updating the methods do not move all the way
> to their respective batch answers, but in some sense they take steps in these directions.
> Before trying to understand the two answers in general, for all possible tasks, we ﬁrst
> look at a few examples.
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b13 · lines 1309–1313 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> Example 6.3: Random walk under batch updating Batch-updating versions of
> TD(0) and constant-↵MC were applied as follows to the random walk prediction example
> (Example 6.2). After each new episode, all episodes seen so far were treated as a batch.
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · b14 · lines 1317–1322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> ````text
> They were repeatedly presented to the algorithm, either TD(0) or constant-↵MC, with
> ↵suﬃciently small that the value function converged. The resulting value function was
> then compared with v⇡, and the average root mean square error across the ﬁve states
> (and across 100 independent repetitions of the whole experiment) was plotted to obtain
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 148 · book page 126 · visual evidence · lines 1326–1326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=148|PDF page 148]]

> Page inventory records 0 embedded image placements and 6 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=148|View original page]]

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b02 · lines 1337–1340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> the learning curves shown in Figure 6.2. Note that the batch TD method was consistently
> better than the batch Monte Carlo method.
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b03 · lines 1344–1346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> .25
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b04 · lines 1350–1352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> BATCH TRAINING
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b05 · lines 1356–1358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> .2
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b06 · lines 1362–1364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> .15
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b07 · lines 1368–1370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> RMS error,
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b08 · lines 1374–1376 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> .1
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b09 · lines 1380–1383 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> averaged
> over states
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b10 · lines 1387–1389 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> MC
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b11 · lines 1393–1395 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> TD
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b12 · lines 1399–1401 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> .05
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b13 · lines 1405–1407 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> .0
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b14 · lines 1411–1417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> 0
> 25
> 50
> 75
> 100
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b15 · lines 1421–1423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> Walks / Episodes
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b16 · lines 1427–1430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> Figure 6.2: Performance of TD(0) and constant-↵
> MC under batch training on the random walk task.
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b17 · lines 1434–1453 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> Under batch training, constant-↵
> MC converges to values, V (s), that
> are sample averages of the actual re-
> turns experienced after visiting each
> state s. These are optimal estimates
> in the sense that they minimize the
> mean square error from the actual
> returns in the training set. In this
> sense it is surprising that the batch
> TD method was able to perform
> better according to the root mean
> square error measure shown in the
> ﬁgure to the right. How is it that
> batch TD was able to perform better
> than this optimal method? The an-
> swer is that the Monte Carlo method
> is optimal only in a limited way, and
> that TD is optimal in a way that is more relevant to predicting returns.
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b18 · lines 1457–1462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> Example 6.4: You are the Predictor
> Place yourself now in the role of the predictor
> of returns for an unknown Markov reward process. Suppose you observe the following
> eight episodes:
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b19 · lines 1466–1475 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> A, 0, B, 0
> B, 1
> B, 1
> B, 1
> B, 1
> B, 1
> B, 1
> B, 0
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b20 · lines 1479–1485 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> This means that the ﬁrst episode started in state A, transitioned to B with a reward of
> 0, and then terminated from B with a reward of 0. The other seven episodes were even
> shorter, starting from B and terminating immediately. Given this batch of data, what
> would you say are the optimal predictions, the best values for the estimates V (A) and
> V (B)? Everyone would probably agree that the optimal value for V (B) is 3
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b21 · lines 1489–1493 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> 4, because six
> out of the eight times in state B the process terminated immediately with a return of 1,
> and the other two times in B the process terminated immediately with a return of 0.
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b22 · lines 1497–1499 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> But what is the optimal value for the estimate V (A) given this data? Here there are
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b23 · lines 1503–1505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> r = 1
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b24 · lines 1509–1511 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> 75%
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b25 · lines 1515–1520 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> two reasonable answers. One is to observe that 100% of the
> times the process was in state A it traversed immediately to
> B (with a reward of 0); and because we have already decided
> that B has value 3
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b26 · lines 1524–1526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> r = 0
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b27 · lines 1530–1533 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> A
> B
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b28 · lines 1537–1539 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> 100%
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b29 · lines 1543–1545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> r = 0
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b30 · lines 1549–1551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> 25%
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b31 · lines 1555–1562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> 4, therefore A must have value 3
> 4 as well.
> One way of viewing this answer is that it is based on ﬁrst
> modeling the Markov process, in this case as shown to the
> right, and then computing the correct estimates given the
> model, which indeed in this case gives V (A) = 3
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · b32 · lines 1566–1569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> ````text
> 4. This is
> also the answer that batch TD(0) gives.
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 149 · book page 127 · visual evidence · lines 1573–1573 · [[AI Engineer - Attachments/RLbook2020.pdf#page=149|PDF page 149]]

> Page inventory records 0 embedded image placements and 22 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=149|View original page]]

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 150 · book page 128 · b02 · lines 1584–1592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=150|PDF page 150]]

> ````text
> The other reasonable answer is simply to observe that we have seen A once and the
> return that followed it was 0; we therefore estimate V (A) as 0. This is the answer that
> batch Monte Carlo methods give. Notice that it is also the answer that gives minimum
> squared error on the training data. In fact, it gives zero error on the data. But still we
> expect the ﬁrst answer to be better. If the process is Markov, we expect that the ﬁrst
> answer will produce lower error on future data, even though the Monte Carlo answer is
> better on the existing data.
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 150 · book page 128 · b03 · lines 1596–1612 · [[AI Engineer - Attachments/RLbook2020.pdf#page=150|PDF page 150]]

> ````text
> Example 6.4 illustrates a general di↵erence between the estimates found by batch
> TD(0) and batch Monte Carlo methods. Batch Monte Carlo methods always ﬁnd the
> estimates that minimize mean square error on the training set, whereas batch TD(0)
> always ﬁnds the estimates that would be exactly correct for the maximum-likelihood
> model of the Markov process. In general, the maximum-likelihood estimate of a parameter
> is the parameter value whose probability of generating the data is greatest. In this case,
> the maximum-likelihood estimate is the model of the Markov process formed in the
> obvious way from the observed episodes: the estimated transition probability from i to j
> is the fraction of observed transitions from i that went to j, and the associated expected
> reward is the average of the rewards observed on those transitions. Given this model,
> we can compute the estimate of the value function that would be exactly correct if the
> model were exactly correct. This is called the certainty-equivalence estimate because it
> is equivalent to assuming that the estimate of the underlying process was known with
> certainty rather than being approximated. In general, batch TD(0) converges to the
> certainty-equivalence estimate.
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 150 · book page 128 · b04 · lines 1616–1623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=150|PDF page 150]]

> ````text
> This helps explain why TD methods converge more quickly than Monte Carlo methods.
> In batch form, TD(0) is faster than Monte Carlo methods because it computes the
> true certainty-equivalence estimate. This explains the advantage of TD(0) shown in the
> batch results on the random walk task (Figure 6.2). The relationship to the certainty-
> equivalence estimate may also explain in part the speed advantage of nonbatch TD(0)
> (e.g., Example 6.2, page 125, right graph). Although the nonbatch methods do not achieve
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 150 · book page 128 · b05 · lines 1627–1633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=150|PDF page 150]]

> ````text
> either the certainty-equivalence or the minimum squared error estimates, they can be
> understood as moving roughly in these directions. Nonbatch TD(0) may be faster than
> constant-↵MC because it is moving toward a better estimate, even though it is not
> getting all the way there. At the current time nothing more deﬁnite can be said about
> the relative eﬃciency of online TD and Monte Carlo methods.
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 150 · book page 128 · b06 · lines 1637–1647 · [[AI Engineer - Attachments/RLbook2020.pdf#page=150|PDF page 150]]

> ````text
> Finally, it is worth noting that although the certainty-equivalence estimate is in some
> sense an optimal solution, it is almost never feasible to compute it directly. If n = |S| is
> the number of states, then just forming the maximum-likelihood estimate of the process
> may require on the order of n2 memory, and computing the corresponding value function
> requires on the order of n3 computational steps if done conventionally. In these terms it
> is indeed striking that TD methods can approximate the same solution using memory
> no more than order n and repeated computations over the training set. On tasks with
> large state spaces, TD methods may be the only feasible way of approximating the
> certainty-equivalence solution.
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 150 · book page 128 · b07 · lines 1651–1656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=150|PDF page 150]]

> ````text
> ⇤Exercise 6.7 Design an o↵-policy version of the TD(0) update that can be used with
> arbitrary target policy ⇡and covering behavior policy b, using at each step t the importance
> sampling ratio ⇢t:t (5.3).
> ⇤
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b02 · lines 1671–1674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> 6.4
> Sarsa: On-policy TD Control
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b04 · lines 1684–1689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> follow the pattern of generalized policy iteration (GPI), only this time using TD methods
> for the evaluation or prediction part. As with Monte Carlo methods, we face the need to
> trade o↵exploration and exploitation, and again approaches fall into two main classes:
> on-policy and o↵-policy. In this section we present an on-policy TD control method.
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b05 · lines 1693–1699 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> The ﬁrst step is to learn an action-value function rather than a state-value function.
> In particular, for an on-policy method we must estimate q⇡(s, a) for the current behavior
> policy ⇡and for all states s and actions a. This can be done using essentially the same TD
> method described above for learning v⇡. Recall that an episode consists of an alternating
> sequence of states and state–action pairs:
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b06 · lines 1703–1710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> Rt+3
> St+2
> At+3
> St+3
> . . .
> . . .
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b07 · lines 1714–1718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> Rt+1
> St
> At+1
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b08 · lines 1722–1724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> At
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b09 · lines 1728–1732 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> Rt+2
> St+1
> At+2
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b10 · lines 1736–1742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> In the previous section we considered transitions from state to state and learned the
> values of states. Now we consider transitions from state–action pair to state–action pair,
> and learn the values of state–action pairs. Formally these cases are identical: they are
> both Markov chains with a reward process. The theorems assuring the convergence of
> state values under TD(0) also apply to the corresponding algorithm for action values:
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b11 · lines 1746–1749 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> .
> (6.7)
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b12 · lines 1753–1755 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> Q(St, At) Q(St, At) + ↵
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b13 · lines 1759–1761 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> Rt+1 + γQ(St+1, At+1) −Q(St, At)
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b14 · lines 1765–1767 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> h
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b15 · lines 1771–1773 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> i
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b16 · lines 1777–1779 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> Sarsa
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b17 · lines 1783–1790 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> This update is done after every transition from a nonterminal state St. If
> St+1 is terminal, then Q(St+1, At+1) is deﬁned as zero. This rule uses every
> element of the quintuple of events, (St, At, Rt+1, St+1, At+1), that make up a
> transition from one state–action pair to the next. This quintuple gives rise to
> the name Sarsa for the algorithm. The backup diagram for Sarsa is as shown
> to the right.
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b18 · lines 1794–1799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> It is straightforward to design an on-policy control algorithm based on the Sarsa
> prediction method. As in all on-policy methods, we continually estimate q⇡for the
> behavior policy ⇡, and at the same time change ⇡toward greediness with respect to q⇡.
> The general form of the Sarsa control algorithm is given in the box on the next page.
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b19 · lines 1803–1810 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> The convergence properties of the Sarsa algorithm depend on the nature of the policy’s
> dependence on Q. For example, one could use "-greedy or "-soft policies. Sarsa converges
> with probability 1 to an optimal policy and action-value function, under the usual
> conditions on the step sizes (2.7), as long as all state–action pairs are visited an inﬁnite
> number of times and the policy converges in the limit to the greedy policy (which can be
> arranged, for example, with "-greedy policies by setting " = 1/t).
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b20 · lines 1814–1816 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> Exercise 6.8 Show that an action-value version of (6.6) holds for the action-value form
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · b21 · lines 1820–1824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> ````text
> of the TD error δt = Rt+1 + γQ(St+1, At+1) −Q(St, At), again assuming that the values
> don’t change from step to step.
> ⇤
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 151 · book page 129 · visual evidence · lines 1828–1828 · [[AI Engineer - Attachments/RLbook2020.pdf#page=151|PDF page 151]]

> Page inventory records 0 embedded image placements and 32 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=151|View original page]]

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b02 · lines 1839–1841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Sarsa (on-policy TD control) for estimating Q ⇡q⇤
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b03 · lines 1845–1848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Algorithm parameters: step size ↵2 (0, 1], small " > 0
> Initialize Q(s, a), for all s 2 S+, a 2 A(s), arbitrarily except that Q(terminal, ·) = 0
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b04 · lines 1852–1854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Loop for each episode:
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b05 · lines 1858–1862 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Initialize S
> Choose A from S using policy derived from Q (e.g., "-greedy)
> Loop for each step of episode:
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b06 · lines 1866–1868 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Take action A, observe R, S0
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b07 · lines 1872–1875 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Choose A0 from S0 using policy derived from Q (e.g., "-greedy)
> Q(S, A) Q(S, A) + ↵
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b08 · lines 1879–1881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> R + γQ(S0, A0) −Q(S, A)
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b09 · lines 1885–1887 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> ⇥
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b10 · lines 1891–1893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> ⇤
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b11 · lines 1897–1900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> S S0; A A0;
> until S is terminal
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b12 · lines 1904–1910 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Example 6.5: Windy Gridworld Shown inset below is a standard gridworld, with
> start and goal states, but with one di↵erence: there is a crosswind running upward
> through the middle of the grid. The actions are the standard four—up, down, right,
> and left—but in the middle region the resultant next states are shifted upward by a
> “wind,” the strength of which varies from column to column. The strength of the wind
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b13 · lines 1914–1916 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> 170
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b14 · lines 1920–1922 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> 150
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b15 · lines 1926–1929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> S
> G
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b16 · lines 1933–1935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Actions
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b17 · lines 1939–1941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> 100
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b18 · lines 1945–1956 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> 0
> 0
> 0
> 0
> 1
> 1
> 1
> 1
> 2
> 2
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b19 · lines 1960–1962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Episodes
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b20 · lines 1966–1975 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> is given below each column, in num-
> ber of cells shifted upward. For ex-
> ample, if you are one cell to the
> right of the goal, then the action
> left takes you to the cell just above
> the goal. This is an undiscounted
> episodic task, with constant rewards
> of −1 until the goal state is reached.
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b21 · lines 1979–1981 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> 50
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b22 · lines 1985–1987 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> 0
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b23 · lines 1991–2001 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> 0
> 1000
> 2000
> 3000
> 4000
> 5000
> 6000
> 7000
> 8000
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b24 · lines 2005–2007 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> Time steps
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · b25 · lines 2011–2027 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> ````text
> The graph to the right shows the
> results of applying "-greedy Sarsa to
> this task, with " = 0.1, ↵= 0.5,
> and the initial values Q(s, a) = 0
> for all s, a. The increasing slope of
> the graph shows that the goal was
> reached more quickly over time. By
> 8000 time steps, the greedy policy was long since optimal (a trajectory from it is shown
> inset); continued "-greedy exploration kept the average episode length at about 17 steps,
> two more than the minimum of 15. Note that Monte Carlo methods cannot easily be
> used here because termination is not guaranteed for all policies. If a policy was ever
> found that caused the agent to stay in the same state, then the next episode would
> never end. Online learning methods such as Sarsa do not have this problem because they
> quickly learn during the episode that such policies are poor, and switch to something
> else.
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 152 · book page 130 · visual evidence · lines 2031–2031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=152|PDF page 152]]

> Page inventory records 0 embedded image placements and 31 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=152|View original page]]

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b02 · lines 2042–2049 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Exercise 6.9: Windy Gridworld with King’s Moves (programming)
> Re-solve the windy
> gridworld assuming eight possible actions, including the diagonal moves, rather than four.
> How much better can you do with the extra actions? Can you do even better by including
> a ninth action that causes no movement at all other than that caused by the wind?
> ⇤
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b03 · lines 2053–2055 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Exercise 6.10: Stochastic Wind (programming) Re-solve the windy gridworld task with
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b04 · lines 2059–2068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> King’s moves, assuming that the e↵ect of the wind, if there is any, is stochastic, sometimes
> varying by 1 from the mean values given for each column. That is, a third of the time
> you move exactly according to these values, as in the previous exercise, but also a third
> of the time you move one cell above that, and another third of the time you move one
> cell below that. For example, if you are one cell to the right of the goal and you move
> left, then one-third of the time you move one cell above the goal, one-third of the time
> you move two cells above the goal, and one-third of the time you move to the goal.
> ⇤
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b05 · lines 2072–2075 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> 6.5
> Q-learning: O↵-policy TD Control
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b06 · lines 2079–2082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> One of the early breakthroughs in reinforcement learning was the development of an
> o↵-policy TD control algorithm known as Q-learning (Watkins, 1989), deﬁned by
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b07 · lines 2086–2089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> .
> (6.8)
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b08 · lines 2093–2095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Rt+1 + γ max
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b09 · lines 2099–2101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Q(St, At) Q(St, At) + ↵
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b10 · lines 2105–2108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> a
> Q(St+1, a) −Q(St, At)
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b11 · lines 2112–2114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> h
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b12 · lines 2118–2120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> i
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b13 · lines 2124–2136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> In this case, the learned action-value function, Q, directly approximates q⇤, the optimal
> action-value function, independent of the policy being followed.
> This dramatically
> simpliﬁes the analysis of the algorithm and enabled early convergence proofs. The policy
> still has an e↵ect in that it determines which state–action pairs are visited and updated.
> However, all that is required for correct convergence is that all pairs continue to be
> updated. As we observed in Chapter 5, this is a minimal requirement in the sense that
> any method guaranteed to ﬁnd optimal behavior in the general case must require it.
> Under this assumption and a variant of the usual stochastic approximation conditions on
> the sequence of step-size parameters, Q has been shown to converge with probability 1 to
> q⇤. The Q-learning algorithm is shown below in procedural form.
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b14 · lines 2140–2142 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Q-learning (o↵-policy TD control) for estimating ⇡⇡⇡⇤
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b15 · lines 2146–2149 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Algorithm parameters: step size ↵2 (0, 1], small " > 0
> Initialize Q(s, a), for all s 2 S+, a 2 A(s), arbitrarily except that Q(terminal, ·) = 0
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b16 · lines 2153–2155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Loop for each episode:
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b17 · lines 2159–2162 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Initialize S
> Loop for each step of episode:
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b18 · lines 2166–2169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Choose A from S using policy derived from Q (e.g., "-greedy)
> Take action A, observe R, S0
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b19 · lines 2173–2175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> Q(S, A) Q(S, A) + ↵
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b20 · lines 2179–2181 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> R + γ maxa Q(S0, a) −Q(S, A)
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b21 · lines 2185–2187 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> ⇥
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b22 · lines 2191–2193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> ⇤
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b23 · lines 2197–2199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> S S0
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · b24 · lines 2203–2205 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> ````text
> until S is terminal
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 153 · book page 131 · visual evidence · lines 2209–2209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=153|PDF page 153]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=153|View original page]]

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b02 · lines 2220–2228 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> What is the backup diagram for Q-learning? The rule (6.8) updates a state–action
> pair, so the top node, the root of the update, must be a small, ﬁlled action node. The
> update is also from action nodes, maximizing over all those actions possible in the next
> state. Thus the bottom nodes of the backup diagram should be all these action nodes.
> Finally, remember that we indicate taking the maximum of these “next action” nodes
> with an arc across them (Figure 3.4-right). Can you guess now what the diagram is? If
> so, please do make a guess before turning to the answer in Figure 6.4 on page 134.
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b03 · lines 2232–2236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Example 6.6: Cli↵Walking
> This gridworld example compares Sarsa and Q-learning,
> highlighting the di↵erence between on-policy (Sarsa) and o↵-policy (Q-learning) methods.
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b04 · lines 2240–2242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> R = -1
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b05 · lines 2246–2248 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Safer path
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b06 · lines 2252–2255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
>  
> R
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b07 · lines 2259–2261 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Optimal path
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b08 · lines 2265–2267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> T h e C l i f f
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b09 · lines 2271–2274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> S
> G
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b10 · lines 2278–2280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> R = -100
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b11 · lines 2284–2286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
>   
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b12 · lines 2290–2303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Consider the gridworld shown to the
> right.
> This is a standard undis-
> counted, episodic task, with start
> and goal states, and the usual ac-
> tions causing movement up, down,
> right, and left. Reward is −1 on all
> transitions except those into the re-
> gion marked “The Cli↵.” Stepping
> into this region incurs a reward of
> −100 and sends the agent instantly
> back to the start.
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b13 · lines 2307–2309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Sarsa
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b14 · lines 2313–2315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> -25
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b15 · lines 2319–2321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> -50
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b16 · lines 2325–2329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Q-learning
> Sum of 
> rewards
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b17 · lines 2333–2336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> during
> episode
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b18 · lines 2340–2342 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> -75
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b19 · lines 2346–2348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> -100
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b20 · lines 2352–2359 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> 0
> 100
> 200
> 300
> 400
> 500
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b21 · lines 2363–2365 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Episodes
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b22 · lines 2369–2391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> The graph to the right shows the
> performance of the Sarsa and Q-
> learning methods with "-greedy ac-
> tion selection, " = 0.1.
> After an
> initial transient, Q-learning learns
> values for the optimal policy, that
> which travels right along the edge
> of the cli↵. Unfortunately, this re-
> sults in its occasionally falling o↵
> the cli↵because of the "-greedy ac-
> tion selection. Sarsa, on the other
> hand, takes the action selection into
> account and learns the longer but
> safer path through the upper part
> of the grid. Although Q-learning ac-
> tually learns the values of the opti-
> mal policy, its online performance
> is worse than that of Sarsa, which
> learns the roundabout policy. Of course, if " were gradually reduced, then both methods
> would asymptotically converge to the optimal policy.
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b23 · lines 2395–2398 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Exercise 6.11 Why is Q-learning considered an o↵-policy control method?
> ⇤
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b24 · lines 2402–2404 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> Exercise 6.12 Suppose action selection is greedy. Is Q-learning then exactly the same
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · b25 · lines 2408–2412 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> ````text
> algorithm as Sarsa? Will they make exactly the same action selections and weight
> updates?
> ⇤
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 154 · book page 132 · visual evidence · lines 2416–2416 · [[AI Engineer - Attachments/RLbook2020.pdf#page=154|PDF page 154]]

> Page inventory records 0 embedded image placements and 78 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=154|View original page]]

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b02 · lines 2427–2430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> 6.6
> Expected Sarsa
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b03 · lines 2434–2439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Consider the learning algorithm that is just like Q-learning except that instead of the
> maximum over next state–action pairs it uses the expected value, taking into account
> how likely each action is under the current policy. That is, consider the algorithm with
> the update rule
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b04 · lines 2443–2445 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Q(St, At) Q(St, At) + ↵
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b05 · lines 2449–2451 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Rt+1 + γE⇡[Q(St+1, At+1) | St+1] −Q(St, At)
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b06 · lines 2455–2457 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> h
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b07 · lines 2461–2463 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> i
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b08 · lines 2467–2470 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> ,
> (6.9)
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b09 · lines 2474–2476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> = Q(St, At) + ↵
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b10 · lines 2480–2482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Rt+1 + γ
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b11 · lines 2486–2488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> ⇡(a|St+1)Q(St+1, a) −Q(St, At)
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b12 · lines 2492–2494 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> a
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b13 · lines 2498–2500 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> i
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b14 · lines 2504–2506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> h
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b15 · lines 2510–2512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> X
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b16 · lines 2516–2521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> but that otherwise follows the schema of Q-learning. Given the next state, St+1, this
> algorithm moves deterministically in the same direction as Sarsa moves in expectation,
> and accordingly it is called Expected Sarsa. Its backup diagram is shown on the right in
> Figure 6.4.
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b17 · lines 2525–2532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Expected Sarsa is more complex computationally than Sarsa but, in return, it eliminates
> the variance due to the random selection of At+1. Given the same amount of experience
> we might expect it to perform slightly better than Sarsa, and indeed it generally does.
> Figure 6.3 shows summary results on the cli↵-walking task with Expected Sarsa compared
> to Sarsa and Q-learning. Expected Sarsa retains the signiﬁcant advantage of Sarsa over
> Q-learning on this problem. In addition, Expected Sarsa shows a signiﬁcant improvement
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b18 · lines 2536–2538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
>  
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b19 · lines 2542–2544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> 0
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b20 · lines 2548–2550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> 0
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b21 · lines 2554–2556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> −20
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b22 · lines 2560–2562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Expected Sarsa
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b23 · lines 2566–2568 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Asymptotic Performance
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b24 · lines 2572–2574 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> −40
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b25 · lines 2578–2580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> -40
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b26 · lines 2584–2586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Sum of rewards
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b27 · lines 2590–2592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> −60
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b28 · lines 2596–2599 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Sarsa
> Q-learning
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b29 · lines 2603–2605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> per episode
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b30 · lines 2609–2611 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> −80
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b31 · lines 2615–2617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> -80
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b32 · lines 2621–2623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Q-learning
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b33 · lines 2627–2629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> −100
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b34 · lines 2633–2635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Interim Performance
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b35 · lines 2639–2641 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> −120
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b36 · lines 2645–2647 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> -120
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b37 · lines 2651–2653 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> −140
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b38 · lines 2657–2664 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> n = 100, Sarsa
> n = 100, Q−learning
> n = 100, Expected Sarsa
> n = 1E5, Sarsa
> n = 1E5, Q−learning
> n = 1E5, Expected Sarsa
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b39 · lines 2668–2670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
>  
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b40 · lines 2674–2686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> 0.1
> 0.2
> 0.3
> 0.4
> 0.5
> 0.6
> 0.7
> 0.8
> 0.9
> 1
> −160
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b41 · lines 2690–2701 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> 1
> 0.1
> 0.2
> 0.4
> 0.6
> 0.8
> 0.3
> 0.5
> 0.7
> 0.9
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b42 · lines 2705–2707 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> ↵
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · b43 · lines 2711–2718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> ````text
> Figure 6.3: Interim and asymptotic performance of TD control methods on the cli↵-walking
> task as a function of ↵. All algorithms used an "-greedy policy with " = 0.1. Asymptotic
> performance is an average over 100,000 episodes whereas interim performance is an average
> over the ﬁrst 100 episodes. These data are averages of over 50,000 and 10 runs for the interim
> and asymptotic cases respectively. The solid circles mark the best interim performance of each
> method. Adapted from van Seijen et al. (2009).
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 155 · book page 133 · visual evidence · lines 2722–2722 · [[AI Engineer - Attachments/RLbook2020.pdf#page=155|PDF page 155]]

> Page inventory records 0 embedded image placements and 336 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=155|View original page]]

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · b02 · lines 2733–2736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> ````text
> Q-learning
> Expected Sarsa
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · b03 · lines 2740–2742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> ````text
> Figure 6.4: The backup diagrams for Q-learning and Expected Sarsa.
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · b04 · lines 2746–2753 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> ````text
> over Sarsa over a wide range of values for the step-size parameter ↵. In cli↵walking
> the state transitions are all deterministic and all randomness comes from the policy. In
> such cases, Expected Sarsa can safely set ↵= 1 without su↵ering any degradation of
> asymptotic performance, whereas Sarsa can only perform well in the long run at a small
> value of ↵, at which short-term performance is poor. In this and other examples there is
> a consistent empirical advantage of Expected Sarsa over Sarsa.
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · b05 · lines 2757–2765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> ````text
> In these cli↵walking results Expected Sarsa was used on-policy, but in general it
> might use a policy di↵erent from the target policy ⇡to generate behavior, in which case
> it becomes an o↵-policy algorithm. For example, suppose ⇡is the greedy policy while
> behavior is more exploratory; then Expected Sarsa is exactly Q-learning. In this sense
> Expected Sarsa subsumes and generalizes Q-learning while reliably improving over Sarsa.
> Except for the small additional computational cost, Expected Sarsa may completely
> dominate both of the other more-well-known TD control algorithms.
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · b06 · lines 2769–2772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> ````text
> 6.7
> Maximization Bias and Double Learning
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · b07 · lines 2776–2787 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> ````text
> All the control algorithms that we have discussed so far involve maximization in the
> construction of their target policies. For example, in Q-learning the target policy is
> the greedy policy given the current action values, which is deﬁned with a max, and in
> Sarsa the policy is often "-greedy, which also involves a maximization operation. In these
> algorithms, a maximum over estimated values is used implicitly as an estimate of the
> maximum value, which can lead to a signiﬁcant positive bias. To see why, consider a
> single state s where there are many actions a whose true values, q(s, a), are all zero but
> whose estimated values, Q(s, a), are uncertain and thus distributed some above and some
> below zero. The maximum of the true values is zero, but the maximum of the estimates
> is positive, a positive bias. We call this maximization bias.
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · b08 · lines 2791–2803 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> ````text
> Example 6.7:
> Maximization Bias Example
> The small MDP shown inset in
> Figure 6.5 provides a simple example of how maximization bias can harm the performance
> of TD control algorithms. The MDP has two non-terminal states A and B. Episodes
> always start in A with a choice between two actions, left and right. The right action
> transitions immediately to the terminal state with a reward and return of zero. The
> left action transitions to B, also with a reward of zero, from which there are many
> possible actions all of which cause immediate termination with a reward drawn from a
> normal distribution with mean −0.1 and variance 1.0. Thus, the expected return for
> any trajectory starting with left is −0.1, and thus taking left in state A is always a
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 156 · book page 134 · visual evidence · lines 2807–2807 · [[AI Engineer - Attachments/RLbook2020.pdf#page=156|PDF page 156]]

> Page inventory records 0 embedded image placements and 48 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=156|View original page]]

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b02 · lines 2818–2820 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 100%
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b03 · lines 2824–2826 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> N(−0.1, 1)
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b04 · lines 2830–2832 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 0
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b05 · lines 2836–2838 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 0
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b06 · lines 2842–2844 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> . . .
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b07 · lines 2848–2853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> B
> A
> right
> left
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b08 · lines 2857–2859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 75%
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b09 · lines 2863–2865 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 50%
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b10 · lines 2869–2872 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> % left
> actions
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b11 · lines 2876–2878 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> Q-learning
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b12 · lines 2882–2884 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> from A
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b13 · lines 2888–2891 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> Double
> Q-learning
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b14 · lines 2895–2897 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 25%
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b15 · lines 2901–2905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 5%
> 0
> optimal
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b16 · lines 2909–2914 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> 100
> 1
> 200
> 300
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b17 · lines 2918–2920 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> Episodes
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b18 · lines 2924–2931 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> Figure 6.5: Comparison of Q-learning and Double Q-learning on a simple episodic MDP (shown
> inset). Q-learning initially learns to take the left action much more often than the right action,
> and always takes it signiﬁcantly more often than the 5% minimum probability enforced by
> "-greedy action selection with " = 0.1. In contrast, Double Q-learning is essentially una↵ected by
> maximization bias. These data are averaged over 10,000 runs. The initial action-value estimates
> were zero. Any ties in "-greedy action selection were broken randomly.
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b19 · lines 2935–2941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> mistake. Nevertheless, our control methods may favor left because of maximization bias
> making B appear to have a positive value. Figure 6.5 shows that Q-learning with "-greedy
> action selection initially learns to strongly favor the left action on this example. Even at
> asymptote, Q-learning takes the left action about 5% more often than is optimal at our
> parameter settings (" = 0.1, ↵= 0.1, and γ = 1).
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b20 · lines 2945–2962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> Are there algorithms that avoid maximization bias? To start, consider a bandit case in
> which we have noisy estimates of the value of each of many actions, obtained as sample
> averages of the rewards received on all the plays with each action. As we discussed above,
> there will be a positive maximization bias if we use the maximum of the estimates as
> an estimate of the maximum of the true values. One way to view the problem is that
> it is due to using the same samples (plays) both to determine the maximizing action
> and to estimate its value. Suppose we divided the plays in two sets and used them to
> learn two independent estimates, call them Q1(a) and Q2(a), each an estimate of the
> true value q(a), for all a 2 A. We could then use one estimate, say Q1, to determine
> the maximizing action A⇤= argmaxa Q1(a), and the other, Q2, to provide the estimate
> of its value, Q2(A⇤) = Q2(argmaxa Q1(a)). This estimate will then be unbiased in the
> sense that E[Q2(A⇤)] = q(A⇤). We can also repeat the process with the role of the two
> estimates reversed to yield a second unbiased estimate Q1(argmaxa Q2(a)). This is the
> idea of double learning. Note that although we learn two estimates, only one estimate is
> updated on each play; double learning doubles the memory requirements, but does not
> increase the amount of computation per step.
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · b21 · lines 2966–2971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> ````text
> The idea of double learning extends naturally to algorithms for full MDPs. For example,
> the double learning algorithm analogous to Q-learning, called Double Q-learning, divides
> the time steps in two, perhaps by ﬂipping a coin on each step. If the coin comes up heads,
> the update is
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 157 · book page 135 · visual evidence · lines 2975–2975 · [[AI Engineer - Attachments/RLbook2020.pdf#page=157|PDF page 157]]

> Page inventory records 3 embedded image placements and 45 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=157|View original page]]

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b02 · lines 2986–2988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> . (6.10)
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b03 · lines 2992–2994 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Rt+1+γQ2
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b04 · lines 2998–3000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> St+1, argmax
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b05 · lines 3004–3006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Q1(St, At) Q1(St, At)+↵
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b06 · lines 3010–3012 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> −Q1(St, At)
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b07 · lines 3016–3019 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> a
> Q1(St+1, a)
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b08 · lines 3023–3025 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> h
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b09 · lines 3029–3031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> i
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b10 · lines 3035–3037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> #
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b11 · lines 3041–3043 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> $
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b12 · lines 3047–3056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> If the coin comes up tails, then the same update is done with Q1 and Q2 switched,
> so that Q2 is updated. The two approximate value functions are treated completely
> symmetrically. The behavior policy can use both action-value estimates. For example, an
> "-greedy policy for Double Q-learning could be based on the average (or sum) of the two
> action-value estimates. A complete algorithm for Double Q-learning is given in the box
> below. This is the algorithm used to produce the results in Figure 6.5. In that example,
> double learning seems to eliminate the harm caused by maximization bias. Of course
> there are also double versions of Sarsa and Expected Sarsa.
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b13 · lines 3060–3062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Double Q-learning, for estimating Q1 ⇡Q2 ⇡q⇤
> ````

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b14 · lines 3066–3069 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Algorithm parameters: step size ↵2 (0, 1], small " > 0
> Initialize Q1(s, a) and Q2(s, a), for all s 2 S+, a 2 A(s), such that Q(terminal, ·) = 0
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b15 · lines 3073–3075 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Loop for each episode:
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b16 · lines 3079–3082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Initialize S
> Loop for each step of episode:
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b17 · lines 3086–3089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Choose A from S using the policy "-greedy in Q1 + Q2
> Take action A, observe R, S0
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b18 · lines 3093–3095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> With 0.5 probabilility:
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b19 · lines 3099–3101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> R + γQ2
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b20 · lines 3105–3107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> S0, argmaxa Q1(S0, a)
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b21 · lines 3111–3113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Q1(S, A) Q1(S, A) + ↵
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b22 · lines 3117–3119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> −Q1(S, A)
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b23 · lines 3123–3125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> else:
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b24 · lines 3129–3131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> ⇣
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b25 · lines 3135–3137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> ⌘
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b26 · lines 3141–3143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> #
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b27 · lines 3147–3149 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> $
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b28 · lines 3153–3155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> R + γQ1
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b29 · lines 3159–3161 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> S0, argmaxa Q2(S0, a)
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b30 · lines 3165–3167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> Q2(S, A) Q2(S, A) + ↵
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b31 · lines 3171–3173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> −Q2(S, A)
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b32 · lines 3177–3179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> ⇣
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b33 · lines 3183–3185 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> ⌘
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b34 · lines 3189–3191 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> #
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b35 · lines 3195–3197 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> $
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b36 · lines 3201–3203 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> S S0
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b37 · lines 3207–3209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> until S is terminal
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b38 · lines 3213–3218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> ⇤Exercise 6.13
> What are the update equations for Double Expected Sarsa with an
> "-greedy target policy?
> ⇤
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b39 · lines 3222–3225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> 6.8
> Games, Afterstates, and Other Special Cases
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · b40 · lines 3229–3238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> ````text
> In this book we try to present a uniform approach to a wide class of tasks, but of
> course there are always exceptional tasks that are better treated in a specialized way. For
> example, our general approach involves learning an action-value function, but in Chapter 1
> we presented a TD method for learning to play tic-tac-toe that learned something much
> more like a state-value function. If we look closely at that example, it becomes apparent
> that the function learned there is neither an action-value function nor a state-value
> function in the usual sense. A conventional state-value function evaluates states in which
> the agent has the option of selecting an action, but the state-value function used in
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 158 · book page 136 · visual evidence · lines 3242–3242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=158|PDF page 158]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=158|View original page]]

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b02 · lines 3253–3256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> tic-tac-toe evaluates board positions after the agent has made its move. Let us call these
> afterstates, and value functions over these, afterstate value functions. Afterstates are
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b03 · lines 3260–3267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> useful when we have knowledge of an initial part of the environment’s dynamics but not
> necessarily of the full dynamics. For example, in games we typically know the immediate
> e↵ects of our moves. We know for each possible chess move what the resulting position
> will be, but not how our opponent will reply. Afterstate value functions are a natural
> way to take advantage of this kind of knowledge and thereby produce a more eﬃcient
> learning method.
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b04 · lines 3271–3277 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> The reason it is more eﬃcient to design algorithms in terms of afterstates is ap-
> parent from the tic-tac-toe example. A conventional action-value function would map
> from positions and moves to an estimate of the value.
> But many position—move
> pairs produce the same resulting position, as in the example below: In such cases the
> ````

### Evidence r434

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b05 · lines 3281–3283 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> X
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b06 · lines 3287–3289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> X
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b07 · lines 3293–3300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> O
> +
> X
> O
> +
> X
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b08 · lines 3304–3306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> X
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b09 · lines 3310–3323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> position–move pairs are di↵er-
> ent but produce the same “af-
> terposition,” and thus must have
> the same value. A conventional
> action-value function would have
> to separately assess both pairs,
> whereas an afterstate value func-
> tion would immediately assess
> both equally. Any learning about
> the position–move pair on the left
> would immediately transfer to the
> pair on the right.
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b10 · lines 3327–3329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> O X
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b11 · lines 3333–3340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> Afterstates arise in many tasks,
> not just games. For example, in
> queuing tasks there are actions
> such as assigning customers to servers, rejecting customers, or discarding information. In
> such cases the actions are in fact deﬁned in terms of their immediate e↵ects, which are
> completely known.
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b12 · lines 3344–3351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> It is impossible to describe all the possible kinds of specialized problems and corre-
> sponding specialized learning algorithms. However, the principles developed in this book
> should apply widely. For example, afterstate methods are still aptly described in terms
> of generalized policy iteration, with a policy and (afterstate) value function interacting in
> essentially the same way. In many cases one will still face the choice between on-policy
> and o↵-policy methods for managing the need for persistent exploration.
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · b13 · lines 3355–3361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> ````text
> Exercise 6.14
> Describe how the task of Jack’s Car Rental (Example 4.2) could be
> reformulated in terms of afterstates. Why, in terms of this speciﬁc task, would such a
> reformulation be likely to speed convergence?
> ⇤
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 159 · book page 137 · visual evidence · lines 3365–3365 · [[AI Engineer - Attachments/RLbook2020.pdf#page=159|PDF page 159]]

> Page inventory records 0 embedded image placements and 10 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=159|View original page]]

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 160 · book page 138 · b02 · lines 3376–3379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=160|PDF page 160]]

> ````text
> 6.9
> Summary
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 160 · book page 138 · b03 · lines 3383–3392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=160|PDF page 160]]

> ````text
> In this chapter we introduced a new kind of learning method, temporal-di↵erence (TD)
> learning, and showed how it can be applied to the reinforcement learning problem. As
> usual, we divided the overall problem into a prediction problem and a control problem.
> TD methods are alternatives to Monte Carlo methods for solving the prediction problem.
> In both cases, the extension to the control problem is via the idea of generalized policy
> iteration (GPI) that we abstracted from dynamic programming. This is the idea that
> approximate policy and value functions should interact in such a way that they both
> move toward their optimal values.
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 160 · book page 138 · b04 · lines 3396–3407 · [[AI Engineer - Attachments/RLbook2020.pdf#page=160|PDF page 160]]

> ````text
> One of the two processes making up GPI drives the value function to accurately predict
> returns for the current policy; this is the prediction problem. The other process drives
> the policy to improve locally (e.g., to be "-greedy) with respect to the current value
> function. When the ﬁrst process is based on experience, a complication arises concerning
> maintaining suﬃcient exploration. We can classify TD control methods according to
> whether they deal with this complication by using an on-policy or o↵-policy approach.
> Sarsa is an on-policy method, and Q-learning is an o↵-policy method. Expected Sarsa
> is also an o↵-policy method as we present it here. There is a third way in which TD
> methods can be extended to control which we did not include in this chapter, called
> actor–critic methods. These methods are covered in full in Chapter 13.
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 160 · book page 138 · b05 · lines 3411–3426 · [[AI Engineer - Attachments/RLbook2020.pdf#page=160|PDF page 160]]

> ````text
> The methods presented in this chapter are today the most widely used reinforcement
> learning methods. This is probably due to their great simplicity: they can be applied
> online, with a minimal amount of computation, to experience generated from interaction
> with an environment; they can be expressed nearly completely by single equations that
> can be implemented with small computer programs. In the next few chapters we extend
> these algorithms, making them slightly more complicated and signiﬁcantly more powerful.
> All the new algorithms will retain the essence of those introduced here: they will be able
> to process experience online, with relatively little computation, and they will be driven
> by TD errors. The special cases of TD methods introduced in the present chapter should
> rightly be called one-step, tabular, model-free TD methods. In the next two chapters we
> extend them to n-step forms (a link to Monte Carlo methods) and forms that include
> a model of the environment (a link to planning and dynamic programming). Then, in
> the second part of the book we extend them to various forms of function approximation
> rather than tables (a link to deep learning and artiﬁcial neural networks).
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 160 · book page 138 · b06 · lines 3430–3440 · [[AI Engineer - Attachments/RLbook2020.pdf#page=160|PDF page 160]]

> ````text
> Finally, in this chapter we have discussed TD methods entirely within the context of
> reinforcement learning problems, but TD methods are actually more general than this.
> They are general methods for learning to make long-term predictions about dynamical
> systems. For example, TD methods may be relevant to predicting ﬁnancial data, life
> spans, election outcomes, weather patterns, animal behavior, demands on power stations,
> or customer purchases. It was only when TD methods were analyzed as pure prediction
> methods, independent of their use in reinforcement learning, that their theoretical
> properties ﬁrst came to be well understood. Even so, these other potential applications
> of TD learning methods have not yet been extensively explored.
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b03 · lines 3461–3465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> As we outlined in Chapter 1, the idea of TD learning has its early roots in animal learning
> psychology and artiﬁcial intelligence, most notably the work of Samuel (1959) and Klopf
> (1972). Samuel’s work is described as a case study in Section 16.2. Also related to TD
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b04 · lines 3469–3475 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> learning are Holland’s (1975, 1976) early ideas about consistency among value predictions.
> These inﬂuenced one of the authors (Barto), who was a graduate student from 1970 to
> 1975 at the University of Michigan, where Holland was teaching. Holland’s ideas led to
> a number of TD-related systems, including the work of Booker (1982) and the bucket
> brigade of Holland (1986), which is related to Sarsa as discussed below.
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b05 · lines 3479–3486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> 6.1–2
> Most of the speciﬁc material from these sections is from Sutton (1988), includ-
> ing the TD(0) algorithm, the random walk example, and the term “temporal-
> di↵erence learning.” The characterization of the relationship to dynamic pro-
> gramming and Monte Carlo methods was inﬂuenced by Watkins (1989), Werbos
> (1987), and others. The use of backup diagrams was new to the ﬁrst edition of
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b06 · lines 3490–3492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> this book.
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b07 · lines 3496–3501 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> Tabular TD(0) was proved to converge in the mean by Sutton (1988) and with
> probability 1 by Dayan (1992), based on the work of Watkins and Dayan (1992).
> These results were extended and strengthened by Jaakkola, Jordan, and Singh
> (1994) and Tsitsiklis (1994) by using extensions of the powerful existing theory
> ````

### Evidence r458

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b08 · lines 3505–3508 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> of stochastic approximation. Other extensions and generalizations are covered in
> later chapters.
> ````

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b09 · lines 3512–3520 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> 6.3
> The optimality of the TD algorithm under batch training was established by
> Sutton (1988). Illuminating this result is Barnard’s (1993) derivation of the TD
> algorithm as a combination of one step of an incremental method for learning a
> model of the Markov chain and one step of a method for computing predictions
> from the model. The term certainty equivalence is from the adaptive control
> literature (e.g., Goodwin and Sin, 1984).
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b10 · lines 3524–3532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> 6.4
> The Sarsa algorithm was introduced by Rummery and Niranjan (1994). They
> explored it in conjunction with artiﬁcial neural networks and called it “Modiﬁed
> Connectionist Q-learning”. The name “Sarsa” was introduced by Sutton (1996).
> The convergence of one-step tabular Sarsa (the form treated in this chapter) has
> been proved by Singh, Jaakkola, Littman, and Szepesv´ari (2000). The “windy
> gridworld” example was suggested by Tom Kalt.
> ````

### Evidence r461

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 161 · book page 139 · b11 · lines 3536–3545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=161|PDF page 161]]

> ````text
> Holland’s (1986) bucket brigade idea evolved into an algorithm closely related to
> Sarsa. The original idea of the bucket brigade involved chains of rules triggering
> each other; it focused on passing credit back from the current rule to the rules
> that triggered it. Over time, the bucket brigade came to be more like TD learning
> in passing credit back to any temporally preceding rule, not just to the ones
> that triggered the current rule. The modern form of the bucket brigade, when
> simpliﬁed in various natural ways, is nearly identical to one-step Sarsa, as detailed
> by Wilson (1994).
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 162 · book page 140 · b02 · lines 3560–3565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=162|PDF page 162]]

> ````text
> 6.5
> Q-learning was introduced by Watkins (1989), whose outline of a convergence
> proof was made rigorous by Watkins and Dayan (1992). More general convergence
> results were proved by Jaakkola, Jordan, and Singh (1994) and Tsitsiklis (1994).
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 162 · book page 140 · b03 · lines 3569–3584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=162|PDF page 162]]

> ````text
> 6.6
> The Expected Sarsa algorithm was introduced by George John (1994), who
> called it “Q-learning” and stressed its advantages over Q-learning as an o↵-policy
> algorithm.
> John’s work was not known to us when we presented Expected
> Sarsa in the ﬁrst edition of this book as an exercise, or to van Seijen, van
> Hasselt, Whiteson, and Weiring (2009) when they established Expected Sarsa’s
> convergence properties and conditions under which it will outperform regular
> Sarsa and Q-learning. Our Figure 6.3 is adapted from their results. Van Seijen
> et al. deﬁned “Expected Sarsa” to be an on-policy method exclusively (as we
> did in the ﬁrst edition), whereas now we use this name for the general algorithm
> in which the target and behavior policies may di↵er. The general o↵-policy
> view of Expected Sarsa was noted by van Hasselt (2011), who called it “General
> Q-learning.”
> ````

### Evidence r466

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 162 · book page 140 · b04 · lines 3588–3593 · [[AI Engineer - Attachments/RLbook2020.pdf#page=162|PDF page 162]]

> ````text
> 6.7
> Maximization bias and double learning were introduced and extensively investi-
> gated by van Hasselt (2010, 2011). The example MDP in Figure 6.5 was adapted
> from that in his Figure 4.1 (van Hasselt, 2011).
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 162 · book page 140 · b05 · lines 3597–3601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=162|PDF page 162]]

> ````text
> 6.8
> The notion of an afterstate is the same as that of a “post-decision state” (Van
> Roy, Bertsekas, Lee, and Tsitsiklis, 1997; Powell, 2011).
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH06 Temporal-Difference Learning|Source note]] · PDF page 162 · book page 140 · visual evidence · lines 3605–3605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=162|PDF page 162]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=162|View original page]]

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch06",
  "raw": "Sutton and Barto — RLbook — CH06 Temporal-Difference Learning.md",
  "title": "Sutton and Barto · Temporal-Difference Learning (PDF 141–162)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 141,
    "last": 162
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-td-chapter": [
      "Sutton and Barto Chapter 6 on temporal-difference learning",
      "artifact",
      "Tabular one-step prediction and control including Sarsa, Q-learning and Double Q-learning."
    ],
    "td-zero": [
      "TD(0)",
      "method",
      "Update state value after one sampled transition using an observed reward and bootstrap estimate."
    ],
    "td-error": [
      "Temporal-difference error",
      "concept",
      "Target minus current prediction on the sampled transition."
    ],
    "td-bootstrap": [
      "Bootstrapping in reinforcement learning",
      "method",
      "Use estimated future values as a component of the current update target."
    ],
    "batch-td-certainty-equivalence": [
      "Batch TD certainty equivalence",
      "concept",
      "Under batch training TD(0) targets value under the maximum-likelihood Markov model fit to the batch."
    ],
    "sarsa": [
      "Sarsa",
      "process",
      "On-policy TD control using the sampled next action and its current estimated value."
    ],
    "sarsa-pick": [
      "Choose action under the current policy",
      "step",
      "Select the action for this state from the policy derived from action values."
    ],
    "sarsa-transition": [
      "Execute action and observe transition",
      "step",
      "Receive reward and successor state."
    ],
    "sarsa-pick-next": [
      "Choose next action from the same policy",
      "step",
      "Sample an action at the successor for the bootstrap target."
    ],
    "sarsa-update": [
      "Update current state–action pair",
      "step",
      "Use reward plus discounted value of the sampled next pair, with terminal bootstrap zero."
    ],
    "q-learning": [
      "Q-learning",
      "process",
      "Off-policy one-step control using the largest action value estimate in the successor state."
    ],
    "q-learning-act": [
      "Take action under behavior policy",
      "step",
      "Choose and execute a behavior action, such as epsilon-greedy."
    ],
    "q-learning-target": [
      "Compute max-action target",
      "step",
      "Use reward plus the largest discounted successor action value."
    ],
    "q-learning-update": [
      "Update the visited pair",
      "step",
      "Adjust the current estimate toward the max-action target."
    ],
    "expected-sarsa": [
      "Expected Sarsa",
      "method",
      "Use the expected successor action value under the target policy in a one-step update."
    ],
    "maximization-bias": [
      "Maximization bias",
      "problem",
      "Maximizing over noisy estimates can bias a target upward by making selection and evaluation depend on the same noise."
    ],
    "double-q-learning": [
      "Double Q-learning",
      "method",
      "Use separate estimates for choosing the greedy next action and evaluating it, with randomly alternating tables."
    ],
    "rl-afterstate": [
      "Afterstate",
      "concept",
      "Intermediate successor after the agent's deterministic action effect and before further environment dynamics."
    ],
    "rlbook-driving-home": [
      "Driving home prediction example",
      "artifact",
      "Illustrates why TD revises total-time predictions as new information arrives."
    ],
    "rlbook-random-walk": [
      "Sutton and Barto random walk prediction comparison",
      "experiment",
      "Compare sampled Monte Carlo and TD(0) value estimates in a simple Markov reward process."
    ],
    "rlbook-cliff-walking": [
      "Sutton and Barto cliff-walking comparison",
      "experiment",
      "Investigates Sarsa, Q-learning and Expected Sarsa under exploration."
    ],
    "rlbook-windy-gridworld": [
      "Windy gridworld",
      "environment",
      "A start-to-goal grid with column-dependent upward wind added to ordinary moves."
    ],
    "rlbook-maximization-bias-mdp": [
      "Maximization-bias MDP",
      "experiment",
      "A two-state example where maximizing noisy outcomes can overestimate a genuinely worse choice."
    ],
    "rlbook-choose-predictor": [
      "You Are the Predictor example",
      "experiment",
      "Eight episodes of a simple Markov reward process contrast empirical return averages with a fitted transition model."
    ],
    "markov-reward-process": [
      "Markov reward process",
      "concept",
      "A Markov state-and-reward process without action choices."
    ],
    "rl-batch-monte-carlo": [
      "Batch Monte Carlo prediction",
      "implementation",
      "Repeatedly applies return-based increments to a fixed set of episodes to estimate each visited state's mean return."
    ],
    "rl-td-error-telescoping": [
      "Return error as a sum of TD errors",
      "rule",
      "With fixed value estimates within an episode, discounted TD errors sum to the difference between return and current estimate."
    ],
    "rlbook-td-exercises": [
      "Temporal-difference exercises",
      "task",
      "Derivations, explanations, and programming tasks in chapter 6."
    ],
    "rlbook-td-history": [
      "Temporal-difference historical notes",
      "artifact",
      "Bibliographical attributions for the TD algorithms and examples."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-td-chapter",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "rlbook-td-chapter",
      "uses",
      "temporal-difference-learning",
      "definition",
      [
        "r03",
        "r04",
        "r06",
        "r07",
        "r39",
        "r445",
        "r446"
      ]
    ],
    [
      "td-zero",
      "subtype_of",
      "temporal-difference-learning",
      "definition",
      [
        "r14",
        "r20",
        "r36",
        "r41",
        "r110",
        "r111"
      ]
    ],
    [
      "td-zero",
      "applies",
      "td-bootstrap",
      "definition",
      [
        "r39",
        "r111",
        "r113",
        "r114"
      ]
    ],
    [
      "td-zero",
      "uses",
      "td-error",
      "definition",
      [
        "r42"
      ]
    ],
    [
      "td-error",
      "has_value",
      {
        "value": "δ(t) = R(t+1) + γV(S(t+1)) − V(S(t))",
        "datatype": "math"
      },
      "definition",
      [
        "r42"
      ],
      {
        "condition": "Use the corresponding current estimates; set terminal state value to zero."
      }
    ],
    [
      "td-zero",
      "has_value",
      {
        "value": "V(S(t)) ← V(S(t)) + αδ(t)",
        "datatype": "math"
      },
      "definition",
      [
        "r20",
        "r41",
        "r42"
      ]
    ],
    [
      "rlbook-driving-home",
      "compares",
      "td-zero",
      "illustration",
      [
        "r66",
        "r67",
        "r68",
        "r101",
        "r102",
        "r103",
        "r105"
      ]
    ],
    [
      "rlbook-driving-home",
      "compares",
      "monte-carlo-rl",
      "illustration",
      [
        "r101",
        "r102"
      ]
    ],
    [
      "rlbook-random-walk",
      "compares",
      "td-zero",
      "reported",
      [
        "r118",
        "r124",
        "r157",
        "r189"
      ]
    ],
    [
      "rlbook-random-walk",
      "compares",
      "monte-carlo-rl",
      "reported",
      [
        "r189",
        "r190"
      ]
    ],
    [
      "td-zero",
      "has_outcome",
      "batch-td-certainty-equivalence",
      "description",
      [
        "r190",
        "r191",
        "r193",
        "r208",
        "r209",
        "r210"
      ],
      {
        "scope": "Batch prediction from fixed experience; different target than minimizing squared observed returns in MC."
      }
    ],
    [
      "sarsa",
      "subtype_of",
      "temporal-difference-learning",
      "definition",
      [
        "r216",
        "r218",
        "r219",
        "r224",
        "r239"
      ]
    ],
    [
      "sarsa",
      "applies",
      "on-policy-rl",
      "definition",
      [
        "r219",
        "r239"
      ]
    ],
    [
      "sarsa-update",
      "has_value",
      {
        "value": "Q(s,a) ← Q(s,a) + α[r + γQ(s′,a′) − Q(s,a)]",
        "datatype": "math"
      },
      "definition",
      [
        "r224",
        "r239"
      ]
    ],
    [
      "q-learning",
      "subtype_of",
      "temporal-difference-learning",
      "definition",
      [
        "r267",
        "r275",
        "r277",
        "r289"
      ]
    ],
    [
      "q-learning",
      "applies",
      "off-policy-rl",
      "definition",
      [
        "r275",
        "r277"
      ]
    ],
    [
      "q-learning-target",
      "has_value",
      {
        "value": "r + γ max_a′ Q(s′,a′)",
        "datatype": "math"
      },
      "definition",
      [
        "r275",
        "r277",
        "r289"
      ]
    ],
    [
      "expected-sarsa",
      "subtype_of",
      "temporal-difference-learning",
      "definition",
      [
        "r315",
        "r316",
        "r329",
        "r330",
        "r360",
        "r362"
      ]
    ],
    [
      "expected-sarsa",
      "has_value",
      {
        "value": "r + γ Σ_a′ π(a′ given s′)Q(s′,a′)",
        "datatype": "math"
      },
      "definition",
      [
        "r316",
        "r329",
        "r360"
      ]
    ],
    [
      "rlbook-cliff-walking",
      "compares",
      "sarsa",
      "reported",
      [
        "r290",
        "r299",
        "r309",
        "r356",
        "r361"
      ]
    ],
    [
      "rlbook-cliff-walking",
      "compares",
      "q-learning",
      "reported",
      [
        "r290",
        "r309"
      ]
    ],
    [
      "rlbook-cliff-walking",
      "compares",
      "expected-sarsa",
      "reported",
      [
        "r356",
        "r361",
        "r362"
      ]
    ],
    [
      "q-learning",
      "contributes_to",
      "maximization-bias",
      "description",
      [
        "r363",
        "r364",
        "r365",
        "r384",
        "r385",
        "r386"
      ]
    ],
    [
      "double-q-learning",
      "mitigates",
      "maximization-bias",
      "description",
      [
        "r384",
        "r386",
        "r400",
        "r402",
        "r387"
      ]
    ],
    [
      "rlbook-td-chapter",
      "uses",
      "rl-afterstate",
      "description",
      [
        "r427",
        "r428",
        "r431",
        "r432",
        "r433"
      ]
    ],
    [
      "rl-afterstate",
      "observed_in",
      "sutton-barto-tictactoe",
      "illustration",
      [
        "r431",
        "r433"
      ]
    ],
    [
      "sarsa",
      "has_step",
      "sarsa-pick",
      "description",
      [
        "r239"
      ]
    ],
    [
      "sarsa",
      "has_step",
      "sarsa-transition",
      "description",
      [
        "r224",
        "r239"
      ]
    ],
    [
      "sarsa",
      "has_step",
      "sarsa-pick-next",
      "description",
      [
        "r224",
        "r239"
      ]
    ],
    [
      "sarsa",
      "has_step",
      "sarsa-update",
      "description",
      [
        "r224",
        "r239"
      ]
    ],
    [
      "sarsa-pick",
      "precedes",
      "sarsa-transition",
      "description",
      [
        "r239"
      ],
      {
        "workflow": "sarsa"
      }
    ],
    [
      "sarsa-transition",
      "precedes",
      "sarsa-pick-next",
      "description",
      [
        "r239"
      ],
      {
        "workflow": "sarsa"
      }
    ],
    [
      "sarsa-pick-next",
      "precedes",
      "sarsa-update",
      "description",
      [
        "r239"
      ],
      {
        "workflow": "sarsa"
      }
    ],
    [
      "sarsa-update",
      "repeats",
      "sarsa-transition",
      "description",
      [
        "r239"
      ],
      {
        "workflow": "sarsa",
        "condition": "Episode continues; carry the chosen next action forward."
      }
    ],
    [
      "q-learning",
      "has_step",
      "q-learning-act",
      "description",
      [
        "r277"
      ]
    ],
    [
      "q-learning",
      "has_step",
      "q-learning-target",
      "description",
      [
        "r275",
        "r289"
      ]
    ],
    [
      "q-learning",
      "has_step",
      "q-learning-update",
      "description",
      [
        "r277"
      ]
    ],
    [
      "q-learning-act",
      "precedes",
      "q-learning-target",
      "description",
      [
        "r275",
        "r277"
      ],
      {
        "workflow": "q-learning"
      }
    ],
    [
      "q-learning-target",
      "precedes",
      "q-learning-update",
      "description",
      [
        "r277"
      ],
      {
        "workflow": "q-learning"
      }
    ],
    [
      "q-learning-update",
      "repeats",
      "q-learning-act",
      "description",
      [
        "r277"
      ],
      {
        "workflow": "q-learning",
        "condition": "Continue from the successor or start the next episode."
      }
    ],
    [
      "rlbook-windy-gridworld",
      "contains",
      "rl-transition-model",
      "illustration",
      [
        "r248"
      ],
      {
        "model": "Column-specific upward displacement modifies the selected move."
      }
    ],
    [
      "sarsa",
      "runs_in",
      "rlbook-windy-gridworld",
      "illustration",
      [
        "r248"
      ]
    ],
    [
      "rlbook-td-chapter",
      "contains",
      "rlbook-choose-predictor",
      "illustration",
      [
        "r191",
        "r209"
      ]
    ],
    [
      "batch-td-certainty-equivalence",
      "observed_in",
      "rlbook-choose-predictor",
      "illustration",
      [
        "r209"
      ],
      {
        "fitted_model": "Transition frequencies and mean observed rewards conditional on the transitions"
      }
    ],
    [
      "rlbook-td-chapter",
      "contains",
      "rlbook-maximization-bias-mdp",
      "illustration",
      [
        "r365"
      ]
    ],
    [
      "maximization-bias",
      "observed_in",
      "rlbook-maximization-bias-mdp",
      "illustration",
      [
        "r365"
      ],
      {
        "right": "Immediate termination with zero return",
        "left": "Transition to B with zero reward, then a terminal reward with mean −0.1 and variance 1 for every action"
      }
    ],
    [
      "td-error",
      "has_constraint",
      {
        "value": "δₜ is available only at time t+1, when next reward and state have been observed.",
        "datatype": "text"
      },
      "description",
      [
        "r44"
      ]
    ],
    [
      "rl-td-error-telescoping",
      "uses",
      "td-error",
      "definition",
      [
        "r44",
        "r62"
      ],
      {
        "condition": "Fixed value estimates and zero terminal value",
        "scope": "With online changes the simple identity is approximate."
      }
    ],
    [
      "rlbook-driving-home",
      "compares",
      "td-zero",
      "illustration",
      [
        "r69",
        "r70",
        "r71"
      ],
      {
        "prediction": "TD revises leave-office estimates when a traffic jam raises the estimated time remaining."
      }
    ],
    [
      "rlbook-random-walk",
      "instance_of",
      "markov-reward-process",
      "illustration",
      [
        "r123"
      ]
    ],
    [
      "rl-batch-monte-carlo",
      "implements",
      "monte-carlo-rl",
      "description",
      [
        "r169",
        "r170",
        "r171",
        "r172",
        "r209"
      ],
      {
        "condition": "Fixed experience, repeated small steps until convergence",
        "objective": "Minimum squared error against observed returns."
      }
    ],
    [
      "batch-td-certainty-equivalence",
      "compares",
      "rl-batch-monte-carlo",
      "observation",
      [
        "r170",
        "r172",
        "r209",
        "r211",
        "r212"
      ],
      {
        "scope": "Batch TD fits the maximum-likelihood model's value; direct computation can require quadratic storage in the state count."
      }
    ],
    [
      "double-q-learning",
      "uses",
      "greedy-action-selection",
      "description",
      [
        "r387"
      ],
      {
        "scope": "A random choice of update table, with one table selecting and the other evaluating the greedy next action."
      }
    ],
    [
      "rl-afterstate",
      "supports",
      "rl-state-generalization",
      "illustration",
      [
        "r438",
        "r440",
        "r441"
      ],
      {
        "mechanism": "Share a value between different state–action pairs with the same immediate effect, before unknown environmental dynamics."
      }
    ],
    [
      "sarsa",
      "has_value",
      {
        "value": "Modified Connectionist Q-learning",
        "datatype": "text"
      },
      "reported",
      [
        "r460"
      ],
      {
        "attribution": "Rummery and Niranjan, 1994"
      }
    ],
    [
      "expected-sarsa",
      "has_value",
      {
        "value": "George John, 1994",
        "datatype": "text"
      },
      "reported",
      [
        "r465"
      ],
      {
        "context": "Earlier published algorithm called Q-learning by its author"
      }
    ],
    [
      "rlbook-td-chapter",
      "has_value",
      {
        "value": "Prediction methods distinguish TD from Monte Carlo and dynamic programming even though all three can be used for generalized policy iteration.",
        "datatype": "text"
      },
      "description",
      [
        "r04",
        "r05"
      ],
      {
        "context": "Chapter introduction"
      }
    ],
    [
      "monte-carlo-rl",
      "has_value",
      {
        "value": "V(Sₜ) ← V(Sₜ)+α[Gₜ−V(Sₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r07",
        "r08",
        "r09",
        "r10",
        "r11",
        "r12"
      ],
      {
        "equation": "6.1",
        "estimator": "Constant-α Monte Carlo"
      }
    ],
    [
      "td-zero",
      "has_value",
      {
        "value": "V(Sₜ) ← V(Sₜ)+α[Rₜ₊₁+γV(Sₜ₊₁)−V(Sₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r14",
        "r15",
        "r16",
        "r17",
        "r18",
        "r19",
        "r20"
      ],
      {
        "equation": "6.2",
        "timing": "Update immediately after the successor and reward are observed."
      }
    ],
    [
      "td-zero",
      "has_value",
      {
        "value": "Initialize terminal value to 0. In each episode initialize S, choose A under π, observe R,S′, update V(S) toward R+γV(S′), and move S to S′ until terminal.",
        "datatype": "text"
      },
      "description",
      [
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
        "r37"
      ],
      {
        "listing": "Tabular TD(0)"
      }
    ],
    [
      "td-bootstrap",
      "has_value",
      {
        "value": "vπ(s)=Eπ[Gₜ∣Sₜ=s]=Eπ[Rₜ₊₁+γGₜ₊₁∣Sₜ=s]=Eπ[Rₜ₊₁+γvπ(Sₜ₊₁)∣Sₜ=s]",
        "datatype": "math"
      },
      "definition",
      [
        "r32",
        "r33",
        "r34",
        "r35",
        "r36"
      ],
      {
        "equations": "6.3–6.4",
        "contrast": "MC samples a completed return. DP takes the model expectation of the bootstrapped target. TD samples the bootstrapped target."
      }
    ],
    [
      "td-zero",
      "has_value",
      {
        "value": "The backup diagram has a sampled action and sampled successor state feeding the predecessor state’s estimate, with one reward and the successor’s estimated value.",
        "datatype": "text"
      },
      "description",
      [
        "r39",
        "r40",
        "r41",
        "r64"
      ],
      {
        "diagram": "TD(0) backup"
      }
    ],
    [
      "rl-td-error-telescoping",
      "has_value",
      {
        "value": "δₜ = Rₜ₊₁+γV(Sₜ₊₁)−V(Sₜ); Gₜ−V(Sₜ)=Σₖ₌ₜ^{T−1}γ^{k−t}δₖ",
        "datatype": "math"
      },
      "definition",
      [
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
        "r59",
        "r60",
        "r61",
        "r62"
      ],
      {
        "equations": "6.5–6.6",
        "condition": "V is fixed during the episode and V(terminal)=0."
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Re-derive Equation 6.6 with time-indexed estimates Vₜ and identify the correction when estimates change.",
        "datatype": "text"
      },
      "description",
      [
        "r63"
      ],
      {
        "exercise": "6.1"
      }
    ],
    [
      "rlbook-driving-home",
      "has_value",
      {
        "value": "Elapsed / time-to-go / predicted total, in minutes, across the six states are (0,30,30), (5,35,40), (20,15,35), (30,10,40), (40,3,43), (43,0,43). Elapsed times are rewards here. The completed return after exiting the highway is 23, so the Monte Carlo error is +8 and the update at α=.5 is +4.",
        "datatype": "text"
      },
      "illustration",
      [
        "r66",
        "r67",
        "r68",
        "r69",
        "r70",
        "r71",
        "r72"
      ],
      {
        "example": "6.1"
      }
    ],
    [
      "rlbook-driving-home",
      "has_value",
      {
        "value": "Figure 6.1 contrasts updates toward final time 43 with online updates toward the next prediction, such as 30→40 at the first transition and 40→35 at the second. TD still updates when the journey is unfinished.",
        "datatype": "text"
      },
      "illustration",
      [
        "r74",
        "r75",
        "r76",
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
        "r108"
      ],
      {
        "figure": "6.1"
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Construct an instance of the driving-home example in which the TD update is better on average than Monte Carlo.",
        "datatype": "text"
      },
      "description",
      [
        "r106",
        "r107"
      ],
      {
        "exercise": "6.2"
      }
    ],
    [
      "td-zero",
      "has_value",
      {
        "value": "TD has no model prerequisite and can update online before termination. Tabular TD(0) converges under the stated sampling and step-size conditions. The chapter gives empirical comparisons and treats relative speed as problem dependent.",
        "datatype": "text"
      },
      "description",
      [
        "r111",
        "r112",
        "r113",
        "r114",
        "r115"
      ],
      {
        "section": "6.2"
      }
    ],
    [
      "rlbook-random-walk",
      "has_value",
      {
        "value": "Five nonterminal states A–E, initialized at C, move left or right equally often. Reward +1 occurs only on right termination, otherwise 0. Exact values A–E are 1/6 through 5/6. TD estimates start at .5, and the graph compares RMS error over all states and 100 runs. TD beats constant-α MC across the plotted values of α.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r143",
        "r144",
        "r145",
        "r146",
        "r147",
        "r148",
        "r149",
        "r150",
        "r151",
        "r152",
        "r153",
        "r154",
        "r155",
        "r156",
        "r157",
        "r158"
      ],
      {
        "example": "6.2"
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Explain the first walk’s change to V(A), compare step-size sensitivity, explain the late RMS increase at high α, and give two ways to calculate the exact random-walk values.",
        "datatype": "text"
      },
      "description",
      [
        "r160",
        "r161",
        "r162",
        "r163",
        "r164",
        "r165",
        "r166",
        "r167",
        "r173"
      ],
      {
        "exercises": "6.3–6.6"
      }
    ],
    [
      "batch-td-certainty-equivalence",
      "has_value",
      {
        "value": "Apply accumulated updates to the fixed dataset repeatedly until convergence. With a small enough step size the converged value is independent of the step size. Figure 6.2 compares methods as new walks enter the batch and shows lower RMS error for batch TD(0).",
        "datatype": "text"
      },
      "description",
      [
        "r169",
        "r170",
        "r171",
        "r172",
        "r175",
        "r176",
        "r177",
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
        "r206"
      ],
      {
        "example": "6.3",
        "figure": "6.2"
      }
    ],
    [
      "rlbook-choose-predictor",
      "has_value",
      {
        "value": "The batch contains one A→B transition at 0, six B terminations with reward 1 and two with reward 0. B has value 3/4. The maximum-likelihood model makes A→B certain and yields V(A)=3/4, whereas the sole observed return from A is 0 and batch Monte Carlo fits that value.",
        "datatype": "text"
      },
      "illustration",
      [
        "r191",
        "r192",
        "r193",
        "r194",
        "r195",
        "r196",
        "r197",
        "r198",
        "r199",
        "r200",
        "r201",
        "r202",
        "r203",
        "r204",
        "r205",
        "r206",
        "r208"
      ],
      {
        "example": "6.4"
      }
    ],
    [
      "batch-td-certainty-equivalence",
      "has_value",
      {
        "value": "The fitted Markov model’s value is the batch TD solution. Monte Carlo minimizes squared error to observed returns. TD can approach the certainty-equivalence estimate incrementally with linear computation rather than explicitly solving a model.",
        "datatype": "text"
      },
      "description",
      [
        "r209",
        "r210",
        "r211",
        "r212"
      ],
      {
        "scope": "Tabular batch comparison"
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Design off-policy TD(0) using the one-step importance ratio for a covering behavior policy.",
        "datatype": "text"
      },
      "description",
      [
        "r213"
      ],
      {
        "exercise": "6.7"
      }
    ],
    [
      "sarsa",
      "has_value",
      {
        "value": "Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γQ(Sₜ₊₁,Aₜ₊₁)−Q(Sₜ,Aₜ)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r236"
      ],
      {
        "equation": "6.7",
        "terminal": "Successor action value is zero.",
        "convergence": "Usual diminishing step sizes, infinitely many visits to every pair, and a policy greedy in the limit."
      }
    ],
    [
      "sarsa",
      "has_value",
      {
        "value": "Choose an initial action and each successor action from the behavior policy derived from Q. Observe reward and successor state, update the current pair using the chosen successor pair, then carry that pair forward.",
        "datatype": "text"
      },
      "description",
      [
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
        "r262"
      ],
      {
        "listing": "Sarsa"
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Express the action-value return error as a discounted sum of fixed-estimate TD errors.",
        "datatype": "text"
      },
      "description",
      [
        "r234",
        "r235"
      ],
      {
        "exercise": "6.8"
      }
    ],
    [
      "rlbook-windy-gridworld",
      "has_value",
      {
        "value": "The ten columns shift the next position upward by [0,0,0,1,1,1,2,2,1,0]. Reward is −1 per step until the goal, γ=1. With ε=.1, α=.5 and Q=0 initially, the greedy route shown uses 15 steps, while persistent exploration resulted in about 17 steps per episode by step 8000.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r260",
        "r261",
        "r262"
      ],
      {
        "example": "6.5"
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Solve the windy grid with eight king moves, optionally include a ninth stay action, then repeat with wind shifted by −1,0,+1 with equal probabilities in windy columns.",
        "datatype": "text"
      },
      "description",
      [
        "r264",
        "r265",
        "r266"
      ],
      {
        "exercises": "6.9–6.10"
      }
    ],
    [
      "q-learning",
      "has_value",
      {
        "value": "Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γmaxₐQ(Sₜ₊₁,a)−Q(Sₜ,Aₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r268",
        "r269",
        "r270",
        "r271",
        "r272",
        "r273",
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
        "r284",
        "r285",
        "r286",
        "r287"
      ],
      {
        "equation": "6.8",
        "listing": "Q-learning",
        "behavior": "Act using a policy derived from Q while estimating greedy target values."
      }
    ],
    [
      "q-learning",
      "has_value",
      {
        "value": "The backup branches to all actions at the sampled successor and maximizes over them.",
        "datatype": "text"
      },
      "description",
      [
        "r289"
      ],
      {
        "diagram": "Q-learning backup"
      }
    ],
    [
      "rlbook-cliff-walking",
      "has_value",
      {
        "value": "With ε=.1 and undiscounted return, ordinary steps cost −1 and falling costs −100 and sends the agent to start. The greedy Q-learning path follows the cliff edge, but ε exploration lowers its online reward. Sarsa learns a longer path with safer exploratory outcomes. The graph compares return per episode for 500 episodes.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r307",
        "r308",
        "r309",
        "r313"
      ],
      {
        "example": "6.6"
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Explain why Q-learning is off-policy and compare its actions and weight updates with Sarsa when selecting actions greedily.",
        "datatype": "text"
      },
      "description",
      [
        "r310",
        "r311",
        "r312"
      ],
      {
        "exercises": "6.11–6.12"
      }
    ],
    [
      "expected-sarsa",
      "has_value",
      {
        "value": "Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Rₜ₊₁+γΣₐπ(a∣Sₜ₊₁)Q(Sₜ₊₁,a)−Q(Sₜ,Aₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r316",
        "r317",
        "r318",
        "r319",
        "r320",
        "r321",
        "r322",
        "r323",
        "r324",
        "r325",
        "r326",
        "r327",
        "r328",
        "r329",
        "r330"
      ],
      {
        "equation": "6.9",
        "effect": "Eliminates variance from drawing the successor action, conditional on the observed successor."
      }
    ],
    [
      "rlbook-cliff-walking",
      "has_value",
      {
        "value": "Figure 6.3 plots interim return over 100 episodes and asymptotic return over 100,000 episodes versus α, with ε=.1. Expected Sarsa avoids the sampled-action variance of Sarsa. In this deterministic-transition task it performs well through α=1.",
        "datatype": "text"
      },
      "illustration",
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
        "r361",
        "r362"
      ],
      {
        "figure": "6.3"
      }
    ],
    [
      "expected-sarsa",
      "has_value",
      {
        "value": "The next-action branches are averaged according to π in Expected Sarsa and maximized in Q-learning. A greedy target makes the latter a special case.",
        "datatype": "text"
      },
      "description",
      [
        "r359",
        "r360",
        "r361",
        "r362",
        "r366"
      ],
      {
        "figure": "6.4"
      }
    ],
    [
      "rlbook-maximization-bias-mdp",
      "has_value",
      {
        "value": "At A, right terminates at 0 and left moves to B at 0. Actions at B terminate with reward N(−.1,1). With ε=.1, α=.1, γ=1 and 10,000 runs, Q-learning heavily over-selects left initially. Double Q-learning approaches the 5% exploration floor much faster.",
        "datatype": "text"
      },
      "illustration",
      [
        "r365",
        "r368",
        "r369",
        "r370",
        "r371",
        "r372",
        "r373",
        "r374",
        "r375",
        "r376",
        "r377",
        "r378",
        "r379",
        "r380",
        "r381",
        "r382",
        "r383",
        "r384",
        "r385",
        "r388"
      ],
      {
        "example": "6.7",
        "figure": "6.5"
      }
    ],
    [
      "maximization-bias",
      "has_value",
      {
        "value": "Using the same noisy estimates to select and value a maximizing action creates upward bias. With two independent estimates, select the action with one and evaluate it with the other.",
        "datatype": "text"
      },
      "description",
      [
        "r386",
        "r387"
      ],
      {
        "condition": "An unbiased evaluation estimate independent of the selected action’s selection estimate."
      }
    ],
    [
      "double-q-learning",
      "has_value",
      {
        "value": "If the coin selects i, update Qᵢ(S,A) toward R+γQⱼ(S′,argmaxₐQᵢ(S′,a)), j≠i. Select behavior actions using Q₁+Q₂.",
        "datatype": "math"
      },
      "definition",
      [
        "r390",
        "r391",
        "r392",
        "r393",
        "r394",
        "r395",
        "r396",
        "r397",
        "r398",
        "r399",
        "r400",
        "r401",
        "r402",
        "r403",
        "r404",
        "r405",
        "r406",
        "r407",
        "r408",
        "r409",
        "r410",
        "r411",
        "r412",
        "r413",
        "r414",
        "r415",
        "r416",
        "r417",
        "r418",
        "r419",
        "r420",
        "r421",
        "r422",
        "r423",
        "r424",
        "r425",
        "r429"
      ],
      {
        "equation": "6.10",
        "listing": "Double Q-learning",
        "frequency": "Each estimate receives an update with probability .5."
      }
    ],
    [
      "rlbook-td-exercises",
      "has_value",
      {
        "value": "Derive the Double Expected Sarsa update for an ε-greedy target and recast Jack’s Car Rental in afterstate form, explaining the prospective convergence improvement.",
        "datatype": "text"
      },
      "description",
      [
        "r426",
        "r442"
      ],
      {
        "exercises": "6.13–6.14"
      }
    ],
    [
      "rl-afterstate",
      "has_value",
      {
        "value": "Two distinct board-and-move pairs that reach the same position after the move share its afterstate value. The tic-tac-toe diagram depicts immediate transfer between those pairs. In queues, afterstates can represent the known effect of assigning or rejecting a customer.",
        "datatype": "text"
      },
      "illustration",
      [
        "r431",
        "r432",
        "r433",
        "r434",
        "r435",
        "r436",
        "r437",
        "r438",
        "r439",
        "r440",
        "r441",
        "r443"
      ],
      {
        "example": "Games and queuing"
      }
    ],
    [
      "rlbook-td-chapter",
      "has_value",
      {
        "value": "Prediction and policy improvement interact during generalized policy iteration. TD makes the prediction update online and applies to long-horizon prediction in dynamical systems as well as control.",
        "datatype": "text"
      },
      "description",
      [
        "r446",
        "r447",
        "r448",
        "r449"
      ],
      {
        "section": "6.9 summary"
      }
    ],
    [
      "rlbook-td-history",
      "has_value",
      {
        "value": "The bibliography connects TD to Samuel, Klopf, Holland’s prediction consistency and bucket brigade, and Sutton’s 1988 treatment. It attributes convergence extensions to Dayan, Watkins and Dayan, Jaakkola, Jordan and Singh, and Tsitsiklis, and cites Barnard’s incremental model-fitting interpretation.",
        "datatype": "text"
      },
      "reported",
      [
        "r453",
        "r454",
        "r455",
        "r456",
        "r457",
        "r458",
        "r459",
        "r460",
        "r461"
      ],
      {
        "record": "Chapter 6 bibliography"
      }
    ],
    [
      "rlbook-td-history",
      "has_value",
      {
        "value": "The notes credit Watkins (1989) with Q-learning and George John (1994) with Expected Sarsa. Van Seijen and coauthors analyzed Expected Sarsa convergence and performance in 2009. Van Hasselt (2010, 2011) studied double learning and maximization bias. Afterstates are also known as post-decision states.",
        "datatype": "text"
      },
      "reported",
      [
        "r464",
        "r465",
        "r466",
        "r467",
        "r468"
      ],
      {
        "record": "Sections 6.5–6.8 bibliography"
      }
    ],
    [
      "rlbook-td-chapter",
      "contains",
      "rlbook-td-exercises",
      "description",
      [
        "r164",
        "r442"
      ],
      {}
    ],
    [
      "rlbook-windy-gridworld",
      "uses",
      "sarsa",
      "description",
      [
        "r261"
      ],
      {}
    ],
    [
      "rlbook-cliff-walking",
      "compares",
      "expected-sarsa",
      "description",
      [
        "r356",
        "r361"
      ],
      {}
    ],
    [
      "rlbook-cliff-walking",
      "compares",
      "sarsa",
      "description",
      [
        "r290",
        "r309"
      ],
      {}
    ],
    [
      "rlbook-cliff-walking",
      "compares",
      "q-learning",
      "description",
      [
        "r290",
        "r309"
      ],
      {}
    ],
    [
      "rl-afterstate",
      "addresses",
      "sutton-barto-tictactoe",
      "description",
      [
        "r431",
        "r433"
      ],
      {}
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Section or chapter heading."
    ],
    "r13": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r38": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r65": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r73": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r109": [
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
    "r159": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r168": [
      "navigation",
      "Section or chapter heading."
    ],
    "r174": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r207": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r214": [
      "restatement",
      "The side rule and page furniture accompany the preserved boxed predictor example."
    ],
    "r215": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r217": [
      "navigation",
      "Transition from prediction to the on-policy control section, whose substantive explanation follows."
    ],
    "r237": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r263": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r288": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r314": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r358": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r367": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r389": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r430": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r444": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r450": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r451": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r452": [
      "navigation",
      "Section or chapter heading."
    ],
    "r462": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r463": [
      "navigation",
      "Running heading or folio retained at its original page."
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
  "raw_sha256": "490cebf70acf7b59421ac4b722474a79e5b4be0a1f504652d8711e6ef9b61019",
  "summary_sha256": "6da905d652dd99cb998e66f9c516735a1814611443adf80c41c176cfd4f14b19"
}
-->
