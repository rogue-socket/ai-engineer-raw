---
type: kg-source
kg_id: sutton-barto-rlbook-ch02
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 5a7e3c90e51706f154296de358a5efd3d642924b6485f6c780ae1f8dfb32400e
summary_sha256: 3ea85c131d6ee25bc4ebcbbb0d5b7891d68423b295eda1e6bc9c75ab58f2613c
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/bandits", "topic/evaluation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Multi-armed Bandits (PDF 45–68)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=45|PDF pages 45–68]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-chapter|Sutton and Barto Chapter 2 on bandits]] · description · [[#Evidence r08|r08]] [[#Evidence r11|r11]] ^a-9861769dd8d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-chapter|Sutton and Barto Chapter 2 on bandits]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] · definition · [[#Evidence r03|r03]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r14|r14]] [[#Evidence r18|r18]] ^a-52869869abf9
- [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · definition · [[#Evidence r21|r21]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] ^a-a8953d385611
- [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · [[#Evidence r19|r19]] [[#Evidence r30|r30]] ^a-7cadf4876d79
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · [[#Evidence r114|r114]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] ^a-048744e8f269
- [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · definition · [[#Evidence r46|r46]] [[#Evidence r473|r473]] ^a-3f5d48d460e4
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · reported · [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r74|r74]] [[#Evidence r102|r102]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] ^a-59a43942e523
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **has value** 2000 independent bandit tasks · reported · [[#Evidence r102|r102]] ^a-ee4605dbba66
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **has value** 10 arms per task · reported · [[#Evidence r70|r70]] ^a-62094d54b72a
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **has value** q*(a) sampled independently from Normal(0,1); rewards sampled from Normal(q*(a),1) · reported · [[#Evidence r70|r70]] [[#Evidence r73|r73]] ^a-a2e49a2cb329
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **has value** Q(n+1) = Q(n) + (1/n)[R(n) − Q(n)] · definition · [[#Evidence r114|r114]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r168|r168]] ^a-f99ac8b276fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/constant-step-size-recency|Constant-step-size recency weighting]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] · recommendation · scope = Nonstationary rewards. · [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r200|r200]] ^a-087cf8f84f6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/constant-step-size-recency|Constant-step-size recency weighting]] **has value** Q(n+1) = Q(n) + α[R(n) − Q(n)], with 0 < α ≤ 1 · definition · [[#Evidence r179|r179]] [[#Evidence r200|r200]] ^a-50f70973db16
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/stochastic-approximation-step-condition|Stochastic approximation step-size conditions]] · description · [[#Evidence r201|r201]] [[#Evidence r202|r202]] ^a-60bb7d89795d
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimistic-initial-values|Optimistic initial action values]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · limitation = Initial exploration is temporary and does not by itself adapt to later changes. · [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r244|r244]] ^a-a7f1f82b1d09
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/optimistic-initial-values|Optimistic initial action values]] · reported · [[#Evidence r221|r221]] [[#Evidence r241|r241]] ^a-3feb96feb425
- [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · [[#Evidence r252|r252]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] ^a-e8d5175cc2b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] **has value** A(t) = argmax_a [Q(t,a) + c √(ln(t)/N(t,a))] · definition · condition = Handle untried arms as maximizers. · [[#Evidence r265|r265]] [[#Evidence r266|r266]] ^a-79fc76b0a60e
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] · reported · [[#Evidence r267|r267]] [[#Evidence r278|r278]] ^a-daf9b8e1a79b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · mechanism = Softmax of preferences, not regression to each arm's reward mean. · [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r287|r287]] [[#Evidence r290|r290]] ^a-0fc767e0295e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-average-reward-baseline|Gradient bandit reward baseline]] · definition · property = An action-independent baseline leaves the expected gradient unchanged. · [[#Evidence r290|r290]] [[#Evidence r303|r303]] [[#Evidence r323|r323]] [[#Evidence r325|r325]] [[#Evidence r356|r356]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] ^a-26d5985d6f92
- [[AI Engineer - Knowledge Graph/Graph/Entities/contextual-bandit|Contextual bandit]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] · definition · scope = Context-conditioned immediate decisions; action selection does not drive a future state transition in this framing. · [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] ^a-7fce6a568e03
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · description · [[#Evidence r168|r168]] ^a-9630f9747358
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · description · [[#Evidence r168|r168]] ^a-24ce529b1bf0
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] · description · [[#Evidence r118|r118]] [[#Evidence r168|r168]] ^a-af0db3c5b7b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-chapter|Sutton and Barto Chapter 2 on bandits]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] · reported · [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r492|r492]] [[#Evidence r495|r495]] ^a-59f550baf6fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] · description · [[#Evidence r168|r168]] ^a-583834fab19d
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] · description · [[#Evidence r168|r168]] ^a-4ec1333543ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] · description · [[#Evidence r168|r168]] ^a-b9574085cefb
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · [[#Evidence r168|r168]] ^a-d7f820de7ea3
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-observe-arm-reward|Observe selected arm reward]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · [[#Evidence r168|r168]] ^a-9e206a787bd8
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-update-arm|Update selected arm estimate]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-pick-arm|Select bandit arm]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-incremental-workflow|Incremental epsilon-greedy bandit workflow]] · condition = At the next bandit play. · [[#Evidence r168|r168]] ^a-694508e12b2c
- [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · condition = Each action has a stationary reward distribution in the initial formulation. · [[#Evidence r15|r15]] ^a-71e1397a863f
- [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · definition · selection = Select any maximizing action, breaking ties arbitrarily. · [[#Evidence r22|r22]] [[#Evidence r39|r39]] [[#Evidence r42|r42]] ^a-13953914e9af
- [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] · definition · condition = Greedy selection with probability 1−ε, otherwise sample an action uniformly. · [[#Evidence r42|r42]] [[#Evidence r43|r43]] ^a-6e137a3a58d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-average-action-value|Sample-average value estimate]] **has constraint** Observations of the action accumulate under the stationary reward distribution. · description · result = The law of large numbers gives convergence of the sample mean when the number of observations tends to infinity. · [[#Evidence r38|r38]] ^a-4b8ac09c738c
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-average-action-value|Sample-average value estimate]] · description · storage = Current estimate and count · update cost = Constant per observed reward · [[#Evidence r111|r111]] [[#Evidence r151|r151]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] ^a-1e70e8d90f85
- [[AI Engineer - Knowledge Graph/Graph/Entities/stochastic-approximation-step-condition|Stochastic approximation step-size conditions]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-average-action-value|Sample-average value estimate]] · description · mechanism = Divergent total step ensures old conditions can be overcome and square-summability makes eventual steps sufficiently small. · [[#Evidence r210|r210]] [[#Evidence r212|r212]] ^a-04e22d9d1542
- [[AI Engineer - Knowledge Graph/Graph/Entities/constant-step-size-recency|Constant-step-size recency weighting]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-nonstationary-testbed|Nonstationary bandit testbed exercise]] · proposal · scope = Repeat the parameter comparison on nonstationary runs of 200,000 steps, measuring average reward over the last 100,000 steps. · [[#Evidence r212|r212]] [[#Evidence r215|r215]] [[#Evidence r505|r505]] ^a-c5ea565fd191
- [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · mechanism = Use current estimates and sampling counts to explore promising actions with uncertain values. · [[#Evidence r253|r253]] [[#Evidence r262|r262]] ^a-2c4ce6b25b7e
- [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] **has value** UCB1 · reported · attribution = Auer, Cesa-Bianchi, and Fischer, 2002 · [[#Evidence r513|r513]] ^a-1c445a4eb25e
- [[AI Engineer - Knowledge Graph/Graph/Entities/contextual-bandit|Contextual bandit]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · scope = The situation can affect the best action, but action affects the immediate reward only. · [[#Evidence r466|r466]] [[#Evidence r468|r468]] ^a-0927246d756b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gittins-index|Gittins index]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · condition = Known prior over action values and the assumptions of the tractable bandit case. · [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r520|r520]] ^a-078d71822e0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gittins-index|Gittins index]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bayesian-bandit-posterior|Bayesian bandit posterior]] · description · [[#Evidence r498|r498]] [[#Evidence r499|r499]] ^a-c8c14976c6bf
- [[AI Engineer - Knowledge Graph/Graph/Entities/dynamic-programming-rl|Dynamic programming for finite MDPs]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bayesian-bandit-posterior|Bayesian bandit posterior]] · description · condition = A planning horizon and a model of each action’s possible rewards and posteriors · limitation = Exact tree computation is generally intractable. · [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r520|r520]] ^a-437acef5e0eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dual-control|Dual control problem]] · description · context = Terminology from control engineering · [[#Evidence r509|r509]] ^a-01c64f242b9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-tabular-part|Part I: Tabular solution methods]] · description · scope = Bandits, finite MDPs, DP, Monte Carlo, TD, n-step learning and Dyna; arrays represent state and action values. · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-6b8d77bc56cc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-tabular-part|Part I: Tabular solution methods]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-chapter|Sutton and Barto Chapter 2 on bandits]] · description · [[#Evidence r03|r03]] [[#Evidence r13|r13]] ^a-c22e662b01e0
- [[AI Engineer - Knowledge Graph/Graph/Entities/k-armed-bandit|k-armed bandit]] **has value** Choose actions repeatedly to maximize expected total reward over a horizon. · description · scope = An exact exploration rule depends on value uncertainty and remaining time; theoretical guarantees can require prior knowledge or stationarity. · [[#Evidence r13|r13]] [[#Evidence r17|r17]] [[#Evidence r23|r23]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] ^a-4c485cef861f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sample-average-action-value|Sample-average value estimate]] **has value** Qₜ(a)=Σᵢ₌₁ᵗ⁻¹ Rᵢ·1{Aᵢ=a}/Σᵢ₌₁ᵗ⁻¹ 1{Aᵢ=a} · definition · equation = 2.1 · scope = Use a default estimate when the denominator is zero. · [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r44|r44]] ^a-63bcbb96c7d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/greedy-action-selection|Greedy action selection]] **has value** Aₜ∈argmaxₐ Qₜ(a) · definition · equation = 2.2 · ties = Break ties arbitrarily or randomly. · [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] ^a-1ce309694107
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] · observation · figure = 2.1 · scope = Ten true means independently sampled from N(0,1); each observed reward drawn from N(q*(Aₜ),1), in 2,000 independent problems with 1,000 steps each. · [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r73|r73]] ^a-14f629a287ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · observation · figure = 2.2 · metric = Mean reward and percent selecting the true best arm · result = Greedy rises quickly but can become stuck. ε=.1 has larger reward and optimal-arm frequency over the displayed horizon than ε=.01, which continues improving. · [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] ^a-58e7efacba70
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **has value** Qₙ₊₁=Qₙ+(Rₙ−Qₙ)/n · definition · equation = 2.3 · scope = Add Rₙ to the accumulated sum (n−1)Qₙ then divide by n; prior estimate cancels on the first observation. · [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r164|r164]] ^a-53b7b03fd1b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/incremental-sample-average|Incremental sample averaging]] **has value** Estimate ← old estimate + step size × (target − old estimate). · description · scope = For a simple ε-greedy bandit, update only the selected arm and use the reciprocal of its updated count. · [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r197|r197]] ^a-64e2146fd105
- [[AI Engineer - Knowledge Graph/Graph/Entities/constant-step-size-recency|Constant-step-size recency weighting]] **has value** Qₙ₊₁=Qₙ+α(Rₙ−Qₙ)=(1−α)ⁿQ₁+Σᵢ₌₁ⁿ α(1−α)ⁿ⁻ⁱRᵢ · definition · equations = 2.5–2.6 · scope = Constant step size creates exponentially decaying weight on past observations and initialization. · [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] ^a-28fdaa6472dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/stochastic-approximation-step-condition|Stochastic approximation step-size conditions]] **has value** Σₙ αₙ(a)=∞ and Σₙ αₙ(a)²<∞ · definition · equation = 2.7 · scope = The sample mean step size 1/n satisfies both; a positive constant step size fails square summability and can track drift. · [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r216|r216]] ^a-73b4be4ef016
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimistic-initial-values|Optimistic initial action values]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · observation · figure = 2.3 · scope = Greedy Q₁=+5 versus ε=.1 with Q₁=0, both α=.1. Optimistic values start above observed rewards, encouraging initial trials; this temporary bonus is unsuited to changes late in learning. · [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r244|r244]] ^a-01450b468fc8
- [[AI Engineer - Knowledge Graph/Graph/Entities/unbiased-recency-average|Unbiased constant-step-size trick]] **has value** ō₀=0; ōₙ=ōₙ₋₁+α(1−ōₙ₋₁); βₙ=α/ōₙ · definition · equations = 2.8–2.9 · scope = The first update has β₁=1, eliminating the initial estimate's weight. · [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] ^a-91b40fee14ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] **has value** Aₜ∈argmaxₐ[Qₜ(a)+c√(ln(t)/Nₜ(a))] · definition · equation = 2.10 · scope = Treat any untried arm as a maximizer; bonus grows if the arm is skipped and falls when its count increases. · [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] ^a-1c81ed647b47
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/upper-confidence-bound-bandit|Upper-confidence-bound action selection]] · observation · figure = 2.4 · scope = UCB c=2 outperforms ε=.1 after its initial untried-arm phase in this test. The book asks why the spike at step 11 reverses. · [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r280|r280]] ^a-9a6622c1dec0
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] **has value** πₜ(a)=exp Hₜ(a)/Σ_b exp Hₜ(b); Hₜ₊₁(a)=Hₜ(a)+α(Rₜ−R̄ₜ)(1{a=Aₜ}−πₜ(a)) · definition · equations = 2.11–2.12 · scope = Increase preference for a sampled arm when reward exceeds the baseline, and redistribute through softmax; R̄ₜ is prior reward average, initialized to R₁. · [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r305|r305]] ^a-2c250219fa31
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-average-reward-baseline|Gradient bandit reward baseline]] · observation · figure = 2.5 · scope = When true values are shifted by +4, the mean baseline gives better optimal-arm rates than a zero baseline at α=.1 and .4. · [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r310|r310]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r334|r334]] ^a-10267bd82331
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit-derivation|Gradient bandit derivation]] · description · [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] ^a-43b606b3dab9
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit-derivation|Gradient bandit derivation]] **has value** ∂E[Rₜ]/∂Hₜ(a)=Σₓ(q*(x)−Bₜ)∂πₜ(x)/∂Hₜ(a)=E[(Rₜ−R̄ₜ)(1{a=Aₜ}−πₜ(a))] · definition · scope = Baseline vanishes since probability derivatives sum to zero; convert the sum to an expectation by multiplying and dividing by action probability and use the reward as an unbiased observation of its action mean. · [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] ^a-3e7bb902eec5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit-derivation|Gradient bandit derivation]] **has value** ∂πₜ(x)/∂Hₜ(a)=πₜ(x)[1{a=x}−πₜ(a)] · definition · scope = Quotient rule on the exponential numerator and partition sum. Action-independent baselines preserve the expected gradient. · [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] ^a-d161fcbf9ce2
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-parameter-comparison|Bandit parameter study]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-ten-arm-testbed|Sutton and Barto 10-armed testbed]] · observation · scope = Log-scale parameter sweep compares ε-greedy, optimistic actions, UCB and gradient bandit. Compare best performance and sensitivity; intermediate settings gave best first-1,000-step reward in the plotted study. · [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r493|r493]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] ^a-18a6d47e4882
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Probability of selecting the greedy action with two arms and ε=.5. · description · exercise = 2.1 · [[#Evidence r47|r47]] [[#Evidence r48|r48]] ^a-26e904c360ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Identify which actions in the specified a,r sequence were necessarily or possibly exploratory, using initially-zero sample averages. · description · exercise = 2.2 · [[#Evidence r107|r107]] ^a-03f511c8c4bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Quantify long-run optimal-action and cumulative reward comparisons for Figure 2.2. · description · exercise = 2.3 · [[#Evidence r108|r108]] [[#Evidence r109|r109]] ^a-657f435ba9ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Find weighting on rewards when step sizes vary. · description · exercise = 2.4 · [[#Evidence r213|r213]] [[#Evidence r214|r214]] ^a-73a575190d95
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Test nonstationary random walks with sample averages and constant steps. · description · exercise = 2.5 · [[#Evidence r215|r215]] ^a-730f0f16b997
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Explain early spikes in optimistic initialization. · description · exercise = 2.6 · [[#Evidence r245|r245]] [[#Evidence r246|r246]] ^a-be2b383f4769
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Show the normalized recency average is unbiased by initialization. · description · exercise = 2.7 · [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] ^a-da138ddcfb30
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Explain the UCB step-11 spike and subsequent drop. · description · exercise = 2.8 · [[#Evidence r279|r279]] ^a-6e528657a5e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Derive the binary logistic rule from softmax. · description · exercise = 2.9 · [[#Evidence r288|r288]] [[#Evidence r289|r289]] ^a-53a28d876d7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Compute best action and reward when two changing contexts are observed versus hidden. · description · exercise = 2.10 · [[#Evidence r467|r467]] [[#Evidence r468|r468]] ^a-4ac12ae2017a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-exercises|Bandit exercises]] **has value** Repeat the parameter study under nonstationarity over long runs. · description · exercise = 2.11 · [[#Evidence r504|r504]] [[#Evidence r505|r505]] ^a-9bf7e011cbfc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-bandit-chapter|Sutton and Barto Chapter 2 on bandits]] **has value** Thompson and Robbins studied sequential experiments; action-value estimator algorithms are attributed to Thathachar and Sastry; Watkins named action values; stochastic approximation underlies incremental updates. · reported · scope = Historical notes credit Sutton for optimistic initialization, Williams for gradient bandits, Luce and Bridle for softmax, and Barto, Sutton and Brouwer for associative search. · [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r514|r514]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] ^a-2fef53452dcb
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-sample-complexity|Bandit exploration sample complexity]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-exploration-exploitation|Exploration–exploitation trade-off]] · description · scope = Measure data needed to approach optimal selection, with accuracy and confidence conditions. · [[#Evidence r521|r521]] ^a-bef56ec559dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-action-value|Bandit action value]] **has value** q*(a)=E[Rₜ∣Aₜ=a] · definition · meaning = The true action value is the conditional mean reward. · [[#Evidence r20|r20]] ^a-9fb69da0919e
- [[AI Engineer - Knowledge Graph/Graph/Entities/bandit-average-reward-baseline|Gradient bandit reward baseline]] **has value** In the reported empirical gradient-bandit results, the estimated baseline R̄ₜ included the reward Rₜ from the current step. · reported · scope = Chapter 2 experimental implementation · [[#Evidence r304|r304]] ^a-da13329c3fd0

## Coverage

- r01 · Raw 5–7 · PDF page 45 · book page 23 · b01 · [[#Evidence r01|evidence]] for [[#^a-6b8d77bc56cc|a-6b8d77bc56cc]]
- r02 · Raw 11–19 · PDF page 45 · book page 23 · b02 · [[#Evidence r02|evidence]] for [[#^a-6b8d77bc56cc|a-6b8d77bc56cc]]
- r03 · Raw 23–29 · PDF page 45 · book page 23 · b03 · [[#Evidence r03|evidence]] for [[#^a-52869869abf9|a-52869869abf9]] [[#^a-6b8d77bc56cc|a-6b8d77bc56cc]] [[#^a-c22e662b01e0|a-c22e662b01e0]]
- r04 · Raw 33–43 · PDF page 45 · book page 23 · b04 · [[#Evidence r04|evidence]] for [[#^a-6b8d77bc56cc|a-6b8d77bc56cc]]
- r05 · Raw 47–55 · PDF page 45 · book page 23 · b05 · [[#Evidence r05|evidence]] for [[#^a-6b8d77bc56cc|a-6b8d77bc56cc]]
- r06 · Raw 59–59 · PDF page 45 · book page 23 · visual evidence · [[#Evidence r06|evidence]] for [[#^a-6b8d77bc56cc|a-6b8d77bc56cc]]
- r07 · Raw 63–63 · PDF page 46 · book page 24 · visual evidence · metadata · The original rendered page was visually verified as blank.
- r08 · Raw 67–69 · PDF page 47 · book page 25 · b01 · [[#Evidence r08|evidence]] for [[#^a-9861769dd8d4|a-9861769dd8d4]]
- r09 · Raw 73–75 · PDF page 47 · book page 25 · b02 · navigation · Original section or chapter heading.
- r10 · Raw 79–92 · PDF page 47 · book page 25 · b03 · [[#Evidence r10|evidence]] for [[#^a-52869869abf9|a-52869869abf9]]
- r11 · Raw 96–100 · PDF page 47 · book page 25 · b04 · [[#Evidence r11|evidence]] for [[#^a-9861769dd8d4|a-9861769dd8d4]] [[#^a-52869869abf9|a-52869869abf9]]
- r12 · Raw 104–108 · PDF page 47 · book page 25 · b05 · [[#Evidence r12|evidence]] for [[#^a-52869869abf9|a-52869869abf9]]
- r13 · Raw 112–119 · PDF page 47 · book page 25 · b06 · [[#Evidence r13|evidence]] for [[#^a-c22e662b01e0|a-c22e662b01e0]] [[#^a-4c485cef861f|a-4c485cef861f]]
- r14 · Raw 123–126 · PDF page 47 · book page 25 · b07 · [[#Evidence r14|evidence]] for [[#^a-52869869abf9|a-52869869abf9]]
- r15 · Raw 130–134 · PDF page 47 · book page 25 · b08 · [[#Evidence r15|evidence]] for [[#^a-71e1397a863f|a-71e1397a863f]]
- r16 · Raw 138–141 · PDF page 48 · book page 26 · b01 · navigation · Running heading or folio retained at its original page.
- r17 · Raw 145–148 · PDF page 48 · book page 26 · b02 · [[#Evidence r17|evidence]] for [[#^a-4c485cef861f|a-4c485cef861f]]
- r18 · Raw 152–163 · PDF page 48 · book page 26 · b03 · [[#Evidence r18|evidence]] for [[#^a-52869869abf9|a-52869869abf9]]
- r19 · Raw 167–172 · PDF page 48 · book page 26 · b04 · [[#Evidence r19|evidence]] for [[#^a-7cadf4876d79|a-7cadf4876d79]]
- r20 · Raw 176–178 · PDF page 48 · book page 26 · b05 · [[#Evidence r20|evidence]] for [[#^a-9fb69da0919e|a-9fb69da0919e]]
- r21 · Raw 182–188 · PDF page 48 · book page 26 · b06 · [[#Evidence r21|evidence]] for [[#^a-a8953d385611|a-a8953d385611]]
- r22 · Raw 192–210 · PDF page 48 · book page 26 · b07 · [[#Evidence r22|evidence]] for [[#^a-13953914e9af|a-13953914e9af]]
- r23 · Raw 214–219 · PDF page 48 · book page 26 · b08 · [[#Evidence r23|evidence]] for [[#^a-4c485cef861f|a-4c485cef861f]]
- r24 · Raw 223–223 · PDF page 48 · book page 26 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r25 · Raw 227–230 · PDF page 49 · book page 27 · b01 · navigation · Running heading or folio retained at its original page.
- r26 · Raw 234–240 · PDF page 49 · book page 27 · b02 · [[#Evidence r26|evidence]] for [[#^a-a8953d385611|a-a8953d385611]] [[#^a-4c485cef861f|a-4c485cef861f]]
- r27 · Raw 244–253 · PDF page 49 · book page 27 · b03 · [[#Evidence r27|evidence]] for [[#^a-a8953d385611|a-a8953d385611]] [[#^a-4c485cef861f|a-4c485cef861f]]
- r28 · Raw 257–260 · PDF page 49 · book page 27 · b04 · [[#Evidence r28|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r29 · Raw 264–266 · PDF page 49 · book page 27 · b05 · [[#Evidence r29|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r30 · Raw 270–273 · PDF page 49 · book page 27 · b06 · [[#Evidence r30|evidence]] for [[#^a-7cadf4876d79|a-7cadf4876d79]] [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r31 · Raw 277–280 · PDF page 49 · book page 27 · b07 · [[#Evidence r31|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r32 · Raw 284–287 · PDF page 49 · book page 27 · b08 · [[#Evidence r32|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r33 · Raw 291–293 · PDF page 49 · book page 27 · b09 · [[#Evidence r33|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r34 · Raw 297–300 · PDF page 49 · book page 27 · b10 · [[#Evidence r34|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r35 · Raw 304–307 · PDF page 49 · book page 27 · b11 · [[#Evidence r35|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r36 · Raw 311–313 · PDF page 49 · book page 27 · b12 · [[#Evidence r36|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r37 · Raw 317–321 · PDF page 49 · book page 27 · b13 · [[#Evidence r37|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r38 · Raw 325–335 · PDF page 49 · book page 27 · b14 · [[#Evidence r38|evidence]] for [[#^a-4b8ac09c738c|a-4b8ac09c738c]] [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r39 · Raw 339–344 · PDF page 49 · book page 27 · b15 · [[#Evidence r39|evidence]] for [[#^a-13953914e9af|a-13953914e9af]] [[#^a-1ce309694107|a-1ce309694107]]
- r40 · Raw 348–350 · PDF page 49 · book page 27 · b16 · [[#Evidence r40|evidence]] for [[#^a-1ce309694107|a-1ce309694107]]
- r41 · Raw 354–358 · PDF page 49 · book page 27 · b17 · [[#Evidence r41|evidence]] for [[#^a-1ce309694107|a-1ce309694107]]
- r42 · Raw 362–365 · PDF page 49 · book page 27 · b18 · [[#Evidence r42|evidence]] for [[#^a-13953914e9af|a-13953914e9af]] [[#^a-6e137a3a58d4|a-6e137a3a58d4]] [[#^a-1ce309694107|a-1ce309694107]]
- r43 · Raw 369–373 · PDF page 49 · book page 27 · b19 · [[#Evidence r43|evidence]] for [[#^a-6e137a3a58d4|a-6e137a3a58d4]] [[#^a-1ce309694107|a-1ce309694107]]
- r44 · Raw 377–377 · PDF page 49 · book page 27 · visual evidence · [[#Evidence r44|evidence]] for [[#^a-63bcbb96c7d4|a-63bcbb96c7d4]]
- r45 · Raw 381–384 · PDF page 50 · book page 28 · b01 · navigation · Running heading or folio retained at its original page.
- r46 · Raw 388–397 · PDF page 50 · book page 28 · b02 · [[#Evidence r46|evidence]] for [[#^a-3f5d48d460e4|a-3f5d48d460e4]]
- r47 · Raw 401–403 · PDF page 50 · book page 28 · b03 · [[#Evidence r47|evidence]] for [[#^a-26e904c360ea|a-26e904c360ea]]
- r48 · Raw 407–410 · PDF page 50 · book page 28 · b04 · [[#Evidence r48|evidence]] for [[#^a-26e904c360ea|a-26e904c360ea]]
- r49 · Raw 414–417 · PDF page 50 · book page 28 · b05 · [[#Evidence r49|evidence]] for [[#^a-59a43942e523|a-59a43942e523]]
- r50 · Raw 421–426 · PDF page 50 · book page 28 · b06 · [[#Evidence r50|evidence]] for [[#^a-59a43942e523|a-59a43942e523]] [[#^a-14f629a287ee|a-14f629a287ee]]
- r51 · Raw 430–432 · PDF page 50 · book page 28 · b07 · [[#Evidence r51|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r52 · Raw 436–438 · PDF page 50 · book page 28 · b08 · [[#Evidence r52|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r53 · Raw 442–444 · PDF page 50 · book page 28 · b09 · [[#Evidence r53|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r54 · Raw 448–450 · PDF page 50 · book page 28 · b10 · [[#Evidence r54|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r55 · Raw 454–456 · PDF page 50 · book page 28 · b11 · [[#Evidence r55|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r56 · Raw 460–462 · PDF page 50 · book page 28 · b12 · [[#Evidence r56|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r57 · Raw 466–468 · PDF page 50 · book page 28 · b13 · [[#Evidence r57|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r58 · Raw 472–474 · PDF page 50 · book page 28 · b14 · [[#Evidence r58|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r59 · Raw 478–480 · PDF page 50 · book page 28 · b15 · [[#Evidence r59|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r60 · Raw 484–486 · PDF page 50 · book page 28 · b16 · [[#Evidence r60|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r61 · Raw 490–494 · PDF page 50 · book page 28 · b17 · [[#Evidence r61|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r62 · Raw 498–500 · PDF page 50 · book page 28 · b18 · [[#Evidence r62|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r63 · Raw 504–506 · PDF page 50 · book page 28 · b19 · [[#Evidence r63|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r64 · Raw 510–512 · PDF page 50 · book page 28 · b20 · [[#Evidence r64|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r65 · Raw 516–518 · PDF page 50 · book page 28 · b21 · [[#Evidence r65|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r66 · Raw 522–524 · PDF page 50 · book page 28 · b22 · [[#Evidence r66|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r67 · Raw 528–530 · PDF page 50 · book page 28 · b23 · [[#Evidence r67|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r68 · Raw 534–545 · PDF page 50 · book page 28 · b24 · [[#Evidence r68|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r69 · Raw 549–551 · PDF page 50 · book page 28 · b25 · [[#Evidence r69|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r70 · Raw 555–560 · PDF page 50 · book page 28 · b26 · [[#Evidence r70|evidence]] for [[#^a-62094d54b72a|a-62094d54b72a]] [[#^a-a2e49a2cb329|a-a2e49a2cb329]] [[#^a-14f629a287ee|a-14f629a287ee]]
- r71 · Raw 564–564 · PDF page 50 · book page 28 · visual evidence · [[#Evidence r71|evidence]] for [[#^a-14f629a287ee|a-14f629a287ee]]
- r72 · Raw 568–571 · PDF page 51 · book page 29 · b01 · navigation · Running heading or folio retained at its original page.
- r73 · Raw 575–585 · PDF page 51 · book page 29 · b02 · [[#Evidence r73|evidence]] for [[#^a-a2e49a2cb329|a-a2e49a2cb329]] [[#^a-14f629a287ee|a-14f629a287ee]]
- r74 · Raw 589–599 · PDF page 51 · book page 29 · b03 · [[#Evidence r74|evidence]] for [[#^a-59a43942e523|a-59a43942e523]] [[#^a-58e7efacba70|a-58e7efacba70]]
- r75 · Raw 603–605 · PDF page 51 · book page 29 · b04 · [[#Evidence r75|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r76 · Raw 609–611 · PDF page 51 · book page 29 · b05 · [[#Evidence r76|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r77 · Raw 615–617 · PDF page 51 · book page 29 · b06 · [[#Evidence r77|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r78 · Raw 621–623 · PDF page 51 · book page 29 · b07 · [[#Evidence r78|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r79 · Raw 627–629 · PDF page 51 · book page 29 · b08 · [[#Evidence r79|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r80 · Raw 633–635 · PDF page 51 · book page 29 · b09 · [[#Evidence r80|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r81 · Raw 639–641 · PDF page 51 · book page 29 · b10 · [[#Evidence r81|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r82 · Raw 645–647 · PDF page 51 · book page 29 · b11 · [[#Evidence r82|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r83 · Raw 651–653 · PDF page 51 · book page 29 · b12 · [[#Evidence r83|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r84 · Raw 657–659 · PDF page 51 · book page 29 · b13 · [[#Evidence r84|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r85 · Raw 663–665 · PDF page 51 · book page 29 · b14 · [[#Evidence r85|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r86 · Raw 669–671 · PDF page 51 · book page 29 · b15 · [[#Evidence r86|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r87 · Raw 675–682 · PDF page 51 · book page 29 · b16 · [[#Evidence r87|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r88 · Raw 686–688 · PDF page 51 · book page 29 · b17 · [[#Evidence r88|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r89 · Raw 692–694 · PDF page 51 · book page 29 · b18 · [[#Evidence r89|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r90 · Raw 698–700 · PDF page 51 · book page 29 · b19 · [[#Evidence r90|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r91 · Raw 704–706 · PDF page 51 · book page 29 · b20 · [[#Evidence r91|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r92 · Raw 710–712 · PDF page 51 · book page 29 · b21 · [[#Evidence r92|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r93 · Raw 716–718 · PDF page 51 · book page 29 · b22 · [[#Evidence r93|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r94 · Raw 722–725 · PDF page 51 · book page 29 · b23 · [[#Evidence r94|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r95 · Raw 729–731 · PDF page 51 · book page 29 · b24 · [[#Evidence r95|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r96 · Raw 735–737 · PDF page 51 · book page 29 · b25 · [[#Evidence r96|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r97 · Raw 741–744 · PDF page 51 · book page 29 · b26 · [[#Evidence r97|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r98 · Raw 748–750 · PDF page 51 · book page 29 · b27 · [[#Evidence r98|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r99 · Raw 754–756 · PDF page 51 · book page 29 · b28 · [[#Evidence r99|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r100 · Raw 760–762 · PDF page 51 · book page 29 · b29 · [[#Evidence r100|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r101 · Raw 766–773 · PDF page 51 · book page 29 · b30 · [[#Evidence r101|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r102 · Raw 777–781 · PDF page 51 · book page 29 · b31 · [[#Evidence r102|evidence]] for [[#^a-59a43942e523|a-59a43942e523]] [[#^a-ee4605dbba66|a-ee4605dbba66]] [[#^a-58e7efacba70|a-58e7efacba70]]
- r103 · Raw 785–785 · PDF page 51 · book page 29 · visual evidence · [[#Evidence r103|evidence]] for [[#^a-58e7efacba70|a-58e7efacba70]]
- r104 · Raw 789–792 · PDF page 52 · book page 30 · b01 · navigation · Running heading or folio retained at its original page.
- r105 · Raw 796–806 · PDF page 52 · book page 30 · b02 · [[#Evidence r105|evidence]] for [[#^a-59a43942e523|a-59a43942e523]] [[#^a-58e7efacba70|a-58e7efacba70]]
- r106 · Raw 810–827 · PDF page 52 · book page 30 · b03 · [[#Evidence r106|evidence]] for [[#^a-59a43942e523|a-59a43942e523]] [[#^a-58e7efacba70|a-58e7efacba70]]
- r107 · Raw 831–842 · PDF page 52 · book page 30 · b04 · [[#Evidence r107|evidence]] for [[#^a-03f511c8c4bd|a-03f511c8c4bd]]
- r108 · Raw 846–848 · PDF page 52 · book page 30 · b05 · [[#Evidence r108|evidence]] for [[#^a-657f435ba9ec|a-657f435ba9ec]]
- r109 · Raw 852–856 · PDF page 52 · book page 30 · b06 · [[#Evidence r109|evidence]] for [[#^a-657f435ba9ec|a-657f435ba9ec]]
- r110 · Raw 860–863 · PDF page 52 · book page 30 · b07 · navigation · Original section or chapter heading.
- r111 · Raw 867–872 · PDF page 52 · book page 30 · b08 · [[#Evidence r111|evidence]] for [[#^a-1e70e8d90f85|a-1e70e8d90f85]]
- r112 · Raw 876–876 · PDF page 52 · book page 30 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r113 · Raw 880–883 · PDF page 53 · book page 31 · b01 · navigation · Running heading or folio retained at its original page.
- r114 · Raw 887–891 · PDF page 53 · book page 31 · b02 · [[#Evidence r114|evidence]] for [[#^a-048744e8f269|a-048744e8f269]] [[#^a-f99ac8b276fc|a-f99ac8b276fc]] [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r115 · Raw 895–897 · PDF page 53 · book page 31 · b03 · [[#Evidence r115|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r116 · Raw 901–904 · PDF page 53 · book page 31 · b04 · [[#Evidence r116|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r117 · Raw 908–914 · PDF page 53 · book page 31 · b05 · [[#Evidence r117|evidence]] for [[#^a-048744e8f269|a-048744e8f269]] [[#^a-f99ac8b276fc|a-f99ac8b276fc]] [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r118 · Raw 918–923 · PDF page 53 · book page 31 · b06 · [[#Evidence r118|evidence]] for [[#^a-048744e8f269|a-048744e8f269]] [[#^a-f99ac8b276fc|a-f99ac8b276fc]] [[#^a-af0db3c5b7b8|a-af0db3c5b7b8]] [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r119 · Raw 927–929 · PDF page 53 · book page 31 · b07 · [[#Evidence r119|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r120 · Raw 933–938 · PDF page 53 · book page 31 · b08 · [[#Evidence r120|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r121 · Raw 942–944 · PDF page 53 · book page 31 · b09 · [[#Evidence r121|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r122 · Raw 948–951 · PDF page 53 · book page 31 · b10 · [[#Evidence r122|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r123 · Raw 955–957 · PDF page 53 · book page 31 · b11 · [[#Evidence r123|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r124 · Raw 961–963 · PDF page 53 · book page 31 · b12 · [[#Evidence r124|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r125 · Raw 967–971 · PDF page 53 · book page 31 · b13 · [[#Evidence r125|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r126 · Raw 975–977 · PDF page 53 · book page 31 · b14 · [[#Evidence r126|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r127 · Raw 981–983 · PDF page 53 · book page 31 · b15 · [[#Evidence r127|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r128 · Raw 987–989 · PDF page 53 · book page 31 · b16 · [[#Evidence r128|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r129 · Raw 993–996 · PDF page 53 · book page 31 · b17 · [[#Evidence r129|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r130 · Raw 1000–1002 · PDF page 53 · book page 31 · b18 · [[#Evidence r130|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r131 · Raw 1006–1010 · PDF page 53 · book page 31 · b19 · [[#Evidence r131|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r132 · Raw 1014–1016 · PDF page 53 · book page 31 · b20 · [[#Evidence r132|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r133 · Raw 1020–1022 · PDF page 53 · book page 31 · b21 · [[#Evidence r133|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r134 · Raw 1026–1028 · PDF page 53 · book page 31 · b22 · [[#Evidence r134|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r135 · Raw 1032–1036 · PDF page 53 · book page 31 · b23 · [[#Evidence r135|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r136 · Raw 1040–1043 · PDF page 53 · book page 31 · b24 · [[#Evidence r136|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r137 · Raw 1047–1051 · PDF page 53 · book page 31 · b25 · [[#Evidence r137|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r138 · Raw 1055–1057 · PDF page 53 · book page 31 · b26 · [[#Evidence r138|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r139 · Raw 1061–1063 · PDF page 53 · book page 31 · b27 · [[#Evidence r139|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r140 · Raw 1067–1069 · PDF page 53 · book page 31 · b28 · [[#Evidence r140|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r141 · Raw 1073–1077 · PDF page 53 · book page 31 · b29 · [[#Evidence r141|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r142 · Raw 1081–1083 · PDF page 53 · book page 31 · b30 · [[#Evidence r142|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r143 · Raw 1087–1089 · PDF page 53 · book page 31 · b31 · [[#Evidence r143|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r144 · Raw 1093–1095 · PDF page 53 · book page 31 · b32 · [[#Evidence r144|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r145 · Raw 1099–1102 · PDF page 53 · book page 31 · b33 · [[#Evidence r145|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r146 · Raw 1106–1109 · PDF page 53 · book page 31 · b34 · [[#Evidence r146|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r147 · Raw 1113–1115 · PDF page 53 · book page 31 · b35 · [[#Evidence r147|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r148 · Raw 1119–1121 · PDF page 53 · book page 31 · b36 · [[#Evidence r148|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r149 · Raw 1125–1127 · PDF page 53 · book page 31 · b37 · [[#Evidence r149|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r150 · Raw 1131–1133 · PDF page 53 · book page 31 · b38 · [[#Evidence r150|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r151 · Raw 1137–1141 · PDF page 53 · book page 31 · b39 · [[#Evidence r151|evidence]] for [[#^a-1e70e8d90f85|a-1e70e8d90f85]] [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r152 · Raw 1145–1148 · PDF page 53 · book page 31 · b40 · [[#Evidence r152|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r153 · Raw 1152–1155 · PDF page 53 · book page 31 · b41 · [[#Evidence r153|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r154 · Raw 1159–1161 · PDF page 53 · book page 31 · b42 · [[#Evidence r154|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r155 · Raw 1165–1167 · PDF page 53 · book page 31 · b43 · [[#Evidence r155|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r156 · Raw 1171–1173 · PDF page 53 · book page 31 · b44 · [[#Evidence r156|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r157 · Raw 1177–1179 · PDF page 53 · book page 31 · b45 · [[#Evidence r157|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r158 · Raw 1183–1185 · PDF page 53 · book page 31 · b46 · [[#Evidence r158|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r159 · Raw 1189–1191 · PDF page 53 · book page 31 · b47 · [[#Evidence r159|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r160 · Raw 1195–1197 · PDF page 53 · book page 31 · b48 · [[#Evidence r160|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r161 · Raw 1201–1203 · PDF page 53 · book page 31 · b49 · [[#Evidence r161|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r162 · Raw 1207–1212 · PDF page 53 · book page 31 · b50 · [[#Evidence r162|evidence]] for [[#^a-1e70e8d90f85|a-1e70e8d90f85]] [[#^a-64e2146fd105|a-64e2146fd105]]
- r163 · Raw 1216–1219 · PDF page 53 · book page 31 · b51 · [[#Evidence r163|evidence]] for [[#^a-1e70e8d90f85|a-1e70e8d90f85]] [[#^a-64e2146fd105|a-64e2146fd105]]
- r164 · Raw 1223–1223 · PDF page 53 · book page 31 · visual evidence · [[#Evidence r164|evidence]] for [[#^a-53b7b03fd1b7|a-53b7b03fd1b7]]
- r165 · Raw 1227–1230 · PDF page 54 · book page 32 · b01 · navigation · Running heading or folio retained at its original page.
- r166 · Raw 1234–1236 · PDF page 54 · book page 32 · b02 · [[#Evidence r166|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r167 · Raw 1240–1243 · PDF page 54 · book page 32 · b03 · [[#Evidence r167|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r168 · Raw 1247–1251 · PDF page 54 · book page 32 · b04 · [[#Evidence r168|evidence]] for [[#^a-f99ac8b276fc|a-f99ac8b276fc]] [[#^a-9630f9747358|a-9630f9747358]] [[#^a-24ce529b1bf0|a-24ce529b1bf0]] [[#^a-af0db3c5b7b8|a-af0db3c5b7b8]] [[#^a-583834fab19d|a-583834fab19d]] [[#^a-4ec1333543ab|a-4ec1333543ab]] [[#^a-b9574085cefb|a-b9574085cefb]] [[#^a-d7f820de7ea3|a-d7f820de7ea3]] [[#^a-9e206a787bd8|a-9e206a787bd8]] [[#^a-694508e12b2c|a-694508e12b2c]] [[#^a-64e2146fd105|a-64e2146fd105]]
- r169 · Raw 1255–1257 · PDF page 54 · book page 32 · b05 · [[#Evidence r169|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r170 · Raw 1261–1263 · PDF page 54 · book page 32 · b06 · [[#Evidence r170|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r171 · Raw 1267–1270 · PDF page 54 · book page 32 · b07 · [[#Evidence r171|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r172 · Raw 1274–1276 · PDF page 54 · book page 32 · b08 · [[#Evidence r172|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r173 · Raw 1280–1282 · PDF page 54 · book page 32 · b09 · [[#Evidence r173|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r174 · Raw 1286–1297 · PDF page 54 · book page 32 · b10 · [[#Evidence r174|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r175 · Raw 1301–1303 · PDF page 54 · book page 32 · b11 · [[#Evidence r175|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r176 · Raw 1307–1309 · PDF page 54 · book page 32 · b12 · [[#Evidence r176|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r177 · Raw 1313–1315 · PDF page 54 · book page 32 · b13 · [[#Evidence r177|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]]
- r178 · Raw 1319–1322 · PDF page 54 · book page 32 · b14 · [[#Evidence r178|evidence]] for [[#^a-087cf8f84f6d|a-087cf8f84f6d]]
- r179 · Raw 1326–1334 · PDF page 54 · book page 32 · b15 · [[#Evidence r179|evidence]] for [[#^a-087cf8f84f6d|a-087cf8f84f6d]] [[#^a-50f70973db16|a-50f70973db16]] [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r180 · Raw 1338–1341 · PDF page 54 · book page 32 · b16 · [[#Evidence r180|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r181 · Raw 1345–1347 · PDF page 54 · book page 32 · b17 · [[#Evidence r181|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r182 · Raw 1351–1353 · PDF page 54 · book page 32 · b18 · [[#Evidence r182|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r183 · Raw 1357–1359 · PDF page 54 · book page 32 · b19 · [[#Evidence r183|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r184 · Raw 1363–1365 · PDF page 54 · book page 32 · b20 · [[#Evidence r184|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r185 · Raw 1369–1372 · PDF page 54 · book page 32 · b21 · [[#Evidence r185|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r186 · Raw 1376–1380 · PDF page 54 · book page 32 · b22 · [[#Evidence r186|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r187 · Raw 1384–1386 · PDF page 54 · book page 32 · b23 · [[#Evidence r187|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r188 · Raw 1390–1392 · PDF page 54 · book page 32 · b24 · [[#Evidence r188|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r189 · Raw 1396–1398 · PDF page 54 · book page 32 · b25 · [[#Evidence r189|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r190 · Raw 1402–1407 · PDF page 54 · book page 32 · b26 · [[#Evidence r190|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r191 · Raw 1411–1416 · PDF page 54 · book page 32 · b27 · [[#Evidence r191|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r192 · Raw 1420–1422 · PDF page 54 · book page 32 · b28 · [[#Evidence r192|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r193 · Raw 1426–1429 · PDF page 54 · book page 32 · b29 · [[#Evidence r193|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r194 · Raw 1433–1436 · PDF page 54 · book page 32 · b30 · [[#Evidence r194|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r195 · Raw 1440–1442 · PDF page 54 · book page 32 · b31 · [[#Evidence r195|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r196 · Raw 1446–1449 · PDF page 54 · book page 32 · b32 · [[#Evidence r196|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r197 · Raw 1453–1453 · PDF page 54 · book page 32 · visual evidence · [[#Evidence r197|evidence]] for [[#^a-64e2146fd105|a-64e2146fd105]] [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r198 · Raw 1457–1460 · PDF page 55 · book page 33 · b01 · navigation · Running heading or folio retained at its original page.
- r199 · Raw 1464–1466 · PDF page 55 · book page 33 · b02 · [[#Evidence r199|evidence]] for [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r200 · Raw 1470–1479 · PDF page 55 · book page 33 · b03 · [[#Evidence r200|evidence]] for [[#^a-087cf8f84f6d|a-087cf8f84f6d]] [[#^a-50f70973db16|a-50f70973db16]] [[#^a-28fdaa6472dc|a-28fdaa6472dc]]
- r201 · Raw 1483–1487 · PDF page 55 · book page 33 · b04 · [[#Evidence r201|evidence]] for [[#^a-60bb7d89795d|a-60bb7d89795d]] [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r202 · Raw 1491–1497 · PDF page 55 · book page 33 · b05 · [[#Evidence r202|evidence]] for [[#^a-60bb7d89795d|a-60bb7d89795d]] [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r203 · Raw 1501–1503 · PDF page 55 · book page 33 · b06 · [[#Evidence r203|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r204 · Raw 1507–1510 · PDF page 55 · book page 33 · b07 · [[#Evidence r204|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r205 · Raw 1514–1517 · PDF page 55 · book page 33 · b08 · [[#Evidence r205|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r206 · Raw 1521–1523 · PDF page 55 · book page 33 · b09 · [[#Evidence r206|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r207 · Raw 1527–1529 · PDF page 55 · book page 33 · b10 · [[#Evidence r207|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r208 · Raw 1533–1536 · PDF page 55 · book page 33 · b11 · [[#Evidence r208|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r209 · Raw 1540–1543 · PDF page 55 · book page 33 · b12 · [[#Evidence r209|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r210 · Raw 1547–1551 · PDF page 55 · book page 33 · b13 · [[#Evidence r210|evidence]] for [[#^a-04e22d9d1542|a-04e22d9d1542]] [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r211 · Raw 1555–1557 · PDF page 55 · book page 33 · b14 · [[#Evidence r211|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r212 · Raw 1561–1572 · PDF page 55 · book page 33 · b15 · [[#Evidence r212|evidence]] for [[#^a-04e22d9d1542|a-04e22d9d1542]] [[#^a-c5ea565fd191|a-c5ea565fd191]] [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r213 · Raw 1576–1578 · PDF page 55 · book page 33 · b16 · [[#Evidence r213|evidence]] for [[#^a-73a575190d95|a-73a575190d95]]
- r214 · Raw 1582–1587 · PDF page 55 · book page 33 · b17 · [[#Evidence r214|evidence]] for [[#^a-73a575190d95|a-73a575190d95]]
- r215 · Raw 1591–1602 · PDF page 55 · book page 33 · b18 · [[#Evidence r215|evidence]] for [[#^a-c5ea565fd191|a-c5ea565fd191]] [[#^a-730f0f16b997|a-730f0f16b997]]
- r216 · Raw 1606–1606 · PDF page 55 · book page 33 · visual evidence · [[#Evidence r216|evidence]] for [[#^a-73b4be4ef016|a-73b4be4ef016]]
- r217 · Raw 1610–1613 · PDF page 56 · book page 34 · b01 · navigation · Running heading or folio retained at its original page.
- r218 · Raw 1617–1620 · PDF page 56 · book page 34 · b02 · navigation · Original section or chapter heading.
- r219 · Raw 1624–1634 · PDF page 56 · book page 34 · b03 · [[#Evidence r219|evidence]] for [[#^a-a7f1f82b1d09|a-a7f1f82b1d09]] [[#^a-01450b468fc8|a-01450b468fc8]]
- r220 · Raw 1638–1648 · PDF page 56 · book page 34 · b04 · [[#Evidence r220|evidence]] for [[#^a-a7f1f82b1d09|a-a7f1f82b1d09]] [[#^a-01450b468fc8|a-01450b468fc8]]
- r221 · Raw 1652–1661 · PDF page 56 · book page 34 · b05 · [[#Evidence r221|evidence]] for [[#^a-a7f1f82b1d09|a-a7f1f82b1d09]] [[#^a-3feb96feb425|a-3feb96feb425]] [[#^a-01450b468fc8|a-01450b468fc8]]
- r222 · Raw 1665–1667 · PDF page 56 · book page 34 · b06 · [[#Evidence r222|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r223 · Raw 1671–1673 · PDF page 56 · book page 34 · b07 · [[#Evidence r223|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r224 · Raw 1677–1679 · PDF page 56 · book page 34 · b08 · [[#Evidence r224|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r225 · Raw 1683–1685 · PDF page 56 · book page 34 · b09 · [[#Evidence r225|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r226 · Raw 1689–1691 · PDF page 56 · book page 34 · b10 · [[#Evidence r226|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r227 · Raw 1695–1697 · PDF page 56 · book page 34 · b11 · [[#Evidence r227|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r228 · Raw 1701–1703 · PDF page 56 · book page 34 · b12 · [[#Evidence r228|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r229 · Raw 1707–1709 · PDF page 56 · book page 34 · b13 · [[#Evidence r229|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r230 · Raw 1713–1715 · PDF page 56 · book page 34 · b14 · [[#Evidence r230|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r231 · Raw 1719–1723 · PDF page 56 · book page 34 · b15 · [[#Evidence r231|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r232 · Raw 1727–1730 · PDF page 56 · book page 34 · b16 · [[#Evidence r232|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r233 · Raw 1734–1737 · PDF page 56 · book page 34 · b17 · [[#Evidence r233|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r234 · Raw 1741–1743 · PDF page 56 · book page 34 · b18 · [[#Evidence r234|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r235 · Raw 1747–1749 · PDF page 56 · book page 34 · b19 · [[#Evidence r235|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r236 · Raw 1753–1755 · PDF page 56 · book page 34 · b20 · [[#Evidence r236|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r237 · Raw 1759–1761 · PDF page 56 · book page 34 · b21 · [[#Evidence r237|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r238 · Raw 1765–1767 · PDF page 56 · book page 34 · b22 · [[#Evidence r238|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r239 · Raw 1771–1779 · PDF page 56 · book page 34 · b23 · [[#Evidence r239|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r240 · Raw 1783–1785 · PDF page 56 · book page 34 · b24 · [[#Evidence r240|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r241 · Raw 1789–1792 · PDF page 56 · book page 34 · b25 · [[#Evidence r241|evidence]] for [[#^a-3feb96feb425|a-3feb96feb425]] [[#^a-01450b468fc8|a-01450b468fc8]]
- r242 · Raw 1796–1796 · PDF page 56 · book page 34 · visual evidence · [[#Evidence r242|evidence]] for [[#^a-01450b468fc8|a-01450b468fc8]]
- r243 · Raw 1800–1803 · PDF page 57 · book page 35 · b01 · navigation · Running heading or folio retained at its original page.
- r244 · Raw 1807–1817 · PDF page 57 · book page 35 · b02 · [[#Evidence r244|evidence]] for [[#^a-a7f1f82b1d09|a-a7f1f82b1d09]] [[#^a-01450b468fc8|a-01450b468fc8]]
- r245 · Raw 1821–1826 · PDF page 57 · book page 35 · b03 · [[#Evidence r245|evidence]] for [[#^a-be2b383f4769|a-be2b383f4769]]
- r246 · Raw 1830–1834 · PDF page 57 · book page 35 · b04 · [[#Evidence r246|evidence]] for [[#^a-be2b383f4769|a-be2b383f4769]]
- r247 · Raw 1838–1846 · PDF page 57 · book page 35 · b05 · [[#Evidence r247|evidence]] for [[#^a-91b40fee14ea|a-91b40fee14ea]] [[#^a-da138ddcfb30|a-da138ddcfb30]]
- r248 · Raw 1850–1853 · PDF page 57 · book page 35 · b06 · [[#Evidence r248|evidence]] for [[#^a-91b40fee14ea|a-91b40fee14ea]] [[#^a-da138ddcfb30|a-da138ddcfb30]]
- r249 · Raw 1857–1860 · PDF page 57 · book page 35 · b07 · [[#Evidence r249|evidence]] for [[#^a-91b40fee14ea|a-91b40fee14ea]] [[#^a-da138ddcfb30|a-da138ddcfb30]]
- r250 · Raw 1864–1869 · PDF page 57 · book page 35 · b08 · [[#Evidence r250|evidence]] for [[#^a-91b40fee14ea|a-91b40fee14ea]] [[#^a-da138ddcfb30|a-da138ddcfb30]]
- r251 · Raw 1873–1877 · PDF page 57 · book page 35 · b09 · [[#Evidence r251|evidence]] for [[#^a-91b40fee14ea|a-91b40fee14ea]] [[#^a-da138ddcfb30|a-da138ddcfb30]]
- r252 · Raw 1881–1884 · PDF page 57 · book page 35 · b10 · [[#Evidence r252|evidence]] for [[#^a-e8d5175cc2b1|a-e8d5175cc2b1]] [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r253 · Raw 1888–1897 · PDF page 57 · book page 35 · b11 · [[#Evidence r253|evidence]] for [[#^a-2c4ce6b25b7e|a-2c4ce6b25b7e]] [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r254 · Raw 1901–1904 · PDF page 57 · book page 35 · b12 · [[#Evidence r254|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r255 · Raw 1908–1910 · PDF page 57 · book page 35 · b13 · [[#Evidence r255|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r256 · Raw 1914–1916 · PDF page 57 · book page 35 · b14 · [[#Evidence r256|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r257 · Raw 1920–1922 · PDF page 57 · book page 35 · b15 · [[#Evidence r257|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r258 · Raw 1926–1929 · PDF page 57 · book page 35 · b16 · [[#Evidence r258|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r259 · Raw 1933–1935 · PDF page 57 · book page 35 · b17 · [[#Evidence r259|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r260 · Raw 1939–1941 · PDF page 57 · book page 35 · b18 · [[#Evidence r260|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r261 · Raw 1945–1947 · PDF page 57 · book page 35 · b19 · [[#Evidence r261|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r262 · Raw 1951–1954 · PDF page 57 · book page 35 · b20 · [[#Evidence r262|evidence]] for [[#^a-2c4ce6b25b7e|a-2c4ce6b25b7e]] [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r263 · Raw 1958–1958 · PDF page 57 · book page 35 · visual evidence · [[#Evidence r263|evidence]] for [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r264 · Raw 1962–1965 · PDF page 58 · book page 36 · b01 · navigation · Running heading or folio retained at its original page.
- r265 · Raw 1969–1972 · PDF page 58 · book page 36 · b02 · [[#Evidence r265|evidence]] for [[#^a-e8d5175cc2b1|a-e8d5175cc2b1]] [[#^a-79fc76b0a60e|a-79fc76b0a60e]] [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r266 · Raw 1976–1988 · PDF page 58 · book page 36 · b03 · [[#Evidence r266|evidence]] for [[#^a-e8d5175cc2b1|a-e8d5175cc2b1]] [[#^a-79fc76b0a60e|a-79fc76b0a60e]] [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r267 · Raw 1992–2001 · PDF page 58 · book page 36 · b04 · [[#Evidence r267|evidence]] for [[#^a-daf9b8e1a79b|a-daf9b8e1a79b]] [[#^a-1c81ed647b47|a-1c81ed647b47]]
- r268 · Raw 2005–2007 · PDF page 58 · book page 36 · b05 · [[#Evidence r268|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r269 · Raw 2011–2013 · PDF page 58 · book page 36 · b06 · [[#Evidence r269|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r270 · Raw 2017–2019 · PDF page 58 · book page 36 · b07 · [[#Evidence r270|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r271 · Raw 2023–2025 · PDF page 58 · book page 36 · b08 · [[#Evidence r271|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r272 · Raw 2029–2031 · PDF page 58 · book page 36 · b09 · [[#Evidence r272|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r273 · Raw 2035–2037 · PDF page 58 · book page 36 · b10 · [[#Evidence r273|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r274 · Raw 2041–2043 · PDF page 58 · book page 36 · b11 · [[#Evidence r274|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r275 · Raw 2047–2049 · PDF page 58 · book page 36 · b12 · [[#Evidence r275|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r276 · Raw 2053–2059 · PDF page 58 · book page 36 · b13 · [[#Evidence r276|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r277 · Raw 2063–2065 · PDF page 58 · book page 36 · b14 · [[#Evidence r277|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r278 · Raw 2069–2073 · PDF page 58 · book page 36 · b15 · [[#Evidence r278|evidence]] for [[#^a-daf9b8e1a79b|a-daf9b8e1a79b]] [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r279 · Raw 2077–2084 · PDF page 58 · book page 36 · b16 · [[#Evidence r279|evidence]] for [[#^a-6e528657a5e1|a-6e528657a5e1]]
- r280 · Raw 2088–2088 · PDF page 58 · book page 36 · visual evidence · [[#Evidence r280|evidence]] for [[#^a-9a6622c1dec0|a-9a6622c1dec0]]
- r281 · Raw 2092–2095 · PDF page 59 · book page 37 · b01 · navigation · Running heading or folio retained at its original page.
- r282 · Raw 2099–2102 · PDF page 59 · book page 37 · b02 · [[#Evidence r282|evidence]] for [[#^a-0fc767e0295e|a-0fc767e0295e]]
- r283 · Raw 2106–2115 · PDF page 59 · book page 37 · b03 · [[#Evidence r283|evidence]] for [[#^a-0fc767e0295e|a-0fc767e0295e]] [[#^a-2c250219fa31|a-2c250219fa31]]
- r284 · Raw 2119–2122 · PDF page 59 · book page 37 · b04 · [[#Evidence r284|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r285 · Raw 2126–2128 · PDF page 59 · book page 37 · b05 · [[#Evidence r285|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r286 · Raw 2132–2136 · PDF page 59 · book page 37 · b06 · [[#Evidence r286|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r287 · Raw 2140–2144 · PDF page 59 · book page 37 · b07 · [[#Evidence r287|evidence]] for [[#^a-0fc767e0295e|a-0fc767e0295e]] [[#^a-2c250219fa31|a-2c250219fa31]]
- r288 · Raw 2148–2150 · PDF page 59 · book page 37 · b08 · [[#Evidence r288|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]] [[#^a-53a28d876d7f|a-53a28d876d7f]]
- r289 · Raw 2154–2158 · PDF page 59 · book page 37 · b09 · [[#Evidence r289|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]] [[#^a-53a28d876d7f|a-53a28d876d7f]]
- r290 · Raw 2162–2166 · PDF page 59 · book page 37 · b10 · [[#Evidence r290|evidence]] for [[#^a-0fc767e0295e|a-0fc767e0295e]] [[#^a-26d5985d6f92|a-26d5985d6f92]] [[#^a-2c250219fa31|a-2c250219fa31]]
- r291 · Raw 2170–2173 · PDF page 59 · book page 37 · b11 · [[#Evidence r291|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r292 · Raw 2177–2179 · PDF page 59 · book page 37 · b12 · [[#Evidence r292|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r293 · Raw 2183–2185 · PDF page 59 · book page 37 · b13 · [[#Evidence r293|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r294 · Raw 2189–2191 · PDF page 59 · book page 37 · b14 · [[#Evidence r294|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r295 · Raw 2195–2197 · PDF page 59 · book page 37 · b15 · [[#Evidence r295|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r296 · Raw 2201–2204 · PDF page 59 · book page 37 · b16 · [[#Evidence r296|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r297 · Raw 2208–2210 · PDF page 59 · book page 37 · b17 · [[#Evidence r297|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r298 · Raw 2214–2218 · PDF page 59 · book page 37 · b18 · [[#Evidence r298|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r299 · Raw 2222–2224 · PDF page 59 · book page 37 · b19 · [[#Evidence r299|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r300 · Raw 2228–2230 · PDF page 59 · book page 37 · b20 · [[#Evidence r300|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r301 · Raw 2234–2236 · PDF page 59 · book page 37 · b21 · [[#Evidence r301|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r302 · Raw 2240–2248 · PDF page 59 · book page 37 · b22 · [[#Evidence r302|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r303 · Raw 2252–2260 · PDF page 59 · book page 37 · b23 · [[#Evidence r303|evidence]] for [[#^a-26d5985d6f92|a-26d5985d6f92]] [[#^a-2c250219fa31|a-2c250219fa31]]
- r304 · Raw 2264–2266 · PDF page 59 · book page 37 · b24 · [[#Evidence r304|evidence]] for [[#^a-da13329c3fd0|a-da13329c3fd0]]
- r305 · Raw 2270–2270 · PDF page 59 · book page 37 · visual evidence · [[#Evidence r305|evidence]] for [[#^a-2c250219fa31|a-2c250219fa31]]
- r306 · Raw 2274–2277 · PDF page 60 · book page 38 · b01 · navigation · Running heading or folio retained at its original page.
- r307 · Raw 2281–2283 · PDF page 60 · book page 38 · b02 · [[#Evidence r307|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r308 · Raw 2287–2289 · PDF page 60 · book page 38 · b03 · [[#Evidence r308|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r309 · Raw 2293–2295 · PDF page 60 · book page 38 · b04 · [[#Evidence r309|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r310 · Raw 2299–2301 · PDF page 60 · book page 38 · b05 · [[#Evidence r310|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r311 · Raw 2305–2307 · PDF page 60 · book page 38 · b06 · [[#Evidence r311|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r312 · Raw 2311–2313 · PDF page 60 · book page 38 · b07 · [[#Evidence r312|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r313 · Raw 2317–2320 · PDF page 60 · book page 38 · b08 · [[#Evidence r313|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r314 · Raw 2324–2326 · PDF page 60 · book page 38 · b09 · [[#Evidence r314|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r315 · Raw 2330–2332 · PDF page 60 · book page 38 · b10 · [[#Evidence r315|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r316 · Raw 2336–2338 · PDF page 60 · book page 38 · b11 · [[#Evidence r316|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r317 · Raw 2342–2344 · PDF page 60 · book page 38 · b12 · [[#Evidence r317|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r318 · Raw 2348–2350 · PDF page 60 · book page 38 · b13 · [[#Evidence r318|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r319 · Raw 2354–2356 · PDF page 60 · book page 38 · b14 · [[#Evidence r319|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r320 · Raw 2360–2362 · PDF page 60 · book page 38 · b15 · [[#Evidence r320|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r321 · Raw 2366–2372 · PDF page 60 · book page 38 · b16 · [[#Evidence r321|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r322 · Raw 2376–2378 · PDF page 60 · book page 38 · b17 · [[#Evidence r322|evidence]] for [[#^a-10267bd82331|a-10267bd82331]]
- r323 · Raw 2382–2385 · PDF page 60 · book page 38 · b18 · [[#Evidence r323|evidence]] for [[#^a-26d5985d6f92|a-26d5985d6f92]] [[#^a-10267bd82331|a-10267bd82331]]
- r324 · Raw 2389–2391 · PDF page 60 · book page 38 · b19 · [[#Evidence r324|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r325 · Raw 2395–2400 · PDF page 60 · book page 38 · b20 · [[#Evidence r325|evidence]] for [[#^a-26d5985d6f92|a-26d5985d6f92]] [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r326 · Raw 2404–2406 · PDF page 60 · book page 38 · b21 · [[#Evidence r326|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r327 · Raw 2410–2413 · PDF page 60 · book page 38 · b22 · [[#Evidence r327|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r328 · Raw 2417–2419 · PDF page 60 · book page 38 · b23 · [[#Evidence r328|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r329 · Raw 2423–2425 · PDF page 60 · book page 38 · b24 · [[#Evidence r329|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r330 · Raw 2429–2431 · PDF page 60 · book page 38 · b25 · [[#Evidence r330|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r331 · Raw 2435–2437 · PDF page 60 · book page 38 · b26 · [[#Evidence r331|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r332 · Raw 2441–2443 · PDF page 60 · book page 38 · b27 · [[#Evidence r332|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r333 · Raw 2447–2454 · PDF page 60 · book page 38 · b28 · [[#Evidence r333|evidence]] for [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r334 · Raw 2458–2458 · PDF page 60 · book page 38 · visual evidence · [[#Evidence r334|evidence]] for [[#^a-10267bd82331|a-10267bd82331]] [[#^a-43b606b3dab9|a-43b606b3dab9]]
- r335 · Raw 2462–2465 · PDF page 61 · book page 39 · b01 · navigation · Running heading or folio retained at its original page.
- r336 · Raw 2469–2471 · PDF page 61 · book page 39 · b02 · [[#Evidence r336|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r337 · Raw 2475–2477 · PDF page 61 · book page 39 · b03 · [[#Evidence r337|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r338 · Raw 2481–2486 · PDF page 61 · book page 39 · b04 · [[#Evidence r338|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r339 · Raw 2490–2492 · PDF page 61 · book page 39 · b05 · [[#Evidence r339|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r340 · Raw 2496–2498 · PDF page 61 · book page 39 · b06 · [[#Evidence r340|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r341 · Raw 2502–2504 · PDF page 61 · book page 39 · b07 · [[#Evidence r341|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r342 · Raw 2508–2510 · PDF page 61 · book page 39 · b08 · [[#Evidence r342|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r343 · Raw 2514–2516 · PDF page 61 · book page 39 · b09 · [[#Evidence r343|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r344 · Raw 2520–2522 · PDF page 61 · book page 39 · b10 · [[#Evidence r344|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r345 · Raw 2526–2528 · PDF page 61 · book page 39 · b11 · [[#Evidence r345|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r346 · Raw 2532–2534 · PDF page 61 · book page 39 · b12 · [[#Evidence r346|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r347 · Raw 2538–2540 · PDF page 61 · book page 39 · b13 · [[#Evidence r347|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r348 · Raw 2544–2546 · PDF page 61 · book page 39 · b14 · [[#Evidence r348|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r349 · Raw 2550–2552 · PDF page 61 · book page 39 · b15 · [[#Evidence r349|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r350 · Raw 2556–2558 · PDF page 61 · book page 39 · b16 · [[#Evidence r350|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r351 · Raw 2562–2564 · PDF page 61 · book page 39 · b17 · [[#Evidence r351|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r352 · Raw 2568–2570 · PDF page 61 · book page 39 · b18 · [[#Evidence r352|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r353 · Raw 2574–2576 · PDF page 61 · book page 39 · b19 · [[#Evidence r353|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r354 · Raw 2580–2582 · PDF page 61 · book page 39 · b20 · [[#Evidence r354|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r355 · Raw 2586–2591 · PDF page 61 · book page 39 · b21 · [[#Evidence r355|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r356 · Raw 2595–2599 · PDF page 61 · book page 39 · b22 · [[#Evidence r356|evidence]] for [[#^a-26d5985d6f92|a-26d5985d6f92]] [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r357 · Raw 2603–2605 · PDF page 61 · book page 39 · b23 · [[#Evidence r357|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r358 · Raw 2609–2611 · PDF page 61 · book page 39 · b24 · [[#Evidence r358|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r359 · Raw 2615–2617 · PDF page 61 · book page 39 · b25 · [[#Evidence r359|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r360 · Raw 2621–2624 · PDF page 61 · book page 39 · b26 · [[#Evidence r360|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r361 · Raw 2628–2630 · PDF page 61 · book page 39 · b27 · [[#Evidence r361|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r362 · Raw 2634–2636 · PDF page 61 · book page 39 · b28 · [[#Evidence r362|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r363 · Raw 2640–2642 · PDF page 61 · book page 39 · b29 · [[#Evidence r363|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r364 · Raw 2646–2648 · PDF page 61 · book page 39 · b30 · [[#Evidence r364|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r365 · Raw 2652–2654 · PDF page 61 · book page 39 · b31 · [[#Evidence r365|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r366 · Raw 2658–2662 · PDF page 61 · book page 39 · b32 · [[#Evidence r366|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r367 · Raw 2666–2668 · PDF page 61 · book page 39 · b33 · [[#Evidence r367|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r368 · Raw 2672–2674 · PDF page 61 · book page 39 · b34 · [[#Evidence r368|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r369 · Raw 2678–2680 · PDF page 61 · book page 39 · b35 · [[#Evidence r369|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r370 · Raw 2684–2686 · PDF page 61 · book page 39 · b36 · [[#Evidence r370|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r371 · Raw 2690–2692 · PDF page 61 · book page 39 · b37 · [[#Evidence r371|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r372 · Raw 2696–2698 · PDF page 61 · book page 39 · b38 · [[#Evidence r372|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r373 · Raw 2702–2704 · PDF page 61 · book page 39 · b39 · [[#Evidence r373|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r374 · Raw 2708–2710 · PDF page 61 · book page 39 · b40 · [[#Evidence r374|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r375 · Raw 2714–2716 · PDF page 61 · book page 39 · b41 · [[#Evidence r375|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r376 · Raw 2720–2723 · PDF page 61 · book page 39 · b42 · [[#Evidence r376|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r377 · Raw 2727–2729 · PDF page 61 · book page 39 · b43 · [[#Evidence r377|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r378 · Raw 2733–2735 · PDF page 61 · book page 39 · b44 · [[#Evidence r378|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r379 · Raw 2739–2742 · PDF page 61 · book page 39 · b45 · [[#Evidence r379|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r380 · Raw 2746–2749 · PDF page 61 · book page 39 · b46 · [[#Evidence r380|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r381 · Raw 2753–2755 · PDF page 61 · book page 39 · b47 · [[#Evidence r381|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r382 · Raw 2759–2763 · PDF page 61 · book page 39 · b48 · [[#Evidence r382|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r383 · Raw 2767–2769 · PDF page 61 · book page 39 · b49 · [[#Evidence r383|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r384 · Raw 2773–2775 · PDF page 61 · book page 39 · b50 · [[#Evidence r384|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r385 · Raw 2779–2781 · PDF page 61 · book page 39 · b51 · [[#Evidence r385|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r386 · Raw 2785–2787 · PDF page 61 · book page 39 · b52 · [[#Evidence r386|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r387 · Raw 2791–2793 · PDF page 61 · book page 39 · b53 · [[#Evidence r387|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r388 · Raw 2797–2799 · PDF page 61 · book page 39 · b54 · [[#Evidence r388|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r389 · Raw 2803–2805 · PDF page 61 · book page 39 · b55 · [[#Evidence r389|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r390 · Raw 2809–2811 · PDF page 61 · book page 39 · b56 · [[#Evidence r390|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r391 · Raw 2815–2817 · PDF page 61 · book page 39 · b57 · [[#Evidence r391|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r392 · Raw 2821–2823 · PDF page 61 · book page 39 · b58 · [[#Evidence r392|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r393 · Raw 2827–2829 · PDF page 61 · book page 39 · b59 · [[#Evidence r393|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r394 · Raw 2833–2835 · PDF page 61 · book page 39 · b60 · [[#Evidence r394|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r395 · Raw 2839–2841 · PDF page 61 · book page 39 · b61 · [[#Evidence r395|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r396 · Raw 2845–2847 · PDF page 61 · book page 39 · b62 · [[#Evidence r396|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r397 · Raw 2851–2853 · PDF page 61 · book page 39 · b63 · [[#Evidence r397|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r398 · Raw 2857–2859 · PDF page 61 · book page 39 · b64 · [[#Evidence r398|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r399 · Raw 2863–2865 · PDF page 61 · book page 39 · b65 · [[#Evidence r399|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r400 · Raw 2869–2871 · PDF page 61 · book page 39 · b66 · [[#Evidence r400|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r401 · Raw 2875–2877 · PDF page 61 · book page 39 · b67 · [[#Evidence r401|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r402 · Raw 2881–2886 · PDF page 61 · book page 39 · b68 · [[#Evidence r402|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r403 · Raw 2890–2893 · PDF page 61 · book page 39 · b69 · [[#Evidence r403|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r404 · Raw 2897–2899 · PDF page 61 · book page 39 · b70 · [[#Evidence r404|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r405 · Raw 2903–2905 · PDF page 61 · book page 39 · b71 · [[#Evidence r405|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r406 · Raw 2909–2911 · PDF page 61 · book page 39 · b72 · [[#Evidence r406|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r407 · Raw 2915–2917 · PDF page 61 · book page 39 · b73 · [[#Evidence r407|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r408 · Raw 2921–2923 · PDF page 61 · book page 39 · b74 · [[#Evidence r408|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r409 · Raw 2927–2929 · PDF page 61 · book page 39 · b75 · [[#Evidence r409|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r410 · Raw 2933–2935 · PDF page 61 · book page 39 · b76 · [[#Evidence r410|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r411 · Raw 2939–2939 · PDF page 61 · book page 39 · visual evidence · [[#Evidence r411|evidence]] for [[#^a-3e7bb902eec5|a-3e7bb902eec5]]
- r412 · Raw 2943–2946 · PDF page 62 · book page 40 · b01 · navigation · Running heading or folio retained at its original page.
- r413 · Raw 2950–2952 · PDF page 62 · book page 40 · b02 · [[#Evidence r413|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r414 · Raw 2956–2958 · PDF page 62 · book page 40 · b03 · [[#Evidence r414|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r415 · Raw 2962–2964 · PDF page 62 · book page 40 · b04 · [[#Evidence r415|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r416 · Raw 2968–2971 · PDF page 62 · book page 40 · b05 · [[#Evidence r416|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r417 · Raw 2975–2977 · PDF page 62 · book page 40 · b06 · [[#Evidence r417|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r418 · Raw 2981–2983 · PDF page 62 · book page 40 · b07 · [[#Evidence r418|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r419 · Raw 2987–2989 · PDF page 62 · book page 40 · b08 · [[#Evidence r419|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r420 · Raw 2993–2995 · PDF page 62 · book page 40 · b09 · [[#Evidence r420|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r421 · Raw 2999–3002 · PDF page 62 · book page 40 · b10 · [[#Evidence r421|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r422 · Raw 3006–3008 · PDF page 62 · book page 40 · b11 · [[#Evidence r422|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r423 · Raw 3012–3016 · PDF page 62 · book page 40 · b12 · [[#Evidence r423|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r424 · Raw 3020–3022 · PDF page 62 · book page 40 · b13 · [[#Evidence r424|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r425 · Raw 3026–3029 · PDF page 62 · book page 40 · b14 · [[#Evidence r425|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r426 · Raw 3033–3035 · PDF page 62 · book page 40 · b15 · [[#Evidence r426|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r427 · Raw 3039–3044 · PDF page 62 · book page 40 · b16 · [[#Evidence r427|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r428 · Raw 3048–3052 · PDF page 62 · book page 40 · b17 · [[#Evidence r428|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r429 · Raw 3056–3058 · PDF page 62 · book page 40 · b18 · [[#Evidence r429|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r430 · Raw 3062–3064 · PDF page 62 · book page 40 · b19 · [[#Evidence r430|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r431 · Raw 3068–3070 · PDF page 62 · book page 40 · b20 · [[#Evidence r431|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r432 · Raw 3074–3076 · PDF page 62 · book page 40 · b21 · [[#Evidence r432|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r433 · Raw 3080–3082 · PDF page 62 · book page 40 · b22 · [[#Evidence r433|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r434 · Raw 3086–3089 · PDF page 62 · book page 40 · b23 · [[#Evidence r434|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r435 · Raw 3093–3095 · PDF page 62 · book page 40 · b24 · [[#Evidence r435|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r436 · Raw 3099–3101 · PDF page 62 · book page 40 · b25 · [[#Evidence r436|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r437 · Raw 3105–3107 · PDF page 62 · book page 40 · b26 · [[#Evidence r437|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r438 · Raw 3111–3113 · PDF page 62 · book page 40 · b27 · [[#Evidence r438|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r439 · Raw 3117–3119 · PDF page 62 · book page 40 · b28 · [[#Evidence r439|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r440 · Raw 3123–3126 · PDF page 62 · book page 40 · b29 · [[#Evidence r440|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r441 · Raw 3130–3133 · PDF page 62 · book page 40 · b30 · [[#Evidence r441|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r442 · Raw 3137–3139 · PDF page 62 · book page 40 · b31 · [[#Evidence r442|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r443 · Raw 3143–3145 · PDF page 62 · book page 40 · b32 · [[#Evidence r443|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r444 · Raw 3149–3151 · PDF page 62 · book page 40 · b33 · [[#Evidence r444|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r445 · Raw 3155–3157 · PDF page 62 · book page 40 · b34 · [[#Evidence r445|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r446 · Raw 3161–3164 · PDF page 62 · book page 40 · b35 · [[#Evidence r446|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r447 · Raw 3168–3171 · PDF page 62 · book page 40 · b36 · [[#Evidence r447|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r448 · Raw 3175–3177 · PDF page 62 · book page 40 · b37 · [[#Evidence r448|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r449 · Raw 3181–3185 · PDF page 62 · book page 40 · b38 · [[#Evidence r449|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r450 · Raw 3189–3191 · PDF page 62 · book page 40 · b39 · [[#Evidence r450|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r451 · Raw 3195–3199 · PDF page 62 · book page 40 · b40 · [[#Evidence r451|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r452 · Raw 3203–3206 · PDF page 62 · book page 40 · b41 · [[#Evidence r452|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r453 · Raw 3210–3213 · PDF page 62 · book page 40 · b42 · [[#Evidence r453|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r454 · Raw 3217–3219 · PDF page 62 · book page 40 · b43 · [[#Evidence r454|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r455 · Raw 3223–3225 · PDF page 62 · book page 40 · b44 · [[#Evidence r455|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r456 · Raw 3229–3231 · PDF page 62 · book page 40 · b45 · [[#Evidence r456|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r457 · Raw 3235–3237 · PDF page 62 · book page 40 · b46 · [[#Evidence r457|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r458 · Raw 3241–3246 · PDF page 62 · book page 40 · b47 · [[#Evidence r458|evidence]] for [[#^a-26d5985d6f92|a-26d5985d6f92]] [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r459 · Raw 3250–3258 · PDF page 62 · book page 40 · b48 · [[#Evidence r459|evidence]] for [[#^a-26d5985d6f92|a-26d5985d6f92]] [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r460 · Raw 3262–3262 · PDF page 62 · book page 40 · visual evidence · [[#Evidence r460|evidence]] for [[#^a-d161fcbf9ce2|a-d161fcbf9ce2]]
- r461 · Raw 3266–3269 · PDF page 63 · book page 41 · b01 · navigation · Running heading or folio retained at its original page.
- r462 · Raw 3273–3276 · PDF page 63 · book page 41 · b02 · [[#Evidence r462|evidence]] for [[#^a-7fce6a568e03|a-7fce6a568e03]]
- r463 · Raw 3280–3289 · PDF page 63 · book page 41 · b03 · [[#Evidence r463|evidence]] for [[#^a-7fce6a568e03|a-7fce6a568e03]]
- r464 · Raw 3293–3306 · PDF page 63 · book page 41 · b04 · [[#Evidence r464|evidence]] for [[#^a-7fce6a568e03|a-7fce6a568e03]]
- r465 · Raw 3310–3315 · PDF page 63 · book page 41 · b05 · [[#Evidence r465|evidence]] for [[#^a-7fce6a568e03|a-7fce6a568e03]]
- r466 · Raw 3319–3326 · PDF page 63 · book page 41 · b06 · [[#Evidence r466|evidence]] for [[#^a-0927246d756b|a-0927246d756b]]
- r467 · Raw 3330–3332 · PDF page 63 · book page 41 · b07 · [[#Evidence r467|evidence]] for [[#^a-4ac12ae2017a|a-4ac12ae2017a]]
- r468 · Raw 3336–3346 · PDF page 63 · book page 41 · b08 · [[#Evidence r468|evidence]] for [[#^a-0927246d756b|a-0927246d756b]] [[#^a-4ac12ae2017a|a-4ac12ae2017a]]
- r469 · Raw 3350–3350 · PDF page 63 · book page 41 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r470 · Raw 3354–3357 · PDF page 64 · book page 42 · b01 · navigation · Running heading or folio retained at its original page.
- r471 · Raw 3361–3364 · PDF page 64 · book page 42 · b02 · navigation · Original section or chapter heading.
- r472 · Raw 3368–3370 · PDF page 64 · book page 42 · b03 · [[#Evidence r472|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r473 · Raw 3374–3381 · PDF page 64 · book page 42 · b04 · [[#Evidence r473|evidence]] for [[#^a-3f5d48d460e4|a-3f5d48d460e4]] [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r474 · Raw 3385–3393 · PDF page 64 · book page 42 · b05 · [[#Evidence r474|evidence]] for [[#^a-59f550baf6fe|a-59f550baf6fe]] [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r475 · Raw 3397–3407 · PDF page 64 · book page 42 · b06 · [[#Evidence r475|evidence]] for [[#^a-59f550baf6fe|a-59f550baf6fe]] [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r476 · Raw 3411–3413 · PDF page 64 · book page 42 · b07 · [[#Evidence r476|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r477 · Raw 3417–3419 · PDF page 64 · book page 42 · b08 · [[#Evidence r477|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r478 · Raw 3423–3425 · PDF page 64 · book page 42 · b09 · [[#Evidence r478|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r479 · Raw 3429–3431 · PDF page 64 · book page 42 · b10 · [[#Evidence r479|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r480 · Raw 3435–3438 · PDF page 64 · book page 42 · b11 · [[#Evidence r480|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r481 · Raw 3442–3444 · PDF page 64 · book page 42 · b12 · [[#Evidence r481|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r482 · Raw 3448–3450 · PDF page 64 · book page 42 · b13 · [[#Evidence r482|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r483 · Raw 3454–3456 · PDF page 64 · book page 42 · b14 · [[#Evidence r483|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r484 · Raw 3460–3462 · PDF page 64 · book page 42 · b15 · [[#Evidence r484|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r485 · Raw 3466–3468 · PDF page 64 · book page 42 · b16 · [[#Evidence r485|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r486 · Raw 3472–3474 · PDF page 64 · book page 42 · b17 · [[#Evidence r486|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r487 · Raw 3478–3480 · PDF page 64 · book page 42 · b18 · [[#Evidence r487|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r488 · Raw 3484–3488 · PDF page 64 · book page 42 · b19 · [[#Evidence r488|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r489 · Raw 3492–3494 · PDF page 64 · book page 42 · b20 · [[#Evidence r489|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r490 · Raw 3498–3500 · PDF page 64 · book page 42 · b21 · [[#Evidence r490|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r491 · Raw 3504–3516 · PDF page 64 · book page 42 · b22 · [[#Evidence r491|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r492 · Raw 3520–3524 · PDF page 64 · book page 42 · b23 · [[#Evidence r492|evidence]] for [[#^a-59f550baf6fe|a-59f550baf6fe]] [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r493 · Raw 3528–3528 · PDF page 64 · book page 42 · visual evidence · [[#Evidence r493|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r494 · Raw 3532–3535 · PDF page 65 · book page 43 · b01 · navigation · Running heading or folio retained at its original page.
- r495 · Raw 3539–3544 · PDF page 65 · book page 43 · b02 · [[#Evidence r495|evidence]] for [[#^a-59f550baf6fe|a-59f550baf6fe]] [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r496 · Raw 3548–3555 · PDF page 65 · book page 43 · b03 · [[#Evidence r496|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r497 · Raw 3559–3563 · PDF page 65 · book page 43 · b04 · [[#Evidence r497|evidence]] for [[#^a-18a6d47e4882|a-18a6d47e4882]]
- r498 · Raw 3567–3575 · PDF page 65 · book page 43 · b05 · [[#Evidence r498|evidence]] for [[#^a-078d71822e0c|a-078d71822e0c]] [[#^a-c8c14976c6bf|a-c8c14976c6bf]]
- r499 · Raw 3579–3588 · PDF page 65 · book page 43 · b06 · [[#Evidence r499|evidence]] for [[#^a-078d71822e0c|a-078d71822e0c]] [[#^a-c8c14976c6bf|a-c8c14976c6bf]]
- r500 · Raw 3592–3602 · PDF page 65 · book page 43 · b07 · [[#Evidence r500|evidence]] for [[#^a-437acef5e0eb|a-437acef5e0eb]]
- r501 · Raw 3606–3613 · PDF page 65 · book page 43 · b08 · [[#Evidence r501|evidence]] for [[#^a-437acef5e0eb|a-437acef5e0eb]]
- r502 · Raw 3617–3617 · PDF page 65 · book page 43 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r503 · Raw 3621–3624 · PDF page 66 · book page 44 · b01 · navigation · Running heading or folio retained at its original page.
- r504 · Raw 3628–3630 · PDF page 66 · book page 44 · b02 · [[#Evidence r504|evidence]] for [[#^a-9bf7e011cbfc|a-9bf7e011cbfc]]
- r505 · Raw 3634–3639 · PDF page 66 · book page 44 · b03 · [[#Evidence r505|evidence]] for [[#^a-c5ea565fd191|a-c5ea565fd191]] [[#^a-9bf7e011cbfc|a-9bf7e011cbfc]]
- r506 · Raw 3643–3645 · PDF page 66 · book page 44 · b04 · navigation · Original section or chapter heading.
- r507 · Raw 3649–3657 · PDF page 66 · book page 44 · b05 · [[#Evidence r507|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r508 · Raw 3661–3665 · PDF page 66 · book page 44 · b06 · [[#Evidence r508|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r509 · Raw 3669–3678 · PDF page 66 · book page 44 · b07 · [[#Evidence r509|evidence]] for [[#^a-01c64f242b9b|a-01c64f242b9b]]
- r510 · Raw 3682–3689 · PDF page 66 · book page 44 · b08 · [[#Evidence r510|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r511 · Raw 3693–3697 · PDF page 66 · book page 44 · b09 · [[#Evidence r511|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r512 · Raw 3701–3704 · PDF page 66 · book page 44 · b10 · [[#Evidence r512|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r513 · Raw 3708–3714 · PDF page 66 · book page 44 · b11 · [[#Evidence r513|evidence]] for [[#^a-1c445a4eb25e|a-1c445a4eb25e]]
- r514 · Raw 3718–3724 · PDF page 66 · book page 44 · b12 · [[#Evidence r514|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r515 · Raw 3728–3728 · PDF page 66 · book page 44 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r516 · Raw 3732–3735 · PDF page 67 · book page 45 · b01 · navigation · Running heading or folio retained at its original page.
- r517 · Raw 3739–3744 · PDF page 67 · book page 45 · b02 · [[#Evidence r517|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r518 · Raw 3748–3751 · PDF page 67 · book page 45 · b03 · [[#Evidence r518|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r519 · Raw 3755–3769 · PDF page 67 · book page 45 · b04 · [[#Evidence r519|evidence]] for [[#^a-2fef53452dcb|a-2fef53452dcb]]
- r520 · Raw 3773–3783 · PDF page 67 · book page 45 · b05 · [[#Evidence r520|evidence]] for [[#^a-078d71822e0c|a-078d71822e0c]] [[#^a-437acef5e0eb|a-437acef5e0eb]]
- r521 · Raw 3787–3799 · PDF page 67 · book page 45 · b06 · [[#Evidence r521|evidence]] for [[#^a-bef56ec559dd|a-bef56ec559dd]]
- r522 · Raw 3803–3803 · PDF page 67 · book page 45 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r523 · Raw 3807–3807 · PDF page 68 · book page 46 · visual evidence · metadata · The original rendered page was visually verified as blank.
- s01 · Structured 3–3 · Multi-armed Bandits · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Multi-armed Bandits · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 45 · book page 23 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=45|PDF page 45]]

> ````text
> Part I: Tabular Solution Methods
> ````

### Evidence r02

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 45 · book page 23 · b02 · lines 11–19 · [[AI Engineer - Attachments/RLbook2020.pdf#page=45|PDF page 45]]

> ````text
> In this part of the book we describe almost all the core ideas of reinforcement learning
> algorithms in their simplest forms: that in which the state and action spaces are small
> enough for the approximate value functions to be represented as arrays, or tables. In
> this case, the methods can often ﬁnd exact solutions, that is, they can often ﬁnd exactly
> the optimal value function and the optimal policy. This contrasts with the approximate
> methods described in the next part of the book, which only ﬁnd approximate solutions,
> but which in return can be applied e↵ectively to much larger problems.
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 45 · book page 23 · b03 · lines 23–29 · [[AI Engineer - Attachments/RLbook2020.pdf#page=45|PDF page 45]]

> ````text
> The ﬁrst chapter of this part of the book describes solution methods for the special
> case of the reinforcement learning problem in which there is only a single state, called
> bandit problems. The second chapter describes the general problem formulation that we
> treat throughout the rest of the book—ﬁnite Markov decision processes—and its main
> ideas including Bellman equations and value functions.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 45 · book page 23 · b04 · lines 33–43 · [[AI Engineer - Attachments/RLbook2020.pdf#page=45|PDF page 45]]

> ````text
> The next three chapters describe three fundamental classes of methods for solving ﬁnite
> Markov decision problems: dynamic programming, Monte Carlo methods, and temporal-
> di↵erence learning. Each class of methods has its strengths and weaknesses. Dynamic
> programming methods are well developed mathematically, but require a complete and
> accurate model of the environment. Monte Carlo methods don’t require a model and are
> conceptually simple, but are not well suited for step-by-step incremental computation.
> Finally, temporal-di↵erence methods require no model and are fully incremental, but are
> more complex to analyze. The methods also di↵er in several ways with respect to their
> eﬃciency and speed of convergence.
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 45 · book page 23 · b05 · lines 47–55 · [[AI Engineer - Attachments/RLbook2020.pdf#page=45|PDF page 45]]

> ````text
> The remaining two chapters describe how these three classes of methods can be
> combined to obtain the best features of each of them. In one chapter we describe how
> the strengths of Monte Carlo methods can be combined with the strengths of temporal-
> di↵erence methods via multi-step bootstrapping methods. In the ﬁnal chapter of this part
> of the book we show how temporal-di↵erence learning methods can be combined with
> model learning and planning methods (such as dynamic programming) for a complete
> and uniﬁed solution to the tabular reinforcement learning problem.
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 45 · book page 23 · visual evidence · lines 59–59 · [[AI Engineer - Attachments/RLbook2020.pdf#page=45|PDF page 45]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=45|View original page]]

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 47 · book page 25 · b01 · lines 67–69 · [[AI Engineer - Attachments/RLbook2020.pdf#page=47|PDF page 47]]

> ````text
> Chapter 2
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 47 · book page 25 · b03 · lines 79–92 · [[AI Engineer - Attachments/RLbook2020.pdf#page=47|PDF page 47]]

> ````text
> The most important feature distinguishing reinforcement learning from other types of
> learning is that it uses training information that evaluates the actions taken rather
> than instructs by giving correct actions.
> This is what creates the need for active
> exploration, for an explicit search for good behavior. Purely evaluative feedback indicates
> how good the action taken was, but not whether it was the best or the worst action
> possible. Purely instructive feedback, on the other hand, indicates the correct action to
> take, independently of the action actually taken. This kind of feedback is the basis of
> supervised learning, which includes large parts of pattern classiﬁcation, artiﬁcial neural
> networks, and system identiﬁcation. In their pure forms, these two kinds of feedback
> are quite distinct: evaluative feedback depends entirely on the action taken, whereas
> instructive feedback is independent of the action taken.
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 47 · book page 25 · b04 · lines 96–100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=47|PDF page 47]]

> ````text
> In this chapter we study the evaluative aspect of reinforcement learning in a simpliﬁed
> setting, one that does not involve learning to act in more than one situation. This
> nonassociative setting is the one in which most prior work involving evaluative feedback
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 47 · book page 25 · b05 · lines 104–108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=47|PDF page 47]]

> ````text
> has been done, and it avoids much of the complexity of the full reinforcement learning
> problem. Studying this case enables us to see most clearly how evaluative feedback di↵ers
> from, and yet can be combined with, instructive feedback.
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 47 · book page 25 · b06 · lines 112–119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=47|PDF page 47]]

> ````text
> The particular nonassociative, evaluative feedback problem that we explore is a simple
> version of the k-armed bandit problem. We use this problem to introduce a number
> of basic learning methods which we extend in later chapters to apply to the full rein-
> forcement learning problem. At the end of this chapter, we take a step closer to the full
> reinforcement learning problem by discussing what happens when the bandit problem
> becomes associative, that is, when the best action depends on the situation.
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 47 · book page 25 · b07 · lines 123–126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=47|PDF page 47]]

> ````text
> 2.1
> A k-armed Bandit Problem
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 47 · book page 25 · b08 · lines 130–134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=47|PDF page 47]]

> ````text
> Consider the following learning problem. You are faced repeatedly with a choice among
> k di↵erent options, or actions. After each choice you receive a numerical reward chosen
> from a stationary probability distribution that depends on the action you selected. Your
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 48 · book page 26 · b02 · lines 145–148 · [[AI Engineer - Attachments/RLbook2020.pdf#page=48|PDF page 48]]

> ````text
> objective is to maximize the expected total reward over some time period, for example,
> over 1000 action selections, or time steps.
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 48 · book page 26 · b03 · lines 152–163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=48|PDF page 48]]

> ````text
> This is the original form of the k-armed bandit problem, so named by analogy to a slot
> machine, or “one-armed bandit,” except that it has k levers instead of one. Each action
> selection is like a play of one of the slot machine’s levers, and the rewards are the payo↵s
> for hitting the jackpot. Through repeated action selections you are to maximize your
> winnings by concentrating your actions on the best levers. Another analogy is that of
> a doctor choosing between experimental treatments for a series of seriously ill patients.
> Each action is the selection of a treatment, and each reward is the survival or well-being
> of the patient. Today the term “bandit problem” is sometimes used for a generalization
> of the problem described above, but in this book we use it to refer just to this simple
> case.
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 48 · book page 26 · b04 · lines 167–172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=48|PDF page 48]]

> ````text
> In our k-armed bandit problem, each of the k actions has an expected or mean reward
> given that that action is selected; let us call this the value of that action. We denote the
> action selected on time step t as At, and the corresponding reward as Rt. The value then
> of an arbitrary action a, denoted q⇤(a), is the expected reward given that a is selected:
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 48 · book page 26 · b05 · lines 176–178 · [[AI Engineer - Attachments/RLbook2020.pdf#page=48|PDF page 48]]

> ````text
> q⇤(a) .= E[Rt | At =a] .
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 48 · book page 26 · b06 · lines 182–188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=48|PDF page 48]]

> ````text
> If you knew the value of each action, then it would be trivial to solve the k-armed bandit
> problem: you would always select the action with highest value. We assume that you do
> not know the action values with certainty, although you may have estimates. We denote
> the estimated value of action a at time step t as Qt(a). We would like Qt(a) to be close
> to q⇤(a).
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 48 · book page 26 · b07 · lines 192–210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=48|PDF page 48]]

> ````text
> If you maintain estimates of the action values, then at any time step there is at least
> one action whose estimated value is greatest. We call these the greedy actions. When you
> select one of these actions, we say that you are exploiting your current knowledge of the
> values of the actions. If instead you select one of the nongreedy actions, then we say you
> are exploring, because this enables you to improve your estimate of the nongreedy action’s
> value. Exploitation is the right thing to do to maximize the expected reward on the one
> step, but exploration may produce the greater total reward in the long run. For example,
> suppose a greedy action’s value is known with certainty, while several other actions are
> estimated to be nearly as good but with substantial uncertainty. The uncertainty is
> such that at least one of these other actions probably is actually better than the greedy
> action, but you don’t know which one. If you have many time steps ahead on which
> to make action selections, then it may be better to explore the nongreedy actions and
> discover which of them are better than the greedy action. Reward is lower in the short
> run, during exploration, but higher in the long run because after you have discovered
> the better actions, you can exploit them many times. Because it is not possible both to
> explore and to exploit with any single action selection, one often refers to the “conﬂict”
> between exploration and exploitation.
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 48 · book page 26 · b08 · lines 214–219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=48|PDF page 48]]

> ````text
> In any speciﬁc case, whether it is better to explore or exploit depends in a complex
> way on the precise values of the estimates, uncertainties, and the number of remaining
> steps. There are many sophisticated methods for balancing exploration and exploitation
> for particular mathematical formulations of the k-armed bandit and related problems.
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b02 · lines 234–240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> However, most of these methods make strong assumptions about stationarity and prior
> knowledge that are either violated or impossible to verify in most applications and in
> the full reinforcement learning problem that we consider in subsequent chapters. The
> guarantees of optimality or bounded loss for these methods are of little comfort when the
> assumptions of their theory do not apply.
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b03 · lines 244–253 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> In this book we do not worry about balancing exploration and exploitation in a
> sophisticated way; we worry only about balancing them at all. In this chapter we present
> several simple balancing methods for the k-armed bandit problem and show that they
> work much better than methods that always exploit.
> The need to balance exploration
> and exploitation is a distinctive challenge that arises in reinforcement learning; the
> simplicity of our version of the k-armed bandit problem enables us to show this in a
> particularly clear form.
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b04 · lines 257–260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> 2.2
> Action-value Methods
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b05 · lines 264–266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> We begin by looking more closely at methods for estimating the values of actions and
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b06 · lines 270–273 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> for using the estimates to make action selection decisions, which we collectively call
> action-value methods. Recall that the true value of an action is the mean reward when
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b07 · lines 277–280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> that action is selected. One natural way to estimate this is by averaging the rewards
> actually received:
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b08 · lines 284–287 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> ,
> (2.1)
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b09 · lines 291–293 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> Qt(a) .= sum of rewards when a taken prior to t
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b10 · lines 297–300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> number of times a taken prior to t
> =
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b11 · lines 304–307 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> i=1
> Ai=a
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b12 · lines 311–313 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> Pt−1
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b13 · lines 317–321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> i=1 Ri ·
> Ai=a
> Pt−1
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b14 · lines 325–335 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> where
> predicate denotes the random variable that is 1 if predicate is true and 0 if it is not.
> If the denominator is zero, then we instead deﬁne Qt(a) as some default value, such as
> 0. As the denominator goes to inﬁnity, by the law of large numbers, Qt(a) converges to
> q⇤(a). We call this the sample-average method for estimating action values because each
> estimate is an average of the sample of relevant rewards. Of course this is just one way
> to estimate action values, and not necessarily the best one. Nevertheless, for now let us
> stay with this simple estimation method and turn to the question of how the estimates
> might be used to select actions.
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b15 · lines 339–344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> The simplest action selection rule is to select one of the actions with the highest
> estimated value, that is, one of the greedy actions as deﬁned in the previous section.
> If there is more than one greedy action, then a selection is made among them in some
> arbitrary way, perhaps randomly. We write this greedy action selection method as
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b16 · lines 348–350 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> At .= argmax
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b17 · lines 354–358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> a
> Qt(a),
> (2.2)
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b18 · lines 362–365 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> where argmaxa denotes the action a for which the expression that follows is maximized
> (with ties broken arbitrarily). Greedy action selection always exploits current knowledge to
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · b19 · lines 369–373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> ````text
> maximize immediate reward; it spends no time at all sampling apparently inferior actions
> to see if they might really be better. A simple alternative is to behave greedily most of
> the time, but every once in a while, say with small probability ", instead select randomly
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 49 · book page 27 · visual evidence · lines 377–377 · [[AI Engineer - Attachments/RLbook2020.pdf#page=49|PDF page 49]]

> Page inventory records 3 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=49|View original page]]

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b02 · lines 388–397 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> from among all the actions with equal probability, independently of the action-value
> estimates. We call methods using this near-greedy action selection rule "-greedy methods.
> An advantage of these methods is that, in the limit as the number of steps increases,
> every action will be sampled an inﬁnite number of times, thus ensuring that all the Qt(a)
> converge to their respective q⇤(a). This of course implies that the probability of selecting
> the optimal action converges to greater than 1 −", that is, to near certainty. These are
> just asymptotic guarantees, however, and say little about the practical e↵ectiveness of
> the methods.
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b03 · lines 401–403 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> Exercise 2.1 In "-greedy action selection, for the case of two actions and " = 0.5, what is
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b04 · lines 407–410 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> the probability that the greedy action is selected?
> ⇤
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b05 · lines 414–417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> 2.3
> The 10-armed Testbed
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b06 · lines 421–426 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> To roughly assess the relative e↵ectiveness of the greedy and "-greedy action-value
> methods, we compared them numerically on a suite of test problems. This was a set
> of 2000 randomly generated k-armed bandit problems with k = 10. For each bandit
> problem, such as the one shown in Figure 2.1, the action values, q⇤(a), a = 1, . . . , 10,
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b07 · lines 430–432 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> 3
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b08 · lines 436–438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> 2
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b09 · lines 442–444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(3)
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b10 · lines 448–450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(5)
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b11 · lines 454–456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> 1
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b12 · lines 460–462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(9)
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b13 · lines 466–468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(4)
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b14 · lines 472–474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(1)
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b15 · lines 478–480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> 0
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b16 · lines 484–486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(7)
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b17 · lines 490–494 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(10)
> Reward
> distribution
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b18 · lines 498–500 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(2)
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b19 · lines 504–506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> -1
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b20 · lines 510–512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(8)
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b21 · lines 516–518 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> q⇤(6)
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b22 · lines 522–524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> -2
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b23 · lines 528–530 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> -3
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b24 · lines 534–545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> 1
> 2
> 6
> 3
> 5
> 4
> 7
> 8
> 9
> 10
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b25 · lines 549–551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> Action
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · b26 · lines 555–560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> ````text
> Figure 2.1: An example bandit problem from the 10-armed testbed. The true value q⇤(a) of
> each of the ten actions was selected according to a normal distribution with mean zero and unit
> variance, and then the actual rewards were selected according to a mean q⇤(a), unit-variance
> normal distribution, as suggested by these gray distributions.
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 50 · book page 28 · visual evidence · lines 564–564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=50|PDF page 50]]

> Page inventory records 0 embedded image placements and 53 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=50|View original page]]

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b02 · lines 575–585 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> were selected according to a normal (Gaussian) distribution with mean 0 and variance 1.
> Then, when a learning method applied to that problem selected action At at time step t,
> the actual reward, Rt, was selected from a normal distribution with mean q⇤(At) and
> variance 1. These distributions are shown in gray in Figure 2.1. We call this suite of test
> tasks the 10-armed testbed. For any learning method, we can measure its performance
> and behavior as it improves with experience over 1000 time steps when applied to one of
> the bandit problems. This makes up one run. Repeating this for 2000 independent runs,
> each with a di↵erent bandit problem, we obtained measures of the learning algorithm’s
> average behavior.
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b03 · lines 589–599 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> Figure 2.2 compares a greedy method with two "-greedy methods ("=0.01 and "=0.1),
> as described above, on the 10-armed testbed. All the methods formed their action-value
> estimates using the sample-average technique (with an initial estimate of 0). The upper
> graph shows the increase in expected reward with experience.
> The greedy method
> improved slightly faster than the other methods at the very beginning, but then leveled
> o↵at a lower level. It achieved a reward-per-step of only about 1, compared with the best
> possible of about 1.54 on this testbed. The greedy method performed signiﬁcantly worse
> in the long run because it often got stuck performing suboptimal actions. The lower graph
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b04 · lines 603–605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 1.5
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b05 · lines 609–611 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> "=0.1
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b06 · lines 615–617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
>  
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b07 · lines 621–623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> "=0.01
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b08 · lines 627–629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 1
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b09 · lines 633–635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
>  (greedy)
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b10 · lines 639–641 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> "=0
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b11 · lines 645–647 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> Average
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b12 · lines 651–653 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> reward
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b13 · lines 657–659 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 0.5
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b14 · lines 663–665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 0
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b15 · lines 669–671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 1
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b16 · lines 675–682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 0
> 250
> 500
> 750
> 1000
> Steps
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b17 · lines 686–688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 100%
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b18 · lines 692–694 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 80%
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b19 · lines 698–700 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
>  
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b20 · lines 704–706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> "=0.1
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b21 · lines 710–712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 60%
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b22 · lines 716–718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> "=0.01
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b23 · lines 722–725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> %
> Optimal
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b24 · lines 729–731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 40%
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b25 · lines 735–737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> action
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b26 · lines 741–744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
>  (greedy)
> "=0
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b27 · lines 748–750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 20%
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b28 · lines 754–756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 0%
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b29 · lines 760–762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 1
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b30 · lines 766–773 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> 0
> 250
> 500
> 750
> 1000
> Steps
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · b31 · lines 777–781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> ````text
> Figure 2.2: Average performance of "-greedy action-value methods on the 10-armed testbed.
> These data are averages over 2000 runs with di↵erent bandit problems. All methods used sample
> averages as their action-value estimates.
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 51 · book page 29 · visual evidence · lines 785–785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=51|PDF page 51]]

> Page inventory records 0 embedded image placements and 93 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=51|View original page]]

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 52 · book page 30 · b02 · lines 796–806 · [[AI Engineer - Attachments/RLbook2020.pdf#page=52|PDF page 52]]

> ````text
> shows that the greedy method found the optimal action in only approximately one-third
> of the tasks. In the other two-thirds, its initial samples of the optimal action were
> disappointing, and it never returned to it. The "-greedy methods eventually performed
> better because they continued to explore and to improve their chances of recognizing
> the optimal action. The " = 0.1 method explored more, and usually found the optimal
> action earlier, but it never selected that action more than 91% of the time. The " = 0.01
> method improved more slowly, but eventually would perform better than the " = 0.1
> method on both performance measures shown in the ﬁgure. It is also possible to reduce "
> over time to try to get the best of both high and low values.
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 52 · book page 30 · b03 · lines 810–827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=52|PDF page 52]]

> ````text
> The advantage of "-greedy over greedy methods depends on the task. For example,
> suppose the reward variance had been larger, say 10 instead of 1. With noisier rewards
> it takes more exploration to ﬁnd the optimal action, and "-greedy methods should fare
> even better relative to the greedy method. On the other hand, if the reward variances
> were zero, then the greedy method would know the true value of each action after trying
> it once. In this case the greedy method might actually perform best because it would
> soon ﬁnd the optimal action and then never explore. But even in the deterministic case
> there is a large advantage to exploring if we weaken some of the other assumptions. For
> example, suppose the bandit task were nonstationary, that is, the true values of the
> actions changed over time. In this case exploration is needed even in the deterministic
> case to make sure one of the nongreedy actions has not changed to become better than
> the greedy one. As we shall see in the next few chapters, nonstationarity is the case
> most commonly encountered in reinforcement learning. Even if the underlying task is
> stationary and deterministic, the learner faces a set of banditlike decision tasks each of
> which changes over time as learning proceeds and the agent’s decision-making policy
> changes. Reinforcement learning requires a balance between exploration and exploitation.
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 52 · book page 30 · b04 · lines 831–842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=52|PDF page 52]]

> ````text
> Exercise 2.2: Bandit example
> Consider a k-armed bandit problem with k = 4 actions,
> denoted 1, 2, 3, and 4. Consider applying to this problem a bandit algorithm using
> "-greedy action selection, sample-average action-value estimates, and initial estimates
> of Q1(a) = 0, for all a. Suppose the initial sequence of actions and rewards is A1 = 1,
> R1 = −1, A2 = 2, R2 = 1, A3 = 2, R3 = −2, A4 = 2, R4 = 2, A5 = 3, R5 = 0. On some
> of these time steps the " case may have occurred, causing an action to be selected at
> random. On which time steps did this deﬁnitely occur? On which time steps could this
> possibly have occurred?
> ⇤
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 52 · book page 30 · b05 · lines 846–848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=52|PDF page 52]]

> ````text
> Exercise 2.3 In the comparison shown in Figure 2.2, which method will perform best in
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 52 · book page 30 · b06 · lines 852–856 · [[AI Engineer - Attachments/RLbook2020.pdf#page=52|PDF page 52]]

> ````text
> the long run in terms of cumulative reward and probability of selecting the best action?
> How much better will it be? Express your answer quantitatively.
> ⇤
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 52 · book page 30 · b08 · lines 867–872 · [[AI Engineer - Attachments/RLbook2020.pdf#page=52|PDF page 52]]

> ````text
> The action-value methods we have discussed so far all estimate action values as sample
> averages of observed rewards. We now turn to the question of how these averages can be
> computed in a computationally eﬃcient manner, in particular, with constant memory
> and constant per-time-step computation.
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b02 · lines 887–891 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> To simplify notation we concentrate on a single action. Let Ri now denote the reward
> received after the ith selection of this action, and let Qn denote the estimate of its action
> value after it has been selected n −1 times, which we can now write simply as
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b03 · lines 895–897 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Qn .= R1 + R2 + · · · + Rn−1
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b04 · lines 901–904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> n −1
> .
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b05 · lines 908–914 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> The obvious implementation would be to maintain a record of all the rewards and then
> perform this computation whenever the estimated value was needed. However, if this is
> done, then the memory and computational requirements would grow over time as more
> rewards are seen. Each additional reward would require additional memory to store it
> and additional computation to compute the sum in the numerator.
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b06 · lines 918–923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> As you might suspect, this is not really necessary. It is easy to devise incremental
> formulas for updating averages with small, constant computation required to process
> each new reward. Given Qn and the nth reward, Rn, the new average of all n rewards
> can be computed by
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b07 · lines 927–929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Ri
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b08 · lines 933–938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Qn+1
> =
> 1
> n
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b09 · lines 942–944 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> i=1
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b10 · lines 948–951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> n
> X
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b11 · lines 955–957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Ri
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b12 · lines 961–963 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Rn +
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b13 · lines 967–971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> =
> 1
> n
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b14 · lines 975–977 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
>  
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b15 · lines 981–983 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> !
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b16 · lines 987–989 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> i=1
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b17 · lines 993–996 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> n−1
> X
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b18 · lines 1000–1002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Ri
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b19 · lines 1006–1010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> =
> 1
> n
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b20 · lines 1014–1016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
>  
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b21 · lines 1020–1022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> !
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b22 · lines 1026–1028 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> i=1
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b23 · lines 1032–1036 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Rn + (n −1)
> 1
> n −1
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b24 · lines 1040–1043 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> n−1
> X
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b25 · lines 1047–1051 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> =
> 1
> n
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b26 · lines 1055–1057 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Rn + (n −1)Qn
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b27 · lines 1061–1063 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> ⇣
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b28 · lines 1067–1069 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> ⌘
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b29 · lines 1073–1077 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> =
> 1
> n
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b30 · lines 1081–1083 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Rn + nQn −Qn
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b31 · lines 1087–1089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> ⇣
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b32 · lines 1093–1095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> ⌘
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b33 · lines 1099–1102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> ,
> (2.3)
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b34 · lines 1106–1109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> =
> Qn + 1
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b35 · lines 1113–1115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> n
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b36 · lines 1119–1121 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Rn −Qn
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b37 · lines 1125–1127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> h
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b38 · lines 1131–1133 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> i
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b39 · lines 1137–1141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> which holds even for n = 1, obtaining Q2 = R1 for arbitrary Q1. This implementation
> requires memory only for Qn and n, and only the small computation (2.3) for each new
> reward.
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b40 · lines 1145–1148 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> This update rule (2.3) is of a form that occurs frequently throughout this book. The
> general form is
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b41 · lines 1152–1155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> .
> (2.4)
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b42 · lines 1159–1161 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> NewEstimate OldEstimate + StepSize
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b43 · lines 1165–1167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Target −OldEstimate
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b44 · lines 1171–1173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> h
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b45 · lines 1177–1179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> i
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b46 · lines 1183–1185 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> The expression
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b47 · lines 1189–1191 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Target−OldEstimate
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b48 · lines 1195–1197 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> ⇥
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b49 · lines 1201–1203 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> ⇤
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b50 · lines 1207–1212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> is an error in the estimate. It is reduced by taking
> a step toward the “Target.” The target is presumed to indicate a desirable direction in
> which to move, though it may be noisy. In the case above, for example, the target is the
> nth reward.
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · b51 · lines 1216–1219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> ````text
> Note that the step-size parameter (StepSize) used in the incremental method (2.3)
> changes from time step to time step. In processing the nth reward for action a, the
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 53 · book page 31 · visual evidence · lines 1223–1223 · [[AI Engineer - Attachments/RLbook2020.pdf#page=53|PDF page 53]]

> Page inventory records 0 embedded image placements and 9 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=53|View original page]]

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b02 · lines 1234–1236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> method uses the step-size parameter 1
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b03 · lines 1240–1243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> n. In this book we denote the step-size parameter
> by ↵or, more generally, by ↵t(a).
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b04 · lines 1247–1251 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Pseudocode for a complete bandit algorithm using incrementally computed sample
> averages and "-greedy action selection is shown in the box below. The function bandit(a)
> is assumed to take an action and return a corresponding reward.
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b05 · lines 1255–1257 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> A simple bandit algorithm
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b06 · lines 1261–1263 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Initialize, for a = 1 to k:
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b07 · lines 1267–1270 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Q(a) 0
> N(a) 0
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b08 · lines 1274–1276 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Loop forever:
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b09 · lines 1280–1282 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> A 
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b10 · lines 1286–1297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> ⇢argmaxa Q(a)
> with probability 1 −"
> (breaking ties randomly)
> a random action
> with probability "
> R bandit(A)
> N(A) N(A) + 1
> Q(A) Q(A) +
> 1
> N(A)
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b11 · lines 1301–1303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> R −Q(A)
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b12 · lines 1307–1309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> ⇥
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b13 · lines 1313–1315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> ⇤
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b14 · lines 1319–1322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> 2.5
> Tracking a Nonstationary Problem
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b15 · lines 1326–1334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> The averaging methods discussed so far are appropriate for stationary bandit problems,
> that is, for bandit problems in which the reward probabilities do not change over time.
> As noted earlier, we often encounter reinforcement learning problems that are e↵ectively
> nonstationary. In such cases it makes sense to give more weight to recent rewards than
> to long-past rewards. One of the most popular ways of doing this is to use a constant
> step-size parameter. For example, the incremental update rule (2.3) for updating an
> average Qn of the n −1 past rewards is modiﬁed to be
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b16 · lines 1338–1341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> ,
> (2.5)
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b17 · lines 1345–1347 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Qn+1 .= Qn + ↵
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b18 · lines 1351–1353 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Rn −Qn
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b19 · lines 1357–1359 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> h
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b20 · lines 1363–1365 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> i
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b21 · lines 1369–1372 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> where the step-size parameter ↵2 (0, 1] is constant. This results in Qn+1 being a weighted
> average of past rewards and the initial estimate Q1:
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b22 · lines 1376–1380 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Qn+1
> =
> Qn + ↵
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b23 · lines 1384–1386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> Rn −Qn
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b24 · lines 1390–1392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> h
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b25 · lines 1396–1398 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> i
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b26 · lines 1402–1407 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> =
> ↵Rn + (1 −↵)Qn
> =
> ↵Rn + (1 −↵) [↵Rn−1 + (1 −↵)Qn−1]
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b27 · lines 1411–1416 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> =
> ↵Rn + (1 −↵)↵Rn−1 + (1 −↵)2Qn−1
> =
> ↵Rn + (1 −↵)↵Rn−1 + (1 −↵)2↵Rn−2 +
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b28 · lines 1420–1422 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> · · · + (1 −↵)n−1↵R1 + (1 −↵)nQ1
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b29 · lines 1426–1429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> =
> (1 −↵)nQ1 +
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b30 · lines 1433–1436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> ↵(1 −↵)n−iRi.
> (2.6)
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b31 · lines 1440–1442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> i=1
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · b32 · lines 1446–1449 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> ````text
> n
> X
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 54 · book page 32 · visual evidence · lines 1453–1453 · [[AI Engineer - Attachments/RLbook2020.pdf#page=54|PDF page 54]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=54|View original page]]

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b02 · lines 1464–1466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> We call this a weighted average because the sum of the weights is (1 −↵)n + Pn
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b03 · lines 1470–1479 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> i=1 ↵(1 −
> ↵)n−i = 1, as you can check for yourself. Note that the weight, ↵(1 −↵)n−i, given to the
> reward Ri depends on how many rewards ago, n −i, it was observed. The quantity 1 −↵
> is less than 1, and thus the weight given to Ri decreases as the number of intervening
> rewards increases. In fact, the weight decays exponentially according to the exponent
> on 1 −↵. (If 1 −↵= 0, then all the weight goes on the very last reward, Rn, because
> of the convention that 00 = 1.) Accordingly, this is sometimes called an exponential
> recency-weighted average.
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b04 · lines 1483–1487 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> Sometimes it is convenient to vary the step-size parameter from step to step. Let ↵n(a)
> denote the step-size parameter used to process the reward received after the nth selection
> of action a. As we have noted, the choice ↵n(a) = 1
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b05 · lines 1491–1497 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> n results in the sample-average method,
> which is guaranteed to converge to the true action values by the law of large numbers.
> But of course convergence is not guaranteed for all choices of the sequence {↵n(a)}. A
> well-known result in stochastic approximation theory gives us the conditions required to
> assure convergence with probability 1:
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b06 · lines 1501–1503 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> ↵2
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b07 · lines 1507–1510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> ↵n(a) = 1
> and
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b08 · lines 1514–1517 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> n(a) < 1.
> (2.7)
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b09 · lines 1521–1523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> n=1
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b10 · lines 1527–1529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> n=1
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b11 · lines 1533–1536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> 1
> X
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b12 · lines 1540–1543 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> 1
> X
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b13 · lines 1547–1551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> The ﬁrst condition is required to guarantee that the steps are large enough to eventually
> overcome any initial conditions or random ﬂuctuations. The second condition guarantees
> that eventually the steps become small enough to assure convergence.
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b14 · lines 1555–1557 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> Note that both convergence conditions are met for the sample-average case, ↵n(a) = 1
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b15 · lines 1561–1572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> n,
> but not for the case of constant step-size parameter, ↵n(a) = ↵. In the latter case, the
> second condition is not met, indicating that the estimates never completely converge but
> continue to vary in response to the most recently received rewards. As we mentioned
> above, this is actually desirable in a nonstationary environment, and problems that are
> e↵ectively nonstationary are the most common in reinforcement learning. In addition,
> sequences of step-size parameters that meet the conditions (2.7) often converge very slowly
> or need considerable tuning in order to obtain a satisfactory convergence rate. Although
> sequences of step-size parameters that meet these convergence conditions are often used
> in theoretical work, they are seldom used in applications and empirical research.
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b16 · lines 1576–1578 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> Exercise 2.4 If the step-size parameters, ↵n, are not constant, then the estimate Qn is
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b17 · lines 1582–1587 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> a weighted average of previously received rewards with a weighting di↵erent from that
> given by (2.6). What is the weighting on each prior reward for the general case, analogous
> to (2.6), in terms of the sequence of step-size parameters?
> ⇤
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · b18 · lines 1591–1602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> ````text
> Exercise 2.5 (programming)
> Design and conduct an experiment to demonstrate the
> diﬃculties that sample-average methods have for nonstationary problems. Use a modiﬁed
> version of the 10-armed testbed in which all the q⇤(a) start out equal and then take
> independent random walks (say by adding a normally distributed increment with mean 0
> and standard deviation 0.01 to all the q⇤(a) on each step). Prepare plots like Figure 2.2
> for an action-value method using sample averages, incrementally computed, and another
> action-value method using a constant step-size parameter, ↵= 0.1. Use " = 0.1 and
> longer runs, say of 10,000 steps.
> ⇤
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 55 · book page 33 · visual evidence · lines 1606–1606 · [[AI Engineer - Attachments/RLbook2020.pdf#page=55|PDF page 55]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=55|View original page]]

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b03 · lines 1624–1634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> All the methods we have discussed so far are dependent to some extent on the initial
> action-value estimates, Q1(a). In the language of statistics, these methods are biased
> by their initial estimates. For the sample-average methods, the bias disappears once all
> actions have been selected at least once, but for methods with constant ↵, the bias is
> permanent, though decreasing over time as given by (2.6). In practice, this kind of bias
> is usually not a problem and can sometimes be very helpful. The downside is that the
> initial estimates become, in e↵ect, a set of parameters that must be picked by the user, if
> only to set them all to zero. The upside is that they provide an easy way to supply some
> prior knowledge about what level of rewards can be expected.
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b04 · lines 1638–1648 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Initial action values can also be used as a simple way to encourage exploration. Suppose
> that instead of setting the initial action values to zero, as we did in the 10-armed testbed,
> we set them all to +5. Recall that the q⇤(a) in this problem are selected from a normal
> distribution with mean 0 and variance 1. An initial estimate of +5 is thus wildly optimistic.
> But this optimism encourages action-value methods to explore. Whichever actions are
> initially selected, the reward is less than the starting estimates; the learner switches to
> other actions, being “disappointed” with the rewards it is receiving. The result is that all
> actions are tried several times before the value estimates converge. The system does a
> fair amount of exploration even if greedy actions are selected all the time.
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b05 · lines 1652–1661 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Figure 2.3 shows the performance on the 10-armed bandit testbed of a greedy method
> using Q1(a) = +5, for all a. For comparison, also shown is an "-greedy method with
> Q1(a) = 0. Initially, the optimistic method performs worse because it explores more,
> but eventually it performs better because its exploration decreases with time. We call
> this technique for encouraging exploration optimistic initial values. We regard it as
> a simple trick that can be quite e↵ective on stationary problems, but it is far from
> being a generally useful approach to encouraging exploration. For example, it is not
> well suited to nonstationary problems because its drive for exploration is inherently
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b06 · lines 1665–1667 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 100%
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b07 · lines 1671–1673 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Optimistic, greedy
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b08 · lines 1677–1679 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> optimistic, greedy
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b09 · lines 1683–1685 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Q1 =5, "=0
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b10 · lines 1689–1691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 80%
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b11 · lines 1695–1697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Q0 = 5,  = 0
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b12 · lines 1701–1703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 1
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b13 · lines 1707–1709 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 60%
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b14 · lines 1713–1715 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> realistic, -greedy
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b15 · lines 1719–1723 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Realistic,   -greedy
> "
> Q1 =0, "=0.1
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b16 · lines 1727–1730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> %
> Optimal
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b17 · lines 1734–1737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Q0 = 0,  = 0.1
> 1
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b18 · lines 1741–1743 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 40%
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b19 · lines 1747–1749 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> action
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b20 · lines 1753–1755 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 20%
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b21 · lines 1759–1761 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 0%
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b22 · lines 1765–1767 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 1
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b23 · lines 1771–1779 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> 0
> 200
> 400
> 600
> 800
> 1000
> Plays
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b24 · lines 1783–1785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Steps
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · b25 · lines 1789–1792 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> ````text
> Figure 2.3: The e↵ect of optimistic initial action-value estimates on the 10-armed testbed.
> Both methods used a constant step-size parameter, ↵= 0.1.
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 56 · book page 34 · visual evidence · lines 1796–1796 · [[AI Engineer - Attachments/RLbook2020.pdf#page=56|PDF page 56]]

> Page inventory records 0 embedded image placements and 35 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=56|View original page]]

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b02 · lines 1807–1817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> temporary. If the task changes, creating a renewed need for exploration, this method
> cannot help. Indeed, any method that focuses on the initial conditions in any special way
> is unlikely to help with the general nonstationary case. The beginning of time occurs
> only once, and thus we should not focus on it too much. This criticism applies as well to
> the sample-average methods, which also treat the beginning of time as a special event,
> averaging all subsequent rewards with equal weights. Nevertheless, all of these methods
> are very simple, and one of them—or some simple combination of them—is often adequate
> in practice. In the rest of this book we make frequent use of several of these simple
> exploration techniques.
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b03 · lines 1821–1826 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> Exercise 2.6: Mysterious Spikes
> The results shown in Figure 2.3 should be quite reliable
> because they are averages over 2000 individual, randomly chosen 10-armed bandit tasks.
> Why, then, are there oscillations and spikes in the early part of the curve for the optimistic
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b04 · lines 1830–1834 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> method? In other words, what might make this method perform particularly better or
> worse, on average, on particular early steps?
> ⇤
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b05 · lines 1838–1846 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> Exercise 2.7: Unbiased Constant-Step-Size Trick
> In most of this chapter we have used
> sample averages to estimate action values because sample averages do not produce the
> initial bias that constant step sizes do (see the analysis leading to (2.6)). However, sample
> averages are not a completely satisfactory solution because they may perform poorly
> on nonstationary problems. Is it possible to avoid the bias of constant step sizes while
> retaining their advantages on nonstationary problems? One way is to use a step size of
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b06 · lines 1850–1853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> βn .= ↵/¯on,
> (2.8)
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b07 · lines 1857–1860 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> to process the nth reward for a particular action, where ↵> 0 is a conventional constant
> step size, and ¯on is a trace of one that starts at 0:
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b08 · lines 1864–1869 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> ¯on .= ¯on−1 + ↵(1 −¯on−1),
> for n > 0,
> with ¯o0 .= 0.
> (2.9)
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b09 · lines 1873–1877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> Carry out an analysis like that in (2.6) to show that Qn is an exponential recency-weighted
> average without initial bias.
> ⇤
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b10 · lines 1881–1884 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> 2.7
> Upper-Conﬁdence-Bound Action Selection
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b11 · lines 1888–1897 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> Exploration is needed because there is always uncertainty about the accuracy of the
> action-value estimates. The greedy actions are those that look best at present, but some of
> the other actions may actually be better. "-greedy action selection forces the non-greedy
> actions to be tried, but indiscriminately, with no preference for those that are nearly
> greedy or particularly uncertain. It would be better to select among the non-greedy
> actions according to their potential for actually being optimal, taking into account both
> how close their estimates are to being maximal and the uncertainties in those estimates.
> One e↵ective way of doing this is to select actions according to
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b12 · lines 1901–1904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> ,
> (2.10)
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b13 · lines 1908–1910 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> Qt(a) + c
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b14 · lines 1914–1916 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> At .= argmax
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b15 · lines 1920–1922 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> a
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b16 · lines 1926–1929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> ln t
> Nt(a)
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b17 · lines 1933–1935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> s
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b18 · lines 1939–1941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> "
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b19 · lines 1945–1947 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> #
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · b20 · lines 1951–1954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> ````text
> where ln t denotes the natural logarithm of t (the number that e ⇡2.71828 would have
> to be raised to in order to equal t), Nt(a) denotes the number of times that action a has
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 57 · book page 35 · visual evidence · lines 1958–1958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=57|PDF page 57]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=57|View original page]]

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b02 · lines 1969–1972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> been selected prior to time t (the denominator in (2.1)), and the number c > 0 controls
> the degree of exploration. If Nt(a) = 0, then a is considered to be a maximizing action.
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b03 · lines 1976–1988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> The idea of this upper conﬁdence bound (UCB) action selection is that the square-root
> term is a measure of the uncertainty or variance in the estimate of a’s value. The quantity
> being max’ed over is thus a sort of upper bound on the possible true value of action a, with
> c determining the conﬁdence level. Each time a is selected the uncertainty is presumably
> reduced: Nt(a) increments, and, as it appears in the denominator, the uncertainty term
> decreases. On the other hand, each time an action other than a is selected, t increases but
> Nt(a) does not; because t appears in the numerator, the uncertainty estimate increases.
> The use of the natural logarithm means that the increases get smaller over time, but are
> unbounded; all actions will eventually be selected, but actions with lower value estimates,
> or that have already been selected frequently, will be selected with decreasing frequency
> over time.
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b04 · lines 1992–2001 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> Results with UCB on the 10-armed testbed are shown in Figure 2.4. UCB often
> performs well, as shown here, but is more diﬃcult than "-greedy to extend beyond bandits
> to the more general reinforcement learning settings considered in the rest of this book.
> One diﬃculty is in dealing with nonstationary problems; methods more complex than
> those presented in Section 2.5 would be needed. Another diﬃculty is dealing with large
> state spaces, particularly when using function approximation as developed in Part II of
> this book. In these more advanced settings the idea of UCB action selection is usually
> not practical.
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b05 · lines 2005–2007 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> 1.5
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b06 · lines 2011–2013 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> UCB  c = 2
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b07 · lines 2017–2019 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> 휀-greedy  휀 = 0.1
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b08 · lines 2023–2025 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> 1
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b09 · lines 2029–2031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> Average
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b10 · lines 2035–2037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> reward
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b11 · lines 2041–2043 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> 0.5
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b12 · lines 2047–2049 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> 0
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b13 · lines 2053–2059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> 1
> 250
> 500
> 750
> 1000
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b14 · lines 2063–2065 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> Steps
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b15 · lines 2069–2073 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> Figure 2.4: Average performance of UCB action selection on the 10-armed testbed. As shown,
> UCB generally performs better than "-greedy action selection, except in the ﬁrst k steps, when
> it selects randomly among the as-yet-untried actions.
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · b16 · lines 2077–2084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> ````text
> Exercise 2.8: UCB Spikes
> In Figure 2.4 the UCB algorithm shows a distinct spike
> in performance on the 11th step. Why is this? Note that for your answer to be fully
> satisfactory it must explain both why the reward increases on the 11th step and why it
> decreases on the subsequent steps. Hint: If c = 1, then the spike is less prominent.
> ⇤
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 58 · book page 36 · visual evidence · lines 2088–2088 · [[AI Engineer - Attachments/RLbook2020.pdf#page=58|PDF page 58]]

> Page inventory records 1 embedded image placements and 17 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=58|View original page]]

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b02 · lines 2099–2102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> 2.8
> Gradient Bandit Algorithms
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b03 · lines 2106–2115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> So far in this chapter we have considered methods that estimate action values and use
> those estimates to select actions. This is often a good approach, but it is not the only
> one possible. In this section we consider learning a numerical preference for each action
> a, which we denote Ht(a) 2 R. The larger the preference, the more often that action is
> taken, but the preference has no interpretation in terms of reward. Only the relative
> preference of one action over another is important; if we add 1000 to all the action
> preferences there is no e↵ect on the action probabilities, which are determined according
> to a soft-max distribution (i.e., Gibbs or Boltzmann distribution) as follows:
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b04 · lines 2119–2122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> .= ⇡t(a),
> (2.11)
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b05 · lines 2126–2128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> b=1 eHt(b)
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b06 · lines 2132–2136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> Pr{At =a} .=
> eHt(a)
> Pk
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b07 · lines 2140–2144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> where here we have also introduced a useful new notation, ⇡t(a), for the probability of
> taking action a at time t. Initially all action preferences are the same (e.g., H1(a) = 0,
> for all a) so that all actions have an equal probability of being selected.
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b08 · lines 2148–2150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> Exercise 2.9 Show that in the case of two actions, the soft-max distribution is the same
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b09 · lines 2154–2158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> as that given by the logistic, or sigmoid, function often used in statistics and artiﬁcial
> neural networks.
> ⇤
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b10 · lines 2162–2166 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> There is a natural learning algorithm for soft-max action preferences based on the idea
> of stochastic gradient ascent. On each step, after selecting action At and receiving the
> reward Rt, the action preferences are updated by:
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b11 · lines 2170–2173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> ,
> and
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b12 · lines 2177–2179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> Ht+1(At) .= Ht(At) + ↵
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b13 · lines 2183–2185 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> Rt −¯Rt
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b14 · lines 2189–2191 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> #
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b15 · lines 2195–2197 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> $#
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b16 · lines 2201–2204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> 1 −⇡t(At)
> $
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b17 · lines 2208–2210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> Ht+1(a) .= Ht(a) −↵
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b18 · lines 2214–2218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> ⇡t(a),
> for all a 6= At,
> (2.12)
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b19 · lines 2222–2224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> Rt −¯Rt
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b20 · lines 2228–2230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> #
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b21 · lines 2234–2236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> $
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b22 · lines 2240–2248 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> where ↵> 0 is a step-size parameter, and ¯Rt 2 R is the average of the rewards up to but
> not including time t (with ¯R1 .= R1), which can be computed incrementally as described
> in Section 2.4 (or Section 2.5 if the problem is nonstationary).1 The ¯Rt term serves as a
> baseline with which the reward is compared. If the reward is higher than the baseline,
> then the probability of taking At in the future is increased, and if the reward is below
> baseline, then the probability is decreased. The non-selected actions move in the opposite
> direction.
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b23 · lines 2252–2260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> Figure 2.5 shows results with the gradient bandit algorithm on a variant of the 10-
> armed testbed in which the true expected rewards were selected according to a normal
> distribution with a mean of +4 instead of zero (and with unit variance as before). This
> shifting up of all the rewards has absolutely no e↵ect on the gradient bandit algorithm
> because of the reward baseline term, which instantaneously adapts to the new level. But
> if the baseline were omitted (that is, if ¯Rt was taken to be constant zero in (2.12)), then
> performance would be signiﬁcantly degraded, as shown in the ﬁgure.
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · b24 · lines 2264–2266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> ````text
> 1In the empirical results in this chapter, the baseline ¯Rt also included Rt.
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 59 · book page 37 · visual evidence · lines 2270–2270 · [[AI Engineer - Attachments/RLbook2020.pdf#page=59|PDF page 59]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=59|View original page]]

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b02 · lines 2281–2283 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> 100%
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b03 · lines 2287–2289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> α = 0.1
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b04 · lines 2293–2295 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> 80%
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b05 · lines 2299–2301 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> with baseline
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b06 · lines 2305–2307 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> α = 0.4
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b07 · lines 2311–2313 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> 60%
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b08 · lines 2317–2320 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> %
> Optimal
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b09 · lines 2324–2326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> α = 0.1
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b10 · lines 2330–2332 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> 40%
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b11 · lines 2336–2338 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> action
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b12 · lines 2342–2344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> without baseline
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b13 · lines 2348–2350 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> α = 0.4
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b14 · lines 2354–2356 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> 20%
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b15 · lines 2360–2362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> 0%
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b16 · lines 2366–2372 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> 1
> 250
> 500
> 750
> 1000
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b17 · lines 2376–2378 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> Steps
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b18 · lines 2382–2385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> Figure 2.5: Average performance of the gradient bandit algorithm with and without a reward
> baseline on the 10-armed testbed when the q⇤(a) are chosen to be near +4 rather than near zero.
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b19 · lines 2389–2391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> The Bandit Gradient Algorithm as Stochastic Gradient Ascent
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b20 · lines 2395–2400 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> One can gain a deeper insight into the gradient bandit algorithm by understanding
> it as a stochastic approximation to gradient ascent. In exact gradient ascent, each
> action preference Ht(a) would be incremented in proportion to the increment’s
> e↵ect on performance:
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b21 · lines 2404–2406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> Ht+1(a) .= Ht(a) + ↵@E[Rt]
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b22 · lines 2410–2413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> @Ht(a) ,
> (2.13)
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b23 · lines 2417–2419 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> where the measure of performance here is the expected reward:
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b24 · lines 2423–2425 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> E[Rt] =
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b25 · lines 2429–2431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> ⇡t(x)q⇤(x),
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b26 · lines 2435–2437 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> x
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b27 · lines 2441–2443 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> X
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · b28 · lines 2447–2454 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> ````text
> and the measure of the increment’s e↵ect is the partial derivative of this performance
> measure with respect to the action preference. Of course, it is not possible to
> implement gradient ascent exactly in our case because by assumption we do not
> know the q⇤(x), but in fact the updates of our algorithm (2.12) are equal to (2.13)
> in expected value, making the algorithm an instance of stochastic gradient ascent.
> The calculations showing this require only beginning calculus, but take several
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 60 · book page 38 · visual evidence · lines 2458–2458 · [[AI Engineer - Attachments/RLbook2020.pdf#page=60|PDF page 60]]

> Page inventory records 2 embedded image placements and 22 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=60|View original page]]

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b02 · lines 2469–2471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> steps. First we take a closer look at the exact performance gradient:
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b03 · lines 2475–2477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> ⇡t(x)q⇤(x)
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b04 · lines 2481–2486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @E[Rt]
> @Ht(a) =
> @
> @Ht(a)
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b05 · lines 2490–2492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b06 · lines 2496–2498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> x
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b07 · lines 2502–2504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> "X
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b08 · lines 2508–2510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> =
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b09 · lines 2514–2516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> q⇤(x) @⇡t(x)
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b10 · lines 2520–2522 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @Ht(a)
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b11 · lines 2526–2528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> x
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b12 · lines 2532–2534 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> X
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b13 · lines 2538–2540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> =
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b14 · lines 2544–2546 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> q⇤(x) −Bt
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b15 · lines 2550–2552 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @Ht(a),
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b16 · lines 2556–2558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> x
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b17 · lines 2562–2564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> X
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b18 · lines 2568–2570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b19 · lines 2574–2576 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $ @⇡t(x)
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b20 · lines 2580–2582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> x
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b21 · lines 2586–2591 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @ ⇡t(x)
> @Ht(a) = 0. As Ht(a) is changed, some actions’
> probabilities go up and some go down, but the sum of the changes must be zero
> because the sum of the probabilities is always one.
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b22 · lines 2595–2599 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> where Bt, called the baseline, can be any scalar that does not depend on x. We can
> include a baseline here without changing the equality because the gradient sums
> to zero over all the actions, P
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b23 · lines 2603–2605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> Next we multiply each term of the sum by ⇡t(x)/⇡t(x):
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b24 · lines 2609–2611 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> ⇡t(x)
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b25 · lines 2615–2617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> q⇤(x) −Bt
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b26 · lines 2621–2624 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @E[Rt]
> @Ht(a) =
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b27 · lines 2628–2630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @Ht(a)/⇡t(x).
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b28 · lines 2634–2636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> x
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b29 · lines 2640–2642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> X
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b30 · lines 2646–2648 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b31 · lines 2652–2654 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $ @⇡t(x)
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b32 · lines 2658–2662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> The equation is now in the form of an expectation, summing over all possible values
> x of the random variable At, then multiplying by the probability of taking those
> values. Thus:
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b33 · lines 2666–2668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> = E
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b34 · lines 2672–2674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> q⇤(At) −Bt
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b35 · lines 2678–2680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @Ht(a) /⇡t(At)
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b36 · lines 2684–2686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> 3
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b37 · lines 2690–2692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b38 · lines 2696–2698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $@⇡t(At)
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b39 · lines 2702–2704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> = E
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b40 · lines 2708–2710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @Ht(a) /⇡t(At)
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b41 · lines 2714–2716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> Rt −¯Rt
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b42 · lines 2720–2723 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> 3
> ,
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b43 · lines 2727–2729 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b44 · lines 2733–2735 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $@⇡t(At)
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b45 · lines 2739–2742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> where here we have chosen the baseline Bt = ¯Rt and substituted Rt for q⇤(At),
> which is permitted because E[Rt|At] = q⇤(At). Shortly we will establish that
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b46 · lines 2746–2749 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> @ ⇡t(x)
> @Ht(a) = ⇡t(x)
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b47 · lines 2753–2755 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> a=x −⇡t(a)
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b48 · lines 2759–2763 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> , where
> a=x is deﬁned to be 1 if a = x, else 0.
> Assuming that for now, we have
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b49 · lines 2767–2769 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b50 · lines 2773–2775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b51 · lines 2779–2781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> ⇡t(At)
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b52 · lines 2785–2787 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> /⇡t(At)
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b53 · lines 2791–2793 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> = E
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b54 · lines 2797–2799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> Rt −¯Rt
> ````

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b55 · lines 2803–2805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> a=At −⇡t(a)
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b56 · lines 2809–2811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> .
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b57 · lines 2815–2817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> = E
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b58 · lines 2821–2823 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> ⇥#
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b59 · lines 2827–2829 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b60 · lines 2833–2835 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b61 · lines 2839–2841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b62 · lines 2845–2847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> ⇤
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b63 · lines 2851–2853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> Rt −¯Rt
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b64 · lines 2857–2859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> a=At −⇡t(a)
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b65 · lines 2863–2865 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> ⇥#
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b66 · lines 2869–2871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $#
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b67 · lines 2875–2877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $⇤
> ````

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b68 · lines 2881–2886 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> Recall that our plan has been to write the performance gradient as an expectation
> of something that we can sample on each step, as we have just done, and then
> update on each step in proportion to the sample. Substituting a sample of the
> expectation above for the performance gradient in (2.13) yields:
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b69 · lines 2890–2893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> ,
> for all a,
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b70 · lines 2897–2899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> Ht+1(a) = Ht(a) + ↵
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b71 · lines 2903–2905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> Rt −¯Rt
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b72 · lines 2909–2911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> a=At −⇡t(a)
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b73 · lines 2915–2917 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> #
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b74 · lines 2921–2923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $#
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b75 · lines 2927–2929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> $
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · b76 · lines 2933–2935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> ````text
> which you may recognize as being equivalent to our original algorithm (2.12).
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 61 · book page 39 · visual evidence · lines 2939–2939 · [[AI Engineer - Attachments/RLbook2020.pdf#page=61|PDF page 61]]

> Page inventory records 5 embedded image placements and 13 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=61|View original page]]

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b02 · lines 2950–2952 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> Thus it remains only to show that @ ⇡t(x)
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b03 · lines 2956–2958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @Ht(a) = ⇡t(x)
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b04 · lines 2962–2964 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> a=x −⇡t(a)
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b05 · lines 2968–2971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> , as we assumed.
> Recall the standard quotient rule for derivatives:
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b06 · lines 2975–2977 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> #
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b07 · lines 2981–2983 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> $
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b08 · lines 2987–2989 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @f(x)
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b09 · lines 2993–2995 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @x g(x) −f(x) @g(x)
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b10 · lines 2999–3002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @
> @x
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b11 · lines 3006–3008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> g(x)
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b12 · lines 3012–3016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @x
> g(x)2
> .
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b13 · lines 3020–3022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> f(x)
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b14 · lines 3026–3029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> 3
> =
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b15 · lines 3033–3035 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> Using this, we can write
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b16 · lines 3039–3044 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @⇡t(x)
> @Ht(a) =
> @
> @Ht(a) ⇡t(x)
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b17 · lines 3048–3052 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> =
> @
> @Ht(a)
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b18 · lines 3056–3058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> "
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b19 · lines 3062–3064 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> #
> ````

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b20 · lines 3068–3070 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y)
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b21 · lines 3074–3076 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y)
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b22 · lines 3080–3082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @eHt(x)
> ````

### Evidence r434

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b23 · lines 3086–3089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> eHt(x)
> Pk
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b24 · lines 3093–3095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @Ht(a)
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b25 · lines 3099–3101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> =
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b26 · lines 3105–3107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y) −eHt(x) @ Pk
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b27 · lines 3111–3113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> Pk
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b28 · lines 3117–3119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y)
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b29 · lines 3123–3126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> ⌘2
> (by the quotient rule)
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b30 · lines 3130–3133 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @Ht(a)
> ⇣Pk
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b31 · lines 3137–3139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> =
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b32 · lines 3143–3145 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> @x = ex)
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b33 · lines 3149–3151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> a=xeHt(x) Pk
> ````

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b34 · lines 3155–3157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y)
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b35 · lines 3161–3164 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> ⌘2
> (because @ex
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b36 · lines 3168–3171 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y) −eHt(x)eHt(a)
> ⇣Pk
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b37 · lines 3175–3177 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y)
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b38 · lines 3181–3185 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> =
> a=xeHt(x)
> Pk
> ````

### Evidence r450

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b39 · lines 3189–3191 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> ⌘2
> ````

### Evidence r451

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b40 · lines 3195–3199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> y=1 eHt(y) −
> eHt(x)eHt(a)
> ⇣Pk
> ````

### Evidence r452

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b41 · lines 3203–3206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> =
> a=x⇡t(x) −⇡t(x)⇡t(a)
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b42 · lines 3210–3213 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> .
> Q.E.D.
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b43 · lines 3217–3219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> = ⇡t(x)
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b44 · lines 3223–3225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> a=x −⇡t(a)
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b45 · lines 3229–3231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> #
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b46 · lines 3235–3237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> $
> ````

### Evidence r458

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b47 · lines 3241–3246 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> We have just shown that the expected update of the gradient bandit algorithm
> is equal to the gradient of expected reward, and thus that the algorithm is an
> instance of stochastic gradient ascent. This assures us that the algorithm has robust
> convergence properties.
> ````

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · b48 · lines 3250–3258 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> ````text
> Note that we did not require any properties of the reward baseline other than
> that it does not depend on the selected action. For example, we could have set
> it to zero, or to 1000, and the algorithm would still be an instance of stochastic
> gradient ascent. The choice of the baseline does not a↵ect the expected update
> of the algorithm, but it does a↵ect the variance of the update and thus the rate of
> convergence (as shown, for example, in Figure 2.5). Choosing it as the average of
> the rewards may not be the very best, but it is simple and works well in practice.
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 62 · book page 40 · visual evidence · lines 3262–3262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=62|PDF page 62]]

> Page inventory records 5 embedded image placements and 20 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=62|View original page]]

### Evidence r462

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 63 · book page 41 · b02 · lines 3273–3276 · [[AI Engineer - Attachments/RLbook2020.pdf#page=63|PDF page 63]]

> ````text
> 2.9
> Associative Search (Contextual Bandits)
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 63 · book page 41 · b03 · lines 3280–3289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=63|PDF page 63]]

> ````text
> So far in this chapter we have considered only nonassociative tasks, that is, tasks in which
> there is no need to associate di↵erent actions with di↵erent situations. In these tasks
> the learner either tries to ﬁnd a single best action when the task is stationary, or tries to
> track the best action as it changes over time when the task is nonstationary. However,
> in a general reinforcement learning task there is more than one situation, and the goal
> is to learn a policy: a mapping from situations to the actions that are best in those
> situations. To set the stage for the full problem, we brieﬂy discuss the simplest way in
> which nonassociative tasks extend to the associative setting.
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 63 · book page 41 · b04 · lines 3293–3306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=63|PDF page 63]]

> ````text
> As an example, suppose there are several di↵erent k-armed bandit tasks, and that on
> each step you confront one of these chosen at random. Thus, the bandit task changes
> randomly from step to step. If the probabilities with which each task is selected for you
> do not change over time, this would appear as a single stationary k-armed bandit task,
> and you could use one of the methods described in this chapter. Now suppose, however,
> that when a bandit task is selected for you, you are given some distinctive clue about its
> identity (but not its action values). Maybe you are facing an actual slot machine that
> changes the color of its display as it changes its action values. Now you can learn a policy
> associating each task, signaled by the color you see, with the best action to take when
> facing that task—for instance, if red, select arm 1; if green, select arm 2. With the right
> policy you can usually do much better than you could in the absence of any information
> distinguishing one bandit task from another.
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 63 · book page 41 · b05 · lines 3310–3315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=63|PDF page 63]]

> ````text
> This is an example of an associative search task, so called because it involves both
> trial-and-error learning to search for the best actions, and association of these actions
> with the situations in which they are best. Associative search tasks are often now called
> contextual bandits in the literature. Associative search tasks are intermediate between
> ````

### Evidence r466

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 63 · book page 41 · b06 · lines 3319–3326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=63|PDF page 63]]

> ````text
> the k-armed bandit problem and the full reinforcement learning problem. They are like
> the full reinforcement learning problem in that they involve learning a policy, but they
> are also like our version of the k-armed bandit problem in that each action a↵ects only
> the immediate reward. If actions are allowed to a↵ect the next situation as well as the
> reward, then we have the full reinforcement learning problem. We present this problem
> in the next chapter and consider its ramiﬁcations throughout the rest of the book.
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 63 · book page 41 · b07 · lines 3330–3332 · [[AI Engineer - Attachments/RLbook2020.pdf#page=63|PDF page 63]]

> ````text
> Exercise 2.10 Suppose you face a 2-armed bandit task whose true action values change
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 63 · book page 41 · b08 · lines 3336–3346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=63|PDF page 63]]

> ````text
> randomly from time step to time step. Speciﬁcally, suppose that, for any time step,
> the true values of actions 1 and 2 are respectively 10 and 20 with probability 0.5 (case
> A), and 90 and 80 with probability 0.5 (case B). If you are not able to tell which case
> you face at any step, what is the best expected reward you can achieve and how should
> you behave to achieve it? Now suppose that on each step you are told whether you are
> facing case A or case B (although you still don’t know the true action values). This is an
> associative search task. What is the best expected reward you can achieve in this task,
> and how should you behave to achieve it?
> ⇤
> ````

### Evidence r472

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b03 · lines 3368–3370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> We have presented in this chapter several simple ways of balancing exploration and
> ````

### Evidence r473

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b04 · lines 3374–3381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> exploitation. The "-greedy methods choose randomly a small fraction of the time, whereas
> UCB methods choose deterministically but achieve exploration by subtly favoring at each
> step the actions that have so far received fewer samples. Gradient bandit algorithms
> estimate not action values, but action preferences, and favor the more preferred actions
> in a graded, probabilistic manner using a soft-max distribution. The simple expedient of
> initializing estimates optimistically causes even greedy methods to explore signiﬁcantly.
> ````

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b05 · lines 3385–3393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> It is natural to ask which of these methods is best. Although this is a diﬃcult question
> to answer in general, we can certainly run them all on the 10-armed testbed that we
> have used throughout this chapter and compare their performances. A complication is
> that they all have a parameter; to get a meaningful comparison we have to consider
> their performance as a function of their parameter. Our graphs so far have shown the
> course of learning over time for each algorithm and parameter setting, to produce a
> learning curve for that algorithm and parameter setting. If we plotted learning curves
> ````

### Evidence r475

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b06 · lines 3397–3407 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> for all algorithms and all parameter settings, then the graph would be too complex and
> crowded to make clear comparisons. Instead we summarize a complete learning curve
> by its average value over the 1000 steps; this value is proportional to the area under the
> learning curve. Figure 2.6 shows this measure for the various bandit algorithms from
> this chapter, each as a function of its own parameter shown on a single scale on the
> x-axis. This kind of graph is called a parameter study. Note that the parameter values
> are varied by factors of two and presented on a log scale. Note also the characteristic
> inverted-U shapes of each algorithm’s performance; all the algorithms perform best at
> an intermediate value of their parameter, neither too large nor too small. In assessing
> ````

### Evidence r476

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b07 · lines 3411–3413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 1.5
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b08 · lines 3417–3419 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> greedy with
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b09 · lines 3423–3425 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> UCB
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b10 · lines 3429–3431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 1.4
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b11 · lines 3435–3438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> optimistic
> initialization
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b12 · lines 3442–3444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> α = 0.1
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b13 · lines 3448–3450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> Average
> ````

### Evidence r483

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b14 · lines 3454–3456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 1.3
> ````

### Evidence r484

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b15 · lines 3460–3462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 휀-greedy
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b16 · lines 3466–3468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> gradient
> ````

### Evidence r486

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b17 · lines 3472–3474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> bandit
> ````

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b18 · lines 3478–3480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 1.2
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b19 · lines 3484–3488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> reward
> over ﬁrst 
> 1000 steps
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b20 · lines 3492–3494 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 1.1
> ````

### Evidence r490

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b21 · lines 3498–3500 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 1
> ````

### Evidence r491

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b22 · lines 3504–3516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> 1
> 2
> 4
> 1/2
> 1/4
> 1/8
> 1/16
> 1/32
> 1/64
> 1/128
> " ↵c Q0
> ````

### Evidence r492

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · b23 · lines 3520–3524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> ````text
> Figure 2.6: A parameter study of the various bandit algorithms presented in this chapter.
> Each point is the average reward obtained over 1000 steps with a particular algorithm at a
> particular setting of its parameter.
> ````

### Evidence r493

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 64 · book page 42 · visual evidence · lines 3528–3528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=64|PDF page 64]]

> Page inventory records 0 embedded image placements and 25 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=64|View original page]]

### Evidence r495

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 65 · book page 43 · b02 · lines 3539–3544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=65|PDF page 65]]

> ````text
> a method, we should attend not just to how well it does at its best parameter setting,
> but also to how sensitive it is to its parameter value. All of these algorithms are fairly
> insensitive, performing well over a range of parameter values varying by about an order
> of magnitude. Overall, on this problem, UCB seems to perform best.
> ````

### Evidence r496

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 65 · book page 43 · b03 · lines 3548–3555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=65|PDF page 65]]

> ````text
> Despite their simplicity, in our opinion the methods presented in this chapter can
> fairly be considered the state of the art. There are more sophisticated methods, but their
> complexity and assumptions make them impractical for the full reinforcement learning
> problem that is our real focus. Starting in Chapter 5 we present learning methods for
> solving the full reinforcement learning problem that use in part the simple methods
> explored in this chapter.
> ````

### Evidence r497

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 65 · book page 43 · b04 · lines 3559–3563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=65|PDF page 65]]

> ````text
> Although the simple methods explored in this chapter may be the best we can do
> at present, they are far from a fully satisfactory solution to the problem of balancing
> exploration and exploitation.
> ````

### Evidence r498

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 65 · book page 43 · b05 · lines 3567–3575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=65|PDF page 65]]

> ````text
> One well-studied approach to balancing exploration and exploitation in k-armed bandit
> problems is to compute a special kind of action value called a Gittins index. In certain
> important special cases, this computation is tractable and leads directly to optimal
> solutions, although it does require complete knowledge of the prior distribution of possible
> problems, which we generally assume is not available. In addition, neither the theory
> nor the computational tractability of this approach appear to generalize to the full
> reinforcement learning problem that we consider in the rest of the book.
> ````

### Evidence r499

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 65 · book page 43 · b06 · lines 3579–3588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=65|PDF page 65]]

> ````text
> The Gittins-index approach is an instance of Bayesian methods, which assume a known
> initial distribution over the action values and then update the distribution exactly after
> each step (assuming that the true action values are stationary). In general, the update
> computations can be very complex, but for certain special distributions (called conjugate
> priors) they are easy. One possibility is to then select actions at each step according
> to their posterior probability of being the best action. This method, sometimes called
> posterior sampling or Thompson sampling, often performs similarly to the best of the
> distribution-free methods we have presented in this chapter.
> ````

### Evidence r500

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 65 · book page 43 · b07 · lines 3592–3602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=65|PDF page 65]]

> ````text
> In the Bayesian setting it is even conceivable to compute the optimal balance between
> exploration and exploitation. One can compute for any possible action the probability
> of each possible immediate reward and the resultant posterior distributions over action
> values. This evolving distribution becomes the information state of the problem. Given
> a horizon, say of 1000 steps, one can consider all possible actions, all possible resulting
> rewards, all possible next actions, all next rewards, and so on for all 1000 steps. Given
> the assumptions, the rewards and probabilities of each possible chain of events can be
> determined; one need only pick the best. But the tree of possibilities grows extremely
> rapidly; even if there were only two actions and two rewards, the tree would have 22000
> ````

### Evidence r501

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 65 · book page 43 · b08 · lines 3606–3613 · [[AI Engineer - Attachments/RLbook2020.pdf#page=65|PDF page 65]]

> ````text
> leaves. It is generally not feasible to perform this immense computation exactly, but
> perhaps it could be approximated eﬃciently. This approach would e↵ectively turn the
> bandit problem into an instance of the full reinforcement learning problem. In the end, we
> may be able to use approximate reinforcement learning methods such as those presented
> in Part II of this book to approach this optimal solution. But that is a topic for research
> and beyond the scope of this introductory book.
> ````

### Evidence r504

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b02 · lines 3628–3630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> Exercise 2.11 (programming) Make a ﬁgure analogous to Figure 2.6 for the nonstationary
> ````

### Evidence r505

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b03 · lines 3634–3639 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> case outlined in Exercise 2.5. Include the constant-step-size "-greedy algorithm with
> ↵=0.1. Use runs of 200,000 steps and, as a performance measure for each algorithm and
> parameter setting, use the average reward over the last 100,000 steps.
> ⇤
> ````

### Evidence r507

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b05 · lines 3649–3657 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> 2.1
> Bandit problems have been studied in statistics, engineering, and psychology. In
> statistics, bandit problems fall under the heading “sequential design of experi-
> ments,” introduced by Thompson (1933, 1934) and Robbins (1952), and studied
> by Bellman (1956). Berry and Fristedt (1985) provide an extensive treatment of
> bandit problems from the perspective of statistics. Narendra and Thathachar
> (1989) treat bandit problems from the engineering perspective, providing a good
> ````

### Evidence r508

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b06 · lines 3661–3665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> discussion of the various theoretical traditions that have focused on them. In
> psychology, bandit problems have played roles in statistical learning theory (e.g.,
> Bush and Mosteller, 1955; Estes, 1950).
> ````

### Evidence r509

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b07 · lines 3669–3678 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> The term greedy is often used in the heuristic search literature (e.g., Pearl, 1984).
> The conﬂict between exploration and exploitation is known in control engineering
> as the conﬂict between identiﬁcation (or estimation) and control (e.g., Witten,
> 1976b). Feldbaum (1965) called it the dual control problem, referring to the
> need to solve the two problems of identiﬁcation and control simultaneously when
> trying to control a system under uncertainty. In discussing aspects of genetic
> algorithms, Holland (1975) emphasized the importance of this conﬂict, referring
> to it as the conﬂict between the need to exploit and the need for new information.
> ````

### Evidence r510

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b08 · lines 3682–3689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> 2.2
> Action-value methods for our k-armed bandit problem were ﬁrst proposed by
> Thathachar and Sastry (1985). These are often called estimator algorithms in the
> learning automata literature. The term action value is due to Watkins (1989).
> The ﬁrst to use "-greedy methods may also have been Watkins (1989, p. 187),
> but the idea is so simple that some earlier use seems likely.
> ````

### Evidence r511

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b09 · lines 3693–3697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> 2.4–5
> This material falls under the general heading of stochastic iterative algorithms,
> which is well covered by Bertsekas and Tsitsiklis (1996).
> ````

### Evidence r512

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b10 · lines 3701–3704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> 2.6
> Optimistic initialization was used in reinforcement learning by Sutton (1996).
> ````

### Evidence r513

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b11 · lines 3708–3714 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> 2.7
> Early work on using estimates of the upper conﬁdence bound to select actions
> was done by Lai and Robbins (1985), Kaelbling (1993b), and Agrawal (1995).
> The UCB algorithm we present here is called UCB1 in the literature and was
> ﬁrst developed by Auer, Cesa-Bianchi and Fischer (2002).
> ````

### Evidence r514

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 66 · book page 44 · b12 · lines 3718–3724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=66|PDF page 66]]

> ````text
> 2.8
> Gradient bandit algorithms are a special case of the gradient-based reinforcement
> learning algorithms introduced by Williams (1992) that later developed into the
> actor–critic and policy-gradient algorithms that we treat later in this book. Our
> development here was inﬂuenced by that by Balaraman Ravindran (personal
> ````

### Evidence r517

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 67 · book page 45 · b02 · lines 3739–3744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=67|PDF page 67]]

> ````text
> communication). Further discussion of the choice of baseline is provided by
> Greensmith, Bartlett, and Baxter (2002, 2004) and by Dick (2015).
> Early
> systematic studies of algorithms like this were done by Sutton (1984).
> ````

### Evidence r518

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 67 · book page 45 · b03 · lines 3748–3751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=67|PDF page 67]]

> ````text
> The term soft-max for the action selection rule (2.11) is due to Bridle (1990).
> This rule appears to have been ﬁrst proposed by Luce (1959).
> ````

### Evidence r519

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 67 · book page 45 · b04 · lines 3755–3769 · [[AI Engineer - Attachments/RLbook2020.pdf#page=67|PDF page 67]]

> ````text
> 2.9
> The term associative search and the corresponding problem were introduced by
> Barto, Sutton, and Brouwer (1981). The term associative reinforcement learning
> has also been used for associative search (Barto and Anandan, 1985), but we
> prefer to reserve that term as a synonym for the full reinforcement learning
> problem (as in Sutton, 1984). (And, as we noted, the modern literature also
> uses the term “contextual bandits” for this problem.) We note that Thorndike’s
> Law of E↵ect (quoted in Chapter 1) describes associative search by referring
> to the formation of associative links between situations (states) and actions.
> According to the terminology of operant, or instrumental, conditioning (e.g.,
> Skinner, 1938), a discriminative stimulus is a stimulus that signals the presence
> of a particular reinforcement contingency. In our terms, di↵erent discriminative
> stimuli correspond to di↵erent states.
> ````

### Evidence r520

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 67 · book page 45 · b05 · lines 3773–3783 · [[AI Engineer - Attachments/RLbook2020.pdf#page=67|PDF page 67]]

> ````text
> 2.10
> Bellman (1956) was the ﬁrst to show how dynamic programming could be used
> to compute the optimal balance between exploration and exploitation within a
> Bayesian formulation of the problem. The Gittins index approach is due to Gittins
> and Jones (1974). Du↵(1995) showed how it is possible to learn Gittins indices
> for bandit problems through reinforcement learning. The survey by Kumar (1985)
> provides a good discussion of Bayesian and non-Bayesian approaches to these
> problems. The term information state comes from the literature on partially
> observable MDPs; see, for example, Lovejoy (1991).
> ````

### Evidence r521

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH02 Multi-armed Bandits|Source note]] · PDF page 67 · book page 45 · b06 · lines 3787–3799 · [[AI Engineer - Attachments/RLbook2020.pdf#page=67|PDF page 67]]

> ````text
> Other theoretical research focuses on the eﬃciency of exploration, usually ex-
> pressed as how quickly an algorithm can approach an optimal decision-making
> policy. One way to formalize exploration eﬃciency is by adapting to reinforcement
> learning the notion of sample complexity for a supervised learning algorithm,
> which is the number of training examples the algorithm needs to attain a desired
> degree of accuracy in learning the target function. A deﬁnition of the sample
> complexity of exploration for a reinforcement learning algorithm is the number of
> time steps in which the algorithm does not select near-optimal actions (Kakade,
> 2003). Li (2012) discusses this and several other approaches in a survey of theo-
> retical approaches to exploration eﬃciency in reinforcement learning. A thorough
> modern treatment of Thompson sampling is provided by Russo et al. (2018).
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch02",
  "raw": "Sutton and Barto — RLbook — CH02 Multi-armed Bandits.md",
  "title": "Sutton and Barto · Multi-armed Bandits (PDF 45–68)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 45,
    "last": 68
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-bandit-chapter": [
      "Sutton and Barto Chapter 2 on bandits",
      "artifact",
      "Explores the evaluative nature of reward feedback through bandit problems."
    ],
    "k-armed-bandit": [
      "k-armed bandit",
      "task",
      "Repeatedly choose among k actions and receive a sampled reward from the chosen arm."
    ],
    "bandit-action-value": [
      "Bandit action value",
      "metric",
      "Expected immediate reward conditioned on selecting a particular arm."
    ],
    "incremental-sample-average": [
      "Incremental sample averaging",
      "method",
      "Update the estimated mean of observed rewards using step size equal to one over the new sample count."
    ],
    "epsilon-greedy": [
      "Epsilon-greedy action selection",
      "method",
      "With probability epsilon choose uniformly at random; otherwise choose greedily with tie handling."
    ],
    "bandit-ten-arm-testbed": [
      "Sutton and Barto 10-armed testbed",
      "experiment",
      "Averages 2,000 independently generated normal-reward bandit tasks using repeated steps per task."
    ],
    "constant-step-size-recency": [
      "Constant-step-size recency weighting",
      "method",
      "Use a constant gain so recent samples contribute more heavily than older ones."
    ],
    "stochastic-approximation-step-condition": [
      "Stochastic approximation step-size conditions",
      "rule",
      "Under appropriate stationary assumptions, step sizes sum to infinity while their squares sum to a finite amount."
    ],
    "optimistic-initial-values": [
      "Optimistic initial action values",
      "method",
      "Seed estimates above realistic rewards so greedy selections initially visit underestimated alternatives."
    ],
    "upper-confidence-bound-bandit": [
      "Upper-confidence-bound action selection",
      "method",
      "Choose the arm with its largest estimated value plus a count-based uncertainty bonus."
    ],
    "gradient-bandit": [
      "Gradient bandit",
      "method",
      "Learn relative action preferences using stochastic ascent on expected reward and a softmax policy."
    ],
    "bandit-average-reward-baseline": [
      "Gradient bandit reward baseline",
      "artifact",
      "Action-independent reference reward used to center the gradient update."
    ],
    "contextual-bandit": [
      "Contextual bandit",
      "task",
      "Observe current context before selecting an arm and improving immediate reward."
    ],
    "bandit-incremental-workflow": [
      "Incremental epsilon-greedy bandit workflow",
      "process",
      "Select an arm, observe reward, update its visit count and target estimate, and repeat."
    ],
    "bandit-pick-arm": [
      "Select bandit arm",
      "step",
      "Follow epsilon-greedy choice from the current estimates."
    ],
    "bandit-observe-arm-reward": [
      "Observe selected arm reward",
      "step",
      "Execute the selected action and record the resulting scalar reward."
    ],
    "bandit-update-arm": [
      "Update selected arm estimate",
      "step",
      "Increment the count and take a sample averaging update for that arm."
    ],
    "greedy-action-selection": [
      "Greedy action selection",
      "method",
      "Chooses an action tied for the highest current estimated value."
    ],
    "rl-sample-average-action-value": [
      "Sample-average value estimate",
      "method",
      "Mean of the rewards observed for a given action, with a default estimate before the first reward."
    ],
    "gittins-index": [
      "Gittins index",
      "method",
      "An index policy that yields optimal choices in tractable special cases of the bandit problem with known priors."
    ],
    "bayesian-bandit-posterior": [
      "Bayesian bandit posterior",
      "state",
      "A belief distribution over action values updated from observed rewards that can serve as the information state."
    ],
    "rl-dual-control": [
      "Dual control problem",
      "problem",
      "Identifying a system while choosing how to control it."
    ],
    "bandit-nonstationary-testbed": [
      "Nonstationary bandit testbed exercise",
      "experiment",
      "A proposed benchmark with initially equal action values that evolve independently as random walks."
    ],
    "rlbook-tabular-part": [
      "Part I: Tabular solution methods",
      "artifact",
      "Exact-state methods for bandits and finite MDPs, with planning and learning combinations."
    ],
    "rlbook-bandit-exercises": [
      "Bandit exercises",
      "task",
      "Problems about action selection, weighting, contextual information and empirical comparisons."
    ],
    "unbiased-recency-average": [
      "Unbiased constant-step-size trick",
      "method",
      "Normalizes a constant step size by a running trace to remove initial-value weight."
    ],
    "bandit-parameter-comparison": [
      "Bandit parameter study",
      "experiment",
      "Compares average reward over the first 1,000 steps over each method's parameter range."
    ],
    "gradient-bandit-derivation": [
      "Gradient bandit derivation",
      "artifact",
      "Differentiates the expected reward under a softmax and substitutes a sampled reward."
    ],
    "bandit-sample-complexity": [
      "Bandit exploration sample complexity",
      "concept",
      "Analyzes the number of actions or samples needed to find a sufficiently good decision with high probability."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-bandit-chapter",
      "description",
      [
        "r08",
        "r11"
      ]
    ],
    [
      "rlbook-bandit-chapter",
      "uses",
      "k-armed-bandit",
      "definition",
      [
        "r03",
        "r10",
        "r11",
        "r12",
        "r14",
        "r18"
      ]
    ],
    [
      "k-armed-bandit",
      "uses",
      "rl-exploration-exploitation",
      "definition",
      [
        "r21",
        "r26",
        "r27"
      ]
    ],
    [
      "k-armed-bandit",
      "has_metric",
      "bandit-action-value",
      "definition",
      [
        "r19",
        "r30"
      ]
    ],
    [
      "incremental-sample-average",
      "uses",
      "bandit-action-value",
      "definition",
      [
        "r114",
        "r117",
        "r118"
      ]
    ],
    [
      "epsilon-greedy",
      "addresses",
      "rl-exploration-exploitation",
      "definition",
      [
        "r46",
        "r473"
      ]
    ],
    [
      "bandit-ten-arm-testbed",
      "compares",
      "epsilon-greedy",
      "reported",
      [
        "r49",
        "r50",
        "r74",
        "r102",
        "r105",
        "r106"
      ]
    ],
    [
      "bandit-ten-arm-testbed",
      "has_value",
      {
        "value": 2000,
        "datatype": "integer",
        "unit": "independent bandit tasks"
      },
      "reported",
      [
        "r102"
      ]
    ],
    [
      "bandit-ten-arm-testbed",
      "has_value",
      {
        "value": 10,
        "datatype": "integer",
        "unit": "arms per task"
      },
      "reported",
      [
        "r70"
      ]
    ],
    [
      "bandit-ten-arm-testbed",
      "has_value",
      {
        "value": "q*(a) sampled independently from Normal(0,1); rewards sampled from Normal(q*(a),1)",
        "datatype": "math"
      },
      "reported",
      [
        "r70",
        "r73"
      ]
    ],
    [
      "incremental-sample-average",
      "has_value",
      {
        "value": "Q(n+1) = Q(n) + (1/n)[R(n) − Q(n)]",
        "datatype": "math"
      },
      "definition",
      [
        "r114",
        "r117",
        "r118",
        "r168"
      ]
    ],
    [
      "constant-step-size-recency",
      "addresses",
      "k-armed-bandit",
      "recommendation",
      [
        "r178",
        "r179",
        "r200"
      ],
      {
        "scope": "Nonstationary rewards."
      }
    ],
    [
      "constant-step-size-recency",
      "has_value",
      {
        "value": "Q(n+1) = Q(n) + α[R(n) − Q(n)], with 0 < α ≤ 1",
        "datatype": "math"
      },
      "definition",
      [
        "r179",
        "r200"
      ]
    ],
    [
      "incremental-sample-average",
      "applies",
      "stochastic-approximation-step-condition",
      "description",
      [
        "r201",
        "r202"
      ]
    ],
    [
      "optimistic-initial-values",
      "addresses",
      "rl-exploration-exploitation",
      "description",
      [
        "r219",
        "r220",
        "r221",
        "r244"
      ],
      {
        "limitation": "Initial exploration is temporary and does not by itself adapt to later changes."
      }
    ],
    [
      "bandit-ten-arm-testbed",
      "evaluates",
      "optimistic-initial-values",
      "reported",
      [
        "r221",
        "r241"
      ]
    ],
    [
      "upper-confidence-bound-bandit",
      "addresses",
      "rl-exploration-exploitation",
      "description",
      [
        "r252",
        "r265",
        "r266"
      ]
    ],
    [
      "upper-confidence-bound-bandit",
      "has_value",
      {
        "value": "A(t) = argmax_a [Q(t,a) + c √(ln(t)/N(t,a))]",
        "datatype": "math"
      },
      "definition",
      [
        "r265",
        "r266"
      ],
      {
        "condition": "Handle untried arms as maximizers."
      }
    ],
    [
      "bandit-ten-arm-testbed",
      "compares",
      "upper-confidence-bound-bandit",
      "reported",
      [
        "r267",
        "r278"
      ]
    ],
    [
      "gradient-bandit",
      "uses",
      "rl-policy",
      "definition",
      [
        "r282",
        "r283",
        "r287",
        "r290"
      ],
      {
        "mechanism": "Softmax of preferences, not regression to each arm's reward mean."
      }
    ],
    [
      "gradient-bandit",
      "uses",
      "bandit-average-reward-baseline",
      "definition",
      [
        "r290",
        "r303",
        "r323",
        "r325",
        "r356",
        "r458",
        "r459"
      ],
      {
        "property": "An action-independent baseline leaves the expected gradient unchanged."
      }
    ],
    [
      "contextual-bandit",
      "subtype_of",
      "k-armed-bandit",
      "definition",
      [
        "r462",
        "r463",
        "r464",
        "r465"
      ],
      {
        "scope": "Context-conditioned immediate decisions; action selection does not drive a future state transition in this framing."
      }
    ],
    [
      "bandit-pick-arm",
      "applies",
      "epsilon-greedy",
      "description",
      [
        "r168"
      ]
    ],
    [
      "bandit-observe-arm-reward",
      "produces",
      "rl-reward-signal",
      "description",
      [
        "r168"
      ]
    ],
    [
      "bandit-update-arm",
      "applies",
      "incremental-sample-average",
      "description",
      [
        "r118",
        "r168"
      ]
    ],
    [
      "rlbook-bandit-chapter",
      "uses",
      "bandit-ten-arm-testbed",
      "reported",
      [
        "r474",
        "r475",
        "r492",
        "r495"
      ]
    ],
    [
      "bandit-incremental-workflow",
      "has_step",
      "bandit-pick-arm",
      "description",
      [
        "r168"
      ]
    ],
    [
      "bandit-incremental-workflow",
      "has_step",
      "bandit-observe-arm-reward",
      "description",
      [
        "r168"
      ]
    ],
    [
      "bandit-incremental-workflow",
      "has_step",
      "bandit-update-arm",
      "description",
      [
        "r168"
      ]
    ],
    [
      "bandit-pick-arm",
      "precedes",
      "bandit-observe-arm-reward",
      "description",
      [
        "r168"
      ],
      {
        "workflow": "bandit-incremental-workflow"
      }
    ],
    [
      "bandit-observe-arm-reward",
      "precedes",
      "bandit-update-arm",
      "description",
      [
        "r168"
      ],
      {
        "workflow": "bandit-incremental-workflow"
      }
    ],
    [
      "bandit-update-arm",
      "repeats",
      "bandit-pick-arm",
      "description",
      [
        "r168"
      ],
      {
        "workflow": "bandit-incremental-workflow",
        "condition": "At the next bandit play."
      }
    ],
    [
      "k-armed-bandit",
      "uses",
      "bandit-action-value",
      "definition",
      [
        "r15"
      ],
      {
        "condition": "Each action has a stationary reward distribution in the initial formulation."
      }
    ],
    [
      "greedy-action-selection",
      "uses",
      "bandit-action-value",
      "definition",
      [
        "r22",
        "r39",
        "r42"
      ],
      {
        "selection": "Select any maximizing action, breaking ties arbitrarily."
      }
    ],
    [
      "epsilon-greedy",
      "uses",
      "greedy-action-selection",
      "definition",
      [
        "r42",
        "r43"
      ],
      {
        "condition": "Greedy selection with probability 1−ε, otherwise sample an action uniformly."
      }
    ],
    [
      "rl-sample-average-action-value",
      "has_constraint",
      {
        "value": "Observations of the action accumulate under the stationary reward distribution.",
        "datatype": "text"
      },
      "description",
      [
        "r38"
      ],
      {
        "result": "The law of large numbers gives convergence of the sample mean when the number of observations tends to infinity."
      }
    ],
    [
      "incremental-sample-average",
      "implements",
      "rl-sample-average-action-value",
      "description",
      [
        "r111",
        "r151",
        "r162",
        "r163"
      ],
      {
        "storage": "Current estimate and count",
        "update_cost": "Constant per observed reward"
      }
    ],
    [
      "stochastic-approximation-step-condition",
      "supports",
      "rl-sample-average-action-value",
      "description",
      [
        "r210",
        "r212"
      ],
      {
        "mechanism": "Divergent total step ensures old conditions can be overcome and square-summability makes eventual steps sufficiently small."
      }
    ],
    [
      "constant-step-size-recency",
      "supports",
      "bandit-nonstationary-testbed",
      "proposal",
      [
        "r212",
        "r215",
        "r505"
      ],
      {
        "scope": "Repeat the parameter comparison on nonstationary runs of 200,000 steps, measuring average reward over the last 100,000 steps."
      }
    ],
    [
      "upper-confidence-bound-bandit",
      "addresses",
      "rl-exploration-exploitation",
      "description",
      [
        "r253",
        "r262"
      ],
      {
        "mechanism": "Use current estimates and sampling counts to explore promising actions with uncertain values."
      }
    ],
    [
      "upper-confidence-bound-bandit",
      "has_value",
      {
        "value": "UCB1",
        "datatype": "text"
      },
      "reported",
      [
        "r513"
      ],
      {
        "attribution": "Auer, Cesa-Bianchi, and Fischer, 2002"
      }
    ],
    [
      "contextual-bandit",
      "uses",
      "rl-policy",
      "definition",
      [
        "r466",
        "r468"
      ],
      {
        "scope": "The situation can affect the best action, but action affects the immediate reward only."
      }
    ],
    [
      "gittins-index",
      "addresses",
      "rl-exploration-exploitation",
      "description",
      [
        "r498",
        "r499",
        "r520"
      ],
      {
        "condition": "Known prior over action values and the assumptions of the tractable bandit case."
      }
    ],
    [
      "gittins-index",
      "uses",
      "bayesian-bandit-posterior",
      "description",
      [
        "r498",
        "r499"
      ]
    ],
    [
      "dynamic-programming-rl",
      "uses",
      "bayesian-bandit-posterior",
      "description",
      [
        "r500",
        "r501",
        "r520"
      ],
      {
        "condition": "A planning horizon and a model of each action’s possible rewards and posteriors",
        "limitation": "Exact tree computation is generally intractable."
      }
    ],
    [
      "rl-exploration-exploitation",
      "instance_of",
      "rl-dual-control",
      "description",
      [
        "r509"
      ],
      {
        "context": "Terminology from control engineering"
      }
    ],
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-tabular-part",
      "description",
      [
        "r01",
        "r02",
        "r03",
        "r04",
        "r05",
        "r06"
      ],
      {
        "scope": "Bandits, finite MDPs, DP, Monte Carlo, TD, n-step learning and Dyna; arrays represent state and action values."
      }
    ],
    [
      "rlbook-tabular-part",
      "contains",
      "rlbook-bandit-chapter",
      "description",
      [
        "r03",
        "r13"
      ],
      {}
    ],
    [
      "k-armed-bandit",
      "has_value",
      {
        "value": "Choose actions repeatedly to maximize expected total reward over a horizon.",
        "datatype": "text"
      },
      "description",
      [
        "r13",
        "r17",
        "r23",
        "r26",
        "r27"
      ],
      {
        "scope": "An exact exploration rule depends on value uncertainty and remaining time; theoretical guarantees can require prior knowledge or stationarity."
      }
    ],
    [
      "rl-sample-average-action-value",
      "has_value",
      {
        "value": "Qₜ(a)=Σᵢ₌₁ᵗ⁻¹ Rᵢ·1{Aᵢ=a}/Σᵢ₌₁ᵗ⁻¹ 1{Aᵢ=a}",
        "datatype": "math"
      },
      "definition",
      [
        "r28",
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
        "r44"
      ],
      {
        "equation": "2.1",
        "scope": "Use a default estimate when the denominator is zero."
      }
    ],
    [
      "greedy-action-selection",
      "has_value",
      {
        "value": "Aₜ∈argmaxₐ Qₜ(a)",
        "datatype": "math"
      },
      "definition",
      [
        "r39",
        "r40",
        "r41",
        "r42",
        "r43"
      ],
      {
        "equation": "2.2",
        "ties": "Break ties arbitrarily or randomly."
      }
    ],
    [
      "bandit-ten-arm-testbed",
      "uses",
      "bandit-action-value",
      "observation",
      [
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
        "r66",
        "r67",
        "r68",
        "r69",
        "r70",
        "r71",
        "r73"
      ],
      {
        "figure": "2.1",
        "scope": "Ten true means independently sampled from N(0,1); each observed reward drawn from N(q*(Aₜ),1), in 2,000 independent problems with 1,000 steps each."
      }
    ],
    [
      "bandit-ten-arm-testbed",
      "evaluates",
      "epsilon-greedy",
      "observation",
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
        "r105",
        "r106"
      ],
      {
        "figure": "2.2",
        "metric": "Mean reward and percent selecting the true best arm",
        "result": "Greedy rises quickly but can become stuck. ε=.1 has larger reward and optimal-arm frequency over the displayed horizon than ε=.01, which continues improving."
      }
    ],
    [
      "incremental-sample-average",
      "has_value",
      {
        "value": "Qₙ₊₁=Qₙ+(Rₙ−Qₙ)/n",
        "datatype": "math"
      },
      "definition",
      [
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
        "r164"
      ],
      {
        "equation": "2.3",
        "scope": "Add Rₙ to the accumulated sum (n−1)Qₙ then divide by n; prior estimate cancels on the first observation."
      }
    ],
    [
      "incremental-sample-average",
      "has_value",
      {
        "value": "Estimate ← old estimate + step size × (target − old estimate).",
        "datatype": "text"
      },
      "description",
      [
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
        "r197"
      ],
      {
        "scope": "For a simple ε-greedy bandit, update only the selected arm and use the reciprocal of its updated count."
      }
    ],
    [
      "constant-step-size-recency",
      "has_value",
      {
        "value": "Qₙ₊₁=Qₙ+α(Rₙ−Qₙ)=(1−α)ⁿQ₁+Σᵢ₌₁ⁿ α(1−α)ⁿ⁻ⁱRᵢ",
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
        "r188",
        "r189",
        "r190",
        "r191",
        "r192",
        "r193",
        "r194",
        "r195",
        "r196",
        "r197",
        "r199",
        "r200"
      ],
      {
        "equations": "2.5–2.6",
        "scope": "Constant step size creates exponentially decaying weight on past observations and initialization."
      }
    ],
    [
      "stochastic-approximation-step-condition",
      "has_value",
      {
        "value": "Σₙ αₙ(a)=∞ and Σₙ αₙ(a)²<∞",
        "datatype": "math"
      },
      "definition",
      [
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
        "r216"
      ],
      {
        "equation": "2.7",
        "scope": "The sample mean step size 1/n satisfies both; a positive constant step size fails square summability and can track drift."
      }
    ],
    [
      "optimistic-initial-values",
      "supports",
      "rl-exploration-exploitation",
      "observation",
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
        "r234",
        "r235",
        "r236",
        "r237",
        "r238",
        "r239",
        "r240",
        "r241",
        "r242",
        "r244"
      ],
      {
        "figure": "2.3",
        "scope": "Greedy Q₁=+5 versus ε=.1 with Q₁=0, both α=.1. Optimistic values start above observed rewards, encouraging initial trials; this temporary bonus is unsuited to changes late in learning."
      }
    ],
    [
      "unbiased-recency-average",
      "has_value",
      {
        "value": "ō₀=0; ōₙ=ōₙ₋₁+α(1−ōₙ₋₁); βₙ=α/ōₙ",
        "datatype": "math"
      },
      "definition",
      [
        "r247",
        "r248",
        "r249",
        "r250",
        "r251"
      ],
      {
        "equations": "2.8–2.9",
        "scope": "The first update has β₁=1, eliminating the initial estimate's weight."
      }
    ],
    [
      "upper-confidence-bound-bandit",
      "has_value",
      {
        "value": "Aₜ∈argmaxₐ[Qₜ(a)+c√(ln(t)/Nₜ(a))]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r265",
        "r266",
        "r267"
      ],
      {
        "equation": "2.10",
        "scope": "Treat any untried arm as a maximizer; bonus grows if the arm is skipped and falls when its count increases."
      }
    ],
    [
      "bandit-ten-arm-testbed",
      "evaluates",
      "upper-confidence-bound-bandit",
      "observation",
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
        "r280"
      ],
      {
        "figure": "2.4",
        "scope": "UCB c=2 outperforms ε=.1 after its initial untried-arm phase in this test. The book asks why the spike at step 11 reverses."
      }
    ],
    [
      "gradient-bandit",
      "has_value",
      {
        "value": "πₜ(a)=exp Hₜ(a)/Σ_b exp Hₜ(b); Hₜ₊₁(a)=Hₜ(a)+α(Rₜ−R̄ₜ)(1{a=Aₜ}−πₜ(a))",
        "datatype": "math"
      },
      "definition",
      [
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
        "r305"
      ],
      {
        "equations": "2.11–2.12",
        "scope": "Increase preference for a sampled arm when reward exceeds the baseline, and redistribute through softmax; R̄ₜ is prior reward average, initialized to R₁."
      }
    ],
    [
      "bandit-ten-arm-testbed",
      "evaluates",
      "bandit-average-reward-baseline",
      "observation",
      [
        "r307",
        "r308",
        "r309",
        "r310",
        "r311",
        "r312",
        "r313",
        "r314",
        "r315",
        "r316",
        "r317",
        "r318",
        "r319",
        "r320",
        "r321",
        "r322",
        "r323",
        "r334"
      ],
      {
        "figure": "2.5",
        "scope": "When true values are shifted by +4, the mean baseline gives better optimal-arm rates than a zero baseline at α=.1 and .4."
      }
    ],
    [
      "gradient-bandit",
      "uses",
      "gradient-bandit-derivation",
      "description",
      [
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
        "r334"
      ],
      {}
    ],
    [
      "gradient-bandit-derivation",
      "has_value",
      {
        "value": "∂E[Rₜ]/∂Hₜ(a)=Σₓ(q*(x)−Bₜ)∂πₜ(x)/∂Hₜ(a)=E[(Rₜ−R̄ₜ)(1{a=Aₜ}−πₜ(a))]",
        "datatype": "math"
      },
      "definition",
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
        "r350",
        "r351",
        "r352",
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
        "r411"
      ],
      {
        "scope": "Baseline vanishes since probability derivatives sum to zero; convert the sum to an expectation by multiplying and dividing by action probability and use the reward as an unbiased observation of its action mean."
      }
    ],
    [
      "gradient-bandit-derivation",
      "has_value",
      {
        "value": "∂πₜ(x)/∂Hₜ(a)=πₜ(x)[1{a=x}−πₜ(a)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r427",
        "r428",
        "r429",
        "r430",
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
        "r454",
        "r455",
        "r456",
        "r457",
        "r458",
        "r459",
        "r460"
      ],
      {
        "scope": "Quotient rule on the exponential numerator and partition sum. Action-independent baselines preserve the expected gradient."
      }
    ],
    [
      "bandit-parameter-comparison",
      "evaluates",
      "bandit-ten-arm-testbed",
      "observation",
      [
        "r472",
        "r473",
        "r474",
        "r475",
        "r476",
        "r477",
        "r478",
        "r479",
        "r480",
        "r481",
        "r482",
        "r483",
        "r484",
        "r485",
        "r486",
        "r487",
        "r488",
        "r489",
        "r490",
        "r491",
        "r492",
        "r493",
        "r495",
        "r496",
        "r497"
      ],
      {
        "scope": "Log-scale parameter sweep compares ε-greedy, optimistic actions, UCB and gradient bandit. Compare best performance and sensitivity; intermediate settings gave best first-1,000-step reward in the plotted study."
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Probability of selecting the greedy action with two arms and ε=.5.",
        "datatype": "text"
      },
      "description",
      [
        "r47",
        "r48"
      ],
      {
        "exercise": "2.1"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Identify which actions in the specified a,r sequence were necessarily or possibly exploratory, using initially-zero sample averages.",
        "datatype": "text"
      },
      "description",
      [
        "r107"
      ],
      {
        "exercise": "2.2"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Quantify long-run optimal-action and cumulative reward comparisons for Figure 2.2.",
        "datatype": "text"
      },
      "description",
      [
        "r108",
        "r109"
      ],
      {
        "exercise": "2.3"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Find weighting on rewards when step sizes vary.",
        "datatype": "text"
      },
      "description",
      [
        "r213",
        "r214"
      ],
      {
        "exercise": "2.4"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Test nonstationary random walks with sample averages and constant steps.",
        "datatype": "text"
      },
      "description",
      [
        "r215"
      ],
      {
        "exercise": "2.5"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Explain early spikes in optimistic initialization.",
        "datatype": "text"
      },
      "description",
      [
        "r245",
        "r246"
      ],
      {
        "exercise": "2.6"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Show the normalized recency average is unbiased by initialization.",
        "datatype": "text"
      },
      "description",
      [
        "r247",
        "r248",
        "r249",
        "r250",
        "r251"
      ],
      {
        "exercise": "2.7"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Explain the UCB step-11 spike and subsequent drop.",
        "datatype": "text"
      },
      "description",
      [
        "r279"
      ],
      {
        "exercise": "2.8"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Derive the binary logistic rule from softmax.",
        "datatype": "text"
      },
      "description",
      [
        "r288",
        "r289"
      ],
      {
        "exercise": "2.9"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Compute best action and reward when two changing contexts are observed versus hidden.",
        "datatype": "text"
      },
      "description",
      [
        "r467",
        "r468"
      ],
      {
        "exercise": "2.10"
      }
    ],
    [
      "rlbook-bandit-exercises",
      "has_value",
      {
        "value": "Repeat the parameter study under nonstationarity over long runs.",
        "datatype": "text"
      },
      "description",
      [
        "r504",
        "r505"
      ],
      {
        "exercise": "2.11"
      }
    ],
    [
      "rlbook-bandit-chapter",
      "has_value",
      {
        "value": "Thompson and Robbins studied sequential experiments; action-value estimator algorithms are attributed to Thathachar and Sastry; Watkins named action values; stochastic approximation underlies incremental updates.",
        "datatype": "text"
      },
      "reported",
      [
        "r507",
        "r508",
        "r510",
        "r511",
        "r512",
        "r514",
        "r517",
        "r518",
        "r519"
      ],
      {
        "scope": "Historical notes credit Sutton for optimistic initialization, Williams for gradient bandits, Luce and Bridle for softmax, and Barto, Sutton and Brouwer for associative search."
      }
    ],
    [
      "bandit-sample-complexity",
      "addresses",
      "rl-exploration-exploitation",
      "description",
      [
        "r521"
      ],
      {
        "scope": "Measure data needed to approach optimal selection, with accuracy and confidence conditions."
      }
    ],
    [
      "bandit-action-value",
      "has_value",
      {
        "value": "q*(a)=E[Rₜ∣Aₜ=a]",
        "datatype": "math"
      },
      "definition",
      [
        "r20"
      ],
      {
        "meaning": "The true action value is the conditional mean reward."
      }
    ],
    [
      "bandit-average-reward-baseline",
      "has_value",
      {
        "value": "In the reported empirical gradient-bandit results, the estimated baseline R̄ₜ included the reward Rₜ from the current step.",
        "datatype": "text"
      },
      "reported",
      [
        "r304"
      ],
      {
        "scope": "Chapter 2 experimental implementation"
      }
    ]
  ],
  "dispositions": {
    "r07": [
      "metadata",
      "The original rendered page was visually verified as blank."
    ],
    "r09": [
      "navigation",
      "Original section or chapter heading."
    ],
    "r16": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r24": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r25": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r45": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r72": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r104": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r110": [
      "navigation",
      "Original section or chapter heading."
    ],
    "r112": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r113": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r165": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r198": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r217": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r218": [
      "navigation",
      "Original section or chapter heading."
    ],
    "r243": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r264": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r281": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r306": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r335": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r412": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r461": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r469": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r470": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r471": [
      "navigation",
      "Original section or chapter heading."
    ],
    "r494": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r502": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r503": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r506": [
      "navigation",
      "Original section or chapter heading."
    ],
    "r515": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r516": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r522": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r523": [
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
  "raw_sha256": "5a7e3c90e51706f154296de358a5efd3d642924b6485f6c780ae1f8dfb32400e",
  "summary_sha256": "3ea85c131d6ee25bc4ebcbbb0d5b7891d68423b295eda1e6bc9c75ab58f2613c"
}
-->
