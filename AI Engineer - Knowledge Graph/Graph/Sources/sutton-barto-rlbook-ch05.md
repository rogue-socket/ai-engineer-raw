---
type: kg-source
kg_id: sutton-barto-rlbook-ch05
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: efc7810e35c87d68c8a66214fd337ce03513520c487a901d9c95b69e7e714983
summary_sha256: acb9b45d61d09f5a4f17714410f5ee2022a36cc91ba04adf505ceed8f478c72e
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/value-estimation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Monte Carlo Methods (PDF 113–140)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=113|PDF pages 113–140]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-2a0c68357e29
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · definition · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r10|r10]] ^a-1bbf077c80fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · description · [[#Evidence r04|r04]] [[#Evidence r49|r49]] ^a-953051ac8269
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r49|r49]] ^a-0ecfe5bf423b
- [[AI Engineer - Knowledge Graph/Graph/Entities/first-visit-monte-carlo|First-visit Monte Carlo prediction]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · definition · [[#Evidence r11|r11]] [[#Evidence r21|r21]] ^a-b92428a5b4cd
- [[AI Engineer - Knowledge Graph/Graph/Entities/every-visit-monte-carlo|Every-visit Monte Carlo prediction]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · definition · [[#Evidence r11|r11]] [[#Evidence r21|r21]] ^a-f674c0a3bdfd
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-value|Action value function]] · description · [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r67|r67]] ^a-b7e2fd01db55
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · illustration · [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r40|r40]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] ^a-9d3807956e06
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · [[#Evidence r69|r69]] [[#Evidence r71|r71]] [[#Evidence r77|r77]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r121|r121]] ^a-e1650fd1ca82
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] · illustration · [[#Evidence r122|r122]] [[#Evidence r171|r171]] ^a-864ef678cc41
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-on-policy-control|On-policy Monte Carlo control]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-soft-policy|Epsilon-soft policy]] · description · [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r177|r177]] [[#Evidence r180|r180]] [[#Evidence r190|r190]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r280|r280]] ^a-f4d1d6caee2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-rl|On-policy reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-target-policy|Target policy]] · definition · [[#Evidence r285|r285]] [[#Evidence r287|r287]] ^a-8f5314e523d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-behavior-policy|Behavior policy]] · definition · [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r287|r287]] [[#Evidence r610|r610]] [[#Evidence r611|r611]] ^a-a419f00bd37e
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling-coverage|Off-policy coverage condition]] · definition · [[#Evidence r285|r285]] [[#Evidence r292|r292]] ^a-268bc1319ea4
- [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling-coverage|Off-policy coverage condition]] · description · [[#Evidence r292|r292]] [[#Evidence r299|r299]] [[#Evidence r309|r309]] ^a-a44b23ec7423
- [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] **has value** ρ(t:T−1) = ∏_{k=t}^{T−1} π(A_k given S_k)/b(A_k given S_k) · definition · scope = For a fixed environment the common transition probabilities cancel. · [[#Evidence r292|r292]] [[#Evidence r299|r299]] [[#Evidence r309|r309]] ^a-0f363d488253
- [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · definition · [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r437|r437]] ^a-d4bc2d4dad4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · definition · [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r435|r435]] [[#Evidence r436|r436]] ^a-04198e9348da
- [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-importance-variance-counterexample|Infinite-variance importance-sampling example]] · illustration · [[#Evidence r350|r350]] [[#Evidence r353|r353]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] ^a-367f41d652c7
- [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] · illustration · [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r349|r349]] ^a-f6ce2cf901f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-control|Off-policy Monte Carlo control]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[#Evidence r463|r463]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] ^a-81935d8ba4fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/discounting-aware-importance-sampling|Discounting-aware importance sampling]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · [[#Evidence r493|r493]] [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r508|r508]] [[#Evidence r511|r511]] [[#Evidence r523|r523]] ^a-f081afc1811c
- [[AI Engineer - Knowledge Graph/Graph/Entities/per-decision-importance-sampling|Per-decision importance sampling]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · [[#Evidence r550|r550]] [[#Evidence r551|r551]] [[#Evidence r557|r557]] [[#Evidence r565|r565]] [[#Evidence r593|r593]] [[#Evidence r599|r599]] ^a-bae915e28c01
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-start|Sample a starting state and action]] · description · [[#Evidence r116|r116]] ^a-d9803593247f
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-generate|Generate a complete episode]] · description · [[#Evidence r116|r116]] ^a-d446f428a1b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-update|Update first-visit action values]] · description · [[#Evidence r116|r116]] [[#Evidence r121|r121]] ^a-21e6306926ef
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-greedy|Make the current policy greedy]] · description · [[#Evidence r103|r103]] [[#Evidence r116|r116]] ^a-7e7281da2629
- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-start|Sample a starting state and action]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-generate|Generate a complete episode]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[#Evidence r116|r116]] ^a-eeea30989185
- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-generate|Generate a complete episode]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-update|Update first-visit action values]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[#Evidence r116|r116]] ^a-8ed283b4b6a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-update|Update first-visit action values]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-greedy|Make the current policy greedy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · [[#Evidence r103|r103]] [[#Evidence r116|r116]] ^a-903f1e726373
- [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-greedy|Make the current policy greedy]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/mc-es-start|Sample a starting state and action]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] · condition = Generate another training episode. · [[#Evidence r116|r116]] ^a-14f19020b0c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-soap-film|Soap-film example]] · illustration · [[#Evidence r54|r54]] ^a-92152336cea0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-soap-film|Soap-film example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · illustration · analogy = Boundary points fix the height and interior grid heights satisfy the average over four nearest neighbors. · [[#Evidence r54|r54]] ^a-4442bab9af78
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] · illustration · [[#Evidence r336|r336]] [[#Evidence r337|r337]] ^a-75c8c8a76617
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-value|State value function]] · observation · state = Dealer shows two, player sum is 13, usable ace · behavior = Uniform hit or stick · target = Stick only on 20 or 21 · [[#Evidence r336|r336]] [[#Evidence r337|r337]] ^a-71ae901e61a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] · observation · [[#Evidence r336|r336]] ^a-6d12697d4cd5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · observation · [[#Evidence r336|r336]] ^a-58d6ac1040d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **has value** -0.27726 · observation · metric = Approximate state value under target policy · method = Reference simulation with 100 million target-policy episodes · [[#Evidence r337|r337]] ^a-0ad0d8dbf24a
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-monte-carlo-state-independence|State-local Monte Carlo estimates]] · description · condition = Estimate a state from a sample of complete returns · consequence = No bootstrapping from neighboring value estimates and no need to estimate unrelated states. · [[#Evidence r46|r46]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r603|r603]] [[#Evidence r604|r604]] [[#Evidence r612|r612]] ^a-2dade3ffe451
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-soap-film|Soap-film example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · illustration · sampling = Walk uniformly among adjacent grid points until hitting the wire boundary, then average the terminal heights. · [[#Evidence r55|r55]] [[#Evidence r58|r58]] ^a-171ec72cab06
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · condition = Every state–action pair has a nonzero starting probability, which can be difficult to arrange in real environments. · [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r609|r609]] ^a-2777d71520a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-on-policy-control|On-policy Monte Carlo control]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] · description · scope = With an ε-soft policy, greedification reallocates probability within the ε-soft family. · [[#Evidence r90|r90]] [[#Evidence r93|r93]] [[#Evidence r178|r178]] [[#Evidence r283|r283]] ^a-575ba4c9342c
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · cadence = Evaluate from each completed episode, then improve only on the states visited in the episode. · [[#Evidence r78|r78]] [[#Evidence r89|r89]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r605|r605]] [[#Evidence r606|r606]] ^a-0aa14a4ccc71
- [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling-coverage|Off-policy coverage condition]] **has constraint** π(a∣s) > 0 implies b(a∣s) > 0 · definition · reason = Behavior returns otherwise have the wrong expectation for the target and missing trajectories cannot be reweighted into the sample. · [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r310|r310]] ^a-61b14f79e261
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-weighted-importance-sampling|Incremental weighted importance sampling]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[#Evidence r438|r438]] [[#Evidence r444|r444]] [[#Evidence r453|r453]] ^a-caa9da8e71ff
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-control|Off-policy Monte Carlo control]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-weighted-importance-sampling|Incremental weighted importance sampling]] · description · [[#Evidence r453|r453]] [[#Evidence r471|r471]] ^a-2d1d9dbd0656
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-racetrack|Racetrack task]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · illustration · rules = Velocity and position are discrete; a segment crossing the finish terminates the episode and other boundary crossings reset to the start. · [[#Evidence r484|r484]] [[#Evidence r492|r492]] ^a-68520862db6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/discounting-aware-importance-sampling|Discounting-aware importance sampling]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-importance-weight-variance|Importance weight variance]] · description · scope = Discounted returns with later independent ratios that add variance without changing the expected update. · [[#Evidence r505|r505]] [[#Evidence r626|r626]] ^a-bde90ce93f47
- [[AI Engineer - Knowledge Graph/Graph/Entities/first-visit-monte-carlo|First-visit Monte Carlo prediction]] **has value** Initialize return lists and arbitrary state values. Generate an episode under π, sweep backward with G ← γG + Rₜ₊₁, and append G to the state’s returns only at its earliest occurrence in the episode. Set V to their average. · description · listing = First-visit MC prediction · [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] ^a-a299c0c438b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] **has value** The evaluated policy sticks at player sums 20 and 21 and hits at lower sums. Figure 5.1 separates states with and without a usable ace, with axes for player sum 12–21 and dealer card ace–10, at 10,000 and 500,000 episodes. · illustration · example = 5.1 · figure = 5.1 · [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r47|r47]] ^a-590e97b655e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Explain the shapes of the estimated blackjack value surfaces. Predict and justify the effect of replacing first-visit by every-visit Monte Carlo. · description · exercise = 5.1–5.2 · [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] ^a-e484cdc1588c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-soap-film|Soap-film example]] **has value** The height of the soap film is fixed at the wire boundary. Averaging the boundary heights reached by walks started at the point estimates its interior height without explicitly solving every intermediate point. · illustration · example = 5.2 · [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r56|r56]] ^a-afd24b61c45d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Draw an action-value Monte Carlo backup diagram. · description · exercise = 5.3 · [[#Evidence r68|r68]] ^a-fd603d771227
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has value** Repeated complete policy evaluation alternates with greedy action-value improvement. A practical implementation interleaves one completed episode with updating visited pairs and re-greedifying the corresponding policy. · description · equation = 5.1 · [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] ^a-1ebcd0538e6b
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has value** πₖ₊₁(s) = argmaxₐ qπₖ(s,a); qπₖ(s,πₖ₊₁(s)) = maxₐ qπₖ(s,a) ≥ vπₖ(s) · definition · equation = 5.1 and policy improvement · [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] ^a-227cad45656b
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-exploring-starts|Monte Carlo exploring starts control]] **has value** Initialize π, Q and return lists. Give every starting pair positive probability, generate the episode following π after its start, then in reverse time update each first-visited pair with an average return and make π greedy in Q for its state. · description · listing = Monte Carlo ES · [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r123|r123]] ^a-3c95477382ac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Replace the list of all observed returns for a pair with a running incremental mean. · description · exercise = 5.4 · [[#Evidence r119|r119]] [[#Evidence r120|r120]] ^a-0a8a06a9c7bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] **has value** Figure 5.2 plots the learned optimal policy and values with and without a usable ace. The no-usable-ace boundary depends strongly on the dealer card, whereas the usable-ace boundary is near 18 or 19. The values are derived from the action values estimated by Monte Carlo ES. · illustration · figure = 5.2 · [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r175|r175]] ^a-a5e94786df36
- [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-on-policy-control|On-policy Monte Carlo control]] **has value** Generate episodes using an ε-soft policy. Update Q as the average first-visit return for each pair, select one maximizing action at the updated state, and give it probability 1−ε+ε/|A(s)|. Give every other action ε/|A(s)|. · description · listing = On-policy first-visit MC control · [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r207|r207]] ^a-cafb4d329748
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-epsilon-soft-proof|Policy improvement for ε-soft policies]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-on-policy-control|On-policy Monte Carlo control]] · description · condition = ε-soft starting policy and ε-greedy policy improvement · [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] ^a-a166d3492f9a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-epsilon-soft-proof|Policy improvement for ε-soft policies]] **has value** Σₐπ′(a∣s)qπ(s,a) = (ε/|A(s)|)Σₐqπ(s,a) + (1−ε)maxₐqπ(s,a) ≥ Σₐπ(a∣s)qπ(s,a) = vπ(s) · definition · equation = 5.2 · reason = The probabilities left after subtracting the uniform exploration floor sum to 1−ε. · [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] ^a-51d3d5dcfd91
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-epsilon-soft-proof|Policy improvement for ε-soft policies]] **has value** Move ε-softness into the environment. With probability ε the environment replaces the selected action by a uniform random action. An unimprovable ε-soft policy has the same value equation as the altered environment’s optimal value and attains that value by uniqueness. · description · scope = Fixed exploration floor · [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] ^a-6222fd1cf911
- [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] **has value** ρₜ:T−1 = ∏ₖ₌ₜ^{T−1} π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ); E_b[ρₜ:T−1Gₜ ∣ Sₜ=s] = vπ(s) · definition · equations = 5.3–5.4 · reason = State transition probabilities cancel between the target and behavior trajectory likelihoods. · [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r310|r310]] [[#Evidence r311|r311]] ^a-f7494bc6758e
- [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] **has value** V(s) = (Σₜ∈T(s) ρₜ:T(t)−1 Gₜ)/|T(s)| · definition · equation = 5.5 · visit set = First-visit uses the first occurrence in each episode and every-visit uses all occurrences. · [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] ^a-9db88e704668
- [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] **has value** V(s) = (Σₜ∈T(s) ρₜ:T(t)−1 Gₜ)/(Σₜ∈T(s) ρₜ:T(t)−1) · definition · equation = 5.6 · zero denominator = Estimate zero · bias = Ordinary first-visit is unbiased. Weighted first-visit bias tends to zero. · variance = The weighted estimate's variance tends to zero when returns are bounded, even if the ratios have infinite variance. · [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r334|r334]] ^a-d1cef0aabb00
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** For a single state and action with self-transition probability p, unit reward per step, and γ=1, calculate the first-visit and every-visit estimates after observing one episode of ten steps. · description · exercise = 5.5 · [[#Evidence r333|r333]] ^a-f3ef3fcb9497
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **has value** For player 13 with usable ace versus dealer 2, the target policy sticks at 20 or 21 and has estimated value −0.27726. The behavior samples hit and stick with equal probability. Both methods learned from 10,000 episodes across 100 runs. Weighted sampling had lower early mean squared error. · illustration · example = 5.4 · figure = 5.3 · [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r351|r351]] ^a-f8ed39e169fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-importance-variance-counterexample|Infinite-variance importance-sampling example]] **has value** At the single nonterminal state, right terminates at reward 0 and left returns to the state with probability .9 at reward 0 or terminates with probability .1 at reward +1. The target always chooses left, the behavior chooses either action equally, γ=1, and true value is 1. Figure 5.4 shows ten unstable ordinary runs after millions of episodes. Weighted estimates equal 1 after the first episode that ends with left. · illustration · example = 5.5 · figure = 5.4 · [[#Evidence r350|r350]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r390|r390]] ^a-e8bcf337d4c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-importance-weight-variance|Importance weight variance]] **has value** Var[X] = E[X²] − E[X]²; E_b[(ρG)²] = 0.2 Σₖ₌₀^∞1.8ᵏ = ∞ · definition · derivation = Only all-left paths contribute. For k loops and one terminal left, probability is (0.5)^(k+1)·0.9^k·0.1 and squared weight is 2^(2k+2). · [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r432|r432]] ^a-284de4e7d2d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Convert ordinary and weighted estimators to action values, explain the briefly increasing weighted error in Figure 5.3, and determine whether the counterexample still has infinite variance using every-visit MC. · description · exercises = 5.6–5.8 · [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r431|r431]] ^a-e6ebb5f5e5d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-weighted-importance-sampling|Incremental weighted importance sampling]] **has value** Vₙ = (Σₖ₌₁^{n−1} WₖGₖ)/(Σₖ₌₁^{n−1} Wₖ); Cₙ = Σₖ₌₁ⁿ Wₖ; Vₙ₊₁ = Vₙ + (Wₙ/Cₙ)(Gₙ−Vₙ) · definition · equations = 5.7–5.8 · initialization = C₀=0 and V₁ arbitrary. · [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r457|r457]] ^a-d649c61688b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Implement incremental every-visit MC and derive the incremental weighted update from the weighted-mean definition. · description · exercises = 5.9–5.10 · [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] ^a-94e1c19f3b8e
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-prediction|Off-policy Monte Carlo prediction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-weighted-importance-sampling|Incremental weighted importance sampling]] · description · [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r472|r472]] ^a-a284ce51c5e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-prediction|Off-policy Monte Carlo prediction]] **has value** Choose a behavior policy covering π, generate an episode, initialize G=0 and W=1, sweep backward while W≠0, update G, add W to the pair’s cumulative weight C, move Q toward return G by W/C, and multiply W by π(Aₜ∣Sₜ)/b(Aₜ∣Sₜ). · description · listing = Off-policy MC prediction · [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r472|r472]] ^a-41eff4f8e4e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-control|Off-policy Monte Carlo control]] **has value** Update Q with the weighted return in reverse order and change π(Sₜ) to a consistently tie-broken greedy action. Break if Aₜ differs from it; otherwise W←W/b(Aₜ∣Sₜ). Only the episode tail that agrees with the target policy can be used. · description · listing = Off-policy MC control · [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r485|r485]] ^a-9e25e55ec033
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Explain why the control algorithm divides W by the behavior probability alone. · description · exercise = 5.11 · [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] ^a-874d8be563ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-racetrack|Racetrack task]] **has value** Minimize steps to cross the finish from a random starting cell at zero velocity. The nine actions change each velocity component by −1, 0 or 1. Each component must remain between 0 and 4 and both may be zero only at the starting line. Each step costs −1. A nonfinish boundary hit resets to a random start cell at zero velocity. Both intended velocity increments are replaced by zero with probability .1. Show learned-policy trajectories with that noise disabled. · illustration · exercise = 5.12 · figure = 5.5 · [[#Evidence r484|r484]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r506|r506]] ^a-2ae9e2da97c8
- [[AI Engineer - Knowledge Graph/Graph/Entities/discounting-aware-importance-sampling|Discounting-aware importance sampling]] **has value** For a 100-step episode with γ=0, the return is the first reward. Ratios after the first action needlessly contribute variance while preserving expectation. · description · example = Early reward with a long later trajectory · [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] ^a-ab23c48dc65b
- [[AI Engineer - Knowledge Graph/Graph/Entities/discounting-aware-importance-sampling|Discounting-aware importance sampling]] **has value** Gₜ = (1−γ)Σₕ₌ₜ₊₁^{T−1} γ^{h−t−1} Ḡₜ:ₕ + γ^{T−t−1}Ḡₜ:T, where Ḡₜ:ₕ = Σₖ₌ₜ₊₁ʰ Rₖ · definition · scope = Return decomposition · [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] [[#Evidence r520|r520]] [[#Evidence r521|r521]] [[#Evidence r522|r522]] ^a-65b6e2571f4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/discounting-aware-importance-sampling|Discounting-aware importance sampling]] **has value** Weight each flat partial return ending at h by the ratio through action h−1 and its discount coefficient. Divide the resulting sum by the visit count for ordinary sampling or by the sum of the coefficient-weighted ratios for weighted sampling. At γ=1 these recover the original estimators. · description · equations = 5.9–5.10 · [[#Evidence r523|r523]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] [[#Evidence r527|r527]] [[#Evidence r528|r528]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r531|r531]] [[#Evidence r532|r532]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] [[#Evidence r535|r535]] [[#Evidence r536|r536]] [[#Evidence r537|r537]] [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] [[#Evidence r542|r542]] [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] [[#Evidence r548|r548]] ^a-2451abc9c3b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/per-decision-importance-sampling|Per-decision importance sampling]] **has value** E_b[π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ) ∣ Sₖ] = 1; E_b[ρₜ:T−1Rₜ₊ₖ] = E_b[ρₜ:t+k−1 Rₜ₊ₖ] · definition · equations = 5.11–5.14 · idea = Condition away ratios after the actions that produced the reward. · [[#Evidence r551|r551]] [[#Evidence r552|r552]] [[#Evidence r553|r553]] [[#Evidence r554|r554]] [[#Evidence r555|r555]] [[#Evidence r556|r556]] [[#Evidence r557|r557]] [[#Evidence r558|r558]] [[#Evidence r559|r559]] [[#Evidence r560|r560]] [[#Evidence r561|r561]] [[#Evidence r562|r562]] [[#Evidence r563|r563]] [[#Evidence r564|r564]] [[#Evidence r565|r565]] [[#Evidence r566|r566]] [[#Evidence r567|r567]] [[#Evidence r568|r568]] [[#Evidence r569|r569]] [[#Evidence r570|r570]] [[#Evidence r571|r571]] [[#Evidence r572|r572]] [[#Evidence r573|r573]] [[#Evidence r574|r574]] [[#Evidence r575|r575]] [[#Evidence r576|r576]] [[#Evidence r577|r577]] [[#Evidence r578|r578]] [[#Evidence r579|r579]] [[#Evidence r580|r580]] [[#Evidence r581|r581]] [[#Evidence r582|r582]] [[#Evidence r583|r583]] [[#Evidence r584|r584]] [[#Evidence r585|r585]] [[#Evidence r586|r586]] [[#Evidence r587|r587]] [[#Evidence r591|r591]] ^a-1abc03a25e85
- [[AI Engineer - Knowledge Graph/Graph/Entities/per-decision-importance-sampling|Per-decision importance sampling]] **has value** G̃ₜ = Σₖ₌₁^{T−t} γ^{k−1}ρₜ:t+k−1 Rₜ₊ₖ; V(s) = |T(s)|⁻¹ Σₜ∈T(s) G̃ₜ · definition · equation = 5.15 · [[#Evidence r588|r588]] [[#Evidence r589|r589]] [[#Evidence r590|r590]] [[#Evidence r593|r593]] [[#Evidence r594|r594]] [[#Evidence r595|r595]] [[#Evidence r596|r596]] [[#Evidence r597|r597]] [[#Evidence r598|r598]] [[#Evidence r599|r599]] [[#Evidence r607|r607]] ^a-96f4079de8bf
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Derive cancellation of the later factors and modify the control algorithm to use a truncated weighted estimator of action values. · description · exercises = 5.13–5.14 · [[#Evidence r600|r600]] [[#Evidence r601|r601]] ^a-b8267cbc3654
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-history|Monte Carlo chapter historical notes]] **has value** The notes trace the term Monte Carlo to 1940s Los Alamos, the two visit conventions to Singh and Sutton (1996), blackjack to Widrow, Gupta, and Maitra (1973), and evaluation as solving linear equations to Barto and Duff (1994) with Curtiss (1954). · reported · record = Chapter 5 bibliography · [[#Evidence r614|r614]] [[#Evidence r615|r615]] [[#Evidence r616|r616]] [[#Evidence r619|r619]] ^a-808ef63498ca
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-history|Monte Carlo chapter historical notes]] **has value** The 1998 edition introduced Monte Carlo ES. The notes connect off-policy estimation to intervention and counterfactuals, document the names normalized importance sampling and estimation policy, and credit Precup, Sutton, and Singh (2000) with per-decision importance sampling. · reported · record = Sections 5.3–5.9 bibliography · [[#Evidence r620|r620]] [[#Evidence r621|r621]] [[#Evidence r622|r622]] [[#Evidence r623|r623]] [[#Evidence r624|r624]] [[#Evidence r625|r625]] [[#Evidence r626|r626]] [[#Evidence r627|r627]] [[#Evidence r628|r628]] ^a-1f96ae0a87ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] **has value** Define T(s,a), derive first- and every-visit ordinary and weighted estimators for Q(s,a), and compare their required importance adjustment to estimating V(s). · description · exercise = 5.15 · [[#Evidence r629|r629]] [[#Evidence r630|r630]] ^a-d1c758a037be
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-blackjack|Sutton and Barto blackjack examples]] **has value** The model counts 200 nonterminal states, using ten player totals from 12 through 21, ten dealer-card values, and two usable-ace possibilities. · illustration · example = 5.1 · [[#Evidence r22|r22]] [[#Evidence r25|r25]] ^a-251b6502d54e
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **has value** Off-policy learning evaluates or improves a target policy using data generated by a separate behavior policy. · definition · [[#Evidence r286|r286]] ^a-4468766e56fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-control|Off-policy Monte Carlo control]] **has value** The behavior policy is soft so all actions remain available for exploration as the target becomes greedy. · description · condition = Every state–action probability is positive. · [[#Evidence r470|r470]] ^a-f2492ab8aecd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-monte-carlo-chapter|Sutton and Barto Chapter 5 on Monte Carlo methods]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mc-exercises|Monte Carlo exercises]] · description · [[#Evidence r41|r41]] [[#Evidence r601|r601]] ^a-82f5b05065d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-monte-carlo-prediction|Off-policy Monte Carlo prediction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[#Evidence r459|r459]] [[#Evidence r464|r464]] ^a-0c8c509937a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/weighted-importance-sampling|Weighted importance sampling]] · description · [[#Evidence r336|r336]] [[#Evidence r349|r349]] ^a-1d3882dc5546
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-blackjack|Off-policy blackjack state experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/ordinary-importance-sampling|Ordinary importance sampling]] · description · [[#Evidence r336|r336]] [[#Evidence r340|r340]] ^a-65957b9150bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-importance-variance-counterexample|Infinite-variance importance-sampling example]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-importance-weight-variance|Importance weight variance]] · description · [[#Evidence r377|r377]] [[#Evidence r421|r421]] ^a-83b11a79f254

## Coverage

- r01 · Raw 5–7 · PDF page 113 · book page 91 · b01 · [[#Evidence r01|evidence]] for [[#^a-2a0c68357e29|a-2a0c68357e29]]
- r02 · Raw 11–13 · PDF page 113 · book page 91 · b02 · navigation · Section or chapter heading.
- r03 · Raw 17–29 · PDF page 113 · book page 91 · b03 · [[#Evidence r03|evidence]] for [[#^a-2a0c68357e29|a-2a0c68357e29]]
- r04 · Raw 33–44 · PDF page 113 · book page 91 · b04 · [[#Evidence r04|evidence]] for [[#^a-1bbf077c80fa|a-1bbf077c80fa]] [[#^a-953051ac8269|a-953051ac8269]]
- r05 · Raw 48–57 · PDF page 113 · book page 91 · b05 · [[#Evidence r05|evidence]] for [[#^a-1bbf077c80fa|a-1bbf077c80fa]]
- r06 · Raw 61–64 · PDF page 114 · book page 92 · b01 · navigation · Running heading or folio retained at its original page.
- r07 · Raw 68–77 · PDF page 114 · book page 92 · b02 · [[#Evidence r07|evidence]] for [[#^a-1bbf077c80fa|a-1bbf077c80fa]]
- r08 · Raw 81–84 · PDF page 114 · book page 92 · b03 · [[#Evidence r08|evidence]] for [[#^a-1bbf077c80fa|a-1bbf077c80fa]]
- r09 · Raw 88–90 · PDF page 114 · book page 92 · b04 · [[#Evidence r09|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r10 · Raw 94–100 · PDF page 114 · book page 92 · b05 · [[#Evidence r10|evidence]] for [[#^a-1bbf077c80fa|a-1bbf077c80fa]] [[#^a-0ecfe5bf423b|a-0ecfe5bf423b]] [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r11 · Raw 104–117 · PDF page 114 · book page 92 · b06 · [[#Evidence r11|evidence]] for [[#^a-0ecfe5bf423b|a-0ecfe5bf423b]] [[#^a-b92428a5b4cd|a-b92428a5b4cd]] [[#^a-f674c0a3bdfd|a-f674c0a3bdfd]] [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r12 · Raw 121–123 · PDF page 114 · book page 92 · b07 · [[#Evidence r12|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r13 · Raw 127–130 · PDF page 114 · book page 92 · b08 · [[#Evidence r13|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r14 · Raw 134–137 · PDF page 114 · book page 92 · b09 · [[#Evidence r14|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r15 · Raw 141–143 · PDF page 114 · book page 92 · b10 · [[#Evidence r15|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r16 · Raw 147–151 · PDF page 114 · book page 92 · b11 · [[#Evidence r16|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r17 · Raw 155–158 · PDF page 114 · book page 92 · b12 · [[#Evidence r17|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r18 · Raw 162–165 · PDF page 114 · book page 92 · b13 · [[#Evidence r18|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r19 · Raw 169–169 · PDF page 114 · book page 92 · visual evidence · [[#Evidence r19|evidence]] for [[#^a-a299c0c438b8|a-a299c0c438b8]]
- r20 · Raw 173–176 · PDF page 115 · book page 93 · b01 · navigation · Running heading or folio retained at its original page.
- r21 · Raw 180–189 · PDF page 115 · book page 93 · b02 · [[#Evidence r21|evidence]] for [[#^a-b92428a5b4cd|a-b92428a5b4cd]] [[#^a-f674c0a3bdfd|a-f674c0a3bdfd]]
- r22 · Raw 193–195 · PDF page 115 · book page 93 · b03 · [[#Evidence r22|evidence]] for [[#^a-251b6502d54e|a-251b6502d54e]]
- r23 · Raw 199–213 · PDF page 115 · book page 93 · b04 · [[#Evidence r23|evidence]] for [[#^a-9d3807956e06|a-9d3807956e06]]
- r24 · Raw 217–230 · PDF page 115 · book page 93 · b05 · [[#Evidence r24|evidence]] for [[#^a-9d3807956e06|a-9d3807956e06]]
- r25 · Raw 234–236 · PDF page 115 · book page 93 · b06 · [[#Evidence r25|evidence]] for [[#^a-251b6502d54e|a-251b6502d54e]]
- r26 · Raw 240–248 · PDF page 115 · book page 93 · b07 · [[#Evidence r26|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r27 · Raw 252–252 · PDF page 115 · book page 93 · visual evidence · [[#Evidence r27|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r28 · Raw 256–259 · PDF page 116 · book page 94 · b01 · navigation · Running heading or folio retained at its original page.
- r29 · Raw 263–266 · PDF page 116 · book page 94 · b02 · [[#Evidence r29|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r30 · Raw 270–272 · PDF page 116 · book page 94 · b03 · [[#Evidence r30|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r31 · Raw 276–278 · PDF page 116 · book page 94 · b04 · [[#Evidence r31|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r32 · Raw 282–284 · PDF page 116 · book page 94 · b05 · [[#Evidence r32|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r33 · Raw 288–290 · PDF page 116 · book page 94 · b06 · [[#Evidence r33|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r34 · Raw 294–296 · PDF page 116 · book page 94 · b07 · [[#Evidence r34|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r35 · Raw 300–303 · PDF page 116 · book page 94 · b08 · [[#Evidence r35|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r36 · Raw 307–309 · PDF page 116 · book page 94 · b09 · [[#Evidence r36|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r37 · Raw 313–315 · PDF page 116 · book page 94 · b10 · [[#Evidence r37|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r38 · Raw 319–321 · PDF page 116 · book page 94 · b11 · [[#Evidence r38|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r39 · Raw 325–329 · PDF page 116 · book page 94 · b12 · [[#Evidence r39|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r40 · Raw 333–336 · PDF page 116 · book page 94 · b13 · [[#Evidence r40|evidence]] for [[#^a-9d3807956e06|a-9d3807956e06]] [[#^a-590e97b655e8|a-590e97b655e8]]
- r41 · Raw 340–346 · PDF page 116 · book page 94 · b14 · [[#Evidence r41|evidence]] for [[#^a-e484cdc1588c|a-e484cdc1588c]] [[#^a-82f5b05065d0|a-82f5b05065d0]]
- r42 · Raw 350–352 · PDF page 116 · book page 94 · b15 · [[#Evidence r42|evidence]] for [[#^a-e484cdc1588c|a-e484cdc1588c]]
- r43 · Raw 356–359 · PDF page 116 · book page 94 · b16 · [[#Evidence r43|evidence]] for [[#^a-e484cdc1588c|a-e484cdc1588c]]
- r44 · Raw 363–370 · PDF page 116 · book page 94 · b17 · [[#Evidence r44|evidence]] for [[#^a-9d3807956e06|a-9d3807956e06]]
- r45 · Raw 374–380 · PDF page 116 · book page 94 · b18 · [[#Evidence r45|evidence]] for [[#^a-9d3807956e06|a-9d3807956e06]]
- r46 · Raw 384–390 · PDF page 116 · book page 94 · b19 · [[#Evidence r46|evidence]] for [[#^a-2dade3ffe451|a-2dade3ffe451]]
- r47 · Raw 394–394 · PDF page 116 · book page 94 · visual evidence · [[#Evidence r47|evidence]] for [[#^a-590e97b655e8|a-590e97b655e8]]
- r48 · Raw 398–401 · PDF page 117 · book page 95 · b01 · navigation · Running heading or folio retained at its original page.
- r49 · Raw 405–412 · PDF page 117 · book page 95 · b02 · [[#Evidence r49|evidence]] for [[#^a-953051ac8269|a-953051ac8269]] [[#^a-0ecfe5bf423b|a-0ecfe5bf423b]]
- r50 · Raw 416–421 · PDF page 117 · book page 95 · b03 · [[#Evidence r50|evidence]] for [[#^a-2dade3ffe451|a-2dade3ffe451]]
- r51 · Raw 425–433 · PDF page 117 · book page 95 · b04 · [[#Evidence r51|evidence]] for [[#^a-2dade3ffe451|a-2dade3ffe451]]
- r52 · Raw 437–439 · PDF page 117 · book page 95 · b05 · [[#Evidence r52|evidence]] for [[#^a-afd24b61c45d|a-afd24b61c45d]]
- r53 · Raw 443–447 · PDF page 117 · book page 95 · b06 · [[#Evidence r53|evidence]] for [[#^a-afd24b61c45d|a-afd24b61c45d]]
- r54 · Raw 451–473 · PDF page 117 · book page 95 · b07 · [[#Evidence r54|evidence]] for [[#^a-92152336cea0|a-92152336cea0]] [[#^a-4442bab9af78|a-4442bab9af78]]
- r55 · Raw 477–485 · PDF page 117 · book page 95 · b08 · [[#Evidence r55|evidence]] for [[#^a-171ec72cab06|a-171ec72cab06]]
- r56 · Raw 489–489 · PDF page 117 · book page 95 · visual evidence · [[#Evidence r56|evidence]] for [[#^a-afd24b61c45d|a-afd24b61c45d]]
- r57 · Raw 493–496 · PDF page 118 · book page 96 · b01 · navigation · Running heading or folio retained at its original page.
- r58 · Raw 500–505 · PDF page 118 · book page 96 · b02 · [[#Evidence r58|evidence]] for [[#^a-171ec72cab06|a-171ec72cab06]]
- r59 · Raw 509–512 · PDF page 118 · book page 96 · b03 · [[#Evidence r59|evidence]] for [[#^a-b7e2fd01db55|a-b7e2fd01db55]]
- r60 · Raw 516–525 · PDF page 118 · book page 96 · b04 · [[#Evidence r60|evidence]] for [[#^a-b7e2fd01db55|a-b7e2fd01db55]]
- r61 · Raw 529–541 · PDF page 118 · book page 96 · b05 · [[#Evidence r61|evidence]] for [[#^a-b7e2fd01db55|a-b7e2fd01db55]]
- r62 · Raw 545–553 · PDF page 118 · book page 96 · b06 · [[#Evidence r62|evidence]] for [[#^a-2777d71520a7|a-2777d71520a7]]
- r63 · Raw 557–565 · PDF page 118 · book page 96 · b07 · [[#Evidence r63|evidence]] for [[#^a-2777d71520a7|a-2777d71520a7]]
- r64 · Raw 569–574 · PDF page 118 · book page 96 · b08 · [[#Evidence r64|evidence]] for [[#^a-2777d71520a7|a-2777d71520a7]]
- r65 · Raw 578–578 · PDF page 118 · book page 96 · visual evidence · restatement · The page drawings are print decoration associated with the preserved notes and page layout.
- r66 · Raw 582–585 · PDF page 119 · book page 97 · b01 · navigation · Running heading or folio retained at its original page.
- r67 · Raw 589–594 · PDF page 119 · book page 97 · b02 · [[#Evidence r67|evidence]] for [[#^a-b7e2fd01db55|a-b7e2fd01db55]]
- r68 · Raw 598–601 · PDF page 119 · book page 97 · b03 · [[#Evidence r68|evidence]] for [[#^a-fd603d771227|a-fd603d771227]]
- r69 · Raw 605–608 · PDF page 119 · book page 97 · b04 · [[#Evidence r69|evidence]] for [[#^a-e1650fd1ca82|a-e1650fd1ca82]]
- r70 · Raw 612–614 · PDF page 119 · book page 97 · b05 · [[#Evidence r70|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r71 · Raw 618–621 · PDF page 119 · book page 97 · b06 · [[#Evidence r71|evidence]] for [[#^a-e1650fd1ca82|a-e1650fd1ca82]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r72 · Raw 625–627 · PDF page 119 · book page 97 · b07 · [[#Evidence r72|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r73 · Raw 631–633 · PDF page 119 · book page 97 · b08 · [[#Evidence r73|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r74 · Raw 637–640 · PDF page 119 · book page 97 · b09 · [[#Evidence r74|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r75 · Raw 644–646 · PDF page 119 · book page 97 · b10 · [[#Evidence r75|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r76 · Raw 650–652 · PDF page 119 · book page 97 · b11 · [[#Evidence r76|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r77 · Raw 656–666 · PDF page 119 · book page 97 · b12 · [[#Evidence r77|evidence]] for [[#^a-e1650fd1ca82|a-e1650fd1ca82]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r78 · Raw 670–676 · PDF page 119 · book page 97 · b13 · [[#Evidence r78|evidence]] for [[#^a-0aa14a4ccc71|a-0aa14a4ccc71]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r79 · Raw 680–682 · PDF page 119 · book page 97 · b14 · [[#Evidence r79|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r80 · Raw 686–689 · PDF page 119 · book page 97 · b15 · [[#Evidence r80|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r81 · Raw 693–696 · PDF page 119 · book page 97 · b16 · [[#Evidence r81|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r82 · Raw 700–703 · PDF page 119 · book page 97 · b17 · [[#Evidence r82|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r83 · Raw 707–710 · PDF page 119 · book page 97 · b18 · [[#Evidence r83|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r84 · Raw 714–717 · PDF page 119 · book page 97 · b19 · [[#Evidence r84|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r85 · Raw 721–724 · PDF page 119 · book page 97 · b20 · [[#Evidence r85|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r86 · Raw 728–731 · PDF page 119 · book page 97 · b21 · [[#Evidence r86|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r87 · Raw 735–737 · PDF page 119 · book page 97 · b22 · [[#Evidence r87|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r88 · Raw 741–744 · PDF page 119 · book page 97 · b23 · [[#Evidence r88|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r89 · Raw 748–757 · PDF page 119 · book page 97 · b24 · [[#Evidence r89|evidence]] for [[#^a-0aa14a4ccc71|a-0aa14a4ccc71]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r90 · Raw 761–767 · PDF page 119 · book page 97 · b25 · [[#Evidence r90|evidence]] for [[#^a-575ba4c9342c|a-575ba4c9342c]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r91 · Raw 771–773 · PDF page 119 · book page 97 · b26 · [[#Evidence r91|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r92 · Raw 777–781 · PDF page 119 · book page 97 · b27 · [[#Evidence r92|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r93 · Raw 785–788 · PDF page 119 · book page 97 · b28 · [[#Evidence r93|evidence]] for [[#^a-575ba4c9342c|a-575ba4c9342c]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r94 · Raw 792–792 · PDF page 119 · book page 97 · visual evidence · [[#Evidence r94|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r95 · Raw 796–799 · PDF page 120 · book page 98 · b01 · navigation · Running heading or folio retained at its original page.
- r96 · Raw 803–805 · PDF page 120 · book page 98 · b02 · [[#Evidence r96|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r97 · Raw 809–813 · PDF page 120 · book page 98 · b03 · [[#Evidence r97|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r98 · Raw 817–820 · PDF page 120 · book page 98 · b04 · [[#Evidence r98|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r99 · Raw 824–827 · PDF page 120 · book page 98 · b05 · [[#Evidence r99|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r100 · Raw 831–834 · PDF page 120 · book page 98 · b06 · [[#Evidence r100|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r101 · Raw 838–841 · PDF page 120 · book page 98 · b07 · [[#Evidence r101|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r102 · Raw 845–848 · PDF page 120 · book page 98 · b08 · [[#Evidence r102|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r103 · Raw 852–858 · PDF page 120 · book page 98 · b09 · [[#Evidence r103|evidence]] for [[#^a-e1650fd1ca82|a-e1650fd1ca82]] [[#^a-7e7281da2629|a-7e7281da2629]] [[#^a-903f1e726373|a-903f1e726373]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]] [[#^a-227cad45656b|a-227cad45656b]]
- r104 · Raw 862–868 · PDF page 120 · book page 98 · b10 · [[#Evidence r104|evidence]] for [[#^a-e1650fd1ca82|a-e1650fd1ca82]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r105 · Raw 872–884 · PDF page 120 · book page 98 · b11 · [[#Evidence r105|evidence]] for [[#^a-e1650fd1ca82|a-e1650fd1ca82]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r106 · Raw 888–894 · PDF page 120 · book page 98 · b12 · [[#Evidence r106|evidence]] for [[#^a-0aa14a4ccc71|a-0aa14a4ccc71]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r107 · Raw 898–903 · PDF page 120 · book page 98 · b13 · [[#Evidence r107|evidence]] for [[#^a-0aa14a4ccc71|a-0aa14a4ccc71]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r108 · Raw 907–913 · PDF page 120 · book page 98 · b14 · [[#Evidence r108|evidence]] for [[#^a-0aa14a4ccc71|a-0aa14a4ccc71]] [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r109 · Raw 917–919 · PDF page 120 · book page 98 · b15 · [[#Evidence r109|evidence]] for [[#^a-1ebcd0538e6b|a-1ebcd0538e6b]]
- r110 · Raw 923–923 · PDF page 120 · book page 98 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r111 · Raw 927–930 · PDF page 121 · book page 99 · b01 · navigation · Running heading or folio retained at its original page.
- r112 · Raw 934–936 · PDF page 121 · book page 99 · b02 · [[#Evidence r112|evidence]] for [[#^a-3c95477382ac|a-3c95477382ac]]
- r113 · Raw 940–942 · PDF page 121 · book page 99 · b03 · [[#Evidence r113|evidence]] for [[#^a-3c95477382ac|a-3c95477382ac]]
- r114 · Raw 946–950 · PDF page 121 · book page 99 · b04 · [[#Evidence r114|evidence]] for [[#^a-3c95477382ac|a-3c95477382ac]]
- r115 · Raw 954–956 · PDF page 121 · book page 99 · b05 · [[#Evidence r115|evidence]] for [[#^a-3c95477382ac|a-3c95477382ac]]
- r116 · Raw 960–965 · PDF page 121 · book page 99 · b06 · [[#Evidence r116|evidence]] for [[#^a-d9803593247f|a-d9803593247f]] [[#^a-d446f428a1b8|a-d446f428a1b8]] [[#^a-21e6306926ef|a-21e6306926ef]] [[#^a-7e7281da2629|a-7e7281da2629]] [[#^a-eeea30989185|a-eeea30989185]] [[#^a-8ed283b4b6a9|a-8ed283b4b6a9]] [[#^a-903f1e726373|a-903f1e726373]] [[#^a-14f19020b0c5|a-14f19020b0c5]] [[#^a-3c95477382ac|a-3c95477382ac]]
- r117 · Raw 969–972 · PDF page 121 · book page 99 · b07 · [[#Evidence r117|evidence]] for [[#^a-3c95477382ac|a-3c95477382ac]]
- r118 · Raw 976–980 · PDF page 121 · book page 99 · b08 · [[#Evidence r118|evidence]] for [[#^a-3c95477382ac|a-3c95477382ac]]
- r119 · Raw 984–986 · PDF page 121 · book page 99 · b09 · [[#Evidence r119|evidence]] for [[#^a-0a8a06a9c7bd|a-0a8a06a9c7bd]]
- r120 · Raw 990–996 · PDF page 121 · book page 99 · b10 · [[#Evidence r120|evidence]] for [[#^a-0a8a06a9c7bd|a-0a8a06a9c7bd]]
- r121 · Raw 1000–1010 · PDF page 121 · book page 99 · b11 · [[#Evidence r121|evidence]] for [[#^a-e1650fd1ca82|a-e1650fd1ca82]] [[#^a-21e6306926ef|a-21e6306926ef]]
- r122 · Raw 1014–1027 · PDF page 121 · book page 99 · b12 · [[#Evidence r122|evidence]] for [[#^a-864ef678cc41|a-864ef678cc41]]
- r123 · Raw 1031–1031 · PDF page 121 · book page 99 · visual evidence · [[#Evidence r123|evidence]] for [[#^a-3c95477382ac|a-3c95477382ac]]
- r124 · Raw 1035–1038 · PDF page 122 · book page 100 · b01 · navigation · Running heading or folio retained at its original page.
- r125 · Raw 1042–1044 · PDF page 122 · book page 100 · b02 · [[#Evidence r125|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r126 · Raw 1048–1050 · PDF page 122 · book page 100 · b03 · [[#Evidence r126|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r127 · Raw 1054–1056 · PDF page 122 · book page 100 · b04 · [[#Evidence r127|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r128 · Raw 1060–1063 · PDF page 122 · book page 100 · b05 · [[#Evidence r128|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r129 · Raw 1067–1069 · PDF page 122 · book page 100 · b06 · [[#Evidence r129|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r130 · Raw 1073–1075 · PDF page 122 · book page 100 · b07 · [[#Evidence r130|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r131 · Raw 1079–1083 · PDF page 122 · book page 100 · b08 · [[#Evidence r131|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r132 · Raw 1087–1089 · PDF page 122 · book page 100 · b09 · [[#Evidence r132|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r133 · Raw 1093–1095 · PDF page 122 · book page 100 · b10 · [[#Evidence r133|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r134 · Raw 1099–1101 · PDF page 122 · book page 100 · b11 · [[#Evidence r134|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r135 · Raw 1105–1107 · PDF page 122 · book page 100 · b12 · [[#Evidence r135|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r136 · Raw 1111–1113 · PDF page 122 · book page 100 · b13 · [[#Evidence r136|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r137 · Raw 1117–1119 · PDF page 122 · book page 100 · b14 · [[#Evidence r137|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r138 · Raw 1123–1125 · PDF page 122 · book page 100 · b15 · [[#Evidence r138|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r139 · Raw 1129–1131 · PDF page 122 · book page 100 · b16 · [[#Evidence r139|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r140 · Raw 1135–1144 · PDF page 122 · book page 100 · b17 · [[#Evidence r140|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r141 · Raw 1148–1150 · PDF page 122 · book page 100 · b18 · [[#Evidence r141|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r142 · Raw 1154–1157 · PDF page 122 · book page 100 · b19 · [[#Evidence r142|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r143 · Raw 1161–1163 · PDF page 122 · book page 100 · b20 · [[#Evidence r143|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r144 · Raw 1167–1169 · PDF page 122 · book page 100 · b21 · [[#Evidence r144|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r145 · Raw 1173–1175 · PDF page 122 · book page 100 · b22 · [[#Evidence r145|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r146 · Raw 1179–1182 · PDF page 122 · book page 100 · b23 · [[#Evidence r146|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r147 · Raw 1186–1188 · PDF page 122 · book page 100 · b24 · [[#Evidence r147|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r148 · Raw 1192–1194 · PDF page 122 · book page 100 · b25 · [[#Evidence r148|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r149 · Raw 1198–1200 · PDF page 122 · book page 100 · b26 · [[#Evidence r149|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r150 · Raw 1204–1207 · PDF page 122 · book page 100 · b27 · [[#Evidence r150|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r151 · Raw 1211–1213 · PDF page 122 · book page 100 · b28 · [[#Evidence r151|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r152 · Raw 1217–1219 · PDF page 122 · book page 100 · b29 · [[#Evidence r152|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r153 · Raw 1223–1225 · PDF page 122 · book page 100 · b30 · [[#Evidence r153|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r154 · Raw 1229–1232 · PDF page 122 · book page 100 · b31 · [[#Evidence r154|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r155 · Raw 1236–1238 · PDF page 122 · book page 100 · b32 · [[#Evidence r155|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r156 · Raw 1242–1244 · PDF page 122 · book page 100 · b33 · [[#Evidence r156|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r157 · Raw 1248–1250 · PDF page 122 · book page 100 · b34 · [[#Evidence r157|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r158 · Raw 1254–1256 · PDF page 122 · book page 100 · b35 · [[#Evidence r158|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r159 · Raw 1260–1262 · PDF page 122 · book page 100 · b36 · [[#Evidence r159|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r160 · Raw 1266–1275 · PDF page 122 · book page 100 · b37 · [[#Evidence r160|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r161 · Raw 1279–1281 · PDF page 122 · book page 100 · b38 · [[#Evidence r161|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r162 · Raw 1285–1288 · PDF page 122 · book page 100 · b39 · [[#Evidence r162|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r163 · Raw 1292–1294 · PDF page 122 · book page 100 · b40 · [[#Evidence r163|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r164 · Raw 1298–1300 · PDF page 122 · book page 100 · b41 · [[#Evidence r164|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r165 · Raw 1304–1306 · PDF page 122 · book page 100 · b42 · [[#Evidence r165|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r166 · Raw 1310–1312 · PDF page 122 · book page 100 · b43 · [[#Evidence r166|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r167 · Raw 1316–1318 · PDF page 122 · book page 100 · b44 · [[#Evidence r167|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r168 · Raw 1322–1324 · PDF page 122 · book page 100 · b45 · [[#Evidence r168|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r169 · Raw 1328–1331 · PDF page 122 · book page 100 · b46 · [[#Evidence r169|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r170 · Raw 1335–1337 · PDF page 122 · book page 100 · b47 · [[#Evidence r170|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r171 · Raw 1341–1345 · PDF page 122 · book page 100 · b48 · [[#Evidence r171|evidence]] for [[#^a-864ef678cc41|a-864ef678cc41]] [[#^a-a5e94786df36|a-a5e94786df36]]
- r172 · Raw 1349–1352 · PDF page 122 · book page 100 · b49 · [[#Evidence r172|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]]
- r173 · Raw 1356–1366 · PDF page 122 · book page 100 · b50 · [[#Evidence r173|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]]
- r174 · Raw 1370–1388 · PDF page 122 · book page 100 · b51 · [[#Evidence r174|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]]
- r175 · Raw 1392–1392 · PDF page 122 · book page 100 · visual evidence · [[#Evidence r175|evidence]] for [[#^a-a5e94786df36|a-a5e94786df36]]
- r176 · Raw 1396–1399 · PDF page 123 · book page 101 · b01 · navigation · Running heading or folio retained at its original page.
- r177 · Raw 1403–1411 · PDF page 123 · book page 101 · b02 · [[#Evidence r177|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]]
- r178 · Raw 1415–1418 · PDF page 123 · book page 101 · b03 · [[#Evidence r178|evidence]] for [[#^a-575ba4c9342c|a-575ba4c9342c]]
- r179 · Raw 1422–1424 · PDF page 123 · book page 101 · b04 · [[#Evidence r179|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r180 · Raw 1428–1431 · PDF page 123 · book page 101 · b05 · [[#Evidence r180|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]] [[#^a-cafb4d329748|a-cafb4d329748]]
- r181 · Raw 1435–1439 · PDF page 123 · book page 101 · b06 · [[#Evidence r181|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r182 · Raw 1443–1445 · PDF page 123 · book page 101 · b07 · [[#Evidence r182|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r183 · Raw 1449–1453 · PDF page 123 · book page 101 · b08 · [[#Evidence r183|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r184 · Raw 1457–1460 · PDF page 123 · book page 101 · b09 · [[#Evidence r184|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r185 · Raw 1464–1470 · PDF page 123 · book page 101 · b10 · [[#Evidence r185|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r186 · Raw 1474–1477 · PDF page 123 · book page 101 · b11 · [[#Evidence r186|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r187 · Raw 1481–1483 · PDF page 123 · book page 101 · b12 · [[#Evidence r187|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r188 · Raw 1487–1489 · PDF page 123 · book page 101 · b13 · [[#Evidence r188|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r189 · Raw 1493–1496 · PDF page 123 · book page 101 · b14 · [[#Evidence r189|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r190 · Raw 1500–1504 · PDF page 123 · book page 101 · b15 · [[#Evidence r190|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]] [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r191 · Raw 1508–1510 · PDF page 123 · book page 101 · b16 · [[#Evidence r191|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r192 · Raw 1514–1516 · PDF page 123 · book page 101 · b17 · [[#Evidence r192|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r193 · Raw 1520–1522 · PDF page 123 · book page 101 · b18 · [[#Evidence r193|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r194 · Raw 1526–1528 · PDF page 123 · book page 101 · b19 · [[#Evidence r194|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r195 · Raw 1532–1536 · PDF page 123 · book page 101 · b20 · [[#Evidence r195|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r196 · Raw 1540–1542 · PDF page 123 · book page 101 · b21 · [[#Evidence r196|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r197 · Raw 1546–1548 · PDF page 123 · book page 101 · b22 · [[#Evidence r197|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r198 · Raw 1552–1556 · PDF page 123 · book page 101 · b23 · [[#Evidence r198|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r199 · Raw 1560–1562 · PDF page 123 · book page 101 · b24 · [[#Evidence r199|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r200 · Raw 1566–1568 · PDF page 123 · book page 101 · b25 · [[#Evidence r200|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r201 · Raw 1572–1574 · PDF page 123 · book page 101 · b26 · [[#Evidence r201|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r202 · Raw 1578–1580 · PDF page 123 · book page 101 · b27 · [[#Evidence r202|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r203 · Raw 1584–1588 · PDF page 123 · book page 101 · b28 · [[#Evidence r203|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r204 · Raw 1592–1598 · PDF page 123 · book page 101 · b29 · [[#Evidence r204|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r205 · Raw 1602–1604 · PDF page 123 · book page 101 · b30 · [[#Evidence r205|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r206 · Raw 1608–1610 · PDF page 123 · book page 101 · b31 · [[#Evidence r206|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r207 · Raw 1614–1614 · PDF page 123 · book page 101 · visual evidence · [[#Evidence r207|evidence]] for [[#^a-cafb4d329748|a-cafb4d329748]]
- r208 · Raw 1618–1621 · PDF page 124 · book page 102 · b01 · navigation · Running heading or folio retained at its original page.
- r209 · Raw 1625–1627 · PDF page 124 · book page 102 · b02 · [[#Evidence r209|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r210 · Raw 1631–1633 · PDF page 124 · book page 102 · b03 · [[#Evidence r210|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r211 · Raw 1637–1639 · PDF page 124 · book page 102 · b04 · [[#Evidence r211|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r212 · Raw 1643–1645 · PDF page 124 · book page 102 · b05 · [[#Evidence r212|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r213 · Raw 1649–1651 · PDF page 124 · book page 102 · b06 · [[#Evidence r213|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r214 · Raw 1655–1657 · PDF page 124 · book page 102 · b07 · [[#Evidence r214|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r215 · Raw 1661–1663 · PDF page 124 · book page 102 · b08 · [[#Evidence r215|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r216 · Raw 1667–1671 · PDF page 124 · book page 102 · b09 · [[#Evidence r216|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r217 · Raw 1675–1679 · PDF page 124 · book page 102 · b10 · [[#Evidence r217|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r218 · Raw 1683–1685 · PDF page 124 · book page 102 · b11 · [[#Evidence r218|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r219 · Raw 1689–1691 · PDF page 124 · book page 102 · b12 · [[#Evidence r219|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r220 · Raw 1695–1697 · PDF page 124 · book page 102 · b13 · [[#Evidence r220|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r221 · Raw 1701–1703 · PDF page 124 · book page 102 · b14 · [[#Evidence r221|evidence]] for [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r222 · Raw 1707–1711 · PDF page 124 · book page 102 · b15 · [[#Evidence r222|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]] [[#^a-a166d3492f9a|a-a166d3492f9a]] [[#^a-51d3d5dcfd91|a-51d3d5dcfd91]]
- r223 · Raw 1715–1727 · PDF page 124 · book page 102 · b16 · [[#Evidence r223|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]] [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r224 · Raw 1731–1733 · PDF page 124 · book page 102 · b17 · [[#Evidence r224|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r225 · Raw 1737–1739 · PDF page 124 · book page 102 · b18 · [[#Evidence r225|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r226 · Raw 1743–1745 · PDF page 124 · book page 102 · b19 · [[#Evidence r226|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r227 · Raw 1749–1751 · PDF page 124 · book page 102 · b20 · [[#Evidence r227|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r228 · Raw 1755–1758 · PDF page 124 · book page 102 · b21 · [[#Evidence r228|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r229 · Raw 1762–1764 · PDF page 124 · book page 102 · b22 · [[#Evidence r229|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r230 · Raw 1768–1770 · PDF page 124 · book page 102 · b23 · [[#Evidence r230|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r231 · Raw 1774–1776 · PDF page 124 · book page 102 · b24 · [[#Evidence r231|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r232 · Raw 1780–1782 · PDF page 124 · book page 102 · b25 · [[#Evidence r232|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r233 · Raw 1786–1788 · PDF page 124 · book page 102 · b26 · [[#Evidence r233|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r234 · Raw 1792–1794 · PDF page 124 · book page 102 · b27 · [[#Evidence r234|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r235 · Raw 1798–1800 · PDF page 124 · book page 102 · b28 · [[#Evidence r235|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r236 · Raw 1804–1806 · PDF page 124 · book page 102 · b29 · [[#Evidence r236|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r237 · Raw 1810–1812 · PDF page 124 · book page 102 · b30 · [[#Evidence r237|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r238 · Raw 1816–1818 · PDF page 124 · book page 102 · b31 · [[#Evidence r238|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r239 · Raw 1822–1824 · PDF page 124 · book page 102 · b32 · [[#Evidence r239|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r240 · Raw 1828–1830 · PDF page 124 · book page 102 · b33 · [[#Evidence r240|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r241 · Raw 1834–1836 · PDF page 124 · book page 102 · b34 · [[#Evidence r241|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r242 · Raw 1840–1842 · PDF page 124 · book page 102 · b35 · [[#Evidence r242|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r243 · Raw 1846–1848 · PDF page 124 · book page 102 · b36 · [[#Evidence r243|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r244 · Raw 1852–1854 · PDF page 124 · book page 102 · b37 · [[#Evidence r244|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r245 · Raw 1858–1860 · PDF page 124 · book page 102 · b38 · [[#Evidence r245|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r246 · Raw 1864–1866 · PDF page 124 · book page 102 · b39 · [[#Evidence r246|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r247 · Raw 1870–1872 · PDF page 124 · book page 102 · b40 · [[#Evidence r247|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r248 · Raw 1876–1880 · PDF page 124 · book page 102 · b41 · [[#Evidence r248|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r249 · Raw 1884–1886 · PDF page 124 · book page 102 · b42 · [[#Evidence r249|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r250 · Raw 1890–1892 · PDF page 124 · book page 102 · b43 · [[#Evidence r250|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r251 · Raw 1896–1898 · PDF page 124 · book page 102 · b44 · [[#Evidence r251|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r252 · Raw 1902–1904 · PDF page 124 · book page 102 · b45 · [[#Evidence r252|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r253 · Raw 1908–1910 · PDF page 124 · book page 102 · b46 · [[#Evidence r253|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r254 · Raw 1914–1916 · PDF page 124 · book page 102 · b47 · [[#Evidence r254|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r255 · Raw 1920–1922 · PDF page 124 · book page 102 · b48 · [[#Evidence r255|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r256 · Raw 1926–1928 · PDF page 124 · book page 102 · b49 · [[#Evidence r256|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r257 · Raw 1932–1936 · PDF page 124 · book page 102 · b50 · [[#Evidence r257|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r258 · Raw 1940–1942 · PDF page 124 · book page 102 · b51 · [[#Evidence r258|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r259 · Raw 1946–1951 · PDF page 124 · book page 102 · b52 · [[#Evidence r259|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r260 · Raw 1955–1957 · PDF page 124 · book page 102 · b53 · [[#Evidence r260|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r261 · Raw 1961–1963 · PDF page 124 · book page 102 · b54 · [[#Evidence r261|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r262 · Raw 1967–1969 · PDF page 124 · book page 102 · b55 · [[#Evidence r262|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r263 · Raw 1973–1976 · PDF page 124 · book page 102 · b56 · [[#Evidence r263|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r264 · Raw 1980–1982 · PDF page 124 · book page 102 · b57 · [[#Evidence r264|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r265 · Raw 1986–1988 · PDF page 124 · book page 102 · b58 · [[#Evidence r265|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r266 · Raw 1992–1994 · PDF page 124 · book page 102 · b59 · [[#Evidence r266|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r267 · Raw 1998–2000 · PDF page 124 · book page 102 · b60 · [[#Evidence r267|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r268 · Raw 2004–2006 · PDF page 124 · book page 102 · b61 · [[#Evidence r268|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r269 · Raw 2010–2012 · PDF page 124 · book page 102 · b62 · [[#Evidence r269|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r270 · Raw 2016–2018 · PDF page 124 · book page 102 · b63 · [[#Evidence r270|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r271 · Raw 2022–2024 · PDF page 124 · book page 102 · b64 · [[#Evidence r271|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r272 · Raw 2028–2030 · PDF page 124 · book page 102 · b65 · [[#Evidence r272|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r273 · Raw 2034–2036 · PDF page 124 · book page 102 · b66 · [[#Evidence r273|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r274 · Raw 2040–2044 · PDF page 124 · book page 102 · b67 · [[#Evidence r274|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r275 · Raw 2048–2050 · PDF page 124 · book page 102 · b68 · [[#Evidence r275|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r276 · Raw 2054–2056 · PDF page 124 · book page 102 · b69 · [[#Evidence r276|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r277 · Raw 2060–2062 · PDF page 124 · book page 102 · b70 · [[#Evidence r277|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r278 · Raw 2066–2068 · PDF page 124 · book page 102 · b71 · [[#Evidence r278|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r279 · Raw 2072–2075 · PDF page 124 · book page 102 · b72 · [[#Evidence r279|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r280 · Raw 2079–2084 · PDF page 124 · book page 102 · b73 · [[#Evidence r280|evidence]] for [[#^a-f4d1d6caee2d|a-f4d1d6caee2d]] [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r281 · Raw 2088–2088 · PDF page 124 · book page 102 · visual evidence · [[#Evidence r281|evidence]] for [[#^a-6222fd1cf911|a-6222fd1cf911]]
- r282 · Raw 2092–2095 · PDF page 125 · book page 103 · b01 · navigation · Running heading or folio retained at its original page.
- r283 · Raw 2099–2105 · PDF page 125 · book page 103 · b02 · [[#Evidence r283|evidence]] for [[#^a-575ba4c9342c|a-575ba4c9342c]]
- r284 · Raw 2109–2112 · PDF page 125 · book page 103 · b03 · [[#Evidence r284|evidence]] for [[#^a-a419f00bd37e|a-a419f00bd37e]]
- r285 · Raw 2116–2127 · PDF page 125 · book page 103 · b04 · [[#Evidence r285|evidence]] for [[#^a-8f5314e523d0|a-8f5314e523d0]] [[#^a-a419f00bd37e|a-a419f00bd37e]] [[#^a-268bc1319ea4|a-268bc1319ea4]]
- r286 · Raw 2131–2133 · PDF page 125 · book page 103 · b05 · [[#Evidence r286|evidence]] for [[#^a-4468766e56fc|a-4468766e56fc]]
- r287 · Raw 2137–2149 · PDF page 125 · book page 103 · b06 · [[#Evidence r287|evidence]] for [[#^a-8f5314e523d0|a-8f5314e523d0]] [[#^a-a419f00bd37e|a-a419f00bd37e]]
- r288 · Raw 2153–2159 · PDF page 125 · book page 103 · b07 · [[#Evidence r288|evidence]] for [[#^a-61b14f79e261|a-61b14f79e261]]
- r289 · Raw 2163–2174 · PDF page 125 · book page 103 · b08 · [[#Evidence r289|evidence]] for [[#^a-61b14f79e261|a-61b14f79e261]]
- r290 · Raw 2178–2178 · PDF page 125 · book page 103 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r291 · Raw 2182–2185 · PDF page 126 · book page 104 · b01 · navigation · Running heading or folio retained at its original page.
- r292 · Raw 2189–2196 · PDF page 126 · book page 104 · b02 · [[#Evidence r292|evidence]] for [[#^a-268bc1319ea4|a-268bc1319ea4]] [[#^a-a44b23ec7423|a-a44b23ec7423]] [[#^a-0f363d488253|a-0f363d488253]] [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r293 · Raw 2200–2202 · PDF page 126 · book page 104 · b03 · [[#Evidence r293|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r294 · Raw 2206–2208 · PDF page 126 · book page 104 · b04 · [[#Evidence r294|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r295 · Raw 2212–2214 · PDF page 126 · book page 104 · b05 · [[#Evidence r295|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r296 · Raw 2218–2220 · PDF page 126 · book page 104 · b06 · [[#Evidence r296|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r297 · Raw 2224–2226 · PDF page 126 · book page 104 · b07 · [[#Evidence r297|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r298 · Raw 2230–2233 · PDF page 126 · book page 104 · b08 · [[#Evidence r298|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r299 · Raw 2237–2241 · PDF page 126 · book page 104 · b09 · [[#Evidence r299|evidence]] for [[#^a-a44b23ec7423|a-a44b23ec7423]] [[#^a-0f363d488253|a-0f363d488253]] [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r300 · Raw 2245–2247 · PDF page 126 · book page 104 · b10 · [[#Evidence r300|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r301 · Raw 2251–2253 · PDF page 126 · book page 104 · b11 · [[#Evidence r301|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r302 · Raw 2257–2259 · PDF page 126 · book page 104 · b12 · [[#Evidence r302|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r303 · Raw 2263–2265 · PDF page 126 · book page 104 · b13 · [[#Evidence r303|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r304 · Raw 2269–2271 · PDF page 126 · book page 104 · b14 · [[#Evidence r304|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r305 · Raw 2275–2278 · PDF page 126 · book page 104 · b15 · [[#Evidence r305|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r306 · Raw 2282–2284 · PDF page 126 · book page 104 · b16 · [[#Evidence r306|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r307 · Raw 2288–2291 · PDF page 126 · book page 104 · b17 · [[#Evidence r307|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r308 · Raw 2295–2298 · PDF page 126 · book page 104 · b18 · [[#Evidence r308|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r309 · Raw 2302–2307 · PDF page 126 · book page 104 · b19 · [[#Evidence r309|evidence]] for [[#^a-a44b23ec7423|a-a44b23ec7423]] [[#^a-0f363d488253|a-0f363d488253]] [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r310 · Raw 2311–2317 · PDF page 126 · book page 104 · b20 · [[#Evidence r310|evidence]] for [[#^a-61b14f79e261|a-61b14f79e261]] [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r311 · Raw 2321–2324 · PDF page 126 · book page 104 · b21 · [[#Evidence r311|evidence]] for [[#^a-f7494bc6758e|a-f7494bc6758e]]
- r312 · Raw 2328–2330 · PDF page 126 · book page 104 · b22 · [[#Evidence r312|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r313 · Raw 2334–2345 · PDF page 126 · book page 104 · b23 · [[#Evidence r313|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r314 · Raw 2349–2351 · PDF page 126 · book page 104 · b24 · [[#Evidence r314|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r315 · Raw 2355–2357 · PDF page 126 · book page 104 · b25 · [[#Evidence r315|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r316 · Raw 2361–2365 · PDF page 126 · book page 104 · b26 · [[#Evidence r316|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r317 · Raw 2369–2371 · PDF page 126 · book page 104 · b27 · [[#Evidence r317|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r318 · Raw 2375–2377 · PDF page 126 · book page 104 · b28 · [[#Evidence r318|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r319 · Raw 2381–2383 · PDF page 126 · book page 104 · b29 · [[#Evidence r319|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r320 · Raw 2387–2391 · PDF page 126 · book page 104 · b30 · [[#Evidence r320|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r321 · Raw 2395–2395 · PDF page 126 · book page 104 · visual evidence · [[#Evidence r321|evidence]] for [[#^a-9db88e704668|a-9db88e704668]]
- r322 · Raw 2399–2402 · PDF page 127 · book page 105 · b01 · navigation · Running heading or folio retained at its original page.
- r323 · Raw 2406–2409 · PDF page 127 · book page 105 · b02 · [[#Evidence r323|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r324 · Raw 2413–2416 · PDF page 127 · book page 105 · b03 · [[#Evidence r324|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r325 · Raw 2420–2422 · PDF page 127 · book page 105 · b04 · [[#Evidence r325|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r326 · Raw 2426–2429 · PDF page 127 · book page 105 · b05 · [[#Evidence r326|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r327 · Raw 2433–2435 · PDF page 127 · book page 105 · b06 · [[#Evidence r327|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r328 · Raw 2439–2441 · PDF page 127 · book page 105 · b07 · [[#Evidence r328|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r329 · Raw 2445–2448 · PDF page 127 · book page 105 · b08 · [[#Evidence r329|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r330 · Raw 2452–2466 · PDF page 127 · book page 105 · b09 · [[#Evidence r330|evidence]] for [[#^a-d4bc2d4dad4e|a-d4bc2d4dad4e]] [[#^a-04198e9348da|a-04198e9348da]] [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r331 · Raw 2470–2483 · PDF page 127 · book page 105 · b10 · [[#Evidence r331|evidence]] for [[#^a-d4bc2d4dad4e|a-d4bc2d4dad4e]] [[#^a-04198e9348da|a-04198e9348da]] [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r332 · Raw 2487–2494 · PDF page 127 · book page 105 · b11 · [[#Evidence r332|evidence]] for [[#^a-d4bc2d4dad4e|a-d4bc2d4dad4e]] [[#^a-04198e9348da|a-04198e9348da]] [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r333 · Raw 2498–2506 · PDF page 127 · book page 105 · b12 · [[#Evidence r333|evidence]] for [[#^a-f3ef3fcb9497|a-f3ef3fcb9497]]
- r334 · Raw 2510–2510 · PDF page 127 · book page 105 · visual evidence · [[#Evidence r334|evidence]] for [[#^a-d1cef0aabb00|a-d1cef0aabb00]]
- r335 · Raw 2514–2517 · PDF page 128 · book page 106 · b01 · navigation · Running heading or folio retained at its original page.
- r336 · Raw 2521–2532 · PDF page 128 · book page 106 · b02 · [[#Evidence r336|evidence]] for [[#^a-f6ce2cf901f6|a-f6ce2cf901f6]] [[#^a-75c8c8a76617|a-75c8c8a76617]] [[#^a-71ae901e61a7|a-71ae901e61a7]] [[#^a-6d12697d4cd5|a-6d12697d4cd5]] [[#^a-58d6ac1040d4|a-58d6ac1040d4]] [[#^a-f8ed39e169fa|a-f8ed39e169fa]] [[#^a-1d3882dc5546|a-1d3882dc5546]] [[#^a-65957b9150bb|a-65957b9150bb]]
- r337 · Raw 2536–2539 · PDF page 128 · book page 106 · b03 · [[#Evidence r337|evidence]] for [[#^a-f6ce2cf901f6|a-f6ce2cf901f6]] [[#^a-75c8c8a76617|a-75c8c8a76617]] [[#^a-71ae901e61a7|a-71ae901e61a7]] [[#^a-0ad0d8dbf24a|a-0ad0d8dbf24a]] [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r338 · Raw 2543–2552 · PDF page 128 · book page 106 · b04 · [[#Evidence r338|evidence]] for [[#^a-f6ce2cf901f6|a-f6ce2cf901f6]] [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r339 · Raw 2556–2558 · PDF page 128 · book page 106 · b05 · [[#Evidence r339|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r340 · Raw 2562–2565 · PDF page 128 · book page 106 · b06 · [[#Evidence r340|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]] [[#^a-65957b9150bb|a-65957b9150bb]]
- r341 · Raw 2569–2571 · PDF page 128 · book page 106 · b07 · [[#Evidence r341|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r342 · Raw 2575–2578 · PDF page 128 · book page 106 · b08 · [[#Evidence r342|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r343 · Raw 2582–2585 · PDF page 128 · book page 106 · b09 · [[#Evidence r343|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r344 · Raw 2589–2591 · PDF page 128 · book page 106 · b10 · [[#Evidence r344|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r345 · Raw 2595–2597 · PDF page 128 · book page 106 · b11 · [[#Evidence r345|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r346 · Raw 2601–2603 · PDF page 128 · book page 106 · b12 · [[#Evidence r346|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r347 · Raw 2607–2613 · PDF page 128 · book page 106 · b13 · [[#Evidence r347|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r348 · Raw 2617–2619 · PDF page 128 · book page 106 · b14 · [[#Evidence r348|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r349 · Raw 2623–2626 · PDF page 128 · book page 106 · b15 · [[#Evidence r349|evidence]] for [[#^a-f6ce2cf901f6|a-f6ce2cf901f6]] [[#^a-f8ed39e169fa|a-f8ed39e169fa]] [[#^a-1d3882dc5546|a-1d3882dc5546]]
- r350 · Raw 2630–2641 · PDF page 128 · book page 106 · b16 · [[#Evidence r350|evidence]] for [[#^a-367f41d652c7|a-367f41d652c7]] [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r351 · Raw 2645–2645 · PDF page 128 · book page 106 · visual evidence · [[#Evidence r351|evidence]] for [[#^a-f8ed39e169fa|a-f8ed39e169fa]]
- r352 · Raw 2649–2652 · PDF page 129 · book page 107 · b01 · navigation · Running heading or folio retained at its original page.
- r353 · Raw 2656–2660 · PDF page 129 · book page 107 · b02 · [[#Evidence r353|evidence]] for [[#^a-367f41d652c7|a-367f41d652c7]] [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r354 · Raw 2664–2666 · PDF page 129 · book page 107 · b03 · [[#Evidence r354|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r355 · Raw 2670–2672 · PDF page 129 · book page 107 · b04 · [[#Evidence r355|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r356 · Raw 2676–2678 · PDF page 129 · book page 107 · b05 · [[#Evidence r356|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r357 · Raw 2682–2684 · PDF page 129 · book page 107 · b06 · [[#Evidence r357|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r358 · Raw 2688–2691 · PDF page 129 · book page 107 · b07 · [[#Evidence r358|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r359 · Raw 2695–2697 · PDF page 129 · book page 107 · b08 · [[#Evidence r359|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r360 · Raw 2701–2703 · PDF page 129 · book page 107 · b09 · [[#Evidence r360|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r361 · Raw 2707–2709 · PDF page 129 · book page 107 · b10 · [[#Evidence r361|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r362 · Raw 2713–2715 · PDF page 129 · book page 107 · b11 · [[#Evidence r362|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r363 · Raw 2719–2721 · PDF page 129 · book page 107 · b12 · [[#Evidence r363|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r364 · Raw 2725–2727 · PDF page 129 · book page 107 · b13 · [[#Evidence r364|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r365 · Raw 2731–2733 · PDF page 129 · book page 107 · b14 · [[#Evidence r365|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r366 · Raw 2737–2739 · PDF page 129 · book page 107 · b15 · [[#Evidence r366|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r367 · Raw 2743–2745 · PDF page 129 · book page 107 · b16 · [[#Evidence r367|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r368 · Raw 2749–2751 · PDF page 129 · book page 107 · b17 · [[#Evidence r368|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r369 · Raw 2755–2758 · PDF page 129 · book page 107 · b18 · [[#Evidence r369|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r370 · Raw 2762–2764 · PDF page 129 · book page 107 · b19 · [[#Evidence r370|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r371 · Raw 2768–2771 · PDF page 129 · book page 107 · b20 · [[#Evidence r371|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r372 · Raw 2775–2780 · PDF page 129 · book page 107 · b21 · [[#Evidence r372|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r373 · Raw 2784–2791 · PDF page 129 · book page 107 · b22 · [[#Evidence r373|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r374 · Raw 2795–2797 · PDF page 129 · book page 107 · b23 · [[#Evidence r374|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r375 · Raw 2801–2807 · PDF page 129 · book page 107 · b24 · [[#Evidence r375|evidence]] for [[#^a-367f41d652c7|a-367f41d652c7]] [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r376 · Raw 2811–2821 · PDF page 129 · book page 107 · b25 · [[#Evidence r376|evidence]] for [[#^a-367f41d652c7|a-367f41d652c7]] [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r377 · Raw 2825–2829 · PDF page 129 · book page 107 · b26 · [[#Evidence r377|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]] [[#^a-83b11a79f254|a-83b11a79f254]]
- r378 · Raw 2833–2835 · PDF page 129 · book page 107 · b27 · [[#Evidence r378|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r379 · Raw 2839–2841 · PDF page 129 · book page 107 · b28 · [[#Evidence r379|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r380 · Raw 2845–2847 · PDF page 129 · book page 107 · b29 · [[#Evidence r380|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r381 · Raw 2851–2853 · PDF page 129 · book page 107 · b30 · [[#Evidence r381|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r382 · Raw 2857–2859 · PDF page 129 · book page 107 · b31 · [[#Evidence r382|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r383 · Raw 2863–2865 · PDF page 129 · book page 107 · b32 · [[#Evidence r383|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r384 · Raw 2869–2871 · PDF page 129 · book page 107 · b33 · [[#Evidence r384|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r385 · Raw 2875–2877 · PDF page 129 · book page 107 · b34 · [[#Evidence r385|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r386 · Raw 2881–2883 · PDF page 129 · book page 107 · b35 · [[#Evidence r386|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r387 · Raw 2887–2889 · PDF page 129 · book page 107 · b36 · [[#Evidence r387|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r388 · Raw 2893–2895 · PDF page 129 · book page 107 · b37 · [[#Evidence r388|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r389 · Raw 2899–2902 · PDF page 129 · book page 107 · b38 · [[#Evidence r389|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r390 · Raw 2906–2906 · PDF page 129 · book page 107 · visual evidence · [[#Evidence r390|evidence]] for [[#^a-e8bcf337d4c6|a-e8bcf337d4c6]]
- r391 · Raw 2910–2913 · PDF page 130 · book page 108 · b01 · navigation · Running heading or folio retained at its original page.
- r392 · Raw 2917–2919 · PDF page 130 · book page 108 · b02 · [[#Evidence r392|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r393 · Raw 2923–2925 · PDF page 130 · book page 108 · b03 · [[#Evidence r393|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r394 · Raw 2929–2931 · PDF page 130 · book page 108 · b04 · [[#Evidence r394|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r395 · Raw 2935–2937 · PDF page 130 · book page 108 · b05 · [[#Evidence r395|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r396 · Raw 2941–2943 · PDF page 130 · book page 108 · b06 · [[#Evidence r396|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r397 · Raw 2947–2949 · PDF page 130 · book page 108 · b07 · [[#Evidence r397|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r398 · Raw 2953–2955 · PDF page 130 · book page 108 · b08 · [[#Evidence r398|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r399 · Raw 2959–2962 · PDF page 130 · book page 108 · b09 · [[#Evidence r399|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r400 · Raw 2966–2968 · PDF page 130 · book page 108 · b10 · [[#Evidence r400|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r401 · Raw 2972–2974 · PDF page 130 · book page 108 · b11 · [[#Evidence r401|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r402 · Raw 2978–2985 · PDF page 130 · book page 108 · b12 · [[#Evidence r402|evidence]] for [[#^a-367f41d652c7|a-367f41d652c7]] [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r403 · Raw 2989–2994 · PDF page 130 · book page 108 · b13 · [[#Evidence r403|evidence]] for [[#^a-367f41d652c7|a-367f41d652c7]] [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r404 · Raw 2998–3000 · PDF page 130 · book page 108 · b14 · [[#Evidence r404|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r405 · Raw 3004–3006 · PDF page 130 · book page 108 · b15 · [[#Evidence r405|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r406 · Raw 3010–3012 · PDF page 130 · book page 108 · b16 · [[#Evidence r406|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r407 · Raw 3016–3018 · PDF page 130 · book page 108 · b17 · [[#Evidence r407|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r408 · Raw 3022–3025 · PDF page 130 · book page 108 · b18 · [[#Evidence r408|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r409 · Raw 3029–3031 · PDF page 130 · book page 108 · b19 · [[#Evidence r409|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r410 · Raw 3035–3037 · PDF page 130 · book page 108 · b20 · [[#Evidence r410|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r411 · Raw 3041–3045 · PDF page 130 · book page 108 · b21 · [[#Evidence r411|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r412 · Raw 3049–3051 · PDF page 130 · book page 108 · b22 · [[#Evidence r412|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r413 · Raw 3055–3059 · PDF page 130 · book page 108 · b23 · [[#Evidence r413|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r414 · Raw 3063–3065 · PDF page 130 · book page 108 · b24 · [[#Evidence r414|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r415 · Raw 3069–3071 · PDF page 130 · book page 108 · b25 · [[#Evidence r415|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r416 · Raw 3075–3081 · PDF page 130 · book page 108 · b26 · [[#Evidence r416|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r417 · Raw 3085–3087 · PDF page 130 · book page 108 · b27 · [[#Evidence r417|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r418 · Raw 3091–3096 · PDF page 130 · book page 108 · b28 · [[#Evidence r418|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r419 · Raw 3100–3102 · PDF page 130 · book page 108 · b29 · [[#Evidence r419|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r420 · Raw 3106–3108 · PDF page 130 · book page 108 · b30 · [[#Evidence r420|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r421 · Raw 3112–3114 · PDF page 130 · book page 108 · b31 · [[#Evidence r421|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]] [[#^a-83b11a79f254|a-83b11a79f254]]
- r422 · Raw 3118–3120 · PDF page 130 · book page 108 · b32 · [[#Evidence r422|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r423 · Raw 3124–3126 · PDF page 130 · book page 108 · b33 · [[#Evidence r423|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r424 · Raw 3130–3132 · PDF page 130 · book page 108 · b34 · [[#Evidence r424|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r425 · Raw 3136–3139 · PDF page 130 · book page 108 · b35 · [[#Evidence r425|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r426 · Raw 3143–3146 · PDF page 130 · book page 108 · b36 · [[#Evidence r426|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r427 · Raw 3150–3152 · PDF page 130 · book page 108 · b37 · [[#Evidence r427|evidence]] for [[#^a-e6ebb5f5e5d6|a-e6ebb5f5e5d6]]
- r428 · Raw 3156–3159 · PDF page 130 · book page 108 · b38 · [[#Evidence r428|evidence]] for [[#^a-e6ebb5f5e5d6|a-e6ebb5f5e5d6]]
- r429 · Raw 3163–3169 · PDF page 130 · book page 108 · b39 · [[#Evidence r429|evidence]] for [[#^a-e6ebb5f5e5d6|a-e6ebb5f5e5d6]]
- r430 · Raw 3173–3175 · PDF page 130 · book page 108 · b40 · [[#Evidence r430|evidence]] for [[#^a-e6ebb5f5e5d6|a-e6ebb5f5e5d6]]
- r431 · Raw 3179–3183 · PDF page 130 · book page 108 · b41 · [[#Evidence r431|evidence]] for [[#^a-e6ebb5f5e5d6|a-e6ebb5f5e5d6]]
- r432 · Raw 3187–3187 · PDF page 130 · book page 108 · visual evidence · [[#Evidence r432|evidence]] for [[#^a-284de4e7d2d1|a-284de4e7d2d1]]
- r433 · Raw 3191–3194 · PDF page 131 · book page 109 · b01 · navigation · Running heading or folio retained at its original page.
- r434 · Raw 3198–3201 · PDF page 131 · book page 109 · b02 · navigation · Section or chapter heading.
- r435 · Raw 3205–3209 · PDF page 131 · book page 109 · b03 · [[#Evidence r435|evidence]] for [[#^a-04198e9348da|a-04198e9348da]] [[#^a-d649c61688b7|a-d649c61688b7]]
- r436 · Raw 3213–3218 · PDF page 131 · book page 109 · b04 · [[#Evidence r436|evidence]] for [[#^a-04198e9348da|a-04198e9348da]] [[#^a-d649c61688b7|a-d649c61688b7]]
- r437 · Raw 3222–3229 · PDF page 131 · book page 109 · b05 · [[#Evidence r437|evidence]] for [[#^a-d4bc2d4dad4e|a-d4bc2d4dad4e]] [[#^a-d649c61688b7|a-d649c61688b7]]
- r438 · Raw 3233–3237 · PDF page 131 · book page 109 · b06 · [[#Evidence r438|evidence]] for [[#^a-caa9da8e71ff|a-caa9da8e71ff]] [[#^a-d649c61688b7|a-d649c61688b7]]
- r439 · Raw 3241–3243 · PDF page 131 · book page 109 · b07 · [[#Evidence r439|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r440 · Raw 3247–3251 · PDF page 131 · book page 109 · b08 · [[#Evidence r440|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r441 · Raw 3255–3257 · PDF page 131 · book page 109 · b09 · [[#Evidence r441|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r442 · Raw 3261–3263 · PDF page 131 · book page 109 · b10 · [[#Evidence r442|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r443 · Raw 3267–3270 · PDF page 131 · book page 109 · b11 · [[#Evidence r443|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r444 · Raw 3274–3278 · PDF page 131 · book page 109 · b12 · [[#Evidence r444|evidence]] for [[#^a-caa9da8e71ff|a-caa9da8e71ff]] [[#^a-d649c61688b7|a-d649c61688b7]]
- r445 · Raw 3282–3284 · PDF page 131 · book page 109 · b13 · [[#Evidence r445|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r446 · Raw 3288–3292 · PDF page 131 · book page 109 · b14 · [[#Evidence r446|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r447 · Raw 3296–3298 · PDF page 131 · book page 109 · b15 · [[#Evidence r447|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r448 · Raw 3302–3304 · PDF page 131 · book page 109 · b16 · [[#Evidence r448|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r449 · Raw 3308–3310 · PDF page 131 · book page 109 · b17 · [[#Evidence r449|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r450 · Raw 3314–3316 · PDF page 131 · book page 109 · b18 · [[#Evidence r450|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r451 · Raw 3320–3322 · PDF page 131 · book page 109 · b19 · [[#Evidence r451|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r452 · Raw 3326–3328 · PDF page 131 · book page 109 · b20 · [[#Evidence r452|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r453 · Raw 3332–3340 · PDF page 131 · book page 109 · b21 · [[#Evidence r453|evidence]] for [[#^a-caa9da8e71ff|a-caa9da8e71ff]] [[#^a-2d1d9dbd0656|a-2d1d9dbd0656]] [[#^a-d649c61688b7|a-d649c61688b7]]
- r454 · Raw 3344–3346 · PDF page 131 · book page 109 · b22 · [[#Evidence r454|evidence]] for [[#^a-94e1c19f3b8e|a-94e1c19f3b8e]]
- r455 · Raw 3350–3353 · PDF page 131 · book page 109 · b23 · [[#Evidence r455|evidence]] for [[#^a-94e1c19f3b8e|a-94e1c19f3b8e]]
- r456 · Raw 3357–3362 · PDF page 131 · book page 109 · b24 · [[#Evidence r456|evidence]] for [[#^a-94e1c19f3b8e|a-94e1c19f3b8e]]
- r457 · Raw 3366–3366 · PDF page 131 · book page 109 · visual evidence · [[#Evidence r457|evidence]] for [[#^a-d649c61688b7|a-d649c61688b7]]
- r458 · Raw 3370–3373 · PDF page 132 · book page 110 · b01 · navigation · Running heading or folio retained at its original page.
- r459 · Raw 3377–3379 · PDF page 132 · book page 110 · b02 · [[#Evidence r459|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]] [[#^a-0c8c509937a3|a-0c8c509937a3]]
- r460 · Raw 3383–3386 · PDF page 132 · book page 110 · b03 · [[#Evidence r460|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]]
- r461 · Raw 3390–3393 · PDF page 132 · book page 110 · b04 · [[#Evidence r461|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]]
- r462 · Raw 3397–3399 · PDF page 132 · book page 110 · b05 · [[#Evidence r462|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]]
- r463 · Raw 3403–3409 · PDF page 132 · book page 110 · b06 · [[#Evidence r463|evidence]] for [[#^a-81935d8ba4fc|a-81935d8ba4fc]] [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]]
- r464 · Raw 3413–3419 · PDF page 132 · book page 110 · b07 · [[#Evidence r464|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]] [[#^a-0c8c509937a3|a-0c8c509937a3]]
- r465 · Raw 3423–3425 · PDF page 132 · book page 110 · b08 · [[#Evidence r465|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]]
- r466 · Raw 3429–3431 · PDF page 132 · book page 110 · b09 · [[#Evidence r466|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]]
- r467 · Raw 3435–3438 · PDF page 132 · book page 110 · b10 · [[#Evidence r467|evidence]] for [[#^a-81935d8ba4fc|a-81935d8ba4fc]]
- r468 · Raw 3442–3451 · PDF page 132 · book page 110 · b11 · [[#Evidence r468|evidence]] for [[#^a-81935d8ba4fc|a-81935d8ba4fc]]
- r469 · Raw 3455–3462 · PDF page 132 · book page 110 · b12 · [[#Evidence r469|evidence]] for [[#^a-81935d8ba4fc|a-81935d8ba4fc]]
- r470 · Raw 3466–3468 · PDF page 132 · book page 110 · b13 · [[#Evidence r470|evidence]] for [[#^a-f2492ab8aecd|a-f2492ab8aecd]]
- r471 · Raw 3472–3481 · PDF page 132 · book page 110 · b14 · [[#Evidence r471|evidence]] for [[#^a-2d1d9dbd0656|a-2d1d9dbd0656]]
- r472 · Raw 3485–3485 · PDF page 132 · book page 110 · visual evidence · [[#Evidence r472|evidence]] for [[#^a-a284ce51c5e6|a-a284ce51c5e6]] [[#^a-41eff4f8e4e5|a-41eff4f8e4e5]]
- r473 · Raw 3489–3492 · PDF page 133 · book page 111 · b01 · navigation · Running heading or folio retained at its original page.
- r474 · Raw 3496–3498 · PDF page 133 · book page 111 · b02 · [[#Evidence r474|evidence]] for [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r475 · Raw 3502–3504 · PDF page 133 · book page 111 · b03 · [[#Evidence r475|evidence]] for [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r476 · Raw 3508–3513 · PDF page 133 · book page 111 · b04 · [[#Evidence r476|evidence]] for [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r477 · Raw 3517–3519 · PDF page 133 · book page 111 · b05 · [[#Evidence r477|evidence]] for [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r478 · Raw 3523–3529 · PDF page 133 · book page 111 · b06 · [[#Evidence r478|evidence]] for [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r479 · Raw 3533–3545 · PDF page 133 · book page 111 · b07 · [[#Evidence r479|evidence]] for [[#^a-81935d8ba4fc|a-81935d8ba4fc]] [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r480 · Raw 3549–3558 · PDF page 133 · book page 111 · b08 · [[#Evidence r480|evidence]] for [[#^a-81935d8ba4fc|a-81935d8ba4fc]] [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r481 · Raw 3562–3564 · PDF page 133 · book page 111 · b09 · [[#Evidence r481|evidence]] for [[#^a-874d8be563ed|a-874d8be563ed]]
- r482 · Raw 3568–3570 · PDF page 133 · book page 111 · b10 · [[#Evidence r482|evidence]] for [[#^a-874d8be563ed|a-874d8be563ed]]
- r483 · Raw 3574–3580 · PDF page 133 · book page 111 · b11 · [[#Evidence r483|evidence]] for [[#^a-874d8be563ed|a-874d8be563ed]]
- r484 · Raw 3584–3598 · PDF page 133 · book page 111 · b12 · [[#Evidence r484|evidence]] for [[#^a-68520862db6a|a-68520862db6a]] [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r485 · Raw 3602–3602 · PDF page 133 · book page 111 · visual evidence · [[#Evidence r485|evidence]] for [[#^a-9e25e55ec033|a-9e25e55ec033]]
- r486 · Raw 3606–3609 · PDF page 134 · book page 112 · b01 · navigation · Running heading or folio retained at its original page.
- r487 · Raw 3613–3616 · PDF page 134 · book page 112 · b02 · [[#Evidence r487|evidence]] for [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r488 · Raw 3620–3623 · PDF page 134 · book page 112 · b03 · [[#Evidence r488|evidence]] for [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r489 · Raw 3627–3629 · PDF page 134 · book page 112 · b04 · [[#Evidence r489|evidence]] for [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r490 · Raw 3633–3635 · PDF page 134 · book page 112 · b05 · [[#Evidence r490|evidence]] for [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r491 · Raw 3639–3641 · PDF page 134 · book page 112 · b06 · [[#Evidence r491|evidence]] for [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r492 · Raw 3645–3655 · PDF page 134 · book page 112 · b07 · [[#Evidence r492|evidence]] for [[#^a-68520862db6a|a-68520862db6a]] [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r493 · Raw 3659–3662 · PDF page 134 · book page 112 · b08 · [[#Evidence r493|evidence]] for [[#^a-f081afc1811c|a-f081afc1811c]]
- r494 · Raw 3666–3672 · PDF page 134 · book page 112 · b09 · [[#Evidence r494|evidence]] for [[#^a-f081afc1811c|a-f081afc1811c]] [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r495 · Raw 3676–3680 · PDF page 134 · book page 112 · b10 · [[#Evidence r495|evidence]] for [[#^a-f081afc1811c|a-f081afc1811c]] [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r496 · Raw 3684–3686 · PDF page 134 · book page 112 · b11 · [[#Evidence r496|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r497 · Raw 3690–3693 · PDF page 134 · book page 112 · b12 · [[#Evidence r497|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r498 · Raw 3697–3699 · PDF page 134 · book page 112 · b13 · [[#Evidence r498|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r499 · Raw 3703–3705 · PDF page 134 · book page 112 · b14 · [[#Evidence r499|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r500 · Raw 3709–3711 · PDF page 134 · book page 112 · b15 · [[#Evidence r500|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r501 · Raw 3715–3717 · PDF page 134 · book page 112 · b16 · [[#Evidence r501|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r502 · Raw 3721–3723 · PDF page 134 · book page 112 · b17 · [[#Evidence r502|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r503 · Raw 3727–3729 · PDF page 134 · book page 112 · b18 · [[#Evidence r503|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r504 · Raw 3733–3735 · PDF page 134 · book page 112 · b19 · [[#Evidence r504|evidence]] for [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r505 · Raw 3739–3744 · PDF page 134 · book page 112 · b20 · [[#Evidence r505|evidence]] for [[#^a-bde90ce93f47|a-bde90ce93f47]] [[#^a-ab23c48dc65b|a-ab23c48dc65b]]
- r506 · Raw 3748–3748 · PDF page 134 · book page 112 · visual evidence · [[#Evidence r506|evidence]] for [[#^a-2ae9e2da97c8|a-2ae9e2da97c8]]
- r507 · Raw 3752–3755 · PDF page 135 · book page 113 · b01 · navigation · Running heading or folio retained at its original page.
- r508 · Raw 3759–3767 · PDF page 135 · book page 113 · b02 · [[#Evidence r508|evidence]] for [[#^a-f081afc1811c|a-f081afc1811c]] [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r509 · Raw 3771–3774 · PDF page 135 · book page 113 · b03 · [[#Evidence r509|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r510 · Raw 3778–3781 · PDF page 135 · book page 113 · b04 · [[#Evidence r510|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r511 · Raw 3785–3790 · PDF page 135 · book page 113 · b05 · [[#Evidence r511|evidence]] for [[#^a-f081afc1811c|a-f081afc1811c]] [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r512 · Raw 3794–3796 · PDF page 135 · book page 113 · b06 · [[#Evidence r512|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r513 · Raw 3800–3802 · PDF page 135 · book page 113 · b07 · [[#Evidence r513|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r514 · Raw 3806–3808 · PDF page 135 · book page 113 · b08 · [[#Evidence r514|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r515 · Raw 3812–3814 · PDF page 135 · book page 113 · b09 · [[#Evidence r515|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r516 · Raw 3818–3820 · PDF page 135 · book page 113 · b10 · [[#Evidence r516|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r517 · Raw 3824–3826 · PDF page 135 · book page 113 · b11 · [[#Evidence r517|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r518 · Raw 3830–3832 · PDF page 135 · book page 113 · b12 · [[#Evidence r518|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r519 · Raw 3836–3840 · PDF page 135 · book page 113 · b13 · [[#Evidence r519|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r520 · Raw 3844–3846 · PDF page 135 · book page 113 · b14 · [[#Evidence r520|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r521 · Raw 3850–3852 · PDF page 135 · book page 113 · b15 · [[#Evidence r521|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r522 · Raw 3856–3859 · PDF page 135 · book page 113 · b16 · [[#Evidence r522|evidence]] for [[#^a-65b6e2571f4f|a-65b6e2571f4f]]
- r523 · Raw 3863–3868 · PDF page 135 · book page 113 · b17 · [[#Evidence r523|evidence]] for [[#^a-f081afc1811c|a-f081afc1811c]] [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r524 · Raw 3872–3874 · PDF page 135 · book page 113 · b18 · [[#Evidence r524|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r525 · Raw 3878–3880 · PDF page 135 · book page 113 · b19 · [[#Evidence r525|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r526 · Raw 3884–3886 · PDF page 135 · book page 113 · b20 · [[#Evidence r526|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r527 · Raw 3890–3892 · PDF page 135 · book page 113 · b21 · [[#Evidence r527|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r528 · Raw 3896–3898 · PDF page 135 · book page 113 · b22 · [[#Evidence r528|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r529 · Raw 3902–3904 · PDF page 135 · book page 113 · b23 · [[#Evidence r529|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r530 · Raw 3908–3911 · PDF page 135 · book page 113 · b24 · [[#Evidence r530|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r531 · Raw 3915–3917 · PDF page 135 · book page 113 · b25 · [[#Evidence r531|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r532 · Raw 3921–3923 · PDF page 135 · book page 113 · b26 · [[#Evidence r532|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r533 · Raw 3927–3929 · PDF page 135 · book page 113 · b27 · [[#Evidence r533|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r534 · Raw 3933–3935 · PDF page 135 · book page 113 · b28 · [[#Evidence r534|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r535 · Raw 3939–3941 · PDF page 135 · book page 113 · b29 · [[#Evidence r535|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r536 · Raw 3945–3947 · PDF page 135 · book page 113 · b30 · [[#Evidence r536|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r537 · Raw 3951–3953 · PDF page 135 · book page 113 · b31 · [[#Evidence r537|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r538 · Raw 3957–3959 · PDF page 135 · book page 113 · b32 · [[#Evidence r538|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r539 · Raw 3963–3965 · PDF page 135 · book page 113 · b33 · [[#Evidence r539|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r540 · Raw 3969–3971 · PDF page 135 · book page 113 · b34 · [[#Evidence r540|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r541 · Raw 3975–3977 · PDF page 135 · book page 113 · b35 · [[#Evidence r541|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r542 · Raw 3981–3983 · PDF page 135 · book page 113 · b36 · [[#Evidence r542|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r543 · Raw 3987–3990 · PDF page 135 · book page 113 · b37 · [[#Evidence r543|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r544 · Raw 3994–3996 · PDF page 135 · book page 113 · b38 · [[#Evidence r544|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r545 · Raw 4000–4002 · PDF page 135 · book page 113 · b39 · [[#Evidence r545|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r546 · Raw 4006–4008 · PDF page 135 · book page 113 · b40 · [[#Evidence r546|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r547 · Raw 4012–4015 · PDF page 135 · book page 113 · b41 · [[#Evidence r547|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r548 · Raw 4019–4019 · PDF page 135 · book page 113 · visual evidence · [[#Evidence r548|evidence]] for [[#^a-2451abc9c3b7|a-2451abc9c3b7]]
- r549 · Raw 4023–4026 · PDF page 136 · book page 114 · b01 · navigation · Running heading or folio retained at its original page.
- r550 · Raw 4030–4033 · PDF page 136 · book page 114 · b02 · [[#Evidence r550|evidence]] for [[#^a-bae915e28c01|a-bae915e28c01]]
- r551 · Raw 4037–4042 · PDF page 136 · book page 114 · b03 · [[#Evidence r551|evidence]] for [[#^a-bae915e28c01|a-bae915e28c01]] [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r552 · Raw 4046–4048 · PDF page 136 · book page 114 · b04 · [[#Evidence r552|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r553 · Raw 4052–4054 · PDF page 136 · book page 114 · b05 · [[#Evidence r553|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r554 · Raw 4058–4060 · PDF page 136 · book page 114 · b06 · [[#Evidence r554|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r555 · Raw 4064–4066 · PDF page 136 · book page 114 · b07 · [[#Evidence r555|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r556 · Raw 4070–4073 · PDF page 136 · book page 114 · b08 · [[#Evidence r556|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r557 · Raw 4077–4082 · PDF page 136 · book page 114 · b09 · [[#Evidence r557|evidence]] for [[#^a-bae915e28c01|a-bae915e28c01]] [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r558 · Raw 4086–4088 · PDF page 136 · book page 114 · b10 · [[#Evidence r558|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r559 · Raw 4092–4094 · PDF page 136 · book page 114 · b11 · [[#Evidence r559|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r560 · Raw 4098–4100 · PDF page 136 · book page 114 · b12 · [[#Evidence r560|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r561 · Raw 4104–4106 · PDF page 136 · book page 114 · b13 · [[#Evidence r561|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r562 · Raw 4110–4112 · PDF page 136 · book page 114 · b14 · [[#Evidence r562|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r563 · Raw 4116–4118 · PDF page 136 · book page 114 · b15 · [[#Evidence r563|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r564 · Raw 4122–4124 · PDF page 136 · book page 114 · b16 · [[#Evidence r564|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r565 · Raw 4128–4132 · PDF page 136 · book page 114 · b17 · [[#Evidence r565|evidence]] for [[#^a-bae915e28c01|a-bae915e28c01]] [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r566 · Raw 4136–4138 · PDF page 136 · book page 114 · b18 · [[#Evidence r566|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r567 · Raw 4142–4144 · PDF page 136 · book page 114 · b19 · [[#Evidence r567|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r568 · Raw 4148–4151 · PDF page 136 · book page 114 · b20 · [[#Evidence r568|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r569 · Raw 4155–4157 · PDF page 136 · book page 114 · b21 · [[#Evidence r569|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r570 · Raw 4161–4163 · PDF page 136 · book page 114 · b22 · [[#Evidence r570|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r571 · Raw 4167–4169 · PDF page 136 · book page 114 · b23 · [[#Evidence r571|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r572 · Raw 4173–4176 · PDF page 136 · book page 114 · b24 · [[#Evidence r572|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r573 · Raw 4180–4182 · PDF page 136 · book page 114 · b25 · [[#Evidence r573|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r574 · Raw 4186–4188 · PDF page 136 · book page 114 · b26 · [[#Evidence r574|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r575 · Raw 4192–4194 · PDF page 136 · book page 114 · b27 · [[#Evidence r575|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r576 · Raw 4198–4200 · PDF page 136 · book page 114 · b28 · [[#Evidence r576|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r577 · Raw 4204–4206 · PDF page 136 · book page 114 · b29 · [[#Evidence r577|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r578 · Raw 4210–4212 · PDF page 136 · book page 114 · b30 · [[#Evidence r578|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r579 · Raw 4216–4219 · PDF page 136 · book page 114 · b31 · [[#Evidence r579|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r580 · Raw 4223–4225 · PDF page 136 · book page 114 · b32 · [[#Evidence r580|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r581 · Raw 4229–4231 · PDF page 136 · book page 114 · b33 · [[#Evidence r581|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r582 · Raw 4235–4237 · PDF page 136 · book page 114 · b34 · [[#Evidence r582|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r583 · Raw 4241–4243 · PDF page 136 · book page 114 · b35 · [[#Evidence r583|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r584 · Raw 4247–4249 · PDF page 136 · book page 114 · b36 · [[#Evidence r584|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r585 · Raw 4253–4255 · PDF page 136 · book page 114 · b37 · [[#Evidence r585|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r586 · Raw 4259–4261 · PDF page 136 · book page 114 · b38 · [[#Evidence r586|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r587 · Raw 4265–4267 · PDF page 136 · book page 114 · b39 · [[#Evidence r587|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r588 · Raw 4271–4273 · PDF page 136 · book page 114 · b40 · [[#Evidence r588|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r589 · Raw 4277–4279 · PDF page 136 · book page 114 · b41 · [[#Evidence r589|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r590 · Raw 4283–4285 · PDF page 136 · book page 114 · b42 · [[#Evidence r590|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r591 · Raw 4289–4289 · PDF page 136 · book page 114 · visual evidence · [[#Evidence r591|evidence]] for [[#^a-1abc03a25e85|a-1abc03a25e85]]
- r592 · Raw 4293–4296 · PDF page 137 · book page 115 · b01 · navigation · Running heading or folio retained at its original page.
- r593 · Raw 4300–4304 · PDF page 137 · book page 115 · b02 · [[#Evidence r593|evidence]] for [[#^a-bae915e28c01|a-bae915e28c01]] [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r594 · Raw 4308–4310 · PDF page 137 · book page 115 · b03 · [[#Evidence r594|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r595 · Raw 4314–4316 · PDF page 137 · book page 115 · b04 · [[#Evidence r595|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r596 · Raw 4320–4322 · PDF page 137 · book page 115 · b05 · [[#Evidence r596|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r597 · Raw 4326–4330 · PDF page 137 · book page 115 · b06 · [[#Evidence r597|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r598 · Raw 4334–4336 · PDF page 137 · book page 115 · b07 · [[#Evidence r598|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r599 · Raw 4340–4344 · PDF page 137 · book page 115 · b08 · [[#Evidence r599|evidence]] for [[#^a-bae915e28c01|a-bae915e28c01]] [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r600 · Raw 4348–4351 · PDF page 137 · book page 115 · b09 · [[#Evidence r600|evidence]] for [[#^a-b8267cbc3654|a-b8267cbc3654]]
- r601 · Raw 4355–4360 · PDF page 137 · book page 115 · b10 · [[#Evidence r601|evidence]] for [[#^a-b8267cbc3654|a-b8267cbc3654]] [[#^a-82f5b05065d0|a-82f5b05065d0]]
- r602 · Raw 4364–4367 · PDF page 137 · book page 115 · b11 · navigation · Summary heading.
- r603 · Raw 4371–4382 · PDF page 137 · book page 115 · b12 · [[#Evidence r603|evidence]] for [[#^a-2dade3ffe451|a-2dade3ffe451]]
- r604 · Raw 4386–4391 · PDF page 137 · book page 115 · b13 · [[#Evidence r604|evidence]] for [[#^a-2dade3ffe451|a-2dade3ffe451]]
- r605 · Raw 4395–4398 · PDF page 137 · book page 115 · b14 · [[#Evidence r605|evidence]] for [[#^a-0aa14a4ccc71|a-0aa14a4ccc71]]
- r606 · Raw 4402–4412 · PDF page 137 · book page 115 · b15 · [[#Evidence r606|evidence]] for [[#^a-0aa14a4ccc71|a-0aa14a4ccc71]]
- r607 · Raw 4416–4416 · PDF page 137 · book page 115 · visual evidence · [[#Evidence r607|evidence]] for [[#^a-96f4079de8bf|a-96f4079de8bf]]
- r608 · Raw 4420–4423 · PDF page 138 · book page 116 · b01 · navigation · Running heading or folio retained at its original page.
- r609 · Raw 4427–4434 · PDF page 138 · book page 116 · b02 · [[#Evidence r609|evidence]] for [[#^a-2777d71520a7|a-2777d71520a7]]
- r610 · Raw 4438–4443 · PDF page 138 · book page 116 · b03 · [[#Evidence r610|evidence]] for [[#^a-a419f00bd37e|a-a419f00bd37e]]
- r611 · Raw 4447–4459 · PDF page 138 · book page 116 · b04 · [[#Evidence r611|evidence]] for [[#^a-a419f00bd37e|a-a419f00bd37e]]
- r612 · Raw 4463–4471 · PDF page 138 · book page 116 · b05 · [[#Evidence r612|evidence]] for [[#^a-2dade3ffe451|a-2dade3ffe451]]
- r613 · Raw 4475–4477 · PDF page 138 · book page 116 · b06 · navigation · Section or chapter heading.
- r614 · Raw 4481–4486 · PDF page 138 · book page 116 · b07 · [[#Evidence r614|evidence]] for [[#^a-808ef63498ca|a-808ef63498ca]]
- r615 · Raw 4490–4498 · PDF page 138 · book page 116 · b08 · [[#Evidence r615|evidence]] for [[#^a-808ef63498ca|a-808ef63498ca]]
- r616 · Raw 4502–4505 · PDF page 138 · book page 116 · b09 · [[#Evidence r616|evidence]] for [[#^a-808ef63498ca|a-808ef63498ca]]
- r617 · Raw 4509–4509 · PDF page 138 · book page 116 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r618 · Raw 4513–4516 · PDF page 139 · book page 117 · b01 · navigation · Running heading or folio retained at its original page.
- r619 · Raw 4520–4523 · PDF page 139 · book page 117 · b02 · [[#Evidence r619|evidence]] for [[#^a-808ef63498ca|a-808ef63498ca]]
- r620 · Raw 4527–4540 · PDF page 139 · book page 117 · b03 · [[#Evidence r620|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r621 · Raw 4544–4549 · PDF page 139 · book page 117 · b04 · [[#Evidence r621|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r622 · Raw 4553–4555 · PDF page 139 · book page 117 · b05 · [[#Evidence r622|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r623 · Raw 4559–4564 · PDF page 139 · book page 117 · b06 · [[#Evidence r623|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r624 · Raw 4568–4571 · PDF page 139 · book page 117 · b07 · [[#Evidence r624|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r625 · Raw 4575–4579 · PDF page 139 · book page 117 · b08 · [[#Evidence r625|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r626 · Raw 4583–4589 · PDF page 139 · book page 117 · b09 · [[#Evidence r626|evidence]] for [[#^a-bde90ce93f47|a-bde90ce93f47]] [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r627 · Raw 4593–4597 · PDF page 139 · book page 117 · b10 · [[#Evidence r627|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r628 · Raw 4601–4604 · PDF page 139 · book page 117 · b11 · [[#Evidence r628|evidence]] for [[#^a-1f96ae0a87ee|a-1f96ae0a87ee]]
- r629 · Raw 4608–4610 · PDF page 139 · book page 117 · b12 · [[#Evidence r629|evidence]] for [[#^a-d1c758a037be|a-d1c758a037be]]
- r630 · Raw 4614–4618 · PDF page 139 · book page 117 · b13 · [[#Evidence r630|evidence]] for [[#^a-d1c758a037be|a-d1c758a037be]]
- r631 · Raw 4622–4622 · PDF page 139 · book page 117 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r632 · Raw 4626–4626 · PDF page 140 · book page 118 · visual evidence · metadata · The original rendered page was visually verified as blank.
- s01 · Structured 3–3 · Monte Carlo Methods · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Monte Carlo Methods · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 113 · book page 91 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=113|PDF page 113]]

> ````text
> Chapter 5
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 113 · book page 91 · b03 · lines 17–29 · [[AI Engineer - Attachments/RLbook2020.pdf#page=113|PDF page 113]]

> ````text
> In this chapter we consider our ﬁrst learning methods for estimating value functions and
> discovering optimal policies. Unlike the previous chapter, here we do not assume complete
> knowledge of the environment. Monte Carlo methods require only experience—sample
> sequences of states, actions, and rewards from actual or simulated interaction with an
> environment. Learning from actual experience is striking because it requires no prior
> knowledge of the environment’s dynamics, yet can still attain optimal behavior. Learning
> from simulated experience is also powerful. Although a model is required, the model need
> only generate sample transitions, not the complete probability distributions of all possible
> transitions that is required for dynamic programming (DP). In surprisingly many cases it
> is easy to generate experience sampled according to the desired probability distributions,
> but infeasible to obtain the distributions in explicit form.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 113 · book page 91 · b04 · lines 33–44 · [[AI Engineer - Attachments/RLbook2020.pdf#page=113|PDF page 113]]

> ````text
> Monte Carlo methods are ways of solving the reinforcement learning problem based on
> averaging sample returns. To ensure that well-deﬁned returns are available, here we deﬁne
> Monte Carlo methods only for episodic tasks. That is, we assume experience is divided
> into episodes, and that all episodes eventually terminate no matter what actions are
> selected. Only on the completion of an episode are value estimates and policies changed.
> Monte Carlo methods can thus be incremental in an episode-by-episode sense, but not in
> a step-by-step (online) sense. The term “Monte Carlo” is often used more broadly for
> any estimation method whose operation involves a signiﬁcant random component. Here
> we use it speciﬁcally for methods based on averaging complete returns (as opposed to
> methods that learn from partial returns, considered in the next chapter).
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 113 · book page 91 · b05 · lines 48–57 · [[AI Engineer - Attachments/RLbook2020.pdf#page=113|PDF page 113]]

> ````text
> Monte Carlo methods sample and average returns for each state–action pair much like
> the bandit methods we explored in Chapter 2 sample and average rewards for each action.
> The main di↵erence is that now there are multiple states, each acting like a di↵erent
> bandit problem (like an associative-search or contextual bandit) and the di↵erent bandit
> problems are interrelated. That is, the return after taking an action in one state depends
> on the actions taken in later states in the same episode. Because all the action selections
> are undergoing learning, the problem becomes nonstationary from the point of view of
> the earlier state.
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b02 · lines 68–77 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> To handle the nonstationarity, we adapt the idea of general policy iteration (GPI)
> developed in Chapter 4 for DP. Whereas there we computed value functions from knowledge
> of the MDP, here we learn value functions from sample returns with the MDP. The value
> functions and corresponding policies still interact to attain optimality in essentially the
> same way (GPI). As in the DP chapter, ﬁrst we consider the prediction problem (the
> computation of v⇡and q⇡for a ﬁxed arbitrary policy ⇡) then policy improvement, and,
> ﬁnally, the control problem and its solution by GPI. Each of these ideas taken from DP
> is extended to the Monte Carlo case in which only sample experience is available.
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b03 · lines 81–84 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> 5.1
> Monte Carlo Prediction
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b04 · lines 88–90 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> We begin by considering Monte Carlo methods for learning the state-value function for a
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b05 · lines 94–100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> given policy. Recall that the value of a state is the expected return—expected cumulative
> future discounted reward—starting from that state. An obvious way to estimate it from
> experience, then, is simply to average the returns observed after visits to that state. As
> more returns are observed, the average should converge to the expected value. This idea
> underlies all Monte Carlo methods.
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b06 · lines 104–117 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> In particular, suppose we wish to estimate v⇡(s), the value of a state s under policy ⇡,
> given a set of episodes obtained by following ⇡and passing through s. Each occurrence
> of state s in an episode is called a visit to s. Of course, s may be visited multiple times
> in the same episode; let us call the ﬁrst time it is visited in an episode the ﬁrst visit
> to s. The ﬁrst-visit MC method estimates v⇡(s) as the average of the returns following
> ﬁrst visits to s, whereas the every-visit MC method averages the returns following all
> visits to s. These two Monte Carlo (MC) methods are very similar but have slightly
> di↵erent theoretical properties. First-visit MC has been most widely studied, dating back
> to the 1940s, and is the one we focus on in this chapter. Every-visit MC extends more
> naturally to function approximation and eligibility traces, as discussed in Chapters 9 and
> 12. First-visit MC is shown in procedural form in the box. Every-visit MC would be the
> same except without the check for St having occurred earlier in the episode.
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b07 · lines 121–123 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> First-visit MC prediction, for estimating V ⇡v⇡
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b08 · lines 127–130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> Input: a policy ⇡to be evaluated
> Initialize:
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b09 · lines 134–137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> V (s) 2 R, arbitrarily, for all s 2 S
> Returns(s) an empty list, for all s 2 S
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b10 · lines 141–143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> Loop forever (for each episode):
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b11 · lines 147–151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> Generate an episode following ⇡: S0, A0, R1, S1, A1, R2, . . . , ST −1, AT −1, RT
> G 0
> Loop for each step of episode, t = T −1, T −2, . . . , 0:
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b12 · lines 155–158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> G γG + Rt+1
> Unless St appears in S0, S1, . . . , St−1:
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · b13 · lines 162–165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> ````text
> Append G to Returns(St)
> V (St) average(Returns(St))
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 114 · book page 92 · visual evidence · lines 169–169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=114|PDF page 114]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=114|View original page]]

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 115 · book page 93 · b02 · lines 180–189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=115|PDF page 115]]

> ````text
> Both ﬁrst-visit MC and every-visit MC converge to v⇡(s) as the number of visits (or
> ﬁrst visits) to s goes to inﬁnity. This is easy to see for the case of ﬁrst-visit MC. In
> this case each return is an independent, identically distributed estimate of v⇡(s) with
> ﬁnite variance. By the law of large numbers the sequence of averages of these estimates
> converges to their expected value. Each average is itself an unbiased estimate, and the
> standard deviation of its error falls as 1/pn, where n is the number of returns averaged.
> Every-visit MC is less straightforward, but its estimates also converge quadratically to
> v⇡(s) (Singh and Sutton, 1996).
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 115 · book page 93 · b03 · lines 193–195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=115|PDF page 115]]

> ````text
> The use of Monte Carlo methods is best illustrated through an example.
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 115 · book page 93 · b04 · lines 199–213 · [[AI Engineer - Attachments/RLbook2020.pdf#page=115|PDF page 115]]

> ````text
> Example 5.1: Blackjack The object of the popular casino card game of blackjack is to
> obtain cards the sum of whose numerical values is as great as possible without exceeding
> 21. All face cards count as 10, and an ace can count either as 1 or as 11. We consider
> the version in which each player competes independently against the dealer. The game
> begins with two cards dealt to both dealer and player. One of the dealer’s cards is face
> up and the other is face down. If the player has 21 immediately (an ace and a 10-card),
> it is called a natural. He then wins unless the dealer also has a natural, in which case the
> game is a draw. If the player does not have a natural, then he can request additional
> cards, one by one (hits), until he either stops (sticks) or exceeds 21 (goes bust). If he goes
> bust, he loses; if he sticks, then it becomes the dealer’s turn. The dealer hits or sticks
> according to a ﬁxed strategy without choice: he sticks on any sum of 17 or greater, and
> hits otherwise. If the dealer goes bust, then the player wins; otherwise, the outcome—win,
> lose, or draw—is determined by whose ﬁnal sum is closer to 21.
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 115 · book page 93 · b05 · lines 217–230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=115|PDF page 115]]

> ````text
> Playing blackjack is naturally formulated as an episodic ﬁnite MDP. Each game of
> blackjack is an episode. Rewards of +1, −1, and 0 are given for winning, losing, and
> drawing, respectively. All rewards within a game are zero, and we do not discount (γ = 1);
> therefore these terminal rewards are also the returns. The player’s actions are to hit or
> to stick. The states depend on the player’s cards and the dealer’s showing card. We
> assume that cards are dealt from an inﬁnite deck (i.e., with replacement) so that there is
> no advantage to keeping track of the cards already dealt. If the player holds an ace that
> he could count as 11 without going bust, then the ace is said to be usable. In this case
> it is always counted as 11 because counting it as 1 would make the sum 11 or less, in
> which case there is no decision to be made because, obviously, the player should always
> hit. Thus, the player makes decisions on the basis of three variables: his current sum
> (12–21), the dealer’s one showing card (ace–10), and whether or not he holds a usable
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 115 · book page 93 · b06 · lines 234–236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=115|PDF page 115]]

> ````text
> ace. This makes for a total of 200 states.
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 115 · book page 93 · b07 · lines 240–248 · [[AI Engineer - Attachments/RLbook2020.pdf#page=115|PDF page 115]]

> ````text
> Consider the policy that sticks if the player’s sum is 20 or 21, and otherwise hits. To
> ﬁnd the state-value function for this policy by a Monte Carlo approach, one simulates
> many blackjack games using the policy and averages the returns following each state.
> In this way, we obtained the estimates of the state-value function shown in Figure 5.1.
> The estimates for states with a usable ace are less certain and less regular because these
> states are less common. In any event, after 500,000 games the value function is very well
> approximated.
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 115 · book page 93 · visual evidence · lines 252–252 · [[AI Engineer - Attachments/RLbook2020.pdf#page=115|PDF page 115]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=115|View original page]]

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b02 · lines 263–266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> After 500,000 episodes
> After 10,000 episodes
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b03 · lines 270–272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> +1
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b04 · lines 276–278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> Usable
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b05 · lines 282–284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> ace
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b06 · lines 288–290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> !1
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b07 · lines 294–296 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> 21
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b08 · lines 300–303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> No
> usable
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b09 · lines 307–309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> ace
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b10 · lines 313–315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> Player sum
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b11 · lines 319–321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> 12
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b12 · lines 325–329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> A
> Dealer showing
> 10
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b13 · lines 333–336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> Figure 5.1: Approximate state-value functions for the blackjack policy that sticks only on 20
> or 21, computed by Monte Carlo policy evaluation.
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b14 · lines 340–346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> Exercise 5.1 Consider the diagrams on the right in Figure 5.1. Why does the estimated
> value function jump up for the last two rows in the rear? Why does it drop o↵for the
> whole last row on the left? Why are the frontmost values higher in the upper diagrams
> than in the lower?
> ⇤
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b15 · lines 350–352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> Exercise 5.2 Suppose every-visit MC was used instead of ﬁrst-visit MC on the blackjack
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b16 · lines 356–359 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> task. Would you expect the results to be very di↵erent? Why or why not?
> ⇤
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b17 · lines 363–370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> Although we have complete knowledge of the environment in the blackjack task, it
> would not be easy to apply DP methods to compute the value function. DP methods
> require the distribution of next events—in particular, they require the environments
> dynamics as given by the four-argument function p—and it is not easy to determine
> this for blackjack. For example, suppose the player’s sum is 14 and he chooses to stick.
> What is his probability of terminating with a reward of +1 as a function of the dealer’s
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b18 · lines 374–380 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> showing card? All of the probabilities must be computed before DP can be applied, and
> such computations are often complex and error-prone. In contrast, generating the sample
> games required by Monte Carlo methods is easy. This is the case surprisingly often; the
> ability of Monte Carlo methods to work with sample episodes alone can be a signiﬁcant
> advantage even when one has complete knowledge of the environment’s dynamics.
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · b19 · lines 384–390 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> ````text
> Can we generalize the idea of backup diagrams to Monte Carlo algorithms? The
> general idea of a backup diagram is to show at the top the root node to be updated and
> to show below all the transitions and leaf nodes whose rewards and estimated values
> contribute to the update. For Monte Carlo estimation of v⇡, the root is a state node, and
> below it is the entire trajectory of transitions along a particular single episode, ending
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 116 · book page 94 · visual evidence · lines 394–394 · [[AI Engineer - Attachments/RLbook2020.pdf#page=116|PDF page 116]]

> Page inventory records 0 embedded image placements and 43 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=116|View original page]]

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · b02 · lines 405–412 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> ````text
> at the terminal state, as shown to the right. Whereas the DP diagram (page 59)
> shows all possible transitions, the Monte Carlo diagram shows only those sampled
> on the one episode. Whereas the DP diagram includes only one-step transitions,
> the Monte Carlo diagram goes all the way to the end of the episode. These
> di↵erences in the diagrams accurately reﬂect the fundamental di↵erences between
> the algorithms.
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · b03 · lines 416–421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> ````text
> An important fact about Monte Carlo methods is that the estimates for each
> state are independent. The estimate for one state does not build upon the estimate
> of any other state, as is the case in DP. In other words, Monte Carlo methods do
> not bootstrap as we deﬁned it in the previous chapter.
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · b04 · lines 425–433 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> ````text
> In particular, note that the computational expense of estimating the value of
> a single state is independent of the number of states. This can make Monte Carlo
> methods particularly attractive when one requires the value of only one or a subset
> of states. One can generate many sample episodes starting from the states of interest,
> averaging returns from only these states, ignoring all others. This is a third advantage
> Monte Carlo methods can have over DP methods (after the ability to learn from actual
> experience and from simulated experience).
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · b05 · lines 437–439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> ````text
> A bubble on a wire loop.
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · b06 · lines 443–447 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> ````text
> From Hersh and Griego (1969). Reproduced with
> permission. ©1969 Scientiﬁc American, a divi-
> sion of Nature America, Inc. All rights reserved.
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · b07 · lines 451–473 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> ````text
> Example 5.2: Soap Bubble
> Suppose a wire
> frame forming a closed loop is dunked in soapy
> water to form a soap surface or bubble conform-
> ing at its edges to the wire frame. If the geom-
> etry of the wire frame is irregular but known,
> how can you compute the shape of the surface?
> The shape has the property that the total force
> on each point exerted by neighboring points is
> zero (or else the shape would change). This
> means that the surface’s height at any point is
> the average of its heights at points in a small
> circle around that point. In addition, the sur-
> face must meet at its boundaries with the wire
> frame. The usual approach to problems of this
> kind is to put a grid over the area covered by
> the surface and solve for its height at the grid points by an iterative computation. Grid
> points at the boundary are forced to the wire frame, and all others are adjusted toward
> the average of the heights of their four nearest neighbors. This process then iterates, much
> like DP’s iterative policy evaluation, and ultimately converges to a close approximation
> to the desired surface.
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · b08 · lines 477–485 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> ````text
> This is similar to the kind of problem for which Monte Carlo methods were originally
> designed. Instead of the iterative computation described above, imagine standing on the
> surface and taking a random walk, stepping randomly from grid point to neighboring
> grid point, with equal probability, until you reach the boundary. It turns out that the
> expected value of the height at the boundary is a close approximation to the height of
> the desired surface at the starting point (in fact, it is exactly the value computed by the
> iterative method described above). Thus, one can closely approximate the height of the
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 117 · book page 95 · visual evidence · lines 489–489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=117|PDF page 117]]

> Page inventory records 2 embedded image placements and 35 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=117|View original page]]

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 118 · book page 96 · b02 · lines 500–505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=118|PDF page 118]]

> ````text
> surface at a point by simply averaging the boundary heights of many walks started at
> the point. If one is interested in only the value at one point, or any ﬁxed small set of
> points, then this Monte Carlo method can be far more eﬃcient than the iterative method
> based on local consistency.
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 118 · book page 96 · b03 · lines 509–512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=118|PDF page 118]]

> ````text
> 5.2
> Monte Carlo Estimation of Action Values
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 118 · book page 96 · b04 · lines 516–525 · [[AI Engineer - Attachments/RLbook2020.pdf#page=118|PDF page 118]]

> ````text
> If a model is not available, then it is particularly useful to estimate action values (the
> values of state–action pairs) rather than state values. With a model, state values alone are
> suﬃcient to determine a policy; one simply looks ahead one step and chooses whichever
> action leads to the best combination of reward and next state, as we did in the chapter on
> DP. Without a model, however, state values alone are not suﬃcient. One must explicitly
> estimate the value of each action in order for the values to be useful in suggesting a policy.
> Thus, one of our primary goals for Monte Carlo methods is to estimate q⇤. To achieve
> this, we ﬁrst consider the policy evaluation problem for action values.
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 118 · book page 96 · b05 · lines 529–541 · [[AI Engineer - Attachments/RLbook2020.pdf#page=118|PDF page 118]]

> ````text
> The policy evaluation problem for action values is to estimate q⇡(s, a), the expected
> return when starting in state s, taking action a, and thereafter following policy ⇡. The
> Monte Carlo methods for this are essentially the same as just presented for state values,
> except now we talk about visits to a state–action pair rather than to a state. A state–
> action pair s, a is said to be visited in an episode if ever the state s is visited and action
> a is taken in it. The every-visit MC method estimates the value of a state–action pair
> as the average of the returns that have followed all the visits to it. The ﬁrst-visit MC
> method averages the returns following the ﬁrst time in each episode that the state was
> visited and the action was selected. These methods converge quadratically, as before, to
> the true expected values as the number of visits to each state–action pair approaches
> inﬁnity.
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 118 · book page 96 · b06 · lines 545–553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=118|PDF page 118]]

> ````text
> The only complication is that many state–action pairs may never be visited. If ⇡is
> a deterministic policy, then in following ⇡one will observe returns only for one of the
> actions from each state. With no returns to average, the Monte Carlo estimates of the
> other actions will not improve with experience. This is a serious problem because the
> purpose of learning action values is to help in choosing among the actions available in
> each state. To compare alternatives we need to estimate the value of all the actions from
> each state, not just the one we currently favor.
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 118 · book page 96 · b07 · lines 557–565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=118|PDF page 118]]

> ````text
> This is the general problem of maintaining exploration, as discussed in the context
> of the k-armed bandit problem in Chapter 2. For policy evaluation to work for action
> values, we must assure continual exploration. One way to do this is by specifying that
> the episodes start in a state–action pair, and that every pair has a nonzero probability of
> being selected as the start. This guarantees that all state–action pairs will be visited an
> inﬁnite number of times in the limit of an inﬁnite number of episodes. We call this the
> assumption of exploring starts.
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 118 · book page 96 · b08 · lines 569–574 · [[AI Engineer - Attachments/RLbook2020.pdf#page=118|PDF page 118]]

> ````text
> The assumption of exploring starts is sometimes useful, but of course it cannot be
> relied upon in general, particularly when learning directly from actual interaction with an
> environment. In that case the starting conditions are unlikely to be so helpful. The most
> common alternative approach to assuring that all state–action pairs are encountered is
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b02 · lines 589–594 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> to consider only policies that are stochastic with a nonzero probability of selecting all
> actions in each state. We discuss two important variants of this approach in later sections.
> For now, we retain the assumption of exploring starts and complete the presentation of a
> full Monte Carlo control method.
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b03 · lines 598–601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> Exercise 5.3 What is the backup diagram for Monte Carlo estimation of q⇡?
> ⇤
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b04 · lines 605–608 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> 5.3
> Monte Carlo Control
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b05 · lines 612–614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> We are now ready to consider how Monte Carlo estimation can be used in control, that
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b06 · lines 618–621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> is, to approximate optimal policies. The overall idea is to proceed according to the same
> pattern as in the DP chapter, that is, according to the idea of generalized policy iteration
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b07 · lines 625–627 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> evaluation
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b08 · lines 631–633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> Q ⇝q⇡
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b09 · lines 637–640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> ⇡
> Q
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b10 · lines 644–646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> ⇡⇝greedy(Q)
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b11 · lines 650–652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> improvement
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b12 · lines 656–666 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> (GPI). In GPI one maintains both an approximate policy and
> an approximate value function. The value function is repeatedly
> altered to more closely approximate the value function for the
> current policy, and the policy is repeatedly improved with respect
> to the current value function, as suggested by the diagram to
> the right. These two kinds of changes work against each other to
> some extent, as each creates a moving target for the other, but
> together they cause both policy and value function to approach
> optimality.
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b13 · lines 670–676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> To begin, let us consider a Monte Carlo version of classical policy iteration.
> In
> this method, we perform alternating complete steps of policy evaluation and policy
> improvement, beginning with an arbitrary policy ⇡0 and ending with the optimal policy
> and optimal action-value function:
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b14 · lines 680–682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> ⇡0
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b15 · lines 686–689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> E
> −! q⇡0
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b16 · lines 693–696 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> I
> −! ⇡1
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b17 · lines 700–703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> E
> −! q⇡1
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b18 · lines 707–710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> I
> −! ⇡2
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b19 · lines 714–717 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> E
> −! · · ·
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b20 · lines 721–724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> I
> −! ⇡⇤
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b21 · lines 728–731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> E
> −! q⇤,
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b22 · lines 735–737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> where
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b23 · lines 741–744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> E
> −! denotes a complete policy evaluation and
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b24 · lines 748–757 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> I
> −! denotes a complete policy
> improvement. Policy evaluation is done exactly as described in the preceding section.
> Many episodes are experienced, with the approximate action-value function approaching
> the true function asymptotically. For the moment, let us assume that we do indeed
> observe an inﬁnite number of episodes and that, in addition, the episodes are generated
> with exploring starts. Under these assumptions, the Monte Carlo methods will compute
> each q⇡k exactly, for arbitrary ⇡k.
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b25 · lines 761–767 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> Policy improvement is done by making the policy greedy with respect to the current
> value function. In this case we have an action-value function, and therefore no model is
> needed to construct the greedy policy. For any action-value function q, the corresponding
> greedy policy is the one that, for each s 2 S, deterministically chooses an action with
> maximal action-value:
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b26 · lines 771–773 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> ⇡(s) .= arg max
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b27 · lines 777–781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> a
> q(s, a).
> (5.1)
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · b28 · lines 785–788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> ````text
> Policy improvement then can be done by constructing each ⇡k+1 as the greedy policy
> with respect to q⇡k. The policy improvement theorem (Section 4.2) then applies to ⇡k
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 119 · book page 97 · visual evidence · lines 792–792 · [[AI Engineer - Attachments/RLbook2020.pdf#page=119|PDF page 119]]

> Page inventory records 0 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=119|View original page]]

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b02 · lines 803–805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> and ⇡k+1 because, for all s 2 S,
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b03 · lines 809–813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> q⇡k(s, ⇡k+1(s))
> =
> q⇡k(s, argmax
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b04 · lines 817–820 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> a
> q⇡k(s, a))
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b05 · lines 824–827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> =
> max
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b06 · lines 831–834 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> a
> q⇡k(s, a)
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b07 · lines 838–841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> ≥
> q⇡k(s, ⇡k(s))
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b08 · lines 845–848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> ≥
> v⇡k(s).
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b09 · lines 852–858 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> As we discussed in the previous chapter, the theorem assures us that each ⇡k+1 is uniformly
> better than ⇡k, or just as good as ⇡k, in which case they are both optimal policies. This
> in turn assures us that the overall process converges to the optimal policy and optimal
> value function. In this way Monte Carlo methods can be used to ﬁnd optimal policies
> given only sample episodes and no other knowledge of the environment’s dynamics.
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b10 · lines 862–868 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> We made two unlikely assumptions above in order to easily obtain this guarantee of
> convergence for the Monte Carlo method. One was that the episodes have exploring
> starts, and the other was that policy evaluation could be done with an inﬁnite number of
> episodes. To obtain a practical algorithm we will have to remove both assumptions. We
> postpone consideration of the ﬁrst assumption until later in this chapter.
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b11 · lines 872–884 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> For now we focus on the assumption that policy evaluation operates on an inﬁnite
> number of episodes. This assumption is relatively easy to remove. In fact, the same issue
> arises even in classical DP methods such as iterative policy evaluation, which also converge
> only asymptotically to the true value function. In both DP and Monte Carlo cases there
> are two ways to solve the problem. One is to hold ﬁrm to the idea of approximating q⇡k
> in each policy evaluation. Measurements and assumptions are made to obtain bounds
> on the magnitude and probability of error in the estimates, and then suﬃcient steps are
> taken during each policy evaluation to assure that these bounds are suﬃciently small.
> This approach can probably be made completely satisfactory in the sense of guaranteeing
> correct convergence up to some level of approximation. However, it is also likely to require
> far too many episodes to be useful in practice on any but the smallest problems.
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b12 · lines 888–894 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> There is a second approach to avoiding the inﬁnite number of episodes nominally
> required for policy evaluation, in which we give up trying to complete policy evaluation
> before returning to policy improvement. On each evaluation step we move the value
> function toward q⇡k, but we do not expect to actually get close except over many steps.
> We used this idea when we ﬁrst introduced the idea of GPI in Section 4.6. One extreme
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b13 · lines 898–903 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> form of the idea is value iteration, in which only one iteration of iterative policy evaluation
> is performed between each step of policy improvement. The in-place version of value
> iteration is even more extreme; there we alternate between improvement and evaluation
> steps for single states.
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b14 · lines 907–913 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> For Monte Carlo policy iteration it is natural to alternate between evaluation and
> improvement on an episode-by-episode basis. After each episode, the observed returns
> are used for policy evaluation, and then the policy is improved at all the states visited in
> the episode. A complete simple algorithm along these lines, which we call Monte Carlo
> ES, for Monte Carlo with Exploring Starts, is given in pseudocode in the box on the next
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 120 · book page 98 · b15 · lines 917–919 · [[AI Engineer - Attachments/RLbook2020.pdf#page=120|PDF page 120]]

> ````text
> page.
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b02 · lines 934–936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> Monte Carlo ES (Exploring Starts), for estimating ⇡⇡⇡⇤
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b03 · lines 940–942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> Initialize:
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b04 · lines 946–950 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> ⇡(s) 2 A(s) (arbitrarily), for all s 2 S
> Q(s, a) 2 R (arbitrarily), for all s 2 S, a 2 A(s)
> Returns(s, a) empty list, for all s 2 S, a 2 A(s)
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b05 · lines 954–956 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> Loop forever (for each episode):
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b06 · lines 960–965 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> Choose S0 2 S, A0 2 A(S0) randomly such that all pairs have probability > 0
> Generate an episode from S0, A0, following ⇡: S0, A0, R1, . . . , ST −1, AT −1, RT
> G 0
> Loop for each step of episode, t = T −1, T −2, . . . , 0:
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b07 · lines 969–972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> G γG + Rt+1
> Unless the pair St, At appears in S0, A0, S1, A1 . . . , St−1, At−1:
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b08 · lines 976–980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> Append G to Returns(St, At)
> Q(St, At) average(Returns(St, At))
> ⇡(St) argmaxa Q(St, a)
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b09 · lines 984–986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> Exercise 5.4 The pseudocode for Monte Carlo ES is ineﬃcient because, for each state–
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b10 · lines 990–996 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> action pair, it maintains a list of all returns and repeatedly calculates their mean. It would
> be more eﬃcient to use techniques similar to those explained in Section 2.4 to maintain
> just the mean and a count (for each state–action pair) and update them incrementally.
> Describe how the pseudocode would be altered to achieve this.
> ⇤
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b11 · lines 1000–1010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> In Monte Carlo ES, all the returns for each state–action pair are accumulated and
> averaged, irrespective of what policy was in force when they were observed. It is easy
> to see that Monte Carlo ES cannot converge to any suboptimal policy. If it did, then
> the value function would eventually converge to the value function for that policy, and
> that in turn would cause the policy to change. Stability is achieved only when both
> the policy and the value function are optimal. Convergence to this optimal ﬁxed point
> seems inevitable as the changes to the action-value function decrease over time, but has
> not yet been formally proved. In our opinion, this is one of the most fundamental open
> theoretical questions in reinforcement learning (for a partial solution, see Tsitsiklis, 2002).
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · b12 · lines 1014–1027 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> ````text
> Example 5.3: Solving Blackjack It is straightforward to apply Monte Carlo ES to
> blackjack. Because the episodes are all simulated games, it is easy to arrange for exploring
> starts that include all possibilities. In this case one simply picks the dealer’s cards, the
> player’s sum, and whether or not the player has a usable ace, all at random with equal
> probability. As the initial policy we use the policy evaluated in the previous blackjack
> example, that which sticks only on 20 or 21. The initial action-value function can be zero
> for all state–action pairs. Figure 5.2 shows the optimal policy for blackjack found by
> Monte Carlo ES. This policy is the same as the “basic” strategy of Thorp (1966) with the
> sole exception of the leftmost notch in the policy for a usable ace, which is not present
> in Thorp’s strategy. We are uncertain of the reason for this discrepancy, but conﬁdent
> that what is shown here is indeed the optimal policy for the version of blackjack we have
> described.
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 121 · book page 99 · visual evidence · lines 1031–1031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=121|PDF page 121]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=121|View original page]]

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b02 · lines 1042–1044 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> v*
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b03 · lines 1048–1050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> V*
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b04 · lines 1054–1056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> !*
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b05 · lines 1060–1063 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> *
> *
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b06 · lines 1067–1069 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 0
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b07 · lines 1073–1075 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 21
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b08 · lines 1079–1083 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> STICK
> 20
> 19
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b09 · lines 1087–1089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Usable
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b10 · lines 1093–1095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> +1
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b11 · lines 1099–1101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 21
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b12 · lines 1105–1107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 21
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b13 · lines 1111–1113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> ace
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b14 · lines 1117–1119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> "1
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b15 · lines 1123–1125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> HIT
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b16 · lines 1129–1131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> A
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b17 · lines 1135–1144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 11
> 12
> 13
> 14
> 15
> 16
> 17
> 18
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b18 · lines 1148–1150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Player sum
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b19 · lines 1154–1157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 10
> A 2 3 4 5 6 7 8 9
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b20 · lines 1161–1163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Dealer showing
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b21 · lines 1167–1169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 12
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b22 · lines 1173–1175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 12
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b23 · lines 1179–1182 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 10
> A
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b24 · lines 1186–1188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 10
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b25 · lines 1192–1194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 21
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b26 · lines 1198–1200 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 20
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b27 · lines 1204–1207 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> STICK
> 19
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b28 · lines 1211–1213 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> +1
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b29 · lines 1217–1219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 21
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b30 · lines 1223–1225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 21
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b31 · lines 1229–1232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> No
> usable
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b32 · lines 1236–1238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> "1
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b33 · lines 1242–1244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> ace
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b34 · lines 1248–1250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> A
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b35 · lines 1254–1256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> HIT
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b36 · lines 1260–1262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Player sum
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b37 · lines 1266–1275 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 11
> 12
> 13
> 14
> 15
> 16
> 17
> 18
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b38 · lines 1279–1281 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Player sum
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b39 · lines 1285–1288 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 10
> A 2 3 4 5 6 7 8 9
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b40 · lines 1292–1294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Player sum
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b41 · lines 1298–1300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Dealer showing
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b42 · lines 1304–1306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Dealer showing
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b43 · lines 1310–1312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Dealer showing
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b44 · lines 1316–1318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 12
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b45 · lines 1322–1324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 12
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b46 · lines 1328–1331 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 10
> A
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b47 · lines 1335–1337 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 10
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b48 · lines 1341–1345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> Figure 5.2: The optimal policy and state-value function for blackjack, found by Monte Carlo
> ES. The state-value function shown was computed from the action-value function found by
> Monte Carlo ES.
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b49 · lines 1349–1352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> 5.4
> Monte Carlo Control without Exploring Starts
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b50 · lines 1356–1366 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> How can we avoid the unlikely assumption of exploring starts? The only general way to
> ensure that all actions are selected inﬁnitely often is for the agent to continue to select
> them. There are two approaches to ensuring this, resulting in what we call on-policy
> methods and o↵-policy methods. On-policy methods attempt to evaluate or improve the
> policy that is used to make decisions, whereas o↵-policy methods evaluate or improve
> a policy di↵erent from that used to generate the data. The Monte Carlo ES method
> developed above is an example of an on-policy method. In this section we show how an
> on-policy Monte Carlo control method can be designed that does not use the unrealistic
> assumption of exploring starts. O↵-policy methods are considered in the next section.
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · b51 · lines 1370–1388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> ````text
> In on-policy control methods the policy is generally soft, meaning that ⇡(a|s) > 0
> for all s 2 S and all a 2 A(s), but gradually shifted closer and closer to a deterministic
> optimal policy. Many of the methods discussed in Chapter 2 provide mechanisms for
> this. The on-policy method we present in this section uses "-greedy policies, meaning
> that most of the time they choose an action that has maximal estimated action value,
> but with probability " they instead select an action at random. That is, all nongreedy
> actions are given the minimal probability of selection,
> "
> |A(s)|, and the remaining bulk of
> the probability, 1 −" +
> "
> |A(s)|, is given to the greedy action. The "-greedy policies are
> examples of "-soft policies, deﬁned as policies for which ⇡(a|s) ≥
> "
> |A(s)| for all states and
> actions, for some " > 0. Among "-soft policies, "-greedy policies are in some sense those
> that are closest to greedy.
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 122 · book page 100 · visual evidence · lines 1392–1392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=122|PDF page 122]]

> Page inventory records 0 embedded image placements and 103 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=122|View original page]]

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b02 · lines 1403–1411 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> The overall idea of on-policy Monte Carlo control is still that of GPI. As in Monte
> Carlo ES, we use ﬁrst-visit MC methods to estimate the action-value function for the
> current policy. Without the assumption of exploring starts, however, we cannot simply
> improve the policy by making it greedy with respect to the current value function, because
> that would prevent further exploration of nongreedy actions. Fortunately, GPI does not
> require that the policy be taken all the way to a greedy policy, only that it be moved
> toward a greedy policy. In our on-policy method we will move it only to an "-greedy
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b03 · lines 1415–1418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> policy. For any "-soft policy, ⇡, any "-greedy policy with respect to q⇡is guaranteed to
> be better than or equal to ⇡. The complete algorithm is given in the box below.
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b04 · lines 1422–1424 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> On-policy ﬁrst-visit MC control (for "-soft policies), estimates ⇡⇡⇡⇤
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b05 · lines 1428–1431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> Algorithm parameter: small " > 0
> Initialize:
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b06 · lines 1435–1439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> ⇡ an arbitrary "-soft policy
> Q(s, a) 2 R (arbitrarily), for all s 2 S, a 2 A(s)
> Returns(s, a) empty list, for all s 2 S, a 2 A(s)
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b07 · lines 1443–1445 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> Repeat forever (for each episode):
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b08 · lines 1449–1453 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> Generate an episode following ⇡: S0, A0, R1, . . . , ST −1, AT −1, RT
> G 0
> Loop for each step of episode, t = T −1, T −2, . . . , 0:
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b09 · lines 1457–1460 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> G γG + Rt+1
> Unless the pair St, At appears in S0, A0, S1, A1 . . . , St−1, At−1:
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b10 · lines 1464–1470 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> Append G to Returns(St, At)
> Q(St, At) average(Returns(St, At))
> A⇤ argmaxa Q(St, a)
> (with ties broken arbitrarily)
> For all a 2 A(St):
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b11 · lines 1474–1477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> 1 −" + "/|A(St)|
> if a = A⇤
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b12 · lines 1481–1483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> ⇡(a|St) 
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b13 · lines 1487–1489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> ⇢
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b14 · lines 1493–1496 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> "/|A(St)|
> if a 6= A⇤
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b15 · lines 1500–1504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> That any "-greedy policy with respect to q⇡is an improvement over any "-soft policy
> ⇡is assured by the policy improvement theorem. Let ⇡0 be the "-greedy policy. The
> conditions of the policy improvement theorem apply because for any s 2 S:
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b16 · lines 1508–1510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> q⇡(s, ⇡0(s)) =
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b17 · lines 1514–1516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> ⇡0(a|s)q⇡(s, a)
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b18 · lines 1520–1522 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> a
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b19 · lines 1526–1528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> X
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b20 · lines 1532–1536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> a
> q⇡(s, a)
> (5.2)
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b21 · lines 1540–1542 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> q⇡(s, a) + (1 −") max
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b22 · lines 1546–1548 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> a
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b23 · lines 1552–1556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> =
> "
> |A(s)|
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b24 · lines 1560–1562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> X
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b25 · lines 1566–1568 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> q⇡(s, a) + (1 −")
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b26 · lines 1572–1574 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> a
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b27 · lines 1578–1580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> a
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b28 · lines 1584–1588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> ≥
> "
> |A(s)|
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b29 · lines 1592–1598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> ⇡(a|s) −
> "
> |A(s)|
> 1 −"
> q⇡(s, a)
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b30 · lines 1602–1604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> X
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · b31 · lines 1608–1610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> ````text
> X
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 123 · book page 101 · visual evidence · lines 1614–1614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=123|PDF page 123]]

> Page inventory records 0 embedded image placements and 7 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=123|View original page]]

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b02 · lines 1625–1627 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> (the sum is a weighted average with nonnegative weights summing to 1, and as such it
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b03 · lines 1631–1633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> must be less than or equal to the largest number averaged)
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b04 · lines 1637–1639 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> q⇡(s, a) +
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b05 · lines 1643–1645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> ⇡(a|s)q⇡(s, a)
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b06 · lines 1649–1651 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b07 · lines 1655–1657 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b08 · lines 1661–1663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b09 · lines 1667–1671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> =
> "
> |A(s)|
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b10 · lines 1675–1679 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> q⇡(s, a) −
> "
> |A(s)|
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b11 · lines 1683–1685 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b12 · lines 1689–1691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b13 · lines 1695–1697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b14 · lines 1701–1703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> = v⇡(s).
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b15 · lines 1707–1711 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> Thus, by the policy improvement theorem, ⇡0 ≥⇡(i.e., v⇡0(s) ≥v⇡(s), for all s 2 S). We
> now prove that equality can hold only when both ⇡0 and ⇡are optimal among the "-soft
> policies, that is, when they are better than or equal to all other "-soft policies.
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b16 · lines 1715–1727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> Consider a new environment that is just like the original environment, except with the
> requirement that policies be "-soft “moved inside” the environment. The new environment
> has the same action and state set as the original and behaves as follows. If in state s
> and taking action a, then with probability 1 −" the new environment behaves exactly
> like the old environment. With probability " it repicks the action at random, with equal
> probabilities, and then behaves like the old environment with the new, random action.
> The best one can do in this new environment with general policies is the same as the
> best one could do in the original environment with "-soft policies. Let ev⇤and eq⇤denote
> the optimal value functions for the new environment. Then a policy ⇡is optimal among
> "-soft policies if and only if v⇡= ev⇤. We know that ev⇤is the unique solution to the
> Bellman optimality equation (3.19) with altered transition probabilities:
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b17 · lines 1731–1733 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b18 · lines 1737–1739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> (1 −")p(s0, r|s, a) +
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b19 · lines 1743–1745 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> s0,r
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b20 · lines 1749–1751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a0
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b21 · lines 1755–1758 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> "
> |A(s)|p(s0, r|s, a0)
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b22 · lines 1762–1764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> h
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b23 · lines 1768–1770 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> ih
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b24 · lines 1774–1776 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> i
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b25 · lines 1780–1782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b26 · lines 1786–1788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b27 · lines 1792–1794 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> ev⇤(s) = max
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b28 · lines 1798–1800 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> r + γev⇤(s0)
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b29 · lines 1804–1806 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b30 · lines 1810–1812 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> = (1 −") max
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b31 · lines 1816–1818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b32 · lines 1822–1824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> s0,r
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b33 · lines 1828–1830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> h
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b34 · lines 1834–1836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> i
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b35 · lines 1840–1842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b36 · lines 1846–1848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> r + γev⇤(s0)
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b37 · lines 1852–1854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> .
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b38 · lines 1858–1860 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b39 · lines 1864–1866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b40 · lines 1870–1872 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> s0,r
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b41 · lines 1876–1880 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> +
> "
> |A(s)|
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b42 · lines 1884–1886 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> h
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b43 · lines 1890–1892 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> i
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b44 · lines 1896–1898 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b45 · lines 1902–1904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b46 · lines 1908–1910 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> r + γev⇤(s0)
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b47 · lines 1914–1916 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> When equality holds and the "-soft policy ⇡is no longer improved, then we also know,
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b48 · lines 1920–1922 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> from (5.2), that
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b49 · lines 1926–1928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> q⇡(s, a)
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b50 · lines 1932–1936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> v⇡(s)
> =
> (1 −") max
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b51 · lines 1940–1942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b52 · lines 1946–1951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> q⇡(s, a) +
> "
> |A(s)|
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b53 · lines 1955–1957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b54 · lines 1961–1963 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> r + γv⇡(s0)
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b55 · lines 1967–1969 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b56 · lines 1973–1976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> =
> (1 −") max
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b57 · lines 1980–1982 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b58 · lines 1986–1988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> s0,r
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b59 · lines 1992–1994 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> h
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b60 · lines 1998–2000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> i
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b61 · lines 2004–2006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b62 · lines 2010–2012 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> .
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b63 · lines 2016–2018 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> r + γv⇡(s0)
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b64 · lines 2022–2024 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b65 · lines 2028–2030 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> a
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b66 · lines 2034–2036 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> s0,r
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b67 · lines 2040–2044 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> +
> "
> |A(s)|
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b68 · lines 2048–2050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> h
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b69 · lines 2054–2056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> i
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b70 · lines 2060–2062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b71 · lines 2066–2068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> X
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b72 · lines 2072–2075 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> However, this equation is the same as the previous one, except for the substitution of v⇡
> for ev⇤. Because ev⇤is the unique solution, it must be that v⇡= ev⇤.
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · b73 · lines 2079–2084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> ````text
> In essence, we have shown in the last few pages that policy iteration works for "-soft
> policies. Using the natural notion of greedy policy for "-soft policies, one is assured of
> improvement on every step, except when the best policy has been found among the "-soft
> policies. This analysis is independent of how the action-value functions are determined
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 124 · book page 102 · visual evidence · lines 2088–2088 · [[AI Engineer - Attachments/RLbook2020.pdf#page=124|PDF page 124]]

> Page inventory records 0 embedded image placements and 7 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=124|View original page]]

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 125 · book page 103 · b02 · lines 2099–2105 · [[AI Engineer - Attachments/RLbook2020.pdf#page=125|PDF page 125]]

> ````text
> at each stage, but it does assume that they are computed exactly.
> This brings us to
> roughly the same point as in the previous section. Now we only achieve the best policy
> among the "-soft policies, but on the other hand, we have eliminated the assumption of
> exploring starts.
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 125 · book page 103 · b03 · lines 2109–2112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=125|PDF page 125]]

> ````text
> 5.5
> O↵-policy Prediction via Importance Sampling
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 125 · book page 103 · b04 · lines 2116–2127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=125|PDF page 125]]

> ````text
> All learning control methods face a dilemma: They seek to learn action values conditional
> on subsequent optimal behavior, but they need to behave non-optimally in order to
> explore all actions (to ﬁnd the optimal actions). How can they learn about the optimal
> policy while behaving according to an exploratory policy? The on-policy approach in the
> preceding section is actually a compromise—it learns action values not for the optimal
> policy, but for a near-optimal policy that still explores. A more straightforward approach
> is to use two policies, one that is learned about and that becomes the optimal policy, and
> one that is more exploratory and is used to generate behavior. The policy being learned
> about is called the target policy, and the policy used to generate behavior is called the
> behavior policy. In this case we say that learning is from data “o↵” the target policy, and
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 125 · book page 103 · b05 · lines 2131–2133 · [[AI Engineer - Attachments/RLbook2020.pdf#page=125|PDF page 125]]

> ````text
> the overall process is termed o↵-policy learning.
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 125 · book page 103 · b06 · lines 2137–2149 · [[AI Engineer - Attachments/RLbook2020.pdf#page=125|PDF page 125]]

> ````text
> Throughout the rest of this book we consider both on-policy and o↵-policy methods.
> On-policy methods are generally simpler and are considered ﬁrst. O↵-policy methods
> require additional concepts and notation, and because the data is due to a di↵erent policy,
> o↵-policy methods are often of greater variance and are slower to converge. On the other
> hand, o↵-policy methods are more powerful and general. They include on-policy methods
> as the special case in which the target and behavior policies are the same. O↵-policy
> methods also have a variety of additional uses in applications. For example, they can
> often be applied to learn from data generated by a conventional non-learning controller,
> or from a human expert. O↵-policy learning is also seen by some as key to learning
> multi-step predictive models of the world’s dynamics (see Section 17.2; Sutton, 2009;
> Sutton et al., 2011).
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 125 · book page 103 · b07 · lines 2153–2159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=125|PDF page 125]]

> ````text
> In this section we begin the study of o↵-policy methods by considering the prediction
> problem, in which both target and behavior policies are ﬁxed. That is, suppose we wish
> to estimate v⇡or q⇡, but all we have are episodes following another policy b, where
> b 6= ⇡. In this case, ⇡is the target policy, b is the behavior policy, and both policies are
> considered ﬁxed and given.
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 125 · book page 103 · b08 · lines 2163–2174 · [[AI Engineer - Attachments/RLbook2020.pdf#page=125|PDF page 125]]

> ````text
> In order to use episodes from b to estimate values for ⇡, we require that every action
> taken under ⇡is also taken, at least occasionally, under b. That is, we require that
> ⇡(a|s) > 0 implies b(a|s) > 0. This is called the assumption of coverage. It follows
> from coverage that b must be stochastic in states where it is not identical to ⇡. The
> target policy ⇡, on the other hand, may be deterministic, and, in fact, this is a case
> of particular interest in control applications. In control, the target policy is typically
> the deterministic greedy policy with respect to the current estimate of the action-value
> function. This policy becomes a deterministic optimal policy while the behavior policy
> remains stochastic and more exploratory, for example, an "-greedy policy. In this section,
> however, we consider the prediction problem, in which ⇡is unchanging and given.
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b02 · lines 2189–2196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> Almost all o↵-policy methods utilize importance sampling, a general technique for
> estimating expected values under one distribution given samples from another. We apply
> importance sampling to o↵-policy learning by weighting returns according to the relative
> probability of their trajectories occurring under the target and behavior policies, called
> the importance-sampling ratio. Given a starting state St, the probability of the subsequent
> state–action trajectory, At, St+1, At+1, . . . , ST , occurring under any policy ⇡is
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b03 · lines 2200–2202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> Pr{At, St+1, At+1, . . . , ST | St, At:T −1 ⇠⇡}
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b04 · lines 2206–2208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> = ⇡(At|St)p(St+1|St, At)⇡(At+1|St+1) · · · p(ST |ST −1, AT −1)
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b05 · lines 2212–2214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> =
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b06 · lines 2218–2220 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> ⇡(Ak|Sk)p(Sk+1|Sk, Ak),
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b07 · lines 2224–2226 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> k=t
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b08 · lines 2230–2233 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> T −1
> Y
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b09 · lines 2237–2241 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> where p here is the state-transition probability function deﬁned by (3.4). Thus, the relative
> probability of the trajectory under the target and behavior policies (the importance-
> sampling ratio) is
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b10 · lines 2245–2247 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> =
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b11 · lines 2251–2253 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> ⇡(Ak|Sk)
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b12 · lines 2257–2259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> ⇢t:T −1 .=
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b13 · lines 2263–2265 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> k=t
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b14 · lines 2269–2271 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> QT −1
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b15 · lines 2275–2278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> b(Ak|Sk) .
> (5.3)
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b16 · lines 2282–2284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> k=t b(Ak|Sk)p(Sk+1|Sk, Ak)
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b17 · lines 2288–2291 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> T −1
> Y
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b18 · lines 2295–2298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> k=t ⇡(Ak|Sk)p(Sk+1|Sk, Ak)
> QT −1
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b19 · lines 2302–2307 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> Although the trajectory probabilities depend on the MDP’s transition probabilities, which
> are generally unknown, they appear identically in both the numerator and denominator,
> and thus cancel. The importance sampling ratio ends up depending only on the two
> policies and the sequence, not on the MDP.
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b20 · lines 2311–2317 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> Recall that we wish to estimate the expected returns (values) under the target policy,
> but all we have are returns Gt due to the behavior policy. These returns have the wrong
> expectation E[Gt|St =s] = vb(s) and so cannot be averaged to obtain v⇡. This is where
> importance sampling comes in. The ratio ⇢t:T −1 transforms the returns to have the right
> expected value:
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b21 · lines 2321–2324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> E[⇢t:T −1Gt | St =s] = v⇡(s).
> (5.4)
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b22 · lines 2328–2330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> ⇢t:T (t)−1
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b23 · lines 2334–2345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> Now we are ready to give a Monte Carlo algorithm that averages returns from a batch
> of observed episodes following policy b to estimate v⇡(s). It is convenient here to number
> time steps in a way that increases across episode boundaries. That is, if the ﬁrst episode
> of the batch ends in a terminal state at time 100, then the next episode begins at time
> t = 101. This enables us to use time-step numbers to refer to particular steps in particular
> episodes. In particular, we can deﬁne the set of all time steps in which state s is visited,
> denoted T(s). This is for an every-visit method; for a ﬁrst-visit method, T(s) would only
> include time steps that were ﬁrst visits to s within their episodes. Also, let T(t) denote
> the ﬁrst time of termination following time t, and Gt denote the return after t up through
> T(t). Then {Gt}t2T(s) are the returns that pertain to state s, and
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b24 · lines 2349–2351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> ?
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b25 · lines 2355–2357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
>  
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b26 · lines 2361–2365 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> t2T(s) are
> the corresponding importance-sampling ratios. To estimate v⇡(s), we simply scale the
> returns by the ratios and average the results:
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b27 · lines 2369–2371 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> t2T(s) ⇢t:T (t)−1Gt
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b28 · lines 2375–2377 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> V (s) .=
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b29 · lines 2381–2383 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> P
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · b30 · lines 2387–2391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> ````text
> |T(s)|
> .
> (5.5)
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 126 · book page 104 · visual evidence · lines 2395–2395 · [[AI Engineer - Attachments/RLbook2020.pdf#page=126|PDF page 126]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=126|View original page]]

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b02 · lines 2406–2409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> When importance sampling is done as a simple average in this way it is called ordinary
> importance sampling.
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b03 · lines 2413–2416 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> An important alternative is weighted importance sampling, which uses a weighted
> average, deﬁned as
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b04 · lines 2420–2422 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> V (s) .=
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b05 · lines 2426–2429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> ,
> (5.6)
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b06 · lines 2433–2435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> P
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b07 · lines 2439–2441 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> t2T(s) ⇢t:T (t)−1
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b08 · lines 2445–2448 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> t2T(s) ⇢t:T (t)−1Gt
> P
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b09 · lines 2452–2466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> or zero if the denominator is zero. To understand these two varieties of importance
> sampling, consider the estimates of their ﬁrst-visit methods after observing a single return
> from state s. In the weighted-average estimate, the ratio ⇢t:T (t)−1 for the single return
> cancels in the numerator and denominator, so that the estimate is equal to the observed
> return independent of the ratio (assuming the ratio is nonzero). Given that this return
> was the only one observed, this is a reasonable estimate, but its expectation is vb(s) rather
> than v⇡(s), and in this statistical sense it is biased. In contrast, the ﬁrst-visit version
> of the ordinary importance-sampling estimator (5.5) is always v⇡(s) in expectation (it
> is unbiased), but it can be extreme. Suppose the ratio were ten, indicating that the
> trajectory observed is ten times as likely under the target policy as under the behavior
> policy. In this case the ordinary importance-sampling estimate would be ten times the
> observed return. That is, it would be quite far from the observed return even though the
> episode’s trajectory is considered very representative of the target policy.
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b10 · lines 2470–2483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> Formally, the di↵erence between the ﬁrst-visit methods of the two kinds of importance
> sampling is expressed in their biases and variances. Ordinary importance sampling is
> unbiased whereas weighted importance sampling is biased (though the bias converges
> asymptotically to zero). On the other hand, the variance of ordinary importance sampling
> is in general unbounded because the variance of the ratios can be unbounded, whereas in
> the weighted estimator the largest weight on any single return is one. In fact, assuming
> bounded returns, the variance of the weighted importance-sampling estimator converges
> to zero even if the variance of the ratios themselves is inﬁnite (Precup, Sutton, and
> Dasgupta 2001). In practice, the weighted estimator usually has dramatically lower
> variance and is strongly preferred. Nevertheless, we will not totally abandon ordinary
> importance sampling as it is easier to extend to the approximate methods using function
> approximation that we explore in the second part of this book.
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b11 · lines 2487–2494 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> The every-visit methods for ordinary and weighed importance sampling are both biased,
> though, again, the bias falls asymptotically to zero as the number of samples increases.
> In practice, every-visit methods are often preferred because they remove the need to keep
> track of which states have been visited and because they are much easier to extend to
> approximations. A complete every-visit MC algorithm for o↵-policy policy evaluation
> using weighted importance sampling is given in the next section on page 110.
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · b12 · lines 2498–2506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> ````text
> Exercise 5.5
> Consider an MDP with a single nonterminal state and a single action
> that transitions back to the nonterminal state with probability p and transitions to the
> terminal state with probability 1−p. Let the reward be +1 on all transitions, and let
> γ =1. Suppose you observe one episode that lasts 10 steps, with a return of 10. What
> are the ﬁrst-visit and every-visit estimators of the value of the nonterminal state?
> ⇤
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 127 · book page 105 · visual evidence · lines 2510–2510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=127|PDF page 127]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=127|View original page]]

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b02 · lines 2521–2532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Example 5.4: O↵-policy Estimation of a Blackjack State Value
> We applied
> both ordinary and weighted importance-sampling methods to estimate the value of a single
> blackjack state (Example 5.1) from o↵-policy data. Recall that one of the advantages of
> Monte Carlo methods is that they can be used to evaluate a single state without forming
> estimates for any other states. In this example, we evaluated the state in which the dealer
> is showing a deuce, the sum of the player’s cards is 13, and the player has a usable ace (that
> is, the player holds an ace and a deuce, or equivalently three aces). The data was generated
> by starting in this state then choosing to hit or stick at random with equal probability
> (the behavior policy). The target policy was to stick only on a sum of 20 or 21, as in
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b03 · lines 2536–2539 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Example 5.1. The value of this state under the target policy is approximately −0.27726
> (this was determined by separately generating one-hundred million episodes using the
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b04 · lines 2543–2552 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> target policy and averaging their returns). Both o↵-policy methods closely approximated
> this value after 1000 o↵-policy episodes using the random policy. To make sure they did
> this reliably, we performed 100 independent runs, each starting from estimates of zero
> and learning for 10,000 episodes. Figure 5.3 shows the resultant learning curves—the
> squared error of the estimates of each method as a function of number of episodes,
> averaged over the 100 runs. The error approaches zero for both algorithms, but the
> weighted importance-sampling method has much lower error at the beginning, as is typical
> in practice.
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b05 · lines 2556–2558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> 5
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b06 · lines 2562–2565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Ordinary 
> importance 
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b07 · lines 2569–2571 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> sampling
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b08 · lines 2575–2578 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Mean
> square
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b09 · lines 2582–2585 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> error
> (average over
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b10 · lines 2589–2591 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> 100 runs)
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b11 · lines 2595–2597 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Weighted importance sampling
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b12 · lines 2601–2603 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> 0
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b13 · lines 2607–2613 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> 0
> 10
> 100
> 1000
> 10,000
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b14 · lines 2617–2619 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Episodes (log scale)
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b15 · lines 2623–2626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Figure 5.3: Weighted importance sampling produces lower error estimates of the value of a
> single blackjack state from o↵-policy episodes.
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · b16 · lines 2630–2641 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> ````text
> Example 5.5: Inﬁnite Variance
> The estimates of ordinary importance sampling will
> typically have inﬁnite variance, and thus unsatisfactory convergence properties, whenever
> the scaled returns have inﬁnite variance—and this can easily happen in o↵-policy learning
> when trajectories contain loops. A simple example is shown inset in Figure 5.4. There is
> only one nonterminal state s and two actions, right and left. The right action causes a
> deterministic transition to termination, whereas the left action transitions, with probability
> 0.9, back to s or, with probability 0.1, on to termination. The rewards are +1 on the
> latter transition and otherwise zero. Consider the target policy that always selects left.
> All episodes under this policy consist of some number (possibly zero) of transitions back
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 128 · book page 106 · visual evidence · lines 2645–2645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=128|PDF page 128]]

> Page inventory records 1 embedded image placements and 17 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=128|View original page]]

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b02 · lines 2656–2660 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> to s followed by termination with a reward and return of +1. Thus the value of s under
> the target policy is 1 (γ = 1). Suppose we are estimating this value from o↵-policy data
> using the behavior policy that selects right and left with equal probability.
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b03 · lines 2664–2666 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> R = +1
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b04 · lines 2670–2672 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> 0.1
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b05 · lines 2676–2678 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> ⇡(left|s) = 1
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b06 · lines 2682–2684 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> s
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b07 · lines 2688–2691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> left
> right
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b08 · lines 2695–2697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> R = 0
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b09 · lines 2701–2703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> 0.9
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b10 · lines 2707–2709 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> 2
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b11 · lines 2713–2715 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> b(left|s) = 1
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b12 · lines 2719–2721 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> R = 0
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b13 · lines 2725–2727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> 2
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b14 · lines 2731–2733 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> Monte-Carlo 
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b15 · lines 2737–2739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> estimate of 
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b16 · lines 2743–2745 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
>           with 
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b17 · lines 2749–2751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> v⇡(s)
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b18 · lines 2755–2758 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> ordinary
> importance 
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b19 · lines 2762–2764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> 1
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b20 · lines 2768–2771 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> sampling
> (ten runs)
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b21 · lines 2775–2780 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> 100,000
> 1,000,000
> 10,000,000
> 100,000,000
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b22 · lines 2784–2791 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> 1
> 10
> 100
> 1000
> 10,000
> 0
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b23 · lines 2795–2797 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> Episodes (log scale)
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b24 · lines 2801–2807 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> Figure 5.4: Ordinary importance sampling produces surprisingly unstable estimates on the
> one-state MDP shown inset (Example 5.5). The correct estimate here is 1 (γ = 1), and, even
> though this is the expected value of a sample return (after importance sampling), the variance
> of the samples is inﬁnite, and the estimates do not converge to this value. These results are for
> o↵-policy ﬁrst-visit MC.
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b25 · lines 2811–2821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> The lower part of Figure 5.4 shows ten independent runs of the ﬁrst-visit MC algorithm
> using ordinary importance sampling. Even after millions of episodes, the estimates fail
> to converge to the correct value of 1. In contrast, the weighted importance-sampling
> algorithm would give an estimate of exactly 1 forever after the ﬁrst episode that ended
> with the left action. All returns not equal to 1 (that is, ending with the right action)
> would be inconsistent with the target policy and thus would have a ⇢t:T (t)−1 of zero and
> contribute neither to the numerator nor denominator of (5.6). The weighted importance-
> sampling algorithm produces a weighted average of only the returns consistent with the
> target policy, and all of these would be exactly 1.
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b26 · lines 2825–2829 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> We can verify that the variance of the importance-sampling-scaled returns is inﬁnite
> in this example by a simple calculation. The variance of any random variable X is the
> expected value of the deviation from its mean ¯X, which can be written
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b27 · lines 2833–2835 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> Var[X] .= E
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b28 · lines 2839–2841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> = E
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b29 · lines 2845–2847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> = E
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b30 · lines 2851–2853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> X −¯X
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b31 · lines 2857–2859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> −¯X2.
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b32 · lines 2863–2865 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> h#
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b33 · lines 2869–2871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> $2i
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b34 · lines 2875–2877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> ⇥
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b35 · lines 2881–2883 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> X2 −2X ¯X + ¯X2⇤
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b36 · lines 2887–2889 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> ⇥
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b37 · lines 2893–2895 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> X2⇤
> ````

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · b38 · lines 2899–2902 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> ````text
> Thus, if the mean is ﬁnite, as it is in our case, the variance is inﬁnite if and only if the
> expectation of the square of the random variable is inﬁnite. Thus, we need only show
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 129 · book page 107 · visual evidence · lines 2906–2906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=129|PDF page 129]]

> Page inventory records 1 embedded image placements and 36 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=129|View original page]]

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b02 · lines 2917–2919 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> that the expected square of the importance-sampling-scaled return is inﬁnite:
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b03 · lines 2923–2925 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> ⇡(At|St)
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b04 · lines 2929–2931 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> E
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b05 · lines 2935–2937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 2
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b06 · lines 2941–2943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> !23
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b07 · lines 2947–2949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> t=0
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b08 · lines 2953–2955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> b(At|St) G0
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b09 · lines 2959–2962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
>  T −1
> Y
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b10 · lines 2966–2968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 4
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b11 · lines 2972–2974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 5 .
> ````

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b12 · lines 2978–2985 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> To compute this expectation, we break it down into cases based on episode length and
> termination. First note that, for any episode ending with the right action, the importance
> sampling ratio is zero, because the target policy would never take this action; these
> episodes thus contribute nothing to the expectation (the quantity in parenthesis will be
> zero) and can be ignored. We need only consider episodes that involve some number
> (possibly zero) of left actions that transition back to the nonterminal state, followed by a
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b13 · lines 2989–2994 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> left action transitioning to termination. All of these episodes have a return of 1, so the
> G0 factor can be ignored. To get the expected square we need only consider each length
> of episode, multiplying the probability of the episode’s occurrence by the square of its
> importance-sampling ratio, and add these up:
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b14 · lines 2998–3000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> = 1
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b15 · lines 3004–3006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> (the length 1 episode)
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b16 · lines 3010–3012 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 0.5
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b17 · lines 3016–3018 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> ◆2
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b18 · lines 3022–3025 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 2 · 0.1
> ✓1
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b19 · lines 3029–3031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> + 1
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b20 · lines 3035–3037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> (the length 2 episode)
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b21 · lines 3041–3045 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 0.5
> 1
> 0.5
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b22 · lines 3049–3051 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> ◆2
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b23 · lines 3055–3059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 2 · 0.9 · 1
> 2 · 0.1
> ✓1
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b24 · lines 3063–3065 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> + 1
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b25 · lines 3069–3071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> (the length 3 episode)
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b26 · lines 3075–3081 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 0.5
> 1
> 0.5
> 1
> 0.5
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b27 · lines 3085–3087 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> ◆2
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b28 · lines 3091–3096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 2 · 0.9 · 1
> 2 · 0.9 · 1
> 2 · 0.1
> ✓1
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b29 · lines 3100–3102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> + · · ·
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b30 · lines 3106–3108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> = 0.1
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b31 · lines 3112–3114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 0.9k · 2k · 2 = 0.2
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b32 · lines 3118–3120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 1.8k = 1.
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b33 · lines 3124–3126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> k=0
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b34 · lines 3130–3132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> k=0
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b35 · lines 3136–3139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 1
> X
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b36 · lines 3143–3146 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> 1
> X
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b37 · lines 3150–3152 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> Exercise 5.6 What is the equation analogous to (5.6) for action values Q(s, a) instead of
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b38 · lines 3156–3159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> state values V (s), again given returns generated using b?
> ⇤
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b39 · lines 3163–3169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> Exercise 5.7 In learning curves such as those shown in Figure 5.3 error generally decreases
> with training, as indeed happened for the ordinary importance-sampling method. But for
> the weighted importance-sampling method error ﬁrst increased and then decreased. Why
> do you think this happened?
> ⇤
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b40 · lines 3173–3175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> Exercise 5.8 The results with Example 5.5 and shown in Figure 5.4 used a ﬁrst-visit MC
> ````

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · b41 · lines 3179–3183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> ````text
> method. Suppose that instead an every-visit MC method was used on the same problem.
> Would the variance of the estimator still be inﬁnite? Why or why not?
> ⇤
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 130 · book page 108 · visual evidence · lines 3187–3187 · [[AI Engineer - Attachments/RLbook2020.pdf#page=130|PDF page 130]]

> Page inventory records 0 embedded image placements and 15 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=130|View original page]]

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b03 · lines 3205–3209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Monte Carlo prediction methods can be implemented incrementally, on an episode-by-
> episode basis, using extensions of the techniques described in Chapter 2 (Section 2.4).
> Whereas in Chapter 2 we averaged rewards, in Monte Carlo methods we average returns.
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b04 · lines 3213–3218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> In all other respects exactly the same methods as used in Chapter 2 can be used for on-
> policy Monte Carlo methods. For o↵-policy Monte Carlo methods, we need to separately
> consider those that use ordinary importance sampling and those that use weighted
> importance sampling.
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b05 · lines 3222–3229 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> In ordinary importance sampling, the returns are scaled by the importance sampling
> ratio ⇢t:T (t)−1 (5.3), then simply averaged, as in (5.5). For these methods we can again
> use the incremental methods of Chapter 2, but using the scaled returns in place of
> the rewards of that chapter. This leaves the case of o↵-policy methods using weighted
> importance sampling. Here we have to form a weighted average of the returns, and a
> slightly di↵erent incremental algorithm is required.
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b06 · lines 3233–3237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Suppose we have a sequence of returns G1, G2, . . . , Gn−1, all starting in the same state
> and each with a corresponding random weight Wi (e.g., Wi = ⇢ti:T (ti)−1). We wish to
> form the estimate
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b07 · lines 3241–3243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Vn .=
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b08 · lines 3247–3251 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> ,
> n ≥2,
> (5.7)
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b09 · lines 3255–3257 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> k=1 Wk
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b10 · lines 3261–3263 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Pn−1
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b11 · lines 3267–3270 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> k=1 WkGk
> Pn−1
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b12 · lines 3274–3278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> and keep it up-to-date as we obtain a single additional return Gn. In addition to keeping
> track of Vn, we must maintain for each state the cumulative sum Cn of the weights given
> to the ﬁrst n returns. The update rule for Vn is
> ````

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b13 · lines 3282–3284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Vn+1 .= Vn + Wn
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b14 · lines 3288–3292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> ,
> n ≥1,
> (5.8)
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b15 · lines 3296–3298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Cn
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b16 · lines 3302–3304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Gn −Vn
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b17 · lines 3308–3310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> h
> ````

### Evidence r450

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b18 · lines 3314–3316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> i
> ````

### Evidence r451

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b19 · lines 3320–3322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> and
> ````

### Evidence r452

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b20 · lines 3326–3328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Cn+1 .= Cn + Wn+1,
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b21 · lines 3332–3340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> where C0 .= 0 (and V1 is arbitrary and thus need not be speciﬁed). The box on the
> next page contains a complete episode-by-episode incremental algorithm for Monte Carlo
> policy evaluation. The algorithm is nominally for the o↵-policy case, using weighted
> importance sampling, but applies as well to the on-policy case just by choosing the
> target and behavior policies as the same (in which case (⇡= b), W is always 1). The
> approximation Q converges to q⇡(for all encountered state–action pairs) while actions
> are selected according to a potentially di↵erent policy, b.
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b22 · lines 3344–3346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Exercise 5.9 Modify the algorithm for ﬁrst-visit MC policy evaluation (Section 5.1) to
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b23 · lines 3350–3353 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> use the incremental implementation for sample averages described in Section 2.4.
> ⇤
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · b24 · lines 3357–3362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> ````text
> Exercise 5.10
> Derive the weighted-average update rule (5.8) from (5.7). Follow the
> pattern of the derivation of the unweighted rule (2.3).
> ⇤
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 131 · book page 109 · visual evidence · lines 3366–3366 · [[AI Engineer - Attachments/RLbook2020.pdf#page=131|PDF page 131]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=131|View original page]]

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b02 · lines 3377–3379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> O↵-policy MC prediction (policy evaluation) for estimating Q ⇡q⇡
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b03 · lines 3383–3386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> Input: an arbitrary target policy ⇡
> Initialize, for all s 2 S, a 2 A(s):
> ````

### Evidence r461

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b04 · lines 3390–3393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> Q(s, a) 2 R (arbitrarily)
> C(s, a) 0
> ````

### Evidence r462

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b05 · lines 3397–3399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> Loop forever (for each episode):
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b06 · lines 3403–3409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> b any policy with coverage of ⇡
> Generate an episode following b: S0, A0, R1, . . . , ST −1, AT −1, RT
> G 0
> W 1
> Loop for each step of episode, t = T −1, T −2, . . . , 0, while W 6= 0:
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b07 · lines 3413–3419 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> G γG + Rt+1
> C(St, At) C(St, At) + W
> Q(St, At) Q(St, At) +
> W
> C(St,At) [G −Q(St, At)]
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b08 · lines 3423–3425 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> W W ⇡(At|St)
> ````

### Evidence r466

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b09 · lines 3429–3431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> b(At|St)
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b10 · lines 3435–3438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> 5.7
> O↵-policy Monte Carlo Control
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b11 · lines 3442–3451 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> We are now ready to present an example of the second class of learning control methods
> we consider in this book: o↵-policy methods. Recall that the distinguishing feature of
> on-policy methods is that they estimate the value of a policy while using it for control.
> In o↵-policy methods these two functions are separated. The policy used to generate
> behavior, called the behavior policy, may in fact be unrelated to the policy that is
> evaluated and improved, called the target policy. An advantage of this separation is
> that the target policy may be deterministic (e.g., greedy), while the behavior policy can
> continue to sample all possible actions.
> ````

### Evidence r469

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b12 · lines 3455–3462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> O↵-policy Monte Carlo control methods use one of the techniques presented in the
> preceding two sections.
> They follow the behavior policy while learning about and
> improving the target policy. These techniques require that the behavior policy has a
> nonzero probability of selecting all actions that might be selected by the target policy
> (coverage). To explore all possibilities, we require that the behavior policy be soft (i.e.,
> ````

### Evidence r470

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b13 · lines 3466–3468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> that it select all actions in all states with nonzero probability).
> ````

### Evidence r471

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · b14 · lines 3472–3481 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> ````text
> The box on the next page shows an o↵-policy Monte Carlo control method, based on
> GPI and weighted importance sampling, for estimating ⇡⇤and q⇤. The target policy
> ⇡⇡⇡⇤is the greedy policy with respect to Q, which is an estimate of q⇡. The behavior
> policy b can be anything, but in order to assure convergence of ⇡to the optimal policy, an
> inﬁnite number of returns must be obtained for each pair of state and action. This can be
> assured by choosing b to be "-soft. The policy ⇡converges to optimal at all encountered
> states even though actions are selected according to a di↵erent soft policy b, which may
> change between or even within episodes.
> ````

### Evidence r472

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 132 · book page 110 · visual evidence · lines 3485–3485 · [[AI Engineer - Attachments/RLbook2020.pdf#page=132|PDF page 132]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=132|View original page]]

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b02 · lines 3496–3498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> O↵-policy MC control, for estimating ⇡⇡⇡⇤
> ````

### Evidence r475

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b03 · lines 3502–3504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> Initialize, for all s 2 S, a 2 A(s):
> ````

### Evidence r476

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b04 · lines 3508–3513 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> Q(s, a) 2 R (arbitrarily)
> C(s, a) 0
> ⇡(s) argmaxa Q(s, a)
> (with ties broken consistently)
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b05 · lines 3517–3519 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> Loop forever (for each episode):
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b06 · lines 3523–3529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> b any soft policy
> Generate an episode using b: S0, A0, R1, . . . , ST −1, AT −1, RT
> G 0
> W 1
> Loop for each step of episode, t = T −1, T −2, . . . , 0:
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b07 · lines 3533–3545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> G γG + Rt+1
> C(St, At) C(St, At) + W
> Q(St, At) Q(St, At) +
> W
> C(St,At) [G −Q(St, At)]
> ⇡(St) argmaxa Q(St, a)
> (with ties broken consistently)
> If At 6= ⇡(St) then exit inner Loop (proceed to next episode)
> W W
> 1
> b(At|St)
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b08 · lines 3549–3558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> A potential problem is that this method learns only from the tails of episodes, when
> all of the remaining actions in the episode are greedy. If nongreedy actions are common,
> then learning will be slow, particularly for states appearing in the early portions of
> long episodes. Potentially, this could greatly slow learning. There has been insuﬃcient
> experience with o↵-policy Monte Carlo methods to assess how serious this problem is. If
> it is serious, the most important way to address it is probably by incorporating temporal-
> di↵erence learning, the algorithmic idea developed in the next chapter. Alternatively, if γ
> is less than 1, then the idea developed in the next section may also help signiﬁcantly.
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b09 · lines 3562–3564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> Exercise 5.11 In the boxed algorithm for o↵-policy MC control, you may have been
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b10 · lines 3568–3570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> expecting the W update to have involved the importance-sampling ratio ⇡(At|St)
> ````

### Evidence r483

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b11 · lines 3574–3580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> b(At|St) , but
> instead it involves
> 1
> b(At|St). Why is this nevertheless correct?
> ⇤
> ````

### Evidence r484

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · b12 · lines 3584–3598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> ````text
> Exercise 5.12: Racetrack (programming)
> Consider driving a race car around a turn
> like those shown in Figure 5.5. You want to go as fast as possible, but not so fast as
> to run o↵the track. In our simpliﬁed racetrack, the car is at one of a discrete set of
> grid positions, the cells in the diagram. The velocity is also discrete, a number of grid
> cells moved horizontally and vertically per time step. The actions are increments to the
> velocity components. Each may be changed by +1, −1, or 0 in each step, for a total of
> nine (3 ⇥3) actions. Both velocity components are restricted to be nonnegative and less
> than 5, and they cannot both be zero except at the starting line. Each episode begins
> in one of the randomly selected start states with both velocity components zero and
> ends when the car crosses the ﬁnish line. The rewards are −1 for each step until the car
> crosses the ﬁnish line. If the car hits the track boundary, it is moved back to a random
> position on the starting line, both velocity components are reduced to zero, and the
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 133 · book page 111 · visual evidence · lines 3602–3602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=133|PDF page 133]]

> Page inventory records 0 embedded image placements and 7 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=133|View original page]]

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b02 · lines 3613–3616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> Finish
> line
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b03 · lines 3620–3623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> Finish
> line
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b04 · lines 3627–3629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> Starting line
> ````

### Evidence r490

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b05 · lines 3633–3635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> Starting line
> ````

### Evidence r491

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b06 · lines 3639–3641 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> Figure 5.5: A couple of right turns for the racetrack task.
> ````

### Evidence r492

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b07 · lines 3645–3655 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> episode continues. Before updating the car’s location at each time step, check to see if
> the projected path of the car intersects the track boundary. If it intersects the ﬁnish line,
> the episode ends; if it intersects anywhere else, the car is considered to have hit the track
> boundary and is sent back to the starting line. To make the task more challenging, with
> probability 0.1 at each time step the velocity increments are both zero, independently of
> the intended increments. Apply a Monte Carlo control method to this task to compute
> the optimal policy from each starting state. Exhibit several trajectories following the
> optimal policy (but turn the noise o↵for these trajectories).
> ⇤
> ````

### Evidence r493

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b08 · lines 3659–3662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> 5.8
> *Discounting-aware Importance Sampling
> ````

### Evidence r494

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b09 · lines 3666–3672 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> The o↵-policy methods that we have considered so far are based on forming importance-
> sampling weights for returns considered as unitary wholes, without taking into account
> the returns’ internal structures as sums of discounted rewards. We now brieﬂy consider
> cutting-edge research ideas for using this structure to signiﬁcantly reduce the variance of
> o↵-policy estimators.
> ````

### Evidence r495

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b10 · lines 3676–3680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> For example, consider the case where episodes are long and γ is signiﬁcantly less than
> 1. For concreteness, say that episodes last 100 steps and that γ = 0. The return from
> time 0 will then be just G0 = R1, but its importance sampling ratio will be a product of
> ````

### Evidence r496

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b11 · lines 3684–3686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> ⇡(A1|S1)
> ````

### Evidence r497

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b12 · lines 3690–3693 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> 100 factors, ⇡(A0|S0)
> b(A0|S0)
> ````

### Evidence r498

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b13 · lines 3697–3699 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> b(A99|S99) . In ordinary importance sampling, the return
> ````

### Evidence r499

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b14 · lines 3703–3705 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> b(A1|S1) · · · ⇡(A99|S99)
> ````

### Evidence r500

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b15 · lines 3709–3711 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> will be scaled by the entire product, but it is really only necessary to scale by the ﬁrst
> ````

### Evidence r501

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b16 · lines 3715–3717 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> factor, by ⇡(A0|S0)
> ````

### Evidence r502

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b17 · lines 3721–3723 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> b(A0|S0) . The other 99 factors ⇡(A1|S1)
> ````

### Evidence r503

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b18 · lines 3727–3729 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> b(A99|S99) are irrelevant because
> ````

### Evidence r504

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b19 · lines 3733–3735 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> b(A1|S1) · · · ⇡(A99|S99)
> ````

### Evidence r505

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · b20 · lines 3739–3744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> ````text
> after the ﬁrst reward the return has already been determined. These later factors are
> all independent of the return and of expected value 1; they do not change the expected
> update, but they add enormously to its variance. In some cases they could even make the
> variance inﬁnite. Let us now consider an idea for avoiding this large extraneous variance.
> ````

### Evidence r506

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 134 · book page 112 · visual evidence · lines 3748–3748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=134|PDF page 134]]

> Page inventory records 0 embedded image placements and 131 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=134|View original page]]

### Evidence r508

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b02 · lines 3759–3767 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> The essence of the idea is to think of discounting as determining a probability of
> termination or, equivalently, a degree of partial termination. For any γ 2 [0, 1), we can
> think of the return G0 as partly terminating in one step, to the degree 1 −γ, producing
> a return of just the ﬁrst reward, R1, and as partly terminating after two steps, to the
> degree (1 −γ)γ, producing a return of R1 + R2, and so on. The latter degree corresponds
> to terminating on the second step, 1 −γ, and not having already terminated on the
> ﬁrst step, γ. The degree of termination on the third step is thus (1 −γ)γ2, with the γ2
> ````

### Evidence r509

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b03 · lines 3771–3774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> reﬂecting that termination did not occur on either of the ﬁrst two steps. The partial
> returns here are called ﬂat partial returns:
> ````

### Evidence r510

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b04 · lines 3778–3781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ¯Gt:h .= Rt+1 + Rt+2 + · · · + Rh,
> 0 t < h T,
> ````

### Evidence r511

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b05 · lines 3785–3790 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> where “ﬂat” denotes the absence of discounting, and “partial” denotes that these returns
> do not extend all the way to termination but instead stop at h, called the horizon (and T
> is the time of termination of the episode). The conventional full return Gt can be viewed
> as a sum of ﬂat partial returns as suggested above as follows:
> ````

### Evidence r512

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b06 · lines 3794–3796 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> Gt .= Rt+1 + γRt+2 + γ2Rt+3 + · · · + γT −t−1RT
> ````

### Evidence r513

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b07 · lines 3800–3802 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> = (1 −γ)Rt+1
> ````

### Evidence r514

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b08 · lines 3806–3808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> + (1 −γ)γ (Rt+1 + Rt+2)
> ````

### Evidence r515

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b09 · lines 3812–3814 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> + (1 −γ)γ2 (Rt+1 + Rt+2 + Rt+3)
> ````

### Evidence r516

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b10 · lines 3818–3820 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ...
> ````

### Evidence r517

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b11 · lines 3824–3826 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> + (1 −γ)γT −t−2 (Rt+1 + Rt+2 + · · · + RT −1)
> ````

### Evidence r518

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b12 · lines 3830–3832 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> + γT −t−1 (Rt+1 + Rt+2 + · · · + RT )
> ````

### Evidence r519

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b13 · lines 3836–3840 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> γh−t−1 ¯Gt:h
> +
> γT −t−1 ¯Gt:T .
> ````

### Evidence r520

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b14 · lines 3844–3846 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> = (1 −γ)
> ````

### Evidence r521

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b15 · lines 3850–3852 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> h=t+1
> ````

### Evidence r522

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b16 · lines 3856–3859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> T −1
> X
> ````

### Evidence r523

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b17 · lines 3863–3868 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> Now we need to scale the ﬂat partial returns by an importance sampling ratio that
> is similarly truncated. As ¯Gt:h only involves rewards up to a horizon h, we only need
> the ratio of the probabilities up to h −1. We deﬁne an ordinary importance-sampling
> estimator, analogous to (5.5), as
> ````

### Evidence r524

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b18 · lines 3872–3874 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> h=t+1 γh−t−1⇢t:h−1 ¯Gt:h + γT (t)−t−1⇢t:T (t)−1 ¯Gt:T (t)
> ````

### Evidence r525

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b19 · lines 3878–3880 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> t2T(s)
> ````

### Evidence r526

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b20 · lines 3884–3886 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> V (s) .=
> ````

### Evidence r527

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b21 · lines 3890–3892 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ⇣
> ````

### Evidence r528

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b22 · lines 3896–3898 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ⌘
> ````

### Evidence r529

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b23 · lines 3902–3904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> P
> ````

### Evidence r530

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b24 · lines 3908–3911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> |T(s)|
> , (5.9)
> ````

### Evidence r531

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b25 · lines 3915–3917 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> (1 −γ) PT (t)−1
> ````

### Evidence r532

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b26 · lines 3921–3923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> and a weighted importance-sampling estimator, analogous to (5.6), as
> ````

### Evidence r533

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b27 · lines 3927–3929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> h=t+1 γh−t−1⇢t:h−1 ¯Gt:h + γT (t)−t−1⇢t:T (t)−1 ¯Gt:T (t)
> ````

### Evidence r534

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b28 · lines 3933–3935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> t2T(s)
> ````

### Evidence r535

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b29 · lines 3939–3941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> V (s) .=
> ````

### Evidence r536

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b30 · lines 3945–3947 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ⇣
> ````

### Evidence r537

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b31 · lines 3951–3953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ⌘
> ````

### Evidence r538

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b32 · lines 3957–3959 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> P
> ````

### Evidence r539

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b33 · lines 3963–3965 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> h=t+1 γh−t−1⇢t:h−1 + γT (t)−t−1⇢t:T (t)−1
> ````

### Evidence r540

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b34 · lines 3969–3971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> (1 −γ) PT (t)−1
> ````

### Evidence r541

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b35 · lines 3975–3977 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> t2T(s)
> ````

### Evidence r542

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b36 · lines 3981–3983 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ⇣
> ````

### Evidence r543

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b37 · lines 3987–3990 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> ⌘
> . (5.10)
> ````

### Evidence r544

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b38 · lines 3994–3996 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> P
> ````

### Evidence r545

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b39 · lines 4000–4002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> We call these two estimators discounting-aware importance sampling estimators. They
> ````

### Evidence r546

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b40 · lines 4006–4008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> (1 −γ) PT (t)−1
> ````

### Evidence r547

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · b41 · lines 4012–4015 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> ````text
> take into account the discount rate but have no e↵ect (are the same as the o↵-policy
> estimators from Section 5.5) if γ = 1.
> ````

### Evidence r548

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 135 · book page 113 · visual evidence · lines 4019–4019 · [[AI Engineer - Attachments/RLbook2020.pdf#page=135|PDF page 135]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=135|View original page]]

### Evidence r550

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b02 · lines 4030–4033 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> 5.9
> *Per-decision Importance Sampling
> ````

### Evidence r551

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b03 · lines 4037–4042 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> There is one more way in which the structure of the return as a sum of rewards can be
> taken into account in o↵-policy importance sampling, a way that may be able to reduce
> variance even in the absence of discounting (that is, even if γ = 1). In the o↵-policy
> estimators (5.5) and (5.6), each term of the sum in the numerator is itself a sum:
> ````

### Evidence r552

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b04 · lines 4046–4048 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ⇢t:T −1Gt = ⇢t:T −1
> ````

### Evidence r553

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b05 · lines 4052–4054 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> Rt+1 + γRt+2 + · · · + γT −t−1RT
> ````

### Evidence r554

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b06 · lines 4058–4060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> #
> ````

### Evidence r555

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b07 · lines 4064–4066 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> $
> ````

### Evidence r556

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b08 · lines 4070–4073 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> = ⇢t:T −1Rt+1 + γ⇢t:T −1Rt+2 + · · · + γT −t−1⇢t:T −1RT .
> (5.11)
> ````

### Evidence r557

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b09 · lines 4077–4082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> The o↵-policy estimators rely on the expected values of these terms, which can be written
> in a simpler way. Note that each sub-term of (5.11) is a product of a random reward and
> a random importance-sampling ratio. For example, the ﬁrst sub-term can be written,
> using (5.3), as
> ````

### Evidence r558

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b10 · lines 4086–4088 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ⇡(At+1|St+1)
> ````

### Evidence r559

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b11 · lines 4092–4094 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ⇡(At+2|St+2)
> ````

### Evidence r560

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b12 · lines 4098–4100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ⇢t:T −1Rt+1 = ⇡(At|St)
> ````

### Evidence r561

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b13 · lines 4104–4106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> b(At|St)
> ````

### Evidence r562

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b14 · lines 4110–4112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> b(At+1|St+1)
> ````

### Evidence r563

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b15 · lines 4116–4118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> b(At+2|St+2) · · · ⇡(AT −1|ST −1)
> ````

### Evidence r564

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b16 · lines 4122–4124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> b(AT −1|ST −1) Rt+1. (5.12)
> ````

### Evidence r565

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b17 · lines 4128–4132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> Of all these factors, one might suspect that only the ﬁrst and the last (the reward)
> are related; all the others are for events that occurred after the reward. Moreover, the
> expected value of all these other factors is one:
> ````

### Evidence r566

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b18 · lines 4136–4138 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> E
> ````

### Evidence r567

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b19 · lines 4142–4144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> b(a|Sk)⇡(a|Sk)
> ````

### Evidence r568

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b20 · lines 4148–4151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ⇡(a|Sk) = 1.
> (5.13)
> ````

### Evidence r569

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b21 · lines 4155–4157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> a
> ````

### Evidence r570

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b22 · lines 4161–4163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> a
> ````

### Evidence r571

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b23 · lines 4167–4169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ⇡(Ak|Sk)
> ````

### Evidence r572

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b24 · lines 4173–4176 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> 3
> .=
> ````

### Evidence r573

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b25 · lines 4180–4182 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> b(Ak|Sk)
> ````

### Evidence r574

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b26 · lines 4186–4188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> b(a|Sk) =
> ````

### Evidence r575

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b27 · lines 4192–4194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> X
> ````

### Evidence r576

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b28 · lines 4198–4200 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> X
> ````

### Evidence r577

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b29 · lines 4204–4206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> With a few more steps, one can show that, as suspected, all of these other factors have
> ````

### Evidence r578

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b30 · lines 4210–4212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> no e↵ect in expectation, in other words, that
> ````

### Evidence r579

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b31 · lines 4216–4219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> E[⇢t:T −1Rt+1] = E[⇢t:tRt+1] .
> (5.14)
> ````

### Evidence r580

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b32 · lines 4223–4225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> If we repeat this process for the kth sub-term of (5.11), we get
> ````

### Evidence r581

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b33 · lines 4229–4231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> E[⇢t:T −1Rt+k] = E[⇢t:t+k−1Rt+k] .
> ````

### Evidence r582

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b34 · lines 4235–4237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> It follows then that the expectation of our original term (5.11) can be written
> ````

### Evidence r583

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b35 · lines 4241–4243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ,
> ````

### Evidence r584

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b36 · lines 4247–4249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ˜Gt
> ````

### Evidence r585

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b37 · lines 4253–4255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> E[⇢t:T −1Gt] = E
> ````

### Evidence r586

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b38 · lines 4259–4261 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> h
> ````

### Evidence r587

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b39 · lines 4265–4267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> i
> ````

### Evidence r588

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b40 · lines 4271–4273 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> where
> ````

### Evidence r589

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b41 · lines 4277–4279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> ˜Gt = ⇢t:tRt+1 + γ⇢t:t+1Rt+2 + γ2⇢t:t+2Rt+3 + · · · + γT −t−1⇢t:T −1RT .
> ````

### Evidence r590

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · b42 · lines 4283–4285 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> ````text
> We call this idea per-decision importance sampling.
> ````

### Evidence r591

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 136 · book page 114 · visual evidence · lines 4289–4289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=136|PDF page 136]]

> Page inventory records 0 embedded image placements and 7 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=136|View original page]]

### Evidence r593

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b02 · lines 4300–4304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> It follows immediately that there is an alternate importance-sampling estimator, with
> the same unbiased expectation (in the ﬁrst-visit case) as the ordinary-importance-sampling
> estimator (5.5), using ˜Gt:
> ````

### Evidence r594

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b03 · lines 4308–4310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> t2T(s) ˜Gt
> ````

### Evidence r595

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b04 · lines 4314–4316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> V (s) .=
> ````

### Evidence r596

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b05 · lines 4320–4322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> P
> ````

### Evidence r597

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b06 · lines 4326–4330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> |T(s)|
> ,
> (5.15)
> ````

### Evidence r598

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b07 · lines 4334–4336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> which we might expect to sometimes be of lower variance.
> ````

### Evidence r599

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b08 · lines 4340–4344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> Is there a per-decision version of weighted importance sampling? This is less clear. So
> far, all the estimators that have been proposed for this that we know of are not consistent
> (that is, they do not converge to the true value with inﬁnite data).
> ````

### Evidence r600

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b09 · lines 4348–4351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> ⇤Exercise 5.13 Show the steps to derive (5.14) from (5.12).
> ⇤
> ````

### Evidence r601

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b10 · lines 4355–4360 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> ⇤Exercise 5.14 Modify the algorithm for o↵-policy Monte Carlo control (page 111) to use
> the idea of the truncated weighted-average estimator (5.10). Note that you will ﬁrst need
> to convert this equation to action values.
> ⇤
> ````

### Evidence r603

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b12 · lines 4371–4382 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> The Monte Carlo methods presented in this chapter learn value functions and optimal
> policies from experience in the form of sample episodes. This gives them at least three
> kinds of advantages over DP methods. First, they can be used to learn optimal behavior
> directly from interaction with the environment, with no model of the environment’s
> dynamics. Second, they can be used with simulation or sample models. For surprisingly
> many applications it is easy to simulate sample episodes even though it is diﬃcult to
> construct the kind of explicit model of transition probabilities required by DP methods.
> Third, it is easy and eﬃcient to focus Monte Carlo methods on a small subset of the states.
> A region of special interest can be accurately evaluated without going to the expense of
> accurately evaluating the rest of the state set (we explore this further in Chapter 8).
> ````

### Evidence r604

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b13 · lines 4386–4391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> A fourth advantage of Monte Carlo methods, which we discuss later in the book, is
> that they may be less harmed by violations of the Markov property. This is because they
> do not update their value estimates on the basis of the value estimates of successor states.
> In other words, it is because they do not bootstrap.
> ````

### Evidence r605

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b14 · lines 4395–4398 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> In designing Monte Carlo control methods we have followed the overall schema of
> generalized policy iteration (GPI) introduced in Chapter 4. GPI involves interacting
> ````

### Evidence r606

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · b15 · lines 4402–4412 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> ````text
> processes of policy evaluation and policy improvement. Monte Carlo methods provide an
> alternative policy evaluation process. Rather than use a model to compute the value of
> each state, they simply average many returns that start in the state. Because a state’s
> value is the expected return, this average can become a good approximation to the
> value. In control methods we are particularly interested in approximating action-value
> functions, because these can be used to improve the policy without requiring a model of
> the environment’s transition dynamics. Monte Carlo methods intermix policy evaluation
> and policy improvement steps on an episode-by-episode basis, and can be incrementally
> implemented on an episode-by-episode basis.
> ````

### Evidence r607

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 137 · book page 115 · visual evidence · lines 4416–4416 · [[AI Engineer - Attachments/RLbook2020.pdf#page=137|PDF page 137]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=137|View original page]]

### Evidence r609

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 138 · book page 116 · b02 · lines 4427–4434 · [[AI Engineer - Attachments/RLbook2020.pdf#page=138|PDF page 138]]

> ````text
> Maintaining suﬃcient exploration is an issue in Monte Carlo control methods. It is
> not enough just to select the actions currently estimated to be best, because then no
> returns will be obtained for alternative actions, and it may never be learned that they
> are actually better. One approach is to ignore this problem by assuming that episodes
> begin with state–action pairs randomly selected to cover all possibilities. Such exploring
> starts can sometimes be arranged in applications with simulated episodes, but are unlikely
> ````

### Evidence r610

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 138 · book page 116 · b03 · lines 4438–4443 · [[AI Engineer - Attachments/RLbook2020.pdf#page=138|PDF page 138]]

> ````text
> in learning from real experience. In on-policy methods, the agent commits to always
> exploring and tries to ﬁnd the best policy that still explores. In o↵-policy methods, the
> agent also explores, but learns a deterministic optimal policy that may be unrelated to
> the policy followed.
> ````

### Evidence r611

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 138 · book page 116 · b04 · lines 4447–4459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=138|PDF page 138]]

> ````text
> O↵-policy prediction refers to learning the value function of a target policy from data
> generated by a di↵erent behavior policy. Such learning methods are based on some form
> of importance sampling, that is, on weighting returns by the ratio of the probabilities of
> taking the observed actions under the two policies, thereby transforming their expectations
> from the behavior policy to the target policy. Ordinary importance sampling uses a
> simple average of the weighted returns, whereas weighted importance sampling uses a
> weighted average. Ordinary importance sampling produces unbiased estimates, but has
> larger, possibly inﬁnite, variance, whereas weighted importance sampling always has
> ﬁnite variance and is preferred in practice. Despite their conceptual simplicity, o↵-policy
> Monte Carlo methods for both prediction and control remain unsettled and are a subject
> of ongoing research.
> ````

### Evidence r612

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 138 · book page 116 · b05 · lines 4463–4471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=138|PDF page 138]]

> ````text
> The Monte Carlo methods treated in this chapter di↵er from the DP methods treated
> in the previous chapter in two major ways. First, they operate on sample experience,
> and thus can be used for direct learning without a model. Second, they do not bootstrap.
> That is, they do not update their value estimates on the basis of other value estimates.
> These two di↵erences are not tightly linked, and can be separated. In the next chapter
> we consider methods that learn from experience, like Monte Carlo methods, but also
> bootstrap, like DP methods.
> ````

### Evidence r614

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 138 · book page 116 · b07 · lines 4481–4486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=138|PDF page 138]]

> ````text
> The term “Monte Carlo” dates from the 1940s, when physicists at Los Alamos devised
> games of chance that they could study to help understand complex physical phenomena
> relating to the atom bomb. Coverage of Monte Carlo methods in this sense can be found
> in several textbooks (e.g., Kalos and Whitlock, 1986; Rubinstein, 1981).
> ````

### Evidence r615

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 138 · book page 116 · b08 · lines 4490–4498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=138|PDF page 138]]

> ````text
> 5.1–2
> Singh and Sutton (1996) distinguished between every-visit and ﬁrst-visit MC
> methods and proved results relating these methods to reinforcement learning
> algorithms. The blackjack example is based on an example used by Widrow,
> Gupta, and Maitra (1973). The soap bubble example is a classical Dirichlet
> problem whose Monte Carlo solution was ﬁrst proposed by Kakutani (1945; see
> Hersh and Griego, 1969; Doyle and Snell, 1984).
> ````

### Evidence r616

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 138 · book page 116 · b09 · lines 4502–4505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=138|PDF page 138]]

> ````text
> Barto and Du↵(1994) discussed policy evaluation in the context of classical
> Monte Carlo algorithms for solving systems of linear equations. They used the
> ````

### Evidence r619

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b02 · lines 4520–4523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> analysis of Curtiss (1954) to point out the computational advantages of Monte
> Carlo policy evaluation for large problems.
> ````

### Evidence r620

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b03 · lines 4527–4540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> 5.3–4
> Monte Carlo ES was introduced in the 1998 edition of this book. That may have
> been the ﬁrst explicit connection between Monte Carlo estimation and control
> methods based on policy iteration. An early use of Monte Carlo methods to
> estimate action values in a reinforcement learning context was by Michie and
> Chambers (1968). In pole balancing (page 56), they used averages of episode
> durations to assess the worth (expected balancing “life”) of each possible action
> in each state, and then used these assessments to control action selections. Their
> method is similar in spirit to Monte Carlo ES with every-visit MC estimates.
> Narendra and Wheeler (1986) studied a Monte Carlo method for ergodic ﬁnite
> Markov chains that used the return accumulated between successive visits to the
> same state as a reward for adjusting a learning automaton’s action probabilities.
> ````

### Evidence r621

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b04 · lines 4544–4549 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> 5.5
> Eﬃcient o↵-policy learning has become recognized as an important challenge
> that arises in several ﬁelds. For example, it is closely related to the idea of
> “interventions” and “counterfactuals” in probabilistic graphical (Bayesian) models
> ````

### Evidence r622

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b05 · lines 4553–4555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> (e.g., Pearl, 1995; Balke and Pearl, 1994). O↵-policy methods using importance
> ````

### Evidence r623

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b06 · lines 4559–4564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> sampling have a long history and yet still are not well understood. Weighted
> importance sampling, which is also sometimes called normalized importance
> sampling (e.g., Koller and Friedman, 2009), is discussed by Rubinstein (1981),
> Hesterberg (1988), Shelton (2001), and Liu (2001) among others.
> ````

### Evidence r624

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b07 · lines 4568–4571 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> The target policy in o↵-policy learning is sometimes referred to in the literature
> as the “estimation” policy, as it was in the ﬁrst edition of this book.
> ````

### Evidence r625

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b08 · lines 4575–4579 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> 5.7
> The racetrack exercise is adapted from Barto, Bradtke, and Singh (1995), and
> from Gardner (1973).
> ````

### Evidence r626

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b09 · lines 4583–4589 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> 5.8
> Our treatment of the idea of discounting-aware importance sampling is based on
> the analysis of Sutton, Mahmood, Precup, and van Hasselt (2014). It has been
> worked out most fully to date by Mahmood (2017; Mahmood, van Hasselt, and
> Sutton, 2014).
> ````

### Evidence r627

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b10 · lines 4593–4597 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> 5.9
> Per-decision importance sampling was introduced by Precup, Sutton, and Singh
> (2000). They also combined o↵-policy learning with temporal-di↵erence learning,
> ````

### Evidence r628

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b11 · lines 4601–4604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> eligibility traces, and approximation methods, introducing subtle issues that we
> consider in later chapters.
> ````

### Evidence r629

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b12 · lines 4608–4610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> Exercise 5.15 Make new equations analogous to the importance-sampling Monte Carlo
> ````

### Evidence r630

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH05 Monte Carlo Methods|Source note]] · PDF page 139 · book page 117 · b13 · lines 4614–4618 · [[AI Engineer - Attachments/RLbook2020.pdf#page=139|PDF page 139]]

> ````text
> estimates (5.5) and (5.6), but for action value estimates Q(s, a). You will need new
> notation T(s, a) for the time steps on which the state–action pair s, a is visited on the
> episode. Do these estimates involve more or less importance-sampling correction?
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch05",
  "raw": "Sutton and Barto — RLbook — CH05 Monte Carlo Methods.md",
  "title": "Sutton and Barto · Monte Carlo Methods (PDF 113–140)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 113,
    "last": 140
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-monte-carlo-chapter": [
      "Sutton and Barto Chapter 5 on Monte Carlo methods",
      "artifact",
      "Episodic prediction and control using sampled returns."
    ],
    "monte-carlo-rl": [
      "Monte Carlo reinforcement learning",
      "method",
      "Estimate policy values by averaging returns from complete sampled episodes."
    ],
    "first-visit-monte-carlo": [
      "First-visit Monte Carlo prediction",
      "method",
      "Average the return following only the first occurrence of a state or state-action pair in each episode."
    ],
    "every-visit-monte-carlo": [
      "Every-visit Monte Carlo prediction",
      "method",
      "Average returns following every matching occurrence in an episode."
    ],
    "monte-carlo-exploring-starts": [
      "Monte Carlo exploring starts control",
      "process",
      "Generate episodes starting with positively probable state-action pairs and alternate action-value estimation with greedification."
    ],
    "mc-es-start": [
      "Sample a starting state and action",
      "step",
      "Give every feasible state-action pair nonzero probability of selection at the start."
    ],
    "mc-es-generate": [
      "Generate a complete episode",
      "step",
      "Execute the sampled start and follow the current policy through termination."
    ],
    "mc-es-update": [
      "Update first-visit action values",
      "step",
      "Traverse the return backward and update the estimate for the first encounter of each pair."
    ],
    "mc-es-greedy": [
      "Make the current policy greedy",
      "step",
      "Choose the estimated best action for updated states."
    ],
    "epsilon-soft-policy": [
      "Epsilon-soft policy",
      "concept",
      "Give each available action at least epsilon divided by the action count probability."
    ],
    "monte-carlo-on-policy-control": [
      "On-policy Monte Carlo control",
      "method",
      "Estimate visited pairs and improve a persistent exploratory policy using its own experience."
    ],
    "off-policy-rl": [
      "Off-policy reinforcement learning",
      "method",
      "Learn about one policy from experience generated by a different behavior policy."
    ],
    "on-policy-rl": [
      "On-policy reinforcement learning",
      "method",
      "Learn about or improve the policy generating the sampled actions."
    ],
    "importance-sampling": [
      "Importance sampling for policy evaluation",
      "method",
      "Correct expectation under a behavior policy by weighting by the probability ratio for the target."
    ],
    "importance-sampling-coverage": [
      "Off-policy coverage condition",
      "rule",
      "A behavior policy must give positive probability to actions the target can choose in relevant states."
    ],
    "ordinary-importance-sampling": [
      "Ordinary importance sampling",
      "method",
      "Divide summed weighted returns by the sample count."
    ],
    "weighted-importance-sampling": [
      "Weighted importance sampling",
      "method",
      "Divide summed weighted returns by the sum of weights, falling back to zero if no positive weight exists."
    ],
    "discounting-aware-importance-sampling": [
      "Discounting-aware importance sampling",
      "method",
      "Treat discount through weighted partial returns and truncate likelihood products correspondingly."
    ],
    "per-decision-importance-sampling": [
      "Per-decision importance sampling",
      "method",
      "Correct each reward term using only the prefix likelihood ratio relevant to that reward."
    ],
    "off-policy-monte-carlo-control": [
      "Off-policy Monte Carlo control",
      "method",
      "Use a soft behavior policy, weighted episode-tail returns, and a greedy target policy."
    ],
    "rlbook-blackjack": [
      "Sutton and Barto blackjack examples",
      "artifact",
      "Episodic prediction, exploring starts and off-policy comparisons defined from card game outcomes."
    ],
    "rlbook-importance-variance-counterexample": [
      "Infinite-variance importance-sampling example",
      "experiment",
      "Repeated self-transition produces unbounded estimator variance for ordinary importance sampling."
    ],
    "rlbook-soap-film": [
      "Soap-film example",
      "experiment",
      "A boundary-value problem estimated by stochastic walks to the wire-frame boundary."
    ],
    "rlbook-offpolicy-blackjack": [
      "Off-policy blackjack state experiment",
      "experiment",
      "Estimates a single blackjack state from episodes generated using uniform hit/stick choices."
    ],
    "incremental-weighted-importance-sampling": [
      "Incremental weighted importance sampling",
      "implementation",
      "Maintains a cumulative weight and a running importance-weighted mean instead of storing returns."
    ],
    "rlbook-racetrack": [
      "Racetrack task",
      "environment",
      "A discrete grid racing problem with velocity, acceleration actions, a finish line and restart after boundary collisions."
    ],
    "rl-monte-carlo-state-independence": [
      "State-local Monte Carlo estimates",
      "concept",
      "The estimate for a state uses returns from that state, independently of estimates for other states in the tabular case."
    ],
    "rl-importance-weight-variance": [
      "Importance weight variance",
      "problem",
      "Noise added to an estimate by variable importance ratios, which can become large when trajectory probabilities differ."
    ],
    "rlbook-mc-exercises": [
      "Monte Carlo exercises",
      "task",
      "The numbered tasks in chapter 5, including the racetrack implementation."
    ],
    "rlbook-epsilon-soft-proof": [
      "Policy improvement for ε-soft policies",
      "result",
      "The proof and altered-environment construction that justify Monte Carlo policy iteration with a fixed exploration floor."
    ],
    "rlbook-mc-history": [
      "Monte Carlo chapter historical notes",
      "artifact",
      "The citations and terminology documented in the chapter’s bibliographical notes."
    ],
    "off-policy-monte-carlo-prediction": [
      "Off-policy Monte Carlo prediction",
      "method",
      "Backward episode processing with weighted importance sampling to estimate a target policy’s action values."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-monte-carlo-chapter",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "rlbook-monte-carlo-chapter",
      "uses",
      "monte-carlo-rl",
      "definition",
      [
        "r04",
        "r05",
        "r07",
        "r08",
        "r10"
      ]
    ],
    [
      "monte-carlo-rl",
      "requires",
      "episodic-rl-task",
      "description",
      [
        "r04",
        "r49"
      ]
    ],
    [
      "monte-carlo-rl",
      "uses",
      "rl-return",
      "definition",
      [
        "r10",
        "r11",
        "r49"
      ]
    ],
    [
      "first-visit-monte-carlo",
      "subtype_of",
      "monte-carlo-rl",
      "definition",
      [
        "r11",
        "r21"
      ]
    ],
    [
      "every-visit-monte-carlo",
      "subtype_of",
      "monte-carlo-rl",
      "definition",
      [
        "r11",
        "r21"
      ]
    ],
    [
      "monte-carlo-rl",
      "uses",
      "rl-action-value",
      "description",
      [
        "r59",
        "r60",
        "r61",
        "r67"
      ]
    ],
    [
      "rlbook-blackjack",
      "uses",
      "monte-carlo-rl",
      "illustration",
      [
        "r23",
        "r24",
        "r40",
        "r44",
        "r45"
      ]
    ],
    [
      "monte-carlo-exploring-starts",
      "implements",
      "generalized-policy-iteration",
      "description",
      [
        "r69",
        "r71",
        "r77",
        "r103",
        "r104",
        "r105",
        "r121"
      ]
    ],
    [
      "monte-carlo-exploring-starts",
      "uses",
      "rlbook-blackjack",
      "illustration",
      [
        "r122",
        "r171"
      ]
    ],
    [
      "monte-carlo-on-policy-control",
      "uses",
      "epsilon-soft-policy",
      "description",
      [
        "r172",
        "r173",
        "r174",
        "r177",
        "r180",
        "r190",
        "r222",
        "r223",
        "r280"
      ]
    ],
    [
      "on-policy-rl",
      "uses",
      "rl-target-policy",
      "definition",
      [
        "r285",
        "r287"
      ]
    ],
    [
      "off-policy-rl",
      "uses",
      "rl-behavior-policy",
      "definition",
      [
        "r284",
        "r285",
        "r287",
        "r610",
        "r611"
      ]
    ],
    [
      "off-policy-rl",
      "has_constraint",
      "importance-sampling-coverage",
      "definition",
      [
        "r285",
        "r292"
      ]
    ],
    [
      "importance-sampling",
      "applies",
      "importance-sampling-coverage",
      "description",
      [
        "r292",
        "r299",
        "r309"
      ]
    ],
    [
      "importance-sampling",
      "has_value",
      {
        "value": "ρ(t:T−1) = ∏_{k=t}^{T−1} π(A_k given S_k)/b(A_k given S_k)",
        "datatype": "math"
      },
      "definition",
      [
        "r292",
        "r299",
        "r309"
      ],
      {
        "scope": "For a fixed environment the common transition probabilities cancel."
      }
    ],
    [
      "ordinary-importance-sampling",
      "subtype_of",
      "importance-sampling",
      "definition",
      [
        "r330",
        "r331",
        "r332",
        "r437"
      ]
    ],
    [
      "weighted-importance-sampling",
      "subtype_of",
      "importance-sampling",
      "definition",
      [
        "r330",
        "r331",
        "r332",
        "r435",
        "r436"
      ]
    ],
    [
      "ordinary-importance-sampling",
      "has_outcome",
      "rlbook-importance-variance-counterexample",
      "illustration",
      [
        "r350",
        "r353",
        "r375",
        "r376",
        "r402",
        "r403"
      ]
    ],
    [
      "weighted-importance-sampling",
      "observed_in",
      "rlbook-blackjack",
      "illustration",
      [
        "r336",
        "r337",
        "r338",
        "r349"
      ]
    ],
    [
      "off-policy-monte-carlo-control",
      "uses",
      "weighted-importance-sampling",
      "description",
      [
        "r463",
        "r467",
        "r468",
        "r469",
        "r479",
        "r480"
      ]
    ],
    [
      "discounting-aware-importance-sampling",
      "subtype_of",
      "importance-sampling",
      "description",
      [
        "r493",
        "r494",
        "r495",
        "r508",
        "r511",
        "r523"
      ]
    ],
    [
      "per-decision-importance-sampling",
      "subtype_of",
      "importance-sampling",
      "description",
      [
        "r550",
        "r551",
        "r557",
        "r565",
        "r593",
        "r599"
      ]
    ],
    [
      "monte-carlo-exploring-starts",
      "has_step",
      "mc-es-start",
      "description",
      [
        "r116"
      ]
    ],
    [
      "monte-carlo-exploring-starts",
      "has_step",
      "mc-es-generate",
      "description",
      [
        "r116"
      ]
    ],
    [
      "monte-carlo-exploring-starts",
      "has_step",
      "mc-es-update",
      "description",
      [
        "r116",
        "r121"
      ]
    ],
    [
      "monte-carlo-exploring-starts",
      "has_step",
      "mc-es-greedy",
      "description",
      [
        "r103",
        "r116"
      ]
    ],
    [
      "mc-es-start",
      "precedes",
      "mc-es-generate",
      "description",
      [
        "r116"
      ],
      {
        "workflow": "monte-carlo-exploring-starts"
      }
    ],
    [
      "mc-es-generate",
      "precedes",
      "mc-es-update",
      "description",
      [
        "r116"
      ],
      {
        "workflow": "monte-carlo-exploring-starts"
      }
    ],
    [
      "mc-es-update",
      "precedes",
      "mc-es-greedy",
      "description",
      [
        "r103",
        "r116"
      ],
      {
        "workflow": "monte-carlo-exploring-starts"
      }
    ],
    [
      "mc-es-greedy",
      "repeats",
      "mc-es-start",
      "description",
      [
        "r116"
      ],
      {
        "workflow": "monte-carlo-exploring-starts",
        "condition": "Generate another training episode."
      }
    ],
    [
      "rlbook-monte-carlo-chapter",
      "contains",
      "rlbook-soap-film",
      "illustration",
      [
        "r54"
      ]
    ],
    [
      "rlbook-soap-film",
      "uses",
      "rl-policy-evaluation",
      "illustration",
      [
        "r54"
      ],
      {
        "analogy": "Boundary points fix the height and interior grid heights satisfy the average over four nearest neighbors."
      }
    ],
    [
      "rlbook-monte-carlo-chapter",
      "contains",
      "rlbook-offpolicy-blackjack",
      "illustration",
      [
        "r336",
        "r337"
      ]
    ],
    [
      "rlbook-offpolicy-blackjack",
      "evaluates",
      "rl-state-value",
      "observation",
      [
        "r336",
        "r337"
      ],
      {
        "state": "Dealer shows two, player sum is 13, usable ace",
        "behavior": "Uniform hit or stick",
        "target": "Stick only on 20 or 21"
      }
    ],
    [
      "rlbook-offpolicy-blackjack",
      "compares",
      "ordinary-importance-sampling",
      "observation",
      [
        "r336"
      ]
    ],
    [
      "rlbook-offpolicy-blackjack",
      "compares",
      "weighted-importance-sampling",
      "observation",
      [
        "r336"
      ]
    ],
    [
      "rlbook-offpolicy-blackjack",
      "has_value",
      {
        "value": -0.27726,
        "datatype": "decimal"
      },
      "observation",
      [
        "r337"
      ],
      {
        "metric": "Approximate state value under target policy",
        "method": "Reference simulation with 100 million target-policy episodes"
      }
    ],
    [
      "monte-carlo-rl",
      "uses",
      "rl-monte-carlo-state-independence",
      "description",
      [
        "r46",
        "r50",
        "r51",
        "r603",
        "r604",
        "r612"
      ],
      {
        "condition": "Estimate a state from a sample of complete returns",
        "consequence": "No bootstrapping from neighboring value estimates and no need to estimate unrelated states."
      }
    ],
    [
      "rlbook-soap-film",
      "uses",
      "monte-carlo-rl",
      "illustration",
      [
        "r55",
        "r58"
      ],
      {
        "sampling": "Walk uniformly among adjacent grid points until hitting the wire boundary, then average the terminal heights."
      }
    ],
    [
      "monte-carlo-exploring-starts",
      "requires",
      "rl-exploration-exploitation",
      "description",
      [
        "r62",
        "r63",
        "r64",
        "r609"
      ],
      {
        "condition": "Every state–action pair has a nonzero starting probability, which can be difficult to arrange in real environments."
      }
    ],
    [
      "monte-carlo-on-policy-control",
      "applies",
      "greedy-action-selection",
      "description",
      [
        "r90",
        "r93",
        "r178",
        "r283"
      ],
      {
        "scope": "With an ε-soft policy, greedification reallocates probability within the ε-soft family."
      }
    ],
    [
      "monte-carlo-exploring-starts",
      "implements",
      "generalized-policy-iteration",
      "description",
      [
        "r78",
        "r89",
        "r106",
        "r107",
        "r108",
        "r605",
        "r606"
      ],
      {
        "cadence": "Evaluate from each completed episode, then improve only on the states visited in the episode."
      }
    ],
    [
      "importance-sampling-coverage",
      "has_constraint",
      {
        "value": "π(a∣s) > 0 implies b(a∣s) > 0",
        "datatype": "math"
      },
      "definition",
      [
        "r288",
        "r289",
        "r310"
      ],
      {
        "reason": "Behavior returns otherwise have the wrong expectation for the target and missing trajectories cannot be reweighted into the sample."
      }
    ],
    [
      "incremental-weighted-importance-sampling",
      "implements",
      "weighted-importance-sampling",
      "description",
      [
        "r438",
        "r444",
        "r453"
      ]
    ],
    [
      "off-policy-monte-carlo-control",
      "uses",
      "incremental-weighted-importance-sampling",
      "description",
      [
        "r453",
        "r471"
      ]
    ],
    [
      "rlbook-racetrack",
      "instance_of",
      "episodic-rl-task",
      "illustration",
      [
        "r484",
        "r492"
      ],
      {
        "rules": "Velocity and position are discrete; a segment crossing the finish terminates the episode and other boundary crossings reset to the start."
      }
    ],
    [
      "discounting-aware-importance-sampling",
      "mitigates",
      "rl-importance-weight-variance",
      "description",
      [
        "r505",
        "r626"
      ],
      {
        "scope": "Discounted returns with later independent ratios that add variance without changing the expected update."
      }
    ],
    [
      "first-visit-monte-carlo",
      "has_value",
      {
        "value": "Initialize return lists and arbitrary state values. Generate an episode under π, sweep backward with G ← γG + Rₜ₊₁, and append G to the state’s returns only at its earliest occurrence in the episode. Set V to their average.",
        "datatype": "text"
      },
      "description",
      [
        "r09",
        "r10",
        "r11",
        "r12",
        "r13",
        "r14",
        "r15",
        "r16",
        "r17",
        "r18",
        "r19"
      ],
      {
        "listing": "First-visit MC prediction"
      }
    ],
    [
      "rlbook-blackjack",
      "has_value",
      {
        "value": "The evaluated policy sticks at player sums 20 and 21 and hits at lower sums. Figure 5.1 separates states with and without a usable ace, with axes for player sum 12–21 and dealer card ace–10, at 10,000 and 500,000 episodes.",
        "datatype": "text"
      },
      "illustration",
      [
        "r26",
        "r27",
        "r29",
        "r30",
        "r31",
        "r32",
        "r33",
        "r34",
        "r35",
        "r36",
        "r37",
        "r38",
        "r39",
        "r40",
        "r47"
      ],
      {
        "example": "5.1",
        "figure": "5.1"
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Explain the shapes of the estimated blackjack value surfaces. Predict and justify the effect of replacing first-visit by every-visit Monte Carlo.",
        "datatype": "text"
      },
      "description",
      [
        "r41",
        "r42",
        "r43"
      ],
      {
        "exercise": "5.1–5.2"
      }
    ],
    [
      "rlbook-soap-film",
      "has_value",
      {
        "value": "The height of the soap film is fixed at the wire boundary. Averaging the boundary heights reached by walks started at the point estimates its interior height without explicitly solving every intermediate point.",
        "datatype": "text"
      },
      "illustration",
      [
        "r52",
        "r53",
        "r56"
      ],
      {
        "example": "5.2"
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Draw an action-value Monte Carlo backup diagram.",
        "datatype": "text"
      },
      "description",
      [
        "r68"
      ],
      {
        "exercise": "5.3"
      }
    ],
    [
      "monte-carlo-exploring-starts",
      "has_value",
      {
        "value": "Repeated complete policy evaluation alternates with greedy action-value improvement. A practical implementation interleaves one completed episode with updating visited pairs and re-greedifying the corresponding policy.",
        "datatype": "text"
      },
      "description",
      [
        "r70",
        "r71",
        "r72",
        "r73",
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
        "r109"
      ],
      {
        "equation": "5.1"
      }
    ],
    [
      "monte-carlo-exploring-starts",
      "has_value",
      {
        "value": "πₖ₊₁(s) = argmaxₐ qπₖ(s,a); qπₖ(s,πₖ₊₁(s)) = maxₐ qπₖ(s,a) ≥ vπₖ(s)",
        "datatype": "math"
      },
      "definition",
      [
        "r90",
        "r91",
        "r92",
        "r93",
        "r96",
        "r97",
        "r98",
        "r99",
        "r100",
        "r101",
        "r102",
        "r103"
      ],
      {
        "equation": "5.1 and policy improvement"
      }
    ],
    [
      "monte-carlo-exploring-starts",
      "has_value",
      {
        "value": "Initialize π, Q and return lists. Give every starting pair positive probability, generate the episode following π after its start, then in reverse time update each first-visited pair with an average return and make π greedy in Q for its state.",
        "datatype": "text"
      },
      "description",
      [
        "r112",
        "r113",
        "r114",
        "r115",
        "r116",
        "r117",
        "r118",
        "r123"
      ],
      {
        "listing": "Monte Carlo ES"
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Replace the list of all observed returns for a pair with a running incremental mean.",
        "datatype": "text"
      },
      "description",
      [
        "r119",
        "r120"
      ],
      {
        "exercise": "5.4"
      }
    ],
    [
      "rlbook-blackjack",
      "has_value",
      {
        "value": "Figure 5.2 plots the learned optimal policy and values with and without a usable ace. The no-usable-ace boundary depends strongly on the dealer card, whereas the usable-ace boundary is near 18 or 19. The values are derived from the action values estimated by Monte Carlo ES.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r158",
        "r159",
        "r160",
        "r161",
        "r162",
        "r163",
        "r164",
        "r165",
        "r166",
        "r167",
        "r168",
        "r169",
        "r170",
        "r171",
        "r175"
      ],
      {
        "figure": "5.2"
      }
    ],
    [
      "monte-carlo-on-policy-control",
      "has_value",
      {
        "value": "Generate episodes using an ε-soft policy. Update Q as the average first-visit return for each pair, select one maximizing action at the updated state, and give it probability 1−ε+ε/|A(s)|. Give every other action ε/|A(s)|.",
        "datatype": "text"
      },
      "description",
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
        "r188",
        "r189",
        "r207"
      ],
      {
        "listing": "On-policy first-visit MC control"
      }
    ],
    [
      "rlbook-epsilon-soft-proof",
      "supports",
      "monte-carlo-on-policy-control",
      "description",
      [
        "r190",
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
        "r222"
      ],
      {
        "condition": "ε-soft starting policy and ε-greedy policy improvement"
      }
    ],
    [
      "rlbook-epsilon-soft-proof",
      "has_value",
      {
        "value": "Σₐπ′(a∣s)qπ(s,a) = (ε/|A(s)|)Σₐqπ(s,a) + (1−ε)maxₐqπ(s,a) ≥ Σₐπ(a∣s)qπ(s,a) = vπ(s)",
        "datatype": "math"
      },
      "definition",
      [
        "r190",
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
        "r222"
      ],
      {
        "equation": "5.2",
        "reason": "The probabilities left after subtracting the uniform exploration floor sum to 1−ε."
      }
    ],
    [
      "rlbook-epsilon-soft-proof",
      "has_value",
      {
        "value": "Move ε-softness into the environment. With probability ε the environment replaces the selected action by a uniform random action. An unimprovable ε-soft policy has the same value equation as the altered environment’s optimal value and attains that value by uniqueness.",
        "datatype": "text"
      },
      "description",
      [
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
        "r260",
        "r261",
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
        "r273",
        "r274",
        "r275",
        "r276",
        "r277",
        "r278",
        "r279",
        "r280",
        "r281"
      ],
      {
        "scope": "Fixed exploration floor"
      }
    ],
    [
      "importance-sampling",
      "has_value",
      {
        "value": "ρₜ:T−1 = ∏ₖ₌ₜ^{T−1} π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ); E_b[ρₜ:T−1Gₜ ∣ Sₜ=s] = vπ(s)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r310",
        "r311"
      ],
      {
        "equations": "5.3–5.4",
        "reason": "State transition probabilities cancel between the target and behavior trajectory likelihoods."
      }
    ],
    [
      "ordinary-importance-sampling",
      "has_value",
      {
        "value": "V(s) = (Σₜ∈T(s) ρₜ:T(t)−1 Gₜ)/|T(s)|",
        "datatype": "math"
      },
      "definition",
      [
        "r312",
        "r313",
        "r314",
        "r315",
        "r316",
        "r317",
        "r318",
        "r319",
        "r320",
        "r321"
      ],
      {
        "equation": "5.5",
        "visit_set": "First-visit uses the first occurrence in each episode and every-visit uses all occurrences."
      }
    ],
    [
      "weighted-importance-sampling",
      "has_value",
      {
        "value": "V(s) = (Σₜ∈T(s) ρₜ:T(t)−1 Gₜ)/(Σₜ∈T(s) ρₜ:T(t)−1)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r334"
      ],
      {
        "equation": "5.6",
        "zero_denominator": "Estimate zero",
        "bias": "Ordinary first-visit is unbiased. Weighted first-visit bias tends to zero.",
        "variance": "The weighted estimate's variance tends to zero when returns are bounded, even if the ratios have infinite variance."
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "For a single state and action with self-transition probability p, unit reward per step, and γ=1, calculate the first-visit and every-visit estimates after observing one episode of ten steps.",
        "datatype": "text"
      },
      "description",
      [
        "r333"
      ],
      {
        "exercise": "5.5"
      }
    ],
    [
      "rlbook-offpolicy-blackjack",
      "has_value",
      {
        "value": "For player 13 with usable ace versus dealer 2, the target policy sticks at 20 or 21 and has estimated value −0.27726. The behavior samples hit and stick with equal probability. Both methods learned from 10,000 episodes across 100 runs. Weighted sampling had lower early mean squared error.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r351"
      ],
      {
        "example": "5.4",
        "figure": "5.3"
      }
    ],
    [
      "rlbook-importance-variance-counterexample",
      "has_value",
      {
        "value": "At the single nonterminal state, right terminates at reward 0 and left returns to the state with probability .9 at reward 0 or terminates with probability .1 at reward +1. The target always chooses left, the behavior chooses either action equally, γ=1, and true value is 1. Figure 5.4 shows ten unstable ordinary runs after millions of episodes. Weighted estimates equal 1 after the first episode that ends with left.",
        "datatype": "text"
      },
      "illustration",
      [
        "r350",
        "r353",
        "r354",
        "r355",
        "r356",
        "r357",
        "r358",
        "r359",
        "r360",
        "r361",
        "r362",
        "r363",
        "r364",
        "r365",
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
        "r390"
      ],
      {
        "example": "5.5",
        "figure": "5.4"
      }
    ],
    [
      "rl-importance-weight-variance",
      "has_value",
      {
        "value": "Var[X] = E[X²] − E[X]²; E_b[(ρG)²] = 0.2 Σₖ₌₀^∞1.8ᵏ = ∞",
        "datatype": "math"
      },
      "definition",
      [
        "r377",
        "r378",
        "r379",
        "r380",
        "r381",
        "r382",
        "r383",
        "r384",
        "r385",
        "r386",
        "r387",
        "r388",
        "r389",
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
        "r426",
        "r432"
      ],
      {
        "derivation": "Only all-left paths contribute. For k loops and one terminal left, probability is (0.5)^(k+1)·0.9^k·0.1 and squared weight is 2^(2k+2)."
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Convert ordinary and weighted estimators to action values, explain the briefly increasing weighted error in Figure 5.3, and determine whether the counterexample still has infinite variance using every-visit MC.",
        "datatype": "text"
      },
      "description",
      [
        "r427",
        "r428",
        "r429",
        "r430",
        "r431"
      ],
      {
        "exercises": "5.6–5.8"
      }
    ],
    [
      "incremental-weighted-importance-sampling",
      "has_value",
      {
        "value": "Vₙ = (Σₖ₌₁^{n−1} WₖGₖ)/(Σₖ₌₁^{n−1} Wₖ); Cₙ = Σₖ₌₁ⁿ Wₖ; Vₙ₊₁ = Vₙ + (Wₙ/Cₙ)(Gₙ−Vₙ)",
        "datatype": "math"
      },
      "definition",
      [
        "r435",
        "r436",
        "r437",
        "r438",
        "r439",
        "r440",
        "r441",
        "r442",
        "r443",
        "r444",
        "r445",
        "r446",
        "r447",
        "r448",
        "r449",
        "r450",
        "r451",
        "r452",
        "r453",
        "r457"
      ],
      {
        "equations": "5.7–5.8",
        "initialization": "C₀=0 and V₁ arbitrary."
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Implement incremental every-visit MC and derive the incremental weighted update from the weighted-mean definition.",
        "datatype": "text"
      },
      "description",
      [
        "r454",
        "r455",
        "r456"
      ],
      {
        "exercises": "5.9–5.10"
      }
    ],
    [
      "off-policy-monte-carlo-prediction",
      "uses",
      "incremental-weighted-importance-sampling",
      "description",
      [
        "r459",
        "r460",
        "r461",
        "r462",
        "r463",
        "r464",
        "r465",
        "r466",
        "r472"
      ],
      {}
    ],
    [
      "off-policy-monte-carlo-prediction",
      "has_value",
      {
        "value": "Choose a behavior policy covering π, generate an episode, initialize G=0 and W=1, sweep backward while W≠0, update G, add W to the pair’s cumulative weight C, move Q toward return G by W/C, and multiply W by π(Aₜ∣Sₜ)/b(Aₜ∣Sₜ).",
        "datatype": "text"
      },
      "description",
      [
        "r459",
        "r460",
        "r461",
        "r462",
        "r463",
        "r464",
        "r465",
        "r466",
        "r472"
      ],
      {
        "listing": "Off-policy MC prediction"
      }
    ],
    [
      "off-policy-monte-carlo-control",
      "has_value",
      {
        "value": "Update Q with the weighted return in reverse order and change π(Sₜ) to a consistently tie-broken greedy action. Break if Aₜ differs from it; otherwise W←W/b(Aₜ∣Sₜ). Only the episode tail that agrees with the target policy can be used.",
        "datatype": "text"
      },
      "description",
      [
        "r474",
        "r475",
        "r476",
        "r477",
        "r478",
        "r479",
        "r480",
        "r485"
      ],
      {
        "listing": "Off-policy MC control"
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Explain why the control algorithm divides W by the behavior probability alone.",
        "datatype": "text"
      },
      "description",
      [
        "r481",
        "r482",
        "r483"
      ],
      {
        "exercise": "5.11"
      }
    ],
    [
      "rlbook-racetrack",
      "has_value",
      {
        "value": "Minimize steps to cross the finish from a random starting cell at zero velocity. The nine actions change each velocity component by −1, 0 or 1. Each component must remain between 0 and 4 and both may be zero only at the starting line. Each step costs −1. A nonfinish boundary hit resets to a random start cell at zero velocity. Both intended velocity increments are replaced by zero with probability .1. Show learned-policy trajectories with that noise disabled.",
        "datatype": "text"
      },
      "illustration",
      [
        "r484",
        "r487",
        "r488",
        "r489",
        "r490",
        "r491",
        "r492",
        "r506"
      ],
      {
        "exercise": "5.12",
        "figure": "5.5"
      }
    ],
    [
      "discounting-aware-importance-sampling",
      "has_value",
      {
        "value": "For a 100-step episode with γ=0, the return is the first reward. Ratios after the first action needlessly contribute variance while preserving expectation.",
        "datatype": "text"
      },
      "description",
      [
        "r494",
        "r495",
        "r496",
        "r497",
        "r498",
        "r499",
        "r500",
        "r501",
        "r502",
        "r503",
        "r504",
        "r505"
      ],
      {
        "example": "Early reward with a long later trajectory"
      }
    ],
    [
      "discounting-aware-importance-sampling",
      "has_value",
      {
        "value": "Gₜ = (1−γ)Σₕ₌ₜ₊₁^{T−1} γ^{h−t−1} Ḡₜ:ₕ + γ^{T−t−1}Ḡₜ:T, where Ḡₜ:ₕ = Σₖ₌ₜ₊₁ʰ Rₖ",
        "datatype": "math"
      },
      "definition",
      [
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
        "r520",
        "r521",
        "r522"
      ],
      {
        "scope": "Return decomposition"
      }
    ],
    [
      "discounting-aware-importance-sampling",
      "has_value",
      {
        "value": "Weight each flat partial return ending at h by the ratio through action h−1 and its discount coefficient. Divide the resulting sum by the visit count for ordinary sampling or by the sum of the coefficient-weighted ratios for weighted sampling. At γ=1 these recover the original estimators.",
        "datatype": "text"
      },
      "description",
      [
        "r523",
        "r524",
        "r525",
        "r526",
        "r527",
        "r528",
        "r529",
        "r530",
        "r531",
        "r532",
        "r533",
        "r534",
        "r535",
        "r536",
        "r537",
        "r538",
        "r539",
        "r540",
        "r541",
        "r542",
        "r543",
        "r544",
        "r545",
        "r546",
        "r547",
        "r548"
      ],
      {
        "equations": "5.9–5.10"
      }
    ],
    [
      "per-decision-importance-sampling",
      "has_value",
      {
        "value": "E_b[π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ) ∣ Sₖ] = 1; E_b[ρₜ:T−1Rₜ₊ₖ] = E_b[ρₜ:t+k−1 Rₜ₊ₖ]",
        "datatype": "math"
      },
      "definition",
      [
        "r551",
        "r552",
        "r553",
        "r554",
        "r555",
        "r556",
        "r557",
        "r558",
        "r559",
        "r560",
        "r561",
        "r562",
        "r563",
        "r564",
        "r565",
        "r566",
        "r567",
        "r568",
        "r569",
        "r570",
        "r571",
        "r572",
        "r573",
        "r574",
        "r575",
        "r576",
        "r577",
        "r578",
        "r579",
        "r580",
        "r581",
        "r582",
        "r583",
        "r584",
        "r585",
        "r586",
        "r587",
        "r591"
      ],
      {
        "equations": "5.11–5.14",
        "idea": "Condition away ratios after the actions that produced the reward."
      }
    ],
    [
      "per-decision-importance-sampling",
      "has_value",
      {
        "value": "G̃ₜ = Σₖ₌₁^{T−t} γ^{k−1}ρₜ:t+k−1 Rₜ₊ₖ; V(s) = |T(s)|⁻¹ Σₜ∈T(s) G̃ₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r588",
        "r589",
        "r590",
        "r593",
        "r594",
        "r595",
        "r596",
        "r597",
        "r598",
        "r599",
        "r607"
      ],
      {
        "equation": "5.15"
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Derive cancellation of the later factors and modify the control algorithm to use a truncated weighted estimator of action values.",
        "datatype": "text"
      },
      "description",
      [
        "r600",
        "r601"
      ],
      {
        "exercises": "5.13–5.14"
      }
    ],
    [
      "rlbook-mc-history",
      "has_value",
      {
        "value": "The notes trace the term Monte Carlo to 1940s Los Alamos, the two visit conventions to Singh and Sutton (1996), blackjack to Widrow, Gupta, and Maitra (1973), and evaluation as solving linear equations to Barto and Duff (1994) with Curtiss (1954).",
        "datatype": "text"
      },
      "reported",
      [
        "r614",
        "r615",
        "r616",
        "r619"
      ],
      {
        "record": "Chapter 5 bibliography"
      }
    ],
    [
      "rlbook-mc-history",
      "has_value",
      {
        "value": "The 1998 edition introduced Monte Carlo ES. The notes connect off-policy estimation to intervention and counterfactuals, document the names normalized importance sampling and estimation policy, and credit Precup, Sutton, and Singh (2000) with per-decision importance sampling.",
        "datatype": "text"
      },
      "reported",
      [
        "r620",
        "r621",
        "r622",
        "r623",
        "r624",
        "r625",
        "r626",
        "r627",
        "r628"
      ],
      {
        "record": "Sections 5.3–5.9 bibliography"
      }
    ],
    [
      "rlbook-mc-exercises",
      "has_value",
      {
        "value": "Define T(s,a), derive first- and every-visit ordinary and weighted estimators for Q(s,a), and compare their required importance adjustment to estimating V(s).",
        "datatype": "text"
      },
      "description",
      [
        "r629",
        "r630"
      ],
      {
        "exercise": "5.15"
      }
    ],
    [
      "rlbook-blackjack",
      "has_value",
      {
        "value": "The model counts 200 nonterminal states, using ten player totals from 12 through 21, ten dealer-card values, and two usable-ace possibilities.",
        "datatype": "text"
      },
      "illustration",
      [
        "r22",
        "r25"
      ],
      {
        "example": "5.1"
      }
    ],
    [
      "off-policy-rl",
      "has_value",
      {
        "value": "Off-policy learning evaluates or improves a target policy using data generated by a separate behavior policy.",
        "datatype": "text"
      },
      "definition",
      [
        "r286"
      ],
      {}
    ],
    [
      "off-policy-monte-carlo-control",
      "has_value",
      {
        "value": "The behavior policy is soft so all actions remain available for exploration as the target becomes greedy.",
        "datatype": "text"
      },
      "description",
      [
        "r470"
      ],
      {
        "condition": "Every state–action probability is positive."
      }
    ],
    [
      "rlbook-monte-carlo-chapter",
      "contains",
      "rlbook-mc-exercises",
      "description",
      [
        "r41",
        "r601"
      ],
      {}
    ],
    [
      "off-policy-monte-carlo-prediction",
      "uses",
      "weighted-importance-sampling",
      "description",
      [
        "r459",
        "r464"
      ],
      {}
    ],
    [
      "rlbook-offpolicy-blackjack",
      "compares",
      "weighted-importance-sampling",
      "description",
      [
        "r336",
        "r349"
      ],
      {}
    ],
    [
      "rlbook-offpolicy-blackjack",
      "compares",
      "ordinary-importance-sampling",
      "description",
      [
        "r336",
        "r340"
      ],
      {}
    ],
    [
      "rlbook-importance-variance-counterexample",
      "validates",
      "rl-importance-weight-variance",
      "description",
      [
        "r377",
        "r421"
      ],
      {}
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Section or chapter heading."
    ],
    "r06": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r20": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r28": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r48": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r57": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r65": [
      "restatement",
      "The page drawings are print decoration associated with the preserved notes and page layout."
    ],
    "r66": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r95": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r110": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r111": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r124": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r176": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r208": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r282": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r290": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r291": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r322": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r335": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r352": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r391": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r433": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r434": [
      "navigation",
      "Section or chapter heading."
    ],
    "r458": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r473": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r486": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r507": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r549": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r592": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r602": [
      "navigation",
      "Summary heading."
    ],
    "r608": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r613": [
      "navigation",
      "Section or chapter heading."
    ],
    "r617": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r618": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r631": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r632": [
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
  "raw_sha256": "efc7810e35c87d68c8a66214fd337ce03513520c487a901d9c95b69e7e714983",
  "summary_sha256": "acb9b45d61d09f5a4f17714410f5ee2022a36cc91ba04adf505ceed8f478c72e"
}
-->
