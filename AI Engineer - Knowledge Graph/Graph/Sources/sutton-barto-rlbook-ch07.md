---
type: kg-source
kg_id: sutton-barto-rlbook-ch07
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 0bf34cbc2825f37ec421b9f54fe3e02db3a736fd29c47a59e9faf5d6ab566152
summary_sha256: 61c1d4e35fbcdb167c49ae865a729747edaff4747e739fbe8dd7882751fceecf
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/value-estimation"]
source_url: null
published: "2018"
---
# Sutton and Barto · n-step Bootstrapping (PDF 163–180)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=163|PDF pages 163–180]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-chapter|Sutton and Barto Chapter 7 on n-step bootstrapping]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-09688cb1e887
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r08|r08]] [[#Evidence r10|r10]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] ^a-fd3782148b5a
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[#Evidence r24|r24]] [[#Evidence r26|r26]] [[#Evidence r28|r28]] [[#Evidence r46|r46]] [[#Evidence r48|r48]] [[#Evidence r325|r325]] [[#Evidence r332|r332]] ^a-e3ea8ea39cae
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] **has value** G(t:t+n) = Σ_{k=0}^{n−1} γ^k R(t+k+1) + γ^n V(t+n−1,S(t+n)) · definition · condition = When t+n<T; otherwise truncate rewards at termination and omit the bootstrap value. · [[#Evidence r26|r26]] [[#Evidence r28|r28]] [[#Evidence r48|r48]] ^a-e2ac28343039
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · reported · scope = The experiment varies horizon and step size. Intermediate horizons gave a useful trade-off in the plotted setup. · [[#Evidence r57|r57]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] ^a-07628a179a09
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r90|r90]] [[#Evidence r94|r94]] [[#Evidence r98|r98]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r108|r108]] ^a-8443fb030669
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-rl|On-policy reinforcement learning]] · definition · [[#Evidence r84|r84]] [[#Evidence r85|r85]] ^a-651e350c6c9c
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-expected-sarsa|n-step Expected Sarsa]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[#Evidence r118|r118]] [[#Evidence r126|r126]] [[#Evidence r153|r153]] ^a-87fb1e2c46c9
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · definition · scope = The action-value ratio excludes the action already conditioned on; Expected Sarsa omits the analytically averaged final action. · [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r140|r140]] [[#Evidence r142|r142]] [[#Evidence r144|r144]] ^a-fd76848267ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/per-decision-importance-sampling|Per-decision importance sampling]] · description · [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r157|r157]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r179|r179]] ^a-5ec1d47a9a8a
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · definition · mechanism = Back up sampled successors and the known action-policy probabilities of side branches; no full sampling ratio. · [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r202|r202]] [[#Evidence r207|r207]] [[#Evidence r210|r210]] [[#Evidence r239|r239]] [[#Evidence r252|r252]] [[#Evidence r254|r254]] ^a-6a630d3d6a39
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] · description · condition = All σ values set to zero gives the expectation end of the interpolation. · [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] ^a-b924a13874c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] · description · condition = σ=1 gives sampling; off-policy formulation uses the book's corrected n-step return. · [[#Evidence r281|r281]] [[#Evidence r294|r294]] [[#Evidence r304|r304]] [[#Evidence r306|r306]] [[#Evidence r308|r308]] ^a-5227d87fe265
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-collect|Collect reward and state sequence]] · description · [[#Evidence r46|r46]] [[#Evidence r48|r48]] ^a-d98febaa08a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-target|Construct n-step return]] · description · [[#Evidence r26|r26]] [[#Evidence r28|r28]] [[#Evidence r48|r48]] ^a-2d28fc26df4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-update|Update the delayed state estimate]] · description · [[#Evidence r48|r48]] ^a-19bd62cfa333
- [[AI Engineer - Knowledge Graph/Graph/Entities/nst-collect|Collect reward and state sequence]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-target|Construct n-step return]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · [[#Evidence r48|r48]] ^a-57511d9c2eab
- [[AI Engineer - Knowledge Graph/Graph/Entities/nst-target|Construct n-step return]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-update|Update the delayed state estimate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · [[#Evidence r48|r48]] ^a-b334df12a850
- [[AI Engineer - Knowledge Graph/Graph/Entities/nst-update|Update the delayed state estimate]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-collect|Collect reward and state sequence]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · condition = Continue simulation or drain outstanding episode updates after termination. · [[#Evidence r48|r48]] ^a-48c62f179150
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · scope = After n observed rewards, bootstrap once. At or after episode termination the target is the full episodic return with no excess terms. · [[#Evidence r30|r30]] [[#Evidence r31|r31]] ^a-a618627e3370
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has constraint** First update waits n steps; the last delayed updates are flushed after an episode terminates. · description · [[#Evidence r31|r31]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] ^a-b04ae8feebb0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-nstep-error-reduction|n-step return error reduction]] · description · [[#Evidence r50|r50]] [[#Evidence r56|r56]] ^a-2aaa8032d983
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-nstep-error-reduction|n-step return error reduction]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · description · scope = Under appropriate technical conditions n-step TD converges to correct predictions. · [[#Evidence r56|r56]] ^a-20f2cc0988d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] · description · case = A zero ratio makes the target equal to the current estimate, cancelling the update. · scope = Correction is embedded in the return. · [[#Evidence r158|r158]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] ^a-a28ca38f11a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling-coverage|Off-policy coverage condition]] · description · limitation = Ratios of joint actions can yield high variance and force small learning steps. · [[#Evidence r129|r129]] [[#Evidence r132|r132]] [[#Evidence r188|r188]] [[#Evidence r336|r336]] ^a-a6197811a747
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] · description · role = The expectation-based endpoint of the mix can be selected separately at each step. · [[#Evidence r259|r259]] [[#Evidence r282|r282]] [[#Evidence r312|r312]] ^a-d15714eb570e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-chapter|Sutton and Barto Chapter 7 on n-step bootstrapping]] **has value** The backup family starts at one-step TD and extends through finite sampled prefixes to the full-episode Monte Carlo return. The diagram depicts how longer prefixes defer bootstrapping. · description · figure = 7.1 · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] ^a-a2fb19ec518e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] **has value** Gₜ:ₜ₊ₙ = Σᵢ₌₁ᵐ γ^{i−1}Rₜ₊ᵢ + 𝟙[t+n<T]γⁿVₜ₊ₙ₋₁(Sₜ₊ₙ), m=min(n,T−t) · definition · equation = 7.1 · checks = One- and two-step examples, truncation at episode termination. · [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r43|r43]] ^a-a9d0a7d6f415
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has value** Vₜ₊ₙ(Sₜ) = Vₜ₊ₙ₋₁(Sₜ)+α[Gₜ:ₜ₊ₙ−Vₜ₊ₙ₋₁(Sₜ)] · definition · equation = 7.2 · timing = Only the eligible state changes. Finish pending updates after termination. · [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] ^a-30c30a11e061
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has value** Store states and rewards, optionally modulo n+1. At clock t update τ=t−n+1 if eligible. Sum rewards through min(τ+n,T) and add the bootstrap only for τ+n<T. Stop when τ=T−1. · description · listing = n-step TD · [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r58|r58]] ^a-7af6cd0348b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-exercises|n-step bootstrapping exercises]] **has value** Express the n-step error through TD errors using fixed estimates. Then implement and compare using a time-varying sum of TD errors in place of the conventional n-step error. · description · exercises = 7.1–7.2 · [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r50|r50]] ^a-0bdcfc0ee366
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-nstep-error-reduction|n-step return error reduction]] **has value** maxₛ |Eπ[Gₜ:ₜ₊ₙ∣Sₜ=s]−vπ(s)| ≤ γⁿ maxₛ |Vₜ₊ₙ₋₁(s)−vπ(s)| · definition · equation = 7.3 · [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] ^a-ccb509bca922
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] **has value** On the first trajectory C→D→E→right termination, one-, two-, and three-step TD move the last one, two, and three values toward 1 respectively. Figure 7.2 uses 19 nonterminal states, left reward −1, right reward +1, zero initial estimates, 100 repetitions, and RMS error across the first ten episodes. Intermediate n gave the smallest error over the tested step sizes. · illustration · example = 7.1 · figure = 7.2 · [[#Evidence r57|r57]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r82|r82]] ^a-198db7a082d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-exercises|n-step bootstrapping exercises]] **has value** Explain how walk length and changing the left terminal reward from 0 to −1 could affect the best n. · description · exercise = 7.3 · [[#Evidence r78|r78]] [[#Evidence r79|r79]] ^a-9133b79513b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] **has value** Gₜ:ₜ₊ₙ = Σᵢ₌₁ᵐ γ^{i−1}Rₜ₊ᵢ + 𝟙[t+n<T]γⁿQₜ₊ₙ₋₁(Sₜ₊ₙ,Aₜ₊ₙ); Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Gₜ:ₜ₊ₙ−Q(Sₜ,Aₜ)] · definition · equations = 7.4–7.5 · figure = 7.3 · condition = Sample actions on-policy for Sarsa. Expected Sarsa averages at the final branch. · [[#Evidence r81|r81]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] ^a-cab1a6f7d2c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] **has value** Choose and store successor actions while the episode runs. Update the eligible pair using the n-step target and, for control, make its policy ε-greedy. A positive terminal reward in Figure 7.4 strengthens one predecessor action for n=1 and the last n predecessor actions for n=10. · description · listing = n-step Sarsa · figure = 7.4 · [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] ^a-746662529758
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-exercises|n-step bootstrapping exercises]] **has value** Prove the n-step return equals the initial Q estimate plus the discounted sum of the specified time-indexed action-value TD errors. · description · exercise = 7.4 · equation = 7.6 · [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] ^a-b70ccbebbf46
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-expected-sarsa|n-step Expected Sarsa]] **has value** Gₜ:ₜ₊ₙ = Σᵢ₌₁ⁿ γ^{i−1}Rₜ₊ᵢ + γⁿV̄ₜ₊ₙ₋₁(Sₜ₊ₙ), V̄ₖ(s)=Σₐπ(a∣s)Qₖ(s,a) · definition · equations = 7.7–7.8 · terminal = Use the complete return if horizon reaches termination. · [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] ^a-9e6432d2e73e
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] **has value** ρₜ:ₕ=∏ₖ₌ₜ^{min(h,T−1)}π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ). Scale the n-step TD error by ρₜ:t+n−1 and the n-step Sarsa error by ρₜ₊₁:t+n. · definition · equations = 7.9–7.11 · reason = For action values the initial action is conditioned on and the bootstrap uses a sampled final action. · [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] ^a-b692ea4fb505
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-off-policy-ratio|n-step off-policy correction]] **has value** Generate and store transitions under a covering b. At τ multiply α by the product of ratios for successor actions through the bootstrap or boundary. In Expected Sarsa the last action is averaged under π, so the last factor can be omitted. · description · listing = Off-policy n-step Sarsa · [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r153|r153]] ^a-1e6fe038de26
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] **has value** Gₜ:ₕ=ρₜ(Rₜ₊₁+γGₜ₊₁:ₕ)+(1−ρₜ)Vₕ₋₁(Sₜ); Gₕ:ₕ=Vₕ₋₁(Sₕ) · definition · equations = 7.12–7.13 · reason = The correction has zero mean under b and makes the update zero at a zero ratio rather than pushing the estimate toward zero. · [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r164|r164]] ^a-0285637094b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] **has value** Gₜ:ₕ=Rₜ₊₁ + γ[ρₜ₊₁(Gₜ₊₁:ₕ−Qₕ₋₁(Sₜ₊₁,Aₜ₊₁)) + V̄ₕ₋₁(Sₜ₊₁)] · definition · equation = 7.14 · boundary = Bootstrap at h<T and take the last reward when the next state is terminal. · [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] ^a-daa5fb232565
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-exercises|n-step bootstrapping exercises]] **has value** Write state- and action-value prediction pseudocode, prove the control variate has zero expectation, find a TD-error representation, compare the Expected Sarsa form, and run an off-policy prediction experiment. · description · exercises = 7.5–7.10 · [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r191|r191]] ^a-46bdb57e2585
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] **has value** The three-step diagram expands only the sampled action branch at each successor and bootstraps the values of all other actions. Target probabilities weight the branches, with no division by behavior probabilities. · description · diagram = Three-step tree backup · [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] ^a-6b3bbbee7834
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] **has value** Gₜ:ₜ₊ₙ = Rₜ₊₁ + γΣₐ≠Aₜ₊₁π(a∣Sₜ₊₁)Qₜ₊ₙ₋₁(Sₜ₊₁,a) + γπ(Aₜ₊₁∣Sₜ₊₁)Gₜ₊₁:ₜ₊ₙ · definition · equations = 7.15–7.16 · boundary = Use the one-step expectation or last terminal reward at the leaf, then update as in n-step Sarsa. · [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] ^a-a1c40ccc3ca1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-exercises|n-step bootstrapping exercises]] **has value** Derive tree backup as a sum of expectation-based TD errors, weighting each by the product of γ and intervening target-policy action probabilities when Q is fixed. · description · exercise = 7.11 · [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] ^a-751d2ab28085
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] **has value** Initialize the tail by the terminal reward or one-step expected target, back up to τ with target-weighted sampled and unsampled branches, and update the eligible pair. · description · listing = n-step Tree Backup · [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r260|r260]] ^a-db1e18937b31
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **has value** Gₜ:ₕ = Rₜ₊₁ + γ[σₜ₊₁ρₜ₊₁+(1−σₜ₊₁)π(Aₜ₊₁∣Sₜ₊₁)] [Gₜ₊₁:ₕ−Qₕ₋₁(Sₜ₊₁,Aₜ₊₁)] + γV̄ₕ₋₁(Sₜ₊₁) · definition · equation = 7.17 · figure = 7.5 · endpoints = σ=1 samples the action, σ=0 takes its expectation. Letting σ vary by time gives mixed backups. · [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r304|r304]] ^a-996c093c2491
- [[AI Engineer - Knowledge Graph/Graph/Entities/q-sigma|n-step Q(σ)]] **has value** Store successor actions, σ and ratios while sampling under b. Sweep backward from min(t+1,T) to τ+1, setting G to the last reward upon termination or applying the hybrid recursion, then update Q(Sτ,Aτ). · description · listing = Off-policy n-step Q(σ) · [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r310|r310]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] ^a-f1ded1c874ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-chapter|Sutton and Barto Chapter 7 on n-step bootstrapping]] **has value** Multi-step returns propagate new information sooner per episode, but the explicit n-step algorithms still wait for the required rewards and bootstrap terms. The summary diagrams contrast a sampled four-step TD backup with a mixed four-step Q(σ) backup. · description · section = 7.7 summary · [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] ^a-56eb5c9db6b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-history|n-step bootstrapping historical notes]] **has value** The notes credit Watkins with n-step returns and error reduction, cite Cichosz for practical computation, connect the random-walk experiments to Sutton and Singh, and attribute off-policy and tree-backup developments to Precup and coauthors. Q(σ) is presented as new in the text with related work by De Asis and coauthors. · reported · record = Chapter 7 bibliography · [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] ^a-db8d0eeac64b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-chapter|Sutton and Barto Chapter 7 on n-step bootstrapping]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-exercises|n-step bootstrapping exercises]] · description · [[#Evidence r39|r39]] [[#Evidence r240|r240]] ^a-a9fb133a67af
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · description · [[#Evidence r29|r29]] [[#Evidence r34|r34]] ^a-0814bd2089c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · description · [[#Evidence r61|r61]] [[#Evidence r77|r77]] ^a-1dc023461d75

## Coverage

- r01 · Raw 5–7 · PDF page 163 · book page 141 · b01 · [[#Evidence r01|evidence]] for [[#^a-09688cb1e887|a-09688cb1e887]]
- r02 · Raw 11–13 · PDF page 163 · book page 141 · b02 · navigation · Chapter or section heading.
- r03 · Raw 17–25 · PDF page 163 · book page 141 · b03 · [[#Evidence r03|evidence]] for [[#^a-09688cb1e887|a-09688cb1e887]] [[#^a-fd3782148b5a|a-fd3782148b5a]] [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r04 · Raw 29–39 · PDF page 163 · book page 141 · b04 · [[#Evidence r04|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]] [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r05 · Raw 43–50 · PDF page 163 · book page 141 · b05 · [[#Evidence r05|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r06 · Raw 54–59 · PDF page 163 · book page 141 · b06 · [[#Evidence r06|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r07 · Raw 63–66 · PDF page 164 · book page 142 · b01 · navigation · Running heading or folio retained at its original page.
- r08 · Raw 70–73 · PDF page 164 · book page 142 · b02 · [[#Evidence r08|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]]
- r09 · Raw 77–79 · PDF page 164 · book page 142 · b03 · [[#Evidence r09|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r10 · Raw 83–95 · PDF page 164 · book page 142 · b04 · [[#Evidence r10|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]] [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r11 · Raw 99–102 · PDF page 164 · book page 142 · b05 · [[#Evidence r11|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r12 · Raw 106–112 · PDF page 164 · book page 142 · b06 · [[#Evidence r12|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r13 · Raw 116–118 · PDF page 164 · book page 142 · b07 · [[#Evidence r13|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r14 · Raw 122–124 · PDF page 164 · book page 142 · b08 · [[#Evidence r14|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r15 · Raw 128–130 · PDF page 164 · book page 142 · b09 · [[#Evidence r15|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r16 · Raw 134–136 · PDF page 164 · book page 142 · b10 · [[#Evidence r16|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r17 · Raw 140–143 · PDF page 164 · book page 142 · b11 · [[#Evidence r17|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]] [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r18 · Raw 147–153 · PDF page 164 · book page 142 · b12 · [[#Evidence r18|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]] [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r19 · Raw 157–161 · PDF page 164 · book page 142 · b13 · [[#Evidence r19|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]] [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r20 · Raw 165–165 · PDF page 164 · book page 142 · visual evidence · [[#Evidence r20|evidence]] for [[#^a-a2fb19ec518e|a-a2fb19ec518e]]
- r21 · Raw 169–172 · PDF page 165 · book page 143 · b01 · navigation · Running heading or folio retained at its original page.
- r22 · Raw 176–178 · PDF page 165 · book page 143 · b02 · [[#Evidence r22|evidence]] for [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r23 · Raw 182–184 · PDF page 165 · book page 143 · b03 · [[#Evidence r23|evidence]] for [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r24 · Raw 188–193 · PDF page 165 · book page 143 · b04 · [[#Evidence r24|evidence]] for [[#^a-e3ea8ea39cae|a-e3ea8ea39cae]] [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r25 · Raw 197–199 · PDF page 165 · book page 143 · b05 · [[#Evidence r25|evidence]] for [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r26 · Raw 203–210 · PDF page 165 · book page 143 · b06 · [[#Evidence r26|evidence]] for [[#^a-e3ea8ea39cae|a-e3ea8ea39cae]] [[#^a-e2ac28343039|a-e2ac28343039]] [[#^a-2d28fc26df4b|a-2d28fc26df4b]] [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r27 · Raw 214–216 · PDF page 165 · book page 143 · b07 · [[#Evidence r27|evidence]] for [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r28 · Raw 220–223 · PDF page 165 · book page 143 · b08 · [[#Evidence r28|evidence]] for [[#^a-e3ea8ea39cae|a-e3ea8ea39cae]] [[#^a-e2ac28343039|a-e2ac28343039]] [[#^a-2d28fc26df4b|a-2d28fc26df4b]] [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r29 · Raw 227–230 · PDF page 165 · book page 143 · b09 · [[#Evidence r29|evidence]] for [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]] [[#^a-0814bd2089c4|a-0814bd2089c4]]
- r30 · Raw 234–240 · PDF page 165 · book page 143 · b10 · [[#Evidence r30|evidence]] for [[#^a-a618627e3370|a-a618627e3370]] [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r31 · Raw 244–250 · PDF page 165 · book page 143 · b11 · [[#Evidence r31|evidence]] for [[#^a-a618627e3370|a-a618627e3370]] [[#^a-b04ae8feebb0|a-b04ae8feebb0]] [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r32 · Raw 254–256 · PDF page 165 · book page 143 · b12 · [[#Evidence r32|evidence]] for [[#^a-30c30a11e061|a-30c30a11e061]]
- r33 · Raw 260–264 · PDF page 165 · book page 143 · b13 · [[#Evidence r33|evidence]] for [[#^a-30c30a11e061|a-30c30a11e061]]
- r34 · Raw 268–270 · PDF page 165 · book page 143 · b14 · [[#Evidence r34|evidence]] for [[#^a-30c30a11e061|a-30c30a11e061]] [[#^a-0814bd2089c4|a-0814bd2089c4]]
- r35 · Raw 274–276 · PDF page 165 · book page 143 · b15 · [[#Evidence r35|evidence]] for [[#^a-30c30a11e061|a-30c30a11e061]]
- r36 · Raw 280–282 · PDF page 165 · book page 143 · b16 · [[#Evidence r36|evidence]] for [[#^a-30c30a11e061|a-30c30a11e061]]
- r37 · Raw 286–289 · PDF page 165 · book page 143 · b17 · [[#Evidence r37|evidence]] for [[#^a-b04ae8feebb0|a-b04ae8feebb0]] [[#^a-30c30a11e061|a-30c30a11e061]]
- r38 · Raw 293–297 · PDF page 165 · book page 143 · b18 · [[#Evidence r38|evidence]] for [[#^a-b04ae8feebb0|a-b04ae8feebb0]] [[#^a-30c30a11e061|a-30c30a11e061]]
- r39 · Raw 301–303 · PDF page 165 · book page 143 · b19 · [[#Evidence r39|evidence]] for [[#^a-0bdcfc0ee366|a-0bdcfc0ee366]] [[#^a-a9fb133a67af|a-a9fb133a67af]]
- r40 · Raw 307–312 · PDF page 165 · book page 143 · b20 · [[#Evidence r40|evidence]] for [[#^a-0bdcfc0ee366|a-0bdcfc0ee366]]
- r41 · Raw 316–318 · PDF page 165 · book page 143 · b21 · [[#Evidence r41|evidence]] for [[#^a-0bdcfc0ee366|a-0bdcfc0ee366]]
- r42 · Raw 322–324 · PDF page 165 · book page 143 · b22 · [[#Evidence r42|evidence]] for [[#^a-0bdcfc0ee366|a-0bdcfc0ee366]]
- r43 · Raw 328–328 · PDF page 165 · book page 143 · visual evidence · [[#Evidence r43|evidence]] for [[#^a-a9d0a7d6f415|a-a9d0a7d6f415]]
- r44 · Raw 332–335 · PDF page 166 · book page 144 · b01 · navigation · Running heading or folio retained at its original page.
- r45 · Raw 339–341 · PDF page 166 · book page 144 · b02 · [[#Evidence r45|evidence]] for [[#^a-7af6cd0348b4|a-7af6cd0348b4]]
- r46 · Raw 345–350 · PDF page 166 · book page 144 · b03 · [[#Evidence r46|evidence]] for [[#^a-e3ea8ea39cae|a-e3ea8ea39cae]] [[#^a-d98febaa08a4|a-d98febaa08a4]] [[#^a-7af6cd0348b4|a-7af6cd0348b4]]
- r47 · Raw 354–356 · PDF page 166 · book page 144 · b04 · [[#Evidence r47|evidence]] for [[#^a-7af6cd0348b4|a-7af6cd0348b4]]
- r48 · Raw 360–379 · PDF page 166 · book page 144 · b05 · [[#Evidence r48|evidence]] for [[#^a-e3ea8ea39cae|a-e3ea8ea39cae]] [[#^a-e2ac28343039|a-e2ac28343039]] [[#^a-d98febaa08a4|a-d98febaa08a4]] [[#^a-2d28fc26df4b|a-2d28fc26df4b]] [[#^a-19bd62cfa333|a-19bd62cfa333]] [[#^a-57511d9c2eab|a-57511d9c2eab]] [[#^a-b334df12a850|a-b334df12a850]] [[#^a-48c62f179150|a-48c62f179150]] [[#^a-7af6cd0348b4|a-7af6cd0348b4]]
- r49 · Raw 383–392 · PDF page 166 · book page 144 · b06 · [[#Evidence r49|evidence]] for [[#^a-7af6cd0348b4|a-7af6cd0348b4]]
- r50 · Raw 396–405 · PDF page 166 · book page 144 · b07 · [[#Evidence r50|evidence]] for [[#^a-2aaa8032d983|a-2aaa8032d983]] [[#^a-0bdcfc0ee366|a-0bdcfc0ee366]]
- r51 · Raw 409–411 · PDF page 166 · book page 144 · b08 · [[#Evidence r51|evidence]] for [[#^a-ccb509bca922|a-ccb509bca922]]
- r52 · Raw 415–417 · PDF page 166 · book page 144 · b09 · [[#Evidence r52|evidence]] for [[#^a-ccb509bca922|a-ccb509bca922]]
- r53 · Raw 421–423 · PDF page 166 · book page 144 · b10 · [[#Evidence r53|evidence]] for [[#^a-ccb509bca922|a-ccb509bca922]]
- r54 · Raw 427–431 · PDF page 166 · book page 144 · b11 · [[#Evidence r54|evidence]] for [[#^a-ccb509bca922|a-ccb509bca922]]
- r55 · Raw 435–439 · PDF page 166 · book page 144 · b12 · [[#Evidence r55|evidence]] for [[#^a-ccb509bca922|a-ccb509bca922]]
- r56 · Raw 443–449 · PDF page 166 · book page 144 · b13 · [[#Evidence r56|evidence]] for [[#^a-2aaa8032d983|a-2aaa8032d983]] [[#^a-20f2cc0988d5|a-20f2cc0988d5]] [[#^a-ccb509bca922|a-ccb509bca922]]
- r57 · Raw 453–461 · PDF page 166 · book page 144 · b14 · [[#Evidence r57|evidence]] for [[#^a-07628a179a09|a-07628a179a09]] [[#^a-198db7a082d1|a-198db7a082d1]]
- r58 · Raw 465–465 · PDF page 166 · book page 144 · visual evidence · [[#Evidence r58|evidence]] for [[#^a-7af6cd0348b4|a-7af6cd0348b4]]
- r59 · Raw 469–472 · PDF page 167 · book page 145 · b01 · navigation · Running heading or folio retained at its original page.
- r60 · Raw 476–482 · PDF page 167 · book page 145 · b02 · [[#Evidence r60|evidence]] for [[#^a-07628a179a09|a-07628a179a09]] [[#^a-198db7a082d1|a-198db7a082d1]]
- r61 · Raw 486–498 · PDF page 167 · book page 145 · b03 · [[#Evidence r61|evidence]] for [[#^a-07628a179a09|a-07628a179a09]] [[#^a-198db7a082d1|a-198db7a082d1]] [[#^a-1dc023461d75|a-1dc023461d75]]
- r62 · Raw 502–509 · PDF page 167 · book page 145 · b04 · [[#Evidence r62|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r63 · Raw 513–515 · PDF page 167 · book page 145 · b05 · [[#Evidence r63|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r64 · Raw 519–521 · PDF page 167 · book page 145 · b06 · [[#Evidence r64|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r65 · Raw 525–527 · PDF page 167 · book page 145 · b07 · [[#Evidence r65|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r66 · Raw 531–535 · PDF page 167 · book page 145 · b08 · [[#Evidence r66|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r67 · Raw 539–541 · PDF page 167 · book page 145 · b09 · [[#Evidence r67|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r68 · Raw 545–547 · PDF page 167 · book page 145 · b10 · [[#Evidence r68|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r69 · Raw 551–553 · PDF page 167 · book page 145 · b11 · [[#Evidence r69|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r70 · Raw 557–560 · PDF page 167 · book page 145 · b12 · [[#Evidence r70|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r71 · Raw 564–566 · PDF page 167 · book page 145 · b13 · [[#Evidence r71|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r72 · Raw 570–572 · PDF page 167 · book page 145 · b14 · [[#Evidence r72|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r73 · Raw 576–580 · PDF page 167 · book page 145 · b15 · [[#Evidence r73|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r74 · Raw 584–586 · PDF page 167 · book page 145 · b16 · [[#Evidence r74|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r75 · Raw 590–597 · PDF page 167 · book page 145 · b17 · [[#Evidence r75|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r76 · Raw 601–603 · PDF page 167 · book page 145 · b18 · [[#Evidence r76|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r77 · Raw 607–610 · PDF page 167 · book page 145 · b19 · [[#Evidence r77|evidence]] for [[#^a-07628a179a09|a-07628a179a09]] [[#^a-198db7a082d1|a-198db7a082d1]] [[#^a-1dc023461d75|a-1dc023461d75]]
- r78 · Raw 614–616 · PDF page 167 · book page 145 · b20 · [[#Evidence r78|evidence]] for [[#^a-07628a179a09|a-07628a179a09]] [[#^a-9133b79513b8|a-9133b79513b8]]
- r79 · Raw 620–625 · PDF page 167 · book page 145 · b21 · [[#Evidence r79|evidence]] for [[#^a-07628a179a09|a-07628a179a09]] [[#^a-9133b79513b8|a-9133b79513b8]]
- r80 · Raw 629–632 · PDF page 167 · book page 145 · b22 · navigation · Chapter or section heading.
- r81 · Raw 636–639 · PDF page 167 · book page 145 · b23 · [[#Evidence r81|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r82 · Raw 643–643 · PDF page 167 · book page 145 · visual evidence · [[#Evidence r82|evidence]] for [[#^a-198db7a082d1|a-198db7a082d1]]
- r83 · Raw 647–650 · PDF page 168 · book page 146 · b01 · navigation · Running heading or folio retained at its original page.
- r84 · Raw 654–658 · PDF page 168 · book page 146 · b02 · [[#Evidence r84|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-651e350c6c9c|a-651e350c6c9c]] [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r85 · Raw 662–668 · PDF page 168 · book page 146 · b03 · [[#Evidence r85|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-651e350c6c9c|a-651e350c6c9c]] [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r86 · Raw 672–674 · PDF page 168 · book page 146 · b04 · [[#Evidence r86|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r87 · Raw 678–680 · PDF page 168 · book page 146 · b05 · [[#Evidence r87|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r88 · Raw 684–686 · PDF page 168 · book page 146 · b06 · [[#Evidence r88|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r89 · Raw 690–693 · PDF page 168 · book page 146 · b07 · [[#Evidence r89|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r90 · Raw 697–702 · PDF page 168 · book page 146 · b08 · [[#Evidence r90|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r91 · Raw 706–712 · PDF page 168 · book page 146 · b09 · [[#Evidence r91|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r92 · Raw 716–719 · PDF page 168 · book page 146 · b10 · [[#Evidence r92|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r93 · Raw 723–726 · PDF page 168 · book page 146 · b11 · [[#Evidence r93|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r94 · Raw 730–736 · PDF page 168 · book page 146 · b12 · [[#Evidence r94|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r95 · Raw 740–740 · PDF page 168 · book page 146 · visual evidence · [[#Evidence r95|evidence]] for [[#^a-cab1a6f7d2c3|a-cab1a6f7d2c3]]
- r96 · Raw 744–747 · PDF page 169 · book page 147 · b01 · navigation · Running heading or folio retained at its original page.
- r97 · Raw 751–753 · PDF page 169 · book page 147 · b02 · [[#Evidence r97|evidence]] for [[#^a-746662529758|a-746662529758]]
- r98 · Raw 757–762 · PDF page 169 · book page 147 · b03 · [[#Evidence r98|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-746662529758|a-746662529758]]
- r99 · Raw 766–768 · PDF page 169 · book page 147 · b04 · [[#Evidence r99|evidence]] for [[#^a-746662529758|a-746662529758]]
- r100 · Raw 772–798 · PDF page 169 · book page 147 · b05 · [[#Evidence r100|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-746662529758|a-746662529758]]
- r101 · Raw 802–813 · PDF page 169 · book page 147 · b06 · [[#Evidence r101|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-746662529758|a-746662529758]]
- r102 · Raw 817–819 · PDF page 169 · book page 147 · b07 · [[#Evidence r102|evidence]] for [[#^a-746662529758|a-746662529758]]
- r103 · Raw 823–825 · PDF page 169 · book page 147 · b08 · [[#Evidence r103|evidence]] for [[#^a-746662529758|a-746662529758]]
- r104 · Raw 829–831 · PDF page 169 · book page 147 · b09 · [[#Evidence r104|evidence]] for [[#^a-746662529758|a-746662529758]]
- r105 · Raw 835–837 · PDF page 169 · book page 147 · b10 · [[#Evidence r105|evidence]] for [[#^a-746662529758|a-746662529758]]
- r106 · Raw 841–843 · PDF page 169 · book page 147 · b11 · [[#Evidence r106|evidence]] for [[#^a-746662529758|a-746662529758]]
- r107 · Raw 847–851 · PDF page 169 · book page 147 · b12 · [[#Evidence r107|evidence]] for [[#^a-746662529758|a-746662529758]]
- r108 · Raw 855–864 · PDF page 169 · book page 147 · b13 · [[#Evidence r108|evidence]] for [[#^a-8443fb030669|a-8443fb030669]] [[#^a-746662529758|a-746662529758]]
- r109 · Raw 868–868 · PDF page 169 · book page 147 · visual evidence · [[#Evidence r109|evidence]] for [[#^a-746662529758|a-746662529758]]
- r110 · Raw 872–875 · PDF page 170 · book page 148 · b01 · navigation · Running heading or folio retained at its original page.
- r111 · Raw 879–881 · PDF page 170 · book page 148 · b02 · [[#Evidence r111|evidence]] for [[#^a-b70ccbebbf46|a-b70ccbebbf46]]
- r112 · Raw 885–887 · PDF page 170 · book page 148 · b03 · [[#Evidence r112|evidence]] for [[#^a-b70ccbebbf46|a-b70ccbebbf46]]
- r113 · Raw 891–893 · PDF page 170 · book page 148 · b04 · [[#Evidence r113|evidence]] for [[#^a-b70ccbebbf46|a-b70ccbebbf46]]
- r114 · Raw 897–899 · PDF page 170 · book page 148 · b05 · [[#Evidence r114|evidence]] for [[#^a-b70ccbebbf46|a-b70ccbebbf46]]
- r115 · Raw 903–905 · PDF page 170 · book page 148 · b06 · [[#Evidence r115|evidence]] for [[#^a-b70ccbebbf46|a-b70ccbebbf46]]
- r116 · Raw 909–912 · PDF page 170 · book page 148 · b07 · [[#Evidence r116|evidence]] for [[#^a-b70ccbebbf46|a-b70ccbebbf46]]
- r117 · Raw 916–918 · PDF page 170 · book page 148 · b08 · [[#Evidence r117|evidence]] for [[#^a-b70ccbebbf46|a-b70ccbebbf46]]
- r118 · Raw 922–930 · PDF page 170 · book page 148 · b09 · [[#Evidence r118|evidence]] for [[#^a-87fb1e2c46c9|a-87fb1e2c46c9]] [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r119 · Raw 934–938 · PDF page 170 · book page 148 · b10 · [[#Evidence r119|evidence]] for [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r120 · Raw 942–944 · PDF page 170 · book page 148 · b11 · [[#Evidence r120|evidence]] for [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r121 · Raw 948–950 · PDF page 170 · book page 148 · b12 · [[#Evidence r121|evidence]] for [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r122 · Raw 954–956 · PDF page 170 · book page 148 · b13 · [[#Evidence r122|evidence]] for [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r123 · Raw 960–964 · PDF page 170 · book page 148 · b14 · [[#Evidence r123|evidence]] for [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r124 · Raw 968–970 · PDF page 170 · book page 148 · b15 · [[#Evidence r124|evidence]] for [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r125 · Raw 974–976 · PDF page 170 · book page 148 · b16 · [[#Evidence r125|evidence]] for [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r126 · Raw 980–984 · PDF page 170 · book page 148 · b17 · [[#Evidence r126|evidence]] for [[#^a-87fb1e2c46c9|a-87fb1e2c46c9]] [[#^a-9e6432d2e73e|a-9e6432d2e73e]]
- r127 · Raw 988–991 · PDF page 170 · book page 148 · b18 · [[#Evidence r127|evidence]] for [[#^a-fd76848267ce|a-fd76848267ce]]
- r128 · Raw 995–1002 · PDF page 170 · book page 148 · b19 · [[#Evidence r128|evidence]] for [[#^a-fd76848267ce|a-fd76848267ce]] [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r129 · Raw 1006–1009 · PDF page 170 · book page 148 · b20 · [[#Evidence r129|evidence]] for [[#^a-a6197811a747|a-a6197811a747]] [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r130 · Raw 1013–1015 · PDF page 170 · book page 148 · b21 · [[#Evidence r130|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r131 · Raw 1019–1023 · PDF page 170 · book page 148 · b22 · [[#Evidence r131|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r132 · Raw 1027–1030 · PDF page 170 · book page 148 · b23 · [[#Evidence r132|evidence]] for [[#^a-a6197811a747|a-a6197811a747]] [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r133 · Raw 1034–1036 · PDF page 170 · book page 148 · b24 · [[#Evidence r133|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r134 · Raw 1040–1042 · PDF page 170 · book page 148 · b25 · [[#Evidence r134|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r135 · Raw 1046–1048 · PDF page 170 · book page 148 · b26 · [[#Evidence r135|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r136 · Raw 1052–1055 · PDF page 170 · book page 148 · b27 · [[#Evidence r136|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r137 · Raw 1059–1062 · PDF page 170 · book page 148 · b28 · [[#Evidence r137|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r138 · Raw 1066–1066 · PDF page 170 · book page 148 · visual evidence · [[#Evidence r138|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r139 · Raw 1070–1073 · PDF page 171 · book page 149 · b01 · navigation · Running heading or folio retained at its original page.
- r140 · Raw 1077–1089 · PDF page 171 · book page 149 · b02 · [[#Evidence r140|evidence]] for [[#^a-fd76848267ce|a-fd76848267ce]] [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r141 · Raw 1093–1096 · PDF page 171 · book page 149 · b03 · [[#Evidence r141|evidence]] for [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r142 · Raw 1100–1106 · PDF page 171 · book page 149 · b04 · [[#Evidence r142|evidence]] for [[#^a-fd76848267ce|a-fd76848267ce]] [[#^a-b692ea4fb505|a-b692ea4fb505]]
- r143 · Raw 1110–1112 · PDF page 171 · book page 149 · b05 · [[#Evidence r143|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r144 · Raw 1116–1122 · PDF page 171 · book page 149 · b06 · [[#Evidence r144|evidence]] for [[#^a-fd76848267ce|a-fd76848267ce]] [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r145 · Raw 1126–1128 · PDF page 171 · book page 149 · b07 · [[#Evidence r145|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r146 · Raw 1132–1134 · PDF page 171 · book page 149 · b08 · [[#Evidence r146|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r147 · Raw 1138–1140 · PDF page 171 · book page 149 · b09 · [[#Evidence r147|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r148 · Raw 1144–1170 · PDF page 171 · book page 149 · b10 · [[#Evidence r148|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r149 · Raw 1174–1179 · PDF page 171 · book page 149 · b11 · [[#Evidence r149|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r150 · Raw 1183–1194 · PDF page 171 · book page 149 · b12 · [[#Evidence r150|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r151 · Raw 1198–1198 · PDF page 171 · book page 149 · visual evidence · [[#Evidence r151|evidence]] for [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r152 · Raw 1202–1205 · PDF page 172 · book page 150 · b01 · navigation · Running heading or folio retained at its original page.
- r153 · Raw 1209–1216 · PDF page 172 · book page 150 · b02 · [[#Evidence r153|evidence]] for [[#^a-87fb1e2c46c9|a-87fb1e2c46c9]] [[#^a-1e6fe038de26|a-1e6fe038de26]]
- r154 · Raw 1220–1223 · PDF page 172 · book page 150 · b03 · [[#Evidence r154|evidence]] for [[#^a-5ec1d47a9a8a|a-5ec1d47a9a8a]]
- r155 · Raw 1227–1234 · PDF page 172 · book page 150 · b04 · [[#Evidence r155|evidence]] for [[#^a-5ec1d47a9a8a|a-5ec1d47a9a8a]] [[#^a-0285637094b1|a-0285637094b1]]
- r156 · Raw 1238–1242 · PDF page 172 · book page 150 · b05 · [[#Evidence r156|evidence]] for [[#^a-0285637094b1|a-0285637094b1]]
- r157 · Raw 1246–1252 · PDF page 172 · book page 150 · b06 · [[#Evidence r157|evidence]] for [[#^a-5ec1d47a9a8a|a-5ec1d47a9a8a]] [[#^a-0285637094b1|a-0285637094b1]]
- r158 · Raw 1256–1263 · PDF page 172 · book page 150 · b07 · [[#Evidence r158|evidence]] for [[#^a-a28ca38f11a1|a-a28ca38f11a1]] [[#^a-0285637094b1|a-0285637094b1]]
- r159 · Raw 1267–1271 · PDF page 172 · book page 150 · b08 · [[#Evidence r159|evidence]] for [[#^a-0285637094b1|a-0285637094b1]]
- r160 · Raw 1275–1286 · PDF page 172 · book page 150 · b09 · [[#Evidence r160|evidence]] for [[#^a-a28ca38f11a1|a-a28ca38f11a1]] [[#^a-0285637094b1|a-0285637094b1]]
- r161 · Raw 1290–1294 · PDF page 172 · book page 150 · b10 · [[#Evidence r161|evidence]] for [[#^a-a28ca38f11a1|a-a28ca38f11a1]] [[#^a-0285637094b1|a-0285637094b1]]
- r162 · Raw 1298–1300 · PDF page 172 · book page 150 · b11 · [[#Evidence r162|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r163 · Raw 1304–1307 · PDF page 172 · book page 150 · b12 · [[#Evidence r163|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r164 · Raw 1311–1311 · PDF page 172 · book page 150 · visual evidence · [[#Evidence r164|evidence]] for [[#^a-0285637094b1|a-0285637094b1]]
- r165 · Raw 1315–1318 · PDF page 173 · book page 151 · b01 · navigation · Running heading or folio retained at its original page.
- r166 · Raw 1322–1329 · PDF page 173 · book page 151 · b02 · [[#Evidence r166|evidence]] for [[#^a-5ec1d47a9a8a|a-5ec1d47a9a8a]] [[#^a-daa5fb232565|a-daa5fb232565]]
- r167 · Raw 1333–1338 · PDF page 173 · book page 151 · b03 · [[#Evidence r167|evidence]] for [[#^a-5ec1d47a9a8a|a-5ec1d47a9a8a]] [[#^a-daa5fb232565|a-daa5fb232565]]
- r168 · Raw 1342–1344 · PDF page 173 · book page 151 · b04 · [[#Evidence r168|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r169 · Raw 1348–1350 · PDF page 173 · book page 151 · b05 · [[#Evidence r169|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r170 · Raw 1354–1356 · PDF page 173 · book page 151 · b06 · [[#Evidence r170|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r171 · Raw 1360–1362 · PDF page 173 · book page 151 · b07 · [[#Evidence r171|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r172 · Raw 1366–1368 · PDF page 173 · book page 151 · b08 · [[#Evidence r172|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r173 · Raw 1372–1374 · PDF page 173 · book page 151 · b09 · [[#Evidence r173|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r174 · Raw 1378–1381 · PDF page 173 · book page 151 · b10 · [[#Evidence r174|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r175 · Raw 1385–1387 · PDF page 173 · book page 151 · b11 · [[#Evidence r175|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r176 · Raw 1391–1393 · PDF page 173 · book page 151 · b12 · [[#Evidence r176|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r177 · Raw 1397–1399 · PDF page 173 · book page 151 · b13 · [[#Evidence r177|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r178 · Raw 1403–1405 · PDF page 173 · book page 151 · b14 · [[#Evidence r178|evidence]] for [[#^a-daa5fb232565|a-daa5fb232565]]
- r179 · Raw 1409–1414 · PDF page 173 · book page 151 · b15 · [[#Evidence r179|evidence]] for [[#^a-5ec1d47a9a8a|a-5ec1d47a9a8a]] [[#^a-daa5fb232565|a-daa5fb232565]]
- r180 · Raw 1418–1420 · PDF page 173 · book page 151 · b16 · [[#Evidence r180|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r181 · Raw 1424–1427 · PDF page 173 · book page 151 · b17 · [[#Evidence r181|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r182 · Raw 1431–1436 · PDF page 173 · book page 151 · b18 · [[#Evidence r182|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r183 · Raw 1440–1442 · PDF page 173 · book page 151 · b19 · [[#Evidence r183|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r184 · Raw 1446–1450 · PDF page 173 · book page 151 · b20 · [[#Evidence r184|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r185 · Raw 1454–1456 · PDF page 173 · book page 151 · b21 · [[#Evidence r185|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r186 · Raw 1460–1463 · PDF page 173 · book page 151 · b22 · [[#Evidence r186|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r187 · Raw 1467–1469 · PDF page 173 · book page 151 · b23 · [[#Evidence r187|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r188 · Raw 1473–1487 · PDF page 173 · book page 151 · b24 · [[#Evidence r188|evidence]] for [[#^a-a6197811a747|a-a6197811a747]] [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r189 · Raw 1491–1491 · PDF page 173 · book page 151 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r190 · Raw 1495–1498 · PDF page 174 · book page 152 · b01 · navigation · Running heading or folio retained at its original page.
- r191 · Raw 1502–1505 · PDF page 174 · book page 152 · b02 · [[#Evidence r191|evidence]] for [[#^a-46bdb57e2585|a-46bdb57e2585]]
- r192 · Raw 1509–1513 · PDF page 174 · book page 152 · b03 · [[#Evidence r192|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]]
- r193 · Raw 1517–1522 · PDF page 174 · book page 152 · b04 · [[#Evidence r193|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]] [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r194 · Raw 1526–1528 · PDF page 174 · book page 152 · b05 · [[#Evidence r194|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r195 · Raw 1532–1534 · PDF page 174 · book page 152 · b06 · [[#Evidence r195|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r196 · Raw 1538–1540 · PDF page 174 · book page 152 · b07 · [[#Evidence r196|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r197 · Raw 1544–1546 · PDF page 174 · book page 152 · b08 · [[#Evidence r197|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r198 · Raw 1550–1552 · PDF page 174 · book page 152 · b09 · [[#Evidence r198|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r199 · Raw 1556–1558 · PDF page 174 · book page 152 · b10 · [[#Evidence r199|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r200 · Raw 1562–1565 · PDF page 174 · book page 152 · b11 · [[#Evidence r200|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r201 · Raw 1569–1571 · PDF page 174 · book page 152 · b12 · [[#Evidence r201|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r202 · Raw 1575–1592 · PDF page 174 · book page 152 · b13 · [[#Evidence r202|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]] [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r203 · Raw 1596–1598 · PDF page 174 · book page 152 · b14 · [[#Evidence r203|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r204 · Raw 1602–1605 · PDF page 174 · book page 152 · b15 · [[#Evidence r204|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r205 · Raw 1609–1611 · PDF page 174 · book page 152 · b16 · [[#Evidence r205|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r206 · Raw 1615–1618 · PDF page 174 · book page 152 · b17 · [[#Evidence r206|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r207 · Raw 1622–1633 · PDF page 174 · book page 152 · b18 · [[#Evidence r207|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]] [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r208 · Raw 1637–1637 · PDF page 174 · book page 152 · visual evidence · [[#Evidence r208|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r209 · Raw 1641–1644 · PDF page 175 · book page 153 · b01 · navigation · Running heading or folio retained at its original page.
- r210 · Raw 1648–1653 · PDF page 175 · book page 153 · b02 · [[#Evidence r210|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]] [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r211 · Raw 1657–1660 · PDF page 175 · book page 153 · b03 · [[#Evidence r211|evidence]] for [[#^a-6b3bbbee7834|a-6b3bbbee7834]]
- r212 · Raw 1664–1666 · PDF page 175 · book page 153 · b04 · [[#Evidence r212|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r213 · Raw 1670–1673 · PDF page 175 · book page 153 · b05 · [[#Evidence r213|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r214 · Raw 1677–1679 · PDF page 175 · book page 153 · b06 · [[#Evidence r214|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r215 · Raw 1683–1685 · PDF page 175 · book page 153 · b07 · [[#Evidence r215|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r216 · Raw 1689–1691 · PDF page 175 · book page 153 · b08 · [[#Evidence r216|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r217 · Raw 1695–1697 · PDF page 175 · book page 153 · b09 · [[#Evidence r217|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r218 · Raw 1701–1703 · PDF page 175 · book page 153 · b10 · [[#Evidence r218|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r219 · Raw 1707–1709 · PDF page 175 · book page 153 · b11 · [[#Evidence r219|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r220 · Raw 1713–1715 · PDF page 175 · book page 153 · b12 · [[#Evidence r220|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r221 · Raw 1719–1721 · PDF page 175 · book page 153 · b13 · [[#Evidence r221|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r222 · Raw 1725–1727 · PDF page 175 · book page 153 · b14 · [[#Evidence r222|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r223 · Raw 1731–1733 · PDF page 175 · book page 153 · b15 · [[#Evidence r223|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r224 · Raw 1737–1739 · PDF page 175 · book page 153 · b16 · [[#Evidence r224|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r225 · Raw 1743–1745 · PDF page 175 · book page 153 · b17 · [[#Evidence r225|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r226 · Raw 1749–1751 · PDF page 175 · book page 153 · b18 · [[#Evidence r226|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r227 · Raw 1755–1757 · PDF page 175 · book page 153 · b19 · [[#Evidence r227|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r228 · Raw 1761–1763 · PDF page 175 · book page 153 · b20 · [[#Evidence r228|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r229 · Raw 1767–1769 · PDF page 175 · book page 153 · b21 · [[#Evidence r229|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r230 · Raw 1773–1775 · PDF page 175 · book page 153 · b22 · [[#Evidence r230|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r231 · Raw 1779–1781 · PDF page 175 · book page 153 · b23 · [[#Evidence r231|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r232 · Raw 1785–1788 · PDF page 175 · book page 153 · b24 · [[#Evidence r232|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r233 · Raw 1792–1794 · PDF page 175 · book page 153 · b25 · [[#Evidence r233|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r234 · Raw 1798–1800 · PDF page 175 · book page 153 · b26 · [[#Evidence r234|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r235 · Raw 1804–1806 · PDF page 175 · book page 153 · b27 · [[#Evidence r235|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r236 · Raw 1810–1812 · PDF page 175 · book page 153 · b28 · [[#Evidence r236|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r237 · Raw 1816–1819 · PDF page 175 · book page 153 · b29 · [[#Evidence r237|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r238 · Raw 1823–1825 · PDF page 175 · book page 153 · b30 · [[#Evidence r238|evidence]] for [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r239 · Raw 1829–1833 · PDF page 175 · book page 153 · b31 · [[#Evidence r239|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]] [[#^a-a1c40ccc3ca1|a-a1c40ccc3ca1]]
- r240 · Raw 1837–1841 · PDF page 175 · book page 153 · b32 · [[#Evidence r240|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]] [[#^a-a9fb133a67af|a-a9fb133a67af]]
- r241 · Raw 1845–1847 · PDF page 175 · book page 153 · b33 · [[#Evidence r241|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r242 · Raw 1851–1853 · PDF page 175 · book page 153 · b34 · [[#Evidence r242|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r243 · Raw 1857–1859 · PDF page 175 · book page 153 · b35 · [[#Evidence r243|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r244 · Raw 1863–1865 · PDF page 175 · book page 153 · b36 · [[#Evidence r244|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r245 · Raw 1869–1871 · PDF page 175 · book page 153 · b37 · [[#Evidence r245|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r246 · Raw 1875–1878 · PDF page 175 · book page 153 · b38 · [[#Evidence r246|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r247 · Raw 1882–1885 · PDF page 175 · book page 153 · b39 · [[#Evidence r247|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r248 · Raw 1889–1892 · PDF page 175 · book page 153 · b40 · [[#Evidence r248|evidence]] for [[#^a-751d2ab28085|a-751d2ab28085]]
- r249 · Raw 1896–1896 · PDF page 175 · book page 153 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r250 · Raw 1900–1903 · PDF page 176 · book page 154 · b01 · navigation · Running heading or folio retained at its original page.
- r251 · Raw 1907–1909 · PDF page 176 · book page 154 · b02 · [[#Evidence r251|evidence]] for [[#^a-db1e18937b31|a-db1e18937b31]]
- r252 · Raw 1913–1918 · PDF page 176 · book page 154 · b03 · [[#Evidence r252|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]] [[#^a-db1e18937b31|a-db1e18937b31]]
- r253 · Raw 1922–1924 · PDF page 176 · book page 154 · b04 · [[#Evidence r253|evidence]] for [[#^a-db1e18937b31|a-db1e18937b31]]
- r254 · Raw 1928–1958 · PDF page 176 · book page 154 · b05 · [[#Evidence r254|evidence]] for [[#^a-6a630d3d6a39|a-6a630d3d6a39]] [[#^a-db1e18937b31|a-db1e18937b31]]
- r255 · Raw 1962–1968 · PDF page 176 · book page 154 · b06 · [[#Evidence r255|evidence]] for [[#^a-db1e18937b31|a-db1e18937b31]]
- r256 · Raw 1972–1979 · PDF page 176 · book page 154 · b07 · [[#Evidence r256|evidence]] for [[#^a-db1e18937b31|a-db1e18937b31]]
- r257 · Raw 1983–1986 · PDF page 176 · book page 154 · b08 · [[#Evidence r257|evidence]] for [[#^a-b924a13874c6|a-b924a13874c6]]
- r258 · Raw 1990–1997 · PDF page 176 · book page 154 · b09 · [[#Evidence r258|evidence]] for [[#^a-b924a13874c6|a-b924a13874c6]] [[#^a-996c093c2491|a-996c093c2491]]
- r259 · Raw 2001–2008 · PDF page 176 · book page 154 · b10 · [[#Evidence r259|evidence]] for [[#^a-d15714eb570e|a-d15714eb570e]] [[#^a-996c093c2491|a-996c093c2491]]
- r260 · Raw 2012–2012 · PDF page 176 · book page 154 · visual evidence · [[#Evidence r260|evidence]] for [[#^a-db1e18937b31|a-db1e18937b31]]
- r261 · Raw 2016–2019 · PDF page 177 · book page 155 · b01 · navigation · Running heading or folio retained at its original page.
- r262 · Raw 2023–2025 · PDF page 177 · book page 155 · b02 · [[#Evidence r262|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r263 · Raw 2029–2032 · PDF page 177 · book page 155 · b03 · [[#Evidence r263|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r264 · Raw 2036–2039 · PDF page 177 · book page 155 · b04 · [[#Evidence r264|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r265 · Raw 2043–2046 · PDF page 177 · book page 155 · b05 · [[#Evidence r265|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r266 · Raw 2050–2052 · PDF page 177 · book page 155 · b06 · [[#Evidence r266|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r267 · Raw 2056–2058 · PDF page 177 · book page 155 · b07 · [[#Evidence r267|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r268 · Raw 2062–2064 · PDF page 177 · book page 155 · b08 · [[#Evidence r268|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r269 · Raw 2068–2070 · PDF page 177 · book page 155 · b09 · [[#Evidence r269|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r270 · Raw 2074–2076 · PDF page 177 · book page 155 · b10 · [[#Evidence r270|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r271 · Raw 2080–2082 · PDF page 177 · book page 155 · b11 · [[#Evidence r271|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r272 · Raw 2086–2088 · PDF page 177 · book page 155 · b12 · [[#Evidence r272|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r273 · Raw 2092–2094 · PDF page 177 · book page 155 · b13 · [[#Evidence r273|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r274 · Raw 2098–2100 · PDF page 177 · book page 155 · b14 · [[#Evidence r274|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r275 · Raw 2104–2106 · PDF page 177 · book page 155 · b15 · [[#Evidence r275|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r276 · Raw 2110–2112 · PDF page 177 · book page 155 · b16 · [[#Evidence r276|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r277 · Raw 2116–2118 · PDF page 177 · book page 155 · b17 · [[#Evidence r277|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r278 · Raw 2122–2124 · PDF page 177 · book page 155 · b18 · [[#Evidence r278|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r279 · Raw 2128–2130 · PDF page 177 · book page 155 · b19 · [[#Evidence r279|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r280 · Raw 2134–2140 · PDF page 177 · book page 155 · b20 · [[#Evidence r280|evidence]] for [[#^a-b924a13874c6|a-b924a13874c6]] [[#^a-996c093c2491|a-996c093c2491]]
- r281 · Raw 2144–2151 · PDF page 177 · book page 155 · b21 · [[#Evidence r281|evidence]] for [[#^a-b924a13874c6|a-b924a13874c6]] [[#^a-5227d87fe265|a-5227d87fe265]] [[#^a-996c093c2491|a-996c093c2491]]
- r282 · Raw 2155–2158 · PDF page 177 · book page 155 · b22 · [[#Evidence r282|evidence]] for [[#^a-d15714eb570e|a-d15714eb570e]] [[#^a-996c093c2491|a-996c093c2491]]
- r283 · Raw 2162–2164 · PDF page 177 · book page 155 · b23 · [[#Evidence r283|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r284 · Raw 2168–2170 · PDF page 177 · book page 155 · b24 · [[#Evidence r284|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r285 · Raw 2174–2176 · PDF page 177 · book page 155 · b25 · [[#Evidence r285|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r286 · Raw 2180–2182 · PDF page 177 · book page 155 · b26 · [[#Evidence r286|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r287 · Raw 2186–2188 · PDF page 177 · book page 155 · b27 · [[#Evidence r287|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r288 · Raw 2192–2194 · PDF page 177 · book page 155 · b28 · [[#Evidence r288|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r289 · Raw 2198–2200 · PDF page 177 · book page 155 · b29 · [[#Evidence r289|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r290 · Raw 2204–2206 · PDF page 177 · book page 155 · b30 · [[#Evidence r290|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r291 · Raw 2210–2212 · PDF page 177 · book page 155 · b31 · [[#Evidence r291|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r292 · Raw 2216–2218 · PDF page 177 · book page 155 · b32 · [[#Evidence r292|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r293 · Raw 2222–2224 · PDF page 177 · book page 155 · b33 · [[#Evidence r293|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r294 · Raw 2228–2232 · PDF page 177 · book page 155 · b34 · [[#Evidence r294|evidence]] for [[#^a-5227d87fe265|a-5227d87fe265]] [[#^a-996c093c2491|a-996c093c2491]]
- r295 · Raw 2236–2238 · PDF page 177 · book page 155 · b35 · [[#Evidence r295|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r296 · Raw 2242–2244 · PDF page 177 · book page 155 · b36 · [[#Evidence r296|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r297 · Raw 2248–2250 · PDF page 177 · book page 155 · b37 · [[#Evidence r297|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r298 · Raw 2254–2256 · PDF page 177 · book page 155 · b38 · [[#Evidence r298|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r299 · Raw 2260–2262 · PDF page 177 · book page 155 · b39 · [[#Evidence r299|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r300 · Raw 2266–2268 · PDF page 177 · book page 155 · b40 · [[#Evidence r300|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r301 · Raw 2272–2275 · PDF page 177 · book page 155 · b41 · [[#Evidence r301|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r302 · Raw 2279–2279 · PDF page 177 · book page 155 · visual evidence · [[#Evidence r302|evidence]] for [[#^a-996c093c2491|a-996c093c2491]]
- r303 · Raw 2283–2286 · PDF page 178 · book page 156 · b01 · navigation · Running heading or folio retained at its original page.
- r304 · Raw 2290–2299 · PDF page 178 · book page 156 · b02 · [[#Evidence r304|evidence]] for [[#^a-5227d87fe265|a-5227d87fe265]] [[#^a-996c093c2491|a-996c093c2491]]
- r305 · Raw 2303–2305 · PDF page 178 · book page 156 · b03 · [[#Evidence r305|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r306 · Raw 2309–2315 · PDF page 178 · book page 156 · b04 · [[#Evidence r306|evidence]] for [[#^a-5227d87fe265|a-5227d87fe265]] [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r307 · Raw 2319–2321 · PDF page 178 · book page 156 · b05 · [[#Evidence r307|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r308 · Raw 2325–2346 · PDF page 178 · book page 156 · b06 · [[#Evidence r308|evidence]] for [[#^a-5227d87fe265|a-5227d87fe265]] [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r309 · Raw 2350–2354 · PDF page 178 · book page 156 · b07 · [[#Evidence r309|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r310 · Raw 2358–2360 · PDF page 178 · book page 156 · b08 · [[#Evidence r310|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r311 · Raw 2364–2366 · PDF page 178 · book page 156 · b09 · [[#Evidence r311|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r312 · Raw 2370–2391 · PDF page 178 · book page 156 · b10 · [[#Evidence r312|evidence]] for [[#^a-d15714eb570e|a-d15714eb570e]] [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r313 · Raw 2395–2397 · PDF page 178 · book page 156 · b11 · [[#Evidence r313|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r314 · Raw 2401–2403 · PDF page 178 · book page 156 · b12 · [[#Evidence r314|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r315 · Raw 2407–2409 · PDF page 178 · book page 156 · b13 · [[#Evidence r315|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r316 · Raw 2413–2420 · PDF page 178 · book page 156 · b14 · [[#Evidence r316|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r317 · Raw 2424–2424 · PDF page 178 · book page 156 · visual evidence · [[#Evidence r317|evidence]] for [[#^a-f1ded1c874ae|a-f1ded1c874ae]]
- r318 · Raw 2428–2431 · PDF page 179 · book page 157 · b01 · navigation · Running heading or folio retained at its original page.
- r319 · Raw 2435–2438 · PDF page 179 · book page 157 · b02 · [[#Evidence r319|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]]
- r320 · Raw 2442–2447 · PDF page 179 · book page 157 · b03 · [[#Evidence r320|evidence]] for [[#^a-fd3782148b5a|a-fd3782148b5a]] [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r321 · Raw 2451–2453 · PDF page 179 · book page 157 · b04 · [[#Evidence r321|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r322 · Raw 2457–2459 · PDF page 179 · book page 157 · b05 · [[#Evidence r322|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r323 · Raw 2463–2465 · PDF page 179 · book page 157 · b06 · [[#Evidence r323|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r324 · Raw 2469–2471 · PDF page 179 · book page 157 · b07 · [[#Evidence r324|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r325 · Raw 2475–2483 · PDF page 179 · book page 157 · b08 · [[#Evidence r325|evidence]] for [[#^a-e3ea8ea39cae|a-e3ea8ea39cae]] [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r326 · Raw 2487–2489 · PDF page 179 · book page 157 · b09 · [[#Evidence r326|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r327 · Raw 2493–2495 · PDF page 179 · book page 157 · b10 · [[#Evidence r327|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r328 · Raw 2499–2501 · PDF page 179 · book page 157 · b11 · [[#Evidence r328|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r329 · Raw 2505–2507 · PDF page 179 · book page 157 · b12 · [[#Evidence r329|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r330 · Raw 2511–2513 · PDF page 179 · book page 157 · b13 · [[#Evidence r330|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r331 · Raw 2517–2519 · PDF page 179 · book page 157 · b14 · [[#Evidence r331|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r332 · Raw 2523–2534 · PDF page 179 · book page 157 · b15 · [[#Evidence r332|evidence]] for [[#^a-e3ea8ea39cae|a-e3ea8ea39cae]] [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r333 · Raw 2538–2540 · PDF page 179 · book page 157 · b16 · [[#Evidence r333|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r334 · Raw 2544–2547 · PDF page 179 · book page 157 · b17 · [[#Evidence r334|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r335 · Raw 2551–2553 · PDF page 179 · book page 157 · b18 · [[#Evidence r335|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r336 · Raw 2557–2568 · PDF page 179 · book page 157 · b19 · [[#Evidence r336|evidence]] for [[#^a-a6197811a747|a-a6197811a747]] [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r337 · Raw 2572–2572 · PDF page 179 · book page 157 · visual evidence · [[#Evidence r337|evidence]] for [[#^a-56eb5c9db6b8|a-56eb5c9db6b8]]
- r338 · Raw 2576–2579 · PDF page 180 · book page 158 · b01 · navigation · Running heading or folio retained at its original page.
- r339 · Raw 2583–2585 · PDF page 180 · book page 158 · b02 · navigation · Chapter or section heading.
- r340 · Raw 2589–2597 · PDF page 180 · book page 158 · b03 · [[#Evidence r340|evidence]] for [[#^a-db8d0eeac64b|a-db8d0eeac64b]]
- r341 · Raw 2601–2606 · PDF page 180 · book page 158 · b04 · [[#Evidence r341|evidence]] for [[#^a-db8d0eeac64b|a-db8d0eeac64b]]
- r342 · Raw 2610–2615 · PDF page 180 · book page 158 · b05 · [[#Evidence r342|evidence]] for [[#^a-db8d0eeac64b|a-db8d0eeac64b]]
- r343 · Raw 2619–2622 · PDF page 180 · book page 158 · b06 · [[#Evidence r343|evidence]] for [[#^a-db8d0eeac64b|a-db8d0eeac64b]]
- r344 · Raw 2626–2630 · PDF page 180 · book page 158 · b07 · [[#Evidence r344|evidence]] for [[#^a-db8d0eeac64b|a-db8d0eeac64b]]
- r345 · Raw 2634–2634 · PDF page 180 · book page 158 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- s01 · Structured 3–3 · n-step Bootstrapping · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · n-step Bootstrapping · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 163 · book page 141 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=163|PDF page 163]]

> ````text
> Chapter 7
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 163 · book page 141 · b03 · lines 17–25 · [[AI Engineer - Attachments/RLbook2020.pdf#page=163|PDF page 163]]

> ````text
> In this chapter we unify the Monte Carlo (MC) methods and the one-step temporal-
> di↵erence (TD) methods presented in the previous two chapters. Neither MC methods nor
> one-step TD methods are always the best. In this chapter we present n-step TD methods
> that generalize both methods so that one can shift from one to the other smoothly as
> needed to meet the demands of a particular task. n-step methods span a spectrum with
> MC methods at one end and one-step TD methods at the other. The best methods are
> often intermediate between the two extremes.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 163 · book page 141 · b04 · lines 29–39 · [[AI Engineer - Attachments/RLbook2020.pdf#page=163|PDF page 163]]

> ````text
> Another way of looking at the beneﬁts of n-step methods is that they free you from
> the tyranny of the time step. With one-step TD methods the same time step determines
> how often the action can be changed and the time interval over which bootstrapping
> is done. In many applications one wants to be able to update the action very fast to
> take into account anything that has changed, but bootstrapping works best if it is over a
> length of time in which a signiﬁcant and recognizable state change has occurred. With
> one-step TD methods, these time intervals are the same, and so a compromise must be
> made. n-step methods enable bootstrapping to occur over multiple steps, freeing us from
> the tyranny of the single time step.
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 163 · book page 141 · b05 · lines 43–50 · [[AI Engineer - Attachments/RLbook2020.pdf#page=163|PDF page 163]]

> ````text
> The idea of n-step methods is usually used as an introduction to the algorithmic
> idea of eligibility traces (Chapter 12), which enable bootstrapping over multiple time
> intervals simultaneously. Here we instead consider the n-step bootstrapping idea on its
> own, postponing the treatment of eligibility-trace mechanisms until later. This allows us
> to separate the issues better, dealing with as many of them as possible in the simpler
> n-step setting.
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 163 · book page 141 · b06 · lines 54–59 · [[AI Engineer - Attachments/RLbook2020.pdf#page=163|PDF page 163]]

> ````text
> As usual, we ﬁrst consider the prediction problem and then the control problem. That
> is, we ﬁrst consider how n-step methods can help in predicting returns as a function of
> state for a ﬁxed policy (i.e., in estimating v⇡). Then we extend the ideas to action values
> and control methods.
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b02 · lines 70–73 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> 7.1
> n-step TD Prediction
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b03 · lines 77–79 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> What is the space of methods lying between Monte Carlo and TD methods? Consider
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b04 · lines 83–95 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> estimating v⇡from sample episodes generated using ⇡. Monte Carlo methods perform
> an update for each state based on the entire sequence of observed rewards from that
> state until the end of the episode. The update of one-step TD methods, on the other
> hand, is based on just the one next reward, bootstrapping from the value of the state
> one step later as a proxy for the remaining rewards. One kind of intermediate method,
> then, would perform an update based on an intermediate number of rewards: more than
> one, but less than all of them until termination. For example, a two-step update would
> be based on the ﬁrst two rewards and the estimated value of the state two steps later.
> Similarly, we could have three-step updates, four-step updates, and so on. Figure 7.1
> shows the backup diagrams of the spectrum of n-step updates for v⇡, with the one-step
> TD update on the left and the up-until-termination Monte Carlo update on the right.
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b05 · lines 99–102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> ∞-step TD
> and Monte Carlo
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b06 · lines 106–112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> 1-step TD
> and TD(0)
> 2-step TD
> 3-step TD
> n-step TD
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b07 · lines 116–118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> · · ·
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b08 · lines 122–124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> · · ·
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b09 · lines 128–130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> · · ·
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b10 · lines 134–136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> · · ·
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b11 · lines 140–143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> Figure 7.1: The backup diagrams of n-step methods. These methods form a spectrum ranging
> from one-step TD methods to Monte Carlo methods.
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b12 · lines 147–153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> The methods that use n-step updates are still TD methods because they still change
> an earlier estimate based on how it di↵ers from a later estimate. Now the later estimate
> is not one step later, but n steps later. Methods in which the temporal di↵erence extends
> over n steps are called n-step TD methods. The TD methods introduced in the previous
> chapter all used one-step updates, which is why we called them one-step TD methods.
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · b13 · lines 157–161 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> ````text
> More formally, consider the update of the estimated value of state St as a result of the
> state–reward sequence, St, Rt+1, St+1, Rt+2, . . . , RT , ST (omitting the actions). We know
> that in Monte Carlo updates the estimate of v⇡(St) is updated in the direction of the
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 164 · book page 142 · visual evidence · lines 165–165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=164|PDF page 164]]

> Page inventory records 0 embedded image placements and 166 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=164|View original page]]

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b02 · lines 176–178 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> complete return:
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b03 · lines 182–184 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Gt .= Rt+1 + γRt+2 + γ2Rt+3 + · · · + γT −t−1RT ,
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b04 · lines 188–193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> where T is the last time step of the episode. Let us call this quantity the target of the
> update. Whereas in Monte Carlo updates the target is the return, in one-step updates
> the target is the ﬁrst reward plus the discounted estimated value of the next state, which
> we call the one-step return:
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b05 · lines 197–199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Gt:t+1 .= Rt+1 + γVt(St+1),
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b06 · lines 203–210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> where Vt : S ! R here is the estimate at time t of v⇡. The subscripts on Gt:t+1 indicate
> that it is a truncated return for time t using rewards up until time t+1, with the discounted
> estimate γVt(St+1) taking the place of the other terms γRt+2 + γ2Rt+3 + · · · + γT −t−1RT
> of the full return, as discussed in the previous chapter. Our point now is that this idea
> makes just as much sense after two steps as it does after one. The target for a two-step
> update is the two-step return:
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b07 · lines 214–216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Gt:t+2 .= Rt+1 + γRt+2 + γ2Vt+1(St+2),
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b08 · lines 220–223 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> where now γ2Vt+1(St+2) corrects for the absence of the terms γ2Rt+3 + γ3Rt+4 + · · · +
> γT −t−1RT . Similarly, the target for an arbitrary n-step update is the n-step return:
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b09 · lines 227–230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Gt:t+n .= Rt+1 + γRt+2 + · · · + γn−1Rt+n + γnVt+n−1(St+n),
> (7.1)
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b10 · lines 234–240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> for all n, t such that n ≥1 and 0 t < T −n. All n-step returns can be considered
> approximations to the full return, truncated after n steps and then corrected for the
> remaining missing terms by Vt+n−1(St+n). If t + n ≥T (if the n-step return extends
> to or beyond termination), then all the missing terms are taken as zero, and the n-step
> return deﬁned to be equal to the ordinary full return (Gt:t+n .= Gt if t + n ≥T).
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b11 · lines 244–250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Note that n-step returns for n > 1 involve future rewards and states that are not
> available at the time of transition from t to t + 1. No real algorithm can use the n-step
> return until after it has seen Rt+n and computed Vt+n−1. The ﬁrst time these are
> available is t + n. The natural state-value learning algorithm for using n-step returns is
> thus
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b12 · lines 254–256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Vt+n(St) .= Vt+n−1(St) + ↵
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b13 · lines 260–264 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> ,
> 0 t < T,
> (7.2)
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b14 · lines 268–270 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Gt:t+n −Vt+n−1(St)
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b15 · lines 274–276 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> ⇥
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b16 · lines 280–282 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> ⇤
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b17 · lines 286–289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> while the values of all other states remain unchanged: Vt+n(s) = Vt+n−1(s), for all s6=St.
> We call this algorithm n-step TD. Note that no changes at all are made during the ﬁrst
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b18 · lines 293–297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> n −1 steps of each episode. To make up for that, an equal number of additional updates
> are made at the end of the episode, after termination and before starting the next episode.
> Complete pseudocode is given in the box on the next page.
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b19 · lines 301–303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Exercise 7.1 In Chapter 6 we noted that the Monte Carlo error can be written as the
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b20 · lines 307–312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> sum of TD errors (6.6) if the value estimates don’t change from step to step. Show that
> the n-step error used in (7.2) can also be written as a sum of TD errors (again if the
> value estimates don’t change) generalizing the earlier result.
> ⇤
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b21 · lines 316–318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> Exercise 7.2 (programming) With an n-step method, the value estimates do change from
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · b22 · lines 322–324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> ````text
> step to step, so an algorithm that used the sum of TD errors (see previous exercise) in
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 165 · book page 143 · visual evidence · lines 328–328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=165|PDF page 165]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=165|View original page]]

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b02 · lines 339–341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> n-step TD for estimating V ⇡v⇡
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b03 · lines 345–350 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> Input: a policy ⇡
> Algorithm parameters: step size ↵2 (0, 1], a positive integer n
> Initialize V (s) arbitrarily, for all s 2 S
> All store and access operations (for St and Rt) can take their index mod n + 1
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b04 · lines 354–356 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> Loop for each episode:
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b05 · lines 360–379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> Initialize and store S0 6= terminal
> T 1
> Loop for t = 0, 1, 2, . . . :
> |
> If t < T, then:
> |
> Take an action according to ⇡(·|St)
> |
> Observe and store the next reward as Rt+1 and the next state as St+1
> |
> If St+1 is terminal, then T t + 1
> |
> ⌧ t −n + 1
> (⌧is the time whose state’s estimate is being updated)
> |
> If ⌧≥0:
> |
> G Pmin(⌧+n,T )
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b06 · lines 383–392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> i=⌧+1
> γi−⌧−1Ri
> |
> If ⌧+ n < T, then: G G + γnV (S⌧+n)
> (G⌧:⌧+n)
> |
> V (S⌧) V (S⌧) + ↵[G −V (S⌧)]
> Until ⌧= T −1
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b07 · lines 396–405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> place of the error in (7.2) would actually be a slightly di↵erent algorithm. Would it be a
> better algorithm or a worse one? Devise and program a small experiment to answer this
> question empirically.
> ⇤
> The n-step return uses the value function Vt+n−1 to correct for the missing rewards
> beyond Rt+n. An important property of n-step returns is that their expectation is
> guaranteed to be a better estimate of v⇡than Vt+n−1 is, in a worst-state sense. That is,
> the worst error of the expected n-step return is guaranteed to be less than or equal to γn
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b08 · lines 409–411 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> times the worst error under Vt+n−1:
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b09 · lines 415–417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> max
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b10 · lines 421–423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> s
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b11 · lines 427–431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> 444E⇡[Gt:t+n|St =s] −v⇡(s)
> 444 γn max
> s
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b12 · lines 435–439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> 444Vt+n−1(s) −v⇡(s)
> 444,
> (7.3)
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b13 · lines 443–449 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> for all n ≥1. This is called the error reduction property of n-step returns. Because of the
> error reduction property, one can show formally that all n-step TD methods converge to
> the correct predictions under appropriate technical conditions. The n-step TD methods
> thus form a family of sound methods, with one-step TD methods and Monte Carlo
> methods as extreme members.
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · b14 · lines 453–461 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> ````text
> Example 7.1: n-step TD Methods on the Random Walk
> Consider using n-step
> TD methods on the 5-state random walk task described in Example 6.2 (page 125).
> Suppose the ﬁrst episode progressed directly from the center state, C, to the right,
> through D and E, and then terminated on the right with a return of 1. Recall that the
> estimated values of all the states started at an intermediate value, V (s) = 0.5. As a result
> of this experience, a one-step method would change only the estimate for the last state,
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 166 · book page 144 · visual evidence · lines 465–465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=166|PDF page 166]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=166|View original page]]

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b02 · lines 476–482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> V (E), which would be incremented toward 1, the observed return. A two-step method,
> on the other hand, would increment the values of the two states preceding termination:
> V (D) and V (E) both would be incremented toward 1. A three-step method, or any n-step
> method for n > 2, would increment the values of all three of the visited states toward 1,
> all by the same amount.
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b03 · lines 486–498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> Which value of n is better? Figure 7.2 shows the results of a simple empirical test for
> a larger random walk process, with 19 states instead of 5 (and with a −1 outcome on the
> left, all values initialized to 0), which we use as a running example in this chapter. Results
> are shown for n-step TD methods with a range of values for n and ↵. The performance
> measure for each parameter setting, shown on the vertical axis, is the square-root of
> the average squared error between the predictions at the end of the episode for the 19
> states and their true values, then averaged over the ﬁrst 10 episodes and 100 repetitions
> of the whole experiment (the same sets of walks were used for all parameter settings).
> Note that methods with an intermediate value of n worked best. This illustrates how
> the generalization of TD and Monte Carlo methods to n-step methods can potentially
> perform better than either of the two extreme methods.
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b04 · lines 502–509 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> n=32
> n=64
> 128
> 512
> 256
> 0.55
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b05 · lines 513–515 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> 0.5
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b06 · lines 519–521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> 0.45
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b07 · lines 525–527 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> 0.4
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b08 · lines 531–535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> Average
> RMS error
> over 19 states
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b09 · lines 539–541 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> and ﬁrst 10 
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b10 · lines 545–547 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> n=32
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b11 · lines 551–553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> 0.35
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b12 · lines 557–560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> episodes
> n=1
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b13 · lines 564–566 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> n=16
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b14 · lines 570–572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> 0.3
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b15 · lines 576–580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> n=2
> n=4
> n=8
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b16 · lines 584–586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> 0.25
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b17 · lines 590–597 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b18 · lines 601–603 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> ↵
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b19 · lines 607–610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> Figure 7.2: Performance of n-step TD methods as a function of ↵, for various values of n, on
> a 19-state random walk task (Example 7.1).
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b20 · lines 614–616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> Exercise 7.3 Why do you think a larger random walk task (19 states instead of 5) was
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b21 · lines 620–625 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> used in the examples of this chapter? Would a smaller walk have shifted the advantage
> to a di↵erent value of n? How about the change in left-side outcome from 0 to −1 made
> in the larger walk? Do you think that made any di↵erence in the best value of n?
> ⇤
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · b23 · lines 636–639 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> ````text
> How can n-step methods be used not just for prediction, but for control? In this section
> we show how n-step methods can be combined with Sarsa in a straightforward way to
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 167 · book page 145 · visual evidence · lines 643–643 · [[AI Engineer - Attachments/RLbook2020.pdf#page=167|PDF page 167]]

> Page inventory records 1 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=167|View original page]]

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b02 · lines 654–658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> produce an on-policy TD control method. The n-step version of Sarsa we call n-step
> Sarsa, and the original version presented in the previous chapter we henceforth call
> one-step Sarsa, or Sarsa(0).
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b03 · lines 662–668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> The main idea is to simply switch states for actions (state–action pairs) and then use
> an "-greedy policy. The backup diagrams for n-step Sarsa (shown in Figure 7.3), like
> those of n-step TD (Figure 7.1), are strings of alternating states and actions, except that
> the Sarsa ones all start and end with an action rather a state. We redeﬁne n-step returns
> (update targets) in terms of estimated action values:
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b04 · lines 672–674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> Gt:t+n .= Rt+1+γRt+2+· · ·+γn−1Rt+n+γnQt+n−1(St+n, At+n), n ≥1, 0 t < T −n,
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b05 · lines 678–680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> (7.4)
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b06 · lines 684–686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> with Gt:t+n .= Gt if t + n ≥T. The natural algorithm is then
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b07 · lines 690–693 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> Qt+n(St, At) .= Qt+n−1(St, At) + ↵[Gt:t+n −Qt+n−1(St, At)] ,
> 0 t < T, (7.5)
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b08 · lines 697–702 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> while the values of all other states remain unchanged: Qt+n(s, a) = Qt+n−1(s, a), for all
> s, a such that s 6= St or a 6= At. This is the algorithm we call n-step Sarsa. Pseudocode
> is shown in the box on the next page, and an example of why it can speed up learning
> compared to one-step methods is given in Figure 7.4.
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b09 · lines 706–712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> 1-step Sarsa
> aka Sarsa(0)
> 2-step Sarsa
> 3-step Sarsa
> n-step Sarsa
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b10 · lines 716–719 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> n-step 
> Expected Sarsa
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b11 · lines 723–726 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> ∞-step Sarsa
> aka Monte Carlo
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · b12 · lines 730–736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> ````text
> Figure 7.3: The backup diagrams for the spectrum of n-step methods for state–action values.
> They range from the one-step update of Sarsa(0) to the up-until-termination update of the
> Monte Carlo method. In between are the n-step updates, based on n steps of real rewards and
> the estimated value of the nth next state–action pair, all appropriately discounted. On the far
> right is the backup diagram for n-step Expected Sarsa.
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 168 · book page 146 · visual evidence · lines 740–740 · [[AI Engineer - Attachments/RLbook2020.pdf#page=168|PDF page 168]]

> Page inventory records 0 embedded image placements and 219 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=168|View original page]]

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b02 · lines 751–753 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> n-step Sarsa for estimating Q ⇡q⇤or q⇡
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b03 · lines 757–762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> Initialize Q(s, a) arbitrarily, for all s 2 S, a 2 A
> Initialize ⇡to be "-greedy with respect to Q, or to a ﬁxed given policy
> Algorithm parameters: step size ↵2 (0, 1], small " > 0, a positive integer n
> All store and access operations (for St, At, and Rt) can take their index mod n + 1
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b04 · lines 766–768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> Loop for each episode:
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b05 · lines 772–798 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> Initialize and store S0 6= terminal
> Select and store an action A0 ⇠⇡(·|S0)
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
> Select and store an action At+1 ⇠⇡(·|St+1)
> |
> ⌧ t −n + 1
> (⌧is the time whose estimate is being updated)
> |
> If ⌧≥0:
> |
> G Pmin(⌧+n,T )
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b06 · lines 802–813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> i=⌧+1
> γi−⌧−1Ri
> |
> If ⌧+ n < T, then G G + γnQ(S⌧+n, A⌧+n)
> (G⌧:⌧+n)
> |
> Q(S⌧, A⌧) Q(S⌧, A⌧) + ↵[G −Q(S⌧, A⌧)]
> |
> If ⇡is being learned, then ensure that ⇡(·|S⌧) is "-greedy wrt Q
> Until ⌧= T −1
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b07 · lines 817–819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> Action values increased
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b08 · lines 823–825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> Action values increased
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b09 · lines 829–831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> Path taken
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b10 · lines 835–837 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> by one-step Sarsa
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b11 · lines 841–843 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
>  by 10-step Sarsa
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b12 · lines 847–851 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> G
> G
> G
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · b13 · lines 855–864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> ````text
> Figure 7.4: Gridworld example of the speedup of policy learning due to the use of n-step
> methods. The ﬁrst panel shows the path taken by an agent in a single episode, ending at a
> location of high reward, marked by the G. In this example the values were all initially 0, and all
> rewards were zero except for a positive reward at G. The arrows in the other two panels show
> which action values were strengthened as a result of this path by one-step and n-step Sarsa
> methods. The one-step method strengthens only the last action of the sequence of actions that
> led to the high reward, whereas the n-step method strengthens the last n actions of the sequence,
> so that much more is learned from the one episode.
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 169 · book page 147 · visual evidence · lines 868–868 · [[AI Engineer - Attachments/RLbook2020.pdf#page=169|PDF page 169]]

> Page inventory records 0 embedded image placements and 93 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=169|View original page]]

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b02 · lines 879–881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> Exercise 7.4 Prove that the n-step return of Sarsa (7.4) can be written exactly in terms
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b03 · lines 885–887 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> of a novel TD error, as
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b04 · lines 891–893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> Gt:t+n = Qt−1(St, At)+
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b05 · lines 897–899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> γk−t [Rk+1 + γQk(Sk+1, Ak+1) −Qk−1(Sk, Ak)] .
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b06 · lines 903–905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> k=t
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b07 · lines 909–912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> min(t+n,T )−1
> X
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b08 · lines 916–918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> (7.6)
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b09 · lines 922–930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> ⇤
> What about Expected Sarsa? The backup diagram for the n-step version of Expected
> Sarsa is shown on the far right in Figure 7.3. It consists of a linear string of sample
> actions and states, just as in n-step Sarsa, except that its last element is a branch over
> all action possibilities weighted, as always, by their probability under ⇡. This algorithm
> can be described by the same equation as n-step Sarsa (above) except with the n-step
> return redeﬁned as
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b10 · lines 934–938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> Gt:t+n .= Rt+1 + · · · + γn−1Rt+n + γn ¯Vt+n−1(St+n),
> t + n < T,
> (7.7)
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b11 · lines 942–944 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> (with Gt:t+n .=Gt for t + n ≥T) where ¯Vt(s) is the expected approximate value of state s,
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b12 · lines 948–950 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> using the estimated action values at time t, under the target policy:
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b13 · lines 954–956 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> ¯Vt(s) .=
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b14 · lines 960–964 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> ⇡(a|s)Qt(s, a),
> for all s 2 S.
> (7.8)
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b15 · lines 968–970 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> a
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b16 · lines 974–976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> X
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b17 · lines 980–984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> Expected approximate values are used in developing many of the action-value methods
> in the rest of this book. If s is terminal, then its expected approximate value is deﬁned
> to be 0.
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b18 · lines 988–991 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> 7.3
> n-step O↵-policy Learning
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b19 · lines 995–1002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> Recall that o↵-policy learning is learning the value function for one policy, ⇡, while
> following another policy, b. Often, ⇡is the greedy policy for the current action-value-
> function estimate, and b is a more exploratory policy, perhaps "-greedy. In order to
> use the data from b we must take into account the di↵erence between the two policies,
> using their relative probability of taking the actions that were taken (see Section 5.5). In
> n-step methods, returns are constructed over n steps, so we are interested in the relative
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b20 · lines 1006–1009 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> probability of just those n actions. For example, to make a simple o↵-policy version of
> n-step TD, the update for time t (actually made at time t + n) can simply be weighted
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b21 · lines 1013–1015 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> by ⇢t:t+n−1:
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b22 · lines 1019–1023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> Vt+n(St) .= Vt+n−1(St) + ↵⇢t:t+n−1 [Gt:t+n −Vt+n−1(St)] ,
> 0 t < T,
> (7.9)
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b23 · lines 1027–1030 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> where ⇢t:t+n−1, called the importance sampling ratio, is the relative probability under
> the two policies of taking the n actions from At to At+n−1 (cf. Eq. 5.3):
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b24 · lines 1034–1036 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> ⇡(Ak|Sk)
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b25 · lines 1040–1042 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> ⇢t:h .=
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b26 · lines 1046–1048 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> k=t
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b27 · lines 1052–1055 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> b(Ak|Sk) .
> (7.10)
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · b28 · lines 1059–1062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> ````text
> min(h,T −1)
> Y
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 170 · book page 148 · visual evidence · lines 1066–1066 · [[AI Engineer - Attachments/RLbook2020.pdf#page=170|PDF page 170]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=170|View original page]]

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b02 · lines 1077–1089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> For example, if any one of the actions would never be taken by ⇡(i.e., ⇡(Ak|Sk) = 0) then
> the n-step return should be given zero weight and be totally ignored. On the other hand,
> if by chance an action is taken that ⇡would take with much greater probability than b
> does, then this will increase the weight that would otherwise be given to the return. This
> makes sense because that action is characteristic of ⇡(and therefore we want to learn
> about it) but is selected only rarely by b and thus rarely appears in the data. To make
> up for this we have to over-weight it when it does occur. Note that if the two policies
> are actually the same (the on-policy case) then the importance sampling ratio is always
> 1. Thus our new update (7.9) generalizes and can completely replace our earlier n-step
> TD update. Similarly, our previous n-step Sarsa update can be completely replaced by a
> simple o↵-policy form:
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b03 · lines 1093–1096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> Qt+n(St, At) .= Qt+n−1(St, At) + ↵⇢t+1:t+n [Gt:t+n −Qt+n−1(St, At)] ,
> (7.11)
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b04 · lines 1100–1106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> for 0 t < T. Note that the importance sampling ratio here starts and ends one step
> later than for n-step TD (7.9). This is because here we are updating a state–action
> pair. We do not have to care how likely we were to select the action; now that we have
> selected it we want to learn fully from what happens, with importance sampling only for
> subsequent actions. Pseudocode for the full algorithm is shown in the box below.
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b05 · lines 1110–1112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> O↵-policy n-step Sarsa for estimating Q ⇡q⇤or q⇡
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b06 · lines 1116–1122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> Input: an arbitrary behavior policy b such that b(a|s) > 0, for all s 2 S, a 2 A
> Initialize Q(s, a) arbitrarily, for all s 2 S, a 2 A
> Initialize ⇡to be greedy with respect to Q, or as a ﬁxed given policy
> Algorithm parameters: step size ↵2 (0, 1], a positive integer n
> All store and access operations (for St, At, and Rt) can take their index mod n + 1
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b07 · lines 1126–1128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> Loop for each episode:
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b08 · lines 1132–1134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> ⇡(Ai|Si)
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b09 · lines 1138–1140 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> i=⌧+1
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b10 · lines 1144–1170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> Initialize and store S0 6= terminal
> Select and store an action A0 ⇠b(·|S0)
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
> Select and store an action At+1 ⇠b(·|St+1)
> |
> ⌧ t −n + 1
> (⌧is the time whose estimate is being updated)
> |
> If ⌧≥0:
> |
> ⇢ Qmin(⌧+n,T −1)
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b11 · lines 1174–1179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> b(Ai|Si)
> (⇢⌧+1:⌧+n)
> |
> G Pmin(⌧+n,T )
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · b12 · lines 1183–1194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> ````text
> i=⌧+1
> γi−⌧−1Ri
> |
> If ⌧+ n < T, then: G G + γnQ(S⌧+n, A⌧+n)
> (G⌧:⌧+n)
> |
> Q(S⌧, A⌧) Q(S⌧, A⌧) + ↵⇢[G −Q(S⌧, A⌧)]
> |
> If ⇡is being learned, then ensure that ⇡(·|S⌧) is greedy wrt Q
> Until ⌧= T −1
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 171 · book page 149 · visual evidence · lines 1198–1198 · [[AI Engineer - Attachments/RLbook2020.pdf#page=171|PDF page 171]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=171|View original page]]

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b02 · lines 1209–1216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> The o↵-policy version of n-step Expected Sarsa would use the same update as above
> for n-step Sarsa except that the importance sampling ratio would have one less factor in
> it. That is, the above equation would use ⇢t+1:t+n−1 instead of ⇢t+1:t+n, and of course
> it would use the Expected Sarsa version of the n-step return (7.7). This is because in
> Expected Sarsa all possible actions are taken into account in the last state; the one
> actually taken has no e↵ect and does not have to be corrected for.
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b03 · lines 1220–1223 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> 7.4
> *Per-decision Methods with Control Variates
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b04 · lines 1227–1234 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> The multi-step o↵-policy methods presented in the previous section are simple and
> conceptually clear, but are probably not the most eﬃcient. A more sophisticated approach
> would use per-decision importance sampling ideas such as were introduced in Section 5.9.
> To understand this approach, ﬁrst note that the ordinary n-step return (7.1), like all
> returns, can be written recursively. For the n steps ending at horizon h, the n-step return
> can be written
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b05 · lines 1238–1242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> Gt:h = Rt+1 + γGt+1:h,
> t < h < T,
> (7.12)
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b06 · lines 1246–1252 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> where Gh:h .= Vh−1(Sh). (Recall that this return is used at time h, previously denoted
> t + n.) Now consider the e↵ect of following a behavior policy b that is not the same
> as the target policy ⇡. All of the resulting experience, including the ﬁrst reward Rt+1
> and the next state St+1, must be weighted by the importance sampling ratio for time t,
> ⇢t = ⇡(At|St)
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b07 · lines 1256–1263 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> b(At|St) . One might be tempted to simply weight the righthand side of the above
> equation, but one can do better. Suppose the action at time t would never be selected by
> ⇡, so that ⇢t is zero. Then a simple weighting would result in the n-step return being
> zero, which could result in high variance when it was used as a target. Instead, in this
> more sophisticated approach, one uses an alternate, o↵-policy deﬁnition of the n-step
> return ending at horizon h, as
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b08 · lines 1267–1271 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> Gt:h .= ⇢t (Rt+1 + γGt+1:h) + (1 −⇢t)Vh−1(St),
> t < h < T,
> (7.13)
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b09 · lines 1275–1286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> where again Gh:h .= Vh−1(Sh). In this approach, if ⇢t is zero, then instead of the target
> being zero and causing the estimate to shrink, the target is the same as the estimate and
> causes no change. The importance sampling ratio being zero means we should ignore the
> sample, so leaving the estimate unchanged seems appropriate. The second, additional
> term in (7.13) is called a control variate (for obscure reasons). Notice that the control
> variate does not change the expected update; the importance sampling ratio has expected
> value one (Section 5.9) and is uncorrelated with the estimate, so the expected value
> of the control variate is zero. Also note that the o↵-policy deﬁnition (7.13) is a strict
> generalization of the earlier on-policy deﬁnition of the n-step return (7.1), as the two are
> identical in the on-policy case, in which ⇢t is always 1.
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b10 · lines 1290–1294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> For a conventional n-step method, the learning rule to use in conjunction with (7.13)
> is the n-step TD update (7.2), which has no explicit importance sampling ratios other
> than those embedded in the return.
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b11 · lines 1298–1300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> Exercise 7.5 Write the pseudocode for the o↵-policy state-value prediction algorithm
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · b12 · lines 1304–1307 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> ````text
> described above.
> ⇤
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 172 · book page 150 · visual evidence · lines 1311–1311 · [[AI Engineer - Attachments/RLbook2020.pdf#page=172|PDF page 172]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=172|View original page]]

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b02 · lines 1322–1329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> For action values, the o↵-policy deﬁnition of the n-step return is a little di↵erent
> because the ﬁrst action does not play a role in the importance sampling. That ﬁrst action
> is the one being learned; it does not matter if it was unlikely or even impossible under the
> target policy—it has been taken and now full unit weight must be given to the reward
> and state that follows it. Importance sampling will apply only to the actions that follow
> it.
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b03 · lines 1333–1338 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> First note that for action values the n-step on-policy return ending at horizon h,
> expectation form (7.7), can be written recursively just as in (7.12), except that for action
> values the recursion ends with Gh:h .= ¯Vh−1(Sh) as in (7.8). An o↵-policy form with
> control variates is
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b04 · lines 1342–1344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> ,
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b05 · lines 1348–1350 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> Gt:h .= Rt+1 + γ
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b06 · lines 1354–1356 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> ⇢t+1Gt+1:h + ¯Vh−1(St+1) −⇢t+1Qh−1(St+1, At+1)
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b07 · lines 1360–1362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> ⇣
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b08 · lines 1366–1368 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> ⌘
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b09 · lines 1372–1374 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> = Rt+1 + γ⇢t+1
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b10 · lines 1378–1381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> + γ ¯Vh−1(St+1),
> t < h T.
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b11 · lines 1385–1387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> Gt+1:h −Qh−1(St+1, At+1)
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b12 · lines 1391–1393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> (7.14)
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b13 · lines 1397–1399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> ⇣
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b14 · lines 1403–1405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> ⌘
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b15 · lines 1409–1414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> If h < T, then the recursion ends with Gh:h
> .= Qh−1(Sh, Ah), whereas, if h ≥T,
> the recursion ends with and GT −1:h .= RT . The resultant prediction algorithm (after
> combining with (7.5)) is analogous to Expected Sarsa.
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b16 · lines 1418–1420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> Exercise 7.6 Prove that the control variate in the above equations does not change the
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b17 · lines 1424–1427 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> expected value of the return.
> ⇤
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b18 · lines 1431–1436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> ⇤Exercise 7.7 Write the pseudocode for the o↵-policy action-value prediction algorithm
> described immediately above. Pay particular attention to the termination conditions for
> the recursion upon hitting the horizon or the end of episode.
> ⇤
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b19 · lines 1440–1442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> Exercise 7.8 Show that the general (o↵-policy) version of the n-step return (7.13) can
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b20 · lines 1446–1450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> still be written exactly and compactly as the sum of state-based TD errors (6.5) if the
> approximate state value function does not change.
> ⇤
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b21 · lines 1454–1456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> Exercise 7.9 Repeat the above exercise for the action version of the o↵-policy n-step
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b22 · lines 1460–1463 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> return (7.14) and the Expected Sarsa TD error (the quantity in brackets in Equation 6.9).
> ⇤
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b23 · lines 1467–1469 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> Exercise 7.10 (programming) Devise a small o↵-policy prediction problem and use it to
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 173 · book page 151 · b24 · lines 1473–1487 · [[AI Engineer - Attachments/RLbook2020.pdf#page=173|PDF page 173]]

> ````text
> show that the o↵-policy learning algorithm using (7.13) and (7.2) is more data eﬃcient
> than the simpler algorithm using (7.1) and (7.9).
> ⇤
> The importance sampling that we have used in this section, the previous section, and
> in Chapter 5, enables sound o↵-policy learning, but also results in high variance updates,
> forcing the use of a small step-size parameter and thereby causing learning to be slow. It
> is probably inevitable that o↵-policy training is slower than on-policy training—after all,
> the data is less relevant to what is being learned. However, it is probably also true that
> these methods can be improved on. The control variates are one way of reducing the
> variance. Another is to rapidly adapt the step sizes to the observed variance, as in the
> Autostep method (Mahmood, Sutton, Degris and Pilarski, 2012). Yet another promising
> approach is the invariant updates of Karampatziakis and Langford (2010) as extended
> to TD by Tian (in preparation). The usage technique of Mahmood (2017; Mahmood
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b02 · lines 1502–1505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> and Sutton, 2015) may also be part of the solution. In the next section we consider an
> o↵-policy learning method that does not use importance sampling.
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b03 · lines 1509–1513 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> 7.5
> O↵-policy Learning Without Importance Sampling:
> The n-step Tree Backup Algorithm
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b04 · lines 1517–1522 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> Is o↵-policy learning possible without importance sampling? Q-learning and Expected
> Sarsa from Chapter 6 do this for the one-step case, but is there a corresponding multi-step
> algorithm? In this section we present just such an n-step method, called the tree-backup
> algorithm.
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b05 · lines 1526–1528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> St, At
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b06 · lines 1532–1534 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> Rt+1
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b07 · lines 1538–1540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> St+1
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b08 · lines 1544–1546 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> At+1
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b09 · lines 1550–1552 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> Rt+2
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b10 · lines 1556–1558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> St+2
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b11 · lines 1562–1565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> At+2
> Rt+3
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b12 · lines 1569–1571 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> St+3
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b13 · lines 1575–1592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> The idea of the algorithm is suggested by the 3-step tree-backup backup
> diagram shown to the right. Down the central spine and labeled in the
> diagram are three sample states and rewards, and two sample actions.
> These are the random variables representing the events occurring after the
> initial state–action pair St, At. Hanging o↵to the sides of each state are
> the actions that were not selected. (For the last state, all the actions are
> considered to have not (yet) been selected.) Because we have no sample
> data for the unselected actions, we bootstrap and use the estimates of
> their values in forming the target for the update. This slightly extends the
> idea of a backup diagram. So far we have always updated the estimated
> value of the node at the top of the diagram toward a target combining
> the rewards along the way (appropriately discounted) and the estimated
> values of the nodes at the bottom. In the tree-backup update, the target
> includes all these things plus the estimated values of the dangling action
> nodes hanging o↵the sides, at all levels. This is why it is called a tree-
> backup update; it is an update from the entire tree of estimated action
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b14 · lines 1596–1598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> values.
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b15 · lines 1602–1605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> the 3-step
> tree-backup
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b16 · lines 1609–1611 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> update
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b17 · lines 1615–1618 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> More precisely, the update is from the estimated action values of the
> leaf nodes of the tree. The action nodes in the interior, corresponding to
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · b18 · lines 1622–1633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> ````text
> the actual actions taken, do not participate. Each leaf node contributes to the target
> with a weight proportional to its probability of occurring under the target policy ⇡. Thus
> each ﬁrst-level action a contributes with a weight of ⇡(a|St+1), except that the action
> actually taken, At+1, does not contribute at all. Its probability, ⇡(At+1|St+1), is used
> to weight all the second-level action values. Thus, each non-selected second-level action
> a0 contributes with weight ⇡(At+1|St+1)⇡(a0|St+2). Each third-level action contributes
> with weight ⇡(At+1|St+1)⇡(At+2|St+2)⇡(a00|St+3), and so on. It is as if each arrow to an
> action node in the diagram is weighted by the action’s probability of being selected under
> the target policy and, if there is a tree below the action, then that weight applies to all
> the leaf nodes in the tree.
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 174 · book page 152 · visual evidence · lines 1637–1637 · [[AI Engineer - Attachments/RLbook2020.pdf#page=174|PDF page 174]]

> Page inventory records 0 embedded image placements and 65 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=174|View original page]]

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b02 · lines 1648–1653 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> We can think of the 3-step tree-backup update as consisting of 6 half-steps, alternating
> between sample half-steps from an action to a subsequent state, and expected half-steps
> considering from that state all possible actions with their probabilities of occurring under
> the policy.
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b03 · lines 1657–1660 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Now let us develop the detailed equations for the n-step tree-backup algorithm. The
> one-step return (target) is the same as that of Expected Sarsa,
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b04 · lines 1664–1666 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Gt:t+1 .= Rt+1 + γ
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b05 · lines 1670–1673 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> ⇡(a|St+1)Qt(St+1, a),
> (7.15)
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b06 · lines 1677–1679 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> a
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b07 · lines 1683–1685 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> X
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b08 · lines 1689–1691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> for t < T −1, and the two-step tree-backup return is
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b09 · lines 1695–1697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Gt:t+2 .= Rt+1 + γ
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b10 · lines 1701–1703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> ⇡(a|St+1)Qt+1(St+1, a)
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b11 · lines 1707–1709 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> a6=At+1
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b12 · lines 1713–1715 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> X
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b13 · lines 1719–1721 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Rt+2 + γ
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b14 · lines 1725–1727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> + γ⇡(At+1|St+1)
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b15 · lines 1731–1733 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> ⇡(a|St+2)Qt+1(St+2, a)
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b16 · lines 1737–1739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> a
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b17 · lines 1743–1745 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> ⇣
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b18 · lines 1749–1751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> ⌘
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b19 · lines 1755–1757 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> X
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b20 · lines 1761–1763 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> = Rt+1 + γ
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b21 · lines 1767–1769 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> ⇡(a|St+1)Qt+1(St+1, a) + γ⇡(At+1|St+1)Gt+1:t+2,
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b22 · lines 1773–1775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> a6=At+1
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b23 · lines 1779–1781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> X
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b24 · lines 1785–1788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> for t < T −2. The latter form suggests the general recursive deﬁnition of the tree-backup
> n-step return:
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b25 · lines 1792–1794 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Gt:t+n .= Rt+1 + γ
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b26 · lines 1798–1800 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> ⇡(a|St+1)Qt+n−1(St+1, a) + γ⇡(At+1|St+1)Gt+1:t+n, (7.16)
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b27 · lines 1804–1806 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> a6=At+1
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b28 · lines 1810–1812 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> X
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b29 · lines 1816–1819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> for t < T −1, n ≥2, with the n = 1 case handled by (7.15) except for GT −1:t+n .= RT .
> This target is then used with the usual action-value update rule from n-step Sarsa:
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b30 · lines 1823–1825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Qt+n(St, At) .= Qt+n−1(St, At) + ↵[Gt:t+n −Qt+n−1(St, At)] ,
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b31 · lines 1829–1833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> for 0 t < T, while the values of all other state–action pairs remain unchanged:
> Qt+n(s, a) = Qt+n−1(s, a), for all s, a such that s 6= St or a 6= At. Pseudocode for this
> algorithm is shown in the box on the next page.
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b32 · lines 1837–1841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Exercise 7.11
> Show that if the approximate action values are unchanging, then the
> tree-backup return (7.16) can be written as a sum of expectation-based TD errors:
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b33 · lines 1845–1847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> δk
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b34 · lines 1851–1853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> Gt:t+n = Q(St, At) +
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b35 · lines 1857–1859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> γ⇡(Ai|Si),
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b36 · lines 1863–1865 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> i=t+1
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b37 · lines 1869–1871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> k=t
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b38 · lines 1875–1878 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> min(t+n−1,T −1)
> X
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b39 · lines 1882–1885 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> k
> Y
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 175 · book page 153 · b40 · lines 1889–1892 · [[AI Engineer - Attachments/RLbook2020.pdf#page=175|PDF page 175]]

> ````text
> where δt .= Rt+1 + γ ¯Vt(St+1) −Q(St, At) and ¯Vt is given by (7.8).
> ⇤
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b02 · lines 1907–1909 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> n-step Tree Backup for estimating Q ⇡q⇤or q⇡
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b03 · lines 1913–1918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> Initialize Q(s, a) arbitrarily, for all s 2 S, a 2 A
> Initialize ⇡to be greedy with respect to Q, or as a ﬁxed given policy
> Algorithm parameters: step size ↵2 (0, 1], a positive integer n
> All store and access operations can take their index mod n + 1
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b04 · lines 1922–1924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> Loop for each episode:
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b05 · lines 1928–1958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> Initialize and store S0 6= terminal
> Choose an action A0 arbitrarily as a function of S0; Store A0
> T 1
> Loop for t = 0, 1, 2, . . . :
> |
> If t < T:
> |
> Take action At; observe and store the next reward and state as Rt+1, St+1
> |
> If St+1 is terminal:
> |
> T t + 1
> |
> else:
> |
> Choose an action At+1 arbitrarily as a function of St+1; Store At+1
> |
> ⌧ t + 1 −n
> (⌧is the time whose estimate is being updated)
> |
> If ⌧≥0:
> |
> If t + 1 ≥T:
> |
> G RT
> |
> else
> |
> G Rt+1 + γ P
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b06 · lines 1962–1968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> a ⇡(a|St+1)Q(St+1, a)
> |
> Loop for k = min(t, T −1) down through ⌧+ 1:
> |
> G Rk + γ P
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b07 · lines 1972–1979 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> a6=Ak ⇡(a|Sk)Q(Sk, a) + γ⇡(Ak|Sk)G
> |
> Q(S⌧, A⌧) Q(S⌧, A⌧) + ↵[G −Q(S⌧, A⌧)]
> |
> If ⇡is being learned, then ensure that ⇡(·|S⌧) is greedy wrt Q
> Until ⌧= T −1
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b08 · lines 1983–1986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> 7.6
> *A Unifying Algorithm: n-step Q(σ)
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b09 · lines 1990–1997 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> So far in this chapter we have considered three di↵erent kinds of action-value algorithms,
> corresponding to the ﬁrst three backup diagrams shown in Figure 7.5. n-step Sarsa has
> all sample transitions, the tree-backup algorithm has all state-to-action transitions fully
> branched without sampling, and n-step Expected Sarsa has all sample transitions except
> for the last state-to-action one, which is fully branched with an expected value. To what
> extent can these algorithms be uniﬁed?
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · b10 · lines 2001–2008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> ````text
> One idea for uniﬁcation is suggested by the fourth backup diagram in Figure 7.5. This
> is the idea that one might decide on a step-by-step basis whether one wanted to take the
> action as a sample, as in Sarsa, or consider the expectation over all actions instead, as in
> the tree-backup update. Then, if one chose always to sample, one would obtain Sarsa,
> whereas if one chose never to sample, one would get the tree-backup algorithm. Expected
> Sarsa would be the case where one chose to sample for all steps except for the last one.
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 176 · book page 154 · visual evidence · lines 2012–2012 · [[AI Engineer - Attachments/RLbook2020.pdf#page=176|PDF page 176]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=176|View original page]]

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b02 · lines 2023–2025 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> 4-step
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b03 · lines 2029–2032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> 4-step
> Sarsa
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b04 · lines 2036–2039 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> 4-step
> Tree backup
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b05 · lines 2043–2046 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> 4-step
> Expected Sarsa
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b06 · lines 2050–2052 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
>  Q(σ)
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b07 · lines 2056–2058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> σ = 1
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b08 · lines 2062–2064 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b09 · lines 2068–2070 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b10 · lines 2074–2076 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b11 · lines 2080–2082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> σ = 0
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b12 · lines 2086–2088 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b13 · lines 2092–2094 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b14 · lines 2098–2100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> σ = 1
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b15 · lines 2104–2106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b16 · lines 2110–2112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b17 · lines 2116–2118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b18 · lines 2122–2124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> σ = 0
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b19 · lines 2128–2130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇢
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b20 · lines 2134–2140 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> Figure 7.5: The backup diagrams of the three kinds of n-step action-value updates considered
> so far in this chapter (4-step case) plus the backup diagram of a fourth kind of update that uniﬁes
> them all. The label ‘⇢’ indicates half transitions on which importance sampling is required in the
> o↵-policy case. The fourth kind of update uniﬁes all the others by choosing on a state-by-state
> basis whether to sample (σt = 1) or not (σt = 0).
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b21 · lines 2144–2151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> And of course there would be many other possibilities, as suggested by the last diagram
> in the ﬁgure. To increase the possibilities even further we can consider a continuous
> variation between sampling and expectation. Let σt 2 [0, 1] denote the degree of sampling
> on step t, with σ = 1 denoting full sampling and σ = 0 denoting a pure expectation with
> no sampling. The random variable σt might be set as a function of the state, action, or
> state–action pair at time t. We call this proposed new algorithm n-step Q(σ).
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b22 · lines 2155–2158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> Now let us develop the equations of n-step Q(σ). First we write the tree-backup
> n-step return (7.16) in terms of the horizon h = t + n and then in terms of the expected
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b23 · lines 2162–2164 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> approximate value ¯V (7.8):
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b24 · lines 2168–2170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> Gt:h = Rt+1 + γ
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b25 · lines 2174–2176 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇡(a|St+1)Qh−1(St+1, a) + γ⇡(At+1|St+1)Gt+1:h
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b26 · lines 2180–2182 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> a6=At+1
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b27 · lines 2186–2188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> X
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b28 · lines 2192–2194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> = Rt+1 + γ ¯Vh−1(St+1) −γ⇡(At+1|St+1)Qh−1(St+1, At+1) + γ⇡(At+1|St+1)Gt+1:h
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b29 · lines 2198–2200 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> + γ ¯Vh−1(St+1),
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b30 · lines 2204–2206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> = Rt+1 + γ⇡(At+1|St+1)
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b31 · lines 2210–2212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> Gt+1:h −Qh−1(St+1, At+1)
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b32 · lines 2216–2218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇣
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b33 · lines 2222–2224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⌘
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b34 · lines 2228–2232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> after which it is exactly like the n-step return for Sarsa with control variates (7.14) except
> with the action probability ⇡(At+1|St+1) substituted for the importance-sampling ratio
> ⇢t+1. For Q(σ), we slide linearly between these two cases:
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b35 · lines 2236–2238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> Gt:h .= Rt+1 + γ
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b36 · lines 2242–2244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> σt+1⇢t+1 + (1 −σt+1)⇡(At+1|St+1)
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b37 · lines 2248–2250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> Gt+1:h −Qh−1(St+1, At+1)
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b38 · lines 2254–2256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⇣
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b39 · lines 2260–2262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⌘⇣
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b40 · lines 2266–2268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> ⌘
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · b41 · lines 2272–2275 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> ````text
> + γ ¯Vh−1(St+1),
> (7.17)
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 177 · book page 155 · visual evidence · lines 2279–2279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=177|PDF page 177]]

> Page inventory records 0 embedded image placements and 264 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=177|View original page]]

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b02 · lines 2290–2299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> for t < h T.
> The recursion ends with Gh:h
> .= Qh−1(Sh, Ah) if h < T, or with
> GT −1:T
> .= RT if h = T.
> Then we use the earlier update for n-step Sarsa without
> importance-sampling ratios (7.5) instead of (7.11), because now the ratios are incorporated
> in the n-step return. A complete algorithm is given in the box.
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b03 · lines 2303–2305 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> O↵-policy n-step Q(σ) for estimating Q ⇡q⇤or q⇡
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b04 · lines 2309–2315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> Input: an arbitrary behavior policy b such that b(a|s) > 0, for all s 2 S, a 2 A
> Initialize Q(s, a) arbitrarily, for all s 2 S, a 2 A
> Initialize ⇡to be greedy with respect to Q, or else it is a ﬁxed given policy
> Algorithm parameters: step size ↵2 (0, 1], a positive integer n
> All store and access operations can take their index mod n + 1
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b05 · lines 2319–2321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> Loop for each episode:
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b06 · lines 2325–2346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> Initialize and store S0 6= terminal
> Choose and store an action A0 ⇠b(·|S0)
> T 1
> Loop for t = 0, 1, 2, . . . :
> |
> If t < T:
> |
> Take action At; observe and store the next reward and state as Rt+1, St+1
> |
> If St+1 is terminal:
> |
> T t + 1
> |
> else:
> |
> Choose and store an action At+1 ⇠b(·|St+1)
> |
> Select and store σt+1
> |
> Store ⇡(At+1|St+1)
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b07 · lines 2350–2354 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> a ⇡(a|Sk)Q(Sk, a)
> |
> G Rk + γ
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b08 · lines 2358–2360 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> σk⇢k + (1 −σk)⇡(Ak|Sk)
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b09 · lines 2364–2366 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> G −Q(Sk, Ak)
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b10 · lines 2370–2391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> b(At+1|St+1) as ⇢t+1
> |
> ⌧ t −n + 1
> (⌧is the time whose estimate is being updated)
> |
> If ⌧≥0:
> |
> If t + 1 < T:
> |
> G Q(St+1, At+1)
> |
> Loop for k = min(t + 1, T) down through ⌧+ 1:
> |
> if k = T:
> |
> G RT
> |
> else:
> |
> ¯V P
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b11 · lines 2395–2397 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> #
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b12 · lines 2401–2403 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> $#
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b13 · lines 2407–2409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> $
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · b14 · lines 2413–2420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> ````text
> + γ ¯V
> |
> Q(S⌧, A⌧) Q(S⌧, A⌧) + ↵[G −Q(S⌧, A⌧)]
> |
> If ⇡is being learned, then ensure that ⇡(·|S⌧) is greedy wrt Q
> Until ⌧= T −1
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 178 · book page 156 · visual evidence · lines 2424–2424 · [[AI Engineer - Attachments/RLbook2020.pdf#page=178|PDF page 178]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=178|View original page]]

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b02 · lines 2435–2438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> 7.7
> Summary
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b03 · lines 2442–2447 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> In this chapter we have developed a range of temporal-di↵erence learning methods that lie
> in between the one-step TD methods of the previous chapter and the Monte Carlo methods
> of the chapter before. Methods that involve an intermediate amount of bootstrapping
> are important because they will typically perform better than either extreme.
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b04 · lines 2451–2453 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> ⇢
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b05 · lines 2457–2459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> σ=1
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b06 · lines 2463–2465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> ⇢
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b07 · lines 2469–2471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> ⇢
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b08 · lines 2475–2483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> Our focus in this chapter has been on n-step methods, which
> look ahead to the next n rewards, states, and actions. The two
> 4-step backup diagrams to the right together summarize most of the
> methods introduced. The state-value update shown is for n-step
> TD with importance sampling, and the action-value update is for
> n-step Q(σ), which generalizes Expected Sarsa and Q-learning. All
> n-step methods involve a delay of n time steps before updating,
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b09 · lines 2487–2489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> σ=0
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b10 · lines 2493–2495 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> ⇢
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b11 · lines 2499–2501 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> σ=1
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b12 · lines 2505–2507 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> ⇢
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b13 · lines 2511–2513 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> ⇢
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b14 · lines 2517–2519 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> σ=0
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b15 · lines 2523–2534 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> as only then are all the required future events known. A further
> drawback is that they involve more computation per time step
> than previous methods. Compared to one-step methods, n-step
> methods also require more memory to record the states, actions,
> rewards, and sometimes other variables over the last n time steps.
> Eventually, in Chapter 12, we will see how multi-step TD methods
> can be implemented with minimal memory and computational
> complexity using eligibility traces, but there will always be some
> additional computation beyond one-step methods. Such costs can
> be well worth paying to escape the tyranny of the single time step.
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b16 · lines 2538–2540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> 4-step
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b17 · lines 2544–2547 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> 4-step
> TD
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b18 · lines 2551–2553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
>  Q(σ)
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · b19 · lines 2557–2568 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> ````text
> Although n-step methods are more complex than those using
> eligibility traces, they have the great beneﬁt of being conceptually
> clear. We have sought to take advantage of this by developing two
> approaches to o↵-policy learning in the n-step case. One, based on
> importance sampling is conceptually simple but can be of high variance. If the target and
> behavior policies are very di↵erent it probably needs some new algorithmic ideas before
> it can be eﬃcient and practical. The other, based on tree-backup updates, is the natural
> extension of Q-learning to the multi-step case with stochastic target policies. It involves
> no importance sampling but, again if the target and behavior policies are substantially
> di↵erent, the bootstrapping may span only a few steps even if n is large.
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 179 · book page 157 · visual evidence · lines 2572–2572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=179|PDF page 179]]

> Page inventory records 0 embedded image placements and 120 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=179|View original page]]

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 180 · book page 158 · b03 · lines 2589–2597 · [[AI Engineer - Attachments/RLbook2020.pdf#page=180|PDF page 180]]

> ````text
> The notion of n-step returns is due to Watkins (1989), who also ﬁrst discussed their error
> reduction property. n-step algorithms were explored in the ﬁrst edition of this book,
> in which they were treated as of conceptual interest, but not feasible in practice. The
> work of Cichosz (1995) and particularly van Seijen (2016) showed that they are actually
> completely practical algorithms. Given this, and their conceptual clarity and simplicity,
> we have chosen to highlight them here in the second edition. In particular, we now
> postpone all discussion of the backward view and of eligibility traces until Chapter 12.
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 180 · book page 158 · b04 · lines 2601–2606 · [[AI Engineer - Attachments/RLbook2020.pdf#page=180|PDF page 180]]

> ````text
> 7.1–2
> The results in the random walk examples were made for this text based on work
> of Sutton (1988) and Singh and Sutton (1996). The use of backup diagrams to
> describe these and other algorithms in this chapter is new.
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 180 · book page 158 · b05 · lines 2610–2615 · [[AI Engineer - Attachments/RLbook2020.pdf#page=180|PDF page 180]]

> ````text
> 7.3–5
> The developments in these sections are based on the work of Precup, Sutton,
> and Singh (2000), Precup, Sutton, and Dasgupta (2001), and Sutton, Mahmood,
> Precup, and van Hasselt (2014).
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 180 · book page 158 · b06 · lines 2619–2622 · [[AI Engineer - Attachments/RLbook2020.pdf#page=180|PDF page 180]]

> ````text
> The tree-backup algorithm is due to Precup, Sutton, and Singh (2000), but the
> presentation of it here is new.
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH07 n-step Bootstrapping|Source note]] · PDF page 180 · book page 158 · b07 · lines 2626–2630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=180|PDF page 180]]

> ````text
> 7.6
> The Q(σ) algorithm is new to this text, but closely related algorithms have been
> explored further by De Asis, Hernandez-Garcia, Holland, and Sutton (2017).
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch07",
  "raw": "Sutton and Barto — RLbook — CH07 n-step Bootstrapping.md",
  "title": "Sutton and Barto · n-step Bootstrapping (PDF 163–180)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 163,
    "last": 180
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-nstep-chapter": [
      "Sutton and Barto Chapter 7 on n-step bootstrapping",
      "artifact",
      "Unifies one-step TD and Monte Carlo via selectable backup horizons."
    ],
    "rl-n-step-return": [
      "n-step return",
      "artifact",
      "Sum of up to n observed rewards with a discounted estimate at the cutoff when the episode continues."
    ],
    "n-step-td": [
      "n-step TD prediction",
      "process",
      "Use an n-step sampled prefix and bootstrap only if the episode extends past the horizon."
    ],
    "nst-collect": [
      "Collect reward and state sequence",
      "step",
      "Sample policy actions and retain rewards and states through the required horizon or termination."
    ],
    "nst-target": [
      "Construct n-step return",
      "step",
      "Discount the observed rewards and add the later state-value estimate if the horizon precedes termination."
    ],
    "nst-update": [
      "Update the delayed state estimate",
      "step",
      "Move the value toward that target for the state n steps back."
    ],
    "n-step-sarsa": [
      "n-step Sarsa",
      "method",
      "Use n-step reward prefix and sampled successor action-value from the policy used for behavior."
    ],
    "n-step-expected-sarsa": [
      "n-step Expected Sarsa",
      "method",
      "Use sampled rewards and a terminal expectation over actions at the bootstrap state."
    ],
    "n-step-off-policy-ratio": [
      "n-step off-policy correction",
      "method",
      "Weight a multi-step update by target-to-behavior probabilities for sampled choices affecting the update."
    ],
    "n-step-control-variate": [
      "Per-decision n-step control variate",
      "method",
      "Recursively correct off-policy targets while centering on a bootstrap value to reduce variance."
    ],
    "n-step-tree-backup": [
      "n-step tree backup",
      "method",
      "Follow the sampled spine and weight off-spine action value leaves by the target policy without a full importance ratio."
    ],
    "q-sigma": [
      "n-step Q(σ)",
      "method",
      "Mix sampling and expectation at each decision within a multi-step target."
    ],
    "rlbook-nstep-random-walk": [
      "n-step TD random-walk comparison",
      "experiment",
      "Compares prediction error over step sizes and backup lengths in a 19-state task."
    ],
    "rl-nstep-error-reduction": [
      "n-step return error reduction",
      "rule",
      "The expected n-step target error contracts the largest state-value error by at most the discount raised to n."
    ],
    "rlbook-nstep-exercises": [
      "n-step bootstrapping exercises",
      "task",
      "Derivations and experiments for n-step prediction and control."
    ],
    "rlbook-nstep-history": [
      "n-step bootstrapping historical notes",
      "artifact",
      "Sources of the n-step return, examples, and off-policy algorithms."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-nstep-chapter",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "n-step-td",
      "subtype_of",
      "temporal-difference-learning",
      "definition",
      [
        "r03",
        "r04",
        "r08",
        "r10",
        "r17",
        "r18",
        "r19",
        "r319",
        "r320"
      ]
    ],
    [
      "n-step-td",
      "uses",
      "rl-n-step-return",
      "definition",
      [
        "r24",
        "r26",
        "r28",
        "r46",
        "r48",
        "r325",
        "r332"
      ]
    ],
    [
      "rl-n-step-return",
      "has_value",
      {
        "value": "G(t:t+n) = Σ_{k=0}^{n−1} γ^k R(t+k+1) + γ^n V(t+n−1,S(t+n))",
        "datatype": "math"
      },
      "definition",
      [
        "r26",
        "r28",
        "r48"
      ],
      {
        "condition": "When t+n<T; otherwise truncate rewards at termination and omit the bootstrap value."
      }
    ],
    [
      "rlbook-nstep-random-walk",
      "evaluates",
      "n-step-td",
      "reported",
      [
        "r57",
        "r60",
        "r61",
        "r77",
        "r78",
        "r79"
      ],
      {
        "scope": "The experiment varies horizon and step size. Intermediate horizons gave a useful trade-off in the plotted setup."
      }
    ],
    [
      "n-step-sarsa",
      "uses",
      "rl-n-step-return",
      "definition",
      [
        "r84",
        "r85",
        "r90",
        "r94",
        "r98",
        "r100",
        "r101",
        "r108"
      ]
    ],
    [
      "n-step-sarsa",
      "applies",
      "on-policy-rl",
      "definition",
      [
        "r84",
        "r85"
      ]
    ],
    [
      "n-step-expected-sarsa",
      "uses",
      "rl-n-step-return",
      "definition",
      [
        "r118",
        "r126",
        "r153"
      ]
    ],
    [
      "n-step-off-policy-ratio",
      "applies",
      "importance-sampling",
      "definition",
      [
        "r127",
        "r128",
        "r140",
        "r142",
        "r144"
      ],
      {
        "scope": "The action-value ratio excludes the action already conditioned on; Expected Sarsa omits the analytically averaged final action."
      }
    ],
    [
      "n-step-control-variate",
      "applies",
      "per-decision-importance-sampling",
      "description",
      [
        "r154",
        "r155",
        "r157",
        "r166",
        "r167",
        "r179"
      ]
    ],
    [
      "n-step-tree-backup",
      "applies",
      "off-policy-rl",
      "definition",
      [
        "r192",
        "r193",
        "r202",
        "r207",
        "r210",
        "r239",
        "r252",
        "r254"
      ],
      {
        "mechanism": "Back up sampled successors and the known action-policy probabilities of side branches; no full sampling ratio."
      }
    ],
    [
      "q-sigma",
      "supports",
      "n-step-tree-backup",
      "description",
      [
        "r257",
        "r258",
        "r280",
        "r281"
      ],
      {
        "condition": "All σ values set to zero gives the expectation end of the interpolation."
      }
    ],
    [
      "q-sigma",
      "supports",
      "n-step-sarsa",
      "description",
      [
        "r281",
        "r294",
        "r304",
        "r306",
        "r308"
      ],
      {
        "condition": "σ=1 gives sampling; off-policy formulation uses the book's corrected n-step return."
      }
    ],
    [
      "n-step-td",
      "has_step",
      "nst-collect",
      "description",
      [
        "r46",
        "r48"
      ]
    ],
    [
      "n-step-td",
      "has_step",
      "nst-target",
      "description",
      [
        "r26",
        "r28",
        "r48"
      ]
    ],
    [
      "n-step-td",
      "has_step",
      "nst-update",
      "description",
      [
        "r48"
      ]
    ],
    [
      "nst-collect",
      "precedes",
      "nst-target",
      "description",
      [
        "r48"
      ],
      {
        "workflow": "n-step-td"
      }
    ],
    [
      "nst-target",
      "precedes",
      "nst-update",
      "description",
      [
        "r48"
      ],
      {
        "workflow": "n-step-td"
      }
    ],
    [
      "nst-update",
      "repeats",
      "nst-collect",
      "description",
      [
        "r48"
      ],
      {
        "workflow": "n-step-td",
        "condition": "Continue simulation or drain outstanding episode updates after termination."
      }
    ],
    [
      "rl-n-step-return",
      "uses",
      "rl-return",
      "definition",
      [
        "r30",
        "r31"
      ],
      {
        "scope": "After n observed rewards, bootstrap once. At or after episode termination the target is the full episodic return with no excess terms."
      }
    ],
    [
      "n-step-td",
      "has_constraint",
      {
        "value": "First update waits n steps; the last delayed updates are flushed after an episode terminates.",
        "datatype": "text"
      },
      "description",
      [
        "r31",
        "r37",
        "r38"
      ]
    ],
    [
      "rl-n-step-return",
      "has_part",
      "rl-nstep-error-reduction",
      "description",
      [
        "r50",
        "r56"
      ]
    ],
    [
      "rl-nstep-error-reduction",
      "supports",
      "n-step-td",
      "description",
      [
        "r56"
      ],
      {
        "scope": "Under appropriate technical conditions n-step TD converges to correct predictions."
      }
    ],
    [
      "n-step-control-variate",
      "uses",
      "n-step-off-policy-ratio",
      "description",
      [
        "r158",
        "r160",
        "r161"
      ],
      {
        "case": "A zero ratio makes the target equal to the current estimate, cancelling the update.",
        "scope": "Correction is embedded in the return."
      }
    ],
    [
      "n-step-off-policy-ratio",
      "uses",
      "importance-sampling-coverage",
      "description",
      [
        "r129",
        "r132",
        "r188",
        "r336"
      ],
      {
        "limitation": "Ratios of joint actions can yield high variance and force small learning steps."
      }
    ],
    [
      "q-sigma",
      "compares",
      "n-step-tree-backup",
      "description",
      [
        "r259",
        "r282",
        "r312"
      ],
      {
        "role": "The expectation-based endpoint of the mix can be selected separately at each step."
      }
    ],
    [
      "rlbook-nstep-chapter",
      "has_value",
      {
        "value": "The backup family starts at one-step TD and extends through finite sampled prefixes to the full-episode Monte Carlo return. The diagram depicts how longer prefixes defer bootstrapping.",
        "datatype": "text"
      },
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r06",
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
        "r20"
      ],
      {
        "figure": "7.1"
      }
    ],
    [
      "rl-n-step-return",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ = Σᵢ₌₁ᵐ γ^{i−1}Rₜ₊ᵢ + 𝟙[t+n<T]γⁿVₜ₊ₙ₋₁(Sₜ₊ₙ), m=min(n,T−t)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r43"
      ],
      {
        "equation": "7.1",
        "checks": "One- and two-step examples, truncation at episode termination."
      }
    ],
    [
      "n-step-td",
      "has_value",
      {
        "value": "Vₜ₊ₙ(Sₜ) = Vₜ₊ₙ₋₁(Sₜ)+α[Gₜ:ₜ₊ₙ−Vₜ₊ₙ₋₁(Sₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r32",
        "r33",
        "r34",
        "r35",
        "r36",
        "r37",
        "r38"
      ],
      {
        "equation": "7.2",
        "timing": "Only the eligible state changes. Finish pending updates after termination."
      }
    ],
    [
      "n-step-td",
      "has_value",
      {
        "value": "Store states and rewards, optionally modulo n+1. At clock t update τ=t−n+1 if eligible. Sum rewards through min(τ+n,T) and add the bootstrap only for τ+n<T. Stop when τ=T−1.",
        "datatype": "text"
      },
      "description",
      [
        "r45",
        "r46",
        "r47",
        "r48",
        "r49",
        "r58"
      ],
      {
        "listing": "n-step TD"
      }
    ],
    [
      "rlbook-nstep-exercises",
      "has_value",
      {
        "value": "Express the n-step error through TD errors using fixed estimates. Then implement and compare using a time-varying sum of TD errors in place of the conventional n-step error.",
        "datatype": "text"
      },
      "description",
      [
        "r39",
        "r40",
        "r41",
        "r42",
        "r50"
      ],
      {
        "exercises": "7.1–7.2"
      }
    ],
    [
      "rl-nstep-error-reduction",
      "has_value",
      {
        "value": "maxₛ |Eπ[Gₜ:ₜ₊ₙ∣Sₜ=s]−vπ(s)| ≤ γⁿ maxₛ |Vₜ₊ₙ₋₁(s)−vπ(s)|",
        "datatype": "math"
      },
      "definition",
      [
        "r51",
        "r52",
        "r53",
        "r54",
        "r55",
        "r56"
      ],
      {
        "equation": "7.3"
      }
    ],
    [
      "rlbook-nstep-random-walk",
      "has_value",
      {
        "value": "On the first trajectory C→D→E→right termination, one-, two-, and three-step TD move the last one, two, and three values toward 1 respectively. Figure 7.2 uses 19 nonterminal states, left reward −1, right reward +1, zero initial estimates, 100 repetitions, and RMS error across the first ten episodes. Intermediate n gave the smallest error over the tested step sizes.",
        "datatype": "text"
      },
      "illustration",
      [
        "r57",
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
        "r72",
        "r73",
        "r74",
        "r75",
        "r76",
        "r77",
        "r82"
      ],
      {
        "example": "7.1",
        "figure": "7.2"
      }
    ],
    [
      "rlbook-nstep-exercises",
      "has_value",
      {
        "value": "Explain how walk length and changing the left terminal reward from 0 to −1 could affect the best n.",
        "datatype": "text"
      },
      "description",
      [
        "r78",
        "r79"
      ],
      {
        "exercise": "7.3"
      }
    ],
    [
      "n-step-sarsa",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ = Σᵢ₌₁ᵐ γ^{i−1}Rₜ₊ᵢ + 𝟙[t+n<T]γⁿQₜ₊ₙ₋₁(Sₜ₊ₙ,Aₜ₊ₙ); Q(Sₜ,Aₜ) ← Q(Sₜ,Aₜ)+α[Gₜ:ₜ₊ₙ−Q(Sₜ,Aₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r81",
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
        "r95"
      ],
      {
        "equations": "7.4–7.5",
        "figure": "7.3",
        "condition": "Sample actions on-policy for Sarsa. Expected Sarsa averages at the final branch."
      }
    ],
    [
      "n-step-sarsa",
      "has_value",
      {
        "value": "Choose and store successor actions while the episode runs. Update the eligible pair using the n-step target and, for control, make its policy ε-greedy. A positive terminal reward in Figure 7.4 strengthens one predecessor action for n=1 and the last n predecessor actions for n=10.",
        "datatype": "text"
      },
      "description",
      [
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
        "listing": "n-step Sarsa",
        "figure": "7.4"
      }
    ],
    [
      "rlbook-nstep-exercises",
      "has_value",
      {
        "value": "Prove the n-step return equals the initial Q estimate plus the discounted sum of the specified time-indexed action-value TD errors.",
        "datatype": "text"
      },
      "description",
      [
        "r111",
        "r112",
        "r113",
        "r114",
        "r115",
        "r116",
        "r117"
      ],
      {
        "exercise": "7.4",
        "equation": "7.6"
      }
    ],
    [
      "n-step-expected-sarsa",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ = Σᵢ₌₁ⁿ γ^{i−1}Rₜ₊ᵢ + γⁿV̄ₜ₊ₙ₋₁(Sₜ₊ₙ), V̄ₖ(s)=Σₐπ(a∣s)Qₖ(s,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r118",
        "r119",
        "r120",
        "r121",
        "r122",
        "r123",
        "r124",
        "r125",
        "r126"
      ],
      {
        "equations": "7.7–7.8",
        "terminal": "Use the complete return if horizon reaches termination."
      }
    ],
    [
      "n-step-off-policy-ratio",
      "has_value",
      {
        "value": "ρₜ:ₕ=∏ₖ₌ₜ^{min(h,T−1)}π(Aₖ∣Sₖ)/b(Aₖ∣Sₖ). Scale the n-step TD error by ρₜ:t+n−1 and the n-step Sarsa error by ρₜ₊₁:t+n.",
        "datatype": "math"
      },
      "definition",
      [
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
        "r140",
        "r141",
        "r142"
      ],
      {
        "equations": "7.9–7.11",
        "reason": "For action values the initial action is conditioned on and the bootstrap uses a sampled final action."
      }
    ],
    [
      "n-step-off-policy-ratio",
      "has_value",
      {
        "value": "Generate and store transitions under a covering b. At τ multiply α by the product of ratios for successor actions through the bootstrap or boundary. In Expected Sarsa the last action is averaged under π, so the last factor can be omitted.",
        "datatype": "text"
      },
      "description",
      [
        "r143",
        "r144",
        "r145",
        "r146",
        "r147",
        "r148",
        "r149",
        "r150",
        "r151",
        "r153"
      ],
      {
        "listing": "Off-policy n-step Sarsa"
      }
    ],
    [
      "n-step-control-variate",
      "has_value",
      {
        "value": "Gₜ:ₕ=ρₜ(Rₜ₊₁+γGₜ₊₁:ₕ)+(1−ρₜ)Vₕ₋₁(Sₜ); Gₕ:ₕ=Vₕ₋₁(Sₕ)",
        "datatype": "math"
      },
      "definition",
      [
        "r155",
        "r156",
        "r157",
        "r158",
        "r159",
        "r160",
        "r161",
        "r164"
      ],
      {
        "equations": "7.12–7.13",
        "reason": "The correction has zero mean under b and makes the update zero at a zero ratio rather than pushing the estimate toward zero."
      }
    ],
    [
      "n-step-control-variate",
      "has_value",
      {
        "value": "Gₜ:ₕ=Rₜ₊₁ + γ[ρₜ₊₁(Gₜ₊₁:ₕ−Qₕ₋₁(Sₜ₊₁,Aₜ₊₁)) + V̄ₕ₋₁(Sₜ₊₁)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r179"
      ],
      {
        "equation": "7.14",
        "boundary": "Bootstrap at h<T and take the last reward when the next state is terminal."
      }
    ],
    [
      "rlbook-nstep-exercises",
      "has_value",
      {
        "value": "Write state- and action-value prediction pseudocode, prove the control variate has zero expectation, find a TD-error representation, compare the Expected Sarsa form, and run an off-policy prediction experiment.",
        "datatype": "text"
      },
      "description",
      [
        "r162",
        "r163",
        "r180",
        "r181",
        "r182",
        "r183",
        "r184",
        "r185",
        "r186",
        "r187",
        "r188",
        "r191"
      ],
      {
        "exercises": "7.5–7.10"
      }
    ],
    [
      "n-step-tree-backup",
      "has_value",
      {
        "value": "The three-step diagram expands only the sampled action branch at each successor and bootstraps the values of all other actions. Target probabilities weight the branches, with no division by behavior probabilities.",
        "datatype": "text"
      },
      "description",
      [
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
        "r210",
        "r211"
      ],
      {
        "diagram": "Three-step tree backup"
      }
    ],
    [
      "n-step-tree-backup",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ = Rₜ₊₁ + γΣₐ≠Aₜ₊₁π(a∣Sₜ₊₁)Qₜ₊ₙ₋₁(Sₜ₊₁,a) + γπ(Aₜ₊₁∣Sₜ₊₁)Gₜ₊₁:ₜ₊ₙ",
        "datatype": "math"
      },
      "definition",
      [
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
        "r239"
      ],
      {
        "equations": "7.15–7.16",
        "boundary": "Use the one-step expectation or last terminal reward at the leaf, then update as in n-step Sarsa."
      }
    ],
    [
      "rlbook-nstep-exercises",
      "has_value",
      {
        "value": "Derive tree backup as a sum of expectation-based TD errors, weighting each by the product of γ and intervening target-policy action probabilities when Q is fixed.",
        "datatype": "text"
      },
      "description",
      [
        "r240",
        "r241",
        "r242",
        "r243",
        "r244",
        "r245",
        "r246",
        "r247",
        "r248"
      ],
      {
        "exercise": "7.11"
      }
    ],
    [
      "n-step-tree-backup",
      "has_value",
      {
        "value": "Initialize the tail by the terminal reward or one-step expected target, back up to τ with target-weighted sampled and unsampled branches, and update the eligible pair.",
        "datatype": "text"
      },
      "description",
      [
        "r251",
        "r252",
        "r253",
        "r254",
        "r255",
        "r256",
        "r260"
      ],
      {
        "listing": "n-step Tree Backup"
      }
    ],
    [
      "q-sigma",
      "has_value",
      {
        "value": "Gₜ:ₕ = Rₜ₊₁ + γ[σₜ₊₁ρₜ₊₁+(1−σₜ₊₁)π(Aₜ₊₁∣Sₜ₊₁)] [Gₜ₊₁:ₕ−Qₕ₋₁(Sₜ₊₁,Aₜ₊₁)] + γV̄ₕ₋₁(Sₜ₊₁)",
        "datatype": "math"
      },
      "definition",
      [
        "r258",
        "r259",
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
        "r304"
      ],
      {
        "equation": "7.17",
        "figure": "7.5",
        "endpoints": "σ=1 samples the action, σ=0 takes its expectation. Letting σ vary by time gives mixed backups."
      }
    ],
    [
      "q-sigma",
      "has_value",
      {
        "value": "Store successor actions, σ and ratios while sampling under b. Sweep backward from min(t+1,T) to τ+1, setting G to the last reward upon termination or applying the hybrid recursion, then update Q(Sτ,Aτ).",
        "datatype": "text"
      },
      "description",
      [
        "r305",
        "r306",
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
        "r317"
      ],
      {
        "listing": "Off-policy n-step Q(σ)"
      }
    ],
    [
      "rlbook-nstep-chapter",
      "has_value",
      {
        "value": "Multi-step returns propagate new information sooner per episode, but the explicit n-step algorithms still wait for the required rewards and bootstrap terms. The summary diagrams contrast a sampled four-step TD backup with a mixed four-step Q(σ) backup.",
        "datatype": "text"
      },
      "description",
      [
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
        "r337"
      ],
      {
        "section": "7.7 summary"
      }
    ],
    [
      "rlbook-nstep-history",
      "has_value",
      {
        "value": "The notes credit Watkins with n-step returns and error reduction, cite Cichosz for practical computation, connect the random-walk experiments to Sutton and Singh, and attribute off-policy and tree-backup developments to Precup and coauthors. Q(σ) is presented as new in the text with related work by De Asis and coauthors.",
        "datatype": "text"
      },
      "reported",
      [
        "r340",
        "r341",
        "r342",
        "r343",
        "r344"
      ],
      {
        "record": "Chapter 7 bibliography"
      }
    ],
    [
      "rlbook-nstep-chapter",
      "contains",
      "rlbook-nstep-exercises",
      "description",
      [
        "r39",
        "r240"
      ],
      {}
    ],
    [
      "n-step-td",
      "uses",
      "rl-n-step-return",
      "description",
      [
        "r29",
        "r34"
      ],
      {}
    ],
    [
      "rlbook-nstep-random-walk",
      "compares",
      "n-step-td",
      "description",
      [
        "r61",
        "r77"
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
    "r21": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r44": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r59": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r80": [
      "navigation",
      "Chapter or section heading."
    ],
    "r83": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r96": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r110": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r139": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r152": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r165": [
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
    "r209": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r249": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r250": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r261": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r303": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r318": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r338": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r339": [
      "navigation",
      "Chapter or section heading."
    ],
    "r345": [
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
  "raw_sha256": "0bf34cbc2825f37ec421b9f54fe3e02db3a736fd29c47a59e9faf5d6ab566152",
  "summary_sha256": "61c1d4e35fbcdb167c49ae865a729747edaff4747e739fbe8dd7882751fceecf"
}
-->
