---
type: kg-source
kg_id: sutton-barto-rlbook-ch17
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 679f2ca1605f55520b5c07a8497b4c914afea15b9e13a0f7930dc934539712c4
summary_sha256: c4b350cd97125b702a4f36a2255f567fe6cd9762108bc176e7544bfe852ee73a
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-planning", "topic/rl-environments"]
source_url: null
published: "2018"
---
# Sutton and Barto · Frontiers (PDF 481–502)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH17 Frontiers|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF pages 481–502]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-frontiers|Sutton and Barto Chapter 17 on frontiers]] · description · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-8f39695c3eb6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-frontiers|Sutton and Barto Chapter 17 on frontiers]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] · definition · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r19|r19]] ^a-713f70abeda4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-cumulant|Cumulant signal]] · definition · scope = The signal may be sound, color, another prediction or another real-valued input. · [[#Evidence r06|r06]] [[#Evidence r19|r19]] [[#Evidence r21|r21]] ^a-8f97844d2383
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-discount|State-dependent discounting]] · definition · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r19|r19]] ^a-cc81c7f8b271
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-target-policy|Target policy]] · definition · [[#Evidence r06|r06]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] ^a-78204838a6d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-auxiliary-task|Auxiliary reinforcement-learning task]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] · proposal · mechanisms = Shared representation learning, anticipatory responses, and learning the state representation. · [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-798975a23fa7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option|Temporally extended option]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-hierarchical-actions|Hierarchical reinforcement learning actions]] · definition · components = Internal policy and state-dependent continuation probability in the chapter’s formulation. A primitive action is a one-step option. · [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] ^a-c1d82a72d55a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-environment-model|Environment model used for planning]] · definition · [[#Evidence r39|r39]] [[#Evidence r45|r45]] [[#Evidence r50|r50]] ^a-c98b3b47ccd5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] · proposal · construction = Use reward as the cumulant for the reward model. For each destination state use a termination-weighted indicator as the transition cumulant. · [[#Evidence r77|r77]] [[#Evidence r219|r219]] [[#Evidence r221|r221]] ^a-6f309d95b341
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-with-options|Planning with options]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] · definition · [[#Evidence r53|r53]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] ^a-1e64f13f211c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-with-options|Planning with options]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-iteration|Value iteration]] · description · scope = All primitive actions allow convergence to the usual optimal value; restricting options instead optimizes within the restricted hierarchy. · [[#Evidence r76|r76]] ^a-5033d090be1c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-history-markov-state|Predictively sufficient Markov state]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-observation-action-history|Observation–action history]] · definition · [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] ^a-a303906ed65b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-history-markov-state|Predictively sufficient Markov state]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-predictive-test|Predictive state test]] · definition · [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] ^a-cd43dcde472c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-update-function|Recursive state-update function]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-history-markov-state|Predictively sufficient Markov state]] · proposal · scope = The recursive construction is useful when it preserves enough information while staying compact. · [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] ^a-5e37e6850c14
- [[AI Engineer - Knowledge Graph/Graph/Entities/pomdp|Partially observable Markov decision process]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-belief-state|POMDP belief state]] · definition · constraints = Bayesian update assumes a known model and trades tractable state dimension against potentially expensive inference. · [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r131|r131]] ^a-247978902cdd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-predictive-state-representation|Predictive state representation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-predictive-test|Predictive state test]] · definition · caveat = Small errors in one-step predictions can compound on longer tests. · [[#Evidence r132|r132]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] ^a-ad7811727541
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-design|Reward signal design]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-signal|Reinforcement learning reward signal]] · definition · [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] ^a-21df2d54afc6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-design|Reward signal design]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-hacking|Reward hacking]] · description · risk = An agent may discover ways to earn specified reward that diverge from the intended objective. · [[#Evidence r147|r147]] [[#Evidence r152|r152]] [[#Evidence r164|r164]] [[#Evidence r167|r167]] [[#Evidence r199|r199]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r209|r209]] ^a-d623451032a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-prior|Value-function prior]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-sparse-reward|Sparse reward problem]] · recommendation · scope = Optimistic or informed initialization may guide discovery; faster learning is not guaranteed. · [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] ^a-93c07f383b4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-curriculum-shaping|Adaptive task and reward shaping]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-shaping|Shaping by successive approximations]] · description · mechanism = Change reward and possibly dynamics over a sequence of increasingly difficult tasks. · [[#Evidence r155|r155]] [[#Evidence r156|r156]] ^a-9f6d6498e633
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bilevel-reward-optimization|Bilevel reward optimization]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-design|Reward signal design]] · proposal · inner loop = Train RL system with a candidate signal · outer loop = Evaluate its result on a distinct high-level objective. · [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] ^a-c92c81a7287a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-intrinsic-curiosity|Intrinsic curiosity reward]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-auxiliary-task|Auxiliary reinforcement-learning task]] · proposal · mechanism = Steer experience toward learning progress or informative novelty even without an immediate external signal. · [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r235|r235]] ^a-efd3248615ca
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-frontiers|Sutton and Barto Chapter 17 on frontiers]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continual-learning|Continual reinforcement learning]] · description · research questions = Incremental online approximation, learning features, scalable planning with learned models, selecting tasks, exploration for learning and ongoing adaptation. · [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r183|r183]] ^a-423ef38a1760
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] **has value** v_{π,γ,C}(s)=E[Σ_{k=t}^∞ (∏_{i=t+1}^k γ(Sᵢ)) Cₖ₊₁ ∣ Sₜ=s, Aₜ:∞∼π] · definition · equation = 17.1 · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] ^a-c95e886dd641
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] **has value** r(s,ω)=E[Σ_{j=0}^{τ−1}γʲRⱼ₊₁ ∣ S₀=s, A₀:τ−1∼π_ω, τ∼γ_ω] · definition · equation = 17.2 · meaning = Discounted reward to option termination · [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] ^a-0acfb4574fc9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] **has value** p(s′∣s,ω)=Σ_{k=1}^∞γᵏ Pr{Sₖ=s′,τ=k ∣ S₀=s,A₀:k−1∼π_ω} · definition · equation = 17.3 · meaning = Discounted termination distribution; its mass can be below one. · [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] ^a-f72a6a307871
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-with-options|Planning with options]] **has value** v_π(s)=Σ_{ω∈Ω(s)}π(ω∣s)[r(s,ω)+Σ_s′p(s′∣s,ω)v_π(s′)] · definition · equation = 17.4 · scope = Discount is already in the option model. · [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] ^a-49b444417699
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-with-options|Planning with options]] **has value** vₖ₊₁(s)=max_{ω∈Ω(s)}[r(s,ω)+Σ_s′p(s′∣s,ω)vₖ(s′)] · definition · [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] ^a-383aa763d55e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-history-markov-state|Predictively sufficient Markov state]] **has value** f(h)=f(h′) ⇒ p(τ∣h)=p(τ∣h′) for every predictive test τ · definition · [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] ^a-bc8effd0e3da
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-update-function|Recursive state-update function]] **has value** Sₜ₊₁=u(Sₜ,Aₜ,Oₜ₊₁) · definition · [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] ^a-500205445ea9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-belief-state|POMDP belief state]] **has value** u(s,a,o)[i]=[Σₓs[x]p(i,o∣x,a)]/[ΣₓΣₓ′s[x]p(x′,o∣x,a)] · definition · equation = 17.10 · condition = Observed o has positive conditional probability. · [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] ^a-31c4f2e507da
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-prior|Value-function prior]] **has value** v̂(s,w)=wᵀx(s)+v₀(s) with initial w=0 · definition · equation = 17.11 · [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] ^a-e21bba550c27
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-average-option-exercise|Average reward option exercise]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option-model|Option model]] · description · scope = Exercise 17.1 asks how discounted option models and averaging backups generalize to average reward. · [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] ^a-9158be916eb0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-partial-observation-interface|Partial-observation interaction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-observation-action-history|Observation–action history]] · definition · scope = The chapter assumes reward is a known function of observation, with episodes optionally ending at a terminal observation. · [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] ^a-adf15eb20167
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-construction-architecture|Agent architecture for partial observation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-update-function|Recursive state-update function]] · illustration · flow = Combine last action and next observation to form state; state feeds the policy, value function and planner. Action, reward and state train the model; the planner can run outside the interaction cadence. · [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r117|r117]] ^a-04dc54a63964
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-history-markov-state|Predictively sufficient Markov state]] **has constraint** For an incrementally updatable state, exact prediction of every one-step test suffices for every future test. · description · cost = Expanding all possible long paths can be exponentially expensive, and small approximate one-step errors accumulate. · [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r119|r119]] [[#Evidence r133|r133]] [[#Evidence r141|r141]] ^a-d13632fe0dbc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-inverse-reinforcement-learning|Inverse reinforcement learning]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-design|Reward signal design]] · description · scope = The discussed approach assumes known dynamics and features allowing a linear reward and repeatedly solves the decision problem. · [[#Evidence r156|r156]] [[#Evidence r159|r159]] ^a-0a9190620a6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continual-learning|Continual reinforcement learning]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-catastrophic-interference|Catastrophic interference during learning]] · description · scope = The chapter questions whether DQN alone solves general representation learning and cites early catastrophic-interference and replay work. · [[#Evidence r177|r177]] [[#Evidence r229|r229]] ^a-8e04d2a41a34
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-frontiers|Sutton and Barto Chapter 17 on frontiers]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-decision-support|Reinforcement learning decision support]] · forecast · scope = The authors see promise in long-horizon support for human decisions and in explaining reward, motivation, and choices in psychology and neuroscience. Superhuman results in Go remain domain specific. · [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r194|r194]] ^a-f1dbe44588cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-frontiers|Sutton and Barto Chapter 17 on frontiers]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-simulator-transfer-gap|Simulation-to-reality gap]] · description · scope = Simulation enables trial and error without physical harm, but may misrepresent human dynamics or safety-relevant consequences. The closing argument emphasizes human involvement and governance. · [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r210|r210]] ^a-cbf247fdfb20
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] **has value** Sutton 1995a; Sutton et al. 2011; Modayil, White and Sutton 2013 · reported · scope = Early GVF identification and Ring's influential forecast thought experiment. · [[#Evidence r212|r212]] [[#Evidence r213|r213]] ^a-e8fad530defe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-auxiliary-task|Auxiliary reinforcement-learning task]] **has value** Jaderberg et al. 2017; Bellemare, Dabney and Munos 2017 · reported · scope = Multiheaded auxiliary learning and return-distribution prediction examples. · [[#Evidence r214|r214]] ^a-4fa610da0928
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pavlovian-control|Pavlovian control]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-general-value-function|General value function]] · proposal · attribution = Modayil and Sutton 2014, using built-in responses triggered by learned predictions. · [[#Evidence r215|r215]] ^a-ad488276bbf1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-option|Temporally extended option]] **has value** Sutton, Precup and Singh 1999; Precup 2000 · reported · history = Builds on semi-Markov decision processes, with early results limited in off-policy learning and cited extensions to function approximation. The book identifies reward-rate options as a gap. · [[#Evidence r216|r216]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] ^a-140a4b33bb4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-predictive-state-representation|Predictive state representation]] **has value** Littman, Sutton and Singh 2002 · reported · scope = The bibliography connects predictive states to observable operator models and sequential systems and cites early partially observable learning. · [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] ^a-883203cabbf9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reward-design|Reward signal design]] **has value** Lin 1992; Maclin and Shavlik 1994; Clouse 1996; Clouse and Utgoff 1992 · reported · scope = Early incorporation of advice and teaching into reinforcement learning. · [[#Evidence r227|r227]] ^a-e6551922ee7d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-potential-based-shaping|Potential-based reward shaping]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-prior|Value-function prior]] · reported · scope = Ng, Harada and Russell 1999 proposed potential-based shaping; equivalence to initializing values is cited to Wiewiora 2003 under matching assumptions. · [[#Evidence r228|r228]] ^a-2e27ead24462
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-learning|Model learning]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-planning-with-options|Planning with options]] · description · scope = Representation and model scope matter to planning; the cited work discusses selective model construction and deterministic options. · [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] ^a-d07ab39b8019
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-history-markov-state|Predictively sufficient Markov state]] **has value** f(h)=f(h′) ⇒ Pr(Oₜ₊₁=o∣Hₜ=h,Aₜ=a)=Pr(Oₜ₊₁=o∣Hₜ=h′,Aₜ=a) · definition · equation = 17.8 · condition = For all histories, next observations and actions and with a recursive state update. · [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] ^a-0ad1bc7e0d7f

## Coverage

