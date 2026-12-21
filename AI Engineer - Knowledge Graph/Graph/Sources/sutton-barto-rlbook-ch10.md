---
type: kg-source
kg_id: sutton-barto-rlbook-ch10
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 8e2924425bd2522fd5a9e6d4ec0bcee0b44bcdbf3acea640ae208df2437ba509
summary_sha256: e7e0154261f7dfc755dd27497252487e660137ae7ae68adb4d261e73271178a8
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-function-approximation"]
source_url: null
published: "2018"
---
# Sutton and Barto · On-policy Control with Approximation (PDF 265–278)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=265|PDF pages 265–278]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-control|Sutton and Barto Chapter 10 on approximate control]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-e7451a1bf957
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · definition · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r25|r25]] ^a-e4b7487074c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · definition · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence r25|r25]] ^a-9cdb6938d930
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] · illustration · [[#Evidence r40|r40]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r80|r80]] [[#Evidence r83|r83]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r104|r104]] ^a-3f3e44f207b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · illustration · [[#Evidence r83|r83]] [[#Evidence r153|r153]] ^a-0495829d65ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-sarsa|Episodic semi-gradient n-step Sarsa]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · description · [[#Evidence r109|r109]] [[#Evidence r111|r111]] [[#Evidence r118|r118]] [[#Evidence r120|r120]] ^a-3924c08db74d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-sarsa|Episodic semi-gradient n-step Sarsa]] · reported · [[#Evidence r136|r136]] [[#Evidence r153|r153]] ^a-b3d280c844bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/continuing-rl-task|Continuing task]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · [[#Evidence r161|r161]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r183|r183]] ^a-064d959841bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · [[#Evidence r196|r196]] ^a-e213e1a9143b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] · definition · [[#Evidence r196|r196]] [[#Evidence r243|r243]] [[#Evidence r246|r246]] [[#Evidence r251|r251]] ^a-6cd49728e9e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-centered-error|Compute reward-centered TD error]] **has value** δ = r − R̄ + q̂(s′,a′,w) − q̂(s,a,w) · definition · [[#Evidence r243|r243]] [[#Evidence r246|r246]] [[#Evidence r251|r251]] ^a-987e9740b471
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-access-control-queue|Sutton and Barto access-control queuing example]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · illustration · [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r300|r300]] ^a-4546c9c0055c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-control|Sutton and Barto Chapter 10 on approximate control]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discounted-continuing-limitation|State distribution issue for discounting in continuing approximation]] · description · scope = Authors motivate average reward for continuing approximation; distinguish that from episodic discounting. · [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r367|r367]] ^a-29708a90e36e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-nstep-sarsa|Differential semi-gradient n-step Sarsa]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] · description · [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r378|r378]] [[#Evidence r380|r380]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] ^a-8514e87ffd63
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-act|Sample on-policy action and transition]] · description · [[#Evidence r251|r251]] ^a-3b18c90dca91
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-centered-error|Compute reward-centered TD error]] · description · [[#Evidence r243|r243]] [[#Evidence r251|r251]] ^a-8269f1e95b92
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-rate|Update average reward estimate]] · description · [[#Evidence r251|r251]] ^a-263d7459890b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-weights|Update differential action-value weights]] · description · [[#Evidence r246|r246]] [[#Evidence r251|r251]] ^a-d62d5f8bcc92
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-act|Sample on-policy action and transition]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-centered-error|Compute reward-centered TD error]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[#Evidence r251|r251]] ^a-945b1aea18b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-centered-error|Compute reward-centered TD error]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-rate|Update average reward estimate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[#Evidence r251|r251]] ^a-07097207181b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-rate|Update average reward estimate]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-weights|Update differential action-value weights]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · [[#Evidence r251|r251]] ^a-21df912c7c88
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-update-weights|Update differential action-value weights]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-diff-act|Sample on-policy action and transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · condition = Continue online in the ongoing task. · [[#Evidence r251|r251]] ^a-80602f9492b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-sarsa|Episodic semi-gradient n-step Sarsa]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] · observation · settings = Tile coding with eight tilings; n=8 learned faster and reached better asymptotic performance than n=1 in the reported comparison. · [[#Evidence r105|r105]] [[#Evidence r122|r122]] ^a-0095a4e5c1c9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-steady-state-distribution|Stationary state distribution]] · definition · condition = For long-run policies using the policy’s steady-state distribution. · [[#Evidence r184|r184]] [[#Evidence r185|r185]] ^a-308e5ba9fb6e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · description · scope = Use centered TD error including the change in assessed value, rather than centering the immediate reward alone, to update the running reward rate. · [[#Evidence r244|r244]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] ^a-4946bf9fdebe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discounted-continuing-limitation|State distribution issue for discounting in continuing approximation]] **has constraint** With function approximation, single-state discounted value improvement can fail to improve the policy overall. · description · scope = With function approximation local discounted improvement can fail to yield policy-level improvement. Averaging discounted values under each policy's own stationary distribution gives the same ordering as average reward. · [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r365|r365]] ^a-58ca9eaab2dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-linear-sarsa-bounded-region|Bounded region for linear ε-greedy Sarsa]] · reported · scope = Linear, ε-greedy formulation and the convergence discussion cited to Gordon. · [[#Evidence r390|r390]] ^a-9b9c7a47455a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-control|Sutton and Barto Chapter 10 on approximate control]] **has value** Extend approximate prediction from state value to action value. Choose actions using the current approximate action values and improve the estimate online. The chapter goes from episodic semi-gradient control to average-reward continuing control. · description · section = Chapter 10 introduction · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-abb674094957
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] **has value** wₜ₊₁=wₜ+α[Uₜ−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ); Uₜ=Rₜ₊₁+γq̂(Sₜ₊₁,Aₜ₊₁,wₜ) · definition · equations = 10.1–10.2 · terminal = Successor value is zero at termination. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-5d7efe35fc9f
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-sarsa|Episodic semi-gradient Sarsa]] **has value** At each step choose the current and successor actions according to an ε-greedy policy over q̂. Bootstrap from the selected successor pair except at termination, where reward itself is the target, and then carry that state and action forward. · description · listing = Episodic Semi-gradient Sarsa · [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r41|r41]] ^a-c502ee1a0ef4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **has value** The car must move away from the goal to build momentum. Actions are −1,0,+1, with reward −1 per step. Figure 10.1 plots −maxₐq̂ at step 428 and episodes 12,104,1000,9000 to show the learned cost-to-go surface. · illustration · example = 10.1 · figure = 10.1 · [[#Evidence r40|r40]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r81|r81]] ^a-db8564a2d727
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **has value** xₜ₊₁=clip(xₜ+ẋₜ₊₁,−1.2,.5); ẋₜ₊₁=clip(ẋₜ+.001Aₜ−.0025 cos(3xₜ),−.07,.07) · definition · dynamics = Left boundary resets velocity, right boundary terminates. Start position is uniform on [−.6,−.4] with zero velocity. · [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] ^a-39c7ae07707c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **has value** q̂(s,a,w)=wᵀx(s,a)=Σᵢwᵢxᵢ(s,a) · definition · equation = 10.3 · features = Eight offset tilings in position and velocity with action indexed separately. Q=0 and ε=0 give exploration through optimism. · [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] ^a-d2fea1a4dd1d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **has value** Steps per episode are averaged over 100 runs. Figure 10.2 compares α values .1/8, .2/8 and .5/8. The example records the tile index implementation and notes that the cost-to-go snapshot came from Sarsa(λ). · illustration · figure = 10.2 and example notes · [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] ^a-e1ce8fe80bb6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-sarsa|Episodic semi-gradient n-step Sarsa]] **has value** Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿγ^{i−1}Rₜ₊ᵢ+γⁿq̂(Sₜ₊ₙ,Aₜ₊ₙ,wₜ₊ₙ₋₁); wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁)]∇q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁) · definition · equations = 10.4–10.5 · listing = Episodic semi-gradient n-step Sarsa · boundary = Complete the delayed updates after termination using the actual truncated return. · [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] ^a-5a64a0d662fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **has value** Eight-step Sarsa at α=.3/8 learns faster early than one-step at α=.5/8, with 100 runs (Figure 10.3). Averaging the first 50 episodes, n=4 attains the best tested early performance. Standard errors range from roughly .5 at n=1 to 4 at n=16 (Figure 10.4). · illustration · figures = 10.3–10.4 · [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r159|r159]] ^a-97e51795dd80
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-control-exercises|Approximate control exercises]] **has value** Design episodic Monte Carlo control with approximate values, write semi-gradient Expected Sarsa pseudocode, and explain why the large-n curves have higher standard errors. · description · exercises = 10.1–10.3 · [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] ^a-59b3a5635e6e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] **has value** r(π)=limₕ→∞h⁻¹Σₜ₌₁ʰEπ[Rₜ]=limₜ→∞Eπ[Rₜ]=Σₛ μ_π(s)Σₐπ(a∣s)Σₛ′,ᵣ p(s′,r∣s,a)r · definition · equations = 10.6–10.7 · condition = The limiting reward and stationary forms use the ergodicity assumptions specified in the text. · [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r192|r192]] ^a-0c7c9ab24142
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-steady-state-distribution|Stationary state distribution]] **has value** μ_π(s′)=Σₛ μ_π(s)Σₐπ(a∣s)p(s′∣s,a) · definition · equation = 10.8 · [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] ^a-1a706a26f79c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] **has value** Gₜ=Σₖ₌₁^∞[Rₜ₊ₖ−r(π)] · definition · equation = 10.9 · meaning = Center by the policy’s long-run reward rate. · [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] ^a-72276eee26af
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] **has value** In the Bellman equations, replace r by r−r(π) for prediction, add the un-discounted expected successor value, and for optimality use the maximum achievable average reward and the greedy successor contribution. · description · scope = Differential Bellman prediction and optimality equations · [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] ^a-ada231af4c84
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] **has value** δₜ=Rₜ₊₁−R̄ₜ+q̂(Sₜ₊₁,Aₜ₊₁,wₜ)−q̂(Sₜ,Aₜ,wₜ); wₜ₊₁=wₜ+αδₜ∇q̂(Sₜ,Aₜ,wₜ); R̄ₜ₊₁=R̄ₜ+βδₜ · definition · equations = 10.10–10.12 · listing = Differential semi-gradient Sarsa · state value version = Replace action values by state values in the TD error. · [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r273|r273]] ^a-ede53347179a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-control-exercises|Approximate control exercises]] **has value** Write differential semi-gradient Q-learning and TD(0) pseudocode and compute average reward and differential values for repeating reward patterns. · description · exercises = 10.4–10.7 · equation = 10.13 · [[#Evidence r247|r247]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] ^a-a7eed010ad94
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-control-exercises|Approximate control exercises]] **has value** Explain why the average reward estimate uses the full TD error and illustrate its behavior in a three-state example. · description · exercise = 10.8 · [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] ^a-47b6231d30e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-access-control-queue|Sutton and Barto access-control queuing example]] **has value** Accept or reject the next customer for ten servers. Four uniform priorities pay 1,2,4,8 on acceptance. Each busy server frees with probability .06 per step. For α=.01, β=.01 and ε=.1 from zero, Figure 10.5 shows the learned thresholds after two million steps, with average reward about 2.31. Sparse data likely explain the dip near the fully free regime. · illustration · example = 10.2 · figure = 10.5 · [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] ^a-4cb5af7a3911
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discounted-continuing-limitation|State distribution issue for discounting in continuing approximation]] **has value** J(π)=Σₛ μ_π(s)vᵞ_π(s)=r(π)+γJ(π)=r(π)/(1−γ) · definition · result = Under stationary weighting the discounted objective orders policies the same way as average reward. · reason = Stationarity leaves the successor-state weighted value unchanged. Shared weights can undermine local policy improvement. · [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] ^a-651291c41446
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-nstep-sarsa|Differential semi-gradient n-step Sarsa]] **has value** Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿ(Rₜ₊ᵢ−R̄ₜ₊ₙ₋₁)+q̂(Sₜ₊ₙ,Aₜ₊ₙ,wₜ₊ₙ₋₁); δₜ=Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁) · definition · equations = 10.14–10.15 · listing = Differential semi-gradient n-step Sarsa · updates = Use the delayed error to update both the baseline and the value weights. · [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r384|r384]] ^a-81b668d015e2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-control-exercises|Approximate control exercises]] **has value** Modify the average reward step size with the unbiased constant-step-size trick to reduce initialization bias without preventing long-term adaptation. · description · exercise = 10.9 · [[#Evidence r383|r383]] ^a-702971803529
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-control|Sutton and Barto Chapter 10 on approximate control]] **has value** Approximate episodic control can use short or multi-step Sarsa targets. Average-reward differential methods extend those ideas to continuing tasks without a distinguished episode start. · description · section = 10.6 summary · [[#Evidence r387|r387]] [[#Evidence r388|r388]] ^a-d596ea5570e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-control-history|Approximate control historical notes]] **has value** The notes trace semi-gradient Sarsa and its n-step form to the authors’ earlier work, discuss average reward in DP and RL, relate differential Sarsa to Schwartz’s R-learning, and credit Singh, Jaakkola, and Jordan for an early observation about discounted continuing approximation. · reported · record = Chapter 10 bibliography · [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] ^a-0b5d67c679b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-control|Sutton and Barto Chapter 10 on approximate control]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-control-exercises|Approximate control exercises]] · description · [[#Evidence r154|r154]] [[#Evidence r383|r383]] ^a-9be8db2bf501
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · description · [[#Evidence r80|r80]] [[#Evidence r83|r83]] ^a-6f2dd430a3b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-access-control-queue|Sutton and Barto access-control queuing example]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-sarsa|Differential semi-gradient Sarsa]] · description · [[#Evidence r276|r276]] [[#Evidence r300|r300]] ^a-8e1246d61b42
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discounted-continuing-limitation|State distribution issue for discounting in continuing approximation]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · description · [[#Evidence r307|r307]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] ^a-dcb010e45ceb

## Coverage

- r01 · Raw 5–7 · PDF page 265 · book page 243 · b01 · [[#Evidence r01|evidence]] for [[#^a-e7451a1bf957|a-e7451a1bf957]]
- r02 · Raw 11–14 · PDF page 265 · book page 243 · b02 · navigation · Chapter or section heading.
- r03 · Raw 18–29 · PDF page 265 · book page 243 · b03 · [[#Evidence r03|evidence]] for [[#^a-e7451a1bf957|a-e7451a1bf957]] [[#^a-9cdb6938d930|a-9cdb6938d930]] [[#^a-abb674094957|a-abb674094957]]
- r04 · Raw 33–40 · PDF page 265 · book page 243 · b04 · [[#Evidence r04|evidence]] for [[#^a-e4b7487074c1|a-e4b7487074c1]] [[#^a-abb674094957|a-abb674094957]]
- r05 · Raw 44–47 · PDF page 265 · book page 243 · b05 · [[#Evidence r05|evidence]] for [[#^a-e4b7487074c1|a-e4b7487074c1]] [[#^a-abb674094957|a-abb674094957]]
- r06 · Raw 51–59 · PDF page 265 · book page 243 · b06 · [[#Evidence r06|evidence]] for [[#^a-e4b7487074c1|a-e4b7487074c1]] [[#^a-9cdb6938d930|a-9cdb6938d930]] [[#^a-abb674094957|a-abb674094957]]
- r07 · Raw 63–66 · PDF page 266 · book page 244 · b01 · navigation · Running heading or folio retained at its original page.
- r08 · Raw 70–72 · PDF page 266 · book page 244 · b02 · [[#Evidence r08|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r09 · Raw 76–78 · PDF page 266 · book page 244 · b03 · [[#Evidence r09|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r10 · Raw 82–85 · PDF page 266 · book page 244 · b04 · [[#Evidence r10|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r11 · Raw 89–91 · PDF page 266 · book page 244 · b05 · [[#Evidence r11|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r12 · Raw 95–97 · PDF page 266 · book page 244 · b06 · [[#Evidence r12|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r13 · Raw 101–103 · PDF page 266 · book page 244 · b07 · [[#Evidence r13|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r14 · Raw 107–109 · PDF page 266 · book page 244 · b08 · [[#Evidence r14|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r15 · Raw 113–115 · PDF page 266 · book page 244 · b09 · [[#Evidence r15|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r16 · Raw 119–121 · PDF page 266 · book page 244 · b10 · [[#Evidence r16|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r17 · Raw 125–128 · PDF page 266 · book page 244 · b11 · [[#Evidence r17|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r18 · Raw 132–134 · PDF page 266 · book page 244 · b12 · [[#Evidence r18|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r19 · Raw 138–140 · PDF page 266 · book page 244 · b13 · [[#Evidence r19|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r20 · Raw 144–146 · PDF page 266 · book page 244 · b14 · [[#Evidence r20|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r21 · Raw 150–153 · PDF page 266 · book page 244 · b15 · [[#Evidence r21|evidence]] for [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r22 · Raw 157–165 · PDF page 266 · book page 244 · b16 · [[#Evidence r22|evidence]] for [[#^a-e4b7487074c1|a-e4b7487074c1]] [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r23 · Raw 169–174 · PDF page 266 · book page 244 · b17 · [[#Evidence r23|evidence]] for [[#^a-e4b7487074c1|a-e4b7487074c1]] [[#^a-5d7efe35fc9f|a-5d7efe35fc9f]]
- r24 · Raw 178–180 · PDF page 266 · book page 244 · b18 · [[#Evidence r24|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r25 · Raw 184–188 · PDF page 266 · book page 244 · b19 · [[#Evidence r25|evidence]] for [[#^a-e4b7487074c1|a-e4b7487074c1]] [[#^a-9cdb6938d930|a-9cdb6938d930]] [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r26 · Raw 192–194 · PDF page 266 · book page 244 · b20 · [[#Evidence r26|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r27 · Raw 198–201 · PDF page 266 · book page 244 · b21 · [[#Evidence r27|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r28 · Raw 205–207 · PDF page 266 · book page 244 · b22 · [[#Evidence r28|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r29 · Raw 211–213 · PDF page 266 · book page 244 · b23 · [[#Evidence r29|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r30 · Raw 217–219 · PDF page 266 · book page 244 · b24 · [[#Evidence r30|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r31 · Raw 223–225 · PDF page 266 · book page 244 · b25 · [[#Evidence r31|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r32 · Raw 229–231 · PDF page 266 · book page 244 · b26 · [[#Evidence r32|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r33 · Raw 235–237 · PDF page 266 · book page 244 · b27 · [[#Evidence r33|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r34 · Raw 241–246 · PDF page 266 · book page 244 · b28 · [[#Evidence r34|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r35 · Raw 250–252 · PDF page 266 · book page 244 · b29 · [[#Evidence r35|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r36 · Raw 256–258 · PDF page 266 · book page 244 · b30 · [[#Evidence r36|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r37 · Raw 262–264 · PDF page 266 · book page 244 · b31 · [[#Evidence r37|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r38 · Raw 268–271 · PDF page 266 · book page 244 · b32 · [[#Evidence r38|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r39 · Raw 275–277 · PDF page 266 · book page 244 · b33 · [[#Evidence r39|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r40 · Raw 281–288 · PDF page 266 · book page 244 · b34 · [[#Evidence r40|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-db8564a2d727|a-db8564a2d727]]
- r41 · Raw 292–292 · PDF page 266 · book page 244 · visual evidence · [[#Evidence r41|evidence]] for [[#^a-c502ee1a0ef4|a-c502ee1a0ef4]]
- r42 · Raw 296–299 · PDF page 267 · book page 245 · b01 · navigation · Running heading or folio retained at its original page.
- r43 · Raw 303–305 · PDF page 267 · book page 245 · b02 · [[#Evidence r43|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r44 · Raw 309–312 · PDF page 267 · book page 245 · b03 · [[#Evidence r44|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r45 · Raw 316–318 · PDF page 267 · book page 245 · b04 · [[#Evidence r45|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r46 · Raw 322–324 · PDF page 267 · book page 245 · b05 · [[#Evidence r46|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r47 · Raw 328–330 · PDF page 267 · book page 245 · b06 · [[#Evidence r47|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r48 · Raw 334–336 · PDF page 267 · book page 245 · b07 · [[#Evidence r48|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r49 · Raw 340–342 · PDF page 267 · book page 245 · b08 · [[#Evidence r49|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r50 · Raw 346–348 · PDF page 267 · book page 245 · b09 · [[#Evidence r50|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r51 · Raw 352–354 · PDF page 267 · book page 245 · b10 · [[#Evidence r51|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r52 · Raw 358–360 · PDF page 267 · book page 245 · b11 · [[#Evidence r52|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r53 · Raw 364–369 · PDF page 267 · book page 245 · b12 · [[#Evidence r53|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r54 · Raw 373–377 · PDF page 267 · book page 245 · b13 · [[#Evidence r54|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r55 · Raw 381–385 · PDF page 267 · book page 245 · b14 · [[#Evidence r55|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r56 · Raw 389–391 · PDF page 267 · book page 245 · b15 · [[#Evidence r56|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r57 · Raw 395–397 · PDF page 267 · book page 245 · b16 · [[#Evidence r57|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r58 · Raw 401–403 · PDF page 267 · book page 245 · b17 · [[#Evidence r58|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r59 · Raw 407–409 · PDF page 267 · book page 245 · b18 · [[#Evidence r59|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r60 · Raw 413–415 · PDF page 267 · book page 245 · b19 · [[#Evidence r60|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r61 · Raw 419–421 · PDF page 267 · book page 245 · b20 · [[#Evidence r61|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r62 · Raw 425–427 · PDF page 267 · book page 245 · b21 · [[#Evidence r62|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r63 · Raw 431–433 · PDF page 267 · book page 245 · b22 · [[#Evidence r63|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r64 · Raw 437–439 · PDF page 267 · book page 245 · b23 · [[#Evidence r64|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r65 · Raw 443–445 · PDF page 267 · book page 245 · b24 · [[#Evidence r65|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r66 · Raw 449–451 · PDF page 267 · book page 245 · b25 · [[#Evidence r66|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r67 · Raw 455–457 · PDF page 267 · book page 245 · b26 · [[#Evidence r67|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r68 · Raw 461–465 · PDF page 267 · book page 245 · b27 · [[#Evidence r68|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-db8564a2d727|a-db8564a2d727]]
- r69 · Raw 469–475 · PDF page 267 · book page 245 · b28 · [[#Evidence r69|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-db8564a2d727|a-db8564a2d727]]
- r70 · Raw 479–485 · PDF page 267 · book page 245 · b29 · [[#Evidence r70|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-db8564a2d727|a-db8564a2d727]]
- r71 · Raw 489–491 · PDF page 267 · book page 245 · b30 · [[#Evidence r71|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r72 · Raw 495–497 · PDF page 267 · book page 245 · b31 · [[#Evidence r72|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r73 · Raw 501–503 · PDF page 267 · book page 245 · b32 · [[#Evidence r73|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r74 · Raw 507–509 · PDF page 267 · book page 245 · b33 · [[#Evidence r74|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r75 · Raw 513–515 · PDF page 267 · book page 245 · b34 · [[#Evidence r75|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r76 · Raw 519–521 · PDF page 267 · book page 245 · b35 · [[#Evidence r76|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r77 · Raw 525–527 · PDF page 267 · book page 245 · b36 · [[#Evidence r77|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r78 · Raw 531–533 · PDF page 267 · book page 245 · b37 · [[#Evidence r78|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r79 · Raw 537–539 · PDF page 267 · book page 245 · b38 · [[#Evidence r79|evidence]] for [[#^a-39c7ae07707c|a-39c7ae07707c]]
- r80 · Raw 543–550 · PDF page 267 · book page 245 · b39 · [[#Evidence r80|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-39c7ae07707c|a-39c7ae07707c]] [[#^a-6f2dd430a3b3|a-6f2dd430a3b3]]
- r81 · Raw 554–554 · PDF page 267 · book page 245 · visual evidence · [[#Evidence r81|evidence]] for [[#^a-db8564a2d727|a-db8564a2d727]]
- r82 · Raw 558–561 · PDF page 268 · book page 246 · b01 · navigation · Running heading or folio retained at its original page.
- r83 · Raw 565–569 · PDF page 268 · book page 246 · b02 · [[#Evidence r83|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-0495829d65ab|a-0495829d65ab]] [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]] [[#^a-6f2dd430a3b3|a-6f2dd430a3b3]]
- r84 · Raw 573–575 · PDF page 268 · book page 246 · b03 · [[#Evidence r84|evidence]] for [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]]
- r85 · Raw 579–582 · PDF page 268 · book page 246 · b04 · [[#Evidence r85|evidence]] for [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]]
- r86 · Raw 586–588 · PDF page 268 · book page 246 · b05 · [[#Evidence r86|evidence]] for [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]]
- r87 · Raw 592–595 · PDF page 268 · book page 246 · b06 · [[#Evidence r87|evidence]] for [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]]
- r88 · Raw 599–601 · PDF page 268 · book page 246 · b07 · [[#Evidence r88|evidence]] for [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]]
- r89 · Raw 605–609 · PDF page 268 · book page 246 · b08 · [[#Evidence r89|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]]
- r90 · Raw 613–622 · PDF page 268 · book page 246 · b09 · [[#Evidence r90|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-d2fea1a4dd1d|a-d2fea1a4dd1d]]
- r91 · Raw 626–629 · PDF page 268 · book page 246 · b10 · [[#Evidence r91|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r92 · Raw 633–635 · PDF page 268 · book page 246 · b11 · [[#Evidence r92|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r93 · Raw 639–641 · PDF page 268 · book page 246 · b12 · [[#Evidence r93|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r94 · Raw 645–647 · PDF page 268 · book page 246 · b13 · [[#Evidence r94|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r95 · Raw 651–654 · PDF page 268 · book page 246 · b14 · [[#Evidence r95|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r96 · Raw 658–660 · PDF page 268 · book page 246 · b15 · [[#Evidence r96|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r97 · Raw 664–666 · PDF page 268 · book page 246 · b16 · [[#Evidence r97|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r98 · Raw 670–673 · PDF page 268 · book page 246 · b17 · [[#Evidence r98|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r99 · Raw 677–679 · PDF page 268 · book page 246 · b18 · [[#Evidence r99|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r100 · Raw 683–685 · PDF page 268 · book page 246 · b19 · [[#Evidence r100|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r101 · Raw 689–691 · PDF page 268 · book page 246 · b20 · [[#Evidence r101|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r102 · Raw 695–697 · PDF page 268 · book page 246 · b21 · [[#Evidence r102|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r103 · Raw 701–703 · PDF page 268 · book page 246 · b22 · [[#Evidence r103|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r104 · Raw 707–710 · PDF page 268 · book page 246 · b23 · [[#Evidence r104|evidence]] for [[#^a-3f3e44f207b4|a-3f3e44f207b4]] [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r105 · Raw 714–718 · PDF page 268 · book page 246 · b24 · [[#Evidence r105|evidence]] for [[#^a-0095a4e5c1c9|a-0095a4e5c1c9]] [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r106 · Raw 722–725 · PDF page 268 · book page 246 · b25 · [[#Evidence r106|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r107 · Raw 729–729 · PDF page 268 · book page 246 · visual evidence · [[#Evidence r107|evidence]] for [[#^a-e1ce8fe80bb6|a-e1ce8fe80bb6]]
- r108 · Raw 733–736 · PDF page 269 · book page 247 · b01 · navigation · Running heading or folio retained at its original page.
- r109 · Raw 740–743 · PDF page 269 · book page 247 · b02 · [[#Evidence r109|evidence]] for [[#^a-3924c08db74d|a-3924c08db74d]]
- r110 · Raw 747–749 · PDF page 269 · book page 247 · b03 · [[#Evidence r110|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r111 · Raw 753–756 · PDF page 269 · book page 247 · b04 · [[#Evidence r111|evidence]] for [[#^a-3924c08db74d|a-3924c08db74d]] [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r112 · Raw 760–763 · PDF page 269 · book page 247 · b05 · [[#Evidence r112|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r113 · Raw 767–769 · PDF page 269 · book page 247 · b06 · [[#Evidence r113|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r114 · Raw 773–776 · PDF page 269 · book page 247 · b07 · [[#Evidence r114|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r115 · Raw 780–782 · PDF page 269 · book page 247 · b08 · [[#Evidence r115|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r116 · Raw 786–788 · PDF page 269 · book page 247 · b09 · [[#Evidence r116|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r117 · Raw 792–794 · PDF page 269 · book page 247 · b10 · [[#Evidence r117|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r118 · Raw 798–804 · PDF page 269 · book page 247 · b11 · [[#Evidence r118|evidence]] for [[#^a-3924c08db74d|a-3924c08db74d]] [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r119 · Raw 808–810 · PDF page 269 · book page 247 · b12 · [[#Evidence r119|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r120 · Raw 814–840 · PDF page 269 · book page 247 · b13 · [[#Evidence r120|evidence]] for [[#^a-3924c08db74d|a-3924c08db74d]] [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r121 · Raw 844–853 · PDF page 269 · book page 247 · b14 · [[#Evidence r121|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r122 · Raw 857–863 · PDF page 269 · book page 247 · b15 · [[#Evidence r122|evidence]] for [[#^a-0095a4e5c1c9|a-0095a4e5c1c9]] [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r123 · Raw 867–867 · PDF page 269 · book page 247 · visual evidence · [[#Evidence r123|evidence]] for [[#^a-5a64a0d662fb|a-5a64a0d662fb]]
- r124 · Raw 871–874 · PDF page 270 · book page 248 · b01 · navigation · Running heading or folio retained at its original page.
- r125 · Raw 878–880 · PDF page 270 · book page 248 · b02 · [[#Evidence r125|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r126 · Raw 884–886 · PDF page 270 · book page 248 · b03 · [[#Evidence r126|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r127 · Raw 890–893 · PDF page 270 · book page 248 · b04 · [[#Evidence r127|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r128 · Raw 897–899 · PDF page 270 · book page 248 · b05 · [[#Evidence r128|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r129 · Raw 903–906 · PDF page 270 · book page 248 · b06 · [[#Evidence r129|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r130 · Raw 910–912 · PDF page 270 · book page 248 · b07 · [[#Evidence r130|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r131 · Raw 916–918 · PDF page 270 · book page 248 · b08 · [[#Evidence r131|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r132 · Raw 922–924 · PDF page 270 · book page 248 · b09 · [[#Evidence r132|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r133 · Raw 928–930 · PDF page 270 · book page 248 · b10 · [[#Evidence r133|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r134 · Raw 934–936 · PDF page 270 · book page 248 · b11 · [[#Evidence r134|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r135 · Raw 940–942 · PDF page 270 · book page 248 · b12 · [[#Evidence r135|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r136 · Raw 946–949 · PDF page 270 · book page 248 · b13 · [[#Evidence r136|evidence]] for [[#^a-b3d280c844bc|a-b3d280c844bc]] [[#^a-97e51795dd80|a-97e51795dd80]]
- r137 · Raw 953–955 · PDF page 270 · book page 248 · b14 · [[#Evidence r137|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r138 · Raw 959–962 · PDF page 270 · book page 248 · b15 · [[#Evidence r138|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r139 · Raw 966–968 · PDF page 270 · book page 248 · b16 · [[#Evidence r139|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r140 · Raw 972–974 · PDF page 270 · book page 248 · b17 · [[#Evidence r140|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r141 · Raw 978–980 · PDF page 270 · book page 248 · b18 · [[#Evidence r141|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r142 · Raw 984–986 · PDF page 270 · book page 248 · b19 · [[#Evidence r142|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r143 · Raw 990–993 · PDF page 270 · book page 248 · b20 · [[#Evidence r143|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r144 · Raw 997–999 · PDF page 270 · book page 248 · b21 · [[#Evidence r144|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r145 · Raw 1003–1006 · PDF page 270 · book page 248 · b22 · [[#Evidence r145|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r146 · Raw 1010–1012 · PDF page 270 · book page 248 · b23 · [[#Evidence r146|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r147 · Raw 1016–1018 · PDF page 270 · book page 248 · b24 · [[#Evidence r147|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r148 · Raw 1022–1024 · PDF page 270 · book page 248 · b25 · [[#Evidence r148|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r149 · Raw 1028–1033 · PDF page 270 · book page 248 · b26 · [[#Evidence r149|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r150 · Raw 1037–1039 · PDF page 270 · book page 248 · b27 · [[#Evidence r150|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r151 · Raw 1043–1048 · PDF page 270 · book page 248 · b28 · [[#Evidence r151|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r152 · Raw 1052–1054 · PDF page 270 · book page 248 · b29 · [[#Evidence r152|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r153 · Raw 1058–1064 · PDF page 270 · book page 248 · b30 · [[#Evidence r153|evidence]] for [[#^a-0495829d65ab|a-0495829d65ab]] [[#^a-b3d280c844bc|a-b3d280c844bc]] [[#^a-97e51795dd80|a-97e51795dd80]]
- r154 · Raw 1068–1070 · PDF page 270 · book page 248 · b31 · [[#Evidence r154|evidence]] for [[#^a-59b3a5635e6e|a-59b3a5635e6e]] [[#^a-9be8db2bf501|a-9be8db2bf501]]
- r155 · Raw 1074–1078 · PDF page 270 · book page 248 · b32 · [[#Evidence r155|evidence]] for [[#^a-59b3a5635e6e|a-59b3a5635e6e]]
- r156 · Raw 1082–1084 · PDF page 270 · book page 248 · b33 · [[#Evidence r156|evidence]] for [[#^a-59b3a5635e6e|a-59b3a5635e6e]]
- r157 · Raw 1088–1090 · PDF page 270 · book page 248 · b34 · [[#Evidence r157|evidence]] for [[#^a-59b3a5635e6e|a-59b3a5635e6e]]
- r158 · Raw 1094–1097 · PDF page 270 · book page 248 · b35 · [[#Evidence r158|evidence]] for [[#^a-59b3a5635e6e|a-59b3a5635e6e]]
- r159 · Raw 1101–1101 · PDF page 270 · book page 248 · visual evidence · [[#Evidence r159|evidence]] for [[#^a-97e51795dd80|a-97e51795dd80]]
- r160 · Raw 1105–1108 · PDF page 271 · book page 249 · b01 · navigation · Running heading or folio retained at its original page.
- r161 · Raw 1112–1116 · PDF page 271 · book page 249 · b02 · [[#Evidence r161|evidence]] for [[#^a-064d959841bc|a-064d959841bc]]
- r162 · Raw 1120–1122 · PDF page 271 · book page 249 · b03 · [[#Evidence r162|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r163 · Raw 1126–1136 · PDF page 271 · book page 249 · b04 · [[#Evidence r163|evidence]] for [[#^a-064d959841bc|a-064d959841bc]] [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r164 · Raw 1140–1143 · PDF page 271 · book page 249 · b05 · [[#Evidence r164|evidence]] for [[#^a-064d959841bc|a-064d959841bc]] [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r165 · Raw 1147–1149 · PDF page 271 · book page 249 · b06 · [[#Evidence r165|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r166 · Raw 1153–1156 · PDF page 271 · book page 249 · b07 · [[#Evidence r166|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r167 · Raw 1160–1163 · PDF page 271 · book page 249 · b08 · [[#Evidence r167|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r168 · Raw 1167–1169 · PDF page 271 · book page 249 · b09 · [[#Evidence r168|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r169 · Raw 1173–1175 · PDF page 271 · book page 249 · b10 · [[#Evidence r169|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r170 · Raw 1179–1182 · PDF page 271 · book page 249 · b11 · [[#Evidence r170|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r171 · Raw 1186–1188 · PDF page 271 · book page 249 · b12 · [[#Evidence r171|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r172 · Raw 1192–1195 · PDF page 271 · book page 249 · b13 · [[#Evidence r172|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r173 · Raw 1199–1201 · PDF page 271 · book page 249 · b14 · [[#Evidence r173|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r174 · Raw 1205–1207 · PDF page 271 · book page 249 · b15 · [[#Evidence r174|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r175 · Raw 1211–1213 · PDF page 271 · book page 249 · b16 · [[#Evidence r175|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r176 · Raw 1217–1219 · PDF page 271 · book page 249 · b17 · [[#Evidence r176|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r177 · Raw 1223–1225 · PDF page 271 · book page 249 · b18 · [[#Evidence r177|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r178 · Raw 1229–1231 · PDF page 271 · book page 249 · b19 · [[#Evidence r178|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r179 · Raw 1235–1237 · PDF page 271 · book page 249 · b20 · [[#Evidence r179|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r180 · Raw 1241–1243 · PDF page 271 · book page 249 · b21 · [[#Evidence r180|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r181 · Raw 1247–1249 · PDF page 271 · book page 249 · b22 · [[#Evidence r181|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r182 · Raw 1253–1255 · PDF page 271 · book page 249 · b23 · [[#Evidence r182|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r183 · Raw 1259–1268 · PDF page 271 · book page 249 · b24 · [[#Evidence r183|evidence]] for [[#^a-064d959841bc|a-064d959841bc]] [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r184 · Raw 1272–1279 · PDF page 271 · book page 249 · b25 · [[#Evidence r184|evidence]] for [[#^a-308e5ba9fb6e|a-308e5ba9fb6e]] [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r185 · Raw 1283–1286 · PDF page 271 · book page 249 · b26 · [[#Evidence r185|evidence]] for [[#^a-308e5ba9fb6e|a-308e5ba9fb6e]] [[#^a-1a706a26f79c|a-1a706a26f79c]]
- r186 · Raw 1290–1292 · PDF page 271 · book page 249 · b27 · [[#Evidence r186|evidence]] for [[#^a-1a706a26f79c|a-1a706a26f79c]]
- r187 · Raw 1296–1299 · PDF page 271 · book page 249 · b28 · [[#Evidence r187|evidence]] for [[#^a-1a706a26f79c|a-1a706a26f79c]]
- r188 · Raw 1303–1305 · PDF page 271 · book page 249 · b29 · [[#Evidence r188|evidence]] for [[#^a-1a706a26f79c|a-1a706a26f79c]]
- r189 · Raw 1309–1311 · PDF page 271 · book page 249 · b30 · [[#Evidence r189|evidence]] for [[#^a-1a706a26f79c|a-1a706a26f79c]]
- r190 · Raw 1315–1317 · PDF page 271 · book page 249 · b31 · [[#Evidence r190|evidence]] for [[#^a-1a706a26f79c|a-1a706a26f79c]]
- r191 · Raw 1321–1323 · PDF page 271 · book page 249 · b32 · [[#Evidence r191|evidence]] for [[#^a-1a706a26f79c|a-1a706a26f79c]]
- r192 · Raw 1327–1327 · PDF page 271 · book page 249 · visual evidence · [[#Evidence r192|evidence]] for [[#^a-0c7c9ab24142|a-0c7c9ab24142]]
- r193 · Raw 1331–1334 · PDF page 272 · book page 250 · b01 · navigation · Running heading or folio retained at its original page.
- r194 · Raw 1338–1341 · PDF page 272 · book page 250 · b02 · [[#Evidence r194|evidence]] for [[#^a-72276eee26af|a-72276eee26af]]
- r195 · Raw 1345–1349 · PDF page 272 · book page 250 · b03 · [[#Evidence r195|evidence]] for [[#^a-72276eee26af|a-72276eee26af]]
- r196 · Raw 1353–1363 · PDF page 272 · book page 250 · b04 · [[#Evidence r196|evidence]] for [[#^a-e213e1a9143b|a-e213e1a9143b]] [[#^a-6cd49728e9e6|a-6cd49728e9e6]] [[#^a-72276eee26af|a-72276eee26af]]
- r197 · Raw 1367–1369 · PDF page 272 · book page 250 · b05 · [[#Evidence r197|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r198 · Raw 1373–1375 · PDF page 272 · book page 250 · b06 · [[#Evidence r198|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r199 · Raw 1379–1381 · PDF page 272 · book page 250 · b07 · [[#Evidence r199|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r200 · Raw 1385–1387 · PDF page 272 · book page 250 · b08 · [[#Evidence r200|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r201 · Raw 1391–1393 · PDF page 272 · book page 250 · b09 · [[#Evidence r201|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r202 · Raw 1397–1399 · PDF page 272 · book page 250 · b10 · [[#Evidence r202|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r203 · Raw 1403–1405 · PDF page 272 · book page 250 · b11 · [[#Evidence r203|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r204 · Raw 1409–1411 · PDF page 272 · book page 250 · b12 · [[#Evidence r204|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r205 · Raw 1415–1417 · PDF page 272 · book page 250 · b13 · [[#Evidence r205|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r206 · Raw 1421–1423 · PDF page 272 · book page 250 · b14 · [[#Evidence r206|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r207 · Raw 1427–1429 · PDF page 272 · book page 250 · b15 · [[#Evidence r207|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r208 · Raw 1433–1435 · PDF page 272 · book page 250 · b16 · [[#Evidence r208|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r209 · Raw 1439–1441 · PDF page 272 · book page 250 · b17 · [[#Evidence r209|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r210 · Raw 1445–1447 · PDF page 272 · book page 250 · b18 · [[#Evidence r210|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r211 · Raw 1451–1453 · PDF page 272 · book page 250 · b19 · [[#Evidence r211|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r212 · Raw 1457–1459 · PDF page 272 · book page 250 · b20 · [[#Evidence r212|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r213 · Raw 1463–1465 · PDF page 272 · book page 250 · b21 · [[#Evidence r213|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r214 · Raw 1469–1471 · PDF page 272 · book page 250 · b22 · [[#Evidence r214|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r215 · Raw 1475–1477 · PDF page 272 · book page 250 · b23 · [[#Evidence r215|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r216 · Raw 1481–1483 · PDF page 272 · book page 250 · b24 · [[#Evidence r216|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r217 · Raw 1487–1489 · PDF page 272 · book page 250 · b25 · [[#Evidence r217|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r218 · Raw 1493–1495 · PDF page 272 · book page 250 · b26 · [[#Evidence r218|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r219 · Raw 1499–1501 · PDF page 272 · book page 250 · b27 · [[#Evidence r219|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r220 · Raw 1505–1507 · PDF page 272 · book page 250 · b28 · [[#Evidence r220|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r221 · Raw 1511–1513 · PDF page 272 · book page 250 · b29 · [[#Evidence r221|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r222 · Raw 1517–1520 · PDF page 272 · book page 250 · b30 · [[#Evidence r222|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r223 · Raw 1524–1526 · PDF page 272 · book page 250 · b31 · [[#Evidence r223|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r224 · Raw 1530–1532 · PDF page 272 · book page 250 · b32 · [[#Evidence r224|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r225 · Raw 1536–1538 · PDF page 272 · book page 250 · b33 · [[#Evidence r225|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r226 · Raw 1542–1544 · PDF page 272 · book page 250 · b34 · [[#Evidence r226|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r227 · Raw 1548–1550 · PDF page 272 · book page 250 · b35 · [[#Evidence r227|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r228 · Raw 1554–1556 · PDF page 272 · book page 250 · b36 · [[#Evidence r228|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r229 · Raw 1560–1563 · PDF page 272 · book page 250 · b37 · [[#Evidence r229|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r230 · Raw 1567–1569 · PDF page 272 · book page 250 · b38 · [[#Evidence r230|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r231 · Raw 1573–1575 · PDF page 272 · book page 250 · b39 · [[#Evidence r231|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r232 · Raw 1579–1581 · PDF page 272 · book page 250 · b40 · [[#Evidence r232|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r233 · Raw 1585–1587 · PDF page 272 · book page 250 · b41 · [[#Evidence r233|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r234 · Raw 1591–1593 · PDF page 272 · book page 250 · b42 · [[#Evidence r234|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r235 · Raw 1597–1599 · PDF page 272 · book page 250 · b43 · [[#Evidence r235|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r236 · Raw 1603–1605 · PDF page 272 · book page 250 · b44 · [[#Evidence r236|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r237 · Raw 1609–1611 · PDF page 272 · book page 250 · b45 · [[#Evidence r237|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r238 · Raw 1615–1617 · PDF page 272 · book page 250 · b46 · [[#Evidence r238|evidence]] for [[#^a-ada231af4c84|a-ada231af4c84]]
- r239 · Raw 1621–1623 · PDF page 272 · book page 250 · b47 · [[#Evidence r239|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r240 · Raw 1627–1631 · PDF page 272 · book page 250 · b48 · [[#Evidence r240|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r241 · Raw 1635–1637 · PDF page 272 · book page 250 · b49 · [[#Evidence r241|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r242 · Raw 1641–1645 · PDF page 272 · book page 250 · b50 · [[#Evidence r242|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r243 · Raw 1649–1653 · PDF page 272 · book page 250 · b51 · [[#Evidence r243|evidence]] for [[#^a-6cd49728e9e6|a-6cd49728e9e6]] [[#^a-987e9740b471|a-987e9740b471]] [[#^a-8269f1e95b92|a-8269f1e95b92]] [[#^a-ede53347179a|a-ede53347179a]]
- r244 · Raw 1657–1660 · PDF page 272 · book page 250 · b52 · [[#Evidence r244|evidence]] for [[#^a-4946bf9fdebe|a-4946bf9fdebe]] [[#^a-ede53347179a|a-ede53347179a]]
- r245 · Raw 1664–1667 · PDF page 272 · book page 250 · b53 · [[#Evidence r245|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r246 · Raw 1671–1678 · PDF page 272 · book page 250 · b54 · [[#Evidence r246|evidence]] for [[#^a-6cd49728e9e6|a-6cd49728e9e6]] [[#^a-987e9740b471|a-987e9740b471]] [[#^a-d62d5f8bcc92|a-d62d5f8bcc92]] [[#^a-ede53347179a|a-ede53347179a]]
- r247 · Raw 1682–1688 · PDF page 272 · book page 250 · b55 · [[#Evidence r247|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r248 · Raw 1692–1692 · PDF page 272 · book page 250 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r249 · Raw 1696–1699 · PDF page 273 · book page 251 · b01 · navigation · Running heading or folio retained at its original page.
- r250 · Raw 1703–1705 · PDF page 273 · book page 251 · b02 · [[#Evidence r250|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r251 · Raw 1709–1714 · PDF page 273 · book page 251 · b03 · [[#Evidence r251|evidence]] for [[#^a-6cd49728e9e6|a-6cd49728e9e6]] [[#^a-987e9740b471|a-987e9740b471]] [[#^a-3b18c90dca91|a-3b18c90dca91]] [[#^a-8269f1e95b92|a-8269f1e95b92]] [[#^a-263d7459890b|a-263d7459890b]] [[#^a-d62d5f8bcc92|a-d62d5f8bcc92]] [[#^a-945b1aea18b9|a-945b1aea18b9]] [[#^a-07097207181b|a-07097207181b]] [[#^a-21df912c7c88|a-21df912c7c88]] [[#^a-80602f9492b3|a-80602f9492b3]] [[#^a-ede53347179a|a-ede53347179a]]
- r252 · Raw 1718–1721 · PDF page 273 · book page 251 · b04 · [[#Evidence r252|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r253 · Raw 1725–1727 · PDF page 273 · book page 251 · b05 · [[#Evidence r253|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r254 · Raw 1731–1734 · PDF page 273 · book page 251 · b06 · [[#Evidence r254|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r255 · Raw 1738–1742 · PDF page 273 · book page 251 · b07 · [[#Evidence r255|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r256 · Raw 1746–1748 · PDF page 273 · book page 251 · b08 · [[#Evidence r256|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r257 · Raw 1752–1754 · PDF page 273 · book page 251 · b09 · [[#Evidence r257|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r258 · Raw 1758–1768 · PDF page 273 · book page 251 · b10 · [[#Evidence r258|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r259 · Raw 1772–1775 · PDF page 273 · book page 251 · b11 · [[#Evidence r259|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r260 · Raw 1779–1781 · PDF page 273 · book page 251 · b12 · [[#Evidence r260|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r261 · Raw 1785–1788 · PDF page 273 · book page 251 · b13 · [[#Evidence r261|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r262 · Raw 1792–1794 · PDF page 273 · book page 251 · b14 · [[#Evidence r262|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r263 · Raw 1798–1800 · PDF page 273 · book page 251 · b15 · [[#Evidence r263|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r264 · Raw 1804–1806 · PDF page 273 · book page 251 · b16 · [[#Evidence r264|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r265 · Raw 1810–1812 · PDF page 273 · book page 251 · b17 · [[#Evidence r265|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r266 · Raw 1816–1819 · PDF page 273 · book page 251 · b18 · [[#Evidence r266|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r267 · Raw 1823–1826 · PDF page 273 · book page 251 · b19 · [[#Evidence r267|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r268 · Raw 1830–1832 · PDF page 273 · book page 251 · b20 · [[#Evidence r268|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r269 · Raw 1836–1841 · PDF page 273 · book page 251 · b21 · [[#Evidence r269|evidence]] for [[#^a-a7eed010ad94|a-a7eed010ad94]]
- r270 · Raw 1845–1847 · PDF page 273 · book page 251 · b22 · [[#Evidence r270|evidence]] for [[#^a-47b6231d30e5|a-47b6231d30e5]]
- r271 · Raw 1851–1855 · PDF page 273 · book page 251 · b23 · [[#Evidence r271|evidence]] for [[#^a-4946bf9fdebe|a-4946bf9fdebe]] [[#^a-47b6231d30e5|a-47b6231d30e5]]
- r272 · Raw 1859–1866 · PDF page 273 · book page 251 · b24 · [[#Evidence r272|evidence]] for [[#^a-4946bf9fdebe|a-4946bf9fdebe]] [[#^a-47b6231d30e5|a-47b6231d30e5]]
- r273 · Raw 1870–1870 · PDF page 273 · book page 251 · visual evidence · [[#Evidence r273|evidence]] for [[#^a-ede53347179a|a-ede53347179a]]
- r274 · Raw 1874–1877 · PDF page 274 · book page 252 · b01 · navigation · Running heading or folio retained at its original page.
- r275 · Raw 1881–1897 · PDF page 274 · book page 252 · b02 · [[#Evidence r275|evidence]] for [[#^a-4546c9c0055c|a-4546c9c0055c]] [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r276 · Raw 1901–1909 · PDF page 274 · book page 252 · b03 · [[#Evidence r276|evidence]] for [[#^a-4546c9c0055c|a-4546c9c0055c]] [[#^a-4cb5af7a3911|a-4cb5af7a3911]] [[#^a-8e1246d61b42|a-8e1246d61b42]]
- r277 · Raw 1913–1915 · PDF page 274 · book page 252 · b04 · [[#Evidence r277|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r278 · Raw 1919–1921 · PDF page 274 · book page 252 · b05 · [[#Evidence r278|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r279 · Raw 1925–1927 · PDF page 274 · book page 252 · b06 · [[#Evidence r279|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r280 · Raw 1931–1933 · PDF page 274 · book page 252 · b07 · [[#Evidence r280|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r281 · Raw 1937–1939 · PDF page 274 · book page 252 · b08 · [[#Evidence r281|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r282 · Raw 1943–1945 · PDF page 274 · book page 252 · b09 · [[#Evidence r282|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r283 · Raw 1949–1952 · PDF page 274 · book page 252 · b10 · [[#Evidence r283|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r284 · Raw 1956–1968 · PDF page 274 · book page 252 · b11 · [[#Evidence r284|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r285 · Raw 1972–1974 · PDF page 274 · book page 252 · b12 · [[#Evidence r285|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r286 · Raw 1978–1980 · PDF page 274 · book page 252 · b13 · [[#Evidence r286|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r287 · Raw 1984–1986 · PDF page 274 · book page 252 · b14 · [[#Evidence r287|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r288 · Raw 1990–1992 · PDF page 274 · book page 252 · b15 · [[#Evidence r288|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r289 · Raw 1996–1998 · PDF page 274 · book page 252 · b16 · [[#Evidence r289|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r290 · Raw 2002–2004 · PDF page 274 · book page 252 · b17 · [[#Evidence r290|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r291 · Raw 2008–2010 · PDF page 274 · book page 252 · b18 · [[#Evidence r291|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r292 · Raw 2014–2016 · PDF page 274 · book page 252 · b19 · [[#Evidence r292|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r293 · Raw 2020–2023 · PDF page 274 · book page 252 · b20 · [[#Evidence r293|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r294 · Raw 2027–2030 · PDF page 274 · book page 252 · b21 · [[#Evidence r294|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r295 · Raw 2034–2036 · PDF page 274 · book page 252 · b22 · [[#Evidence r295|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r296 · Raw 2040–2042 · PDF page 274 · book page 252 · b23 · [[#Evidence r296|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r297 · Raw 2046–2048 · PDF page 274 · book page 252 · b24 · [[#Evidence r297|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r298 · Raw 2052–2063 · PDF page 274 · book page 252 · b25 · [[#Evidence r298|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r299 · Raw 2067–2069 · PDF page 274 · book page 252 · b26 · [[#Evidence r299|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r300 · Raw 2073–2078 · PDF page 274 · book page 252 · b27 · [[#Evidence r300|evidence]] for [[#^a-4546c9c0055c|a-4546c9c0055c]] [[#^a-4cb5af7a3911|a-4cb5af7a3911]] [[#^a-8e1246d61b42|a-8e1246d61b42]]
- r301 · Raw 2082–2082 · PDF page 274 · book page 252 · visual evidence · [[#Evidence r301|evidence]] for [[#^a-4cb5af7a3911|a-4cb5af7a3911]]
- r302 · Raw 2086–2089 · PDF page 275 · book page 253 · b01 · navigation · Running heading or folio retained at its original page.
- r303 · Raw 2093–2096 · PDF page 275 · book page 253 · b02 · [[#Evidence r303|evidence]] for [[#^a-29708a90e36e|a-29708a90e36e]]
- r304 · Raw 2100–2104 · PDF page 275 · book page 253 · b03 · [[#Evidence r304|evidence]] for [[#^a-29708a90e36e|a-29708a90e36e]] [[#^a-651291c41446|a-651291c41446]]
- r305 · Raw 2108–2126 · PDF page 275 · book page 253 · b04 · [[#Evidence r305|evidence]] for [[#^a-29708a90e36e|a-29708a90e36e]] [[#^a-651291c41446|a-651291c41446]]
- r306 · Raw 2130–2139 · PDF page 275 · book page 253 · b05 · [[#Evidence r306|evidence]] for [[#^a-29708a90e36e|a-29708a90e36e]] [[#^a-651291c41446|a-651291c41446]]
- r307 · Raw 2143–2153 · PDF page 275 · book page 253 · b06 · [[#Evidence r307|evidence]] for [[#^a-58ca9eaab2dc|a-58ca9eaab2dc]] [[#^a-651291c41446|a-651291c41446]] [[#^a-dcb010e45ceb|a-dcb010e45ceb]]
- r308 · Raw 2157–2163 · PDF page 275 · book page 253 · b07 · [[#Evidence r308|evidence]] for [[#^a-58ca9eaab2dc|a-58ca9eaab2dc]] [[#^a-651291c41446|a-651291c41446]]
- r309 · Raw 2167–2167 · PDF page 275 · book page 253 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r310 · Raw 2171–2174 · PDF page 276 · book page 254 · b01 · navigation · Running heading or folio retained at its original page.
- r311 · Raw 2178–2180 · PDF page 276 · book page 254 · b02 · [[#Evidence r311|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r312 · Raw 2184–2187 · PDF page 276 · book page 254 · b03 · [[#Evidence r312|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r313 · Raw 2191–2193 · PDF page 276 · book page 254 · b04 · [[#Evidence r313|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r314 · Raw 2197–2199 · PDF page 276 · book page 254 · b05 · [[#Evidence r314|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r315 · Raw 2203–2206 · PDF page 276 · book page 254 · b06 · [[#Evidence r315|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r316 · Raw 2210–2212 · PDF page 276 · book page 254 · b07 · [[#Evidence r316|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r317 · Raw 2216–2218 · PDF page 276 · book page 254 · b08 · [[#Evidence r317|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r318 · Raw 2222–2224 · PDF page 276 · book page 254 · b09 · [[#Evidence r318|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r319 · Raw 2228–2230 · PDF page 276 · book page 254 · b10 · [[#Evidence r319|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r320 · Raw 2234–2236 · PDF page 276 · book page 254 · b11 · [[#Evidence r320|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r321 · Raw 2240–2243 · PDF page 276 · book page 254 · b12 · [[#Evidence r321|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r322 · Raw 2247–2249 · PDF page 276 · book page 254 · b13 · [[#Evidence r322|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r323 · Raw 2253–2255 · PDF page 276 · book page 254 · b14 · [[#Evidence r323|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r324 · Raw 2259–2261 · PDF page 276 · book page 254 · b15 · [[#Evidence r324|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r325 · Raw 2265–2267 · PDF page 276 · book page 254 · b16 · [[#Evidence r325|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r326 · Raw 2271–2273 · PDF page 276 · book page 254 · b17 · [[#Evidence r326|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r327 · Raw 2277–2279 · PDF page 276 · book page 254 · b18 · [[#Evidence r327|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r328 · Raw 2283–2285 · PDF page 276 · book page 254 · b19 · [[#Evidence r328|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r329 · Raw 2289–2291 · PDF page 276 · book page 254 · b20 · [[#Evidence r329|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r330 · Raw 2295–2297 · PDF page 276 · book page 254 · b21 · [[#Evidence r330|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r331 · Raw 2301–2303 · PDF page 276 · book page 254 · b22 · [[#Evidence r331|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r332 · Raw 2307–2309 · PDF page 276 · book page 254 · b23 · [[#Evidence r332|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r333 · Raw 2313–2315 · PDF page 276 · book page 254 · b24 · [[#Evidence r333|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r334 · Raw 2319–2322 · PDF page 276 · book page 254 · b25 · [[#Evidence r334|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r335 · Raw 2326–2328 · PDF page 276 · book page 254 · b26 · [[#Evidence r335|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r336 · Raw 2332–2334 · PDF page 276 · book page 254 · b27 · [[#Evidence r336|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r337 · Raw 2338–2340 · PDF page 276 · book page 254 · b28 · [[#Evidence r337|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r338 · Raw 2344–2346 · PDF page 276 · book page 254 · b29 · [[#Evidence r338|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r339 · Raw 2350–2352 · PDF page 276 · book page 254 · b30 · [[#Evidence r339|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r340 · Raw 2356–2358 · PDF page 276 · book page 254 · b31 · [[#Evidence r340|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r341 · Raw 2362–2364 · PDF page 276 · book page 254 · b32 · [[#Evidence r341|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r342 · Raw 2368–2370 · PDF page 276 · book page 254 · b33 · [[#Evidence r342|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r343 · Raw 2374–2376 · PDF page 276 · book page 254 · b34 · [[#Evidence r343|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r344 · Raw 2380–2382 · PDF page 276 · book page 254 · b35 · [[#Evidence r344|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r345 · Raw 2386–2388 · PDF page 276 · book page 254 · b36 · [[#Evidence r345|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r346 · Raw 2392–2394 · PDF page 276 · book page 254 · b37 · [[#Evidence r346|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r347 · Raw 2398–2400 · PDF page 276 · book page 254 · b38 · [[#Evidence r347|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r348 · Raw 2404–2406 · PDF page 276 · book page 254 · b39 · [[#Evidence r348|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r349 · Raw 2410–2413 · PDF page 276 · book page 254 · b40 · [[#Evidence r349|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r350 · Raw 2417–2419 · PDF page 276 · book page 254 · b41 · [[#Evidence r350|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r351 · Raw 2423–2425 · PDF page 276 · book page 254 · b42 · [[#Evidence r351|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r352 · Raw 2429–2431 · PDF page 276 · book page 254 · b43 · [[#Evidence r352|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r353 · Raw 2435–2437 · PDF page 276 · book page 254 · b44 · [[#Evidence r353|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r354 · Raw 2441–2443 · PDF page 276 · book page 254 · b45 · [[#Evidence r354|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r355 · Raw 2447–2449 · PDF page 276 · book page 254 · b46 · [[#Evidence r355|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r356 · Raw 2453–2455 · PDF page 276 · book page 254 · b47 · [[#Evidence r356|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r357 · Raw 2459–2461 · PDF page 276 · book page 254 · b48 · [[#Evidence r357|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r358 · Raw 2465–2468 · PDF page 276 · book page 254 · b49 · [[#Evidence r358|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r359 · Raw 2472–2474 · PDF page 276 · book page 254 · b50 · [[#Evidence r359|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r360 · Raw 2478–2480 · PDF page 276 · book page 254 · b51 · [[#Evidence r360|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r361 · Raw 2484–2486 · PDF page 276 · book page 254 · b52 · [[#Evidence r361|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r362 · Raw 2490–2492 · PDF page 276 · book page 254 · b53 · [[#Evidence r362|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r363 · Raw 2496–2498 · PDF page 276 · book page 254 · b54 · [[#Evidence r363|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r364 · Raw 2502–2506 · PDF page 276 · book page 254 · b55 · [[#Evidence r364|evidence]] for [[#^a-651291c41446|a-651291c41446]] [[#^a-dcb010e45ceb|a-dcb010e45ceb]]
- r365 · Raw 2510–2513 · PDF page 276 · book page 254 · b56 · [[#Evidence r365|evidence]] for [[#^a-58ca9eaab2dc|a-58ca9eaab2dc]] [[#^a-651291c41446|a-651291c41446]] [[#^a-dcb010e45ceb|a-dcb010e45ceb]]
- r366 · Raw 2517–2519 · PDF page 276 · book page 254 · b57 · [[#Evidence r366|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r367 · Raw 2523–2535 · PDF page 276 · book page 254 · b58 · [[#Evidence r367|evidence]] for [[#^a-29708a90e36e|a-29708a90e36e]] [[#^a-651291c41446|a-651291c41446]]
- r368 · Raw 2539–2539 · PDF page 276 · book page 254 · visual evidence · [[#Evidence r368|evidence]] for [[#^a-651291c41446|a-651291c41446]]
- r369 · Raw 2543–2546 · PDF page 277 · book page 255 · b01 · navigation · Running heading or folio retained at its original page.
- r370 · Raw 2550–2553 · PDF page 277 · book page 255 · b02 · [[#Evidence r370|evidence]] for [[#^a-8514e87ffd63|a-8514e87ffd63]]
- r371 · Raw 2557–2560 · PDF page 277 · book page 255 · b03 · [[#Evidence r371|evidence]] for [[#^a-8514e87ffd63|a-8514e87ffd63]] [[#^a-81b668d015e2|a-81b668d015e2]]
- r372 · Raw 2564–2566 · PDF page 277 · book page 255 · b04 · [[#Evidence r372|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r373 · Raw 2570–2573 · PDF page 277 · book page 255 · b05 · [[#Evidence r373|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r374 · Raw 2577–2580 · PDF page 277 · book page 255 · b06 · [[#Evidence r374|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r375 · Raw 2584–2587 · PDF page 277 · book page 255 · b07 · [[#Evidence r375|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r376 · Raw 2591–2594 · PDF page 277 · book page 255 · b08 · [[#Evidence r376|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r377 · Raw 2598–2600 · PDF page 277 · book page 255 · b09 · [[#Evidence r377|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r378 · Raw 2604–2610 · PDF page 277 · book page 255 · b10 · [[#Evidence r378|evidence]] for [[#^a-8514e87ffd63|a-8514e87ffd63]] [[#^a-81b668d015e2|a-81b668d015e2]]
- r379 · Raw 2614–2617 · PDF page 277 · book page 255 · b11 · [[#Evidence r379|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r380 · Raw 2621–2628 · PDF page 277 · book page 255 · b12 · [[#Evidence r380|evidence]] for [[#^a-8514e87ffd63|a-8514e87ffd63]] [[#^a-81b668d015e2|a-81b668d015e2]]
- r381 · Raw 2632–2634 · PDF page 277 · book page 255 · b13 · [[#Evidence r381|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r382 · Raw 2638–2642 · PDF page 277 · book page 255 · b14 · [[#Evidence r382|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r383 · Raw 2646–2660 · PDF page 277 · book page 255 · b15 · [[#Evidence r383|evidence]] for [[#^a-702971803529|a-702971803529]] [[#^a-9be8db2bf501|a-9be8db2bf501]]
- r384 · Raw 2664–2664 · PDF page 277 · book page 255 · visual evidence · [[#Evidence r384|evidence]] for [[#^a-81b668d015e2|a-81b668d015e2]]
- r385 · Raw 2668–2671 · PDF page 278 · book page 256 · b01 · navigation · Running heading or folio retained at its original page.
- r386 · Raw 2675–2678 · PDF page 278 · book page 256 · b02 · navigation · Chapter or section heading.
- r387 · Raw 2682–2691 · PDF page 278 · book page 256 · b03 · [[#Evidence r387|evidence]] for [[#^a-8514e87ffd63|a-8514e87ffd63]] [[#^a-d596ea5570e1|a-d596ea5570e1]]
- r388 · Raw 2695–2700 · PDF page 278 · book page 256 · b04 · [[#Evidence r388|evidence]] for [[#^a-8514e87ffd63|a-8514e87ffd63]] [[#^a-d596ea5570e1|a-d596ea5570e1]]
- r389 · Raw 2704–2706 · PDF page 278 · book page 256 · b05 · navigation · Chapter or section heading.
- r390 · Raw 2710–2720 · PDF page 278 · book page 256 · b06 · [[#Evidence r390|evidence]] for [[#^a-9b9c7a47455a|a-9b9c7a47455a]] [[#^a-0b5d67c679b6|a-0b5d67c679b6]]
- r391 · Raw 2724–2729 · PDF page 278 · book page 256 · b07 · [[#Evidence r391|evidence]] for [[#^a-0b5d67c679b6|a-0b5d67c679b6]]
- r392 · Raw 2733–2738 · PDF page 278 · book page 256 · b08 · [[#Evidence r392|evidence]] for [[#^a-0b5d67c679b6|a-0b5d67c679b6]]
- r393 · Raw 2742–2748 · PDF page 278 · book page 256 · b09 · [[#Evidence r393|evidence]] for [[#^a-0b5d67c679b6|a-0b5d67c679b6]]
- r394 · Raw 2752–2754 · PDF page 278 · book page 256 · b10 · [[#Evidence r394|evidence]] for [[#^a-0b5d67c679b6|a-0b5d67c679b6]]
- r395 · Raw 2758–2764 · PDF page 278 · book page 256 · b11 · [[#Evidence r395|evidence]] for [[#^a-0b5d67c679b6|a-0b5d67c679b6]]
- r396 · Raw 2768–2768 · PDF page 278 · book page 256 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- s01 · Structured 3–3 · On-policy Control with Approximation · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · On-policy Control with Approximation · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 265 · book page 243 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=265|PDF page 265]]

> ````text
> Chapter 10
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 265 · book page 243 · b03 · lines 18–29 · [[AI Engineer - Attachments/RLbook2020.pdf#page=265|PDF page 265]]

> ````text
> In this chapter we return to the control problem, now with parametric approximation of
> the action-value function ˆq(s, a, w) ⇡q⇤(s, a), where w 2 Rd is a ﬁnite-dimensional weight
> vector. We continue to restrict attention to the on-policy case, leaving o↵-policy methods
> to Chapter 11. The present chapter features the semi-gradient Sarsa algorithm, the
> natural extension of semi-gradient TD(0) (last chapter) to action values and to on-policy
> control. In the episodic case, the extension is straightforward, but in the continuing case
> we have to take a few steps backward and re-examine how we have used discounting to
> deﬁne an optimal policy. Surprisingly, once we have genuine function approximation we
> have to give up discounting and switch to a new “average-reward” formulation of the
> control problem, with new “di↵erential” value functions.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 265 · book page 243 · b04 · lines 33–40 · [[AI Engineer - Attachments/RLbook2020.pdf#page=265|PDF page 265]]

> ````text
> Starting ﬁrst in the episodic case, we extend the function approximation ideas presented
> in the last chapter from state values to action values. Then we extend them to control
> following the general pattern of on-policy GPI, using "-greedy for action selection. We
> show results for n-step linear Sarsa on the Mountain Car problem. Then we turn to the
> continuing case and repeat the development of these ideas for the average-reward case
> with di↵erential values.
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 265 · book page 243 · b05 · lines 44–47 · [[AI Engineer - Attachments/RLbook2020.pdf#page=265|PDF page 265]]

> ````text
> 10.1
> Episodic Semi-gradient Control
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 265 · book page 243 · b06 · lines 51–59 · [[AI Engineer - Attachments/RLbook2020.pdf#page=265|PDF page 265]]

> ````text
> The extension of the semi-gradient prediction methods of Chapter 9 to action values is
> straightforward. In this case it is the approximate action-value function, ˆq ⇡q⇡, that is
> represented as a parameterized functional form with weight vector w. Whereas before we
> considered random training examples of the form St 7! Ut, now we consider examples
> of the form St, At 7! Ut. The update target Ut can be any approximation of q⇡(St, At),
> including the usual backed-up values such as the full Monte Carlo return (Gt) or any
> of the n-step Sarsa returns (7.4). The general gradient-descent update for action-value
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b02 · lines 70–72 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> prediction is
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b03 · lines 76–78 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b04 · lines 82–85 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> rˆq(St, At, wt).
> (10.1)
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b05 · lines 89–91 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> Ut −ˆq(St, At, wt)
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b06 · lines 95–97 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> h
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b07 · lines 101–103 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> i
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b08 · lines 107–109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> For example, the update for the one-step Sarsa method is
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b09 · lines 113–115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b10 · lines 119–121 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> Rt+1 + γˆq(St+1, At+1, wt) −ˆq(St, At, wt)
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b11 · lines 125–128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> rˆq(St, At, wt).
> (10.2)
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b12 · lines 132–134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> h
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b13 · lines 138–140 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> i
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b14 · lines 144–146 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> We call this method episodic semi-gradient one-step Sarsa. For a constant policy, this
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b15 · lines 150–153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> method converges in the same way that TD(0) does, with the same kind of error bound
> (9.14).
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b16 · lines 157–165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> To form control methods, we need to couple such action-value prediction methods with
> techniques for policy improvement and action selection. Suitable techniques applicable to
> continuous actions, or to actions from large discrete sets, are a topic of ongoing research
> with as yet no clear resolution. On the other hand, if the action set is discrete and not too
> large, then we can use the techniques already developed in previous chapters. That is, for
> each possible action a available in the next state St+1, we can compute ˆq(St+1, a, wt) and
> then ﬁnd the greedy action A⇤
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b17 · lines 169–174 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> t+1 = argmaxa ˆq(St+1, a, wt). Policy improvement is then
> done (in the on-policy case treated in this chapter) by changing the estimation policy to a
> soft approximation of the greedy policy such as the "-greedy policy. Actions are selected
> according to this same policy. Pseudocode for the complete algorithm is given in the box.
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b18 · lines 178–180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> Episodic Semi-gradient Sarsa for Estimating ˆq ⇡q⇤
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b19 · lines 184–188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> Input: a di↵erentiable action-value function parameterization ˆq : S ⇥A ⇥Rd ! R
> Algorithm parameters: step size ↵> 0, small " > 0
> Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b20 · lines 192–194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> Loop for each episode:
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b21 · lines 198–201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> S, A initial state and action of episode (e.g., "-greedy)
> Loop for each step of episode:
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b22 · lines 205–207 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> Take action A, observe R, S0
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b23 · lines 211–213 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> If S0 is terminal:
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b24 · lines 217–219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> w w + ↵
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b25 · lines 223–225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> R −ˆq(S, A, w)
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b26 · lines 229–231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> ⇥
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b27 · lines 235–237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> ⇤
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b28 · lines 241–246 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> rˆq(S, A, w)
> Go to next episode
> Choose A0 as a function of ˆq(S0, ·, w) (e.g., "-greedy)
> w w + ↵
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b29 · lines 250–252 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> R + γˆq(S0, A0, w) −ˆq(S, A, w)
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b30 · lines 256–258 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> ⇥
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b31 · lines 262–264 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> ⇤
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b32 · lines 268–271 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> rˆq(S, A, w)
> S S0
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b33 · lines 275–277 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> A A0
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · b34 · lines 281–288 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> ````text
> Example 10.1: Mountain Car Task
> Consider the task of driving an underpowered
> car up a steep mountain road, as suggested by the diagram in the upper left of Figure 10.1.
> The diﬃculty is that gravity is stronger than the car’s engine, and even at full throttle
> the car cannot accelerate up the steep slope. The only solution is to ﬁrst move away from
> the goal and up the opposite slope on the left. Then, by applying full throttle the car
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 266 · book page 244 · visual evidence · lines 292–292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=266|PDF page 266]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=266|View original page]]

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b02 · lines 303–305 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Goal
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b03 · lines 309–312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> MOUNTAIN   CAR
> Goal
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b04 · lines 316–318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Step 428
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b05 · lines 322–324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Episode 12
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b06 · lines 328–330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 4
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b07 · lines 334–336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 27
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b08 · lines 340–342 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 0
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b09 · lines 346–348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 0
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b10 · lines 352–354 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Velocity
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b11 · lines 358–360 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Position
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b12 · lines 364–369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> !.07
> .07
> Velocity
> Velocity
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b13 · lines 373–377 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> !1.2
> Position
> 0.6
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b14 · lines 381–385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Episode 104
> Episode 1000
> Episode 9000
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b15 · lines 389–391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 46
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b16 · lines 395–397 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 104
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b17 · lines 401–403 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 120
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b18 · lines 407–409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 0
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b19 · lines 413–415 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 0
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b20 · lines 419–421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> 0
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b21 · lines 425–427 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Velocity
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b22 · lines 431–433 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Velocity
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b23 · lines 437–439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Velocity
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b24 · lines 443–445 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Position
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b25 · lines 449–451 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Position
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b26 · lines 455–457 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Position
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b27 · lines 461–465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> Figure 10.1:
> The Mountain Car task (upper left panel) and the cost-to-go function
> (−maxa ˆq(s, a, w)) learned during one run.
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b28 · lines 469–475 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> can build up enough inertia to carry it up the steep slope even though it is slowing down
> the whole way. This is a simple example of a continuous control task where things have
> to get worse in a sense (farther from the goal) before they can get better. Many control
> methodologies have great diﬃculties with tasks of this kind unless explicitly aided by a
> human designer.
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b29 · lines 479–485 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> The reward in this problem is −1 on all time steps until the car moves past its goal
> position at the top of the mountain, which ends the episode. There are three possible
> actions: full throttle forward (+1), full throttle reverse (−1), and zero throttle (0). The
> car moves according to a simpliﬁed physics. Its position, xt, and velocity, ˙xt, are updated
> by
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b30 · lines 489–491 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> xt+1 .= bound
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b31 · lines 495–497 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> xt + ˙xt+1
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b32 · lines 501–503 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> ⇥
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b33 · lines 507–509 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> ⇤
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b34 · lines 513–515 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> ,
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b35 · lines 519–521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> ˙xt+1 .= bound
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b36 · lines 525–527 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> ˙xt + 0.001At −0.0025 cos(3xt)
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b37 · lines 531–533 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> ⇥
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b38 · lines 537–539 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> ⇤
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · b39 · lines 543–550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> ````text
> where the bound operation enforces −1.2 xt+1 0.5 and −0.07 ˙xt+1 0.07. In
> addition, when xt+1 reached the left bound, ˙xt+1 was reset to zero. When it reached
> the right bound, the goal was reached and the episode was terminated. Each episode
> started from a random position xt 2 [−0.6, −0.4) and zero velocity. To convert the two
> continuous state variables to binary features, we used grid-tilings as in Figure 9.9. We
> used 8 tilings, with each tile covering 1/8th of the bounded distance in each dimension,
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 267 · book page 245 · visual evidence · lines 554–554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=267|PDF page 267]]

> Page inventory records 1 embedded image placements and 27 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=267|View original page]]

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b02 · lines 565–569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> and asymmetrical o↵sets as described in Section 9.5.4.1 The feature vectors x(s, a) created
> by tile coding were then combined linearly with the parameter vector to approximate the
> action-value function:
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b03 · lines 573–575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> ˆq(s, a, w) .= w>x(s, a) =
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b04 · lines 579–582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> wi · xi(s, a),
> (10.3)
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b05 · lines 586–588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> i=1
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b06 · lines 592–595 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> d
> X
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b07 · lines 599–601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> for each pair of state, s, and action, a.
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b08 · lines 605–609 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> Figure 10.1 shows what typically happens while learning to solve this task with this
> form of function approximation.2 Shown is the negative of the value function (the cost-
> to-go function) learned on a single run. The initial action values were all zero, which was
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b09 · lines 613–622 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> optimistic (all true values are negative in this task), causing extensive exploration to occur
> even though the exploration parameter, ", was 0. This can be seen in the middle-top panel
> of the ﬁgure, labeled “Step 428”. At this time not even one episode had been completed,
> but the car has oscillated back and forth in the valley, following circular trajectories in
> state space. All the states visited frequently are valued worse than unexplored states,
> because the actual rewards have been worse than what was (unrealistically) expected.
> This continually drives the agent away from wherever it has been, to explore new states,
> until a solution is found.
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b10 · lines 626–629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> Figure 10.2 shows several learning curves for semi-gradient Sarsa on this problem, with
> various step sizes.
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b11 · lines 633–635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 1000
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b12 · lines 639–641 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 400
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b13 · lines 645–647 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> ↵=0.1/8
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b14 · lines 651–654 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> Mountain Car
> Steps per episode
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b15 · lines 658–660 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> ↵=0.2/8
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b16 · lines 664–666 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 200
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b17 · lines 670–673 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> log scale
> averaged over 100 runs
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b18 · lines 677–679 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> ↵=0.5/8
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b19 · lines 683–685 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 100
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b20 · lines 689–691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 500
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b21 · lines 695–697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 0
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b22 · lines 701–703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> Episode
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b23 · lines 707–710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> Figure 10.2: Mountain Car learning curves for the semi-gradient Sarsa method with tile-coding
> function approximation and "-greedy action selection.
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b24 · lines 714–718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 1In particular, we used the tile-coding software, available at http://incompleteideas.net/tiles/
> tiles3.html, with iht=IHT(4096) and tiles(iht,8,[8*x/(0.5+1.2),8*xdot/(0.07+0.07)],[A]) to get
> the indices of the ones in the feature vector for state (x, xdot) and action A.
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · b25 · lines 722–725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> ````text
> 2This data is actually from the “semi-gradient Sarsa(λ)” algorithm that we will not meet until
> Chapter 12, but semi-gradient Sarsa would behave similarly.
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 268 · book page 246 · visual evidence · lines 729–729 · [[AI Engineer - Attachments/RLbook2020.pdf#page=268|PDF page 268]]

> Page inventory records 1 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=268|View original page]]

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b02 · lines 740–743 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> 10.2
> Semi-gradient n-step Sarsa
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b03 · lines 747–749 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> We can obtain an n-step version of episodic semi-gradient Sarsa by using an n-step return
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b04 · lines 753–756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> as the update target in the semi-gradient Sarsa update equation (10.1). The n-step return
> immediately generalizes from its tabular form (7.4) to a function approximation form:
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b05 · lines 760–763 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> Gt:t+n .= Rt+1+γRt+2+· · ·+γn−1Rt+n+γnˆq(St+n, At+n, wt+n−1),
> t+n < T, (10.4)
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b06 · lines 767–769 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> with Gt:t+n .= Gt if t + n ≥T, as usual. The n-step update equation is
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b07 · lines 773–776 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> wt+n .= wt+n−1 + ↵[Gt:t+n −ˆq(St, At, wt+n−1)] rˆq(St, At, wt+n−1),
> 0 t < T.
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b08 · lines 780–782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> (10.5)
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b09 · lines 786–788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> Complete pseudocode is given in the box below.
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b10 · lines 792–794 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> Episodic semi-gradient n-step Sarsa for estimating ˆq ⇡q⇤or q⇡
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b11 · lines 798–804 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> Input: a di↵erentiable action-value function parameterization ˆq : S ⇥A ⇥Rd ! R
> Input: a policy ⇡(if estimating q⇡)
> Algorithm parameters: step size ↵> 0, small " > 0, a positive integer n
> Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
> All store and access operations (St, At, and Rt) can take their index mod n + 1
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b12 · lines 808–810 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> Loop for each episode:
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b13 · lines 814–840 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> Initialize and store S0 6= terminal
> Select and store an action A0 ⇠⇡(·|S0) or "-greedy wrt ˆq(S0, ·, w)
> T 1
> Loop for t = 0, 1, 2, . . . :
> |
> If t < T, then:
> |
> Take action At
> |
> Observe and store the next reward as Rt+1 and the next state as St+1
> |
> If St+1 is terminal, then:
> |
> T t + 1
> |
> else:
> |
> Select and store At+1 ⇠⇡(·|St+1) or "-greedy wrt ˆq(St+1, ·, w)
> |
> ⌧ t −n + 1
> (⌧is the time whose estimate is being updated)
> |
> If ⌧≥0:
> |
> G Pmin(⌧+n,T )
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b14 · lines 844–853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> i=⌧+1
> γi−⌧−1Ri
> |
> If ⌧+ n < T, then G G + γnˆq(S⌧+n, A⌧+n, w)
> (G⌧:⌧+n)
> |
> w w + ↵[G −ˆq(S⌧, A⌧, w)] rˆq(S⌧, A⌧, w)
> Until ⌧= T −1
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · b15 · lines 857–863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> ````text
> As we have seen before, performance is best if an intermediate level of bootstrapping
> is used, corresponding to an n larger than 1. Figure 10.3 shows how this algorithm tends
> to learn faster and obtain a better asymptotic performance at n=8 than at n=1 on the
> Mountain Car task. Figure 10.4 shows the results of a more detailed study of the e↵ect
> of the parameters ↵and n on the rate of learning on this task.
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 269 · book page 247 · visual evidence · lines 867–867 · [[AI Engineer - Attachments/RLbook2020.pdf#page=269|PDF page 269]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=269|View original page]]

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b02 · lines 878–880 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 1000
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b03 · lines 884–886 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 400
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b04 · lines 890–893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Mountain Car
> Steps per episode
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b05 · lines 897–899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 200
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b06 · lines 903–906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> log scale
> averaged over 100 runs
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b07 · lines 910–912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=1
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b08 · lines 916–918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=8
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b09 · lines 922–924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 100
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b10 · lines 928–930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 500
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b11 · lines 934–936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 0
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b12 · lines 940–942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Episode
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b13 · lines 946–949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Figure 10.3: Performance of one-step vs 8-step semi-gradient Sarsa on the Mountain Car task.
> Good step sizes were used: ↵= 0.5/8 for n = 1 and ↵= 0.3/8 for n = 8.
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b14 · lines 953–955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 300
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b15 · lines 959–962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=16
> n=1
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b16 · lines 966–968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=8
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b17 · lines 972–974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 280
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b18 · lines 978–980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=4
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b19 · lines 984–986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 260
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b20 · lines 990–993 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Mountain Car
> Steps per episode
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b21 · lines 997–999 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=2
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b22 · lines 1003–1006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> averaged over
> ﬁrst 50 episodes
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b23 · lines 1010–1012 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=16
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b24 · lines 1016–1018 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 240
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b25 · lines 1022–1024 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> and 100 runs
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b26 · lines 1028–1033 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> n=1
> n=2
> n=4
> n=8
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b27 · lines 1037–1039 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 220
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b28 · lines 1043–1048 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> 0
> 0.5
> 1
> 1.5
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b29 · lines 1052–1054 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> ↵×  number of tilings (8)
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b30 · lines 1058–1064 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Figure 10.4: E↵ect of the ↵and n on early performance of n-step semi-gradient Sarsa and
> tile-coding function approximation on the Mountain Car task. As usual, an intermediate level of
> bootstrapping (n = 4) performed best. These results are for selected ↵values, on a log scale,
> and then connected by straight lines. The standard errors ranged from 0.5 (less than the line
> width) for n = 1 to about 4 for n = 16, so the main e↵ects are all statistically signiﬁcant.
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b31 · lines 1068–1070 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Exercise 10.1 We have not explicitly considered or given pseudocode for any Monte Carlo
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b32 · lines 1074–1078 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> methods in this chapter. What would they be like? Why is it reasonable not to give
> pseudocode for them? How would they perform on the Mountain Car task?
> ⇤
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b33 · lines 1082–1084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Exercise 10.2 Give pseudocode for semi-gradient one-step Expected Sarsa for control. ⇤
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b34 · lines 1088–1090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> Exercise 10.3 Why do the results shown in Figure 10.4 have higher standard errors at
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · b35 · lines 1094–1097 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> ````text
> large n than at small n?
> ⇤
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 270 · book page 248 · visual evidence · lines 1101–1101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=270|PDF page 270]]

> Page inventory records 2 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=270|View original page]]

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b02 · lines 1112–1116 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> 10.3
> Average Reward: A New Problem Setting for
> Continuing Tasks
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b03 · lines 1120–1122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> We now introduce a third classical setting—alongside the episodic and discounted settings—
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b04 · lines 1126–1136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> for formulating the goal in Markov decision problems (MDPs). Like the discounted
> setting, the average reward setting applies to continuing problems, problems for which the
> interaction between agent and environment goes on and on forever without termination
> or start states. Unlike that setting, however, there is no discounting—the agent cares just
> as much about delayed rewards as it does about immediate reward. The average-reward
> setting is one of the major settings commonly considered in the classical theory of dynamic
> programming and less-commonly in reinforcement learning. As we discuss in the next
> section, the discounted setting is problematic with function approximation, and thus the
> average-reward setting is needed to replace it.
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b05 · lines 1140–1143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> In the average-reward setting, the quality of a policy ⇡is deﬁned as the average rate of
> reward, or simply average reward, while following that policy, which we denote as r(⇡):
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b06 · lines 1147–1149 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> r(⇡) .= lim
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b07 · lines 1153–1156 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> 1
> h
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b08 · lines 1160–1163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> E[Rt | S0, A0:t−1 ⇠⇡]
> (10.6)
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b09 · lines 1167–1169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> h!1
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b10 · lines 1173–1175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> t=1
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b11 · lines 1179–1182 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> h
> X
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b12 · lines 1186–1188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> = lim
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b13 · lines 1192–1195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> t!1 E[Rt | S0, A0:t−1 ⇠⇡] ,
> (10.7)
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b14 · lines 1199–1201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> =
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b15 · lines 1205–1207 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> µ⇡(s)
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b16 · lines 1211–1213 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> ⇡(a|s)
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b17 · lines 1217–1219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> p(s0, r|s, a)r,
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b18 · lines 1223–1225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> s
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b19 · lines 1229–1231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> a
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b20 · lines 1235–1237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> s0,r
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b21 · lines 1241–1243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> X
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b22 · lines 1247–1249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> X
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b23 · lines 1253–1255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> X
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b24 · lines 1259–1268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> where the expectations are conditioned on the initial state, S0, and on the subsequent
> actions, A0, A1, . . . , At−1, being taken according to ⇡. The second and third equations
> hold if the steady-state distribution, µ⇡(s) .= limt!1 Pr{St =s |A0:t−1 ⇠⇡}, exists and
> is independent of S0, in other words, if the MDP is ergodic. In an ergodic MDP, the
> starting state and any early decision made by the agent can have only a temporary e↵ect;
> in the long run the expectation of being in a state depends only on the policy and the
> MDP transition probabilities. Ergodicity is suﬃcient but not necessary to guarantee the
> existence of the limit in (10.6).
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b25 · lines 1272–1279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> There are subtle distinctions that can be drawn between di↵erent kinds of optimality
> in the undiscounted continuing case. Nevertheless, for most practical purposes it may
> be adequate simply to order policies according to their average reward per time step,
> in other words, according to their r(⇡). This quantity is essentially the average reward
> under ⇡, as suggested by (10.7), or the reward rate. In particular, we consider all policies
> that attain the maximal value of r(⇡) to be optimal.
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b26 · lines 1283–1286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> Note that the steady state distribution µ⇡is the special distribution under which, if
> you select actions according to ⇡, you remain in the same distribution. That is, for which
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b27 · lines 1290–1292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> µ⇡(s)
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b28 · lines 1296–1299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> ⇡(a|s)p(s0|s, a) = µ⇡(s0).
> (10.8)
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b29 · lines 1303–1305 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> s
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b30 · lines 1309–1311 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> a
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b31 · lines 1315–1317 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> X
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · b32 · lines 1321–1323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> ````text
> X
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 271 · book page 249 · visual evidence · lines 1327–1327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=271|PDF page 271]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=271|View original page]]

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b02 · lines 1338–1341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> In the average-reward setting, returns are deﬁned in terms of di↵erences between
> rewards and the average reward:
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b03 · lines 1345–1349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> Gt
> .= Rt+1 −r(⇡) + Rt+2 −r(⇡) + Rt+3 −r(⇡) + · · · .
> (10.9)
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b04 · lines 1353–1363 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> This is known as the di↵erential return, and the corresponding value functions are
> known as di↵erential value functions. Di↵erential value functions are deﬁned in terms
> of the new return just as conventional value functions were deﬁned in terms of the
> discounted return; thus we will use the same notation, v⇡(s)
> .= E⇡[Gt|St = s] and
> q⇡(s, a) .= E⇡[Gt|St = s, At = a] (similarly for v⇤and q⇤), for di↵erential value functions.
> Di↵erential value functions also have Bellman equations, just slightly di↵erent from those
> we have seen earlier. We simply remove all γs and replace all rewards by the di↵erence
> between the reward and the true average reward:
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b05 · lines 1367–1369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> ,
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b06 · lines 1373–1375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> v⇡(s) =
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b07 · lines 1379–1381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> ⇡(a|s)
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b08 · lines 1385–1387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b09 · lines 1391–1393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r −r(⇡) + v⇡(s0)
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b10 · lines 1397–1399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> a
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b11 · lines 1403–1405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r,s0
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b12 · lines 1409–1411 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> h
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b13 · lines 1415–1417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> i
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b14 · lines 1421–1423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> X
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b15 · lines 1427–1429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> X
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b16 · lines 1433–1435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> ,
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b17 · lines 1439–1441 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> q⇡(s, a) =
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b18 · lines 1445–1447 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b19 · lines 1451–1453 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r −r(⇡) +
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b20 · lines 1457–1459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> ⇡(a0|s0)q⇡(s0, a0)
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b21 · lines 1463–1465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r,s0
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b22 · lines 1469–1471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> a0
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b23 · lines 1475–1477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> h
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b24 · lines 1481–1483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> i
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b25 · lines 1487–1489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> X
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b26 · lines 1493–1495 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> X
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b27 · lines 1499–1501 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> , and
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b28 · lines 1505–1507 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> a
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b29 · lines 1511–1513 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> v⇤(s) = max
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b30 · lines 1517–1520 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> ⇡
> r(⇡) + v⇤(s0)
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b31 · lines 1524–1526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b32 · lines 1530–1532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r −max
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b33 · lines 1536–1538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r,s0
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b34 · lines 1542–1544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> h
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b35 · lines 1548–1550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> i
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b36 · lines 1554–1556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> X
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b37 · lines 1560–1563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> ⇡
> r(⇡) + max
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b38 · lines 1567–1569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> q⇤(s, a) =
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b39 · lines 1573–1575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> a0 q⇤(s0, a0)
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b40 · lines 1579–1581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b41 · lines 1585–1587 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r −max
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b42 · lines 1591–1593 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> r,s0
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b43 · lines 1597–1599 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> h
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b44 · lines 1603–1605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> i
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b45 · lines 1609–1611 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> X
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b46 · lines 1615–1617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> (cf. (3.14), Exercise 3.17, (3.19), and (3.20)).
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b47 · lines 1621–1623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> There is also a di↵erential form of the two TD errors:
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b48 · lines 1627–1631 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> δt
> .= Rt+1−¯Rt + ˆv(St+1,wt) −ˆv(St,wt),
> (10.10)
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b49 · lines 1635–1637 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> and
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b50 · lines 1641–1645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> δt
> .= Rt+1−¯Rt + ˆq(St+1, At+1, wt) −ˆq(St, At, wt),
> (10.11)
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b51 · lines 1649–1653 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> where ¯Rt is an estimate at time t of the average reward r(⇡). With these alternate
> deﬁnitions, most of our algorithms and many theoretical results carry through to the
> average-reward setting without change.
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b52 · lines 1657–1660 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> For example, an average reward version of semi-gradient Sarsa could be deﬁned just as
> in (10.2) except with the di↵erential version of the TD error. That is, by
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b53 · lines 1664–1667 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> wt+1 .= wt + ↵δtrˆq(St, At, wt),
> (10.12)
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b54 · lines 1671–1678 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> with δt given by (10.11). Pseudocode for a complete algorithm is given in the box on the
> next page. One limitation of this algorithm is that it does not converge to the di↵erential
> values but to the di↵erential values plus an arbitrary o↵set. Notice that the Bellman
> equations and TD errors given above are una↵ected if all the values are shifted by the
> same amount. Thus, the o↵set may not matter in practice. How this algorithm could be
> changed to eliminate the o↵set is an interesting question for future research.
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 272 · book page 250 · b55 · lines 1682–1688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=272|PDF page 272]]

> ````text
> Exercise 10.4 Give pseudocode for a di↵erential version of semi-gradient Q-learning. ⇤
> Exercise 10.5
> What equations are needed (beyond 10.10) to specify the di↵erential
> version of TD(0)?
> ⇤
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b02 · lines 1703–1705 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Di↵erential semi-gradient Sarsa for estimating ˆq ⇡q⇤
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b03 · lines 1709–1714 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Input: a di↵erentiable action-value function parameterization ˆq : S ⇥A ⇥Rd ! R
> Algorithm parameters: step sizes ↵, β > 0, small " > 0
> Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
> Initialize average reward estimate ¯R 2 R arbitrarily (e.g., ¯R = 0)
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b04 · lines 1718–1721 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Initialize state S, and action A
> Loop for each step:
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b05 · lines 1725–1727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Take action A, observe R, S0
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b06 · lines 1731–1734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Choose A0 as a function of ˆq(S0, ·, w) (e.g., "-greedy)
> δ R −¯R + ˆq(S0, A0, w) −ˆq(S, A, w)
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b07 · lines 1738–1742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> ¯R ¯R + βδ
> w w + ↵δrˆq(S, A, w)
> S S0
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b08 · lines 1746–1748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> A A0
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b09 · lines 1752–1754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Exercise 10.6 Suppose there is an MDP that under any policy produces the deterministic
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b10 · lines 1758–1768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> sequence of rewards +1, 0, +1, 0, +1, 0, . . . going on forever. Technically, this violates
> ergodicity; there is no stationary limiting distribution µ⇡and the limit (10.7) does not
> exist. Nevertheless, the average reward (10.6) is well deﬁned. What is it? Now consider
> two states in this MDP. From A, the reward sequence is exactly as described above,
> starting with a +1, whereas, from B, the reward sequence starts with a 0 and then
> continues with +1, 0, +1, 0, . . .. We would like to compute the di↵erential values of A and
> B. Unfortunately, the di↵erential return (10.9) is not well deﬁned when starting from
> these states as the implicit limit does not exist. To repair this, one could alternatively
> deﬁne the di↵erential value of a state as
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b11 · lines 1772–1775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> .
> (10.13)
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b12 · lines 1779–1781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> E⇡[Rt+1|S0 =s] −r(⇡)
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b13 · lines 1785–1788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> v⇡(s) .= lim
> γ!1 lim
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b14 · lines 1792–1794 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> h!1
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b15 · lines 1798–1800 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> t=0
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b16 · lines 1804–1806 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> γt⇣
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b17 · lines 1810–1812 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> ⌘
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b18 · lines 1816–1819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> h
> X
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b19 · lines 1823–1826 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Under this deﬁnition, what are the di↵erential values of states A and B?
> ⇤
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b20 · lines 1830–1832 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Exercise 10.7 Consider a Markov reward process consisting of a ring of three states A, B,
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b21 · lines 1836–1841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> and C, with state transitions going deterministically around the ring. A reward of +1 is
> received upon arrival in A and otherwise the reward is 0. What are the di↵erential values
> of the three states, using (10.13)?
> ⇤
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b22 · lines 1845–1847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> Exercise 10.8 The pseudocode in the box on page 251 updates ¯Rt using δt as an error
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b23 · lines 1851–1855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> rather than simply Rt+1 −¯Rt. Both errors work, but using δt is better. To see why,
> consider the ring MRP of three states from Exercise 10.7. The estimate of the average
> reward should tend towards its true value of 1
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · b24 · lines 1859–1866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> ````text
> 3. Suppose it was already there and was
> held stuck there. What would the sequence of Rt+1 −¯Rt errors be? What would the
> sequence of δt errors be (using Equation 10.10)? Which error sequence would produce
> a more stable estimate of the average reward if the estimate were allowed to change in
> response to the errors? Why?
> ⇤
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 273 · book page 251 · visual evidence · lines 1870–1870 · [[AI Engineer - Attachments/RLbook2020.pdf#page=273|PDF page 273]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=273|View original page]]

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b02 · lines 1881–1897 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> Example 10.2: An Access-Control Queuing Task
> This is a decision task involving
> access control to a set of 10 servers. Customers of four di↵erent priorities arrive at a
> single queue. If given access to a server, the customers pay a reward of 1, 2, 4, or 8 to
> the server, depending on their priority, with higher priority customers paying more. In
> each time step, the customer at the head of the queue is either accepted (assigned to one
> of the servers) or rejected (removed from the queue, with a reward of zero). In either
> case, on the next time step the next customer in the queue is considered. The queue
> never empties, and the priorities of the customers in the queue are uniformly randomly
> distributed. Of course a customer cannot be served if there is no free server; the customer
> is always rejected in this case. Each busy server becomes free with probability p = 0.06
> on each time step. Although we have just described them for deﬁniteness, let us assume
> the statistics of arrivals and departures are unknown. The task is to decide on each step
> whether to accept or reject the next customer, on the basis of his priority and the number
> of free servers, so as to maximize long-term reward without discounting.
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b03 · lines 1901–1909 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> In this example we consider a tabular solution to this problem. Although there is no
> generalization between states, we can still consider it in the general function approximation
> setting as this setting generalizes the tabular setting. Thus we have a di↵erential action-
> value estimate for each pair of state (number of free servers and priority of the customer
> at the head of the queue) and action (accept or reject). Figure 10.5 shows the solution
> found by di↵erential semi-gradient Sarsa with parameters ↵= 0.01, β = 0.01, and " = 0.1.
> The initial action values and ¯R were zero.
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b04 · lines 1913–1915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 1
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b05 · lines 1919–1921 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> REJECT
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b06 · lines 1925–1927 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 2
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b07 · lines 1931–1933 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> Priority
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b08 · lines 1937–1939 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> POLICY
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b09 · lines 1943–1945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 4
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b10 · lines 1949–1952 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 8
> ACCEPT
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b11 · lines 1956–1968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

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
> Number of free servers
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b12 · lines 1972–1974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> priority 8
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b13 · lines 1978–1980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 10
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b14 · lines 1984–1986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> priority 4
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b15 · lines 1990–1992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 5
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b16 · lines 1996–1998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> priority 2
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b17 · lines 2002–2004 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> Diﬀerential
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b18 · lines 2008–2010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 0
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b19 · lines 2014–2016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> priority 1
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b20 · lines 2020–2023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> VALUE
> FUNCTION
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b21 · lines 2027–2030 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> value of 
> best action
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b22 · lines 2034–2036 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> -5
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b23 · lines 2040–2042 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> -10
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b24 · lines 2046–2048 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> 0
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b25 · lines 2052–2063 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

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
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b26 · lines 2067–2069 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> Number of free servers
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · b27 · lines 2073–2078 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> ````text
> Figure 10.5: The policy and value function found by di↵erential semi-gradient one-step Sarsa
> on the access-control queuing task after 2 million steps. The drop on the right of the graph
> is probably due to insuﬃcient data; many of these states were never experienced. The value
> learned for ¯R was about 2.31. (Note that priority 1 here is the lowest priority.)
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 274 · book page 252 · visual evidence · lines 2082–2082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=274|PDF page 274]]

> Page inventory records 1 embedded image placements and 27 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=274|View original page]]

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 275 · book page 253 · b02 · lines 2093–2096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=275|PDF page 275]]

> ````text
> 10.4
> Deprecating the Discounted Setting
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 275 · book page 253 · b03 · lines 2100–2104 · [[AI Engineer - Attachments/RLbook2020.pdf#page=275|PDF page 275]]

> ````text
> The continuing, discounted problem formulation has been very useful in the tabular case,
> in which the returns from each state can be separately identiﬁed and averaged. But in the
> approximate case it is questionable whether one should ever use this problem formulation.
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 275 · book page 253 · b04 · lines 2108–2126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=275|PDF page 275]]

> ````text
> To see why, consider an inﬁnite sequence of returns with no beginning or end, and no
> clearly identiﬁed states. The states might be represented only by feature vectors, which
> may do little to distinguish the states from each other. As a special case, all of the feature
> vectors may be the same. Thus one really has only the reward sequence (and the actions),
> and performance has to be assessed purely from these. How could it be done? One way
> is by averaging the rewards over a long interval—this is the idea of the average-reward
> setting. How could discounting be used? Well, for each time step we could measure
> the discounted return. Some returns would be small and some big, so again we would
> have to average them over a suﬃciently large time interval. In the continuing setting
> there are no starts and ends, and no special time steps, so there is nothing else that
> could be done. However, if you do this, it turns out that the average of the discounted
> returns is proportional to the average reward. In fact, for policy ⇡, the average of the
> discounted returns is always r(⇡)/(1 −γ), that is, it is essentially the average reward,
> r(⇡). In particular, the ordering of all policies in the average discounted return setting
> would be exactly the same as in the average-reward setting. The discount rate γ thus has
> no e↵ect on the problem formulation. It could in fact be zero and the ranking would be
> unchanged.
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 275 · book page 253 · b05 · lines 2130–2139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=275|PDF page 275]]

> ````text
> This surprising fact is proven in the box on the next page, but the basic idea can
> be seen via a symmetry argument. Each time step is exactly the same as every other.
> With discounting, every reward will appear exactly once in each position in some return.
> The tth reward will appear undiscounted in the t −1st return, discounted once in the
> t −2nd return, and discounted 999 times in the t −1000th return. The weight on the
> tth reward is thus 1 + γ + γ2 + γ3 + · · · = 1/(1 −γ). Because all states are the same,
> they are all weighted by this, and thus the average of the returns will be this times the
> average reward, or r(⇡)/(1 −γ).
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 275 · book page 253 · b06 · lines 2143–2153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=275|PDF page 275]]

> ````text
> This example and the more general argument in the box show that if we optimized
> discounted value over the on-policy distribution, then the e↵ect would be identical to
> optimizing undiscounted average reward; the actual value of γ would have no e↵ect. This
> strongly suggests that discounting has no role to play in the deﬁnition of the control
> problem with function approximation. One can nevertheless go ahead and use discounting
> in solution methods. The discounting parameter γ changes from a problem parameter
> to a solution method parameter! Unfortunately, discounting algorithms with function
> approximation do not optimize discounted value over the on-policy distribution, and thus
> are not guaranteed to optimize average reward.
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 275 · book page 253 · b07 · lines 2157–2163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=275|PDF page 275]]

> ````text
> The root cause of the diﬃculties with the discounted control setting is that with
> function approximation we have lost the policy improvement theorem (Section 4.2). It is
> no longer true that if we change the policy to improve the discounted value of one state
> then we are guaranteed to have improved the overall policy in any useful sense. That
> guarantee was key to the theory of our reinforcement learning control methods. With
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b02 · lines 2178–2180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> The Futility of Discounting in Continuing Problems
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b03 · lines 2184–2187 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> Perhaps discounting can be saved by choosing an objective that sums discounted
> values over the distribution with which states occur under the policy:
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b04 · lines 2191–2193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> J(⇡) =
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b05 · lines 2197–2199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> µ⇡(s)vγ
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b06 · lines 2203–2206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(s)
> (where vγ
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b07 · lines 2210–2212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡is the discounted value function)
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b08 · lines 2216–2218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b09 · lines 2222–2224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b10 · lines 2228–2230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> =
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b11 · lines 2234–2236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> µ⇡(s)
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b12 · lines 2240–2243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(s0)]
> (Bellman Eq.)
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b13 · lines 2247–2249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(a|s)
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b14 · lines 2253–2255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> p(s0, r|s, a) [r + γvγ
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b15 · lines 2259–2261 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b16 · lines 2265–2267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> a
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b17 · lines 2271–2273 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> r
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b18 · lines 2277–2279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s0
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b19 · lines 2283–2285 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b20 · lines 2289–2291 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b21 · lines 2295–2297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b22 · lines 2301–2303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b23 · lines 2307–2309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> = r(⇡) +
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b24 · lines 2313–2315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> µ⇡(s)
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b25 · lines 2319–2322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(s0)
> (from (10.7))
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b26 · lines 2326–2328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(a|s)
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b27 · lines 2332–2334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> p(s0, r|s, a)γvγ
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b28 · lines 2338–2340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b29 · lines 2344–2346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> a
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b30 · lines 2350–2352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> r
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b31 · lines 2356–2358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s0
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b32 · lines 2362–2364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b33 · lines 2368–2370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b34 · lines 2374–2376 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b35 · lines 2380–2382 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b36 · lines 2386–2388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> = r(⇡) + γ
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b37 · lines 2392–2394 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> vγ
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b38 · lines 2398–2400 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> µ⇡(s)
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b39 · lines 2404–2406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(s0)
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b40 · lines 2410–2413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(a|s)p(s0|s, a)
> (from (3.4))
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b41 · lines 2417–2419 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b42 · lines 2423–2425 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> a
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b43 · lines 2429–2431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s0
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b44 · lines 2435–2437 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b45 · lines 2441–2443 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b46 · lines 2447–2449 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b47 · lines 2453–2455 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> = r(⇡) + γ
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b48 · lines 2459–2461 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> vγ
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b49 · lines 2465–2468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> ⇡(s0)µ⇡(s0)
> (from (10.8))
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b50 · lines 2472–2474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> s0
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b51 · lines 2478–2480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> X
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b52 · lines 2484–2486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> = r(⇡) + γJ(⇡)
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b53 · lines 2490–2492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> = r(⇡) + γr(⇡) + γ2J(⇡)
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b54 · lines 2496–2498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> = r(⇡) + γr(⇡) + γ2r(⇡) + γ3r(⇡) + · · ·
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b55 · lines 2502–2506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> =
> 1
> 1 −γ r(⇡).
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b56 · lines 2510–2513 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> The proposed discounted objective orders policies identically to the undiscounted
> (average reward) objective. The discount rate γ does not inﬂuence the ordering!
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b57 · lines 2517–2519 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> function approximation we have lost it!
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · b58 · lines 2523–2535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> ````text
> In fact, the lack of a policy improvement theorem is also a theoretical lacuna for the
> total-episodic and average-reward settings. Once we introduce function approximation
> we can no longer guarantee improvement for any setting. In Chapter 13 we introduce an
> alternative class of reinforcement learning algorithms based on parameterized policies,
> and there we have a theoretical guarantee called the “policy-gradient theorem” which
> plays a similar role as the policy improvement theorem. But for methods that learn
> action values we seem to be currently without a local improvement guarantee (possibly
> the approach taken by Perkins and Precup (2003) may provide a part of the answer). We
> do know that "-greediﬁcation may sometimes result in an inferior policy, as policies may
> chatter among good policies rather than converge (Gordon, 1996a). This is an area with
> multiple open theoretical questions.
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 276 · book page 254 · visual evidence · lines 2539–2539 · [[AI Engineer - Attachments/RLbook2020.pdf#page=276|PDF page 276]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=276|View original page]]

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b02 · lines 2550–2553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> 10.5
> Di↵erential Semi-gradient n-step Sarsa
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b03 · lines 2557–2560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> In order to generalize to n-step bootstrapping, we need an n-step version of the TD error.
> We begin by generalizing the n-step return (7.4) to its di↵erential form, with function
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b04 · lines 2564–2566 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> approximation:
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b05 · lines 2570–2573 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> Gt:t+n .= Rt+1−¯Rt+n−1 + · · · + Rt+n−¯Rt+n−1 + ˆq(St+n, At+n, wt+n−1),
> (10.14)
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b06 · lines 2577–2580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> where ¯R is an estimate of r(⇡), n ≥1, and t + n < T. If t + n ≥T, then we deﬁne
> Gt:t+n .= Gt as usual. The n-step TD error is then
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b07 · lines 2584–2587 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> δt .= Gt:t+n −ˆq(St, At, w),
> (10.15)
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b08 · lines 2591–2594 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> after which we can apply our usual semi-gradient Sarsa update (10.12). Pseudocode for
> the complete algorithm is given in the box.
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b09 · lines 2598–2600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> Di↵erential semi-gradient n-step Sarsa for estimating ˆq ⇡q⇡or q⇤
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b10 · lines 2604–2610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> Input: a di↵erentiable function ˆq : S ⇥A ⇥Rd ! R, a policy ⇡
> Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
> Initialize average-reward estimate ¯R 2 R arbitrarily (e.g., ¯R = 0)
> Algorithm parameters: step sizes ↵, β > 0, small " > 0, a positive integer n
> All store and access operations (St, At, and Rt) can take their index mod n + 1
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b11 · lines 2614–2617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> Initialize and store S0 and A0
> Loop for each step, t = 0, 1, 2, . . . :
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b12 · lines 2621–2628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> Take action At
> Observe and store the next reward as Rt+1 and the next state as St+1
> Select and store an action At+1 ⇠⇡(·|St+1), or "-greedy wrt ˆq(St+1, ·, w)
> ⌧ t −n + 1
> (⌧is the time whose estimate is being updated)
> If ⌧≥0:
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b13 · lines 2632–2634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> δ P⌧+n
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b14 · lines 2638–2642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> i=⌧+1(Ri −¯R) + ˆq(S⌧+n, A⌧+n, w) −ˆq(S⌧, A⌧, w)
> ¯R ¯R + βδ
> w w + ↵δrˆq(S⌧, A⌧, w)
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · b15 · lines 2646–2660 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> ````text
> Exercise 10.9
> In the di↵erential semi-gradient n-step Sarsa algorithm, the step-size
> parameter on the average reward, β, needs to be quite small so that ¯R becomes a good
> long-term estimate of the average reward. Unfortunately, ¯R will then be biased by its
> initial value for many steps, which may make learning ineﬃcient. Alternatively, one could
> use a sample average of the observed rewards for ¯R. That would initially adapt rapidly
> but in the long run would also adapt slowly. As the policy slowly changed, ¯R would also
> change; the potential for such long-term nonstationarity makes sample-average methods
> ill-suited. In fact, the step-size parameter on the average reward is a perfect place to use
> the unbiased constant-step-size trick from Exercise 2.7. Describe the speciﬁc changes
> needed to the boxed algorithm for di↵erential semi-gradient n-step Sarsa to use this
> trick.
> ⇤
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 277 · book page 255 · visual evidence · lines 2664–2664 · [[AI Engineer - Attachments/RLbook2020.pdf#page=277|PDF page 277]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=277|View original page]]

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b03 · lines 2682–2691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> In this chapter we have extended the ideas of parameterized function approximation and
> semi-gradient descent, introduced in the previous chapter, to control. The extension is
> immediate for the episodic case, but for the continuing case we have to introduce a whole
> new problem formulation based on maximizing the average reward setting per time step.
> Surprisingly, the discounted formulation cannot be carried over to control in the presence
> of approximations. In the approximate case most policies cannot be represented by a
> value function. The arbitrary policies that remain need to be ranked, and the scalar
> average reward r(⇡) provides an e↵ective way to do this.
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b04 · lines 2695–2700 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> The average reward formulation involves new di↵erential versions of value functions,
> Bellman equations, and TD errors, but all of these parallel the old ones, and the
> conceptual changes are small. There is also a new parallel set of di↵erential algorithms
> for the average-reward case.
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b06 · lines 2710–2720 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> 10.1
> Semi-gradient Sarsa with function approximation was ﬁrst explored by Rummery
> and Niranjan (1994). Linear semi-gradient Sarsa with "-greedy action selection
> does not converge in the usual sense, but does enter a bounded region near
> the best solution (Gordon, 1996a, 2001). Precup and Perkins (2003) showed
> convergence in a di↵erentiable action selection setting. See also Perkins and
> Pendrith (2002) and Melo, Meyn, and Ribeiro (2008). The mountain–car example
> is based on a similar task studied by Moore (1990), but the exact form used here
> is from Sutton (1996).
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b07 · lines 2724–2729 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> 10.2
> Episodic n-step semi-gradient Sarsa is based on the forward Sarsa(λ) algorithm
> of van Seijen (2016). The empirical results shown here are new to the second
> edition of this text.
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b08 · lines 2733–2738 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> 10.3
> The average-reward formulation has been described for dynamic programming
> (e.g., Puterman, 1994) and from the point of view of reinforcement learning
> (Mahadevan, 1996; Tadepalli and Ok, 1994; Bertsekas and Tsitsiklis, 1996;
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b09 · lines 2742–2748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> Tsitsiklis and Van Roy, 1999). The algorithm described here is the on-policy
> analog of the “R-learning” algorithm introduced by Schwartz (1993). The name
> R-learning was probably meant to be the alphabetic successor to Q-learning,
> but we prefer to think of it as a reference to the learning of di↵erential or
> relative values. The access-control queuing example was suggested by the work
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b10 · lines 2752–2754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> of Carlstr¨om and Nordstr¨om (1997).
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH10 On-policy Control with Approximation|Source note]] · PDF page 278 · book page 256 · b11 · lines 2758–2764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=278|PDF page 278]]

> ````text
> 10.4
> The recognition of the limitations of discounting as a formulation of the rein-
> forcement learning problem with function approximation became apparent to
> the authors shortly after the publication of the ﬁrst edition of this text. Singh,
> Jaakkola, and Jordan (1994) may have been the ﬁrst to observe it in print.
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch10",
  "raw": "Sutton and Barto — RLbook — CH10 On-policy Control with Approximation.md",
  "title": "Sutton and Barto · On-policy Control with Approximation (PDF 265–278)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 265,
    "last": 278
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-approximation-control": [
      "Sutton and Barto Chapter 10 on approximate control",
      "artifact",
      "On-policy value-based control with action-value approximation and continuing average reward."
    ],
    "semi-gradient-sarsa": [
      "Episodic semi-gradient Sarsa",
      "method",
      "Adapt the action-value weights using a sampled next action and a semi-gradient update."
    ],
    "rl-semi-gradient-nstep-sarsa": [
      "Episodic semi-gradient n-step Sarsa",
      "method",
      "Apply semi-gradient descent to a bootstrapped return with n observed rewards."
    ],
    "rlbook-mountain-car": [
      "Mountain Car example",
      "experiment",
      "Control an underpowered car by exploiting dynamics, comparing parameter and horizon choices with tile-coded values."
    ],
    "rl-average-reward": [
      "Average reward objective",
      "metric",
      "Long-run rate of reward under a policy in the continuing setting."
    ],
    "rl-differential-return": [
      "Differential return",
      "concept",
      "Future reward relative to the policy's long-run average rate."
    ],
    "rl-differential-sarsa": [
      "Differential semi-gradient Sarsa",
      "process",
      "Track average reward alongside a differential action-value function."
    ],
    "rl-diff-act": [
      "Sample on-policy action and transition",
      "step",
      "Observe reward, next state and an action chosen according to the same control policy."
    ],
    "rl-diff-centered-error": [
      "Compute reward-centered TD error",
      "step",
      "Subtract average reward estimate and add the difference between successor and current action estimates."
    ],
    "rl-diff-update-rate": [
      "Update average reward estimate",
      "step",
      "Move the average-rate estimate using the TD error and its rate step size."
    ],
    "rl-diff-update-weights": [
      "Update differential action-value weights",
      "step",
      "Apply the prediction gradient scaled by the differential TD error."
    ],
    "rl-differential-nstep-sarsa": [
      "Differential semi-gradient n-step Sarsa",
      "method",
      "Use n reward deviations and the later action prediction for continuing control."
    ],
    "rlbook-access-control-queue": [
      "Sutton and Barto access-control queuing example",
      "experiment",
      "Average reward control allocates servers between customer priority levels."
    ],
    "rl-discounted-continuing-limitation": [
      "State distribution issue for discounting in continuing approximation",
      "problem",
      "In a stream of ongoing states, distinguishing decisions by time from an artificial start lacks a stable interpretation."
    ],
    "rl-steady-state-distribution": [
      "Stationary state distribution",
      "state",
      "A state distribution invariant under the transition law induced by a policy."
    ],
    "rl-linear-sarsa-bounded-region": [
      "Bounded region for linear ε-greedy Sarsa",
      "result",
      "A cited theoretical result that linear semi-gradient Sarsa under ε-greedy behavior can enter a bounded region near a solution."
    ],
    "rlbook-control-exercises": [
      "Approximate control exercises",
      "task",
      "Exercises on semi-gradient control, differential values, and average-reward estimation."
    ],
    "rlbook-control-history": [
      "Approximate control historical notes",
      "artifact",
      "Bibliographical notes on semi-gradient Sarsa, R-learning, and continuing control."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-approximation-control",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "semi-gradient-sarsa",
      "applies",
      "sarsa",
      "definition",
      [
        "r04",
        "r05",
        "r06",
        "r22",
        "r23",
        "r25"
      ]
    ],
    [
      "semi-gradient-sarsa",
      "uses",
      "value-function-approximation",
      "definition",
      [
        "r03",
        "r06",
        "r25"
      ]
    ],
    [
      "rlbook-mountain-car",
      "evaluates",
      "semi-gradient-sarsa",
      "illustration",
      [
        "r40",
        "r68",
        "r69",
        "r70",
        "r80",
        "r83",
        "r89",
        "r90",
        "r91",
        "r104"
      ]
    ],
    [
      "rlbook-mountain-car",
      "uses",
      "rl-tile-coding",
      "illustration",
      [
        "r83",
        "r153"
      ]
    ],
    [
      "rl-semi-gradient-nstep-sarsa",
      "applies",
      "rl-n-step-return",
      "description",
      [
        "r109",
        "r111",
        "r118",
        "r120"
      ]
    ],
    [
      "rlbook-mountain-car",
      "compares",
      "rl-semi-gradient-nstep-sarsa",
      "reported",
      [
        "r136",
        "r153"
      ]
    ],
    [
      "continuing-rl-task",
      "has_metric",
      "rl-average-reward",
      "definition",
      [
        "r161",
        "r163",
        "r164",
        "r183"
      ]
    ],
    [
      "rl-differential-return",
      "uses",
      "rl-average-reward",
      "definition",
      [
        "r196"
      ]
    ],
    [
      "rl-differential-sarsa",
      "uses",
      "rl-differential-return",
      "definition",
      [
        "r196",
        "r243",
        "r246",
        "r251"
      ]
    ],
    [
      "rl-diff-centered-error",
      "has_value",
      {
        "value": "δ = r − R̄ + q̂(s′,a′,w) − q̂(s,a,w)",
        "datatype": "math"
      },
      "definition",
      [
        "r243",
        "r246",
        "r251"
      ]
    ],
    [
      "rlbook-access-control-queue",
      "evaluates",
      "rl-differential-sarsa",
      "illustration",
      [
        "r275",
        "r276",
        "r300"
      ]
    ],
    [
      "rlbook-approximation-control",
      "warns_about",
      "rl-discounted-continuing-limitation",
      "description",
      [
        "r303",
        "r304",
        "r305",
        "r306",
        "r367"
      ],
      {
        "scope": "Authors motivate average reward for continuing approximation; distinguish that from episodic discounting."
      }
    ],
    [
      "rl-differential-nstep-sarsa",
      "uses",
      "rl-differential-return",
      "description",
      [
        "r370",
        "r371",
        "r378",
        "r380",
        "r387",
        "r388"
      ]
    ],
    [
      "rl-differential-sarsa",
      "has_step",
      "rl-diff-act",
      "description",
      [
        "r251"
      ]
    ],
    [
      "rl-differential-sarsa",
      "has_step",
      "rl-diff-centered-error",
      "description",
      [
        "r243",
        "r251"
      ]
    ],
    [
      "rl-differential-sarsa",
      "has_step",
      "rl-diff-update-rate",
      "description",
      [
        "r251"
      ]
    ],
    [
      "rl-differential-sarsa",
      "has_step",
      "rl-diff-update-weights",
      "description",
      [
        "r246",
        "r251"
      ]
    ],
    [
      "rl-diff-act",
      "precedes",
      "rl-diff-centered-error",
      "description",
      [
        "r251"
      ],
      {
        "workflow": "rl-differential-sarsa"
      }
    ],
    [
      "rl-diff-centered-error",
      "precedes",
      "rl-diff-update-rate",
      "description",
      [
        "r251"
      ],
      {
        "workflow": "rl-differential-sarsa"
      }
    ],
    [
      "rl-diff-update-rate",
      "precedes",
      "rl-diff-update-weights",
      "description",
      [
        "r251"
      ],
      {
        "workflow": "rl-differential-sarsa"
      }
    ],
    [
      "rl-diff-update-weights",
      "repeats",
      "rl-diff-act",
      "description",
      [
        "r251"
      ],
      {
        "workflow": "rl-differential-sarsa",
        "condition": "Continue online in the ongoing task."
      }
    ],
    [
      "rl-semi-gradient-nstep-sarsa",
      "runs_in",
      "rlbook-mountain-car",
      "observation",
      [
        "r105",
        "r122"
      ],
      {
        "settings": "Tile coding with eight tilings; n=8 learned faster and reached better asymptotic performance than n=1 in the reported comparison."
      }
    ],
    [
      "rl-average-reward",
      "uses",
      "rl-steady-state-distribution",
      "definition",
      [
        "r184",
        "r185"
      ],
      {
        "condition": "For long-run policies using the policy’s steady-state distribution."
      }
    ],
    [
      "rl-differential-sarsa",
      "uses",
      "td-error",
      "description",
      [
        "r244",
        "r271",
        "r272"
      ],
      {
        "scope": "Use centered TD error including the change in assessed value, rather than centering the immediate reward alone, to update the running reward rate."
      }
    ],
    [
      "rl-discounted-continuing-limitation",
      "has_constraint",
      {
        "value": "With function approximation, single-state discounted value improvement can fail to improve the policy overall.",
        "datatype": "text"
      },
      "description",
      [
        "r307",
        "r308",
        "r365"
      ],
      {
        "scope": "With function approximation local discounted improvement can fail to yield policy-level improvement. Averaging discounted values under each policy's own stationary distribution gives the same ordering as average reward."
      }
    ],
    [
      "semi-gradient-sarsa",
      "has_outcome",
      "rl-linear-sarsa-bounded-region",
      "reported",
      [
        "r390"
      ],
      {
        "scope": "Linear, ε-greedy formulation and the convergence discussion cited to Gordon."
      }
    ],
    [
      "rlbook-approximation-control",
      "has_value",
      {
        "value": "Extend approximate prediction from state value to action value. Choose actions using the current approximate action values and improve the estimate online. The chapter goes from episodic semi-gradient control to average-reward continuing control.",
        "datatype": "text"
      },
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r06"
      ],
      {
        "section": "Chapter 10 introduction"
      }
    ],
    [
      "semi-gradient-sarsa",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+α[Uₜ−q̂(Sₜ,Aₜ,wₜ)]∇q̂(Sₜ,Aₜ,wₜ); Uₜ=Rₜ₊₁+γq̂(Sₜ₊₁,Aₜ₊₁,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r23"
      ],
      {
        "equations": "10.1–10.2",
        "terminal": "Successor value is zero at termination."
      }
    ],
    [
      "semi-gradient-sarsa",
      "has_value",
      {
        "value": "At each step choose the current and successor actions according to an ε-greedy policy over q̂. Bootstrap from the selected successor pair except at termination, where reward itself is the target, and then carry that state and action forward.",
        "datatype": "text"
      },
      "description",
      [
        "r24",
        "r25",
        "r26",
        "r27",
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
        "r39",
        "r41"
      ],
      {
        "listing": "Episodic Semi-gradient Sarsa"
      }
    ],
    [
      "rlbook-mountain-car",
      "has_value",
      {
        "value": "The car must move away from the goal to build momentum. Actions are −1,0,+1, with reward −1 per step. Figure 10.1 plots −maxₐq̂ at step 428 and episodes 12,104,1000,9000 to show the learned cost-to-go surface.",
        "datatype": "text"
      },
      "illustration",
      [
        "r40",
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
        "r66",
        "r67",
        "r68",
        "r69",
        "r70",
        "r81"
      ],
      {
        "example": "10.1",
        "figure": "10.1"
      }
    ],
    [
      "rlbook-mountain-car",
      "has_value",
      {
        "value": "xₜ₊₁=clip(xₜ+ẋₜ₊₁,−1.2,.5); ẋₜ₊₁=clip(ẋₜ+.001Aₜ−.0025 cos(3xₜ),−.07,.07)",
        "datatype": "math"
      },
      "definition",
      [
        "r71",
        "r72",
        "r73",
        "r74",
        "r75",
        "r76",
        "r77",
        "r78",
        "r79",
        "r80"
      ],
      {
        "dynamics": "Left boundary resets velocity, right boundary terminates. Start position is uniform on [−.6,−.4] with zero velocity."
      }
    ],
    [
      "rlbook-mountain-car",
      "has_value",
      {
        "value": "q̂(s,a,w)=wᵀx(s,a)=Σᵢwᵢxᵢ(s,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r83",
        "r84",
        "r85",
        "r86",
        "r87",
        "r88",
        "r89",
        "r90"
      ],
      {
        "equation": "10.3",
        "features": "Eight offset tilings in position and velocity with action indexed separately. Q=0 and ε=0 give exploration through optimism."
      }
    ],
    [
      "rlbook-mountain-car",
      "has_value",
      {
        "value": "Steps per episode are averaged over 100 runs. Figure 10.2 compares α values .1/8, .2/8 and .5/8. The example records the tile index implementation and notes that the cost-to-go snapshot came from Sarsa(λ).",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r107"
      ],
      {
        "figure": "10.2 and example notes"
      }
    ],
    [
      "rl-semi-gradient-nstep-sarsa",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿγ^{i−1}Rₜ₊ᵢ+γⁿq̂(Sₜ₊ₙ,Aₜ₊ₙ,wₜ₊ₙ₋₁); wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁)]∇q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁)",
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
        "r119",
        "r120",
        "r121",
        "r122",
        "r123"
      ],
      {
        "equations": "10.4–10.5",
        "listing": "Episodic semi-gradient n-step Sarsa",
        "boundary": "Complete the delayed updates after termination using the actual truncated return."
      }
    ],
    [
      "rlbook-mountain-car",
      "has_value",
      {
        "value": "Eight-step Sarsa at α=.3/8 learns faster early than one-step at α=.5/8, with 100 runs (Figure 10.3). Averaging the first 50 episodes, n=4 attains the best tested early performance. Standard errors range from roughly .5 at n=1 to 4 at n=16 (Figure 10.4).",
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
        "r159"
      ],
      {
        "figures": "10.3–10.4"
      }
    ],
    [
      "rlbook-control-exercises",
      "has_value",
      {
        "value": "Design episodic Monte Carlo control with approximate values, write semi-gradient Expected Sarsa pseudocode, and explain why the large-n curves have higher standard errors.",
        "datatype": "text"
      },
      "description",
      [
        "r154",
        "r155",
        "r156",
        "r157",
        "r158"
      ],
      {
        "exercises": "10.1–10.3"
      }
    ],
    [
      "rl-average-reward",
      "has_value",
      {
        "value": "r(π)=limₕ→∞h⁻¹Σₜ₌₁ʰEπ[Rₜ]=limₜ→∞Eπ[Rₜ]=Σₛ μ_π(s)Σₐπ(a∣s)Σₛ′,ᵣ p(s′,r∣s,a)r",
        "datatype": "math"
      },
      "definition",
      [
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
        "r192"
      ],
      {
        "equations": "10.6–10.7",
        "condition": "The limiting reward and stationary forms use the ergodicity assumptions specified in the text."
      }
    ],
    [
      "rl-steady-state-distribution",
      "has_value",
      {
        "value": "μ_π(s′)=Σₛ μ_π(s)Σₐπ(a∣s)p(s′∣s,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r185",
        "r186",
        "r187",
        "r188",
        "r189",
        "r190",
        "r191"
      ],
      {
        "equation": "10.8"
      }
    ],
    [
      "rl-differential-return",
      "has_value",
      {
        "value": "Gₜ=Σₖ₌₁^∞[Rₜ₊ₖ−r(π)]",
        "datatype": "math"
      },
      "definition",
      [
        "r194",
        "r195",
        "r196"
      ],
      {
        "equation": "10.9",
        "meaning": "Center by the policy’s long-run reward rate."
      }
    ],
    [
      "rl-differential-return",
      "has_value",
      {
        "value": "In the Bellman equations, replace r by r−r(π) for prediction, add the un-discounted expected successor value, and for optimality use the maximum achievable average reward and the greedy successor contribution.",
        "datatype": "text"
      },
      "description",
      [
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
        "r238"
      ],
      {
        "scope": "Differential Bellman prediction and optimality equations"
      }
    ],
    [
      "rl-differential-sarsa",
      "has_value",
      {
        "value": "δₜ=Rₜ₊₁−R̄ₜ+q̂(Sₜ₊₁,Aₜ₊₁,wₜ)−q̂(Sₜ,Aₜ,wₜ); wₜ₊₁=wₜ+αδₜ∇q̂(Sₜ,Aₜ,wₜ); R̄ₜ₊₁=R̄ₜ+βδₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r239",
        "r240",
        "r241",
        "r242",
        "r243",
        "r244",
        "r245",
        "r246",
        "r250",
        "r251",
        "r252",
        "r253",
        "r254",
        "r255",
        "r256",
        "r273"
      ],
      {
        "equations": "10.10–10.12",
        "listing": "Differential semi-gradient Sarsa",
        "state_value_version": "Replace action values by state values in the TD error."
      }
    ],
    [
      "rlbook-control-exercises",
      "has_value",
      {
        "value": "Write differential semi-gradient Q-learning and TD(0) pseudocode and compute average reward and differential values for repeating reward patterns.",
        "datatype": "text"
      },
      "description",
      [
        "r247",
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
        "r269"
      ],
      {
        "exercises": "10.4–10.7",
        "equation": "10.13"
      }
    ],
    [
      "rlbook-control-exercises",
      "has_value",
      {
        "value": "Explain why the average reward estimate uses the full TD error and illustrate its behavior in a three-state example.",
        "datatype": "text"
      },
      "description",
      [
        "r270",
        "r271",
        "r272"
      ],
      {
        "exercise": "10.8"
      }
    ],
    [
      "rlbook-access-control-queue",
      "has_value",
      {
        "value": "Accept or reject the next customer for ten servers. Four uniform priorities pay 1,2,4,8 on acceptance. Each busy server frees with probability .06 per step. For α=.01, β=.01 and ε=.1 from zero, Figure 10.5 shows the learned thresholds after two million steps, with average reward about 2.31. Sparse data likely explain the dip near the fully free regime.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r301"
      ],
      {
        "example": "10.2",
        "figure": "10.5"
      }
    ],
    [
      "rl-discounted-continuing-limitation",
      "has_value",
      {
        "value": "J(π)=Σₛ μ_π(s)vᵞ_π(s)=r(π)+γJ(π)=r(π)/(1−γ)",
        "datatype": "math"
      },
      "definition",
      [
        "r304",
        "r305",
        "r306",
        "r307",
        "r308",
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
        "r359",
        "r360",
        "r361",
        "r362",
        "r363",
        "r364",
        "r365",
        "r366",
        "r367",
        "r368"
      ],
      {
        "result": "Under stationary weighting the discounted objective orders policies the same way as average reward.",
        "reason": "Stationarity leaves the successor-state weighted value unchanged. Shared weights can undermine local policy improvement."
      }
    ],
    [
      "rl-differential-nstep-sarsa",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿ(Rₜ₊ᵢ−R̄ₜ₊ₙ₋₁)+q̂(Sₜ₊ₙ,Aₜ₊ₙ,wₜ₊ₙ₋₁); δₜ=Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,wₜ₊ₙ₋₁)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r384"
      ],
      {
        "equations": "10.14–10.15",
        "listing": "Differential semi-gradient n-step Sarsa",
        "updates": "Use the delayed error to update both the baseline and the value weights."
      }
    ],
    [
      "rlbook-control-exercises",
      "has_value",
      {
        "value": "Modify the average reward step size with the unbiased constant-step-size trick to reduce initialization bias without preventing long-term adaptation.",
        "datatype": "text"
      },
      "description",
      [
        "r383"
      ],
      {
        "exercise": "10.9"
      }
    ],
    [
      "rlbook-approximation-control",
      "has_value",
      {
        "value": "Approximate episodic control can use short or multi-step Sarsa targets. Average-reward differential methods extend those ideas to continuing tasks without a distinguished episode start.",
        "datatype": "text"
      },
      "description",
      [
        "r387",
        "r388"
      ],
      {
        "section": "10.6 summary"
      }
    ],
    [
      "rlbook-control-history",
      "has_value",
      {
        "value": "The notes trace semi-gradient Sarsa and its n-step form to the authors’ earlier work, discuss average reward in DP and RL, relate differential Sarsa to Schwartz’s R-learning, and credit Singh, Jaakkola, and Jordan for an early observation about discounted continuing approximation.",
        "datatype": "text"
      },
      "reported",
      [
        "r390",
        "r391",
        "r392",
        "r393",
        "r394",
        "r395"
      ],
      {
        "record": "Chapter 10 bibliography"
      }
    ],
    [
      "rlbook-approximation-control",
      "contains",
      "rlbook-control-exercises",
      "description",
      [
        "r154",
        "r383"
      ],
      {}
    ],
    [
      "rlbook-mountain-car",
      "uses",
      "rl-tile-coding",
      "description",
      [
        "r80",
        "r83"
      ],
      {}
    ],
    [
      "rlbook-access-control-queue",
      "uses",
      "rl-differential-sarsa",
      "description",
      [
        "r276",
        "r300"
      ],
      {}
    ],
    [
      "rl-discounted-continuing-limitation",
      "supports",
      "rl-average-reward",
      "description",
      [
        "r307",
        "r364",
        "r365"
      ],
      {}
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Chapter or section heading."
    ],
    "r07": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r42": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r82": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r108": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r124": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r160": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r193": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r248": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r249": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r274": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r302": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r309": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r310": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r369": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r385": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r386": [
      "navigation",
      "Chapter or section heading."
    ],
    "r389": [
      "navigation",
      "Chapter or section heading."
    ],
    "r396": [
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
  "raw_sha256": "8e2924425bd2522fd5a9e6d4ec0bcee0b44bcdbf3acea640ae208df2437ba509",
  "summary_sha256": "e7e0154261f7dfc755dd27497252487e660137ae7ae68adb4d261e73271178a8"
}
-->
