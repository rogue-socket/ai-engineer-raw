---
type: kg-source
kg_id: sutton-barto-rlbook-ch04
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: f2397cf24ffe165316dcf2811c62199dc50e14ec657f2e4452034f6af65693db
summary_sha256: a07dfd2eef2664e289aa1b74c2abf0b29ba7f80cbc765a68f9ca9aec2ff9b824
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-planning", "topic/value-estimation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Dynamic Programming (PDF 95–112)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH04 Dynamic Programming|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF pages 95–112]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-chapter|Sutton and Barto Chapter 4 on dynamic programming]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-97090e3bfdd5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-chapter|Sutton and Barto Chapter 4 on dynamic programming]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] · definition · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r33|r33]] ^a-d7579b01a73b
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-transition-model|Transition and reward dynamics]] · definition · scope = Exact DP for a known finite MDP. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r428|r428]] ^a-eb8ce7e5e961
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · definition · [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] ^a-49f07e9f4ce4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · [[#Evidence r33|r33]] [[#Evidence r50|r50]] ^a-1b0bb603431d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement|Policy improvement]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement-theorem|Policy improvement theorem]] · definition · [[#Evidence r164|r164]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] ^a-a4868b262383
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement-theorem|Policy improvement theorem]] **has value** If qπ(s, π′(s)) ≥ vπ(s) for all s, then vπ′(s) ≥ vπ(s) for all s. · definition · condition = Deterministic action rules as stated in the theorem. · [[#Evidence r164|r164]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] ^a-4b5f960d9690
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · description · [[#Evidence r227|r227]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] ^a-459bf8aee7a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement|Policy improvement]] · description · [[#Evidence r227|r227]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] ^a-dd63420a7ea1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-jacks-car-rental|Jack's car rental MDP]] · illustration · [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r304|r304]] [[#Evidence r307|r307]] ^a-546321a3ae7d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement-theorem|Policy improvement theorem]] · description · implementation = Avoid switching perpetually among equally good policies. · [[#Evidence r238|r238]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] ^a-25b75258739f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] · definition · [[#Evidence r320|r320]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r336|r336]] ^a-e2779f2c31f2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gambler-mdp|Gambler's problem]] · illustration · [[#Evidence r355|r355]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] ^a-6b014b846835
- [[AI Engineer - Knowledge Graph/Graph/Entities/asynchronous-rl-dp|Asynchronous dynamic programming]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] · description · [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r424|r424]] ^a-79ebf0c63a10
- [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · definition · [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] ^a-35aa8fdc0f48
- [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement|Policy improvement]] · definition · [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r416|r416]] ^a-8957c73348a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] · description · [[#Evidence r400|r400]] [[#Evidence r407|r407]] ^a-d73cfa7ad6e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/finite-markov-decision-process|Finite Markov decision process]] · description · [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r426|r426]] [[#Evidence r433|r433]] ^a-714c9697d99b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-init|Initialize a policy and value table]] · description · [[#Evidence r239|r239]] ^a-d5fa5365745d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-evaluate|Evaluate the fixed policy]] · description · [[#Evidence r227|r227]] [[#Evidence r239|r239]] ^a-d7990ddc95fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-improve|Make a greedy policy improvement]] · description · [[#Evidence r206|r206]] [[#Evidence r227|r227]] ^a-17c3750a0a60
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-check-stable|Check for a stable policy]] · description · [[#Evidence r239|r239]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] ^a-f2bb0013cb96
- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-init|Initialize a policy and value table]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-evaluate|Evaluate the fixed policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[#Evidence r239|r239]] ^a-a361646df39f
- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-evaluate|Evaluate the fixed policy]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-improve|Make a greedy policy improvement]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[#Evidence r227|r227]] ^a-32934084ffc2
- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-improve|Make a greedy policy improvement]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-check-stable|Check for a stable policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · [[#Evidence r239|r239]] ^a-209ca0e1fdc5
- [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-check-stable|Check for a stable policy]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/dp-policy-evaluate|Evaluate the fixed policy]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] · condition = The policy changed and requires evaluation. · [[#Evidence r227|r227]] [[#Evidence r239|r239]] ^a-039a19f2a621
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · view = Simultaneous linear system when dynamics are known; iterative evaluation repeatedly applies expected one-step updates until a tolerance is met. · [[#Evidence r51|r51]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r72|r72]] ^a-3fced6361749
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-chapter|Sutton and Barto Chapter 4 on dynamic programming]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-evaluation-gridworld|Gridworld policy evaluation example]] · illustration · [[#Evidence r92|r92]] [[#Evidence r151|r151]] ^a-08d6851edff6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-evaluation-gridworld|Gridworld policy evaluation example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · illustration · policy = Equiprobable random · transitions = Four cardinal moves; a move beyond the boundary stays in place · reward = −1 per step until terminal · outcome = The greedy policies in the figure are optimal after the third iteration in this example. · [[#Evidence r92|r92]] [[#Evidence r151|r151]] ^a-235c3fe0cfd3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement-theorem|Policy improvement theorem]] **has constraint** Any distribution over tied maximizing actions and zero probability for submaximal actions · description · [[#Evidence r165|r165]] [[#Evidence r188|r188]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] ^a-65f57eec758d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gambler-mdp|Gambler's problem]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/episodic-rl-task|Episodic task]] · illustration · terminal capital = 0 or 100 · actions = Whole-dollar stakes from 0 to min(s, 100−s) · discounting = Undiscounted · [[#Evidence r355|r355]] ^a-dfaa699243f8
- [[AI Engineer - Knowledge Graph/Graph/Entities/asynchronous-rl-dp|Asynchronous dynamic programming]] **has constraint** In the undiscounted episodic case, some update orders fail to converge. · description · [[#Evidence r395|r395]] ^a-faeb121bd669
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-modified-policy-iteration|Modified policy iteration]] · definition · [[#Evidence r438|r438]] ^a-14dc5f2d973e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-modified-policy-iteration|Modified policy iteration]] · definition · [[#Evidence r438|r438]] ^a-becaaafd47a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-jacobi-policy-evaluation|Jacobi-style policy evaluation]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · description · [[#Evidence r439|r439]] [[#Evidence r442|r442]] ^a-c65d9659416c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gauss-seidel-policy-evaluation|Gauss–Seidel-style policy evaluation]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · description · [[#Evidence r442|r442]] ^a-e75f77a6c58c
- [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-optimality-equation|Bellman optimality equation]] **has value** v*(s)=maxₐ Σₛ′,ᵣ p(s′,r∣s,a)[r+γv*(s′)]; q*(s,a)=Σₛ′,ᵣ p(s′,r∣s,a)[r+γ maxₐ′q*(s′,a′)] · definition · equations = 4.1–4.2 · scope = DP uses exact dynamics in tabular finite MDP backups; the Markov formulation is shared with sample-based RL. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r33|r33]] ^a-d45e7bae08e9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] **has value** vπ(s)=Σₐπ(a∣s)Σₛ′,ᵣp(s′,r∣s,a)[r+γvπ(s′)]; update vₖ₊₁ by replacing successor vπ with vₖ. · definition · equations = 4.3–4.5 · scope = Iterate toward unique fixed point under ordinary discount/termination conditions. In-place pseudocode stops when max absolute sweep change Δ is below θ; terminal value zero. · [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] ^a-43f84737d04e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-evaluation-gridworld|Gridworld policy evaluation example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · illustration · example = 4.1 and Figure 4.1 · scope = 4×4, two drawn terminals, −1 per step and random uniform moves, clipping at edges. The depicted greedy policies become optimal by k=3 although the evaluation target is still the random-policy value. · [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r100|r100]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] ^a-cc4c7d65d31c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-evaluation-gridworld|Gridworld policy evaluation example]] **has value** [[0, -14, -20, -22], [-14, -18, -20, -20], [-20, -20, -18, -14], [-22, -20, -14, 0]] · observation · quantity = The limiting random-policy values in Figure 4.1 · [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] ^a-b070382271fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement-theorem|Policy improvement theorem]] **has value** qπ(s,π′(s))≥vπ(s) ∀s ⇒ vπ′(s)≥vπ(s) ∀s · definition · equations = 4.6–4.9 · proof = Replace the current value with the candidate action backup, follow π′, and repeatedly apply the inequality before taking the expected full return. Strict advantage at an initial state gives strict improvement there. · [[#Evidence r99|r99]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] ^a-36a1dff22e24
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-improvement|Policy improvement]] **has value** π′(s)∈argmaxₐ Σₛ′,ᵣp(s′,r∣s,a)[r+γvπ(s′)] · definition · scope = If values of greedy improvement and old policy agree, they satisfy the optimality equation. In stochastic policies probability can be distributed among maximizing actions. · [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r225|r225]] ^a-2b91d5eb524a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-iteration|Policy iteration]] **has value** Initialize arbitrary V and policy; alternate converged evaluation and greedy improvement until policy stable; take care with ties so greedification cannot flip equally good actions indefinitely. · description · [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] ^a-b8cbc5e667d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-jacks-car-rental|Jack's car rental MDP]] **has value** Two sites with Poisson rental means 3,4 and return means 3,2. Rental earns $10, overnight transfer costs $2; capacity 20 per site, maximum five transfers and γ=.9. Figure 4.2 depicts zero, then four iterations of policy changes and final value surface. · description · figure = 4.2 · scope = Negative movement values mean transfers from the second site to the first. · [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] ^a-5b92c7a0bf97
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] **has value** vₖ₊₁(s)=maxₐ Σₛ′,ᵣp(s′,r∣s,a)[r+γvₖ(s′)] · definition · equation = 4.10 · scope = One evaluation sweep interleaved with greedy improvement; arbitrary initialization and stable convergence under discounted finite MDP assumptions. Output the maximizing policy after a residual threshold. · [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r354|r354]] ^a-cbf92af7468b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-gambler-mdp|Gambler's problem]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] · illustration · figure = 4.3 · scope = Coin outcome increases or decreases the stake, terminal capital 0 or 100 and reward one for reaching 100. For p heads=.4 the plotted stakes jump near 25,50,75 and ties allow other optimal policies. · [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r386|r386]] ^a-d65823b5eff9
- [[AI Engineer - Knowledge Graph/Graph/Entities/asynchronous-rl-dp|Asynchronous dynamic programming]] **has value** In-place updates can occur in any suitable order and focus on states visited by an acting agent. This can improve decisions before a full sweep, even where total computation remains large. · description · [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r398|r398]] [[#Evidence r430|r430]] ^a-1f06bc73d5d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/generalized-policy-iteration|Generalized policy iteration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · description · scope = Evaluation moves V toward vπ and improvement moves π toward greedy(V). Updating one can invalidate the other, but their joint fixed point is optimal. · [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r422|r422]] [[#Evidence r429|r429]] ^a-7c1841d23683
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **has value** In tabular finite settings the cited worst-case discussion is polynomial in states/actions, whereas direct enumeration has kⁿ policies. Large state representations still suffer the curse of dimensionality. Classical sweeps use full expectation backups and can improve rapidly with good initialization. · description · [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r433|r433]] ^a-ae79dd1df6b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **has value** Bellman named dynamic programming; Bellman and Howard are credited for improvement and iteration. Bertsekas developed asynchronous/distributed versions; de Farias is cited for foundational linear programming work. · reported · scope = Further cites Minsky on Samuel's backup, modified policy iteration, fine-grained distributed implementations, and Bellman's curse of dimensionality. · [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] ^a-f190b93f6c8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Evaluate qπ at the two specified states under the random policy. · description · exercise = 4.1 · [[#Evidence r93|r93]] ^a-c9d3155c8185
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Add state 15 with a self-loop and neighboring transitions, then change state 13. · description · exercise = 4.2 · [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] ^a-321dd67d7e3b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Give action-value analogues of the three evaluation equations. · description · exercise = 4.3 · [[#Evidence r97|r97]] ^a-6d65a5689909
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Fix finite termination if greedy tie selection changes policy spuriously. · description · exercise = 4.4 · [[#Evidence r308|r308]] [[#Evidence r309|r309]] ^a-1231d47e18c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Write policy iteration for q*. · description · exercise = 4.5 · [[#Evidence r310|r310]] [[#Evidence r311|r311]] ^a-cd5b9554fd70
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Adapt policy iteration to the ε-soft policy class. · description · exercise = 4.6 · [[#Evidence r312|r312]] ^a-93b4a39d7bba
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Re-solve car rental with one free shuttle and an overnight parking penalty. · description · exercise = 4.7 · [[#Evidence r313|r313]] [[#Evidence r314|r314]] ^a-7bfd8ad29932
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Explain the different optimal stakes at capital 50 and 51. · description · exercise = 4.8 · [[#Evidence r380|r380]] [[#Evidence r381|r381]] ^a-faf75c52ce9c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Implement value iteration for p heads=.25 and .55 and examine threshold stability. · description · exercise = 4.9 · [[#Evidence r382|r382]] [[#Evidence r383|r383]] ^a-b74afe8be955
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-dp-exercises|Dynamic programming exercises]] **has value** Give action-value value iteration. · description · exercise = 4.10 · [[#Evidence r384|r384]] [[#Evidence r385|r385]] ^a-d58790dfb368

## Coverage

- r01 · Raw 5–7 · PDF page 95 · book page 73 · b01 · [[#Evidence r01|evidence]] for [[#^a-97090e3bfdd5|a-97090e3bfdd5]]
- r02 · Raw 11–13 · PDF page 95 · book page 73 · b02 · navigation · Chapter, subsection, or bibliography heading.
- r03 · Raw 17–26 · PDF page 95 · book page 73 · b03 · [[#Evidence r03|evidence]] for [[#^a-97090e3bfdd5|a-97090e3bfdd5]] [[#^a-d7579b01a73b|a-d7579b01a73b]] [[#^a-eb8ce7e5e961|a-eb8ce7e5e961]] [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r04 · Raw 30–40 · PDF page 95 · book page 73 · b04 · [[#Evidence r04|evidence]] for [[#^a-d7579b01a73b|a-d7579b01a73b]] [[#^a-eb8ce7e5e961|a-eb8ce7e5e961]] [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r05 · Raw 44–50 · PDF page 95 · book page 73 · b05 · [[#Evidence r05|evidence]] for [[#^a-d7579b01a73b|a-d7579b01a73b]] [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r06 · Raw 54–56 · PDF page 95 · book page 73 · b06 · [[#Evidence r06|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r07 · Raw 60–63 · PDF page 95 · book page 73 · b07 · [[#Evidence r07|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r08 · Raw 67–69 · PDF page 95 · book page 73 · b08 · [[#Evidence r08|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r09 · Raw 73–76 · PDF page 95 · book page 73 · b09 · [[#Evidence r09|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r10 · Raw 80–82 · PDF page 95 · book page 73 · b10 · [[#Evidence r10|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r11 · Raw 86–88 · PDF page 95 · book page 73 · b11 · [[#Evidence r11|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r12 · Raw 92–94 · PDF page 95 · book page 73 · b12 · [[#Evidence r12|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r13 · Raw 98–100 · PDF page 95 · book page 73 · b13 · [[#Evidence r13|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r14 · Raw 104–106 · PDF page 95 · book page 73 · b14 · [[#Evidence r14|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r15 · Raw 110–112 · PDF page 95 · book page 73 · b15 · [[#Evidence r15|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r16 · Raw 116–118 · PDF page 95 · book page 73 · b16 · [[#Evidence r16|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r17 · Raw 122–124 · PDF page 95 · book page 73 · b17 · [[#Evidence r17|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r18 · Raw 128–130 · PDF page 95 · book page 73 · b18 · [[#Evidence r18|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r19 · Raw 134–136 · PDF page 95 · book page 73 · b19 · [[#Evidence r19|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r20 · Raw 140–142 · PDF page 95 · book page 73 · b20 · [[#Evidence r20|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r21 · Raw 146–148 · PDF page 95 · book page 73 · b21 · [[#Evidence r21|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r22 · Raw 152–154 · PDF page 95 · book page 73 · b22 · [[#Evidence r22|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r23 · Raw 158–160 · PDF page 95 · book page 73 · b23 · [[#Evidence r23|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r24 · Raw 164–167 · PDF page 95 · book page 73 · b24 · [[#Evidence r24|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r25 · Raw 171–174 · PDF page 95 · book page 73 · b25 · [[#Evidence r25|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r26 · Raw 178–180 · PDF page 95 · book page 73 · b26 · [[#Evidence r26|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r27 · Raw 184–186 · PDF page 95 · book page 73 · b27 · [[#Evidence r27|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r28 · Raw 190–192 · PDF page 95 · book page 73 · b28 · [[#Evidence r28|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r29 · Raw 196–198 · PDF page 95 · book page 73 · b29 · [[#Evidence r29|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r30 · Raw 202–204 · PDF page 95 · book page 73 · b30 · [[#Evidence r30|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r31 · Raw 208–210 · PDF page 95 · book page 73 · b31 · [[#Evidence r31|evidence]] for [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r32 · Raw 214–217 · PDF page 96 · book page 74 · b01 · navigation · Running heading or folio retained at its original page.
- r33 · Raw 221–225 · PDF page 96 · book page 74 · b02 · [[#Evidence r33|evidence]] for [[#^a-d7579b01a73b|a-d7579b01a73b]] [[#^a-1b0bb603431d|a-1b0bb603431d]] [[#^a-d45e7bae08e9|a-d45e7bae08e9]]
- r34 · Raw 229–232 · PDF page 96 · book page 74 · b03 · [[#Evidence r34|evidence]] for [[#^a-49f07e9f4ce4|a-49f07e9f4ce4]]
- r35 · Raw 236–240 · PDF page 96 · book page 74 · b04 · [[#Evidence r35|evidence]] for [[#^a-49f07e9f4ce4|a-49f07e9f4ce4]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r36 · Raw 244–246 · PDF page 96 · book page 74 · b05 · [[#Evidence r36|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r37 · Raw 250–253 · PDF page 96 · book page 74 · b06 · [[#Evidence r37|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r38 · Raw 257–260 · PDF page 96 · book page 74 · b07 · [[#Evidence r38|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r39 · Raw 264–266 · PDF page 96 · book page 74 · b08 · [[#Evidence r39|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r40 · Raw 270–273 · PDF page 96 · book page 74 · b09 · [[#Evidence r40|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r41 · Raw 277–279 · PDF page 96 · book page 74 · b10 · [[#Evidence r41|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r42 · Raw 283–285 · PDF page 96 · book page 74 · b11 · [[#Evidence r42|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r43 · Raw 289–291 · PDF page 96 · book page 74 · b12 · [[#Evidence r43|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r44 · Raw 295–297 · PDF page 96 · book page 74 · b13 · [[#Evidence r44|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r45 · Raw 301–303 · PDF page 96 · book page 74 · b14 · [[#Evidence r45|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r46 · Raw 307–309 · PDF page 96 · book page 74 · b15 · [[#Evidence r46|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r47 · Raw 313–315 · PDF page 96 · book page 74 · b16 · [[#Evidence r47|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r48 · Raw 319–321 · PDF page 96 · book page 74 · b17 · [[#Evidence r48|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r49 · Raw 325–327 · PDF page 96 · book page 74 · b18 · [[#Evidence r49|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r50 · Raw 331–336 · PDF page 96 · book page 74 · b19 · [[#Evidence r50|evidence]] for [[#^a-1b0bb603431d|a-1b0bb603431d]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r51 · Raw 340–349 · PDF page 96 · book page 74 · b20 · [[#Evidence r51|evidence]] for [[#^a-3fced6361749|a-3fced6361749]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r52 · Raw 353–357 · PDF page 96 · book page 74 · b21 · [[#Evidence r52|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r53 · Raw 361–363 · PDF page 96 · book page 74 · b22 · [[#Evidence r53|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r54 · Raw 367–370 · PDF page 96 · book page 74 · b23 · [[#Evidence r54|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r55 · Raw 374–376 · PDF page 96 · book page 74 · b24 · [[#Evidence r55|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r56 · Raw 380–382 · PDF page 96 · book page 74 · b25 · [[#Evidence r56|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r57 · Raw 386–388 · PDF page 96 · book page 74 · b26 · [[#Evidence r57|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r58 · Raw 392–394 · PDF page 96 · book page 74 · b27 · [[#Evidence r58|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r59 · Raw 398–400 · PDF page 96 · book page 74 · b28 · [[#Evidence r59|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r60 · Raw 404–406 · PDF page 96 · book page 74 · b29 · [[#Evidence r60|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r61 · Raw 410–412 · PDF page 96 · book page 74 · b30 · [[#Evidence r61|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r62 · Raw 416–418 · PDF page 96 · book page 74 · b31 · [[#Evidence r62|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r63 · Raw 422–424 · PDF page 96 · book page 74 · b32 · [[#Evidence r63|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r64 · Raw 428–433 · PDF page 96 · book page 74 · b33 · [[#Evidence r64|evidence]] for [[#^a-3fced6361749|a-3fced6361749]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r65 · Raw 437–444 · PDF page 96 · book page 74 · b34 · [[#Evidence r65|evidence]] for [[#^a-3fced6361749|a-3fced6361749]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r66 · Raw 448–448 · PDF page 96 · book page 74 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r67 · Raw 452–455 · PDF page 97 · book page 75 · b01 · navigation · Running heading or folio retained at its original page.
- r68 · Raw 459–468 · PDF page 97 · book page 75 · b02 · [[#Evidence r68|evidence]] for [[#^a-49f07e9f4ce4|a-49f07e9f4ce4]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r69 · Raw 472–486 · PDF page 97 · book page 75 · b03 · [[#Evidence r69|evidence]] for [[#^a-49f07e9f4ce4|a-49f07e9f4ce4]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r70 · Raw 490–496 · PDF page 97 · book page 75 · b04 · [[#Evidence r70|evidence]] for [[#^a-49f07e9f4ce4|a-49f07e9f4ce4]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r71 · Raw 500–502 · PDF page 97 · book page 75 · b05 · [[#Evidence r71|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r72 · Raw 506–510 · PDF page 97 · book page 75 · b06 · [[#Evidence r72|evidence]] for [[#^a-3fced6361749|a-3fced6361749]] [[#^a-43f84737d04e|a-43f84737d04e]]
- r73 · Raw 514–516 · PDF page 97 · book page 75 · b07 · [[#Evidence r73|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r74 · Raw 520–523 · PDF page 97 · book page 75 · b08 · [[#Evidence r74|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r75 · Raw 527–529 · PDF page 97 · book page 75 · b09 · [[#Evidence r75|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r76 · Raw 533–535 · PDF page 97 · book page 75 · b10 · [[#Evidence r76|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r77 · Raw 539–541 · PDF page 97 · book page 75 · b11 · [[#Evidence r77|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r78 · Raw 545–547 · PDF page 97 · book page 75 · b12 · [[#Evidence r78|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r79 · Raw 551–554 · PDF page 97 · book page 75 · b13 · [[#Evidence r79|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r80 · Raw 558–561 · PDF page 97 · book page 75 · b14 · [[#Evidence r80|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r81 · Raw 565–567 · PDF page 97 · book page 75 · b15 · [[#Evidence r81|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r82 · Raw 571–571 · PDF page 97 · book page 75 · visual evidence · [[#Evidence r82|evidence]] for [[#^a-43f84737d04e|a-43f84737d04e]]
- r83 · Raw 575–578 · PDF page 98 · book page 76 · b01 · navigation · Running heading or folio retained at its original page.
- r84 · Raw 582–584 · PDF page 98 · book page 76 · b02 · [[#Evidence r84|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r85 · Raw 588–592 · PDF page 98 · book page 76 · b03 · [[#Evidence r85|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r86 · Raw 596–601 · PDF page 98 · book page 76 · b04 · [[#Evidence r86|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r87 · Raw 605–607 · PDF page 98 · book page 76 · b05 · [[#Evidence r87|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r88 · Raw 611–614 · PDF page 98 · book page 76 · b06 · [[#Evidence r88|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r89 · Raw 618–623 · PDF page 98 · book page 76 · b07 · [[#Evidence r89|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r90 · Raw 627–629 · PDF page 98 · book page 76 · b08 · [[#Evidence r90|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r91 · Raw 633–637 · PDF page 98 · book page 76 · b09 · [[#Evidence r91|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r92 · Raw 641–654 · PDF page 98 · book page 76 · b10 · [[#Evidence r92|evidence]] for [[#^a-08d6851edff6|a-08d6851edff6]] [[#^a-235c3fe0cfd3|a-235c3fe0cfd3]] [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r93 · Raw 658–662 · PDF page 98 · book page 76 · b11 · [[#Evidence r93|evidence]] for [[#^a-c9d3155c8185|a-c9d3155c8185]]
- r94 · Raw 666–668 · PDF page 98 · book page 76 · b12 · [[#Evidence r94|evidence]] for [[#^a-321dd67d7e3b|a-321dd67d7e3b]]
- r95 · Raw 672–676 · PDF page 98 · book page 76 · b13 · [[#Evidence r95|evidence]] for [[#^a-321dd67d7e3b|a-321dd67d7e3b]]
- r96 · Raw 680–684 · PDF page 98 · book page 76 · b14 · [[#Evidence r96|evidence]] for [[#^a-321dd67d7e3b|a-321dd67d7e3b]]
- r97 · Raw 688–692 · PDF page 98 · book page 76 · b15 · [[#Evidence r97|evidence]] for [[#^a-6d65a5689909|a-6d65a5689909]]
- r98 · Raw 696–699 · PDF page 98 · book page 76 · b16 · navigation · Chapter, subsection, or bibliography heading.
- r99 · Raw 703–710 · PDF page 98 · book page 76 · b17 · [[#Evidence r99|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r100 · Raw 714–714 · PDF page 98 · book page 76 · visual evidence · [[#Evidence r100|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r101 · Raw 718–721 · PDF page 99 · book page 77 · b01 · navigation · Running heading or folio retained at its original page.
- r102 · Raw 725–727 · PDF page 99 · book page 77 · b02 · [[#Evidence r102|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r103 · Raw 731–735 · PDF page 99 · book page 77 · b03 · [[#Evidence r103|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r104 · Raw 739–742 · PDF page 99 · book page 77 · b04 · [[#Evidence r104|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r105 · Raw 746–750 · PDF page 99 · book page 77 · b05 · [[#Evidence r105|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r106 · Raw 754–756 · PDF page 99 · book page 77 · b06 · [[#Evidence r106|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r107 · Raw 760–762 · PDF page 99 · book page 77 · b07 · [[#Evidence r107|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r108 · Raw 766–768 · PDF page 99 · book page 77 · b08 · [[#Evidence r108|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r109 · Raw 772–774 · PDF page 99 · book page 77 · b09 · [[#Evidence r109|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r110 · Raw 778–780 · PDF page 99 · book page 77 · b10 · [[#Evidence r110|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r111 · Raw 784–787 · PDF page 99 · book page 77 · b11 · [[#Evidence r111|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r112 · Raw 791–793 · PDF page 99 · book page 77 · b12 · [[#Evidence r112|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r113 · Raw 797–799 · PDF page 99 · book page 77 · b13 · [[#Evidence r113|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r114 · Raw 803–805 · PDF page 99 · book page 77 · b14 · [[#Evidence r114|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r115 · Raw 809–811 · PDF page 99 · book page 77 · b15 · [[#Evidence r115|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r116 · Raw 815–817 · PDF page 99 · book page 77 · b16 · [[#Evidence r116|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r117 · Raw 821–823 · PDF page 99 · book page 77 · b17 · [[#Evidence r117|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r118 · Raw 827–829 · PDF page 99 · book page 77 · b18 · [[#Evidence r118|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r119 · Raw 833–835 · PDF page 99 · book page 77 · b19 · [[#Evidence r119|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r120 · Raw 839–841 · PDF page 99 · book page 77 · b20 · [[#Evidence r120|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r121 · Raw 845–847 · PDF page 99 · book page 77 · b21 · [[#Evidence r121|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r122 · Raw 851–853 · PDF page 99 · book page 77 · b22 · [[#Evidence r122|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r123 · Raw 857–859 · PDF page 99 · book page 77 · b23 · [[#Evidence r123|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r124 · Raw 863–865 · PDF page 99 · book page 77 · b24 · [[#Evidence r124|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r125 · Raw 869–871 · PDF page 99 · book page 77 · b25 · [[#Evidence r125|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r126 · Raw 875–877 · PDF page 99 · book page 77 · b26 · [[#Evidence r126|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r127 · Raw 881–883 · PDF page 99 · book page 77 · b27 · [[#Evidence r127|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r128 · Raw 887–889 · PDF page 99 · book page 77 · b28 · [[#Evidence r128|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r129 · Raw 893–895 · PDF page 99 · book page 77 · b29 · [[#Evidence r129|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r130 · Raw 899–901 · PDF page 99 · book page 77 · b30 · [[#Evidence r130|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r131 · Raw 905–907 · PDF page 99 · book page 77 · b31 · [[#Evidence r131|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r132 · Raw 911–913 · PDF page 99 · book page 77 · b32 · [[#Evidence r132|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r133 · Raw 917–919 · PDF page 99 · book page 77 · b33 · [[#Evidence r133|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r134 · Raw 923–925 · PDF page 99 · book page 77 · b34 · [[#Evidence r134|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r135 · Raw 929–931 · PDF page 99 · book page 77 · b35 · [[#Evidence r135|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r136 · Raw 935–937 · PDF page 99 · book page 77 · b36 · [[#Evidence r136|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r137 · Raw 941–943 · PDF page 99 · book page 77 · b37 · [[#Evidence r137|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r138 · Raw 947–949 · PDF page 99 · book page 77 · b38 · [[#Evidence r138|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r139 · Raw 953–955 · PDF page 99 · book page 77 · b39 · [[#Evidence r139|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r140 · Raw 959–962 · PDF page 99 · book page 77 · b40 · [[#Evidence r140|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r141 · Raw 966–968 · PDF page 99 · book page 77 · b41 · [[#Evidence r141|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r142 · Raw 972–974 · PDF page 99 · book page 77 · b42 · [[#Evidence r142|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r143 · Raw 978–980 · PDF page 99 · book page 77 · b43 · [[#Evidence r143|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]]
- r144 · Raw 984–986 · PDF page 99 · book page 77 · b44 · [[#Evidence r144|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r145 · Raw 990–992 · PDF page 99 · book page 77 · b45 · [[#Evidence r145|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r146 · Raw 996–998 · PDF page 99 · book page 77 · b46 · [[#Evidence r146|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r147 · Raw 1002–1004 · PDF page 99 · book page 77 · b47 · [[#Evidence r147|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r148 · Raw 1008–1010 · PDF page 99 · book page 77 · b48 · [[#Evidence r148|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r149 · Raw 1014–1016 · PDF page 99 · book page 77 · b49 · [[#Evidence r149|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r150 · Raw 1020–1022 · PDF page 99 · book page 77 · b50 · [[#Evidence r150|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r151 · Raw 1026–1034 · PDF page 99 · book page 77 · b51 · [[#Evidence r151|evidence]] for [[#^a-08d6851edff6|a-08d6851edff6]] [[#^a-235c3fe0cfd3|a-235c3fe0cfd3]] [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r152 · Raw 1038–1038 · PDF page 99 · book page 77 · visual evidence · [[#Evidence r152|evidence]] for [[#^a-cc4c7d65d31c|a-cc4c7d65d31c]] [[#^a-b070382271fe|a-b070382271fe]]
- r153 · Raw 1042–1045 · PDF page 100 · book page 78 · b01 · navigation · Running heading or folio retained at its original page.
- r154 · Raw 1049–1051 · PDF page 100 · book page 78 · b02 · [[#Evidence r154|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r155 · Raw 1055–1060 · PDF page 100 · book page 78 · b03 · [[#Evidence r155|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r156 · Raw 1064–1066 · PDF page 100 · book page 78 · b04 · [[#Evidence r156|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r157 · Raw 1070–1072 · PDF page 100 · book page 78 · b05 · [[#Evidence r157|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r158 · Raw 1076–1078 · PDF page 100 · book page 78 · b06 · [[#Evidence r158|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r159 · Raw 1082–1084 · PDF page 100 · book page 78 · b07 · [[#Evidence r159|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r160 · Raw 1088–1090 · PDF page 100 · book page 78 · b08 · [[#Evidence r160|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r161 · Raw 1094–1096 · PDF page 100 · book page 78 · b09 · [[#Evidence r161|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r162 · Raw 1100–1102 · PDF page 100 · book page 78 · b10 · [[#Evidence r162|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r163 · Raw 1106–1108 · PDF page 100 · book page 78 · b11 · [[#Evidence r163|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r164 · Raw 1112–1117 · PDF page 100 · book page 78 · b12 · [[#Evidence r164|evidence]] for [[#^a-a4868b262383|a-a4868b262383]] [[#^a-4b5f960d9690|a-4b5f960d9690]] [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r165 · Raw 1121–1124 · PDF page 100 · book page 78 · b13 · [[#Evidence r165|evidence]] for [[#^a-65f57eec758d|a-65f57eec758d]] [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r166 · Raw 1128–1131 · PDF page 100 · book page 78 · b14 · [[#Evidence r166|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r167 · Raw 1135–1138 · PDF page 100 · book page 78 · b15 · [[#Evidence r167|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r168 · Raw 1142–1145 · PDF page 100 · book page 78 · b16 · [[#Evidence r168|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r169 · Raw 1149–1152 · PDF page 100 · book page 78 · b17 · [[#Evidence r169|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r170 · Raw 1156–1162 · PDF page 100 · book page 78 · b18 · [[#Evidence r170|evidence]] for [[#^a-a4868b262383|a-a4868b262383]] [[#^a-4b5f960d9690|a-4b5f960d9690]] [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r171 · Raw 1166–1170 · PDF page 100 · book page 78 · b19 · [[#Evidence r171|evidence]] for [[#^a-a4868b262383|a-a4868b262383]] [[#^a-4b5f960d9690|a-4b5f960d9690]] [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r172 · Raw 1174–1176 · PDF page 100 · book page 78 · b20 · [[#Evidence r172|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r173 · Raw 1180–1183 · PDF page 100 · book page 78 · b21 · [[#Evidence r173|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r174 · Raw 1187–1189 · PDF page 100 · book page 78 · b22 · [[#Evidence r174|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r175 · Raw 1193–1196 · PDF page 100 · book page 78 · b23 · [[#Evidence r175|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r176 · Raw 1200–1202 · PDF page 100 · book page 78 · b24 · [[#Evidence r176|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r177 · Raw 1206–1208 · PDF page 100 · book page 78 · b25 · [[#Evidence r177|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r178 · Raw 1212–1214 · PDF page 100 · book page 78 · b26 · [[#Evidence r178|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r179 · Raw 1218–1220 · PDF page 100 · book page 78 · b27 · [[#Evidence r179|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r180 · Raw 1224–1227 · PDF page 100 · book page 78 · b28 · [[#Evidence r180|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r181 · Raw 1231–1233 · PDF page 100 · book page 78 · b29 · [[#Evidence r181|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r182 · Raw 1237–1239 · PDF page 100 · book page 78 · b30 · [[#Evidence r182|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r183 · Raw 1243–1246 · PDF page 100 · book page 78 · b31 · [[#Evidence r183|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r184 · Raw 1250–1252 · PDF page 100 · book page 78 · b32 · [[#Evidence r184|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r185 · Raw 1256–1258 · PDF page 100 · book page 78 · b33 · [[#Evidence r185|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r186 · Raw 1262–1264 · PDF page 100 · book page 78 · b34 · [[#Evidence r186|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r187 · Raw 1268–1271 · PDF page 100 · book page 78 · b35 · [[#Evidence r187|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r188 · Raw 1275–1278 · PDF page 100 · book page 78 · b36 · [[#Evidence r188|evidence]] for [[#^a-65f57eec758d|a-65f57eec758d]] [[#^a-36a1dff22e24|a-36a1dff22e24]]
- r189 · Raw 1282–1282 · PDF page 100 · book page 78 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r190 · Raw 1286–1289 · PDF page 101 · book page 79 · b01 · navigation · Running heading or folio retained at its original page.
- r191 · Raw 1293–1295 · PDF page 101 · book page 79 · b02 · [[#Evidence r191|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r192 · Raw 1299–1301 · PDF page 101 · book page 79 · b03 · [[#Evidence r192|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r193 · Raw 1305–1309 · PDF page 101 · book page 79 · b04 · [[#Evidence r193|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r194 · Raw 1313–1316 · PDF page 101 · book page 79 · b05 · [[#Evidence r194|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r195 · Raw 1320–1323 · PDF page 101 · book page 79 · b06 · [[#Evidence r195|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r196 · Raw 1327–1331 · PDF page 101 · book page 79 · b07 · [[#Evidence r196|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r197 · Raw 1335–1338 · PDF page 101 · book page 79 · b08 · [[#Evidence r197|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r198 · Raw 1342–1344 · PDF page 101 · book page 79 · b09 · [[#Evidence r198|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r199 · Raw 1348–1350 · PDF page 101 · book page 79 · b10 · [[#Evidence r199|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r200 · Raw 1354–1356 · PDF page 101 · book page 79 · b11 · [[#Evidence r200|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r201 · Raw 1360–1362 · PDF page 101 · book page 79 · b12 · [[#Evidence r201|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r202 · Raw 1366–1368 · PDF page 101 · book page 79 · b13 · [[#Evidence r202|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r203 · Raw 1372–1374 · PDF page 101 · book page 79 · b14 · [[#Evidence r203|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r204 · Raw 1378–1380 · PDF page 101 · book page 79 · b15 · [[#Evidence r204|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r205 · Raw 1384–1386 · PDF page 101 · book page 79 · b16 · [[#Evidence r205|evidence]] for [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r206 · Raw 1390–1393 · PDF page 101 · book page 79 · b17 · [[#Evidence r206|evidence]] for [[#^a-a4868b262383|a-a4868b262383]] [[#^a-17c3750a0a60|a-17c3750a0a60]] [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r207 · Raw 1397–1403 · PDF page 101 · book page 79 · b18 · [[#Evidence r207|evidence]] for [[#^a-a4868b262383|a-a4868b262383]] [[#^a-36a1dff22e24|a-36a1dff22e24]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r208 · Raw 1407–1410 · PDF page 101 · book page 79 · b19 · [[#Evidence r208|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r209 · Raw 1414–1418 · PDF page 101 · book page 79 · b20 · [[#Evidence r209|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r210 · Raw 1422–1425 · PDF page 101 · book page 79 · b21 · [[#Evidence r210|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r211 · Raw 1429–1432 · PDF page 101 · book page 79 · b22 · [[#Evidence r211|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r212 · Raw 1436–1438 · PDF page 101 · book page 79 · b23 · [[#Evidence r212|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r213 · Raw 1442–1444 · PDF page 101 · book page 79 · b24 · [[#Evidence r213|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r214 · Raw 1448–1450 · PDF page 101 · book page 79 · b25 · [[#Evidence r214|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r215 · Raw 1454–1456 · PDF page 101 · book page 79 · b26 · [[#Evidence r215|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r216 · Raw 1460–1462 · PDF page 101 · book page 79 · b27 · [[#Evidence r216|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r217 · Raw 1466–1468 · PDF page 101 · book page 79 · b28 · [[#Evidence r217|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r218 · Raw 1472–1474 · PDF page 101 · book page 79 · b29 · [[#Evidence r218|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r219 · Raw 1478–1480 · PDF page 101 · book page 79 · b30 · [[#Evidence r219|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r220 · Raw 1484–1488 · PDF page 101 · book page 79 · b31 · [[#Evidence r220|evidence]] for [[#^a-65f57eec758d|a-65f57eec758d]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r221 · Raw 1492–1503 · PDF page 101 · book page 79 · b32 · [[#Evidence r221|evidence]] for [[#^a-65f57eec758d|a-65f57eec758d]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r222 · Raw 1507–1516 · PDF page 101 · book page 79 · b33 · [[#Evidence r222|evidence]] for [[#^a-65f57eec758d|a-65f57eec758d]] [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r223 · Raw 1520–1520 · PDF page 101 · book page 79 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r224 · Raw 1524–1527 · PDF page 102 · book page 80 · b01 · navigation · Running heading or folio retained at its original page.
- r225 · Raw 1531–1534 · PDF page 102 · book page 80 · b02 · [[#Evidence r225|evidence]] for [[#^a-2b91d5eb524a|a-2b91d5eb524a]]
- r226 · Raw 1538–1541 · PDF page 102 · book page 80 · b03 · [[#Evidence r226|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r227 · Raw 1545–1549 · PDF page 102 · book page 80 · b04 · [[#Evidence r227|evidence]] for [[#^a-459bf8aee7a3|a-459bf8aee7a3]] [[#^a-dd63420a7ea1|a-dd63420a7ea1]] [[#^a-d7990ddc95fc|a-d7990ddc95fc]] [[#^a-17c3750a0a60|a-17c3750a0a60]] [[#^a-32934084ffc2|a-32934084ffc2]] [[#^a-039a19f2a621|a-039a19f2a621]] [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r228 · Raw 1553–1555 · PDF page 102 · book page 80 · b05 · [[#Evidence r228|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r229 · Raw 1559–1562 · PDF page 102 · book page 80 · b06 · [[#Evidence r229|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r230 · Raw 1566–1569 · PDF page 102 · book page 80 · b07 · [[#Evidence r230|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r231 · Raw 1573–1576 · PDF page 102 · book page 80 · b08 · [[#Evidence r231|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r232 · Raw 1580–1583 · PDF page 102 · book page 80 · b09 · [[#Evidence r232|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r233 · Raw 1587–1590 · PDF page 102 · book page 80 · b10 · [[#Evidence r233|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r234 · Raw 1594–1597 · PDF page 102 · book page 80 · b11 · [[#Evidence r234|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r235 · Raw 1601–1604 · PDF page 102 · book page 80 · b12 · [[#Evidence r235|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r236 · Raw 1608–1610 · PDF page 102 · book page 80 · b13 · [[#Evidence r236|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r237 · Raw 1614–1617 · PDF page 102 · book page 80 · b14 · [[#Evidence r237|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r238 · Raw 1621–1628 · PDF page 102 · book page 80 · b15 · [[#Evidence r238|evidence]] for [[#^a-459bf8aee7a3|a-459bf8aee7a3]] [[#^a-dd63420a7ea1|a-dd63420a7ea1]] [[#^a-25b75258739f|a-25b75258739f]] [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r239 · Raw 1632–1638 · PDF page 102 · book page 80 · b16 · [[#Evidence r239|evidence]] for [[#^a-459bf8aee7a3|a-459bf8aee7a3]] [[#^a-dd63420a7ea1|a-dd63420a7ea1]] [[#^a-d5fa5365745d|a-d5fa5365745d]] [[#^a-d7990ddc95fc|a-d7990ddc95fc]] [[#^a-f2bb0013cb96|a-f2bb0013cb96]] [[#^a-a361646df39f|a-a361646df39f]] [[#^a-209ca0e1fdc5|a-209ca0e1fdc5]] [[#^a-039a19f2a621|a-039a19f2a621]] [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r240 · Raw 1642–1644 · PDF page 102 · book page 80 · b17 · [[#Evidence r240|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r241 · Raw 1648–1651 · PDF page 102 · book page 80 · b18 · [[#Evidence r241|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r242 · Raw 1655–1658 · PDF page 102 · book page 80 · b19 · [[#Evidence r242|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r243 · Raw 1662–1665 · PDF page 102 · book page 80 · b20 · [[#Evidence r243|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r244 · Raw 1669–1671 · PDF page 102 · book page 80 · b21 · [[#Evidence r244|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r245 · Raw 1675–1677 · PDF page 102 · book page 80 · b22 · [[#Evidence r245|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r246 · Raw 1681–1683 · PDF page 102 · book page 80 · b23 · [[#Evidence r246|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r247 · Raw 1687–1689 · PDF page 102 · book page 80 · b24 · [[#Evidence r247|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r248 · Raw 1693–1696 · PDF page 102 · book page 80 · b25 · [[#Evidence r248|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r249 · Raw 1700–1703 · PDF page 102 · book page 80 · b26 · [[#Evidence r249|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r250 · Raw 1707–1711 · PDF page 102 · book page 80 · b27 · [[#Evidence r250|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r251 · Raw 1715–1717 · PDF page 102 · book page 80 · b28 · [[#Evidence r251|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r252 · Raw 1721–1724 · PDF page 102 · book page 80 · b29 · [[#Evidence r252|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r253 · Raw 1728–1730 · PDF page 102 · book page 80 · b30 · [[#Evidence r253|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r254 · Raw 1734–1736 · PDF page 102 · book page 80 · b31 · [[#Evidence r254|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r255 · Raw 1740–1742 · PDF page 102 · book page 80 · b32 · [[#Evidence r255|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r256 · Raw 1746–1748 · PDF page 102 · book page 80 · b33 · [[#Evidence r256|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r257 · Raw 1752–1755 · PDF page 102 · book page 80 · b34 · [[#Evidence r257|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r258 · Raw 1759–1759 · PDF page 102 · book page 80 · visual evidence · [[#Evidence r258|evidence]] for [[#^a-b8cbc5e667d1|a-b8cbc5e667d1]]
- r259 · Raw 1763–1766 · PDF page 103 · book page 81 · b01 · navigation · Running heading or folio retained at its original page.
- r260 · Raw 1770–1781 · PDF page 103 · book page 81 · b02 · [[#Evidence r260|evidence]] for [[#^a-546321a3ae7d|a-546321a3ae7d]] [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r261 · Raw 1785–1796 · PDF page 103 · book page 81 · b03 · [[#Evidence r261|evidence]] for [[#^a-546321a3ae7d|a-546321a3ae7d]] [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r262 · Raw 1800–1804 · PDF page 103 · book page 81 · b04 · [[#Evidence r262|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r263 · Raw 1808–1812 · PDF page 103 · book page 81 · b05 · [[#Evidence r263|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r264 · Raw 1816–1818 · PDF page 103 · book page 81 · b06 · [[#Evidence r264|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r265 · Raw 1822–1824 · PDF page 103 · book page 81 · b07 · [[#Evidence r265|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r266 · Raw 1828–1833 · PDF page 103 · book page 81 · b08 · [[#Evidence r266|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r267 · Raw 1837–1839 · PDF page 103 · book page 81 · b09 · [[#Evidence r267|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r268 · Raw 1843–1845 · PDF page 103 · book page 81 · b10 · [[#Evidence r268|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r269 · Raw 1849–1851 · PDF page 103 · book page 81 · b11 · [[#Evidence r269|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r270 · Raw 1855–1857 · PDF page 103 · book page 81 · b12 · [[#Evidence r270|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r271 · Raw 1861–1863 · PDF page 103 · book page 81 · b13 · [[#Evidence r271|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r272 · Raw 1867–1869 · PDF page 103 · book page 81 · b14 · [[#Evidence r272|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r273 · Raw 1873–1875 · PDF page 103 · book page 81 · b15 · [[#Evidence r273|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r274 · Raw 1879–1881 · PDF page 103 · book page 81 · b16 · [[#Evidence r274|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r275 · Raw 1885–1887 · PDF page 103 · book page 81 · b17 · [[#Evidence r275|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r276 · Raw 1891–1893 · PDF page 103 · book page 81 · b18 · [[#Evidence r276|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r277 · Raw 1897–1899 · PDF page 103 · book page 81 · b19 · [[#Evidence r277|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r278 · Raw 1903–1905 · PDF page 103 · book page 81 · b20 · [[#Evidence r278|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r279 · Raw 1909–1911 · PDF page 103 · book page 81 · b21 · [[#Evidence r279|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r280 · Raw 1915–1918 · PDF page 103 · book page 81 · b22 · [[#Evidence r280|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r281 · Raw 1922–1924 · PDF page 103 · book page 81 · b23 · [[#Evidence r281|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r282 · Raw 1928–1930 · PDF page 103 · book page 81 · b24 · [[#Evidence r282|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r283 · Raw 1934–1936 · PDF page 103 · book page 81 · b25 · [[#Evidence r283|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r284 · Raw 1940–1942 · PDF page 103 · book page 81 · b26 · [[#Evidence r284|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r285 · Raw 1946–1948 · PDF page 103 · book page 81 · b27 · [[#Evidence r285|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r286 · Raw 1952–1954 · PDF page 103 · book page 81 · b28 · [[#Evidence r286|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r287 · Raw 1958–1963 · PDF page 103 · book page 81 · b29 · [[#Evidence r287|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r288 · Raw 1967–1972 · PDF page 103 · book page 81 · b30 · [[#Evidence r288|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r289 · Raw 1976–1978 · PDF page 103 · book page 81 · b31 · [[#Evidence r289|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r290 · Raw 1982–1984 · PDF page 103 · book page 81 · b32 · [[#Evidence r290|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r291 · Raw 1988–1990 · PDF page 103 · book page 81 · b33 · [[#Evidence r291|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r292 · Raw 1994–1996 · PDF page 103 · book page 81 · b34 · [[#Evidence r292|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r293 · Raw 2000–2002 · PDF page 103 · book page 81 · b35 · [[#Evidence r293|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r294 · Raw 2006–2008 · PDF page 103 · book page 81 · b36 · [[#Evidence r294|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r295 · Raw 2012–2014 · PDF page 103 · book page 81 · b37 · [[#Evidence r295|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r296 · Raw 2018–2021 · PDF page 103 · book page 81 · b38 · [[#Evidence r296|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r297 · Raw 2025–2029 · PDF page 103 · book page 81 · b39 · [[#Evidence r297|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r298 · Raw 2033–2037 · PDF page 103 · book page 81 · b40 · [[#Evidence r298|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r299 · Raw 2041–2043 · PDF page 103 · book page 81 · b41 · [[#Evidence r299|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r300 · Raw 2047–2051 · PDF page 103 · book page 81 · b42 · [[#Evidence r300|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r301 · Raw 2055–2058 · PDF page 103 · book page 81 · b43 · [[#Evidence r301|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r302 · Raw 2062–2065 · PDF page 103 · book page 81 · b44 · [[#Evidence r302|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r303 · Raw 2069–2071 · PDF page 103 · book page 81 · b45 · [[#Evidence r303|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r304 · Raw 2075–2081 · PDF page 103 · book page 81 · b46 · [[#Evidence r304|evidence]] for [[#^a-546321a3ae7d|a-546321a3ae7d]] [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r305 · Raw 2085–2085 · PDF page 103 · book page 81 · visual evidence · [[#Evidence r305|evidence]] for [[#^a-5b92c7a0bf97|a-5b92c7a0bf97]]
- r306 · Raw 2089–2092 · PDF page 104 · book page 82 · b01 · navigation · Running heading or folio retained at its original page.
- r307 · Raw 2096–2105 · PDF page 104 · book page 82 · b02 · [[#Evidence r307|evidence]] for [[#^a-546321a3ae7d|a-546321a3ae7d]]
- r308 · Raw 2109–2111 · PDF page 104 · book page 82 · b03 · [[#Evidence r308|evidence]] for [[#^a-25b75258739f|a-25b75258739f]] [[#^a-f2bb0013cb96|a-f2bb0013cb96]] [[#^a-1231d47e18c5|a-1231d47e18c5]]
- r309 · Raw 2115–2120 · PDF page 104 · book page 82 · b04 · [[#Evidence r309|evidence]] for [[#^a-25b75258739f|a-25b75258739f]] [[#^a-f2bb0013cb96|a-f2bb0013cb96]] [[#^a-1231d47e18c5|a-1231d47e18c5]]
- r310 · Raw 2124–2126 · PDF page 104 · book page 82 · b05 · [[#Evidence r310|evidence]] for [[#^a-cd5b9554fd70|a-cd5b9554fd70]]
- r311 · Raw 2130–2135 · PDF page 104 · book page 82 · b06 · [[#Evidence r311|evidence]] for [[#^a-cd5b9554fd70|a-cd5b9554fd70]]
- r312 · Raw 2139–2146 · PDF page 104 · book page 82 · b07 · [[#Evidence r312|evidence]] for [[#^a-93b4a39d7bba|a-93b4a39d7bba]]
- r313 · Raw 2150–2152 · PDF page 104 · book page 82 · b08 · [[#Evidence r313|evidence]] for [[#^a-7bfd8ad29932|a-7bfd8ad29932]]
- r314 · Raw 2156–2168 · PDF page 104 · book page 82 · b09 · [[#Evidence r314|evidence]] for [[#^a-7bfd8ad29932|a-7bfd8ad29932]]
- r315 · Raw 2172–2175 · PDF page 104 · book page 82 · b10 · [[#Evidence r315|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r316 · Raw 2179–2187 · PDF page 104 · book page 82 · b11 · [[#Evidence r316|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r317 · Raw 2191–2194 · PDF page 104 · book page 82 · b12 · [[#Evidence r317|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r318 · Raw 2198–2198 · PDF page 104 · book page 82 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r319 · Raw 2202–2205 · PDF page 105 · book page 83 · b01 · navigation · Running heading or folio retained at its original page.
- r320 · Raw 2209–2213 · PDF page 105 · book page 83 · b02 · [[#Evidence r320|evidence]] for [[#^a-e2779f2c31f2|a-e2779f2c31f2]] [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r321 · Raw 2217–2221 · PDF page 105 · book page 83 · b03 · [[#Evidence r321|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r322 · Raw 2225–2228 · PDF page 105 · book page 83 · b04 · [[#Evidence r322|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r323 · Raw 2232–2235 · PDF page 105 · book page 83 · b05 · [[#Evidence r323|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r324 · Raw 2239–2242 · PDF page 105 · book page 83 · b06 · [[#Evidence r324|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r325 · Raw 2246–2248 · PDF page 105 · book page 83 · b07 · [[#Evidence r325|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r326 · Raw 2252–2254 · PDF page 105 · book page 83 · b08 · [[#Evidence r326|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r327 · Raw 2258–2260 · PDF page 105 · book page 83 · b09 · [[#Evidence r327|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r328 · Raw 2264–2266 · PDF page 105 · book page 83 · b10 · [[#Evidence r328|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r329 · Raw 2270–2272 · PDF page 105 · book page 83 · b11 · [[#Evidence r329|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r330 · Raw 2276–2278 · PDF page 105 · book page 83 · b12 · [[#Evidence r330|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r331 · Raw 2282–2284 · PDF page 105 · book page 83 · b13 · [[#Evidence r331|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r332 · Raw 2288–2291 · PDF page 105 · book page 83 · b14 · [[#Evidence r332|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r333 · Raw 2295–2304 · PDF page 105 · book page 83 · b15 · [[#Evidence r333|evidence]] for [[#^a-e2779f2c31f2|a-e2779f2c31f2]] [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r334 · Raw 2308–2313 · PDF page 105 · book page 83 · b16 · [[#Evidence r334|evidence]] for [[#^a-e2779f2c31f2|a-e2779f2c31f2]] [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r335 · Raw 2317–2319 · PDF page 105 · book page 83 · b17 · [[#Evidence r335|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r336 · Raw 2323–2326 · PDF page 105 · book page 83 · b18 · [[#Evidence r336|evidence]] for [[#^a-e2779f2c31f2|a-e2779f2c31f2]] [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r337 · Raw 2330–2332 · PDF page 105 · book page 83 · b19 · [[#Evidence r337|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r338 · Raw 2336–2346 · PDF page 105 · book page 83 · b20 · [[#Evidence r338|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r339 · Raw 2350–2352 · PDF page 105 · book page 83 · b21 · [[#Evidence r339|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r340 · Raw 2356–2358 · PDF page 105 · book page 83 · b22 · [[#Evidence r340|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r341 · Raw 2362–2364 · PDF page 105 · book page 83 · b23 · [[#Evidence r341|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r342 · Raw 2368–2370 · PDF page 105 · book page 83 · b24 · [[#Evidence r342|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r343 · Raw 2374–2378 · PDF page 105 · book page 83 · b25 · [[#Evidence r343|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r344 · Raw 2382–2384 · PDF page 105 · book page 83 · b26 · [[#Evidence r344|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r345 · Raw 2388–2390 · PDF page 105 · book page 83 · b27 · [[#Evidence r345|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r346 · Raw 2394–2396 · PDF page 105 · book page 83 · b28 · [[#Evidence r346|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r347 · Raw 2400–2402 · PDF page 105 · book page 83 · b29 · [[#Evidence r347|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r348 · Raw 2406–2408 · PDF page 105 · book page 83 · b30 · [[#Evidence r348|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r349 · Raw 2412–2414 · PDF page 105 · book page 83 · b31 · [[#Evidence r349|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r350 · Raw 2418–2420 · PDF page 105 · book page 83 · b32 · [[#Evidence r350|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r351 · Raw 2424–2431 · PDF page 105 · book page 83 · b33 · [[#Evidence r351|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r352 · Raw 2435–2435 · PDF page 105 · book page 83 · visual evidence · [[#Evidence r352|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r353 · Raw 2439–2442 · PDF page 106 · book page 84 · b01 · navigation · Running heading or folio retained at its original page.
- r354 · Raw 2446–2450 · PDF page 106 · book page 84 · b02 · [[#Evidence r354|evidence]] for [[#^a-cbf92af7468b|a-cbf92af7468b]]
- r355 · Raw 2454–2462 · PDF page 106 · book page 84 · b03 · [[#Evidence r355|evidence]] for [[#^a-6b014b846835|a-6b014b846835]] [[#^a-dfaa699243f8|a-dfaa699243f8]] [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r356 · Raw 2466–2468 · PDF page 106 · book page 84 · b04 · [[#Evidence r356|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r357 · Raw 2472–2474 · PDF page 106 · book page 84 · b05 · [[#Evidence r357|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r358 · Raw 2478–2480 · PDF page 106 · book page 84 · b06 · [[#Evidence r358|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r359 · Raw 2484–2486 · PDF page 106 · book page 84 · b07 · [[#Evidence r359|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r360 · Raw 2490–2492 · PDF page 106 · book page 84 · b08 · [[#Evidence r360|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r361 · Raw 2496–2498 · PDF page 106 · book page 84 · b09 · [[#Evidence r361|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r362 · Raw 2502–2505 · PDF page 106 · book page 84 · b10 · [[#Evidence r362|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r363 · Raw 2509–2511 · PDF page 106 · book page 84 · b11 · [[#Evidence r363|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r364 · Raw 2515–2517 · PDF page 106 · book page 84 · b12 · [[#Evidence r364|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r365 · Raw 2521–2523 · PDF page 106 · book page 84 · b13 · [[#Evidence r365|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r366 · Raw 2527–2530 · PDF page 106 · book page 84 · b14 · [[#Evidence r366|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r367 · Raw 2534–2537 · PDF page 106 · book page 84 · b15 · [[#Evidence r367|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r368 · Raw 2541–2546 · PDF page 106 · book page 84 · b16 · [[#Evidence r368|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r369 · Raw 2550–2552 · PDF page 106 · book page 84 · b17 · [[#Evidence r369|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r370 · Raw 2556–2558 · PDF page 106 · book page 84 · b18 · [[#Evidence r370|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r371 · Raw 2562–2564 · PDF page 106 · book page 84 · b19 · [[#Evidence r371|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r372 · Raw 2568–2570 · PDF page 106 · book page 84 · b20 · [[#Evidence r372|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r373 · Raw 2574–2576 · PDF page 106 · book page 84 · b21 · [[#Evidence r373|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r374 · Raw 2580–2584 · PDF page 106 · book page 84 · b22 · [[#Evidence r374|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r375 · Raw 2588–2591 · PDF page 106 · book page 84 · b23 · [[#Evidence r375|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r376 · Raw 2595–2601 · PDF page 106 · book page 84 · b24 · [[#Evidence r376|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r377 · Raw 2605–2607 · PDF page 106 · book page 84 · b25 · [[#Evidence r377|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r378 · Raw 2611–2636 · PDF page 106 · book page 84 · b26 · [[#Evidence r378|evidence]] for [[#^a-6b014b846835|a-6b014b846835]] [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r379 · Raw 2640–2646 · PDF page 106 · book page 84 · b27 · [[#Evidence r379|evidence]] for [[#^a-6b014b846835|a-6b014b846835]] [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r380 · Raw 2650–2652 · PDF page 106 · book page 84 · b28 · [[#Evidence r380|evidence]] for [[#^a-faf75c52ce9c|a-faf75c52ce9c]]
- r381 · Raw 2656–2659 · PDF page 106 · book page 84 · b29 · [[#Evidence r381|evidence]] for [[#^a-faf75c52ce9c|a-faf75c52ce9c]]
- r382 · Raw 2663–2665 · PDF page 106 · book page 84 · b30 · [[#Evidence r382|evidence]] for [[#^a-b74afe8be955|a-b74afe8be955]]
- r383 · Raw 2669–2675 · PDF page 106 · book page 84 · b31 · [[#Evidence r383|evidence]] for [[#^a-b74afe8be955|a-b74afe8be955]]
- r384 · Raw 2679–2681 · PDF page 106 · book page 84 · b32 · [[#Evidence r384|evidence]] for [[#^a-d58790dfb368|a-d58790dfb368]]
- r385 · Raw 2685–2688 · PDF page 106 · book page 84 · b33 · [[#Evidence r385|evidence]] for [[#^a-d58790dfb368|a-d58790dfb368]]
- r386 · Raw 2692–2692 · PDF page 106 · book page 84 · visual evidence · [[#Evidence r386|evidence]] for [[#^a-d65823b5eff9|a-d65823b5eff9]]
- r387 · Raw 2696–2699 · PDF page 107 · book page 85 · b01 · navigation · Running heading or folio retained at its original page.
- r388 · Raw 2703–2706 · PDF page 107 · book page 85 · b02 · [[#Evidence r388|evidence]] for [[#^a-79ebf0c63a10|a-79ebf0c63a10]] [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r389 · Raw 2710–2717 · PDF page 107 · book page 85 · b03 · [[#Evidence r389|evidence]] for [[#^a-79ebf0c63a10|a-79ebf0c63a10]] [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r390 · Raw 2721–2730 · PDF page 107 · book page 85 · b04 · [[#Evidence r390|evidence]] for [[#^a-79ebf0c63a10|a-79ebf0c63a10]] [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r391 · Raw 2734–2744 · PDF page 107 · book page 85 · b05 · [[#Evidence r391|evidence]] for [[#^a-79ebf0c63a10|a-79ebf0c63a10]] [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r392 · Raw 2748–2758 · PDF page 107 · book page 85 · b06 · [[#Evidence r392|evidence]] for [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r393 · Raw 2762–2766 · PDF page 107 · book page 85 · b07 · [[#Evidence r393|evidence]] for [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r394 · Raw 2770–2775 · PDF page 107 · book page 85 · b08 · [[#Evidence r394|evidence]] for [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r395 · Raw 2779–2782 · PDF page 107 · book page 85 · b09 · [[#Evidence r395|evidence]] for [[#^a-faeb121bd669|a-faeb121bd669]] [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r396 · Raw 2786–2786 · PDF page 107 · book page 85 · visual evidence · metadata · Running-header and qualifying footnote rules.
- r397 · Raw 2790–2793 · PDF page 108 · book page 86 · b01 · navigation · Running heading or folio retained at its original page.
- r398 · Raw 2797–2801 · PDF page 108 · book page 86 · b02 · [[#Evidence r398|evidence]] for [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]]
- r399 · Raw 2805–2808 · PDF page 108 · book page 86 · b03 · [[#Evidence r399|evidence]] for [[#^a-35aa8fdc0f48|a-35aa8fdc0f48]] [[#^a-7c1841d23683|a-7c1841d23683]]
- r400 · Raw 2812–2824 · PDF page 108 · book page 86 · b04 · [[#Evidence r400|evidence]] for [[#^a-35aa8fdc0f48|a-35aa8fdc0f48]] [[#^a-d73cfa7ad6e6|a-d73cfa7ad6e6]] [[#^a-7c1841d23683|a-7c1841d23683]]
- r401 · Raw 2828–2830 · PDF page 108 · book page 86 · b05 · [[#Evidence r401|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r402 · Raw 2834–2836 · PDF page 108 · book page 86 · b06 · [[#Evidence r402|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r403 · Raw 2840–2843 · PDF page 108 · book page 86 · b07 · [[#Evidence r403|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r404 · Raw 2847–2849 · PDF page 108 · book page 86 · b08 · [[#Evidence r404|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r405 · Raw 2853–2855 · PDF page 108 · book page 86 · b09 · [[#Evidence r405|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r406 · Raw 2859–2862 · PDF page 108 · book page 86 · b10 · [[#Evidence r406|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r407 · Raw 2866–2884 · PDF page 108 · book page 86 · b11 · [[#Evidence r407|evidence]] for [[#^a-35aa8fdc0f48|a-35aa8fdc0f48]] [[#^a-8957c73348a9|a-8957c73348a9]] [[#^a-d73cfa7ad6e6|a-d73cfa7ad6e6]] [[#^a-7c1841d23683|a-7c1841d23683]]
- r408 · Raw 2888–2896 · PDF page 108 · book page 86 · b12 · [[#Evidence r408|evidence]] for [[#^a-35aa8fdc0f48|a-35aa8fdc0f48]] [[#^a-8957c73348a9|a-8957c73348a9]] [[#^a-7c1841d23683|a-7c1841d23683]]
- r409 · Raw 2900–2903 · PDF page 108 · book page 86 · b13 · [[#Evidence r409|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r410 · Raw 2907–2907 · PDF page 108 · book page 86 · visual evidence · [[#Evidence r410|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r411 · Raw 2911–2914 · PDF page 109 · book page 87 · b01 · navigation · Running heading or folio retained at its original page.
- r412 · Raw 2918–2920 · PDF page 109 · book page 87 · b02 · [[#Evidence r412|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r413 · Raw 2924–2926 · PDF page 109 · book page 87 · b03 · [[#Evidence r413|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r414 · Raw 2930–2932 · PDF page 109 · book page 87 · b04 · [[#Evidence r414|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r415 · Raw 2936–2938 · PDF page 109 · book page 87 · b05 · [[#Evidence r415|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r416 · Raw 2942–2958 · PDF page 109 · book page 87 · b06 · [[#Evidence r416|evidence]] for [[#^a-8957c73348a9|a-8957c73348a9]] [[#^a-7c1841d23683|a-7c1841d23683]]
- r417 · Raw 2962–2965 · PDF page 109 · book page 87 · b07 · [[#Evidence r417|evidence]] for [[#^a-714c9697d99b|a-714c9697d99b]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r418 · Raw 2969–2984 · PDF page 109 · book page 87 · b08 · [[#Evidence r418|evidence]] for [[#^a-714c9697d99b|a-714c9697d99b]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r419 · Raw 2988–2991 · PDF page 109 · book page 87 · b09 · [[#Evidence r419|evidence]] for [[#^a-714c9697d99b|a-714c9697d99b]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r420 · Raw 2995–3000 · PDF page 109 · book page 87 · b10 · [[#Evidence r420|evidence]] for [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r421 · Raw 3004–3010 · PDF page 109 · book page 87 · b11 · [[#Evidence r421|evidence]] for [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r422 · Raw 3014–3014 · PDF page 109 · book page 87 · visual evidence · [[#Evidence r422|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]]
- r423 · Raw 3018–3021 · PDF page 110 · book page 88 · b01 · navigation · Running heading or folio retained at its original page.
- r424 · Raw 3025–3033 · PDF page 110 · book page 88 · b02 · [[#Evidence r424|evidence]] for [[#^a-79ebf0c63a10|a-79ebf0c63a10]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r425 · Raw 3037–3040 · PDF page 110 · book page 88 · b03 · [[#Evidence r425|evidence]] for [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r426 · Raw 3044–3053 · PDF page 110 · book page 88 · b04 · [[#Evidence r426|evidence]] for [[#^a-714c9697d99b|a-714c9697d99b]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r427 · Raw 3057–3060 · PDF page 110 · book page 88 · b05 · [[#Evidence r427|evidence]] for [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r428 · Raw 3064–3072 · PDF page 110 · book page 88 · b06 · [[#Evidence r428|evidence]] for [[#^a-eb8ce7e5e961|a-eb8ce7e5e961]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r429 · Raw 3076–3090 · PDF page 110 · book page 88 · b07 · [[#Evidence r429|evidence]] for [[#^a-7c1841d23683|a-7c1841d23683]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r430 · Raw 3094–3099 · PDF page 110 · book page 88 · b08 · [[#Evidence r430|evidence]] for [[#^a-1f06bc73d5d7|a-1f06bc73d5d7]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r431 · Raw 3103–3103 · PDF page 110 · book page 88 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r432 · Raw 3107–3110 · PDF page 111 · book page 89 · b01 · navigation · Running heading or folio retained at its original page.
- r433 · Raw 3114–3124 · PDF page 111 · book page 89 · b02 · [[#Evidence r433|evidence]] for [[#^a-714c9697d99b|a-714c9697d99b]] [[#^a-ae79dd1df6b4|a-ae79dd1df6b4]]
- r434 · Raw 3128–3130 · PDF page 111 · book page 89 · b03 · navigation · Chapter, subsection, or bibliography heading.
- r435 · Raw 3134–3141 · PDF page 111 · book page 89 · b04 · [[#Evidence r435|evidence]] for [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r436 · Raw 3145–3159 · PDF page 111 · book page 89 · b05 · [[#Evidence r436|evidence]] for [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r437 · Raw 3163–3170 · PDF page 111 · book page 89 · b06 · [[#Evidence r437|evidence]] for [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r438 · Raw 3174–3179 · PDF page 111 · book page 89 · b07 · [[#Evidence r438|evidence]] for [[#^a-14dc5f2d973e|a-14dc5f2d973e]] [[#^a-becaaafd47a3|a-becaaafd47a3]] [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r439 · Raw 3183–3186 · PDF page 111 · book page 89 · b08 · [[#Evidence r439|evidence]] for [[#^a-c65d9659416c|a-c65d9659416c]] [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r440 · Raw 3190–3190 · PDF page 111 · book page 89 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r441 · Raw 3194–3197 · PDF page 112 · book page 90 · b01 · navigation · Running heading or folio retained at its original page.
- r442 · Raw 3201–3212 · PDF page 112 · book page 90 · b02 · [[#Evidence r442|evidence]] for [[#^a-c65d9659416c|a-c65d9659416c]] [[#^a-e75f77a6c58c|a-e75f77a6c58c]]
- r443 · Raw 3216–3226 · PDF page 112 · book page 90 · b03 · [[#Evidence r443|evidence]] for [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r444 · Raw 3230–3233 · PDF page 112 · book page 90 · b04 · [[#Evidence r444|evidence]] for [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r445 · Raw 3237–3242 · PDF page 112 · book page 90 · b05 · [[#Evidence r445|evidence]] for [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r446 · Raw 3246–3249 · PDF page 112 · book page 90 · b06 · [[#Evidence r446|evidence]] for [[#^a-f190b93f6c8c|a-f190b93f6c8c]]
- r447 · Raw 3253–3253 · PDF page 112 · book page 90 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- s01 · Structured 3–3 · Dynamic Programming · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Dynamic Programming · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> Chapter 4
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b03 · lines 17–26 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> The term dynamic programming (DP) refers to a collection of algorithms that can be
> used to compute optimal policies given a perfect model of the environment as a Markov
> decision process (MDP). Classical DP algorithms are of limited utility in reinforcement
> learning both because of their assumption of a perfect model and because of their great
> computational expense, but they are still important theoretically. DP provides an essential
> foundation for the understanding of the methods presented in the rest of this book. In
> fact, all of these methods can be viewed as attempts to achieve much the same e↵ect as
> DP, only with less computation and without assuming a perfect model of the environment.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b04 · lines 30–40 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> Starting with this chapter, we usually assume that the environment is a ﬁnite MDP.
> That is, we assume that its state, action, and reward sets, S, A, and R, are ﬁnite, and
> that its dynamics are given by a set of probabilities p(s0, r|s, a), for all s 2 S, a 2 A(s),
> r 2 R, and s0 2 S+ (S+ is S plus a terminal state if the problem is episodic). Although
> DP ideas can be applied to problems with continuous state and action spaces, exact
> solutions are possible only in special cases. A common way of obtaining approximate
> solutions for tasks with continuous states and actions is to quantize the state and action
> spaces and then apply ﬁnite-state DP methods. The methods we explore in Part II are
> applicable to continuous problems and are a signiﬁcant extension of that approach.
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b05 · lines 44–50 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> The key idea of DP, and of reinforcement learning generally, is the use of value functions
> to organize and structure the search for good policies. In this chapter we show how DP
> can be used to compute the value functions deﬁned in Chapter 3. As discussed there, we
> can easily obtain optimal policies once we have found the optimal value functions, v⇤or
> q⇤, which satisfy the Bellman optimality equations:
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b06 · lines 54–56 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> v⇤(s) = max
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b07 · lines 60–63 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> a
> E[Rt+1 + γv⇤(St+1) | St =s, At =a]
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b08 · lines 67–69 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> = max
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b09 · lines 73–76 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> ,
> (4.1)
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b10 · lines 80–82 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> a
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b11 · lines 86–88 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> r + γv⇤(s0)
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b12 · lines 92–94 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b13 · lines 98–100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> s0,r
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b14 · lines 104–106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> h
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b15 · lines 110–112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> i
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b16 · lines 116–118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> X
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b17 · lines 122–124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> or
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b18 · lines 128–130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> Rt+1 + γ max
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b19 · lines 134–136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> q⇤(s, a) = E
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b20 · lines 140–142 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> a0 q⇤(St+1, a0)
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b21 · lines 146–148 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> h
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b22 · lines 152–154 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> =
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b23 · lines 158–160 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> r + γ max
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b24 · lines 164–167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> ,
> (4.2)
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b25 · lines 171–174 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> 444 St =s, At =a
> i
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b26 · lines 178–180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> a0 q⇤(s0, a0)
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b27 · lines 184–186 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b28 · lines 190–192 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> s0,r
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b29 · lines 196–198 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> h
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b30 · lines 202–204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> i
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 95 · book page 73 · b31 · lines 208–210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=95|PDF page 95]]

> ````text
> X
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b02 · lines 221–225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> for all s 2 S, a 2 A(s), and s0 2 S+. As we shall see, DP algorithms are obtained by
> turning Bellman equations such as these into assignments, that is, into update rules for
> improving approximations of the desired value functions.
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b03 · lines 229–232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> 4.1
> Policy Evaluation (Prediction)
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b04 · lines 236–240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> First we consider how to compute the state-value function v⇡for an arbitrary policy ⇡.
> This is called policy evaluation in the DP literature. We also refer to it as the prediction
> problem. Recall from Chapter 3 that, for all s 2 S,
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b05 · lines 244–246 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> v⇡(s) .= E⇡[Gt | St =s]
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b06 · lines 250–253 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> = E⇡[Rt+1 + γGt+1 | St =s]
> (from (3.9))
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b07 · lines 257–260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> = E⇡[Rt+1 + γv⇡(St+1) | St =s]
> (4.3)
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b08 · lines 264–266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> =
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b09 · lines 270–273 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> ,
> (4.4)
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b10 · lines 277–279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> r + γv⇡(s0)
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b11 · lines 283–285 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> ⇡(a|s)
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b12 · lines 289–291 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b13 · lines 295–297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> a
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b14 · lines 301–303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> s0,r
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b15 · lines 307–309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> h
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b16 · lines 313–315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> i
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b17 · lines 319–321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> X
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b18 · lines 325–327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> X
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b19 · lines 331–336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> where ⇡(a|s) is the probability of taking action a in state s under policy ⇡, and the
> expectations are subscripted by ⇡to indicate that they are conditional on ⇡being followed.
> The existence and uniqueness of v⇡are guaranteed as long as either γ < 1 or eventual
> termination is guaranteed from all states under the policy ⇡.
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b20 · lines 340–349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> If the environment’s dynamics are completely known, then (4.4) is a system of |S|
> simultaneous linear equations in |S| unknowns (the v⇡(s), s 2 S). In principle, its solution
> is a straightforward, if tedious, computation. For our purposes, iterative solution methods
> are most suitable. Consider a sequence of approximate value functions v0, v1, v2, . . .,
> each mapping S+ to R (the real numbers). The initial approximation, v0, is chosen
> arbitrarily (except that the terminal state, if any, must be given value 0), and each
> successive approximation is obtained by using the Bellman equation for v⇡(4.4) as an
> update rule:
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b21 · lines 353–357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> vk+1(s)
> .=
> E⇡[Rt+1 + γvk(St+1) | St =s]
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b22 · lines 361–363 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> =
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b23 · lines 367–370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> ,
> (4.5)
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b24 · lines 374–376 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> r + γvk(s0)
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b25 · lines 380–382 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> ⇡(a|s)
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b26 · lines 386–388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b27 · lines 392–394 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> a
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b28 · lines 398–400 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> s0,r
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b29 · lines 404–406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> h
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b30 · lines 410–412 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> i
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b31 · lines 416–418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> X
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b32 · lines 422–424 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> X
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b33 · lines 428–433 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> for all s 2 S. Clearly, vk = v⇡is a ﬁxed point for this update rule because the Bellman
> equation for v⇡assures us of equality in this case. Indeed, the sequence {vk} can be
> shown in general to converge to v⇡as k ! 1 under the same conditions that guarantee
> the existence of v⇡. This algorithm is called iterative policy evaluation.
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 96 · book page 74 · b34 · lines 437–444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=96|PDF page 96]]

> ````text
> To produce each successive approximation, vk+1 from vk, iterative policy evaluation
> applies the same operation to each state s: it replaces the old value of s with a new value
> obtained from the old values of the successor states of s, and the expected immediate
> rewards, along all the one-step transitions possible under the policy being evaluated. We
> call this kind of operation an expected update. Each iteration of iterative policy evaluation
> updates the value of every state once to produce the new approximate value function
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b02 · lines 459–468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> vk+1. There are several di↵erent kinds of expected updates, depending on whether a
> state (as here) or a state–action pair is being updated, and depending on the precise way
> the estimated values of the successor states are combined. All the updates done in DP
> algorithms are called expected updates because they are based on an expectation over all
> possible next states rather than on a sample next state. The nature of an update can
> be expressed in an equation, as above, or in a backup diagram like those introduced in
> Chapter 3. For example, the backup diagram corresponding to the expected update used
> in iterative policy evaluation is shown on page 59.
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b03 · lines 472–486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> To write a sequential computer program to implement iterative policy evaluation as
> given by (4.5) you would have to use two arrays, one for the old values, vk(s), and one
> for the new values, vk+1(s). With two arrays, the new values can be computed one by
> one from the old values without the old values being changed. Alternatively, you could
> use one array and update the values “in place,” that is, with each new value immediately
> overwriting the old one. Then, depending on the order in which the states are updated,
> sometimes new values are used instead of old ones on the right-hand side of (4.5). This
> in-place algorithm also converges to v⇡; in fact, it usually converges faster than the
> two-array version, as you might expect, because it uses new data as soon as they are
> available. We think of the updates as being done in a sweep through the state space. For
> the in-place algorithm, the order in which states have their values updated during the
> sweep has a signiﬁcant inﬂuence on the rate of convergence. We usually have the in-place
> version in mind when we think of DP algorithms.
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b04 · lines 490–496 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> A complete in-place version of iterative policy evaluation is shown in pseudocode in
> the box below. Note how it handles termination. Formally, iterative policy evaluation
> converges only in the limit, but in practice it must be halted short of this. The pseudocode
> tests the quantity maxs2S |vk+1(s)−vk(s)| after each sweep and stops when it is suﬃciently
> small.
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b05 · lines 500–502 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> Iterative Policy Evaluation, for estimating V ⇡v⇡
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b06 · lines 506–510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> Input ⇡, the policy to be evaluated
> Algorithm parameter: a small threshold ✓> 0 determining accuracy of estimation
> Initialize V (s) arbitrarily, for s 2 S, and V (terminal) to 0
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b07 · lines 514–516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> Loop:
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b08 · lines 520–523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> ∆ 0
> Loop for each s 2 S:
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b09 · lines 527–529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> r + γV (s0)
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b10 · lines 533–535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> s0,r p(s0, r|s, a)
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b11 · lines 539–541 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> ⇥
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b12 · lines 545–547 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> ⇤
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b13 · lines 551–554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> v V (s)
> V (s) P
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b14 · lines 558–561 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> ∆ max(∆, |v −V (s)|)
> until ∆< ✓
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · b15 · lines 565–567 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> ````text
> a ⇡(a|s) P
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 97 · book page 75 · visual evidence · lines 571–571 · [[AI Engineer - Attachments/RLbook2020.pdf#page=97|PDF page 97]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=97|View original page]]

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b02 · lines 582–584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> Example 4.1 Consider the 4⇥4 gridworld shown below.
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b03 · lines 588–592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> 1
> 2
> 3
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b04 · lines 596–601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> 4
> 5
> 6
> 7
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b05 · lines 605–607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> Rt = −1
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b06 · lines 611–614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> r  =  !1
> on all transitions
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b07 · lines 618–623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> 8
> 9
> 10
> 11
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b08 · lines 627–629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> actions
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b09 · lines 633–637 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> 12
> 13
> 14
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b10 · lines 641–654 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> The nonterminal states are S = {1, 2, . . . , 14}. There are four actions possible in each
> state, A = {up, down, right, left}, which deterministically cause the corresponding
> state transitions, except that actions that would take the agent o↵the grid in fact leave
> the state unchanged. Thus, for instance, p(6, −1|5, right) = 1, p(7, −1|7, right) = 1,
> and p(10, r|5, right) = 0 for all r 2 R. This is an undiscounted, episodic task. The
> reward is −1 on all transitions until the terminal state is reached. The terminal state is
> shaded in the ﬁgure (although it is shown in two places, it is formally one state). The
> expected reward function is thus r(s, a, s0) = −1 for all states s, s0 and actions a. Suppose
> the agent follows the equiprobable random policy (all actions equally likely). The left side
> of Figure 4.1 shows the sequence of value functions {vk} computed by iterative policy
> evaluation. The ﬁnal estimate is in fact v⇡, which in this case gives for each state the
> negation of the expected number of steps from that state until termination.
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b11 · lines 658–662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> Exercise 4.1 In Example 4.1, if ⇡is the equiprobable random policy, what is q⇡(11, down)?
> What is q⇡(7, down)?
> ⇤
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b12 · lines 666–668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> Exercise 4.2 In Example 4.1, suppose a new state 15 is added to the gridworld just below
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b13 · lines 672–676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> state 13, and its actions, left, up, right, and down, take the agent to states 12, 13, 14,
> and 15, respectively. Assume that the transitions from the original states are unchanged.
> What, then, is v⇡(15) for the equiprobable random policy? Now suppose the dynamics of
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b14 · lines 680–684 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> state 13 are also changed, such that action down from state 13 takes the agent to the new
> state 15. What is v⇡(15) for the equiprobable random policy in this case?
> ⇤
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b15 · lines 688–692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> Exercise 4.3 What are the equations analogous to (4.3), (4.4), and (4.5), but for action-
> value functions instead of state-value functions?
> ⇤
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · b17 · lines 703–710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> ````text
> Our reason for computing the value function for a policy is to help ﬁnd better policies.
> Suppose we have determined the value function v⇡for an arbitrary deterministic policy
> ⇡. For some state s we would like to know whether or not we should change the policy
> to deterministically choose an action a 6= ⇡(s). We know how good it is to follow the
> current policy from s—that is v⇡(s)—but would it be better or worse to change to the
> new policy? One way to answer this question is to consider selecting a in s and thereafter
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 98 · book page 76 · visual evidence · lines 714–714 · [[AI Engineer - Attachments/RLbook2020.pdf#page=98|PDF page 98]]

> Page inventory records 0 embedded image placements and 11 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=98|View original page]]

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b02 · lines 725–727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> Greedy Policy
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b03 · lines 731–735 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> vk
>       for the
> random policy
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b04 · lines 739–742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> Vk  for the
> Random Policy
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b05 · lines 746–750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> vk
> greedy policy
>     w.r.t. vk
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b06 · lines 754–756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> w.r.t. Vk
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b07 · lines 760–762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b08 · lines 766–768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0 0.0 0.0
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b09 · lines 772–774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0 0.0 0.0 0.0
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b10 · lines 778–780 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> k = 0
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b11 · lines 784–787 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> random 
> policy
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b12 · lines 791–793 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0 0.0 0.0 0.0
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b13 · lines 797–799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b14 · lines 803–805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0 0.0 0.0
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b15 · lines 809–811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -1.0 -1.0 -1.0
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b16 · lines 815–817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b17 · lines 821–823 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -1.0 -1.0 -1.0 -1.0
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b18 · lines 827–829 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> k = 1
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b19 · lines 833–835 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -1.0 -1.0 -1.0 -1.0
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b20 · lines 839–841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -1.0 -1.0 -1.0
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b21 · lines 845–847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b22 · lines 851–853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -1.7 -2.0 -2.0
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b23 · lines 857–859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b24 · lines 863–865 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -1.7 -2.0 -2.0 -2.0
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b25 · lines 869–871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> k = 2
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b26 · lines 875–877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -2.0 -2.0 -2.0 -1.7
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b27 · lines 881–883 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -2.0 -2.0 -1.7
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b28 · lines 887–889 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b29 · lines 893–895 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -2.4 -2.9 -3.0
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b30 · lines 899–901 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b31 · lines 905–907 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -2.4 -2.9 -3.0 -2.9
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b32 · lines 911–913 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> k = 3
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b33 · lines 917–919 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -2.9 -3.0 -2.9 -2.4
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b34 · lines 923–925 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -3.0 -2.9 -2.4
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b35 · lines 929–931 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b36 · lines 935–937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -6.1 -8.4 -9.0
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b37 · lines 941–943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b38 · lines 947–949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -6.1 -7.7 -8.4 -8.4
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b39 · lines 953–955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> k = 10
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b40 · lines 959–962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> optimal 
> policy
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b41 · lines 966–968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -8.4 -8.4 -7.7 -6.1
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b42 · lines 972–974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -9.0 -8.4 -6.1
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b43 · lines 978–980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b44 · lines 984–986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -14. -20. -22.
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b45 · lines 990–992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b46 · lines 996–998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -14. -18. -20. -20.
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b47 · lines 1002–1004 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> k = !
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b48 · lines 1008–1010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -20. -20. -18. -14.
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b49 · lines 1014–1016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> -22. -20. -14.
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b50 · lines 1020–1022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
>  0.0
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · b51 · lines 1026–1034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> ````text
> Figure 4.1: Convergence of iterative policy evaluation on a small gridworld. The left column is
> the sequence of approximations of the state-value function for the random policy (all actions
> equally likely). The right column is the sequence of greedy policies corresponding to the value
> function estimates (arrows are shown for all actions achieving the maximum, and the numbers
> shown are rounded to two signiﬁcant digits). The last policy is guaranteed only to be an
> improvement over the random policy, but in this case it, and all policies after the third iteration,
> are optimal.
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 99 · book page 77 · visual evidence · lines 1038–1038 · [[AI Engineer - Attachments/RLbook2020.pdf#page=99|PDF page 99]]

> Page inventory records 0 embedded image placements and 39 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=99|View original page]]

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b02 · lines 1049–1051 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> following the existing policy, ⇡. The value of this way of behaving is
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b03 · lines 1055–1060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> q⇡(s, a)
> .=
> E[Rt+1 + γv⇡(St+1) | St =s, At =a]
> (4.6)
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b04 · lines 1064–1066 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> =
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b05 · lines 1070–1072 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> .
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b06 · lines 1076–1078 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> r + γv⇡(s0)
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b07 · lines 1082–1084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b08 · lines 1088–1090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> s0,r
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b09 · lines 1094–1096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> h
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b10 · lines 1100–1102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> i
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b11 · lines 1106–1108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> X
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b12 · lines 1112–1117 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> The key criterion is whether this is greater than or less than v⇡(s). If it is greater—that
> is, if it is better to select a once in s and thereafter follow ⇡than it would be to follow
> ⇡all the time—then one would expect it to be better still to select a every time s is
> encountered, and that the new policy would in fact be a better one overall.
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b13 · lines 1121–1124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> That this is true is a special case of a general result called the policy improvement
> theorem. Let ⇡and ⇡0 be any pair of deterministic policies such that, for all s 2 S,
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b14 · lines 1128–1131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> q⇡(s, ⇡0(s)) ≥v⇡(s).
> (4.7)
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b15 · lines 1135–1138 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> Then the policy ⇡0 must be as good as, or better than, ⇡. That is, it must obtain greater
> or equal expected return from all states s 2 S:
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b16 · lines 1142–1145 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> v⇡0(s) ≥v⇡(s).
> (4.8)
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b17 · lines 1149–1152 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> Moreover, if there is strict inequality of (4.7) at any state, then there must be strict
> inequality of (4.8) at that state.
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b18 · lines 1156–1162 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> The policy improvement theorem applies to the two policies that we considered at the
> beginning of this section: an original deterministic policy, ⇡, and a changed policy, ⇡0,
> that is identical to ⇡except that ⇡0(s) = a 6= ⇡(s). For states other than s, (4.7) holds
> because the two sides are equal. Thus, if q⇡(s, a) > v⇡(s), then the changed policy is
> indeed better than ⇡.
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b19 · lines 1166–1170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> The idea behind the proof of the policy improvement theorem is easy to understand.
> Starting from (4.7), we keep expanding the q⇡side with (4.6) and reapplying (4.7) until
> we get v⇡0(s):
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b20 · lines 1174–1176 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> v⇡(s) q⇡(s, ⇡0(s))
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b21 · lines 1180–1183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> = E[Rt+1 + γv⇡(St+1) | St =s, At =⇡0(s)]
> (by (4.6))
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b22 · lines 1187–1189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> = E⇡0[Rt+1 + γv⇡(St+1) | St =s]
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b23 · lines 1193–1196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> E⇡0[Rt+1 + γq⇡(St+1, ⇡0(St+1)) | St =s]
> (by (4.7))
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b24 · lines 1200–1202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> = E⇡0[Rt+1 + γE[Rt+2 + γv⇡(St+2)|St+1, At+1 =⇡0(St+1)] | St =s]
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b25 · lines 1206–1208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> Rt+1 + γRt+2 + γ2v⇡(St+2)
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b26 · lines 1212–1214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> Rt+1 + γRt+2 + γ2Rt+3 + γ3v⇡(St+3)
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b27 · lines 1218–1220 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> = E⇡0⇥
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b28 · lines 1224–1227 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> 44 St =s
> ⇤
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b29 · lines 1231–1233 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> E⇡0⇥
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b30 · lines 1237–1239 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> ...
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b31 · lines 1243–1246 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> 44 St =s
> ⇤
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b32 · lines 1250–1252 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> Rt+1 + γRt+2 + γ2Rt+3 + γ3Rt+4 + · · ·
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b33 · lines 1256–1258 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> = v⇡0(s).
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b34 · lines 1262–1264 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> E⇡0⇥
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b35 · lines 1268–1271 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> 44 St =s
> ⇤
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 100 · book page 78 · b36 · lines 1275–1278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=100|PDF page 100]]

> ````text
> So far we have seen how, given a policy and its value function, we can easily evaluate
> a change in the policy at a single state. It is a natural extension to consider changes at
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b02 · lines 1293–1295 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> all states, selecting at each state the action that appears best according to q⇡(s, a). In
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b03 · lines 1299–1301 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> other words, to consider the new greedy policy, ⇡0, given by
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b04 · lines 1305–1309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> ⇡0(s)
> .=
> argmax
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b05 · lines 1313–1316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> a
> q⇡(s, a)
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b06 · lines 1320–1323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> =
> argmax
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b07 · lines 1327–1331 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> a
> E[Rt+1 + γv⇡(St+1) | St =s, At =a]
> (4.9)
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b08 · lines 1335–1338 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> =
> argmax
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b09 · lines 1342–1344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> ,
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b10 · lines 1348–1350 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> r + γv⇡(s0)
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b11 · lines 1354–1356 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b12 · lines 1360–1362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> a
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b13 · lines 1366–1368 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> s0,r
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b14 · lines 1372–1374 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> h
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b15 · lines 1378–1380 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> i
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b16 · lines 1384–1386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> X
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b17 · lines 1390–1393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> where argmaxa denotes the value of a at which the expression that follows is maximized
> (with ties broken arbitrarily). The greedy policy takes the action that looks best in the
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b18 · lines 1397–1403 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> short term—after one step of lookahead—according to v⇡. By construction, the greedy
> policy meets the conditions of the policy improvement theorem (4.7), so we know that it
> is as good as, or better than, the original policy. The process of making a new policy that
> improves on an original policy, by making it greedy with respect to the value function of
> the original policy, is called policy improvement.
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b19 · lines 1407–1410 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> Suppose the new greedy policy, ⇡0, is as good as, but not better than, the old policy ⇡.
> Then v⇡= v⇡0, and from (4.9) it follows that for all s 2 S:
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b20 · lines 1414–1418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> v⇡0(s)
> =
> max
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b21 · lines 1422–1425 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> a
> E[Rt+1 + γv⇡0(St+1) | St =s, At =a]
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b22 · lines 1429–1432 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> =
> max
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b23 · lines 1436–1438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> .
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b24 · lines 1442–1444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> r + γv⇡0(s0)
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b25 · lines 1448–1450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> a
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b26 · lines 1454–1456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b27 · lines 1460–1462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> s0,r
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b28 · lines 1466–1468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> h
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b29 · lines 1472–1474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> i
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b30 · lines 1478–1480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> X
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b31 · lines 1484–1488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> But this is the same as the Bellman optimality equation (4.1), and therefore, v⇡0 must be
> v⇤, and both ⇡and ⇡0 must be optimal policies. Policy improvement thus must give us a
> strictly better policy except when the original policy is already optimal.
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b32 · lines 1492–1503 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> So far in this section we have considered the special case of deterministic policies.
> In the general case, a stochastic policy ⇡speciﬁes probabilities, ⇡(a|s), for taking each
> action, a, in each state, s. We will not go through the details, but in fact all the ideas of
> this section extend easily to stochastic policies. In particular, the policy improvement
> theorem carries through as stated for the stochastic case. In addition, if there are ties in
> policy improvement steps such as (4.9)—that is, if there are several actions at which the
> maximum is achieved—then in the stochastic case we need not select a single action from
> among them. Instead, each maximizing action can be given a portion of the probability
> of being selected in the new greedy policy. Any apportioning scheme is allowed as long
> as all submaximal actions are given zero probability.
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 101 · book page 79 · b33 · lines 1507–1516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=101|PDF page 101]]

> ````text
> The last row of Figure 4.1 shows an example of policy improvement for stochastic
> policies. Here the original policy, ⇡, is the equiprobable random policy, and the new
> policy, ⇡0, is greedy with respect to v⇡. The value function v⇡is shown in the bottom-left
> diagram and the set of possible ⇡0 is shown in the bottom-right diagram. The states
> with multiple arrows in the ⇡0 diagram are those in which several actions achieve the
> maximum in (4.9); any apportionment of probability among these actions is permitted.
> For any such policy, its state values v⇡0(s) can be seen by inspection to be either −1, −2,
> or −3, for all states s 2 S, whereas v⇡(s) is at most −14. Thus, v⇡0(s) ≥v⇡(s), for all
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b02 · lines 1531–1534 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> s 2 S, illustrating policy improvement. Although in this case the new policy ⇡0 happens
> to be optimal, in general only an improvement is guaranteed.
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b03 · lines 1538–1541 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> 4.3
> Policy Iteration
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b04 · lines 1545–1549 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> Once a policy, ⇡, has been improved using v⇡to yield a better policy, ⇡0, we can then
> compute v⇡0 and improve it again to yield an even better ⇡00. We can thus obtain a
> sequence of monotonically improving policies and value functions:
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b05 · lines 1553–1555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> ⇡0
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b06 · lines 1559–1562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> E
> −! v⇡0
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b07 · lines 1566–1569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> I
> −! ⇡1
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b08 · lines 1573–1576 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> E
> −! v⇡1
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b09 · lines 1580–1583 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> I
> −! ⇡2
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b10 · lines 1587–1590 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> E
> −! · · ·
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b11 · lines 1594–1597 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> I
> −! ⇡⇤
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b12 · lines 1601–1604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> E
> −! v⇤,
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b13 · lines 1608–1610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> where
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b14 · lines 1614–1617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> E
> −! denotes a policy evaluation and
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b15 · lines 1621–1628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> I
> −! denotes a policy improvement. Each
> policy is guaranteed to be a strict improvement over the previous one (unless it is already
> optimal). Because a ﬁnite MDP has only a ﬁnite number of deterministic policies, this
> process must converge to an optimal policy and the optimal value function in a ﬁnite
> number of iterations.
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b16 · lines 1632–1638 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> This way of ﬁnding an optimal policy is called policy iteration. A complete algorithm is
> given in the box below. Note that each policy evaluation, itself an iterative computation,
> is started with the value function for the previous policy. This typically results in a great
> increase in the speed of convergence of policy evaluation (presumably because the value
> function changes little from one policy to the next).
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b17 · lines 1642–1644 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> Policy Iteration (using iterative policy evaluation) for estimating ⇡⇡⇡⇤
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b18 · lines 1648–1651 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> 1. Initialization
> V (s) 2 R and ⇡(s) 2 A(s) arbitrarily for all s 2 S; V (terminal) .= 0
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b19 · lines 1655–1658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> 2. Policy Evaluation
> Loop:
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b20 · lines 1662–1665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> ∆ 0
> Loop for each s 2 S:
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b21 · lines 1669–1671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> r + γV (s0)
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b22 · lines 1675–1677 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> s0,r p(s0, r|s, ⇡(s))
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b23 · lines 1681–1683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> ⇥
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b24 · lines 1687–1689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> ⇤
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b25 · lines 1693–1696 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> v V (s)
> V (s) P
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b26 · lines 1700–1703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> ∆ max(∆, |v −V (s)|)
> until ∆< ✓(a small positive number determining the accuracy of estimation)
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b27 · lines 1707–1711 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> 3. Policy Improvement
> policy-stable true
> For each s 2 S:
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b28 · lines 1715–1717 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> r + γV (s0)
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b29 · lines 1721–1724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> old-action ⇡(s)
> ⇡(s) argmaxa
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b30 · lines 1728–1730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> s0,r p(s0, r|s, a)
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b31 · lines 1734–1736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> ⇥
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b32 · lines 1740–1742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> ⇤
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b33 · lines 1746–1748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> P
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · b34 · lines 1752–1755 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> ````text
> If old-action 6= ⇡(s), then policy-stable false
> If policy-stable, then stop and return V ⇡v⇤and ⇡⇡⇡⇤; else go to 2
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 102 · book page 80 · visual evidence · lines 1759–1759 · [[AI Engineer - Attachments/RLbook2020.pdf#page=102|PDF page 102]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=102|View original page]]

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b02 · lines 1770–1781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> Example 4.2: Jack’s Car Rental
> Jack manages two locations for a nationwide car
> rental company. Each day, some number of customers arrive at each location to rent cars.
> If Jack has a car available, he rents it out and is credited $10 by the national company.
> If he is out of cars at that location, then the business is lost. Cars become available for
> renting the day after they are returned. To help ensure that cars are available where
> they are needed, Jack can move them between the two locations overnight, at a cost of
> $2 per car moved. We assume that the number of cars requested and returned at each
> location are Poisson random variables, meaning that the probability that the number is
> n is λn
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b03 · lines 1785–1796 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> n! e−λ, where λ is the expected number. Suppose λ is 3 and 4 for rental requests at
> the ﬁrst and second locations and 3 and 2 for returns. To simplify the problem slightly,
> we assume that there can be no more than 20 cars at each location (any additional cars
> are returned to the nationwide company, and thus disappear from the problem) and a
> maximum of ﬁve cars can be moved from one location to the other in one night. We take
> the discount rate to be γ = 0.9 and formulate this as a continuing ﬁnite MDP, where
> the time steps are days, the state is the number of cars at each location at the end of
> the day, and the actions are the net numbers of cars moved between the two locations
> overnight. Figure 4.2 shows the sequence of policies found by policy iteration starting
> from the policy that never moves any cars.
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b04 · lines 1800–1804 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> 0
> 2
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b05 · lines 1808–1812 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> ⇡0
> ⇡1
> ⇡2
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b06 · lines 1816–1818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 5
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b07 · lines 1822–1824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 5
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b08 · lines 1828–1833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> 2
> 3
> 4
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b09 · lines 1837–1839 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 4 3 2
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b10 · lines 1843–1845 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 0
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b11 · lines 1849–1851 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 0
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b12 · lines 1855–1857 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b13 · lines 1861–1863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 4 3 2
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b14 · lines 1867–1869 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b15 · lines 1873–1875 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 0
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b16 · lines 1879–1881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b17 · lines 1885–1887 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b18 · lines 1891–1893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 2
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b19 · lines 1897–1899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 3
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b20 · lines 1903–1905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 23 4
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b21 · lines 1909–1911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> -4
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b22 · lines 1915–1918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> ⇡3
> ⇡4
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b23 · lines 1922–1924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 3
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b24 · lines 1928–1930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 4
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b25 · lines 1934–1936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 4V
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b26 · lines 1940–1942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> v⇡4
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b27 · lines 1946–1948 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 5
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b28 · lines 1952–1954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 2
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b29 · lines 1958–1963 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> 3
> 4
> 5
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b30 · lines 1967–1972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> 2
> 3
> 4
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b31 · lines 1976–1978 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 612
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b32 · lines 1982–1984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 0
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b33 · lines 1988–1990 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 0
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b34 · lines 1994–1996 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 420
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b35 · lines 2000–2002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> #Cars at first location
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b36 · lines 2006–2008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b37 · lines 2012–2014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 1
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b38 · lines 2018–2021 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 0
> 20
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b39 · lines 2025–2029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 4
> 3
> 2
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b40 · lines 2033–2037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 3
> 4
> 2
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b41 · lines 2041–2043 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 20
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b42 · lines 2047–2051 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 0
> 20
> #Cars at first location
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b43 · lines 2055–2058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> #Cars at second location
> 0
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b44 · lines 2062–2065 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> 20
> 0
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b45 · lines 2069–2071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> #Cars at second location
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · b46 · lines 2075–2081 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> ````text
> Figure 4.2: The sequence of policies found by policy iteration on Jack’s car rental problem,
> and the ﬁnal state-value function. The ﬁrst ﬁve diagrams show, for each number of cars at
> each location at the end of the day, the number of cars to be moved from the ﬁrst location to
> the second (negative numbers indicate transfers from the second location to the ﬁrst). Each
> successive policy is a strict improvement over the previous policy, and the last policy is optimal.
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 103 · book page 81 · visual evidence · lines 2085–2085 · [[AI Engineer - Attachments/RLbook2020.pdf#page=103|PDF page 103]]

> Page inventory records 0 embedded image placements and 46 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=103|View original page]]

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b02 · lines 2096–2105 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> Policy iteration often converges in surprisingly few iterations, as illustrated in the
> example of Jack’s car rental and in the example in Figure 4.1. The bottom-left diagram of
> Figure 4.1 shows the value function for the equiprobable random policy, and the bottom-
> right diagram shows a greedy policy for this value function. The policy improvement
> theorem assures us that these policies are better than the original random policy. In this
> case, however, these policies are not just better, but optimal, proceeding to the terminal
> states in the minimum number of steps. In this example, policy iteration would ﬁnd the
> optimal policy after just one iteration.
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b03 · lines 2109–2111 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> Exercise 4.4 The policy iteration algorithm on page 80 has a subtle bug in that it may
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b04 · lines 2115–2120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> never terminate if the policy continually switches between two or more policies that are
> equally good. This is okay for pedagogy, but not for actual use. Modify the pseudocode
> so that convergence is guaranteed.
> ⇤
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b05 · lines 2124–2126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> Exercise 4.5 How would policy iteration be deﬁned for action values? Give a complete
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b06 · lines 2130–2135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> algorithm for computing q⇤, analogous to that on page 80 for computing v⇤. Please pay
> special attention to this exercise, because the ideas involved will be used throughout the
> rest of the book.
> ⇤
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b07 · lines 2139–2146 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> Exercise 4.6
> Suppose you are restricted to considering only policies that are "-soft,
> meaning that the probability of selecting each action in each state, s, is at least "/|A(s)|.
> Describe qualitatively the changes that would be required in each of the steps 3, 2, and 1,
> in that order, of the policy iteration algorithm for v⇤on page 80.
> ⇤
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b08 · lines 2150–2152 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> Exercise 4.7 (programming) Write a program for policy iteration and re-solve Jack’s car
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b09 · lines 2156–2168 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> rental problem with the following changes. One of Jack’s employees at the ﬁrst location
> rides a bus home each night and lives near the second location. She is happy to shuttle
> one car to the second location for free. Each additional car still costs $2, as do all cars
> moved in the other direction. In addition, Jack has limited parking space at each location.
> If more than 10 cars are kept overnight at a location (after any moving of cars), then an
> additional cost of $4 must be incurred to use a second parking lot (independent of how
> many cars are kept there). These sorts of nonlinearities and arbitrary dynamics often
> occur in real problems and cannot easily be handled by optimization methods other than
> dynamic programming. To check your program, ﬁrst replicate the results given for the
> original problem.
> ⇤
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b10 · lines 2172–2175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> 4.4
> Value Iteration
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b11 · lines 2179–2187 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> One drawback to policy iteration is that each of its iterations involves policy evaluation,
> which may itself be a protracted iterative computation requiring multiple sweeps through
> the state set. If policy evaluation is done iteratively, then convergence exactly to v⇡
> occurs only in the limit. Must we wait for exact convergence, or can we stop short of
> that? The example in Figure 4.1 certainly suggests that it may be possible to truncate
> policy evaluation. In that example, policy evaluation iterations beyond the ﬁrst three
> have no e↵ect on the corresponding greedy policy.
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 104 · book page 82 · b12 · lines 2191–2194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=104|PDF page 104]]

> ````text
> In fact, the policy evaluation step of policy iteration can be truncated in several ways
> without losing the convergence guarantees of policy iteration. One important special
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b02 · lines 2209–2213 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> case is when policy evaluation is stopped after just one sweep (one update of each state).
> This algorithm is called value iteration. It can be written as a particularly simple update
> operation that combines the policy improvement and truncated policy evaluation steps:
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b03 · lines 2217–2221 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> vk+1(s)
> .=
> max
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b04 · lines 2225–2228 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> a
> E[Rt+1 + γvk(St+1) | St =s, At =a]
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b05 · lines 2232–2235 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> =
> max
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b06 · lines 2239–2242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> ,
> (4.10)
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b07 · lines 2246–2248 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> r + γvk(s0)
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b08 · lines 2252–2254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> a
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b09 · lines 2258–2260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b10 · lines 2264–2266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> s0,r
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b11 · lines 2270–2272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> h
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b12 · lines 2276–2278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> i
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b13 · lines 2282–2284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> X
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b14 · lines 2288–2291 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> for all s 2 S. For arbitrary v0, the sequence {vk} can be shown to converge to v⇤under
> the same conditions that guarantee the existence of v⇤.
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b15 · lines 2295–2304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> Another way of understanding value iteration is by reference to the Bellman optimality
> equation (4.1). Note that value iteration is obtained simply by turning the Bellman
> optimality equation into an update rule. Also note how the value iteration update is
> identical to the policy evaluation update (4.5) except that it requires the maximum to be
> taken over all actions. Another way of seeing this close relationship is to compare the
> backup diagrams for these algorithms on page 59 (policy evaluation) and on the left of
> Figure 3.4 (value iteration). These two are the natural backup operations for computing
> v⇡and v⇤.
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b16 · lines 2308–2313 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> Finally, let us consider how value iteration terminates. Like policy evaluation, value
> iteration formally requires an inﬁnite number of iterations to converge exactly to v⇤. In
> practice, we stop once the value function changes by only a small amount in a sweep.
> The box below shows a complete algorithm with this kind of termination condition.
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b17 · lines 2317–2319 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> Value Iteration, for estimating ⇡⇡⇡⇤
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b18 · lines 2323–2326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> Algorithm parameter: a small threshold ✓> 0 determining accuracy of estimation
> Initialize V (s), for all s 2 S+, arbitrarily except that V (terminal) = 0
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b19 · lines 2330–2332 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> r + γV (s0)
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b20 · lines 2336–2346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> Loop:
> |
> ∆ 0
> |
> Loop for each s 2 S:
> |
> v V (s)
> |
> V (s) maxa
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b21 · lines 2350–2352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> s0,r p(s0, r|s, a)
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b22 · lines 2356–2358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> ⇥
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b23 · lines 2362–2364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> ⇤
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b24 · lines 2368–2370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> P
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b25 · lines 2374–2378 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> |
> ∆ max(∆, |v −V (s)|)
> until ∆< ✓
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b26 · lines 2382–2384 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> Output a deterministic policy, ⇡⇡⇡⇤, such that
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b27 · lines 2388–2390 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> r + γV (s0)
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b28 · lines 2394–2396 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> ⇡(s) = argmaxa
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b29 · lines 2400–2402 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> s0,r p(s0, r|s, a)
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b30 · lines 2406–2408 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> ⇥
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b31 · lines 2412–2414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> ⇤
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b32 · lines 2418–2420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> P
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · b33 · lines 2424–2431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> ````text
> Value iteration e↵ectively combines, in each of its sweeps, one sweep of policy evaluation
> and one sweep of policy improvement. Faster convergence is often achieved by interposing
> multiple policy evaluation sweeps between each policy improvement sweep. In general,
> the entire class of truncated policy iteration algorithms can be thought of as sequences
> of sweeps, some of which use policy evaluation updates and some of which use value
> iteration updates. Because the max operation in (4.10) is the only di↵erence between
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 105 · book page 83 · visual evidence · lines 2435–2435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=105|PDF page 105]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=105|View original page]]

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b02 · lines 2446–2450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> these updates, this just means that the max operation is added to some sweeps of policy
> evaluation. All of these algorithms converge to an optimal policy for discounted ﬁnite
> MDPs.
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b03 · lines 2454–2462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Example 4.3: Gambler’s Problem A gambler has the opportunity to make bets on the
> outcomes of a sequence of coin ﬂips. If the coin comes up heads, he wins as many dollars as
> he has staked on that ﬂip; if it is tails, he loses his stake. The game ends when the gambler
> wins by reaching his goal of $100, or loses by running out of money. On each ﬂip, the gam-
> bler must decide what portion of his capital to stake, in integer numbers of dollars. This
> problem can be formulated as an undiscounted, episodic, ﬁnite MDP. The state is the gam-
> bler’s capital, s 2 {1, 2, . . . , 99} and the actions are stakes, a 2 {0, 1, . . . , min(s, 100 −s)}.
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b04 · lines 2466–2468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 1
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b05 · lines 2472–2474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Final value
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b06 · lines 2478–2480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 0.8
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b07 · lines 2484–2486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> function
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b08 · lines 2490–2492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 0.6
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b09 · lines 2496–2498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> sweep 32
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b10 · lines 2502–2505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Value
> estimates
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b11 · lines 2509–2511 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 0.4
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b12 · lines 2515–2517 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> sweep 1
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b13 · lines 2521–2523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 0.2
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b14 · lines 2527–2530 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> sweep 2
> sweep 3
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b15 · lines 2534–2537 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 1
> 0
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b16 · lines 2541–2546 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 25
> 50
> 75
> 99
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b17 · lines 2550–2552 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Capital
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b18 · lines 2556–2558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 50
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b19 · lines 2562–2564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 40
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b20 · lines 2568–2570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 30
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b21 · lines 2574–2576 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 20
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b22 · lines 2580–2584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Final
> policy
> (stake)
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b23 · lines 2588–2591 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 1
> 10
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b24 · lines 2595–2601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> 99
> 75
> 50
> 25
> 1
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b25 · lines 2605–2607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Capital
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b26 · lines 2611–2636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> The reward is zero on all transi-
> tions except those on which the gam-
> bler reaches his goal, when it is +1.
> The state-value function then gives
> the probability of winning from each
> state. A policy is a mapping from
> levels of capital to stakes. The opti-
> mal policy maximizes the probability
> of reaching the goal. Let ph denote
> the probability of the coin coming
> up heads. If ph is known, then the
> entire problem is known and it can
> be solved, for instance, by value iter-
> ation. Figure 4.3 shows the change
> in the value function over successive
> sweeps of value iteration, and the
> ﬁnal policy found, for the case of
> ph = 0.4. This policy is optimal, but
> not unique. In fact, there is a whole
> family of optimal policies, all corre-
> sponding to ties for the argmax ac-
> tion selection with respect to the op-
> timal value function. Can you guess
> what the entire family looks like?
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b27 · lines 2640–2646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Figure 4.3: The solution to the gambler’s problem for
> ph = 0.4. The upper graph shows the value function
> found by successive sweeps of value iteration.
> The
> lower graph shows the ﬁnal policy.
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b28 · lines 2650–2652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Exercise 4.8 Why does the optimal
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b29 · lines 2656–2659 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> policy for the gambler’s problem have such a curious form? In particular, for capital of 50
> it bets it all on one ﬂip, but for capital of 51 it does not. Why is this a good policy? ⇤
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b30 · lines 2663–2665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Exercise 4.9 (programming) Implement value iteration for the gambler’s problem and
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b31 · lines 2669–2675 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> solve it for ph = 0.25 and ph = 0.55. In programming, you may ﬁnd it convenient to
> introduce two dummy states corresponding to termination with capital of 0 and 100,
> giving them values of 0 and 1 respectively. Show your results graphically, as in Figure 4.3.
> Are your results stable as ✓! 0?
> ⇤
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b32 · lines 2679–2681 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> Exercise 4.10 What is the analog of the value iteration update (4.10) for action values,
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · b33 · lines 2685–2688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> ````text
> qk+1(s, a)?
> ⇤
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 106 · book page 84 · visual evidence · lines 2692–2692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=106|PDF page 106]]

> Page inventory records 0 embedded image placements and 28 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=106|View original page]]

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b02 · lines 2703–2706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> 4.5
> Asynchronous Dynamic Programming
> ````

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b03 · lines 2710–2717 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> A major drawback to the DP methods that we have discussed so far is that they involve
> operations over the entire state set of the MDP, that is, they require sweeps of the state
> set. If the state set is very large, then even a single sweep can be prohibitively expensive.
> For example, the game of backgammon has over 1020 states. Even if we could perform
> the value iteration update on a million states per second, it would take over a thousand
> years to complete a single sweep.
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b04 · lines 2721–2730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> Asynchronous DP algorithms are in-place iterative DP algorithms that are not organized
> in terms of systematic sweeps of the state set. These algorithms update the values of
> states in any order whatsoever, using whatever values of other states happen to be
> available. The values of some states may be updated several times before the values of
> others are updated once. To converge correctly, however, an asynchronous algorithm
> must continue to update the values of all the states: it can’t ignore any state after some
> point in the computation. Asynchronous DP algorithms allow great ﬂexibility in selecting
> states to update.
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b05 · lines 2734–2744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> For example, one version of asynchronous value iteration updates the value, in place, of
> only one state, sk, on each step, k, using the value iteration update (4.10). If 0 γ < 1,
> asymptotic convergence to v⇤is guaranteed given only that all states occur in the sequence
> {sk} an inﬁnite number of times (the sequence could even be random).1 Similarly, it is
> possible to intermix policy evaluation and value iteration updates to produce a kind of
> asynchronous truncated policy iteration. Although the details of this and other more
> unusual DP algorithms are beyond the scope of this book, it is clear that a few di↵erent
> updates form building blocks that can be used ﬂexibly in a wide variety of sweepless DP
> algorithms.
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b06 · lines 2748–2758 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> Of course, avoiding sweeps does not necessarily mean that we can get away with less
> computation. It just means that an algorithm does not need to get locked into any
> hopelessly long sweep before it can make progress improving a policy. We can try to
> take advantage of this ﬂexibility by selecting the states to which we apply updates so
> as to improve the algorithm’s rate of progress. We can try to order the updates to let
> value information propagate from state to state in an eﬃcient way. Some states may not
> need their values updated as often as others. We might even try to skip updating some
> states entirely if they are not relevant to optimal behavior. Some ideas for doing this are
> discussed in Chapter 8.
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b07 · lines 2762–2766 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> Asynchronous algorithms also make it easier to intermix computation with real-time
> interaction. To solve a given MDP, we can run an iterative DP algorithm at the same
> time that an agent is actually experiencing the MDP. The agent’s experience can be used
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b08 · lines 2770–2775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> to determine the states to which the DP algorithm applies its updates. At the same time,
> the latest value and policy information from the DP algorithm can guide the agent’s
> decision making. For example, we can apply updates to states as the agent visits them.
> This makes it possible to focus the DP algorithm’s updates onto parts of the state set
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 107 · book page 85 · b09 · lines 2779–2782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=107|PDF page 107]]

> ````text
> 1In the undiscounted episodic case, it is possible that there are some orderings of updates that do not
> result in convergence, but it is relatively easy to avoid these.
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b02 · lines 2797–2801 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> that are most relevant to the agent.
> This kind of focusing is a repeated theme in
> reinforcement learning.
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b03 · lines 2805–2808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> 4.6
> Generalized Policy Iteration
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b04 · lines 2812–2824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> Policy iteration consists of two simultaneous, interacting processes, one making the value
> function consistent with the current policy (policy evaluation), and the other making
> the policy greedy with respect to the current value function (policy improvement). In
> policy iteration, these two processes alternate, each completing before the other begins,
> but this is not really necessary. In value iteration, for example, only a single iteration
> of policy evaluation is performed in between each policy improvement. In asynchronous
> DP methods, the evaluation and improvement processes are interleaved at an even
> ﬁner grain. In some cases a single state is updated in one process before returning
> to the other. As long as both processes continue to update all states, the ultimate
> result is typically the same—convergence to the optimal value function and an optimal
> policy.
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b05 · lines 2828–2830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> evaluation
> ````

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b06 · lines 2834–2836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> V ⇝v⇡
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b07 · lines 2840–2843 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> V
> ⇡
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b08 · lines 2847–2849 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> ⇡⇝greedy(V )
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b09 · lines 2853–2855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> improvement
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b10 · lines 2859–2862 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> v⇤
> ⇡⇤
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b11 · lines 2866–2884 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> We use the term generalized policy iteration (GPI) to refer
> to the general idea of letting policy-evaluation and policy-
> improvement processes interact, independent of the granularity
> and other details of the two processes. Almost all reinforcement
> learning methods are well described as GPI. That is, all have
> identiﬁable policies and value functions, with the policy always
> being improved with respect to the value function and the value
> function always being driven toward the value function for the
> policy, as suggested by the diagram to the right. If both the
> evaluation process and the improvement process stabilize, that
> is, no longer produce changes, then the value function and policy
> must be optimal. The value function stabilizes only when it
> is consistent with the current policy, and the policy stabilizes
> only when it is greedy with respect to the current value function.
> Thus, both processes stabilize only when a policy has been found that is greedy with
> respect to its own evaluation function. This implies that the Bellman optimality equation
> (4.1) holds, and thus that the policy and the value function are optimal.
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b12 · lines 2888–2896 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> The evaluation and improvement processes in GPI can be viewed as both competing
> and cooperating. They compete in the sense that they pull in opposing directions. Making
> the policy greedy with respect to the value function typically makes the value function
> incorrect for the changed policy, and making the value function consistent with the policy
> typically causes that policy no longer to be greedy. In the long run, however, these
> two processes interact to ﬁnd a single joint solution: the optimal value function and an
> optimal policy.
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · b13 · lines 2900–2903 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> ````text
> One might also think of the interaction between the evaluation and improvement
> processes in GPI in terms of two constraints or goals—for example, as two lines in
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 108 · book page 86 · visual evidence · lines 2907–2907 · [[AI Engineer - Attachments/RLbook2020.pdf#page=108|PDF page 108]]

> Page inventory records 0 embedded image placements and 18 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=108|View original page]]

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b02 · lines 2918–2920 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> v = v⇡
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b03 · lines 2924–2926 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> v, ⇡
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b04 · lines 2930–2932 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> v⇤, ⇡⇤
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b05 · lines 2936–2938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> ⇡= greedy(v)
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b06 · lines 2942–2958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> a two-dimensional space as suggested by the dia-
> gram to the right. Although the real geometry is
> much more complicated than this, the diagram sug-
> gests what happens in the real case. Each process
> drives the value function or policy toward one of
> the lines representing a solution to one of the two
> goals. The goals interact because the two lines are
> not orthogonal. Driving directly toward one goal
> causes some movement away from the other goal.
> Inevitably, however, the joint process is brought closer to the overall goal of optimality.
> The arrows in this diagram correspond to the behavior of policy iteration in that each
> takes the system all the way to achieving one of the two goals completely. In GPI
> one could also take smaller, incomplete steps toward each goal. In either case, the two
> processes together achieve the overall goal of optimality even though neither is attempting
> to achieve it directly.
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b07 · lines 2962–2965 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> 4.7
> Eﬃciency of Dynamic Programming
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b08 · lines 2969–2984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> DP may not be practical for very large problems, but compared with other methods
> for solving MDPs, DP methods are actually quite eﬃcient. If we ignore a few technical
> details, then, in the worst case, the time that DP methods take to ﬁnd an optimal policy
> is polynomial in the number of states and actions. If n and k denote the number of states
> and actions, this means that a DP method takes a number of computational operations
> that is less than some polynomial function of n and k. A DP method is guaranteed to
> ﬁnd an optimal policy in polynomial time even though the total number of (deterministic)
> policies is kn. In this sense, DP is exponentially faster than any direct search in policy
> space could be, because direct search would have to exhaustively examine each policy
> to provide the same guarantee. Linear programming methods can also be used to solve
> MDPs, and in some cases their worst-case convergence guarantees are better than those
> of DP methods. But linear programming methods become impractical at a much smaller
> number of states than do DP methods (by a factor of about 100). For the largest problems,
> only DP methods are feasible.
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b09 · lines 2988–2991 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> DP is sometimes thought to be of limited applicability because of the curse of dimen-
> sionality, the fact that the number of states often grows exponentially with the number
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b10 · lines 2995–3000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> of state variables. Large state sets do create diﬃculties, but these are inherent diﬃculties
> of the problem, not of DP as a solution method. In fact, DP is comparatively better
> suited to handling large state spaces than competing methods such as direct search and
> linear programming.
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · b11 · lines 3004–3010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> ````text
> In practice, DP methods can be used with today’s computers to solve MDPs with
> millions of states. Both policy iteration and value iteration are widely used, and it is not
> clear which, if either, is better in general. In practice, these methods usually converge
> much faster than their theoretical worst-case run times, particularly if they are started
> with good initial value functions or policies.
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 109 · book page 87 · visual evidence · lines 3014–3014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=109|PDF page 109]]

> Page inventory records 0 embedded image placements and 45 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=109|View original page]]

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 110 · book page 88 · b02 · lines 3025–3033 · [[AI Engineer - Attachments/RLbook2020.pdf#page=110|PDF page 110]]

> ````text
> On problems with large state spaces, asynchronous DP methods are often preferred. To
> complete even one sweep of a synchronous method requires computation and memory for
> every state. For some problems, even this much memory and computation is impractical,
> yet the problem is still potentially solvable because relatively few states occur along
> optimal solution trajectories. Asynchronous methods and other variations of GPI can be
> applied in such cases and may ﬁnd good or optimal policies much faster than synchronous
> methods can.
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 110 · book page 88 · b03 · lines 3037–3040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=110|PDF page 110]]

> ````text
> 4.8
> Summary
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 110 · book page 88 · b04 · lines 3044–3053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=110|PDF page 110]]

> ````text
> In this chapter we have become familiar with the basic ideas and algorithms of dynamic
> programming as they relate to solving ﬁnite MDPs. Policy evaluation refers to the (typi-
> cally) iterative computation of the value function for a given policy. Policy improvement
> refers to the computation of an improved policy given the value function for that policy.
> Putting these two computations together, we obtain policy iteration and value iteration,
> the two most popular DP methods. Either of these can be used to reliably compute
> optimal policies and value functions for ﬁnite MDPs given complete knowledge of the
> MDP.
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 110 · book page 88 · b05 · lines 3057–3060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=110|PDF page 110]]

> ````text
> Classical DP methods operate in sweeps through the state set, performing an expected
> update operation on each state. Each such operation updates the value of one state
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 110 · book page 88 · b06 · lines 3064–3072 · [[AI Engineer - Attachments/RLbook2020.pdf#page=110|PDF page 110]]

> ````text
> based on the values of all possible successor states and their probabilities of occurring.
> Expected updates are closely related to Bellman equations: they are little more than
> these equations turned into assignment statements. When the updates no longer result in
> any changes in value, convergence has occurred to values that satisfy the corresponding
> Bellman equation. Just as there are four primary value functions (v⇡, v⇤, q⇡, and q⇤),
> there are four corresponding Bellman equations and four corresponding expected updates.
> An intuitive view of the operation of DP updates is given by their backup diagrams.
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 110 · book page 88 · b07 · lines 3076–3090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=110|PDF page 110]]

> ````text
> Insight into DP methods and, in fact, into almost all reinforcement learning methods,
> can be gained by viewing them as generalized policy iteration (GPI). GPI is the general idea
> of two interacting processes revolving around an approximate policy and an approximate
> value function. One process takes the policy as given and performs some form of policy
> evaluation, changing the value function to be more like the true value function for the
> policy. The other process takes the value function as given and performs some form
> of policy improvement, changing the policy to make it better, assuming that the value
> function is its value function. Although each process changes the basis for the other,
> overall they work together to ﬁnd a joint solution: a policy and value function that are
> unchanged by either process and, consequently, are optimal. In some cases, GPI can be
> proved to converge, most notably for the classical DP methods that we have presented in
> this chapter. In other cases convergence has not been proved, but still the idea of GPI
> improves our understanding of the methods.
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 110 · book page 88 · b08 · lines 3094–3099 · [[AI Engineer - Attachments/RLbook2020.pdf#page=110|PDF page 110]]

> ````text
> It is not necessary to perform DP methods in complete sweeps through the state
> set. Asynchronous DP methods are in-place iterative methods that update states in an
> arbitrary order, perhaps stochastically determined and using out-of-date information.
> Many of these methods can be viewed as ﬁne-grained forms of GPI.
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 111 · book page 89 · b02 · lines 3114–3124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=111|PDF page 111]]

> ````text
> Finally, we note one last special property of DP methods. All of them update estimates
> of the values of states based on estimates of the values of successor states. That is, they
> update estimates on the basis of other estimates. We call this general idea bootstrapping.
> Many reinforcement learning methods perform bootstrapping, even those that do not
> require, as DP requires, a complete and accurate model of the environment. In the next
> chapter we explore reinforcement learning methods that do not require a model and do
> not bootstrap. In the chapter after that we explore methods that do not require a model
> but do bootstrap. These key features and properties are separable, yet can be mixed in
> interesting combinations.
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 111 · book page 89 · b04 · lines 3134–3141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=111|PDF page 111]]

> ````text
> The term “dynamic programming” is due to Bellman (1957a), who showed how these
> methods could be applied to a wide range of problems. Extensive treatments of DP can
> be found in many texts, including Bertsekas (2005, 2012), Bertsekas and Tsitsiklis (1996),
> Dreyfus and Law (1977), Ross (1983), White (1969), and Whittle (1982, 1983). Our
> interest in DP is restricted to its use in solving MDPs, but DP also applies to other types
> of problems. Kumar and Kanal (1988) provide a more general look at DP.
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 111 · book page 89 · b05 · lines 3145–3159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=111|PDF page 111]]

> ````text
> To the best of our knowledge, the ﬁrst connection between DP and reinforcement
> learning was made by Minsky (1961) in commenting on Samuel’s checkers player. In
> a footnote, Minsky mentioned that it is possible to apply DP to problems in which
> Samuel’s backing-up process can be handled in closed analytic form. This remark may
> have misled artiﬁcial intelligence researchers into believing that DP was restricted to
> analytically tractable problems and therefore largely irrelevant to artiﬁcial intelligence.
> Andreae (1969) mentioned DP in the context of reinforcement learning. Werbos (1977)
> suggested an approach to approximating DP called “heuristic dynamic programming”
> that emphasizes gradient-descent methods for continuous-state problems (Werbos, 1982,
> 1987, 1988, 1989, 1992). These methods are closely related to the reinforcement learning
> algorithms that we discuss in this book. Watkins (1989) was explicit in connecting
> reinforcement learning to DP, characterizing a class of reinforcement learning methods as
> “incremental dynamic programming.”
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 111 · book page 89 · b06 · lines 3163–3170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=111|PDF page 111]]

> ````text
> 4.1–4
> These sections describe well-established DP algorithms that are covered in any of
> the general DP references cited above. The policy improvement theorem and the
> policy iteration algorithm are due to Bellman (1957a) and Howard (1960). Our
> presentation was inﬂuenced by the local view of policy improvement taken by
> Watkins (1989). Our discussion of value iteration as a form of truncated policy
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 111 · book page 89 · b07 · lines 3174–3179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=111|PDF page 111]]

> ````text
> iteration is based on the approach of Puterman and Shin (1978), who presented a
> class of algorithms called modiﬁed policy iteration, which includes policy iteration
> and value iteration as special cases. An analysis showing how value iteration can
> be made to ﬁnd an optimal policy in ﬁnite time is given by Bertsekas (1987).
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 111 · book page 89 · b08 · lines 3183–3186 · [[AI Engineer - Attachments/RLbook2020.pdf#page=111|PDF page 111]]

> ````text
> Iterative policy evaluation is an example of a classical successive approximation
> algorithm for solving a system of linear equations. The version of the algorithm
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 112 · book page 90 · b02 · lines 3201–3212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=112|PDF page 112]]

> ````text
> that uses two arrays, one holding the old values while the other is updated, is
> often called a Jacobi-style algorithm, after Jacobi’s classical use of this method.
> It is also sometimes called a synchronous algorithm because the e↵ect is as if all
> the values are updated at the same time. The second array is needed to simulate
> this parallel computation sequentially. The in-place version of the algorithm
> is often called a Gauss–Seidel-style algorithm after the classical Gauss–Seidel
> algorithm for solving systems of linear equations. In addition to iterative policy
> evaluation, other DP algorithms can be implemented in these di↵erent versions.
> Bertsekas and Tsitsiklis (1989) provide excellent coverage of these variations and
> their performance di↵erences.
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 112 · book page 90 · b03 · lines 3216–3226 · [[AI Engineer - Attachments/RLbook2020.pdf#page=112|PDF page 112]]

> ````text
> 4.5
> Asynchronous DP algorithms are due to Bertsekas (1982, 1983), who also called
> them distributed DP algorithms.
> The original motivation for asynchronous
> DP was its implementation on a multiprocessor system with communication
> delays between processors and no global synchronizing clock. These algorithms
> are extensively discussed by Bertsekas and Tsitsiklis (1989). Jacobi-style and
> Gauss–Seidel-style DP algorithms are special cases of the asynchronous version.
> Williams and Baird (1990) presented DP algorithms that are asynchronous at a
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 112 · book page 90 · b04 · lines 3230–3233 · [[AI Engineer - Attachments/RLbook2020.pdf#page=112|PDF page 112]]

> ````text
> ﬁner grain than the ones we have discussed: the update operations themselves
> are broken into steps that can be performed asynchronously.
> ````

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 112 · book page 90 · b05 · lines 3237–3242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=112|PDF page 112]]

> ````text
> 4.7
> This section, written with the help of Michael Littman, is based on Littman,
> Dean, and Kaelbling (1995). The phrase “curse of dimensionality” is due to
> Bellman (1957a).
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH04 Dynamic Programming|Source note]] · PDF page 112 · book page 90 · b06 · lines 3246–3249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=112|PDF page 112]]

> ````text
> Foundational work on the linear programming approach to reinforcement learning
> was done by Daniela de Farias (de Farias, 2002; de Farias and Van Roy, 2003).
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch04",
  "raw": "Sutton and Barto — RLbook — CH04 Dynamic Programming.md",
  "title": "Sutton and Barto · Dynamic Programming (PDF 95–112)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 95,
    "last": 112
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-dp-chapter": [
      "Sutton and Barto Chapter 4 on dynamic programming",
      "artifact",
      "Model-based tabular evaluation and policy improvement."
    ],
    "dynamic-programming-rl": [
      "Dynamic programming for finite MDPs",
      "method",
      "Solve predicted values or control using full environment dynamics and expected updates."
    ],
    "rl-policy-evaluation": [
      "Policy evaluation",
      "method",
      "Compute the expected return for a fixed policy by improving the consistency of its value function."
    ],
    "rl-policy-improvement": [
      "Policy improvement",
      "method",
      "Produce a policy that chooses actions greedy with respect to existing values."
    ],
    "rl-policy-improvement-theorem": [
      "Policy improvement theorem",
      "artifact",
      "If a deterministic candidate's one-step action value under the old policy is everywhere at least the old state value, the candidate's value is everywhere at least as high."
    ],
    "rl-policy-iteration": [
      "Policy iteration",
      "process",
      "Alternate evaluation of the current policy and greedy policy improvement until stable."
    ],
    "dp-policy-init": [
      "Initialize a policy and value table",
      "step",
      "Start from valid arbitrary policy and value estimates with terminal values fixed."
    ],
    "dp-policy-evaluate": [
      "Evaluate the fixed policy",
      "step",
      "Iterate expected updates for the current policy."
    ],
    "dp-policy-improve": [
      "Make a greedy policy improvement",
      "step",
      "Compare actions via one-step lookahead values."
    ],
    "dp-policy-check-stable": [
      "Check for a stable policy",
      "step",
      "Repeat if a meaningful policy change remains; otherwise return the solved policy and value table."
    ],
    "rl-value-iteration": [
      "Value iteration",
      "method",
      "Use one-state Bellman optimality updates to combine policy evaluation and improvement."
    ],
    "asynchronous-rl-dp": [
      "Asynchronous dynamic programming",
      "method",
      "Update selected states in place without requiring a complete synchronized sweep."
    ],
    "generalized-policy-iteration": [
      "Generalized policy iteration",
      "process",
      "Let policy evaluation and policy improvement interact, regardless of how finely they are interleaved."
    ],
    "rlbook-jacks-car-rental": [
      "Jack's car rental MDP",
      "artifact",
      "Example of policy iteration choosing overnight moves between two rental locations."
    ],
    "rlbook-gambler-mdp": [
      "Gambler's problem",
      "artifact",
      "Finite capital-state example for value iteration where a target capital yields the final reward."
    ],
    "rlbook-evaluation-gridworld": [
      "Gridworld policy evaluation example",
      "experiment",
      "A 4×4 undiscounted episodic grid demonstrating value estimates for a random policy and its greedy improvements."
    ],
    "rl-jacobi-policy-evaluation": [
      "Jacobi-style policy evaluation",
      "implementation",
      "Computes all the new values using the old values stored in a separate array."
    ],
    "rl-gauss-seidel-policy-evaluation": [
      "Gauss–Seidel-style policy evaluation",
      "implementation",
      "Updates values in place and immediately uses them in later backups."
    ],
    "rl-modified-policy-iteration": [
      "Modified policy iteration",
      "method",
      "A family interpolating evaluation effort between full policy iteration and one-step value iteration."
    ],
    "rlbook-dp-exercises": [
      "Dynamic programming exercises",
      "task",
      "Exercises on policy evaluation, iteration, noisy tie-breaking and gambler models."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-dp-chapter",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "rlbook-dp-chapter",
      "uses",
      "dynamic-programming-rl",
      "definition",
      [
        "r03",
        "r04",
        "r05",
        "r33"
      ]
    ],
    [
      "dynamic-programming-rl",
      "requires",
      "rl-transition-model",
      "definition",
      [
        "r03",
        "r04",
        "r428"
      ],
      {
        "scope": "Exact DP for a known finite MDP."
      }
    ],
    [
      "dynamic-programming-rl",
      "applies",
      "rl-policy-evaluation",
      "definition",
      [
        "r34",
        "r35",
        "r68",
        "r69",
        "r70"
      ]
    ],
    [
      "rl-policy-evaluation",
      "applies",
      "bellman-policy-equation",
      "definition",
      [
        "r33",
        "r50"
      ]
    ],
    [
      "rl-policy-improvement",
      "uses",
      "rl-policy-improvement-theorem",
      "definition",
      [
        "r164",
        "r170",
        "r171",
        "r206",
        "r207"
      ]
    ],
    [
      "rl-policy-improvement-theorem",
      "has_value",
      {
        "value": "If qπ(s, π′(s)) ≥ vπ(s) for all s, then vπ′(s) ≥ vπ(s) for all s.",
        "datatype": "math"
      },
      "definition",
      [
        "r164",
        "r170",
        "r171"
      ],
      {
        "condition": "Deterministic action rules as stated in the theorem."
      }
    ],
    [
      "rl-policy-iteration",
      "applies",
      "rl-policy-evaluation",
      "description",
      [
        "r227",
        "r238",
        "r239"
      ]
    ],
    [
      "rl-policy-iteration",
      "applies",
      "rl-policy-improvement",
      "description",
      [
        "r227",
        "r238",
        "r239"
      ]
    ],
    [
      "rl-policy-iteration",
      "uses",
      "rlbook-jacks-car-rental",
      "illustration",
      [
        "r260",
        "r261",
        "r304",
        "r307"
      ]
    ],
    [
      "rl-policy-iteration",
      "has_constraint",
      "rl-policy-improvement-theorem",
      "description",
      [
        "r238",
        "r308",
        "r309"
      ],
      {
        "implementation": "Avoid switching perpetually among equally good policies."
      }
    ],
    [
      "rl-value-iteration",
      "applies",
      "bellman-optimality-equation",
      "definition",
      [
        "r320",
        "r333",
        "r334",
        "r336"
      ]
    ],
    [
      "rl-value-iteration",
      "uses",
      "rlbook-gambler-mdp",
      "illustration",
      [
        "r355",
        "r378",
        "r379"
      ]
    ],
    [
      "asynchronous-rl-dp",
      "subtype_of",
      "dynamic-programming-rl",
      "description",
      [
        "r388",
        "r389",
        "r390",
        "r391",
        "r424"
      ]
    ],
    [
      "generalized-policy-iteration",
      "uses",
      "rl-policy-evaluation",
      "definition",
      [
        "r399",
        "r400",
        "r407",
        "r408"
      ]
    ],
    [
      "generalized-policy-iteration",
      "uses",
      "rl-policy-improvement",
      "definition",
      [
        "r407",
        "r408",
        "r416"
      ]
    ],
    [
      "rl-policy-iteration",
      "implements",
      "generalized-policy-iteration",
      "description",
      [
        "r400",
        "r407"
      ]
    ],
    [
      "dynamic-programming-rl",
      "addresses",
      "finite-markov-decision-process",
      "description",
      [
        "r417",
        "r418",
        "r419",
        "r426",
        "r433"
      ]
    ],
    [
      "rl-policy-iteration",
      "has_step",
      "dp-policy-init",
      "description",
      [
        "r239"
      ]
    ],
    [
      "rl-policy-iteration",
      "has_step",
      "dp-policy-evaluate",
      "description",
      [
        "r227",
        "r239"
      ]
    ],
    [
      "rl-policy-iteration",
      "has_step",
      "dp-policy-improve",
      "description",
      [
        "r206",
        "r227"
      ]
    ],
    [
      "rl-policy-iteration",
      "has_step",
      "dp-policy-check-stable",
      "description",
      [
        "r239",
        "r308",
        "r309"
      ]
    ],
    [
      "dp-policy-init",
      "precedes",
      "dp-policy-evaluate",
      "description",
      [
        "r239"
      ],
      {
        "workflow": "rl-policy-iteration"
      }
    ],
    [
      "dp-policy-evaluate",
      "precedes",
      "dp-policy-improve",
      "description",
      [
        "r227"
      ],
      {
        "workflow": "rl-policy-iteration"
      }
    ],
    [
      "dp-policy-improve",
      "precedes",
      "dp-policy-check-stable",
      "description",
      [
        "r239"
      ],
      {
        "workflow": "rl-policy-iteration"
      }
    ],
    [
      "dp-policy-check-stable",
      "repeats",
      "dp-policy-evaluate",
      "description",
      [
        "r227",
        "r239"
      ],
      {
        "workflow": "rl-policy-iteration",
        "condition": "The policy changed and requires evaluation."
      }
    ],
    [
      "rl-policy-evaluation",
      "uses",
      "bellman-policy-equation",
      "definition",
      [
        "r51",
        "r64",
        "r65",
        "r72"
      ],
      {
        "view": "Simultaneous linear system when dynamics are known; iterative evaluation repeatedly applies expected one-step updates until a tolerance is met."
      }
    ],
    [
      "rlbook-dp-chapter",
      "contains",
      "rlbook-evaluation-gridworld",
      "illustration",
      [
        "r92",
        "r151"
      ]
    ],
    [
      "rlbook-evaluation-gridworld",
      "uses",
      "rl-policy-evaluation",
      "illustration",
      [
        "r92",
        "r151"
      ],
      {
        "policy": "Equiprobable random",
        "transitions": "Four cardinal moves; a move beyond the boundary stays in place",
        "reward": "−1 per step until terminal",
        "outcome": "The greedy policies in the figure are optimal after the third iteration in this example."
      }
    ],
    [
      "rl-policy-improvement-theorem",
      "has_constraint",
      {
        "value": "Any distribution over tied maximizing actions and zero probability for submaximal actions",
        "datatype": "text"
      },
      "description",
      [
        "r165",
        "r188",
        "r220",
        "r221",
        "r222"
      ]
    ],
    [
      "rlbook-gambler-mdp",
      "instance_of",
      "episodic-rl-task",
      "illustration",
      [
        "r355"
      ],
      {
        "terminal_capital": "0 or 100",
        "actions": "Whole-dollar stakes from 0 to min(s, 100−s)",
        "discounting": "Undiscounted"
      }
    ],
    [
      "asynchronous-rl-dp",
      "has_constraint",
      {
        "value": "In the undiscounted episodic case, some update orders fail to converge.",
        "datatype": "text"
      },
      "description",
      [
        "r395"
      ]
    ],
    [
      "rl-policy-iteration",
      "subtype_of",
      "rl-modified-policy-iteration",
      "definition",
      [
        "r438"
      ]
    ],
    [
      "rl-value-iteration",
      "subtype_of",
      "rl-modified-policy-iteration",
      "definition",
      [
        "r438"
      ]
    ],
    [
      "rl-jacobi-policy-evaluation",
      "implements",
      "rl-policy-evaluation",
      "description",
      [
        "r439",
        "r442"
      ]
    ],
    [
      "rl-gauss-seidel-policy-evaluation",
      "implements",
      "rl-policy-evaluation",
      "description",
      [
        "r442"
      ]
    ],
    [
      "bellman-optimality-equation",
      "has_value",
      {
        "value": "v*(s)=maxₐ Σₛ′,ᵣ p(s′,r∣s,a)[r+γv*(s′)]; q*(s,a)=Σₛ′,ᵣ p(s′,r∣s,a)[r+γ maxₐ′q*(s′,a′)]",
        "datatype": "math"
      },
      "definition",
      [
        "r03",
        "r04",
        "r05",
        "r06",
        "r07",
        "r08",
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
        "r19",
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
        "r33"
      ],
      {
        "equations": "4.1–4.2",
        "scope": "DP uses exact dynamics in tabular finite MDP backups; the Markov formulation is shared with sample-based RL."
      }
    ],
    [
      "rl-policy-evaluation",
      "has_value",
      {
        "value": "vπ(s)=Σₐπ(a∣s)Σₛ′,ᵣp(s′,r∣s,a)[r+γvπ(s′)]; update vₖ₊₁ by replacing successor vπ with vₖ.",
        "datatype": "math"
      },
      "definition",
      [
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
        "r62",
        "r63",
        "r64",
        "r65",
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
        "r79",
        "r80",
        "r81",
        "r82"
      ],
      {
        "equations": "4.3–4.5",
        "scope": "Iterate toward unique fixed point under ordinary discount/termination conditions. In-place pseudocode stops when max absolute sweep change Δ is below θ; terminal value zero."
      }
    ],
    [
      "rlbook-evaluation-gridworld",
      "uses",
      "rl-policy-evaluation",
      "illustration",
      [
        "r84",
        "r85",
        "r86",
        "r87",
        "r88",
        "r89",
        "r90",
        "r91",
        "r92",
        "r100",
        "r102",
        "r103",
        "r104",
        "r105",
        "r106",
        "r107",
        "r108",
        "r109",
        "r110",
        "r111",
        "r112",
        "r113",
        "r114",
        "r115",
        "r116",
        "r117",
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
        "r152"
      ],
      {
        "example": "4.1 and Figure 4.1",
        "scope": "4×4, two drawn terminals, −1 per step and random uniform moves, clipping at edges. The depicted greedy policies become optimal by k=3 although the evaluation target is still the random-policy value."
      }
    ],
    [
      "rlbook-evaluation-gridworld",
      "has_value",
      {
        "value": [
          [
            0,
            -14,
            -20,
            -22
          ],
          [
            -14,
            -18,
            -20,
            -20
          ],
          [
            -20,
            -20,
            -18,
            -14
          ],
          [
            -22,
            -20,
            -14,
            0
          ]
        ],
        "datatype": "matrix"
      },
      "observation",
      [
        "r144",
        "r145",
        "r146",
        "r147",
        "r148",
        "r149",
        "r150",
        "r151",
        "r152"
      ],
      {
        "quantity": "The limiting random-policy values in Figure 4.1"
      }
    ],
    [
      "rl-policy-improvement-theorem",
      "has_value",
      {
        "value": "qπ(s,π′(s))≥vπ(s) ∀s ⇒ vπ′(s)≥vπ(s) ∀s",
        "datatype": "math"
      },
      "definition",
      [
        "r99",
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
        "r172",
        "r173",
        "r174",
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
        "r207"
      ],
      {
        "equations": "4.6–4.9",
        "proof": "Replace the current value with the candidate action backup, follow π′, and repeatedly apply the inequality before taking the expected full return. Strict advantage at an initial state gives strict improvement there."
      }
    ],
    [
      "rl-policy-improvement",
      "has_value",
      {
        "value": "π′(s)∈argmaxₐ Σₛ′,ᵣp(s′,r∣s,a)[r+γvπ(s′)]",
        "datatype": "math"
      },
      "definition",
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
        "r225"
      ],
      {
        "scope": "If values of greedy improvement and old policy agree, they satisfy the optimality equation. In stochastic policies probability can be distributed among maximizing actions."
      }
    ],
    [
      "rl-policy-iteration",
      "has_value",
      {
        "value": "Initialize arbitrary V and policy; alternate converged evaluation and greedy improvement until policy stable; take care with ties so greedification cannot flip equally good actions indefinitely.",
        "datatype": "text"
      },
      "description",
      [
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
        "r258"
      ],
      {}
    ],
    [
      "rlbook-jacks-car-rental",
      "has_value",
      {
        "value": "Two sites with Poisson rental means 3,4 and return means 3,2. Rental earns $10, overnight transfer costs $2; capacity 20 per site, maximum five transfers and γ=.9. Figure 4.2 depicts zero, then four iterations of policy changes and final value surface.",
        "datatype": "text"
      },
      "description",
      [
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
        "r281",
        "r282",
        "r283",
        "r284",
        "r285",
        "r286",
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
        "r305"
      ],
      {
        "figure": "4.2",
        "scope": "Negative movement values mean transfers from the second site to the first."
      }
    ],
    [
      "rl-value-iteration",
      "has_value",
      {
        "value": "vₖ₊₁(s)=maxₐ Σₛ′,ᵣp(s′,r∣s,a)[r+γvₖ(s′)]",
        "datatype": "math"
      },
      "definition",
      [
        "r315",
        "r316",
        "r317",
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
        "r354"
      ],
      {
        "equation": "4.10",
        "scope": "One evaluation sweep interleaved with greedy improvement; arbitrary initialization and stable convergence under discounted finite MDP assumptions. Output the maximizing policy after a residual threshold."
      }
    ],
    [
      "rlbook-gambler-mdp",
      "uses",
      "rl-value-iteration",
      "illustration",
      [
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
        "r377",
        "r378",
        "r379",
        "r386"
      ],
      {
        "figure": "4.3",
        "scope": "Coin outcome increases or decreases the stake, terminal capital 0 or 100 and reward one for reaching 100. For p heads=.4 the plotted stakes jump near 25,50,75 and ties allow other optimal policies."
      }
    ],
    [
      "asynchronous-rl-dp",
      "has_value",
      {
        "value": "In-place updates can occur in any suitable order and focus on states visited by an acting agent. This can improve decisions before a full sweep, even where total computation remains large.",
        "datatype": "text"
      },
      "description",
      [
        "r388",
        "r389",
        "r390",
        "r391",
        "r392",
        "r393",
        "r394",
        "r395",
        "r398",
        "r430"
      ],
      {}
    ],
    [
      "generalized-policy-iteration",
      "uses",
      "rl-policy-evaluation",
      "description",
      [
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
        "r412",
        "r413",
        "r414",
        "r415",
        "r416",
        "r422",
        "r429"
      ],
      {
        "scope": "Evaluation moves V toward vπ and improvement moves π toward greedy(V). Updating one can invalidate the other, but their joint fixed point is optimal."
      }
    ],
    [
      "dynamic-programming-rl",
      "has_value",
      {
        "value": "In tabular finite settings the cited worst-case discussion is polynomial in states/actions, whereas direct enumeration has kⁿ policies. Large state representations still suffer the curse of dimensionality. Classical sweeps use full expectation backups and can improve rapidly with good initialization.",
        "datatype": "text"
      },
      "description",
      [
        "r417",
        "r418",
        "r419",
        "r420",
        "r421",
        "r424",
        "r425",
        "r426",
        "r427",
        "r428",
        "r429",
        "r430",
        "r433"
      ],
      {}
    ],
    [
      "dynamic-programming-rl",
      "has_value",
      {
        "value": "Bellman named dynamic programming; Bellman and Howard are credited for improvement and iteration. Bertsekas developed asynchronous/distributed versions; de Farias is cited for foundational linear programming work.",
        "datatype": "text"
      },
      "reported",
      [
        "r435",
        "r436",
        "r437",
        "r438",
        "r439",
        "r443",
        "r444",
        "r445",
        "r446"
      ],
      {
        "scope": "Further cites Minsky on Samuel's backup, modified policy iteration, fine-grained distributed implementations, and Bellman's curse of dimensionality."
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Evaluate qπ at the two specified states under the random policy.",
        "datatype": "text"
      },
      "description",
      [
        "r93"
      ],
      {
        "exercise": "4.1"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Add state 15 with a self-loop and neighboring transitions, then change state 13.",
        "datatype": "text"
      },
      "description",
      [
        "r94",
        "r95",
        "r96"
      ],
      {
        "exercise": "4.2"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Give action-value analogues of the three evaluation equations.",
        "datatype": "text"
      },
      "description",
      [
        "r97"
      ],
      {
        "exercise": "4.3"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Fix finite termination if greedy tie selection changes policy spuriously.",
        "datatype": "text"
      },
      "description",
      [
        "r308",
        "r309"
      ],
      {
        "exercise": "4.4"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Write policy iteration for q*.",
        "datatype": "text"
      },
      "description",
      [
        "r310",
        "r311"
      ],
      {
        "exercise": "4.5"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Adapt policy iteration to the ε-soft policy class.",
        "datatype": "text"
      },
      "description",
      [
        "r312"
      ],
      {
        "exercise": "4.6"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Re-solve car rental with one free shuttle and an overnight parking penalty.",
        "datatype": "text"
      },
      "description",
      [
        "r313",
        "r314"
      ],
      {
        "exercise": "4.7"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Explain the different optimal stakes at capital 50 and 51.",
        "datatype": "text"
      },
      "description",
      [
        "r380",
        "r381"
      ],
      {
        "exercise": "4.8"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Implement value iteration for p heads=.25 and .55 and examine threshold stability.",
        "datatype": "text"
      },
      "description",
      [
        "r382",
        "r383"
      ],
      {
        "exercise": "4.9"
      }
    ],
    [
      "rlbook-dp-exercises",
      "has_value",
      {
        "value": "Give action-value value iteration.",
        "datatype": "text"
      },
      "description",
      [
        "r384",
        "r385"
      ],
      {
        "exercise": "4.10"
      }
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Chapter, subsection, or bibliography heading."
    ],
    "r32": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r66": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r67": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r83": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r98": [
      "navigation",
      "Chapter, subsection, or bibliography heading."
    ],
    "r101": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r153": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r189": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r190": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r223": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r224": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r259": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r306": [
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
    "r353": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r387": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r396": [
      "metadata",
      "Running-header and qualifying footnote rules."
    ],
    "r397": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r411": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r423": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r431": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r432": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r434": [
      "navigation",
      "Chapter, subsection, or bibliography heading."
    ],
    "r440": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r441": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r447": [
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
  "raw_sha256": "f2397cf24ffe165316dcf2811c62199dc50e14ec657f2e4452034f6af65693db",
  "summary_sha256": "a07dfd2eef2664e289aa1b74c2abf0b29ba7f80cbc765a68f9ca9aec2ff9b824"
}
-->