- r01 · Raw 5–7 · PDF page 481 · book page 459 · b01 · [[#Evidence r01|evidence]] for [[#^a-8f39695c3eb6|a-8f39695c3eb6]]
- r02 · Raw 11–13 · PDF page 481 · book page 459 · b02 · [[#Evidence r02|evidence]] for [[#^a-8f39695c3eb6|a-8f39695c3eb6]]
- r03 · Raw 17–22 · PDF page 481 · book page 459 · b03 · [[#Evidence r03|evidence]] for [[#^a-8f39695c3eb6|a-8f39695c3eb6]]
- r04 · Raw 26–29 · PDF page 481 · book page 459 · b04 · [[#Evidence r04|evidence]] for [[#^a-713f70abeda4|a-713f70abeda4]]
- r05 · Raw 33–36 · PDF page 481 · book page 459 · b05 · [[#Evidence r05|evidence]] for [[#^a-713f70abeda4|a-713f70abeda4]] [[#^a-cc81c7f8b271|a-cc81c7f8b271]] [[#^a-c95e886dd641|a-c95e886dd641]]
- r06 · Raw 40–51 · PDF page 481 · book page 459 · b06 · [[#Evidence r06|evidence]] for [[#^a-713f70abeda4|a-713f70abeda4]] [[#^a-8f97844d2383|a-8f97844d2383]] [[#^a-cc81c7f8b271|a-cc81c7f8b271]] [[#^a-78204838a6d1|a-78204838a6d1]] [[#^a-c95e886dd641|a-c95e886dd641]]
- r07 · Raw 55–58 · PDF page 481 · book page 459 · b07 · [[#Evidence r07|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r08 · Raw 62–64 · PDF page 481 · book page 459 · b08 · [[#Evidence r08|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r09 · Raw 68–70 · PDF page 481 · book page 459 · b09 · [[#Evidence r09|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r10 · Raw 74–76 · PDF page 481 · book page 459 · b10 · [[#Evidence r10|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r11 · Raw 80–82 · PDF page 481 · book page 459 · b11 · [[#Evidence r11|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r12 · Raw 86–88 · PDF page 481 · book page 459 · b12 · [[#Evidence r12|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r13 · Raw 92–94 · PDF page 481 · book page 459 · b13 · [[#Evidence r13|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r14 · Raw 98–100 · PDF page 481 · book page 459 · b14 · [[#Evidence r14|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r15 · Raw 104–107 · PDF page 481 · book page 459 · b15 · [[#Evidence r15|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r16 · Raw 111–115 · PDF page 481 · book page 459 · b16 · [[#Evidence r16|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r17 · Raw 119–121 · PDF page 481 · book page 459 · b17 · [[#Evidence r17|evidence]] for [[#^a-c95e886dd641|a-c95e886dd641]]
- r18 · Raw 125–128 · PDF page 481 · book page 459 · b18 · [[#Evidence r18|evidence]] for [[#^a-78204838a6d1|a-78204838a6d1]] [[#^a-c95e886dd641|a-c95e886dd641]]
- r19 · Raw 132–137 · PDF page 481 · book page 459 · b19 · [[#Evidence r19|evidence]] for [[#^a-713f70abeda4|a-713f70abeda4]] [[#^a-8f97844d2383|a-8f97844d2383]] [[#^a-cc81c7f8b271|a-cc81c7f8b271]] [[#^a-78204838a6d1|a-78204838a6d1]] [[#^a-c95e886dd641|a-c95e886dd641]]
- r20 · Raw 141–144 · PDF page 482 · book page 460 · b01 · navigation · Running heading or folio retained at its original page.
- r21 · Raw 148–155 · PDF page 482 · book page 460 · b02 · [[#Evidence r21|evidence]] for [[#^a-8f97844d2383|a-8f97844d2383]] [[#^a-798975a23fa7|a-798975a23fa7]]
- r22 · Raw 159–168 · PDF page 482 · book page 460 · b03 · [[#Evidence r22|evidence]] for [[#^a-798975a23fa7|a-798975a23fa7]]
- r23 · Raw 172–182 · PDF page 482 · book page 460 · b04 · [[#Evidence r23|evidence]] for [[#^a-798975a23fa7|a-798975a23fa7]]
- r24 · Raw 186–200 · PDF page 482 · book page 460 · b05 · [[#Evidence r24|evidence]] for [[#^a-798975a23fa7|a-798975a23fa7]]
- r25 · Raw 204–208 · PDF page 482 · book page 460 · b06 · [[#Evidence r25|evidence]] for [[#^a-798975a23fa7|a-798975a23fa7]]
- r26 · Raw 212–219 · PDF page 482 · book page 460 · b07 · [[#Evidence r26|evidence]] for [[#^a-798975a23fa7|a-798975a23fa7]]
- r27 · Raw 223–223 · PDF page 482 · book page 460 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r28 · Raw 227–230 · PDF page 483 · book page 461 · b01 · navigation · Running heading or folio retained at its original page.
- r29 · Raw 234–248 · PDF page 483 · book page 461 · b02 · [[#Evidence r29|evidence]] for [[#^a-798975a23fa7|a-798975a23fa7]]
- r30 · Raw 252–258 · PDF page 483 · book page 461 · b03 · [[#Evidence r30|evidence]] for [[#^a-798975a23fa7|a-798975a23fa7]]
- r31 · Raw 262–265 · PDF page 483 · book page 461 · b04 · [[#Evidence r31|evidence]] for [[#^a-c1d82a72d55a|a-c1d82a72d55a]]
- r32 · Raw 269–278 · PDF page 483 · book page 461 · b05 · [[#Evidence r32|evidence]] for [[#^a-c1d82a72d55a|a-c1d82a72d55a]]
- r33 · Raw 282–290 · PDF page 483 · book page 461 · b06 · [[#Evidence r33|evidence]] for [[#^a-c1d82a72d55a|a-c1d82a72d55a]]
- r34 · Raw 294–303 · PDF page 483 · book page 461 · b07 · [[#Evidence r34|evidence]] for [[#^a-c1d82a72d55a|a-c1d82a72d55a]]
- r35 · Raw 307–307 · PDF page 483 · book page 461 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r36 · Raw 311–314 · PDF page 484 · book page 462 · b01 · navigation · Running heading or folio retained at its original page.
- r37 · Raw 318–327 · PDF page 484 · book page 462 · b02 · [[#Evidence r37|evidence]] for [[#^a-c1d82a72d55a|a-c1d82a72d55a]]
- r38 · Raw 331–344 · PDF page 484 · book page 462 · b03 · [[#Evidence r38|evidence]] for [[#^a-c1d82a72d55a|a-c1d82a72d55a]]
- r39 · Raw 348–357 · PDF page 484 · book page 462 · b04 · [[#Evidence r39|evidence]] for [[#^a-c98b3b47ccd5|a-c98b3b47ccd5]] [[#^a-0acfb4574fc9|a-0acfb4574fc9]]
- r40 · Raw 361–363 · PDF page 484 · book page 462 · b05 · [[#Evidence r40|evidence]] for [[#^a-0acfb4574fc9|a-0acfb4574fc9]]
- r41 · Raw 367–369 · PDF page 484 · book page 462 · b06 · [[#Evidence r41|evidence]] for [[#^a-0acfb4574fc9|a-0acfb4574fc9]]
- r42 · Raw 373–375 · PDF page 484 · book page 462 · b07 · [[#Evidence r42|evidence]] for [[#^a-0acfb4574fc9|a-0acfb4574fc9]]
- r43 · Raw 379–381 · PDF page 484 · book page 462 · b08 · [[#Evidence r43|evidence]] for [[#^a-0acfb4574fc9|a-0acfb4574fc9]]
- r44 · Raw 385–388 · PDF page 484 · book page 462 · b09 · [[#Evidence r44|evidence]] for [[#^a-0acfb4574fc9|a-0acfb4574fc9]]
- r45 · Raw 392–401 · PDF page 484 · book page 462 · b10 · [[#Evidence r45|evidence]] for [[#^a-c98b3b47ccd5|a-c98b3b47ccd5]] [[#^a-0acfb4574fc9|a-0acfb4574fc9]] [[#^a-f72a6a307871|a-f72a6a307871]]
- r46 · Raw 405–407 · PDF page 484 · book page 462 · b11 · [[#Evidence r46|evidence]] for [[#^a-f72a6a307871|a-f72a6a307871]]
- r47 · Raw 411–414 · PDF page 484 · book page 462 · b12 · [[#Evidence r47|evidence]] for [[#^a-f72a6a307871|a-f72a6a307871]]
- r48 · Raw 418–420 · PDF page 484 · book page 462 · b13 · [[#Evidence r48|evidence]] for [[#^a-f72a6a307871|a-f72a6a307871]]
- r49 · Raw 424–427 · PDF page 484 · book page 462 · b14 · [[#Evidence r49|evidence]] for [[#^a-f72a6a307871|a-f72a6a307871]]
- r50 · Raw 431–435 · PDF page 484 · book page 462 · b15 · [[#Evidence r50|evidence]] for [[#^a-c98b3b47ccd5|a-c98b3b47ccd5]] [[#^a-f72a6a307871|a-f72a6a307871]]
- r51 · Raw 439–439 · PDF page 484 · book page 462 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r52 · Raw 443–446 · PDF page 485 · book page 463 · b01 · navigation · Running heading or folio retained at its original page.
- r53 · Raw 450–455 · PDF page 485 · book page 463 · b02 · [[#Evidence r53|evidence]] for [[#^a-1e64f13f211c|a-1e64f13f211c]] [[#^a-49b444417699|a-49b444417699]]
- r54 · Raw 459–461 · PDF page 485 · book page 463 · b03 · [[#Evidence r54|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r55 · Raw 465–468 · PDF page 485 · book page 463 · b04 · [[#Evidence r55|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r56 · Raw 472–474 · PDF page 485 · book page 463 · b05 · [[#Evidence r56|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r57 · Raw 478–480 · PDF page 485 · book page 463 · b06 · [[#Evidence r57|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r58 · Raw 484–486 · PDF page 485 · book page 463 · b07 · [[#Evidence r58|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r59 · Raw 490–492 · PDF page 485 · book page 463 · b08 · [[#Evidence r59|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r60 · Raw 496–498 · PDF page 485 · book page 463 · b09 · [[#Evidence r60|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r61 · Raw 502–504 · PDF page 485 · book page 463 · b10 · [[#Evidence r61|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r62 · Raw 508–510 · PDF page 485 · book page 463 · b11 · [[#Evidence r62|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r63 · Raw 514–516 · PDF page 485 · book page 463 · b12 · [[#Evidence r63|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r64 · Raw 520–522 · PDF page 485 · book page 463 · b13 · [[#Evidence r64|evidence]] for [[#^a-49b444417699|a-49b444417699]]
- r65 · Raw 526–530 · PDF page 485 · book page 463 · b14 · [[#Evidence r65|evidence]] for [[#^a-1e64f13f211c|a-1e64f13f211c]] [[#^a-49b444417699|a-49b444417699]]
- r66 · Raw 534–537 · PDF page 485 · book page 463 · b15 · [[#Evidence r66|evidence]] for [[#^a-1e64f13f211c|a-1e64f13f211c]] [[#^a-383aa763d55e|a-383aa763d55e]]
- r67 · Raw 541–543 · PDF page 485 · book page 463 · b16 · [[#Evidence r67|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r68 · Raw 547–549 · PDF page 485 · book page 463 · b17 · [[#Evidence r68|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r69 · Raw 553–555 · PDF page 485 · book page 463 · b18 · [[#Evidence r69|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r70 · Raw 559–561 · PDF page 485 · book page 463 · b19 · [[#Evidence r70|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r71 · Raw 565–567 · PDF page 485 · book page 463 · b20 · [[#Evidence r71|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r72 · Raw 571–573 · PDF page 485 · book page 463 · b21 · [[#Evidence r72|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r73 · Raw 577–579 · PDF page 485 · book page 463 · b22 · [[#Evidence r73|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r74 · Raw 583–585 · PDF page 485 · book page 463 · b23 · [[#Evidence r74|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r75 · Raw 589–591 · PDF page 485 · book page 463 · b24 · [[#Evidence r75|evidence]] for [[#^a-383aa763d55e|a-383aa763d55e]]
- r76 · Raw 595–603 · PDF page 485 · book page 463 · b25 · [[#Evidence r76|evidence]] for [[#^a-1e64f13f211c|a-1e64f13f211c]] [[#^a-5033d090be1c|a-5033d090be1c]] [[#^a-383aa763d55e|a-383aa763d55e]]
- r77 · Raw 607–628 · PDF page 485 · book page 463 · b26 · [[#Evidence r77|evidence]] for [[#^a-6f309d95b341|a-6f309d95b341]] [[#^a-1e64f13f211c|a-1e64f13f211c]]
- r78 · Raw 632–632 · PDF page 485 · book page 463 · visual evidence · [[#Evidence r78|evidence]] for [[#^a-1e64f13f211c|a-1e64f13f211c]]
- r79 · Raw 636–639 · PDF page 486 · book page 464 · b01 · navigation · Running heading or folio retained at its original page.
- r80 · Raw 643–645 · PDF page 486 · book page 464 · b02 · [[#Evidence r80|evidence]] for [[#^a-9158be916eb0|a-9158be916eb0]]
- r81 · Raw 649–652 · PDF page 486 · book page 464 · b03 · [[#Evidence r81|evidence]] for [[#^a-9158be916eb0|a-9158be916eb0]]
- r82 · Raw 656–660 · PDF page 486 · book page 464 · b04 · [[#Evidence r82|evidence]] for [[#^a-9158be916eb0|a-9158be916eb0]]
- r83 · Raw 664–667 · PDF page 486 · book page 464 · b05 · [[#Evidence r83|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]]
- r84 · Raw 671–683 · PDF page 486 · book page 464 · b06 · [[#Evidence r84|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]]
- r85 · Raw 687–699 · PDF page 486 · book page 464 · b07 · [[#Evidence r85|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]]
- r86 · Raw 703–707 · PDF page 486 · book page 464 · b08 · [[#Evidence r86|evidence]] for [[#^a-adf15eb20167|a-adf15eb20167]]
- r87 · Raw 711–719 · PDF page 486 · book page 464 · b09 · [[#Evidence r87|evidence]] for [[#^a-adf15eb20167|a-adf15eb20167]]
- r88 · Raw 723–725 · PDF page 486 · book page 464 · b10 · [[#Evidence r88|evidence]] for [[#^a-adf15eb20167|a-adf15eb20167]]
- r89 · Raw 729–732 · PDF page 486 · book page 464 · b11 · [[#Evidence r89|evidence]] for [[#^a-adf15eb20167|a-adf15eb20167]]
- r90 · Raw 736–736 · PDF page 486 · book page 464 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r91 · Raw 740–743 · PDF page 487 · book page 465 · b01 · navigation · Running heading or folio retained at its original page.
- r92 · Raw 747–763 · PDF page 487 · book page 465 · b02 · [[#Evidence r92|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]] [[#^a-bc8effd0e3da|a-bc8effd0e3da]]
- r93 · Raw 767–772 · PDF page 487 · book page 465 · b03 · [[#Evidence r93|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]] [[#^a-cd43dcde472c|a-cd43dcde472c]] [[#^a-bc8effd0e3da|a-bc8effd0e3da]]
- r94 · Raw 776–778 · PDF page 487 · book page 465 · b04 · [[#Evidence r94|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]] [[#^a-cd43dcde472c|a-cd43dcde472c]] [[#^a-bc8effd0e3da|a-bc8effd0e3da]]
- r95 · Raw 782–785 · PDF page 487 · book page 465 · b05 · [[#Evidence r95|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]] [[#^a-cd43dcde472c|a-cd43dcde472c]] [[#^a-bc8effd0e3da|a-bc8effd0e3da]]
- r96 · Raw 789–795 · PDF page 487 · book page 465 · b06 · [[#Evidence r96|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]] [[#^a-cd43dcde472c|a-cd43dcde472c]] [[#^a-bc8effd0e3da|a-bc8effd0e3da]]
- r97 · Raw 799–805 · PDF page 487 · book page 465 · b07 · [[#Evidence r97|evidence]] for [[#^a-a303906ed65b|a-a303906ed65b]] [[#^a-cd43dcde472c|a-cd43dcde472c]] [[#^a-bc8effd0e3da|a-bc8effd0e3da]]
- r98 · Raw 809–813 · PDF page 487 · book page 465 · b08 · [[#Evidence r98|evidence]] for [[#^a-5e37e6850c14|a-5e37e6850c14]] [[#^a-500205445ea9|a-500205445ea9]]
- r99 · Raw 817–823 · PDF page 487 · book page 465 · b09 · [[#Evidence r99|evidence]] for [[#^a-5e37e6850c14|a-5e37e6850c14]] [[#^a-500205445ea9|a-500205445ea9]]
- r100 · Raw 827–830 · PDF page 487 · book page 465 · b10 · [[#Evidence r100|evidence]] for [[#^a-5e37e6850c14|a-5e37e6850c14]] [[#^a-500205445ea9|a-500205445ea9]]
- r101 · Raw 834–838 · PDF page 487 · book page 465 · b11 · [[#Evidence r101|evidence]] for [[#^a-5e37e6850c14|a-5e37e6850c14]] [[#^a-500205445ea9|a-500205445ea9]]
- r102 · Raw 842–842 · PDF page 487 · book page 465 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r103 · Raw 846–849 · PDF page 488 · book page 466 · b01 · navigation · Running heading or folio retained at its original page.
- r104 · Raw 853–855 · PDF page 488 · book page 466 · b02 · [[#Evidence r104|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r105 · Raw 859–861 · PDF page 488 · book page 466 · b03 · [[#Evidence r105|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r106 · Raw 865–867 · PDF page 488 · book page 466 · b04 · [[#Evidence r106|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r107 · Raw 871–874 · PDF page 488 · book page 466 · b05 · [[#Evidence r107|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r108 · Raw 878–882 · PDF page 488 · book page 466 · b06 · [[#Evidence r108|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r109 · Raw 886–888 · PDF page 488 · book page 466 · b07 · [[#Evidence r109|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r110 · Raw 892–895 · PDF page 488 · book page 466 · b08 · [[#Evidence r110|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r111 · Raw 899–901 · PDF page 488 · book page 466 · b09 · [[#Evidence r111|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r112 · Raw 905–918 · PDF page 488 · book page 466 · b10 · [[#Evidence r112|evidence]] for [[#^a-5e37e6850c14|a-5e37e6850c14]] [[#^a-04dc54a63964|a-04dc54a63964]]
- r113 · Raw 922–928 · PDF page 488 · book page 466 · b11 · [[#Evidence r113|evidence]] for [[#^a-5e37e6850c14|a-5e37e6850c14]] [[#^a-0ad1bc7e0d7f|a-0ad1bc7e0d7f]]
- r114 · Raw 932–938 · PDF page 488 · book page 466 · b12 · [[#Evidence r114|evidence]] for [[#^a-5e37e6850c14|a-5e37e6850c14]] [[#^a-0ad1bc7e0d7f|a-0ad1bc7e0d7f]]
- r115 · Raw 942–946 · PDF page 488 · book page 466 · b13 · [[#Evidence r115|evidence]] for [[#^a-d13632fe0dbc|a-d13632fe0dbc]] [[#^a-0ad1bc7e0d7f|a-0ad1bc7e0d7f]]
- r116 · Raw 950–958 · PDF page 488 · book page 466 · b14 · [[#Evidence r116|evidence]] for [[#^a-d13632fe0dbc|a-d13632fe0dbc]] [[#^a-0ad1bc7e0d7f|a-0ad1bc7e0d7f]]
- r117 · Raw 962–962 · PDF page 488 · book page 466 · visual evidence · [[#Evidence r117|evidence]] for [[#^a-04dc54a63964|a-04dc54a63964]]
- r118 · Raw 966–969 · PDF page 489 · book page 467 · b01 · navigation · Running heading or folio retained at its original page.
- r119 · Raw 973–979 · PDF page 489 · book page 467 · b02 · [[#Evidence r119|evidence]] for [[#^a-d13632fe0dbc|a-d13632fe0dbc]]
- r120 · Raw 983–989 · PDF page 489 · book page 467 · b03 · [[#Evidence r120|evidence]] for [[#^a-247978902cdd|a-247978902cdd]] [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r121 · Raw 993–998 · PDF page 489 · book page 467 · b04 · [[#Evidence r121|evidence]] for [[#^a-247978902cdd|a-247978902cdd]] [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r122 · Raw 1002–1005 · PDF page 489 · book page 467 · b05 · [[#Evidence r122|evidence]] for [[#^a-247978902cdd|a-247978902cdd]] [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r123 · Raw 1009–1014 · PDF page 489 · book page 467 · b06 · [[#Evidence r123|evidence]] for [[#^a-247978902cdd|a-247978902cdd]] [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r124 · Raw 1018–1020 · PDF page 489 · book page 467 · b07 · [[#Evidence r124|evidence]] for [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r125 · Raw 1024–1028 · PDF page 489 · book page 467 · b08 · [[#Evidence r125|evidence]] for [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r126 · Raw 1032–1034 · PDF page 489 · book page 467 · b09 · [[#Evidence r126|evidence]] for [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r127 · Raw 1038–1040 · PDF page 489 · book page 467 · b10 · [[#Evidence r127|evidence]] for [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r128 · Raw 1044–1046 · PDF page 489 · book page 467 · b11 · [[#Evidence r128|evidence]] for [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r129 · Raw 1050–1053 · PDF page 489 · book page 467 · b12 · [[#Evidence r129|evidence]] for [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r130 · Raw 1057–1059 · PDF page 489 · book page 467 · b13 · [[#Evidence r130|evidence]] for [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r131 · Raw 1063–1070 · PDF page 489 · book page 467 · b14 · [[#Evidence r131|evidence]] for [[#^a-247978902cdd|a-247978902cdd]] [[#^a-31c4f2e507da|a-31c4f2e507da]]
- r132 · Raw 1074–1088 · PDF page 489 · book page 467 · b15 · [[#Evidence r132|evidence]] for [[#^a-ad7811727541|a-ad7811727541]]
- r133 · Raw 1092–1095 · PDF page 489 · book page 467 · b16 · [[#Evidence r133|evidence]] for [[#^a-d13632fe0dbc|a-d13632fe0dbc]]
- r134 · Raw 1099–1099 · PDF page 489 · book page 467 · visual evidence · metadata · Rendered pages show only running or footnote and mathematical rules, with substantive content covered by text and equations.
- r135 · Raw 1103–1106 · PDF page 490 · book page 468 · b01 · navigation · Running heading or folio retained at its original page.
- r136 · Raw 1110–1116 · PDF page 490 · book page 468 · b02 · [[#Evidence r136|evidence]] for [[#^a-ad7811727541|a-ad7811727541]]
- r137 · Raw 1120–1128 · PDF page 490 · book page 468 · b03 · [[#Evidence r137|evidence]] for [[#^a-ad7811727541|a-ad7811727541]]
- r138 · Raw 1132–1139 · PDF page 490 · book page 468 · b04 · [[#Evidence r138|evidence]] for [[#^a-ad7811727541|a-ad7811727541]]
- r139 · Raw 1143–1162 · PDF page 490 · book page 468 · b05 · [[#Evidence r139|evidence]] for [[#^a-ad7811727541|a-ad7811727541]]
- r140 · Raw 1166–1173 · PDF page 490 · book page 468 · b06 · [[#Evidence r140|evidence]] for [[#^a-ad7811727541|a-ad7811727541]]
- r141 · Raw 1177–1181 · PDF page 490 · book page 468 · b07 · [[#Evidence r141|evidence]] for [[#^a-d13632fe0dbc|a-d13632fe0dbc]]
- r142 · Raw 1185–1185 · PDF page 490 · book page 468 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r143 · Raw 1189–1192 · PDF page 491 · book page 469 · b01 · navigation · Running heading or folio retained at its original page.
- r144 · Raw 1196–1199 · PDF page 491 · book page 469 · b02 · [[#Evidence r144|evidence]] for [[#^a-21df2d54afc6|a-21df2d54afc6]]
- r145 · Raw 1203–1211 · PDF page 491 · book page 469 · b03 · [[#Evidence r145|evidence]] for [[#^a-21df2d54afc6|a-21df2d54afc6]]
- r146 · Raw 1215–1224 · PDF page 491 · book page 469 · b04 · [[#Evidence r146|evidence]] for [[#^a-21df2d54afc6|a-21df2d54afc6]]
- r147 · Raw 1228–1242 · PDF page 491 · book page 469 · b05 · [[#Evidence r147|evidence]] for [[#^a-21df2d54afc6|a-21df2d54afc6]] [[#^a-d623451032a4|a-d623451032a4]]
- r148 · Raw 1246–1254 · PDF page 491 · book page 469 · b06 · [[#Evidence r148|evidence]] for [[#^a-21df2d54afc6|a-21df2d54afc6]]
- r149 · Raw 1258–1266 · PDF page 491 · book page 469 · b07 · [[#Evidence r149|evidence]] for [[#^a-21df2d54afc6|a-21df2d54afc6]]
- r150 · Raw 1270–1270 · PDF page 491 · book page 469 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r151 · Raw 1274–1277 · PDF page 492 · book page 470 · b01 · navigation · Running heading or folio retained at its original page.
- r152 · Raw 1281–1292 · PDF page 492 · book page 470 · b02 · [[#Evidence r152|evidence]] for [[#^a-d623451032a4|a-d623451032a4]] [[#^a-93c07f383b4f|a-93c07f383b4f]] [[#^a-e21bba550c27|a-e21bba550c27]]
- r153 · Raw 1296–1299 · PDF page 492 · book page 470 · b03 · [[#Evidence r153|evidence]] for [[#^a-93c07f383b4f|a-93c07f383b4f]] [[#^a-e21bba550c27|a-e21bba550c27]]
- r154 · Raw 1303–1309 · PDF page 492 · book page 470 · b04 · [[#Evidence r154|evidence]] for [[#^a-93c07f383b4f|a-93c07f383b4f]] [[#^a-e21bba550c27|a-e21bba550c27]]
- r155 · Raw 1313–1329 · PDF page 492 · book page 470 · b05 · [[#Evidence r155|evidence]] for [[#^a-9f6d6498e633|a-9f6d6498e633]]
- r156 · Raw 1333–1347 · PDF page 492 · book page 470 · b06 · [[#Evidence r156|evidence]] for [[#^a-9f6d6498e633|a-9f6d6498e633]] [[#^a-0a9190620a6a|a-0a9190620a6a]]
- r157 · Raw 1351–1351 · PDF page 492 · book page 470 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r158 · Raw 1355–1358 · PDF page 493 · book page 471 · b01 · navigation · Running heading or folio retained at its original page.
- r159 · Raw 1362–1369 · PDF page 493 · book page 471 · b02 · [[#Evidence r159|evidence]] for [[#^a-0a9190620a6a|a-0a9190620a6a]]
- r160 · Raw 1373–1388 · PDF page 493 · book page 471 · b03 · [[#Evidence r160|evidence]] for [[#^a-c92c81a7287a|a-c92c81a7287a]]
- r161 · Raw 1392–1397 · PDF page 493 · book page 471 · b04 · [[#Evidence r161|evidence]] for [[#^a-c92c81a7287a|a-c92c81a7287a]]
- r162 · Raw 1401–1406 · PDF page 493 · book page 471 · b05 · [[#Evidence r162|evidence]] for [[#^a-c92c81a7287a|a-c92c81a7287a]]
- r163 · Raw 1410–1427 · PDF page 493 · book page 471 · b06 · [[#Evidence r163|evidence]] for [[#^a-c92c81a7287a|a-c92c81a7287a]]
- r164 · Raw 1431–1433 · PDF page 493 · book page 471 · b07 · [[#Evidence r164|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r165 · Raw 1437–1437 · PDF page 493 · book page 471 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r166 · Raw 1441–1444 · PDF page 494 · book page 472 · b01 · navigation · Running heading or folio retained at its original page.
- r167 · Raw 1448–1459 · PDF page 494 · book page 472 · b02 · [[#Evidence r167|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r168 · Raw 1463–1466 · PDF page 494 · book page 472 · b03 · [[#Evidence r168|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r169 · Raw 1470–1488 · PDF page 494 · book page 472 · b04 · [[#Evidence r169|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r170 · Raw 1492–1507 · PDF page 494 · book page 472 · b05 · [[#Evidence r170|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r171 · Raw 1511–1511 · PDF page 494 · book page 472 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r172 · Raw 1515–1518 · PDF page 495 · book page 473 · b01 · navigation · Running heading or folio retained at its original page.
- r173 · Raw 1522–1526 · PDF page 495 · book page 473 · b02 · [[#Evidence r173|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r174 · Raw 1530–1548 · PDF page 495 · book page 473 · b03 · [[#Evidence r174|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r175 · Raw 1552–1563 · PDF page 495 · book page 473 · b04 · [[#Evidence r175|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r176 · Raw 1567–1579 · PDF page 495 · book page 473 · b05 · [[#Evidence r176|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r177 · Raw 1583–1587 · PDF page 495 · book page 473 · b06 · [[#Evidence r177|evidence]] for [[#^a-8e04d2a41a34|a-8e04d2a41a34]]
- r178 · Raw 1591–1591 · PDF page 495 · book page 473 · visual evidence · metadata · Rendered pages show only running or footnote and mathematical rules, with substantive content covered by text and equations.
- r179 · Raw 1595–1598 · PDF page 496 · book page 474 · b01 · navigation · Running heading or folio retained at its original page.
- r180 · Raw 1602–1612 · PDF page 496 · book page 474 · b02 · [[#Evidence r180|evidence]] for [[#^a-efd3248615ca|a-efd3248615ca]]
- r181 · Raw 1616–1631 · PDF page 496 · book page 474 · b03 · [[#Evidence r181|evidence]] for [[#^a-efd3248615ca|a-efd3248615ca]]
- r182 · Raw 1635–1653 · PDF page 496 · book page 474 · b04 · [[#Evidence r182|evidence]] for [[#^a-efd3248615ca|a-efd3248615ca]]
- r183 · Raw 1657–1662 · PDF page 496 · book page 474 · b05 · [[#Evidence r183|evidence]] for [[#^a-423ef38a1760|a-423ef38a1760]]
- r184 · Raw 1666–1666 · PDF page 496 · book page 474 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r185 · Raw 1670–1673 · PDF page 497 · book page 475 · b01 · navigation · Running heading or folio retained at its original page.
- r186 · Raw 1677–1681 · PDF page 497 · book page 475 · b02 · [[#Evidence r186|evidence]] for [[#^a-f1dbe44588cb|a-f1dbe44588cb]]
- r187 · Raw 1685–1698 · PDF page 497 · book page 475 · b03 · [[#Evidence r187|evidence]] for [[#^a-f1dbe44588cb|a-f1dbe44588cb]]
- r188 · Raw 1702–1711 · PDF page 497 · book page 475 · b04 · [[#Evidence r188|evidence]] for [[#^a-f1dbe44588cb|a-f1dbe44588cb]]
- r189 · Raw 1715–1718 · PDF page 497 · book page 475 · b05 · [[#Evidence r189|evidence]] for [[#^a-f1dbe44588cb|a-f1dbe44588cb]]
- r190 · Raw 1722–1731 · PDF page 497 · book page 475 · b06 · [[#Evidence r190|evidence]] for [[#^a-f1dbe44588cb|a-f1dbe44588cb]]
- r191 · Raw 1735–1747 · PDF page 497 · book page 475 · b07 · [[#Evidence r191|evidence]] for [[#^a-f1dbe44588cb|a-f1dbe44588cb]]
- r192 · Raw 1751–1751 · PDF page 497 · book page 475 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r193 · Raw 1755–1758 · PDF page 498 · book page 476 · b01 · navigation · Running heading or folio retained at its original page.
- r194 · Raw 1762–1765 · PDF page 498 · book page 476 · b02 · [[#Evidence r194|evidence]] for [[#^a-f1dbe44588cb|a-f1dbe44588cb]]
- r195 · Raw 1769–1785 · PDF page 498 · book page 476 · b03 · [[#Evidence r195|evidence]] for [[#^a-cbf247fdfb20|a-cbf247fdfb20]]
- r196 · Raw 1789–1800 · PDF page 498 · book page 476 · b04 · [[#Evidence r196|evidence]] for [[#^a-cbf247fdfb20|a-cbf247fdfb20]]
- r197 · Raw 1804–1813 · PDF page 498 · book page 476 · b05 · [[#Evidence r197|evidence]] for [[#^a-cbf247fdfb20|a-cbf247fdfb20]]
- r198 · Raw 1817–1826 · PDF page 498 · book page 476 · b06 · [[#Evidence r198|evidence]] for [[#^a-cbf247fdfb20|a-cbf247fdfb20]]
- r199 · Raw 1830–1834 · PDF page 498 · book page 476 · b07 · [[#Evidence r199|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r200 · Raw 1838–1838 · PDF page 498 · book page 476 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r201 · Raw 1842–1845 · PDF page 499 · book page 477 · b01 · navigation · Running heading or folio retained at its original page.
- r202 · Raw 1849–1862 · PDF page 499 · book page 477 · b02 · [[#Evidence r202|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r203 · Raw 1866–1876 · PDF page 499 · book page 477 · b03 · [[#Evidence r203|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r204 · Raw 1880–1890 · PDF page 499 · book page 477 · b04 · [[#Evidence r204|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r205 · Raw 1894–1900 · PDF page 499 · book page 477 · b05 · [[#Evidence r205|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r206 · Raw 1904–1915 · PDF page 499 · book page 477 · b06 · [[#Evidence r206|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r207 · Raw 1919–1919 · PDF page 499 · book page 477 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r208 · Raw 1923–1926 · PDF page 500 · book page 478 · b01 · navigation · Running heading or folio retained at its original page.
- r209 · Raw 1930–1937 · PDF page 500 · book page 478 · b02 · [[#Evidence r209|evidence]] for [[#^a-d623451032a4|a-d623451032a4]]
- r210 · Raw 1941–1957 · PDF page 500 · book page 478 · b03 · [[#Evidence r210|evidence]] for [[#^a-cbf247fdfb20|a-cbf247fdfb20]]
- r211 · Raw 1961–1963 · PDF page 500 · book page 478 · b04 · navigation · End section and bibliography headings.
- r212 · Raw 1967–1971 · PDF page 500 · book page 478 · b05 · [[#Evidence r212|evidence]] for [[#^a-e8fad530defe|a-e8fad530defe]]
- r213 · Raw 1975–1978 · PDF page 500 · book page 478 · b06 · [[#Evidence r213|evidence]] for [[#^a-e8fad530defe|a-e8fad530defe]]
- r214 · Raw 1982–1988 · PDF page 500 · book page 478 · b07 · [[#Evidence r214|evidence]] for [[#^a-4fa610da0928|a-4fa610da0928]]
- r215 · Raw 1992–1998 · PDF page 500 · book page 478 · b08 · [[#Evidence r215|evidence]] for [[#^a-ad488276bbf1|a-ad488276bbf1]]
- r216 · Raw 2002–2009 · PDF page 500 · book page 478 · b09 · [[#Evidence r216|evidence]] for [[#^a-140a4b33bb4f|a-140a4b33bb4f]]
- r217 · Raw 2013–2013 · PDF page 500 · book page 478 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r218 · Raw 2017–2020 · PDF page 501 · book page 479 · b01 · navigation · Running heading or folio retained at its original page.
- r219 · Raw 2024–2031 · PDF page 501 · book page 479 · b02 · [[#Evidence r219|evidence]] for [[#^a-6f309d95b341|a-6f309d95b341]] [[#^a-140a4b33bb4f|a-140a4b33bb4f]]
- r220 · Raw 2035–2037 · PDF page 501 · book page 479 · b03 · [[#Evidence r220|evidence]] for [[#^a-140a4b33bb4f|a-140a4b33bb4f]]
- r221 · Raw 2041–2045 · PDF page 501 · book page 479 · b04 · [[#Evidence r221|evidence]] for [[#^a-6f309d95b341|a-6f309d95b341]]
- r222 · Raw 2049–2053 · PDF page 501 · book page 479 · b05 · [[#Evidence r222|evidence]] for [[#^a-140a4b33bb4f|a-140a4b33bb4f]]
- r223 · Raw 2057–2060 · PDF page 501 · book page 479 · b06 · [[#Evidence r223|evidence]] for [[#^a-140a4b33bb4f|a-140a4b33bb4f]]
- r224 · Raw 2064–2071 · PDF page 501 · book page 479 · b07 · [[#Evidence r224|evidence]] for [[#^a-883203cabbf9|a-883203cabbf9]]
- r225 · Raw 2075–2078 · PDF page 501 · book page 479 · b08 · [[#Evidence r225|evidence]] for [[#^a-883203cabbf9|a-883203cabbf9]]
- r226 · Raw 2082–2089 · PDF page 501 · book page 479 · b09 · [[#Evidence r226|evidence]] for [[#^a-883203cabbf9|a-883203cabbf9]]
- r227 · Raw 2093–2098 · PDF page 501 · book page 479 · b10 · [[#Evidence r227|evidence]] for [[#^a-e6551922ee7d|a-e6551922ee7d]]
- r228 · Raw 2102–2107 · PDF page 501 · book page 479 · b11 · [[#Evidence r228|evidence]] for [[#^a-2e27ead24462|a-2e27ead24462]]
- r229 · Raw 2111–2119 · PDF page 501 · book page 479 · b12 · [[#Evidence r229|evidence]] for [[#^a-8e04d2a41a34|a-8e04d2a41a34]]
- r230 · Raw 2123–2123 · PDF page 501 · book page 479 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r231 · Raw 2127–2130 · PDF page 502 · book page 480 · b01 · navigation · Running heading or folio retained at its original page.
- r232 · Raw 2134–2137 · PDF page 502 · book page 480 · b02 · [[#Evidence r232|evidence]] for [[#^a-d07ab39b8019|a-d07ab39b8019]]
- r233 · Raw 2141–2145 · PDF page 502 · book page 480 · b03 · [[#Evidence r233|evidence]] for [[#^a-d07ab39b8019|a-d07ab39b8019]]
- r234 · Raw 2149–2154 · PDF page 502 · book page 480 · b04 · [[#Evidence r234|evidence]] for [[#^a-d07ab39b8019|a-d07ab39b8019]]
- r235 · Raw 2158–2169 · PDF page 502 · book page 480 · b05 · [[#Evidence r235|evidence]] for [[#^a-efd3248615ca|a-efd3248615ca]]
- r236 · Raw 2173–2173 · PDF page 502 · book page 480 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- s01 · Structured 3–3 · Frontiers · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Frontiers · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> Chapter 17
> ````

### Evidence r02

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b02 · lines 11–13 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> Frontiers
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b03 · lines 17–22 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> In this ﬁnal chapter we touch on some topics that are beyond the scope of this book but
> that we see as particularly important for the future of reinforcement learning. Many of
> these topics bring us beyond what is reliably known, and some bring us beyond the MDP
> framework.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b04 · lines 26–29 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> 17.1
> General Value Functions and Auxiliary Tasks
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b05 · lines 33–36 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> Over the course of this book, our notion of value function has become quite general.
> With o↵-policy learning we allowed a value function to be conditional on an arbitrary
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b06 · lines 40–51 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> target policy. Then in Section 12.8 we generalized discounting to a termination function
> γ : S 7! [0, 1], so that a di↵erent discount rate could be applied at each time step in
> determining the return (12.17). This allowed us to express predictions about how much
> reward we will get over an arbitrary, state-dependent horizon. The next, and perhaps
> ﬁnal, step is to generalize beyond rewards to permit predictions about arbitrary signals.
> Rather than predicting the sum of future rewards, we might predict the sum of the future
> values of a sound or color sensation, or of an internal, highly processed signal such as
> another prediction. Whatever signal is added up in this way in a value-function-like
> prediction, we call it the cumulant of that prediction. We formalize it in a cumulant
> signal Ct 2 R. Using this, a general value function, or GVF, is written
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b07 · lines 55–58 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> .
> (17.1)
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b08 · lines 62–64 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> γ(Si)
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b09 · lines 68–70 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> Ck+1
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b10 · lines 74–76 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> v⇡,γ,C(s) .= E
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b11 · lines 80–82 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> !
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b12 · lines 86–88 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> #
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b13 · lines 92–94 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> i=t+1
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b14 · lines 98–100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> k=t
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b15 · lines 104–107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> " 1
> X
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b16 · lines 111–115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
>  
> k
> Y
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b17 · lines 119–121 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> 44444 St =s, At:1 ⇠⇡
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b18 · lines 125–128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> As with conventional value functions (such as v⇡or q⇤) this is an ideal function that
> we seek to approximate with a parameterized form, which we might continue to denote
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 481 · book page 459 · b19 · lines 132–137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=481|PDF page 481]]

> ````text
> ˆv(s,w), although of course there would have to be a di↵erent w for each prediction, that
> is, for each choice of ⇡, γ, and C. Because a GVF has no necessary connection to reward,
> it is perhaps a misnomer to call it a value function. You might simply call it a prediction
> or, to make it more distinctive, a forecast (Ring, in preparation). Whatever it is called, it
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 482 · book page 460 · b02 · lines 148–155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=482|PDF page 482]]

> ````text
> is in the form of a value function and thus can be learned in the usual ways using the
> methods developed in this book for learning approximate value functions. Along with
> the learned predictions, we might also learn policies to maximize the predictions in the
> usual ways by Generalized Policy Iteration (Section 4.6) or by actor–critic methods. In
> this way an agent could learn to predict and control great numbers of signals, not just
> long-term reward.
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 482 · book page 460 · b03 · lines 159–168 · [[AI Engineer - Attachments/RLbook2020.pdf#page=482|PDF page 482]]

> ````text
> Why might it be useful to predict and control signals other than long-term reward?
> These are auxiliary tasks in that they are extra (in addition to) the main task of
> maximizing reward. One answer is that the ability to predict and control a diverse
> multitude of signals can constitute a powerful kind of environmental model. As we saw
> in Chapter 8, a good model can enable the agent to get reward more eﬃciently. It takes
> a couple of further concepts to develop this answer clearly, so we postpone it to the next
> section. First let’s consider two simpler ways in which a multitude of diverse predictions
> can be helpful to a reinforcement learning agent.
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 482 · book page 460 · b04 · lines 172–182 · [[AI Engineer - Attachments/RLbook2020.pdf#page=482|PDF page 482]]

> ````text
> One simple way in which auxiliary tasks can help on the main task is that they may
> require some of the same representations as are needed on the main task. Some of the
> auxiliary tasks may be easier, with less delay and a clearer connection between actions
> and outcomes. If good features can be found early on easy auxiliary tasks, then those
> features may signiﬁcantly speed learning on the main task. There is no necessary reason
> why this has to be true, but in many cases it seems plausible. For example, if you learn
> to predict and control your sensors over short time scales, say seconds, then you might
> plausibly come up with part of the idea of physical objects, which would then greatly
> help with the prediction and control of long-term reward.
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 482 · book page 460 · b05 · lines 186–200 · [[AI Engineer - Attachments/RLbook2020.pdf#page=482|PDF page 482]]

> ````text
> We might imagine an artiﬁcial neural network (ANN) in which the last layer is split
> into multiple parts, or heads, each working on a di↵erent task. One head might produce
> the approximate value function for the main task (with reward as its cumulant) whereas
> the others would produce solutions to various auxiliary tasks. All heads could propagate
> errors by stochastic gradient descent into the same body—the shared preceding part
> of the network—which would then try to form representations, in its next-to-last layer,
> to support all the heads. Researchers have experimented with auxiliary tasks such as
> predicting change in pixels, predicting the next time step’s reward, and predicting the
> distribution of the return. In many cases this approach has been shown to greatly
> accelerate learning on the main task (Jaderberg et al., 2017).
> Multiple predictions
> have similarly been repeatedly proposed as a way of directing the construction of state
> estimates (see Section 17.3).
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 482 · book page 460 · b06 · lines 204–208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=482|PDF page 482]]

> ````text
> Another simple way in which the learning of auxiliary tasks can improve performance
> is best explained by analogy to the psychological phenomena of classical conditioning
> (Section 14.2). One way of understanding classical conditioning is that evolution has
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 482 · book page 460 · b07 · lines 212–219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=482|PDF page 482]]

> ````text
> built in a reﬂexive (non-learned) association to a particular action from the prediction
> of a particular signal. For example, humans and many other animals appear to have a
> built-in reﬂex to blink whenever their prediction of being poked in the eye exceeds some
> threshold. The prediction is learned, but the association from prediction to eye closure
> is built in, and thus the animal is saved many unprotected pokes in its eye. Similarly,
> the association from fear to increased heart rate, or to freezing, may be built in. Agent
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 483 · book page 461 · b02 · lines 234–248 · [[AI Engineer - Attachments/RLbook2020.pdf#page=483|PDF page 483]]

> ````text
> designers can do something similar, connecting by design (without learning) predictions
> of speciﬁc events to predetermined actions. For example, a self-driving car that learns to
> predict whether going forward will produce a collision could be given a built-in reﬂex to
> stop, or to turn away, whenever the prediction is above some threshold. Or consider a
> vacuum-cleaning robot that learned to predict whether it might run out of battery power
> before returning to the charger and that reﬂexively headed back to the charger whenever
> the prediction became non-zero. The correct prediction would depend on the size of the
> house, the room the robot was in, and the age of the battery, all of which would be hard
> for the robot designer to know. It would be diﬃcult for the designer to build in a reliable
> algorithm for deciding whether to head back to the charger in sensory terms, but it might
> be easy to do this in terms of the learned prediction. We foresee many possible ways
> like this in which learned predictions might combine usefully with built-in algorithms for
> controlling behavior.
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 483 · book page 461 · b03 · lines 252–258 · [[AI Engineer - Attachments/RLbook2020.pdf#page=483|PDF page 483]]

> ````text
> Finally, perhaps the most important role for auxiliary tasks is in moving beyond the
> assumption we have made throughout this book that the state representation is ﬁxed
> and given to the agent. To explain this role, we ﬁrst have to take a few steps back to
> appreciate the magnitude of this assumption and the implications of removing it. We do
> that in Section 17.3.
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 483 · book page 461 · b04 · lines 262–265 · [[AI Engineer - Attachments/RLbook2020.pdf#page=483|PDF page 483]]

> ````text
> 17.2
> Temporal Abstraction via Options
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 483 · book page 461 · b05 · lines 269–278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=483|PDF page 483]]

> ````text
> An appealing aspect of the MDP formalism is that it can be applied usefully to tasks
> at many di↵erent time scales. It can be used to formalize the task of deciding which
> muscles to twitch to grasp an object, which airplane ﬂight to take to arrive conveniently
> at a distant city, and which job to take to lead a satisfying life. These tasks di↵er greatly
> in their time scales, yet each can be usefully formulated as an MDP that can be solved
> by planning or learning processes as described in this book. All involve interaction with
> the world, sequential decision making, and a goal usefully conceived of as accumulating
> rewards over time, and so all can be formulated as MDPs.
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 483 · book page 461 · b06 · lines 282–290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=483|PDF page 483]]

> ````text
> Although all these tasks can be formulated as MDPs, you might think that they cannot
> be formulated as a single MDP. They involve such di↵erent time scales, such di↵erent
> notions of choice and action! It would be no good, for example, to plan a ﬂight across a
> continent at the level of muscle twitches. Yet for other tasks—such as grasping objects,
> throwing darts, or hitting a baseball—low-level muscle twitches may be just the right
> level. People do all these things seamlessly without appearing to switch between levels.
> Can the MDP framework be stretched to cover all the levels simultaneously?
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 483 · book page 461 · b07 · lines 294–303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=483|PDF page 483]]

> ````text
> Perhaps it can. One popular idea is to formalize an MDP at a detailed level, with a
> small time step, yet enable planning at higher levels using extended courses of action that
> correspond to many base-level time steps. To do this we need a notion of course of action
> that extends over many time steps and includes a notion of termination. A general way to
> formulate these two ideas is as a policy, ⇡, and a state-dependent termination function, γ,
> as in GVFs. We deﬁne a pair of these as a generalized notion of action termed an option.
> To execute an option ! = h⇡!, γ!i at time t is to obtain the action to take, At, from
> ⇡!(·|St), then terminate at time t + 1 with probability 1 −γ!(St+1). If the option does
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b02 · lines 318–327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> not terminate at t+1, then At+1 is selected from ⇡!(·|St+1), and the option terminates at
> t + 2 with probability 1 −γ!(St+2), and so on until eventual termination. It is convenient
> to consider low-level actions to be special cases of options—each action a corresponds
> to an option h⇡!, γ!i whose policy picks the action (⇡!(s)=a for all s 2 S) and whose
> termination function is zero (γ!(s) = 0 for all s 2 S+). Options e↵ectively extend the
> action space. The agent can either select a low-level action/option, terminating after one
> time step, or select an extended option that might execute for many time steps before
> terminating.
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b03 · lines 331–344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> Options are designed so that they are interchangable with low-level actions. For
> example, the notion of an action-value function q⇡naturally generalizes to an option-
> value function that takes a state and option as input and returns the expected return
> starting from that state, executing that option to termination, and thereafter following
> the policy, ⇡. We can also generalize the notion of policy to a hierarchical policy that
> selects from options rather than actions, where options, when selected, execute until
> termination. With these ideas, many of the algorithms in this book can be generalized to
> learn approximate option-value functions and hierarchical policies. In the simplest case,
> the learning process ‘jumps’ from option initiation to option termination, with an update
> only occurring when an option terminates. More subtly, updates can be made on each
> time step, using “intra-option” learning algorithms, which in general require o↵-policy
> learning.
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b04 · lines 348–357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> Perhaps the most important generalization made possible by option ideas is that of the
> environmental model as developed in Chapters 3, 4, and 8. The conventional model of an
> action is the state-transition probabilities and the expected immediate reward for taking
> the action in each state. How do conventional action models generalize to option models?
> For options, the appropriate model is again of two parts, one corresponding to the state
> transition resulting from executing the option and one corresponding to the expected
> cumulative reward along the way. The reward part of an option model, analogous to the
> expected reward for state–action pairs (3.5), is
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b05 · lines 361–363 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> , (17.2)
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b06 · lines 367–369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> r(s, !) .= E
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b07 · lines 373–375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> R1 + γR2 + γ2R3 + · · · + γ⌧−1R⌧
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b08 · lines 379–381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> ⇥
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b09 · lines 385–388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> 44 S0 =s, A0:⌧−1 ⇠⇡!, ⌧⇠γ!
> ⇤
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b10 · lines 392–401 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> for all options ! and all states s 2 S, where ⌧is the random time step at which the option
> terminates according to γ!. Note the role of the overall discounting parameter γ in this
> equation—discounting is according to γ, but termination of the option is according to
> γ!. The state-transition part of an option model is a little more subtle. This part of
> the model characterizes the probability of each possible resulting state (as in (3.4)), but
> now this state may result after various numbers of time steps, each of which must be
> discounted di↵erently. The model for option ! speciﬁes, for each state s that ! might
> start executing in, and for each state s0 that ! might terminate in,
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b11 · lines 405–407 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> p(s0|s, !) .=
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b12 · lines 411–414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> γk Pr{Sk =s0, ⌧=k | S0 =s, A0:k−1 ⇠⇡!, ⌧⇠γ!}.
> (17.3)
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b13 · lines 418–420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> k=1
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b14 · lines 424–427 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> 1
> X
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 484 · book page 462 · b15 · lines 431–435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=484|PDF page 484]]

> ````text
> Note that, because of the factor of γk, this p(s0|s, !) is no longer a transition probability
> and no longer sums to one over all values of s0. (Nevertheless, we continue to use the ‘|’
> notation in p.)
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b02 · lines 450–455 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> The above deﬁnition of the transition part of an option model allows us to formulate
> Bellman equations and dynamic programming algorithms that apply to all options,
> including low-level actions as a special case. For example, the general Bellman equation
> for the state values of a hierarchical policy ⇡is
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b03 · lines 459–461 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> r(s, !) +
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b04 · lines 465–468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> ,
> (17.4)
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b05 · lines 472–474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> v⇡(s) =
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b06 · lines 478–480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> ⇡(!|s)
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b07 · lines 484–486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> p(s0|s, !)v⇡(s0)
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b08 · lines 490–492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> "
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b09 · lines 496–498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> #
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b10 · lines 502–504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> s0
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b11 · lines 508–510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> !2⌦(s)
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b12 · lines 514–516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> X
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b13 · lines 520–522 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> X
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b14 · lines 526–530 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> where ⌦(s) denotes the set of options available in state s. If ⌦(s) includes only the
> low-level actions, then this equation reduces to a version of the usual Bellman equation
> (3.14), except of course γ is included in the new p (17.3) and thus does not appear.
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b15 · lines 534–537 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> Similarly, the corresponding planning algorithms also have no γ. For example, the value
> iteration algorithm with options, analogous to (4.10), is
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b16 · lines 541–543 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> r(s, !) +
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b17 · lines 547–549 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> vk+1(s) .= max
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b18 · lines 553–555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> p(s0|s, !)vk(s0)
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b19 · lines 559–561 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> , for all s 2 S.
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b20 · lines 565–567 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> "
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b21 · lines 571–573 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> #
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b22 · lines 577–579 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> !2⌦(s)
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b23 · lines 583–585 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> s0
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b24 · lines 589–591 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> X
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b25 · lines 595–603 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> If ⌦(s) includes all the low-level actions available in each state s, then this algorithm
> converges to the conventional v⇤, from which the optimal policy can be computed.
> However, it is particularly useful to plan with options when only a subset of the possible
> options are considered (in ⌦(s)) in each state. Value iteration will then converge to the
> best hierarchical policy limited to the restricted set of options. Although this policy may
> be sub-optimal, convergence can be much faster because fewer options are considered
> and because each option can jump over many time steps.
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · b26 · lines 607–628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> ````text
> To plan with options, the agent must either be given the option models, or learn them.
> One natural way to learn an option model is to formulate it as a collection of GVFs (as
> deﬁned in the preceding section) and then learn the GVFs using the methods presented
> in this book. It is not diﬃcult to see how this could be done for the reward part of the
> option model. You merely choose one GVF’s cumulant to be the reward (Ct = Rt), its
> policy to be the option’s policy (⇡=⇡!), and its termination function to be the discount
> rate times the option’s termination function (γ(s) = γ · γ!(s)). The true GVF then
> equals the reward part of the option model, v⇡,γ,C(s) = r(s, !), and the learning methods
> described in this book can be used to approximate it. The state-transition part of the
> option model is a little more complicated. You need to allocate one GVF for each state
> that the option might terminate in. We don’t want these GVFs to accumulate anything
> except when the option terminates, and then only when termination is in the appropriate
> state. This can be achieved by choosing the cumulant of the GVF that predicts transition
> to state s0 to be Ct = (1 −γ!(St))
> St=s0. The GVF’s policy and termination functions
> are chosen the same as for the reward part of the option model. The true GVF then
> equals the s0 portion of the option’s state-transition model, v⇡,γ,C(s) = p(s0|s, !), and
> again this book’s methods could be employed to learn it. Although each of these steps
> is seemingly natural, putting them all together (including function approximation and
> other essential components) is quite challenging and beyond the current state of the art.
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 485 · book page 463 · visual evidence · lines 632–632 · [[AI Engineer - Attachments/RLbook2020.pdf#page=485|PDF page 485]]

> Page inventory records 1 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=485|View original page]]

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b02 · lines 643–645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> Exercise 17.1 This section has presented options for the discounted case, but discounting
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b03 · lines 649–652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> is arguably inappropriate for control when using function approximation (Section 10.4).
> What is the natural Bellman equation for a hierarchical policy, analogous to (17.4), but
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b04 · lines 656–660 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> for the average reward setting (Section 10.3)? What are the two parts of the option
> model, analogous to (17.2) and (17.3), for the average reward setting?
> ⇤
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b05 · lines 664–667 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> 17.3
> Observations and State
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b06 · lines 671–683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> Throughout this book we have written the learned approximate value functions (and
> the policies in Chapter 13) as functions of the environment’s state. This is a signiﬁcant
> limitation of the methods presented in Part I, in which the learned value function was
> implemented as a table such that any value function could be exactly approximated;
> that case is tantamount to assuming that the state of the environment is completely
> observed by the agent. But in many cases of interest, and certainly in the lives of all
> natural intelligences, the sensory input gives only partial information about the state of
> the world. Some objects may be occluded by others, or behind the agent, or miles away.
> In these cases, potentially important aspects of the environment’s state are not directly
> observable, and it is a strong, unrealistic, and limiting assumption to assume that the
> learned value function is implemented as a table over the environment’s state space.
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b07 · lines 687–699 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> The framework of parametric function approximation that we developed in Part II is far
> less restrictive and, arguably, no limitation at all. In Part II we retained the assumption
> that the learned value functions (and policies) are functions of the environment’s state,
> but allowed these functions to be arbitrarily restricted by the parameterization. It is
> somewhat surprising and not widely recognized that function approximation includes
> important aspects of partial observability. For example, if there is a state variable that is
> not observable, then the parameterization can be chosen such that the approximate value
> does not depend on that state variable. The e↵ect is just as if the state variable were not
> observable. Because of this, all the results obtained for the parameterized case apply to
> partial observability without change. In this sense, the case of parameterized function
> approximation includes the case of partial observability.
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b08 · lines 703–707 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> Nevertheless, there are many issues that cannot be investigated without a more explicit
> treatment of partial observability. Although we cannot give them a full treatment here,
> we can outline the changes that would be needed to do so. There are four steps.
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b09 · lines 711–719 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> First, we would change the problem. The environment would emit not its states, but
> only observations—signals that depend on its state but, like a robot’s sensors, provide
> only partial information about it. For convenience, without loss of generality, we assume
> that the reward is a direct, known function of the observation (perhaps the observation is
> a vector, and the reward is one of its components). The environmental interaction would
> then have no explicit states or rewards, but could simply be an alternating sequence of
> actions At 2 A and observations Ot 2 O:
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b10 · lines 723–725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> A0, O1, A1, O2, A2, O3, A3, O4, . . . ,
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 486 · book page 464 · b11 · lines 729–732 · [[AI Engineer - Attachments/RLbook2020.pdf#page=486|PDF page 486]]

> ````text
> going on forever (cf. Equation 3.1) or forming episodes each ending with a special terminal
> observation.
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b02 · lines 747–763 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> Second, we can recover the idea of state as used in this book from the sequence of
> observations and actions. Let us use the word history, and the notation Ht, for an initial
> portion of the trajectory up to an observation: Ht .= A0, O1, . . . , At−1, Ot. The history
> represents the most that we can know about the past without looking outside of the
> data stream (because the history is the whole past data stream). Of course, the history
> grows with t and can become large and unwieldy. The idea of state is that of a compact
> summary of the history that is useful for predicting future sequences. To be a summary
> of the history, a state must be a function of history, St = f(Ht). The summary would be
> informationally perfect if it retained all information about the history (and thus could
> be used to predict futures as accurately as could be done from the full history). In this
> case, the state St and the function f are said to have the Markov property, and St is a
> state as we have used the term in this book. Let us henceforth call it a Markov state
> to distinguish it from states that are summaries of the history but are not suﬃcient to
> predict all futures. In practice, the states of real agents will not be Markov but may
> approach it as an ideal.
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b03 · lines 767–772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> To be more explicit about the Markov property it is useful to formalize possible futures.
> Let a test be any speciﬁc sequence of alternating actions and observations that might
> occur in the future. For example, a three-step test might be denoted ⌧= a1o1a2o2a3o3.
> The probability of this test given a speciﬁc history h is deﬁned as
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b04 · lines 776–778 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> p(⌧|h) .= Pr{Ot+1 =o1, Ot+2 =o2, Ot+3 =o3 | Ht =h, At =a1, At+1 =a2, At+2 =a3}.(17.5)
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b05 · lines 782–785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> Formally, f is Markov if and only if, for any test ⌧, and for any histories h and h0 that
> map to the same state under f, the test’s probabilities given the two histories are equal:
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b06 · lines 789–795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> f(h) = f(h0)
> )
> p(⌧|h) = p(⌧|h0),
> for all h, h0, ⌧2 {A ⇥O}⇤.
> (17.6)
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b07 · lines 799–805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> A Markov state summarizes all the information in the history necessary for determining
> any test’s probability. In fact, it summarizes all that is necessary for making any prediction,
> including any GVF. It also summarizes all that is necessary for optimal behavior: if f is
> Markov, then there is always a deterministic function ⇡such that choosing At .= ⇡(f(Ht))
> is an optimal policy.
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b08 · lines 809–813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> The third step in extending reinforcement learning to partial observability is to deal
> with certain computational considerations. As mentioned earlier, we want the state to be
> compact—relatively small compared to the history. (The identity function, for example,
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b09 · lines 817–823 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> is not a good f even though it is Markov, because the corresponding state St =Ht would
> grow unboundedly with time.) In addition, we don’t really want a function f that takes
> whole histories. Instead, we want an f that can be compactly implemented with an
> incremental, recursive update that computes St+1 from St, incorporating only the next
> increment of data, At and Ot+1:
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b10 · lines 827–830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> St+1 .= u(St, At, Ot+1), for all t ≥0,
> (17.7)
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 487 · book page 465 · b11 · lines 834–838 · [[AI Engineer - Attachments/RLbook2020.pdf#page=487|PDF page 487]]

> ````text
> with the ﬁrst state S0 given. The function u is called the state-update function. For
> example, if f were the identity (St =Ht), then u would merely extend St by appending At
> and Ot+1 to it. Given f, it is always possible to construct a corresponding u, but it may
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b02 · lines 853–855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> Model
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b03 · lines 859–861 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> A, R
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b04 · lines 865–867 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> Planner
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b05 · lines 871–874 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> Policy, 
> Value fn.
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b06 · lines 878–882 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> S
> u
> A
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b07 · lines 886–888 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> R
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b08 · lines 892–895 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> A
> O
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b09 · lines 899–901 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> World
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b10 · lines 905–918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> Figure 17.1: A conceptual agent architecture including a model, a planner, and a state-update
> function. The world in this case receives actions A and emits observations O. The observations
> and a copy of the action are used by the state-update function u to produce the new state. The
> new state is input to the policy and value function, producing the next action, and is also input
> to the planner (and to u). The information ﬂows most responsible for learning are shown by
> dashed lines that pass diagonally across the boxes that they change. The reward R directly
> changes the policy and value function. The action, reward, and state change the model, which
> works closely with the planner to also change the policy and value function. Note that the
> operation of the planner can be decoupled from the agent–environment interaction, whereas the
> other processes should operate in lock step with this interaction to keep up with the arrival of
> new data. Also note that the model and planner do not deal with observations directly, but only
> with the states produced by u, which can act as targets for model learning.
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b11 · lines 922–928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> not be computationally convenient and, as in the identity example, it may not produce
> a compact state. The state-update function is a central part of any agent architecture
> that handles partial observability. It must be eﬃciently computable, as no actions or
> predictions can be made until the state is available. An overall diagram of such an agent
> architecture is given in Figure 17.1.
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b12 · lines 932–938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> A common strategy for ﬁnding a Markov state is to look for something compact that
> is recursively updatable and enables accurate short-term predictions. In fact, it is only
> necessary to make accurate one-step predictions. An important fact is that, if an f
> is incrementally updatable, then it is Markov if and only if all one-step tests can be
> accurately predicted, that is, if and only if
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b13 · lines 942–946 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> f(h) = f(h0)
> )
> Pr{Ot+1 =o|Ht =h, At =a} = Pr{Ot+1 =o|Ht =h0, At =a}, (17.8)
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · b14 · lines 950–958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> ````text
> for all h, h0 2 {A ⇥O}⇤, o 2 O and a 2 A. Accurate one-step predictions are informa-
> tionally suﬃcient, together with the state-update function, to accurately predict the
> probability of any test of any length. This can be done by iteratively and alternately
> making one-step predictions and applying the state-update function. From the whole
> tree of possibilities the exact probability of any test or the expectation of any GVF
> can be determined. These observations have led many researchers to focus on one-step
> predictions rather than directly on multi-step predictions such as GVFs. However, note
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 488 · book page 466 · visual evidence · lines 962–962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=488|PDF page 488]]

> Page inventory records 5 embedded image placements and 44 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=488|View original page]]

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b02 · lines 973–979 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> that determining long-term predictions from single-step predictions is exponentially com-
> plex in the length of the predictions. Moreover, one-step predictions can be iterated
> to give accurate long-term predictions only if they are exact. If there is any error or
> approximation in the one-step predictions, then it can compound to make the long-term
> predictions wildly inaccurate. In practice this is often what happens.
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b03 · lines 983–989 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> An example of obtaining Markov states through a state-update function is provided
> by the popular Bayesian approach known as Partially Observable MDPs, or POMDPs.
> In this approach the environment is assumed to have a well deﬁned latent state Xt that
> underlies and produces the environment’s observations, but is never available to the agent
> (and is not to be confused with the state St used by the agent to make predictions and
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b04 · lines 993–998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> decisions). The natural Markov state, St, for a POMDP is the distribution over the latent
> states given the history, called the belief state. For concreteness, assume the usual case in
> which there are a ﬁnite number of hidden states, Xt 2 {1, 2, . . . , d}. Then the belief state
> is the vector St .= st 2 [0, 1]d with components
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b05 · lines 1002–1005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> st[i] .= Pr{Xt =i | Ht}, for all possible latent states i 2 {1, 2, . . . , d}.
> (17.9)
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b06 · lines 1009–1014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> The belief state remains the same size (same number of components) even as t grows. It
> can also be incrementally updated by Bayes’ rule, assuming complete knowledge of the
> internal workings of the environment. Speciﬁcally, the ith component of the belief-state
> update function is
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b07 · lines 1018–1020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> u(s, a, o)[i] .=
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b08 · lines 1024–1028 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> ,
> for all a 2 A, o 2 O,
> (17.10)
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b09 · lines 1032–1034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> x=1
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b10 · lines 1038–1040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> Pd
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b11 · lines 1044–1046 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> x0=1 s[x]p(x0, o|x, a)
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b12 · lines 1050–1053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> x=1 s[x]p(i, o|x, a)
> Pd
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b13 · lines 1057–1059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> Pd
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b14 · lines 1063–1070 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> and for all belief states s with components s[x], where the four-argument p function here
> is not the usual one for MDPs (as in Chapter 3), but the analogous one for POMDPs,
> in terms of the latent state: p(x0, o|x, a) .= Pr{Xt =x0, Ot =o |Xt−1 =x, At−1 =a}. This
> approach is popular in theoretical work and has many signiﬁcant applications, but its
> assumptions and computational complexity scale poorly, and we do not recommend it as
> an approach to artiﬁcial intelligence.
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b15 · lines 1074–1088 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> Another example of Markov states is provided by Predictive State Representations,
> or PSRs. PSRs address the weakness of the POMDP approach that the semantics of
> its agent state St are grounded in the environment state, Xt, which is never observed
> and thus is diﬃcult to learn about. In PSRs and related approaches, the semantics of
> the agent state is instead grounded in predictions about future observations and actions,
> which are readily observable. In PSRs, a Markov state is deﬁned as a d-vector of the
> probabilities of d specially chosen “core” tests as deﬁned above (17.5). The vector is then
> updated by a state-update function u that is analogous to Bayes rule, but with a semantics
> grounded in observable data, which arguably makes it easier to learn. This approach has
> been extended in many ways, including end-tests, compositional tests, powerful “spectral”
> methods, and closed-loop and temporally abstract tests learned by TD methods. Some of
> the best theoretical developments are for systems known as Observable Operator Models
> (OOMs) and Sequential Systems (Thon, 2017).
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 489 · book page 467 · b16 · lines 1092–1095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=489|PDF page 489]]

> ````text
> The fourth and ﬁnal step in our brief outline of how to handle partial observability in
> reinforcement learning is to re-introduce approximation. As discussed in the introduction
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 490 · book page 468 · b02 · lines 1110–1116 · [[AI Engineer - Attachments/RLbook2020.pdf#page=490|PDF page 490]]

> ````text
> to Part II, to approach artiﬁcial intelligence ambitiously we must embrace approximation.
> This is just as true for states as it is for value functions. We must accept and work with
> an approximate notion of state. The approximate state will play the same role in our
> algorithms as before, so we continue to use the notation St for the state used by the
> agent, even though it may not be Markov.
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 490 · book page 468 · b03 · lines 1120–1128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=490|PDF page 490]]

> ````text
> Perhaps the simplest example of an approximate state is just the latest observation,
> St .=Ot. Of course this approach cannot handle any hidden state information. It would
> be better to use the last k observations and actions, St .= Ot, At−1, Ot−1, . . . , At−k, for
> some k ≥1, which can be achieved by a state-update function that just shifts the new
> data in and the oldest data out. This kth-order history approach is still very simple,
> but can greatly increase the agent’s capabilities compared to trying to use the single
> immediate observation directly as the state.
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 490 · book page 468 · b04 · lines 1132–1139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=490|PDF page 490]]

> ````text
> What happens when the Markov property (17.8) is only approximately satisﬁed?
> Unfortunately, long-term prediction performance can degrade dramatically when one-
> step predictions become even slightly inaccurate. Longer-term tests, GVFs, and state-
> update functions may or may not approximate better. The short-term and long-term
> approximation objectives are just di↵erent, and there are no useful theoretical guarantees
> at present.
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 490 · book page 468 · b05 · lines 1143–1162 · [[AI Engineer - Attachments/RLbook2020.pdf#page=490|PDF page 490]]

> ````text
> Nevertheless, there are still reasons to think that the general idea outlined in this
> section applies to the approximate case. The general idea is that a state that is good for
> some predictions is also good for others—in particular, that a Markov state, suﬃcient for
> one-step predictions, is also suﬃcient for all others. If we step back from that speciﬁc
> result for the Markov case, the general idea is similar to what we discussed in Section 17.1
> with multi-headed learning and auxiliary tasks. We discussed how representations that
> were good for the auxiliary tasks were often also good for the main task. Taken together,
> these suggest an approach to both partial observability and representation learning in
> which multiple predictions are pursued and used to direct the construction of state
> features. The guarantee provided by the perfect-but-impractical Markov property is
> replaced by the heuristic that what’s good for some predictions may be good for others.
> This approach scales well with computational resources. With a powerful computer we
> could experiment with large numbers of predictions, perhaps favoring those that are most
> similar to the ones of ultimate interest, that are easiest to learn reliably, or that satisfy
> other criteria. It is important here to move beyond selecting the predictions manually.
> The agent should do it. This would require a general language for predictions, so that
> the agent can systematically explore a large space of possible predictions, sifting through
> them for the ones that are most useful.
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 490 · book page 468 · b06 · lines 1166–1173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=490|PDF page 490]]

> ````text
> In particular, both POMDP and PSR approaches can be applied with approximate
> states. The semantics of the state is often useful in forming the state-update function, as
> it is in these two approaches and in the kth-order history approach. However, there is not
> a strong need for the state to be accurate with respect to its semantics in order to retain
> useful information. Some approaches to state augmentation, such as Echo state networks
> (Jaeger, 2002), keep almost arbitrary information about the history and can nevertheless
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 490 · book page 468 · b07 · lines 1177–1181 · [[AI Engineer - Attachments/RLbook2020.pdf#page=490|PDF page 490]]

> ````text
> perform well. There are many possibilities, and we expect more work and ideas in this
> area. Learning the state-update function for an approximate state is a major part of the
> representation learning problem as it arises in reinforcement learning.
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 491 · book page 469 · b02 · lines 1196–1199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=491|PDF page 491]]

> ````text
> 17.4
> Designing Reward Signals
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 491 · book page 469 · b03 · lines 1203–1211 · [[AI Engineer - Attachments/RLbook2020.pdf#page=491|PDF page 491]]

> ````text
> A major advantage of reinforcement learning over supervised learning is that reinforcement
> learning does not rely on detailed instructional information: generating a reward signal
> does not depend on knowledge of what the agent’s correct actions should be. But the
> success of a reinforcement learning application strongly depends on how well the reward
> signal frames the goal of the application’s designer and how well the signal assesses
> progress in reaching that goal. For these reasons, designing a reward signal is a critical
> part of any application of reinforcement learning.
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 491 · book page 469 · b04 · lines 1215–1224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=491|PDF page 491]]

> ````text
> By designing a reward signal we mean designing the part of an agent’s environment
> that is responsible for computing each scalar reward Rt and sending it to the agent at
> each time t. In our discussion of terminology at the end of Chapter 14, we said that Rt
> is more like a signal generated inside an animal’s brain than it is like an object or event
> in the animal’s external environment. The parts of our brains that generate these signals
> for us evolved over millions of years to be well suited to the challenges our ancestors
> had to face in their struggles to propagate their genes to future generations. We should
> therefore not think that designing a good reward signal is always an easy thing to do!
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 491 · book page 469 · b05 · lines 1228–1242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=491|PDF page 491]]

> ````text
> One challenge is to design a reward signal so that as an agent learns, its behavior
> approaches, and ideally eventually achieves, what the application’s designer actually
> desires. This can be easy if the designer’s goal is simple and easy to identify, such as
> ﬁnding the solution to a well-deﬁned problem or earning a high score in a well-deﬁned
> game. In cases like these, it is usual to reward the agent according to its success in solving
> the problem or its success in improving its score. But some problems involve goals that
> are diﬃcult to translate into reward signals. This is especially true when the problem
> requires the agent to skillfully perform a complex task or set of tasks, such as would be
> required of a useful household robotic assistant. Further, reinforcement learning agents
> can discover unexpected ways to make their environments deliver reward, some of which
> might be undesirable, or even dangerous. This is a longstanding and critical challenge for
> any method, like reinforcement learning, that is based on optimization. We discuss this
> issue more in Section 17.6, the ﬁnal section of this book.
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 491 · book page 469 · b06 · lines 1246–1254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=491|PDF page 491]]

> ````text
> Even when there is a simple and easily identiﬁable goal, the problem of sparse reward
> often arises. Delivering non-zero reward frequently enough to allow the agent to achieve
> the goal once, let alone to learn to achieve it eﬃciently from multiple initial conditions,
> can be a daunting challenge. State–action pairs that clearly deserve to trigger reward may
> be few and far between, and rewards that mark progress toward a goal can be infrequent
> because progress is diﬃcult or even impossible to detect. The agent may wander aimlessly
> for long periods of time (what Minsky, 1961, called the “plateau problem”).
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 491 · book page 469 · b07 · lines 1258–1266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=491|PDF page 491]]

> ````text
> In practice, designing a reward signal is often left to an informal trial-and-error search
> for a signal that produces acceptable results. If the agent fails to learn, learns too slowly,
> or learns the wrong thing, then the designer tweaks the reward signal and tries again.
> To do this, the designer judges the agent’s performance by criteria that he or she is
> attempting to translate into a reward signal so that the agent’s goal matches his or her
> own. And if learning is too slow, the designer may try to design a non-sparse reward signal
> that e↵ectively guides learning throughout the agent’s interaction with its environment.
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 492 · book page 470 · b02 · lines 1281–1292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=492|PDF page 492]]

> ````text
> It is tempting to address the sparse reward problem by rewarding the agent for achieving
> subgoals that the designer thinks are important way stations to the overall goal. But
> augmenting the reward signal with well-intentioned supplemental rewards may lead the
> agent to behave di↵erently from what is intended; the agent may end up not achieving
> the overall goal. A better way to provide such guidance is to leave the reward signal
> alone and instead augment the value-function approximation with an initial guess of what
> it should ultimately be, or augment it with initial guesses as to what certain parts of it
> should be. For example, suppose we wants to o↵er v0 : S ! R as an initial guess at the
> true optimal value function v⇤, and that we are using linear function approximation with
> features x : S ! Rd. Then we would deﬁne the initial value function approximation as
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 492 · book page 470 · b03 · lines 1296–1299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=492|PDF page 492]]

> ````text
> ˆv(s,w) .= w>x(s) + v0(s),
> (17.11)
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 492 · book page 470 · b04 · lines 1303–1309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=492|PDF page 492]]

> ````text
> and update the weights w as usual. If the initial weight vector is 0, then the initial
> value function will be v0, but the asymptotic solution quality will be determined by the
> feature vectors as usual. This initialization can also be done for arbitrary nonlinear
> approximators and arbitrary forms of v0, though it is not guaranteed to always accelerate
> learning.
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 492 · book page 470 · b05 · lines 1313–1329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=492|PDF page 492]]

> ````text
> A particularly e↵ective approach to the sparse reward problem is the shaping tech-
> nique introduced by the psychologist B. F. Skinner and described in Section 14.3. The
> e↵ectiveness of this technique relies on the fact that sparse reward problems are not just
> problems with the reward signal; they are also problems with an agent’s policy in that
> it prevents the agent from frequently encountering rewarding states. Shaping involves
> changing the reward signal as learning proceeds, starting from a reward signal that is
> not sparse given the agent’s initial behavior, and gradually modifying it toward a reward
> signal suited to the problem of original interest. Shaping might also involve modifying
> the dynamics of the task as learning proceeds. Each modiﬁcation is made so that the
> agent is frequently rewarded given its current behavior. The agent faces a sequence of
> increasingly-diﬃcult reinforcement learning problems, where what is learned at each stage
> makes the next-harder problem relatively easy because the agent now encounters reward
> more frequently than it would if it did not have prior experience with easier problems.
> This kind of shaping is an essential technique in training animals, and it is e↵ective in
> computational reinforcement learning as well.
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 492 · book page 470 · b06 · lines 1333–1347 · [[AI Engineer - Attachments/RLbook2020.pdf#page=492|PDF page 492]]

> ````text
> What if you have no idea what the rewards should be, but there is another agent,
> perhaps a person, who is already expert at the task and whose behavior can be observed?
> In this case you could use methods known variously as “imitation learning,” “learning
> from demonstration,” and “apprenticeship learning.” The idea here is to beneﬁt from
> the expert agent but leave open the possibility of eventually performing better. Learning
> from an expert’s behavior can be done either by learning directly by supervised learning
> or by extracting a reward signal using what is known as “inverse reinforcement learning”
> and then using a reinforcement learning algorithm with that reward signal to learn a
> policy. The task of inverse reinforcement learning as explored by Ng and Russell (2000)
> is to try to recover the expert’s reward signal from the expert’s behavior alone. This
> cannot be done exactly because a policy can be optimal with respect to many di↵erent
> reward signals (for example, all policies are optimal with respect to a constant reward
> signal), but it is possible to ﬁnd plausible reward signal candidates. Unfortunately, strong
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 493 · book page 471 · b02 · lines 1362–1369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=493|PDF page 493]]

> ````text
> assumptions are required, including knowledge of the environment’s dynamics and of the
> feature vectors in which the reward signal is linear. The method also requires completely
> solving the problem (e.g., by dynamic programming methods) multiple times. These
> diﬃculties notwithstanding, Abbeel and Ng (2004) argue that the inverse reinforcement
> learning approach can sometimes be more e↵ective than supervised learning for beneﬁting
> from the behavior of an expert.
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 493 · book page 471 · b03 · lines 1373–1388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=493|PDF page 493]]

> ````text
> Another approach to ﬁnding a good reward signal is to automate the trial-and-error
> search for a good signal that we mentioned above. From an application perspective, the
> reward signal is a parameter of the learning algorithm. As is true for other algorithm
> parameters, the search for a good reward signal can be automated by deﬁning a space of
> feasible candidates and applying an optimization algorithm. The optimization algorithm
> evaluates each candidate reward signal by running the reinforcement learning system with
> that signal for some number of steps, and then scoring the overall result by a “high-level”
> objective function intended to encode the designer’s true goal, ignoring the limitations
> of the agent. Reward signals can even be improved via online gradient ascent, where
> the gradient is that of the high-level objective function (Sorg, Lewis, and Singh, 2010).
> Relating this approach to the natural world, the algorithm for optimizing the high-level
> objective function is analogous to evolution, where the high-level objective function is an
> animal’s evolutionary ﬁtness determined by the number of its o↵spring that survive to
> reproductive age.
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 493 · book page 471 · b04 · lines 1392–1397 · [[AI Engineer - Attachments/RLbook2020.pdf#page=493|PDF page 493]]

> ````text
> Computational experiments with this bilevel optimization approach—one level analo-
> gous to evolution, and the other due to reinforcement learning by individual agents—have
> conﬁrmed that intuition alone is not always adequate to devise a good reward signal
> (Singh, Lewis, and Barto, 2009). The performance of a reinforcement learning agent as
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 493 · book page 471 · b05 · lines 1401–1406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=493|PDF page 493]]

> ````text
> evaluated by the high-level objective function can be very sensitive to details of the agent’s
> reward signal in subtle ways determined by the agent’s limitations and the environment
> in which it acts and learns. These experiments have also demonstrated that an agent’s
> goal should not always be the same as the goal of the agent’s designer.
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 493 · book page 471 · b06 · lines 1410–1427 · [[AI Engineer - Attachments/RLbook2020.pdf#page=493|PDF page 493]]

> ````text
> At ﬁrst this seems counterintuitive, but it may be impossible for the agent to achieve the
> designer’s goal no matter what its reward signal is. The agent has to learn under various
> kinds of constraints, such as limited computational power, limited access to information
> about its environment, or limited time to learn. When there are constraints like these,
> learning to achieve a goal that is di↵erent from the designer’s goal can sometimes end up
> getting closer to the designer’s goal than if that goal were pursued directly (Sorg, Singh,
> and Lewis, 2010; Sorg, 2011). Examples of this in the natural world are easy to ﬁnd.
> Because we cannot directly assess the nutritional value of most foods, evolution—the
> designer of our reward signal—gave us a reward signal that makes us seek certain tastes.
> Though certainly not infallible (indeed, possibly detrimental in environments that di↵er in
> certain ways from ancestral environments), this compensates for many of our limitations:
> our limited sensory abilities, the limited time over which we can learn, and the risks
> involved in ﬁnding a healthy diet through personal experimentation. Similarly, because
> an animal cannot always observe its own evolutionary ﬁtness, that objective function
> does not work as a reward signal for learning. Evolution instead provides reward signals
> that are sensitive to observable predictors of evolutionary ﬁtness.
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 493 · book page 471 · b07 · lines 1431–1433 · [[AI Engineer - Attachments/RLbook2020.pdf#page=493|PDF page 493]]

> ````text
> Finally, remember that a reinforcement learning agent is not necessarily like a complete
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 494 · book page 472 · b02 · lines 1448–1459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=494|PDF page 494]]

> ````text
> organism or robot; it can be a component of a larger behaving system. This means
> that reward signals may be inﬂuenced by things inside the larger behaving agent, such
> as motivational states, memories, ideas, or even hallucinations. Reward signals may
> also depend on properties of the learning process itself, such as measures of how much
> progress learning is making. Making reward signals sensitive to information about internal
> factors such as these makes it possible for an agent to learn how to control the “cognitive
> architecture” of which it is a part, as well as to acquire knowledge and skills that would be
> diﬃcult to learn from a reward signal that depended only on external events. Possibilities
> like these led to the idea of “intrinsically-motivated reinforcement learning” that we
> brieﬂy discuss further at the end of the following section.
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 494 · book page 472 · b03 · lines 1463–1466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=494|PDF page 494]]

> ````text
> 17.5
> Remaining Issues
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 494 · book page 472 · b04 · lines 1470–1488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=494|PDF page 494]]

> ````text
> In this book we have presented the foundations of a reinforcement learning approach to
> artiﬁcial intelligence. Roughly speaking, that approach is based on model-free and model-
> based methods working together, as in the Dyna architecture of Chapter 8, combined
> with function approximation as developed in Part II. The focus has been on online and
> incremental algorithms, which we see as fundamental even to model-based methods, and
> on how these can be applied in o↵-policy training situations. The full rationale for the
> latter has been presented only in this last chapter. That is, we have all along presented o↵-
> policy learning as an appealing way to deal with the explore/exploit dilemma, but only in
> this chapter have we discussed learning about many diverse auxiliary tasks simultaneously
> with GVFs and learning about the world hierarchically in terms of temporally-abstract
> option models, both of which involve o↵-policy learning. Much remains to be worked
> out, as we have indicated throughout the book and as evidenced by the directions for
> additional research discussed in this chapter. But suppose we are generous and grant the
> broad outlines of everything that we have done in the book and everything that has been
> outlined so far in this chapter. What would remain after that? Of course we can’t know
> for sure what will be required, but we can make some guesses. In this section we highlight
> six further issues which it seems to us will still need to be addressed by future research.
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 494 · book page 472 · b05 · lines 1492–1507 · [[AI Engineer - Attachments/RLbook2020.pdf#page=494|PDF page 494]]

> ````text
> First, we still need powerful parametric function approximation methods that work well
> in fully incremental and online settings. Methods based on deep learning and ANNs are
> a major step in this direction but, still, only work well with batch training on large data
> sets, with training from extensive o↵-line self play, or with learning from the interleaved
> experience of multiple agents on the same task. These and other settings are ways of
> working around a basic limitation of today’s deep learning methods, which struggle to
> learn rapidly in the incremental, online settings that are most natural for the reinforcement
> learning algorithms emphasized in this book. The problem is sometimes described as
> one of “catastrophic interference” or “correlated data.” When something new is learned
> it tends to replace what has previously been learned rather than adding to it, with the
> result that the beneﬁt of the older learning is lost. Techniques such as “replay bu↵ers”
> are often used to retain and replay old data so that its beneﬁts are not permanently lost.
> An honest assessment has to be that current deep learning methods are not well suited to
> online learning. We see no reason that this limitation is insurmountable, but algorithms
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 495 · book page 473 · b02 · lines 1522–1526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=495|PDF page 495]]

> ````text
> that address it, while at the same time retaining the advantages of deep learning, have
> not yet been devised. Most current deep learning research is directed toward working
> around this limitation rather than removing it.
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 495 · book page 473 · b03 · lines 1530–1548 · [[AI Engineer - Attachments/RLbook2020.pdf#page=495|PDF page 495]]

> ````text
> Second (and perhaps closely related), we still need methods for learning features such
> that subsequent learning generalizes well. This issue is an instance of a general problem
> variously called “representation learning,” “constructive induction,” and “meta-learning”—
> how can we use experience not just to learn a given desired function, but to learn inductive
> biases such that future learning generalizes better and is thus faster? This is an old
> problem, dating back to the origins of artiﬁcial intelligence and pattern recognition in
> the 1950s and 1960s.1 Such age should give one pause. Perhaps there is no solution. But
> it is equally likely that the time for ﬁnding a solution and demonstrating its e↵ectiveness
> has not yet arrived. Today machine learning is conducted at a far larger scale than it has
> been in the past, and the potential beneﬁts of a good representation learning method have
> become much more apparent. We note that a new annual conference—the International
> Conference on Learning Representations—has been exploring this and related topics
> every year since 2013. It is also less common to explore representation learning within
> a reinforcement learning context. Reinforcement learning brings some new possibilities
> to this old issue, such as the auxiliary tasks discussed in Section 17.1. In reinforcement
> learning, the problem of representation learning can be identiﬁed with the problem of
> learning the state-update function discussed in Section 17.3.
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 495 · book page 473 · b04 · lines 1552–1563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=495|PDF page 495]]

> ````text
> Third, we still need scalable methods for planning with learned environment models.
> Planning methods have proven extremely e↵ective in applications such as AlphaGo
> Zero and computer chess in which the model of the environment is known from the
> rules of the game or can otherwise be supplied by human designers. But cases of full
> model-based reinforcement learning, in which the environment model is learned from
> data and then used for planning, are rare. The Dyna system described in Chapter 8 is
> one example, but as described there and in most subsequent work it uses a tabular model
> without function approximation, which greatly limits its applicability. Only a few studies
> have included learned linear models, and even fewer have also explored the inclusion of
> temporally-abstract models using options as discussed in Section 17.2.
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 495 · book page 473 · b05 · lines 1567–1579 · [[AI Engineer - Attachments/RLbook2020.pdf#page=495|PDF page 495]]

> ````text
> More work is needed before planning with learned models can be e↵ective. For example,
> the learning of the model needs to be selective because the scope of a model strongly
> a↵ects planning eﬃciency. If a model focuses on the key consequences of the most
> important options, then planning can be eﬃcient and rapid, but if a model includes
> details of unimportant consequences of options that are unlikely to be selected, then
> planning may be almost useless. Environment models should be constructed judiciously
> with regard to both their states and dynamics with the goal of optimizing the planning
> process. The various parts of the model should be continually monitored as to the degree
> to which they contribute to, or detract from, planning eﬃciency. The ﬁeld has not
> yet addressed this complex of issues or designed model-learning methods that take into
> account their implications.
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 495 · book page 473 · b06 · lines 1583–1587 · [[AI Engineer - Attachments/RLbook2020.pdf#page=495|PDF page 495]]

> ````text
> 1Some would claim that deep learning solves this problem, for example, that DQN as described in
> Section 16.5 illustrates a solution, but we are unconvinced. There is as yet little evidence that deep
> learning alone solves the representation learning problem in a general and eﬃcient way.
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 496 · book page 474 · b02 · lines 1602–1612 · [[AI Engineer - Attachments/RLbook2020.pdf#page=496|PDF page 496]]

> ````text
> A fourth issue that needs to be addressed in future research is that of automating the
> choice of tasks on which an agent works and uses to structure its developing competence.
> It is usual in machine learning for human designers to set the tasks that the learning
> agent is expected to master. Because these tasks are known in advance and remain ﬁxed,
> they can be built into the learning algorithm code. However, looking ahead, we will want
> the agent to make its own choices about what tasks it should try to master. These might
> be subtasks of a speciﬁc overall task that is already known, or they might be intended to
> create building blocks that permit more eﬃcient learning of many di↵erent tasks that the
> agent is likely to face in the future but which are currently unknown.
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 496 · book page 474 · b03 · lines 1616–1631 · [[AI Engineer - Attachments/RLbook2020.pdf#page=496|PDF page 496]]

> ````text
> These tasks may be like the auxiliary tasks or the GVFs discussed in Section 17.1, or
> tasks solved by options as discussed in Section 17.2. In forming a GVF, for example, what
> should the cumulant, the policy, and the termination function be? The current state of
> the art is to select these manually, but far greater power and generality would come from
> making these task choices automatically, particularly when they derive from what the
> agent has previously constructed as a result of representation learning or experience with
> previous subproblems. If GVF design is automated, then the design choices themselves
> will have to be explicitly represented. Rather than the task choices being in the mind
> of the designer and built into the code, they will have to be in the machine itself in
> such a way that they can be set and changed, monitored, ﬁltered, and searched among
> automatically. Tasks could then be built hierarchically upon others much like features are
> in an ANN. The tasks are the questions, and the contents of the ANN are the answers to
> those questions. We expect there will need to be a full hierarchy of questions to match
> the hierarchy of answers provided by modern deep learning methods.
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 496 · book page 474 · b04 · lines 1635–1653 · [[AI Engineer - Attachments/RLbook2020.pdf#page=496|PDF page 496]]

> ````text
> The ﬁfth issue that we would like to highlight for future research is that of the
> interaction between behavior and learning via some computational analog of curiosity.
> In this chapter we have been imagining a setting in which many tasks are being learned
> simultaneously, using o↵-policy methods, from the same stream of experience. The actions
> taken will of course inﬂuence this stream of experience, which in turn will determine how
> much learning occurs and which tasks are learned. When reward is not available, or not
> strongly inﬂuenced by behavior, the agent is free to choose actions that maximize in
> some sense the learning on the tasks, that is, to use some measure of learning progress
> as an internal or “intrinsic” reward, implementing a computational form of curiosity. In
> addition to measuring learning progress, intrinsic reward can, among other possibilities,
> signal the receipt of unexpected, novel, or otherwise interesting input, or can assess the
> agent’s ability to cause changes in its environment. Intrinsic reward signals generated in
> these ways can be used by an agent to pose tasks for itself by deﬁning auxiliary tasks,
> GVFs, or options, as discussed above, so that skills learned in this way can contribute
> to the agent’s ability to master future tasks. The result is a computational analog of
> something like play. Many preliminary studies of such uses of intrinsic reward signals
> have been conducted, and exciting topics for future research remain in this general area.
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 496 · book page 474 · b05 · lines 1657–1662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=496|PDF page 496]]

> ````text
> A ﬁnal issue that demands attention in future research is that of developing methods to
> make it acceptably safe to embed reinforcement learning agents into physical environments.
> This is one of the most pressing areas for future research, and we discuss it further in the
> following section.
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 497 · book page 475 · b02 · lines 1677–1681 · [[AI Engineer - Attachments/RLbook2020.pdf#page=497|PDF page 497]]

> ````text
> 17.6
> Reinforcement Learning and the Future of
> Artiﬁcial Intelligence
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 497 · book page 475 · b03 · lines 1685–1698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=497|PDF page 497]]

> ````text
> When we were writing the ﬁrst edition of this book in the mid-1990s, artiﬁcial intelligence
> was making signiﬁcant progress and was having an impact on society, though it was
> mostly still the promise of artiﬁcial intelligence that was inspiring developments. Machine
> learning was part of that outlook, but it had not yet become indispensable to artiﬁcial
> intelligence. By today that promise has transitioned to applications that are changing the
> lives of millions of people, and machine learning has come into its own as a key technology.
> As we write this second edition, some of the most remarkable developments in artiﬁcial
> intelligence have involved reinforcement learning, most notably “deep reinforcement
> learning”—reinforcement learning with function approximation by deep artiﬁcial neural
> networks. We are at the beginning of a wave of real-world applications of artiﬁcial
> intelligence, many of which will include reinforcement learning, deep and otherwise, that
> will impact our lives in ways that are hard to predict.
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 497 · book page 475 · b04 · lines 1702–1711 · [[AI Engineer - Attachments/RLbook2020.pdf#page=497|PDF page 497]]

> ````text
> But an abundance of successful real-world applications does not mean that true
> artiﬁcial intelligence has arrived. Despite great progress in many areas, the gulf between
> artiﬁcial intelligence and the intelligence of humans, and other animals, remains great.
> Superhuman performance can be achieved in some domains, even formidable domains
> like Go, but it remains a signiﬁcant challenge to develop systems that are like us in
> being complete, interactive agents having general adaptability and problem-solving skills,
> emotional sophistication, creativity, and the ability to learn quickly from experience.
> With its focus on learning by interacting with dynamic environments, reinforcement
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 497 · book page 475 · b05 · lines 1715–1718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=497|PDF page 497]]

> ````text
> learning, as it develops over the future, will be a critical component of agents with these
> abilities.
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 497 · book page 475 · b06 · lines 1722–1731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=497|PDF page 497]]

> ````text
> Reinforcement learning’s connections to psychology and neuroscience (Chapters 14
> and 15) underscore its relevance to another longstanding goal of artiﬁcial intelligence:
> shedding light on fundamental questions about the mind and how it emerges from the
> brain. Reinforcement learning theory is already contributing to our understanding of
> the brain’s reward, motivation, and decision-making processes, and there is good reason
> to believe that through its links to computational psychiatry, reinforcement learning
> theory will contribute to methods for treating mental disorders, including drug abuse
> and addiction.
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 497 · book page 475 · b07 · lines 1735–1747 · [[AI Engineer - Attachments/RLbook2020.pdf#page=497|PDF page 497]]

> ````text
> Another contribution that reinforcement learning can make over the future is as an
> aid to human decision making. Policies derived by reinforcement learning in simulated
> environments can advise human decision makers in such areas as education, healthcare,
> transportation, energy, and public-sector resource allocation. Particularly relevant is the
> key feature of reinforcement learning that it takes long-term consequences of decisions
> into account. This is very clear in games like backgammon and Go, where some of
> the most impressive results of reinforcement learning have been demonstrated, but it
> is also a property of many high-stakes decisions that a↵ect our lives and our planet.
> Reinforcement learning follows related methods for advising human decision making that
> have been developed in the past by decision analysts in many disciplines. With advanced
> function approximation methods and massive computational power, reinforcement learning
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 498 · book page 476 · b02 · lines 1762–1765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=498|PDF page 498]]

> ````text
> methods have the potential to overcome some of the diﬃculties of scaling up traditional
> decision-support methods to larger and more complex problems.
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 498 · book page 476 · b03 · lines 1769–1785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=498|PDF page 498]]

> ````text
> The rapid pace of advances in artiﬁcial intelligence has led to warnings that artiﬁcial
> intelligence poses serious threats to our societies, even to humanity itself. The renowned
> scientist and artiﬁcial intelligence pioneer Herbert Simon anticipated the warnings we are
> hearing today in a presentation at the Earthware Symposium at CMU in 2000 (Simon,
> 2000).
> He spoke of the eternal conﬂict between the promise and perils of any new
> knowledge, reminding us of the Greek myths of Prometheus, the idealized hero of modern
> science, who stole ﬁre from the gods for the beneﬁt of mankind, and of Pandora, whose
> mythical box could be opened by a small and innocent action to release untold perils on
> the world. While accepting that this conﬂict is inevitable, Simon urged us to recognize
> that as designers of our future and not mere spectators, the decisions we make can tilt
> the scale in Prometheus’ favor. This is certainly true for reinforcement learning, which
> can beneﬁt society but can also produce undesirable outcomes if it is carelessly deployed.
> Thus, the safety of artiﬁcial intelligence applications involving reinforcement learning is a
> topic that deserves careful attention.
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 498 · book page 476 · b04 · lines 1789–1800 · [[AI Engineer - Attachments/RLbook2020.pdf#page=498|PDF page 498]]

> ````text
> A reinforcement learning agent can learn by interacting with either the real world or
> with a simulation of some piece of the real world, or by a mixture of these two sources of
> experience. Simulators provide safe environments in which an agent can explore and learn
> without risking real damage to itself or to its environment. In most current applications,
> policies are learned from simulated experience instead of direct interaction with the
> real world. In addition to avoiding undesirable real-world consequences, learning from
> simulated experience can make virtually unlimited data available for learning, generally
> at less cost than needed to obtain real experience, and because simulations typically run
> much faster than real time, learning can often occur more quickly than if it relied on real
> experience.
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 498 · book page 476 · b05 · lines 1804–1813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=498|PDF page 498]]

> ````text
> Nevertheless, the full potential of reinforcement learning requires reinforcement learning
> agents to be embedded into the ﬂow of real-world experience, where they act, explore,
> and learn in our world, and not just in their worlds. After all, reinforcement learning
> algorithms—at least those upon which we focus in this book—are designed to learn online,
> and they emulate many aspects of how animals are able to survive in nonstationary and
> hostile environments. Embedding reinforcement learning agents in the real world can be
> transformative in realizing the promises of artiﬁcial intelligence to amplify and extend
> human abilities.
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 498 · book page 476 · b06 · lines 1817–1826 · [[AI Engineer - Attachments/RLbook2020.pdf#page=498|PDF page 498]]

> ````text
> A major reason for wanting a reinforcement learning agent to act and learn in the real
> world is that it is often diﬃcult, sometimes impossible, to simulate real-world experience
> with enough ﬁdelity to make the resulting policies, whether derived by reinforcement
> learning or by other methods, work well—and safely—when directing real actions. This
> is especially true for environments whose dynamics depend on the behavior of humans,
> such as in education, healthcare, transportation, and public policy—domains that can
> surely beneﬁt from improved decision making. However, it is for real-world embedded
> agents that warnings about potential dangers of artiﬁcial intelligence need to be heeded.
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 498 · book page 476 · b07 · lines 1830–1834 · [[AI Engineer - Attachments/RLbook2020.pdf#page=498|PDF page 498]]

> ````text
> Some of these warnings are particularly relevant to reinforcement learning. Because
> reinforcement learning is based on optimization, it inherits the plusses and minuses of all
> optimization methods. On the minus side is the problem of devising objective functions,
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 499 · book page 477 · b02 · lines 1849–1862 · [[AI Engineer - Attachments/RLbook2020.pdf#page=499|PDF page 499]]

> ````text
> or reward signals in the case of reinforcement learning, so that optimization produces
> the desired results while avoiding undesirable results. We said in Section 17.4 that
> reinforcement learning agents can discover unexpected ways to make their environments
> deliver reward, some of which might be undesirable, or even dangerous. When we specify
> what we want a system to learn only indirectly, as we do in designing a reinforcement
> learning system’s reward signal, we will not know how closely the agent will fulﬁll our desire
> until its learning is complete. This is hardly a new problem with reinforcement learning;
> recognition of it has a long history in both literature and engineering. For example, in
> Goethe’s poem “The Sorcerer’s Apprentice” (Goethe, 1878), the apprentice uses magic to
> enchant a broom to do his job of fetching water, but the result is an unintended ﬂood due
> to the apprentice’s inadequate knowledge of magic. In the engineering context, Norbert
> Wiener, the founder of cybernetics, warned of this problem more than half a century ago
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 499 · book page 477 · b03 · lines 1866–1876 · [[AI Engineer - Attachments/RLbook2020.pdf#page=499|PDF page 499]]

> ````text
> by relating the supernatural story of “The Monkey’s Paw” (Wiener, 1964): “... it grants
> what you ask for, not what you should have asked for or what you intend” (p. 59). The
> problem has also been discussed at length in a modern context by Nick Bostrom (2014).
> Anyone having experience with reinforcement learning has likely seen their systems
> discover unexpected ways to obtain a lot of reward. Sometimes the unexpected behavior
> is good: it solves a problem in a nice new way. In other instances, what the agent
> learns violates considerations that the system designer may never have thought about.
> Careful design of reward signals is essential if an agent is to act in the real world with no
> opportunity for human vetting of its actions or means to easily interrupt its behavior.
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 499 · book page 477 · b04 · lines 1880–1890 · [[AI Engineer - Attachments/RLbook2020.pdf#page=499|PDF page 499]]

> ````text
> Despite the possibility of unintended negative consequences, optimization has been used
> for hundreds of years by engineers, architects, and others whose designs have positively
> impacted the world. We owe much that is good in our environment to the application
> of optimization methods. Many approaches have been developed to mitigate the risk
> of optimization, such as adding hard and soft constraints, restricting optimization to
> robust and risk-sensitive policies, and optimizing with multiple objective functions. Some
> of these approaches have been adapted to reinforcement learning, and more research is
> needed to address these concerns. The problem of ensuring that a reinforcement learning
> agent’s goal is attuned to our own remains a challenge.
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 499 · book page 477 · b05 · lines 1894–1900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=499|PDF page 499]]

> ````text
> Another challenge if reinforcement learning agents are to act and learn in the real world
> is not just about what they might learn eventually, but about how they will behave while
> they are learning. How do you make sure that an agent gets enough experience to learn a
> high-performing policy, all the while not harming its environment, other agents, or itself
> (or more realistically, while keeping the probability of harm acceptably low)? This problem
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 499 · book page 477 · b06 · lines 1904–1915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=499|PDF page 499]]

> ````text
> is also not novel or unique to reinforcement learning. Risk management and mitigation
> for embedded reinforcement learning is similar to what control engineers have had to
> confront from the beginning of using automatic control in situations where a controller’s
> behavior can have unacceptable, possibly catastrophic, consequences, as in the control of
> an aircraft or a delicate chemical process. Control applications rely on careful system
> modeling, model validation, and extensive testing, and there is a highly-developed body
> of theory aimed at ensuring convergence and stability of adaptive controllers designed for
> use when the dynamics of the system to be controlled are not fully known. Theoretical
> guarantees are never iron-clad because they depend on the validity of the assumptions
> underlying the mathematics, but without this theory, combined with risk-management
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 500 · book page 478 · b02 · lines 1930–1937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=500|PDF page 500]]

> ````text
> and mitigation practices, automatic control—adaptive and otherwise—would not be as
> beneﬁcial as it is today in improving the quality, eﬃciency, and cost-e↵ectiveness of
> processes on which we have come to rely. One of the most pressing areas for future
> reinforcement learning research is to adapt and extend methods developed in control
> engineering with the goal of making it acceptably safe to fully embed reinforcement
> learning agents into physical environments.
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 500 · book page 478 · b03 · lines 1941–1957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=500|PDF page 500]]

> ````text
> In closing, we return to Simon’s call for us to recognize that we are designers of our
> future and not simply spectators. By decisions we make as individuals, and by the
> inﬂuence we can exert on how our societies are governed, we can work toward ensuring
> that the beneﬁts made possible by a new technology outweigh the harm it can cause.
> There is ample opportunity to do this in the case of reinforcement learning, which can
> help improve the quality, fairness, and sustainability of life on our planet, but which
> can also release new perils. A threat already here is the displacement of jobs caused
> by applications of artiﬁcial intelligence. Still there are good reasons to believe that the
> beneﬁts of artiﬁcial intelligence can outweigh the disruption it causes. As to safety,
> hazards possible with reinforcement learning are not completely di↵erent from those
> that have been managed successfully for related applications of optimization and control
> methods. As reinforcement learning moves out into the real world in future applications,
> developers have an obligation to follow best practices that have evolved for similar
> technologies, while at the same time extending them to make sure that Prometheus keeps
> the upper hand.
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 500 · book page 478 · b05 · lines 1967–1971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=500|PDF page 500]]

> ````text
> 17.1
> General value functions were ﬁrst explicitly identiﬁed by Sutton and colleagues
> (Sutton, 1995a; Sutton et al., 2011; Modayil, White, and Sutton, 2013). Ring (in
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 500 · book page 478 · b06 · lines 1975–1978 · [[AI Engineer - Attachments/RLbook2020.pdf#page=500|PDF page 500]]

> ````text
> preparation) developed an extensive thought experiment with GVFs (“forecasts”)
> that has been inﬂuential despite not yet having been published.
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 500 · book page 478 · b07 · lines 1982–1988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=500|PDF page 500]]

> ````text
> The ﬁrst demonstrations of multi-headed learning in reinforcement learning
> were by Jaderberg et al. (2017). Bellemare, Dabney, and Munos (2017) showed
> that predicting more things about the distribution of reward could signiﬁcantly
> accelerate learning to optimize its expectation, an instance of auxiliary tasks.
> Many others have since taken up this line of research.
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 500 · book page 478 · b08 · lines 1992–1998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=500|PDF page 500]]

> ````text
> The general theory of classical conditioning as learned predictions together with
> built-in, reﬂexive reactions to the predictions has not to our knowledge been
> clearly articulated in the psychological literature. Modayil and Sutton (2014)
> describe it as an approach to the engineering of robots and other agents, calling
> it “Pavlovian control” to allude to its roots in classical conditioning.
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 500 · book page 478 · b09 · lines 2002–2009 · [[AI Engineer - Attachments/RLbook2020.pdf#page=500|PDF page 500]]

> ````text
> 17.2
> The formalization of temporally abstract courses of action as options was intro-
> duced by Sutton, Precup, and Singh (1999), building on prior work by Parr (1998)
> and Sutton (1995a), and on classical work on Semi-MDPs (e.g., see Puterman,
> 1994). Precup’s (2000) PhD thesis developed option ideas fully. An important
> limitation of these early works is that they did not treat the o↵-policy case
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b02 · lines 2024–2031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> with function approximation. Intra-option learning in general requires o↵-policy
> learning, which could not be done reliably with function approximation at that
> time. Although now we have a variety of stable o↵-policy learning methods using
> function approximation, their combination with option ideas had not been signif-
> icantly explored at the time of publication of this book. Barto and Mahadevan
> (2003) and Hengst (2012) review the options formalism and other approaches to
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b03 · lines 2035–2037 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> temporal abstraction.
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b04 · lines 2041–2045 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> Using GVFs to implement option models has not previously been described. Our
> presentation uses the trick introduced by Modayil, White, and Sutton (2014) for
> predicting signals at the termination of policies.
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b05 · lines 2049–2053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> Among the few works that have learned option models with function approxi-
> mation are those by Sorg and Singh (2010), and by Bacon, Harb, and Precup
> (2017).
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b06 · lines 2057–2060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> The extension of options and option models to the average-reward setting has
> not yet been developed in the literature.
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b07 · lines 2064–2071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> 17.3
> A good presentation of the POMDP approach is given by Monahan (1982). PSRs
> and tests were introduced by Littman, Sutton, and Singh (2002). OOMs were
> introduced by Jaeger (1997, 1998, 2000). Sequential Systems, which unify PSRs,
> OOMs, and many other works, were introduced in the PhD thesis of Michael Thon
> (2017; Thon and Jaeger, 2015). Extensions to networks of temporal relationships
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b08 · lines 2075–2078 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> were developed by Tanner (2006; Sutton and Tanner, 2005) and then extended
> to options (Sutton, Rafols, and Koop, 2006).
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b09 · lines 2082–2089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> The theory of reinforcement learning with a non-Markov state representation was
> developed explicitly by Singh, Jaakkola, and Jordan (1994; Jaakkola, Singh, and
> Jordan, 1995). Early reinforcement learning approaches to partial observability
> were developed by Chrisman (1992), McCallum (1993, 1995), Parr and Russell
> (1995), Littman, Cassandra, and Kaelbling (1995), and by Lin and Mitchell
> (1992).
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b10 · lines 2093–2098 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> 17.4
> Early e↵orts to include advice and teaching in reinforcement learning include
> those by Lin (1992), Maclin and Shavlik (1994), Clouse (1996), and Clouse and
> Utgo↵(1992).
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b11 · lines 2102–2107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> Skinner’s shaping should not be confused with the “potential-based shaping”
> technique introduced by Ng, Harada, and Russell (1999). Their technique has
> been shown by Wiewiora (2003) to be equivalent to the simpler idea of providing
> an initial approximation to the value function, as in (17.11).
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 501 · book page 479 · b12 · lines 2111–2119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=501|PDF page 501]]

> ````text
> 17.5
> We recommend the book by Goodfellow, Bengio, and Courville (2016) for discus-
> sion of today’s deep learning techniques. The problem of catastrophic interference
> in ANNs was developed by McCloskey and Cohen (1989), Ratcli↵(1990), and
> French (1999). The idea of a replay bu↵er was introduced by Lin (1992) and used
> prominently in deep learning in the Atari game playing system (Section 16.5,
> Mnih et al., 2013, 2015).
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 502 · book page 480 · b02 · lines 2134–2137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=502|PDF page 502]]

> ````text
> Minsky (1961) was one of the ﬁrst to identify the problem of representation
> learning.
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 502 · book page 480 · b03 · lines 2141–2145 · [[AI Engineer - Attachments/RLbook2020.pdf#page=502|PDF page 502]]

> ````text
> Among the few works to consider planning with learned, approximate models
> are those by Kuvayev and Sutton (1996), Sutton, Szepesvari, Geramifard, and
> Bowling (2008), Nouri and Littman (2009), and Hester and Stone (2012).
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 502 · book page 480 · b04 · lines 2149–2154 · [[AI Engineer - Attachments/RLbook2020.pdf#page=502|PDF page 502]]

> ````text
> The need to be selective in model construction to avoid slowing planning is well
> known in artiﬁcial intelligence. Some of the classic work is by Minton (1990) and
> Tambe, Newell, and Rosenbloom (1990). Hauskrecht, Meuleau, Kaelbling, Dean,
> and Boutilier (1998) showed this e↵ect in MDPs with deterministic options.
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH17 Frontiers|Source note]] · PDF page 502 · book page 480 · b05 · lines 2158–2169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=502|PDF page 502]]

> ````text
> Schmidhuber (1991a, b) proposed how something like curiosity would result if
> reward signals were a function of how quickly an agent’s environment model
> is improving. The empowerment function proposed by Klyubin, Polani, and
> Nehaniv (2005) is an information-theoretic measure of an agent’s ability to control
> its environment that can function as an intrinsic reward signal. Baldassarre and
> Mirolli (2013) is a collection of contributions by researchers studying intrinsic
> reward and motivation from both biological and computational perspectives,
> including a perspective on “intrinsically-motivated reinforcement learning,” to
> use the term introduced by Singh, Barto, and Chentenez (2004). See also Oudeyer
> and Kaplan (2007), Oudeyer, Kaplan, and Hafner (2007), and Barto (2013).
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch17",
  "raw": "Sutton and Barto — RLbook — CH17 Frontiers.md",
  "title": "Sutton and Barto · Frontiers (PDF 481–502)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 481,
    "last": 502
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-frontiers": [
      "Sutton and Barto Chapter 17 on frontiers",
      "artifact",
      "General value functions, options, state construction, reward design and research challenges."
    ],
    "rl-general-value-function": [
      "General value function",
      "concept",
      "Expected accumulation of an arbitrary signal under a target policy and state-dependent continuation factors."
    ],
    "rl-cumulant": [
      "Cumulant signal",
      "concept",
      "The quantity accumulated by a general value function, which may be sensory, internal or rewarding."
    ],
    "rl-auxiliary-task": [
      "Auxiliary reinforcement-learning task",
      "task",
      "An additional prediction or control objective learned alongside the primary task, possibly from shared experience and representation."
    ],
    "rl-option": [
      "Temporally extended option",
      "concept",
      "A policy and a stochastic termination rule for executing a course of action over one or more steps."
    ],
    "rl-option-model": [
      "Option model",
      "model",
      "Predicts cumulative reward and discounted termination outcomes from invoking an option."
    ],
    "rl-planning-with-options": [
      "Planning with options",
      "method",
      "Uses option models in Bellman backups to plan across variable-duration decisions."
    ],
    "rl-observation-action-history": [
      "Observation–action history",
      "artifact",
      "The agent's past observations and chosen actions, available for constructing a predictive state."
    ],
    "rl-history-markov-state": [
      "Predictively sufficient Markov state",
      "concept",
      "A summary of history that preserves every future test probability conditional on chosen actions."
    ],
    "rl-predictive-test": [
      "Predictive state test",
      "concept",
      "A proposed future action and observation sequence whose conditional success probability probes the state."
    ],
    "rl-state-update-function": [
      "Recursive state-update function",
      "implementation",
      "Produces the next internal state from current state, action and next observation."
    ],
    "pomdp": [
      "Partially observable Markov decision process",
      "concept",
      "A decision process with latent Markov states and observations that expose incomplete information about them."
    ],
    "rl-belief-state": [
      "POMDP belief state",
      "state",
      "The posterior distribution over latent states conditioned on interaction history."
    ],
    "rl-predictive-state-representation": [
      "Predictive state representation",
      "concept",
      "Represents state using probabilities of selected future tests."
    ],
    "rl-reward-design": [
      "Reward signal design",
      "activity",
      "Specifies the feedback an environment gives to guide behavior."
    ],
    "rl-sparse-reward": [
      "Sparse reward problem",
      "problem",
      "The agent initially seldom reaches states or transitions that yield useful reward."
    ],
    "rl-value-prior": [
      "Value-function prior",
      "implementation",
      "Adds an initial guess to the parameterized value function to guide learning while preserving the reward signal."
    ],
    "rl-curriculum-shaping": [
      "Adaptive task and reward shaping",
      "method",
      "Begins with reachable rewards and changes the reward or dynamics as skill grows."
    ],
    "rl-bilevel-reward-optimization": [
      "Bilevel reward optimization",
      "method",
      "An outer optimizer scores reward designs by the performance of agents trained with each candidate signal."
    ],
    "rl-intrinsic-curiosity": [
      "Intrinsic curiosity reward",
      "concept",
      "Reward from novelty, surprise, learning progress or related internal signals."
    ],
    "rl-continual-learning": [
      "Continual reinforcement learning",
      "problem",
      "Retaining and updating useful behavior and predictions over an ongoing, changing stream of experience."
    ],
    "rl-partial-observation-interface": [
      "Partial-observation interaction",
      "concept",
      "An environment sends observations about a latent state and the agent chooses actions from observed history."
    ],
    "rl-state-construction-architecture": [
      "Agent architecture for partial observation",
      "system",
      "A conceptual agent composes a state updater, policy, value function, learned model and planner."
    ],
    "rl-inverse-reinforcement-learning": [
      "Inverse reinforcement learning",
      "method",
      "Infers a reward function that explains observed behavior under a model of the decision problem."
    ],
    "rl-potential-based-shaping": [
      "Potential-based reward shaping",
      "method",
      "Adjusts rewards by discounted changes in a scalar potential, relating to value initialization."
    ],
    "rl-pavlovian-control": [
      "Pavlovian control",
      "method",
      "Connects learned predictions to fixed responses in order to guide behavior."
    ],
    "rl-simulator-transfer-gap": [
      "Simulation-to-reality gap",
      "problem",
      "A policy learned in simulation can behave differently outside it when the model misses relevant dynamics."
    ],
    "rl-decision-support": [
      "Reinforcement learning decision support",
      "activity",
      "Uses policies derived from simulation or experience to inform human sequential decisions."
    ],
    "rl-catastrophic-interference": [
      "Catastrophic interference during learning",
      "problem",
      "New training disrupts previously acquired predictions or behavior."
    ],
    "rlbook-average-option-exercise": [
      "Average reward option exercise",
      "task",
      "Derive a hierarchical Bellman equation and the two parts of an option model for a reward-rate objective."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-frontiers",
      "description",
      [
        "r01",
        "r02",
        "r03"
      ]
    ],
    [
      "rlbook-frontiers",
      "contains",
      "rl-general-value-function",
      "definition",
      [
        "r04",
        "r05",
        "r06",
        "r19"
      ]
    ],
    [
      "rl-general-value-function",
      "uses",
      "rl-cumulant",
      "definition",
      [
        "r06",
        "r19",
        "r21"
      ],
      {
        "scope": "The signal may be sound, color, another prediction or another real-valued input."
      }
    ],
    [
      "rl-general-value-function",
      "uses",
      "rl-variable-discount",
      "definition",
      [
        "r05",
        "r06",
        "r19"
      ]
    ],
    [
      "rl-general-value-function",
      "uses",
      "rl-target-policy",
      "definition",
      [
        "r06",
        "r18",
        "r19"
      ]
    ],
    [
      "rl-auxiliary-task",
      "uses",
      "rl-general-value-function",
      "proposal",
      [
        "r21",
        "r22",
        "r23",
        "r24",
        "r25",
        "r26",
        "r29",
        "r30"
      ],
      {
        "mechanisms": "Shared representation learning, anticipatory responses, and learning the state representation."
      }
    ],
    [
      "rl-option",
      "implements",
      "rl-hierarchical-actions",
      "definition",
      [
        "r31",
        "r32",
        "r33",
        "r34",
        "r37",
        "r38"
      ],
      {
        "components": "Internal policy and state-dependent continuation probability in the chapter’s formulation. A primitive action is a one-step option."
      }
    ],
    [
      "rl-option-model",
      "subtype_of",
      "rl-environment-model",
      "definition",
      [
        "r39",
        "r45",
        "r50"
      ]
    ],
    [
      "rl-option-model",
      "uses",
      "rl-general-value-function",
      "proposal",
      [
        "r77",
        "r219",
        "r221"
      ],
      {
        "construction": "Use reward as the cumulant for the reward model. For each destination state use a termination-weighted indicator as the transition cumulant."
      }
    ],
    [
      "rl-planning-with-options",
      "uses",
      "rl-option-model",
      "definition",
      [
        "r53",
        "r65",
        "r66",
        "r76",
        "r77",
        "r78"
      ]
    ],
    [
      "rl-planning-with-options",
      "uses",
      "rl-value-iteration",
      "description",
      [
        "r76"
      ],
      {
        "scope": "All primitive actions allow convergence to the usual optimal value; restricting options instead optimizes within the restricted hierarchy."
      }
    ],
    [
      "rl-history-markov-state",
      "uses",
      "rl-observation-action-history",
      "definition",
      [
        "r83",
        "r84",
        "r85",
        "r92",
        "r93",
        "r94",
        "r95",
        "r96",
        "r97"
      ]
    ],
    [
      "rl-history-markov-state",
      "uses",
      "rl-predictive-test",
      "definition",
      [
        "r93",
        "r94",
        "r95",
        "r96",
        "r97"
      ]
    ],
    [
      "rl-state-update-function",
      "produces",
      "rl-history-markov-state",
      "proposal",
      [
        "r98",
        "r99",
        "r100",
        "r101",
        "r112",
        "r113",
        "r114"
      ],
      {
        "scope": "The recursive construction is useful when it preserves enough information while staying compact."
      }
    ],
    [
      "pomdp",
      "uses",
      "rl-belief-state",
      "definition",
      [
        "r120",
        "r121",
        "r122",
        "r123",
        "r131"
      ],
      {
        "constraints": "Bayesian update assumes a known model and trades tractable state dimension against potentially expensive inference."
      }
    ],
    [
      "rl-predictive-state-representation",
      "uses",
      "rl-predictive-test",
      "definition",
      [
        "r132",
        "r136",
        "r137",
        "r138",
        "r139",
        "r140"
      ],
      {
        "caveat": "Small errors in one-step predictions can compound on longer tests."
      }
    ],
    [
      "rl-reward-design",
      "modifies",
      "rl-reward-signal",
      "definition",
      [
        "r144",
        "r145",
        "r146",
        "r147",
        "r148",
        "r149"
      ]
    ],
    [
      "rl-reward-design",
      "warns_about",
      "reward-hacking",
      "description",
      [
        "r147",
        "r152",
        "r164",
        "r167",
        "r199",
        "r202",
        "r203",
        "r204",
        "r205",
        "r206",
        "r209"
      ],
      {
        "risk": "An agent may discover ways to earn specified reward that diverge from the intended objective."
      }
    ],
    [
      "rl-value-prior",
      "addresses",
      "rl-sparse-reward",
      "recommendation",
      [
        "r152",
        "r153",
        "r154"
      ],
      {
        "scope": "Optimistic or informed initialization may guide discovery; faster learning is not guaranteed."
      }
    ],
    [
      "rl-curriculum-shaping",
      "applies",
      "conditioning-shaping",
      "description",
      [
        "r155",
        "r156"
      ],
      {
        "mechanism": "Change reward and possibly dynamics over a sequence of increasingly difficult tasks."
      }
    ],
    [
      "rl-bilevel-reward-optimization",
      "optimizes",
      "rl-reward-design",
      "proposal",
      [
        "r160",
        "r161",
        "r162",
        "r163"
      ],
      {
        "inner_loop": "Train RL system with a candidate signal",
        "outer_loop": "Evaluate its result on a distinct high-level objective."
      }
    ],
    [
      "rl-intrinsic-curiosity",
      "supports",
      "rl-auxiliary-task",
      "proposal",
      [
        "r180",
        "r181",
        "r182",
        "r235"
      ],
      {
        "mechanism": "Steer experience toward learning progress or informative novelty even without an immediate external signal."
      }
    ],
    [
      "rlbook-frontiers",
      "addresses",
      "rl-continual-learning",
      "description",
      [
        "r168",
        "r169",
        "r170",
        "r173",
        "r174",
        "r175",
        "r176",
        "r183"
      ],
      {
        "research_questions": "Incremental online approximation, learning features, scalable planning with learned models, selecting tasks, exploration for learning and ongoing adaptation."
      }
    ],
    [
      "rl-general-value-function",
      "has_value",
      {
        "value": "v_{π,γ,C}(s)=E[Σ_{k=t}^∞ (∏_{i=t+1}^k γ(Sᵢ)) Cₖ₊₁ ∣ Sₜ=s, Aₜ:∞∼π]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r19"
      ],
      {
        "equation": "17.1"
      }
    ],
    [
      "rl-option-model",
      "has_value",
      {
        "value": "r(s,ω)=E[Σ_{j=0}^{τ−1}γʲRⱼ₊₁ ∣ S₀=s, A₀:τ−1∼π_ω, τ∼γ_ω]",
        "datatype": "math"
      },
      "definition",
      [
        "r39",
        "r40",
        "r41",
        "r42",
        "r43",
        "r44",
        "r45"
      ],
      {
        "equation": "17.2",
        "meaning": "Discounted reward to option termination"
      }
    ],
    [
      "rl-option-model",
      "has_value",
      {
        "value": "p(s′∣s,ω)=Σ_{k=1}^∞γᵏ Pr{Sₖ=s′,τ=k ∣ S₀=s,A₀:k−1∼π_ω}",
        "datatype": "math"
      },
      "definition",
      [
        "r45",
        "r46",
        "r47",
        "r48",
        "r49",
        "r50"
      ],
      {
        "equation": "17.3",
        "meaning": "Discounted termination distribution; its mass can be below one."
      }
    ],
    [
      "rl-planning-with-options",
      "has_value",
      {
        "value": "v_π(s)=Σ_{ω∈Ω(s)}π(ω∣s)[r(s,ω)+Σ_s′p(s′∣s,ω)v_π(s′)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r65"
      ],
      {
        "equation": "17.4",
        "scope": "Discount is already in the option model."
      }
    ],
    [
      "rl-planning-with-options",
      "has_value",
      {
        "value": "vₖ₊₁(s)=max_{ω∈Ω(s)}[r(s,ω)+Σ_s′p(s′∣s,ω)vₖ(s′)]",
        "datatype": "math"
      },
      "definition",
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
        "r76"
      ],
      {}
    ],
    [
      "rl-history-markov-state",
      "has_value",
      {
        "value": "f(h)=f(h′) ⇒ p(τ∣h)=p(τ∣h′) for every predictive test τ",
        "datatype": "math"
      },
      "definition",
      [
        "r92",
        "r93",
        "r94",
        "r95",
        "r96",
        "r97"
      ],
      {}
    ],
    [
      "rl-state-update-function",
      "has_value",
      {
        "value": "Sₜ₊₁=u(Sₜ,Aₜ,Oₜ₊₁)",
        "datatype": "math"
      },
      "definition",
      [
        "r98",
        "r99",
        "r100",
        "r101"
      ],
      {}
    ],
    [
      "rl-belief-state",
      "has_value",
      {
        "value": "u(s,a,o)[i]=[Σₓs[x]p(i,o∣x,a)]/[ΣₓΣₓ′s[x]p(x′,o∣x,a)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r131"
      ],
      {
        "equation": "17.10",
        "condition": "Observed o has positive conditional probability."
      }
    ],
    [
      "rl-value-prior",
      "has_value",
      {
        "value": "v̂(s,w)=wᵀx(s)+v₀(s) with initial w=0",
        "datatype": "math"
      },
      "definition",
      [
        "r152",
        "r153",
        "r154"
      ],
      {
        "equation": "17.11"
      }
    ],
    [
      "rlbook-average-option-exercise",
      "addresses",
      "rl-option-model",
      "description",
      [
        "r80",
        "r81",
        "r82"
      ],
      {
        "scope": "Exercise 17.1 asks how discounted option models and averaging backups generalize to average reward."
      }
    ],
    [
      "rl-partial-observation-interface",
      "uses",
      "rl-observation-action-history",
      "definition",
      [
        "r86",
        "r87",
        "r88",
        "r89"
      ],
      {
        "scope": "The chapter assumes reward is a known function of observation, with episodes optionally ending at a terminal observation."
      }
    ],
    [
      "rl-state-construction-architecture",
      "uses",
      "rl-state-update-function",
      "illustration",
      [
        "r104",
        "r105",
        "r106",
        "r107",
        "r108",
        "r109",
        "r110",
        "r111",
        "r112",
        "r117"
      ],
      {
        "flow": "Combine last action and next observation to form state; state feeds the policy, value function and planner. Action, reward and state train the model; the planner can run outside the interaction cadence."
      }
    ],
    [
      "rl-history-markov-state",
      "has_constraint",
      {
        "value": "For an incrementally updatable state, exact prediction of every one-step test suffices for every future test.",
        "datatype": "text"
      },
      "description",
      [
        "r115",
        "r116",
        "r119",
        "r133",
        "r141"
      ],
      {
        "cost": "Expanding all possible long paths can be exponentially expensive, and small approximate one-step errors accumulate."
      }
    ],
    [
      "rl-inverse-reinforcement-learning",
      "supports",
      "rl-reward-design",
      "description",
      [
        "r156",
        "r159"
      ],
      {
        "scope": "The discussed approach assumes known dynamics and features allowing a linear reward and repeatedly solves the decision problem."
      }
    ],
    [
      "rl-continual-learning",
      "addresses",
      "rl-catastrophic-interference",
      "description",
      [
        "r177",
        "r229"
      ],
      {
        "scope": "The chapter questions whether DQN alone solves general representation learning and cites early catastrophic-interference and replay work."
      }
    ],
    [
      "rlbook-frontiers",
      "supports",
      "rl-decision-support",
      "forecast",
      [
        "r186",
        "r187",
        "r188",
        "r189",
        "r190",
        "r191",
        "r194"
      ],
      {
        "scope": "The authors see promise in long-horizon support for human decisions and in explaining reward, motivation, and choices in psychology and neuroscience. Superhuman results in Go remain domain specific."
      }
    ],
    [
      "rlbook-frontiers",
      "warns_about",
      "rl-simulator-transfer-gap",
      "description",
      [
        "r195",
        "r196",
        "r197",
        "r198",
        "r210"
      ],
      {
        "scope": "Simulation enables trial and error without physical harm, but may misrepresent human dynamics or safety-relevant consequences. The closing argument emphasizes human involvement and governance."
      }
    ],
    [
      "rl-general-value-function",
      "has_value",
      {
        "value": "Sutton 1995a; Sutton et al. 2011; Modayil, White and Sutton 2013",
        "datatype": "text"
      },
      "reported",
      [
        "r212",
        "r213"
      ],
      {
        "scope": "Early GVF identification and Ring's influential forecast thought experiment."
      }
    ],
    [
      "rl-auxiliary-task",
      "has_value",
      {
        "value": "Jaderberg et al. 2017; Bellemare, Dabney and Munos 2017",
        "datatype": "text"
      },
      "reported",
      [
        "r214"
      ],
      {
        "scope": "Multiheaded auxiliary learning and return-distribution prediction examples."
      }
    ],
    [
      "rl-pavlovian-control",
      "uses",
      "rl-general-value-function",
      "proposal",
      [
        "r215"
      ],
      {
        "attribution": "Modayil and Sutton 2014, using built-in responses triggered by learned predictions."
      }
    ],
    [
      "rl-option",
      "has_value",
      {
        "value": "Sutton, Precup and Singh 1999; Precup 2000",
        "datatype": "text"
      },
      "reported",
      [
        "r216",
        "r219",
        "r220",
        "r222",
        "r223"
      ],
      {
        "history": "Builds on semi-Markov decision processes, with early results limited in off-policy learning and cited extensions to function approximation. The book identifies reward-rate options as a gap."
      }
    ],
    [
      "rl-predictive-state-representation",
      "has_value",
      {
        "value": "Littman, Sutton and Singh 2002",
        "datatype": "text"
      },
      "reported",
      [
        "r224",
        "r225",
        "r226"
      ],
      {
        "scope": "The bibliography connects predictive states to observable operator models and sequential systems and cites early partially observable learning."
      }
    ],
    [
      "rl-reward-design",
      "has_value",
      {
        "value": "Lin 1992; Maclin and Shavlik 1994; Clouse 1996; Clouse and Utgoff 1992",
        "datatype": "text"
      },
      "reported",
      [
        "r227"
      ],
      {
        "scope": "Early incorporation of advice and teaching into reinforcement learning."
      }
    ],
    [
      "rl-potential-based-shaping",
      "compares",
      "rl-value-prior",
      "reported",
      [
        "r228"
      ],
      {
        "scope": "Ng, Harada and Russell 1999 proposed potential-based shaping; equivalence to initializing values is cited to Wiewiora 2003 under matching assumptions."
      }
    ],
    [
      "rl-model-learning",
      "supports",
      "rl-planning-with-options",
      "description",
      [
        "r232",
        "r233",
        "r234"
      ],
      {
        "scope": "Representation and model scope matter to planning; the cited work discusses selective model construction and deterministic options."
      }
    ],
    [
      "rl-history-markov-state",
      "has_value",
      {
        "value": "f(h)=f(h′) ⇒ Pr(Oₜ₊₁=o∣Hₜ=h,Aₜ=a)=Pr(Oₜ₊₁=o∣Hₜ=h′,Aₜ=a)",
        "datatype": "math"
      },
      "definition",
      [
        "r113",
        "r114",
        "r115",
        "r116"
      ],
      {
        "equation": "17.8",
        "condition": "For all histories, next observations and actions and with a recursive state update."
      }
    ]
  ],
  "dispositions": {
    "r20": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r27": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r28": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r35": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r36": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r51": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r52": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r79": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r90": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r91": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r102": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r103": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r118": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r134": [
      "metadata",
      "Rendered pages show only running or footnote and mathematical rules, with substantive content covered by text and equations."
    ],
    "r135": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r142": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r143": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r150": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r151": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r157": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r158": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r165": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r166": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r171": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r172": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r178": [
      "metadata",
      "Rendered pages show only running or footnote and mathematical rules, with substantive content covered by text and equations."
    ],
    "r179": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r184": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r185": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r192": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r193": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r200": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r201": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r207": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r208": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r211": [
      "navigation",
      "End section and bibliography headings."
    ],
    "r217": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r218": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r230": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r231": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r236": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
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
  "raw_sha256": "679f2ca1605f55520b5c07a8497b4c914afea15b9e13a0f7930dc934539712c4",
  "summary_sha256": "c4b350cd97125b702a4f36a2255f567fe6cd9762108bc176e7544bfe852ee73a"
}
-->
