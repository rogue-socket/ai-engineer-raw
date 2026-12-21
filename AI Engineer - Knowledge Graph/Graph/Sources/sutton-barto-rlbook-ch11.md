---
type: kg-source
kg_id: sutton-barto-rlbook-ch11
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 20fe023a8f21623ac3a1d0e20d9b5cb8d04d6ad482b3000e4f08d5604af9faa7
summary_sha256: eafcd5943194aad609bef419ad6ec98223d1fb1b1484daedcadae844feaf7375
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-function-approximation", "topic/value-estimation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=279|PDF pages 279–300]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-50bf0b532ba3
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r10|r10]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-717a7ef3996e
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · description · [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r39|r39]] ^a-1150e956da0e
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-distribution-mismatch|Off-policy update distribution mismatch]] · description · [[#Evidence r09|r09]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r60|r60]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] ^a-6506ebe8c82d
- [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] · illustration · [[#Evidence r81|r81]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r94|r94]] [[#Evidence r110|r110]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] ^a-ab74aa67ae04
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · definition · [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r151|r151]] [[#Evidence r158|r158]] ^a-9a73674bad9a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · definition · [[#Evidence r145|r145]] [[#Evidence r159|r159]] ^a-37cb45a79067
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] · definition · [[#Evidence r145|r145]] [[#Evidence r160|r160]] ^a-f281b1e9bf14
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] · illustration · [[#Evidence r85|r85]] [[#Evidence r110|r110]] [[#Evidence r145|r145]] ^a-11dc4500d1a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-projection|Weighted projection onto the representable value space]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] · description · scope = Projection uses the chosen weighting distribution μ, which need not be the target occupancy in off-policy problems. · [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r201|r201]] [[#Evidence r206|r206]] [[#Evidence r223|r223]] ^a-4f69bb67c43f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-operator|Bellman operator for a policy]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · definition · [[#Evidence r228|r228]] [[#Evidence r245|r245]] [[#Evidence r264|r264]] ^a-60d696d40fac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-operator|Bellman operator for a policy]] · definition · [[#Evidence r245|r245]] [[#Evidence r264|r264]] [[#Evidence r267|r267]] ^a-742c370fa63a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-projection|Weighted projection onto the representable value space]] · definition · [[#Evidence r267|r267]] [[#Evidence r268|r268]] ^a-aa963ea66fef
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-td-error|Mean square TD error]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · [[#Evidence r275|r275]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] ^a-e9c3a2e0c25b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-split|Sutton and Barto A-split counterexample]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-td-error|Mean square TD error]] · illustration · [[#Evidence r319|r319]] [[#Evidence r325|r325]] [[#Evidence r327|r327]] [[#Evidence r333|r333]] [[#Evidence r345|r345]] ^a-085195715cc6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] · description · [[#Evidence r346|r346]] [[#Evidence r370|r370]] [[#Evidence r377|r377]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] ^a-a217e2d8eae7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-double-sampling|Independent double-sampling requirement]] · description · [[#Evidence r370|r370]] ^a-681b66d138e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-presplit|Sutton and Barto A-presplit example]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] · illustration · [[#Evidence r378|r378]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] ^a-cf3c280d0c55
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-error-unlearnability|Bellman-error non-identifiability from observable features]] · description · [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r431|r431]] [[#Evidence r433|r433]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] ^a-0b3e4f2f6ead
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] · description · scope = Only the opening derivation lands inside the requested PDF page range. · [[#Evidence r476|r476]] [[#Evidence r478|r478]] [[#Evidence r514|r514]] ^a-3350705c3c11
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · scope = In the linear case, the PBE is zero at the TD fixed point under the chapter's solvable conditions. · [[#Evidence r478|r478]] ^a-2bc7d1a6b064
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/importance-sampling|Importance sampling for policy evaluation]] · description · scope = A one-step ratio corrects the update target; it does not by itself correct the distribution of visited states. · [[#Evidence r06|r06]] [[#Evidence r16|r16]] ^a-0066e050f256
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-weight-expansion-counterexample|Single-weight off-policy divergence example]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] · illustration · multiplier = 1+α(2γ−1) · condition = The same update is repeated with no compensatory state updates, even though its ratio equals one. · [[#Evidence r68|r68]] [[#Evidence r69|r69]] ^a-ab7afc298d4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] · illustration · outcome = Changing the update distribution from uniform to on-policy in the DP example yields convergence with the on-policy error bound. · [[#Evidence r75|r75]] [[#Evidence r95|r95]] ^a-d789944daa52
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-averaging-approximation|Averaging function approximation]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] · description · scope = The source guarantees stability for methods avoiding extrapolation, such as nearest-neighbor or local averaging; ordinary neural approximation is outside this guarantee. · [[#Evidence r141|r141]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] ^a-564ad9e6212e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-return-error|Mean squared return error]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] · description · condition = The on-policy return mean is the true state value. · result = The return error differs from value error by a return variance term independent of weights; they have the same minimizing parameters. · [[#Evidence r405|r405]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] ^a-e861a8b50eac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-error-unlearnability|Bellman-error non-identifiability from observable features]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] · illustration · counterexample = Two indistinguishable observation distributions paired with different Bellman-optimal approximation parameters. · [[#Evidence r417|r417]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] ^a-8760ee9d524e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-double-sampling|Independent double-sampling requirement]] · description · scope = In stochastic dynamics, independent conditional successor draws are needed to estimate the product of expectations without bias. · [[#Evidence r306|r306]] [[#Evidence r314|r314]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] ^a-895bb9c0e88c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] · description · scope = Gradient methods seek linear per-step cost in the parameter count. The book compares them with quadratic-cost least-squares methods and reports a rough doubling of compute relative to semi-gradient methods. · [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r514|r514]] ^a-7e0ee1815e33
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] **has value** PBE(w_TD) = 0 · definition · condition = Linear value approximation in the stated setting · [[#Evidence r478|r478]] ^a-1847dc4d0a79
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] **has value** PBE(w) = ‖Πδ̄_w‖²_μ = (Πδ̄_w)ᵀDΠδ̄_w = δ̄_wᵀΠᵀDΠδ̄_w · definition · notation = D is diagonal state weighting and δ̄_w is the vector of expected TD errors. · [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] ^a-c58658466c80
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] **has value** PBE(w) = δ̄_wᵀDX(XᵀDX)⁻¹XᵀDδ̄_w = (XᵀDδ̄_w)ᵀ(XᵀDX)⁻¹(XᵀDδ̄_w) · definition · equations = 11.25 and 11.26 · condition = Linear feature projection with invertible XᵀDX · [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r493|r493]] [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] ^a-1c6be263c003
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] **has value** ∇PBE(w) = 2 ∇[XᵀDδ̄_w]ᵀ (XᵀDX)⁻¹ (XᵀDδ̄_w) · definition · [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] ^a-01a6ee0e0590
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-td-update-vector|Expected importance-weighted TD update vector]] · definition · distribution = μ is the distribution of visited states under the behavior policy. · [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] ^a-109707b08184
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-td-update-vector|Expected importance-weighted TD update vector]] **has value** XᵀDδ̄_w = Σ_s μ(s)x(s)δ̄_w(s) = E[ρₜδₜxₜ] · definition · [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] ^a-5ecd18d907a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-td-update-vector|Expected importance-weighted TD update vector]] **has value** ∇E[ρₜδₜxₜ]ᵀ = E[ρₜ(γxₜ₊₁ − xₜ)xₜᵀ] · definition · condition = Episodic δₜ = Rₜ₊₁ + γwᵀxₜ₊₁ − wᵀxₜ · [[#Evidence r519|r519]] [[#Evidence r520|r520]] [[#Evidence r521|r521]] [[#Evidence r522|r522]] [[#Evidence r523|r523]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] [[#Evidence r527|r527]] [[#Evidence r528|r528]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r531|r531]] [[#Evidence r532|r532]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] [[#Evidence r535|r535]] [[#Evidence r536|r536]] [[#Evidence r537|r537]] ^a-c4ef6d150d18
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-second-moment|Feature second-moment matrix]] · definition · operation = Inverse of the feature second-moment matrix. · [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] [[#Evidence r542|r542]] [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] ^a-11b2462f4209
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-second-moment|Feature second-moment matrix]] **has value** XᵀDX = Σ_s μ(s)x(s)x(s)ᵀ = E[xₜxₜᵀ] · definition · distribution = Behavior-policy state visitation · [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] [[#Evidence r542|r542]] [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] ^a-74750d6c8a33
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **has value** Off-policy approximate prediction and control must handle differences in action choice and differences in which states or pairs receive updates. Importance ratios can correct action probabilities while leaving an off-policy distribution of updated states. · description · section = Chapter 11 introduction · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] ^a-e3710a8d17fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **has value** ρₜ=π(Aₜ∣Sₜ)/b(Aₜ∣Sₜ); wₜ₊₁=wₜ+αρₜδₜ∇v̂(Sₜ,wₜ) · definition · equations = 11.1–11.4 · targets = Use reward plus discounted successor estimate in episodic tasks, or differential reward plus undiscounted successor estimate in average-reward tasks. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-5bd8a1468b7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **has value** wₜ₊₁=wₜ+αδₜ∇q̂(Sₜ,Aₜ,wₜ); δₜ=Rₜ₊₁+γΣₐπ(a∣Sₜ₊₁)q̂(Sₜ₊₁,a,wₜ)−q̂(Sₜ,Aₜ,wₜ) · definition · equation = 11.5 · variant = Semi-gradient Expected Sarsa. The continuing version uses Rₜ₊₁−R̄ₜ and γ=1. · ratio = The one sampled initial action is conditioned on, and the successor action is averaged. · [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] ^a-e3d18cd1d6ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] **has value** For n-step Sarsa use w′=w+α(∏ᵢ₌₁ⁿρₜ₊ᵢ)[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,w)]∇q̂(Sₜ,Aₜ,w). · definition · equation = 11.6 · boundary = Set ratios after termination to one and use the complete return when the horizon reaches T. The differential case subtracts the time-indexed average reward for each step. · [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] ^a-0c81490ebaa8
- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] **has value** Gₜ:ₜ₊ₙ=q̂(Sₜ,Aₜ,w)+Σₖ₌ₜ^{t+n−1}δₖ∏ᵢ₌ₜ₊₁ᵏγπ(Aᵢ∣Sᵢ); w′=w+α[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,w)]∇q̂(Sₜ,Aₜ,w) · definition · equations = 11.7–11.8 · variant = Semi-gradient tree backup with expectation-based TD errors. · [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] ^a-1660847b02a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-exercises|Off-policy approximation exercises]] **has value** Convert n-step off-policy TD and Q(σ) to semi-gradient algorithms, defining both episodic and continuing returns. · description · exercises = 11.1–11.2 · [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] ^a-6bbb4bcfbf88
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-weight-expansion-counterexample|Single-weight off-policy divergence example]] **has value** v̂(S)=w, v̂(S′)=2w, R=0, ρ=1; δ=(2γ−1)w; w′=[1+α(2γ−1)]w · definition · condition = Repeated updates on this transition diverge for γ>.5, α>0 and nonzero initial w. Off-policy sampling can suppress updates from the successor that would offset the growth. · [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] ^a-bd4dcaadda57
- [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] **has value** Six upper states have values 2wᵢ+w₈ and the lower state w₇+2w₈. The target chooses solid, sending the trajectory to the lower state. Under b, solid probability is 1/7 and dashed probability 6/7, yielding uniform visitation when dashed selects uniformly among the upper states. All rewards are 0 and γ=.99, so true values are exactly representable by zero weights. · illustration · figure = 11.1 · [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r84|r84]] ^a-6226fde3639b
- [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] **has value** wₖ₊₁=wₖ+α|S|⁻¹Σₛ[Eπ(Rₜ₊₁+γv̂(Sₜ₊₁,wₖ)∣Sₜ=s)−v̂(s,wₖ)]∇v̂(s,wₖ) · definition · equation = 11.9 · meaning = Even deterministic expected semi-gradient DP updates can diverge with uniform state weighting. On-policy weighting restores the stated convergence guarantee. · [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] ^a-9a2055184cc4
- [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] **has value** Figure 11.2 compares weight evolution for sampled off-policy TD steps and expected DP sweeps. With α=.01 and initial w=(1,1,1,1,1,1,10,1), both exhibit expanding weights. The following text also discusses related divergence in Q-learning. · illustration · figure = 11.2 · [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] ^a-1007f2fce41f
- [[AI Engineer - Knowledge Graph/Graph/Entities/tsitsiklis-van-roy-counterexample|Tsitsiklis and Van Roy's counterexample]] **has value** wₖ₊₁=argmin_w[(w−2γwₖ)²+(2w−2(1−ε)γwₖ)²]=((6−4ε)/5)γwₖ · definition · example = 11.1 · equation = 11.10 · condition = Diverges when γ>5/(6−4ε) and w₀≠0. Feature values are 1 and 2. The second state exits with probability ε and all rewards are zero. · [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] ^a-8354c1beb538
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-averaging-approximation|Averaging function approximation]] **has value** Restricting generalization to averaging can yield useful stability properties, but gives up approximation flexibility. · description · section = 11.2 · [[#Evidence r141|r141]] ^a-b596b052de79
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-exercises|Off-policy approximation exercises]] **has value** Apply approximate Q-learning to Baird’s counterexample and test its weights empirically. · description · exercise = 11.3 · [[#Evidence r142|r142]] [[#Evidence r143|r143]] ^a-2548d0adb1c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **has value** The interaction of approximation, bootstrapping and an off-policy update distribution can destabilize weight updates. Uniform sweeps and replay can change update distributions. Each component supports an important capability, including scalable generalization, data-efficient backups and parallel learning about multiple target policies. · description · section = 11.3 · [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] ^a-bd8bb43c124b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-projection|Weighted projection onto the representable value space]] **has value** ‖v‖²_μ=Σₛ μ(s)v(s)²=vᵀDv; v_w=Xw; Πv=X argmin_w‖v−Xw‖²_μ; Π=X(XᵀDX)⁻¹XᵀD · definition · equations = 11.11–11.15 · meaning = Weighted orthogonal projection onto the column space of X. · [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r253|r253]] ^a-5d81c14063af
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-value-projection|Weighted projection onto the representable value space]] **has value** Figure 11.3 shows a three-state value space and a two-parameter plane of representable functions. The value-error minimizer is Πvπ, while the Bellman error, TD error and projected Bellman error can select distinct points. Reapplying the Bellman operator then projection, when convergent, yields the projected fixed point. · description · figure = 11.3 · [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r215|r215]] ^a-7e35fb4415e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-operator|Bellman operator for a policy]] **has value** (Bπv)(s)=Σₐπ(a∣s)Σₛ′,ᵣ p(s′,r∣s,a)[r+γv(s′)]; vπ=Bπvπ · definition · equations = 11.16, 11.20–11.21 · meaning = A full expected backup for every state. The true value is its fixed point. · [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r228|r228]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] ^a-135f29ecbd40
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] **has value** δ̄_w(s)=Eπ[Rₜ₊₁+γv_w(Sₜ₊₁)−v_w(Sₜ)∣Sₜ=s]; BE(w)=‖δ̄_w‖²_μ · definition · equations = 11.17–11.19 · meaning = Squared expected TD errors, averaged across states. · [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] ^a-c1d2e1e11aa0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] **has value** PBE(w)=‖Πδ̄_w‖²_μ=‖ΠBπv_w−v_w‖²_μ · definition · equation = 11.22 · meaning = Linear TD’s fixed point has zero projected Bellman error even when off-policy semi-gradient updates fail to reach it. · [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r277|r277]] ^a-819d36711875
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-td-error|Mean square TD error]] **has value** TDE(w)=Σₛμ(s)Eπ[δₜ²∣Sₜ=s]=E_b[ρₜδₜ²] when μ is b’s distribution · definition · difference = Take the square of the sampled TD error before expectation. · [[#Evidence r276|r276]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] ^a-83fd4a162408
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **has value** The naive TDE step is w′=w+αρₜδₜ[∇v̂(Sₜ,w)−γ∇v̂(Sₜ₊₁,w)]. · definition · equation = 11.23 · [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r310|r310]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] ^a-1f9099f46755
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-split|Sutton and Barto A-split counterexample]] **has value** A starts each episode and branches to B or C with equal probability at reward 0. B then yields 1 and C 0. True values are (.5,1,0), but naive residual-gradient minimizes TDE at (.5,.75,.25), with 1/16 versus 1/8 for the true values. · illustration · example = 11.2 · [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r345|r345]] ^a-81ace7e644a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-residual-gradient|Residual-gradient algorithm]] **has value** For the Bellman-error step, w′=w−αE_b[ρₜδₜ∣Sₜ] E_b[ρₜ∇δₜ∣Sₜ]. · definition · scope = Gradient of squared expected TD error · [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r374|r374]] ^a-b67aff7c49cc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-double-sampling|Independent double-sampling requirement]] **has value** An unbiased estimate of the product of conditional means needs independent successor draws from the same underlying state, or a deterministic transition where successor variability is absent. Standard sequential interaction gives one transition per visit. Model access can provide the extra draw. · description · section = 11.5 · [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] ^a-8a048ce9b16b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-presplit|Sutton and Barto A-presplit example]] **has value** Start in A₁ or A₂ equally, and alias them to one feature. The paths from each are deterministic, respectively through B and C, and look like the A-split from features alone. Semi-gradient TD produces the desired shared A estimate .5 and B,C values 1,0. With deterministic transitions BE equals TDE and residual gradients give B,C values .75,.25. · illustration · example = 11.3 · [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] ^a-3709eea4d145
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-indistinguishable-reward-processes|Indistinguishable reward processes]] **has value** One process has a single state emitting reward 0 or 2 with equal probability. A second has two indistinguishable states with deterministic reward 0 or 2 according to current state and uniform successors. Both produce the same observed reward distribution and feature x=1. For γ=0 and w=1, VE is 0 or 1 respectively, but the minimizing w is 1 in both. · illustration · result = Value error can differ while the observable process and optimal approximation agree. · [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] ^a-05176a286faa
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-return-error|Mean squared return error]] **has value** RE(w)=E[(Gₜ−v̂(Sₜ,w))²]=VE(w)+E[(Gₜ−vπ(Sₜ))²] · definition · equation = 11.24 · reason = The conditional cross term vanishes, yielding the same minimizer for RE and VE under the stated on-policy distribution. · [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] ^a-6719e303ddea
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-exercises|Off-policy approximation exercises]] **has value** Prove the return-error decomposition by expanding around the true conditional value. · description · exercise = 11.4 · [[#Evidence r416|r416]] ^a-c719c9dabf07
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-error-unlearnability|Bellman-error non-identifiability from observable features]] **has value** The two-state MRP has distinguishable states A and B. The three-state MRP has A and two aliased B states, producing the same observed features and rewards. Runs of k apparent Bs have probability 2⁻ᵏ. At w=0 the two-state model has BE=0 and the three-state model BE=2/3. Their minimizers differ. The three-state model’s minimizer approaches (−.5,0) as γ→1. · illustration · example = 11.4 · [[#Evidence r417|r417]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] ^a-a915a8b7c988
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-error-unlearnability|Bellman-error non-identifiability from observable features]] **has value** Figure 11.4 shows how identical observable distributions can yield differing latent VE and BE objectives. RE determines the shared VE minimizer, but the BE minimizers can also differ. PBE and TDE are each computable from observable data. Minimizing BE requires additional information such as access to the underlying state. · description · figure = 11.4 · [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] ^a-e0698762723c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] **has value** PBE(w)=δ̄_wᵀΠᵀDΠδ̄_w=(XᵀDδ̄_w)ᵀ(XᵀDX)⁻¹(XᵀDδ̄_w); ∇PBE(w)=2J_zᵀC⁻¹z, z=XᵀDδ̄_w, C=XᵀDX · definition · equations = 11.25–11.26 · meaning = J_z is the Jacobian of z with respect to the weights. · [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r493|r493]] [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r548|r548]] ^a-01f0fd7d0d9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-expected-td-update-vector|Expected importance-weighted TD update vector]] **has value** z=XᵀDδ̄_w=E_b[ρₜδₜxₜ]; J_zᵀ=E_b[ρₜ(γxₜ₊₁−xₜ)xₜᵀ] · definition · scope = Off-policy expectations for the projected Bellman-error gradient · [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] [[#Evidence r520|r520]] [[#Evidence r521|r521]] [[#Evidence r522|r522]] [[#Evidence r523|r523]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] [[#Evidence r527|r527]] [[#Evidence r528|r528]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r531|r531]] [[#Evidence r532|r532]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] [[#Evidence r535|r535]] [[#Evidence r536|r536]] [[#Evidence r537|r537]] ^a-589f867e1357
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-second-moment|Feature second-moment matrix]] **has value** C=XᵀDX=Σₛ μ(s)x(s)x(s)ᵀ=E_b[xₜxₜᵀ] · definition · scope = Uncentered second moment under the behavior state distribution. · [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] [[#Evidence r542|r542]] [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] ^a-1890ae98052c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **has value** Gradient-TD uses true stochastic-gradient updates on projected Bellman error. Linear least-squares methods can find the same fixed point with quadratic computation. Gradient-TD seeks robust convergence with linear per-step work. · description · section = 11.7 introduction · [[#Evidence r477|r477]] [[#Evidence r478|r478]] ^a-d1873509636a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-return-error|Mean squared return error]] **has value** The rendered equation separates squared prediction error from the variance of the return conditioned on the underlying state. · description · equation = 11.24 · [[#Evidence r418|r418]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] ^a-62c23524ee57
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-offpolicy-exercises|Off-policy approximation exercises]] · description · [[#Evidence r50|r50]] [[#Evidence r416|r416]] ^a-93fc291388ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/tsitsiklis-van-roy-counterexample|Tsitsiklis and Van Roy's counterexample]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] · description · [[#Evidence r116|r116]] [[#Evidence r138|r138]] [[#Evidence r145|r145]] ^a-4c52b9ecadde
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-split|Sutton and Barto A-split counterexample]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-td-error|Mean square TD error]] · description · [[#Evidence r330|r330]] [[#Evidence r337|r337]] ^a-9bb3ebf713c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-presplit|Sutton and Barto A-presplit example]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] · description · [[#Evidence r378|r378]] [[#Evidence r386|r386]] ^a-ca7dab6c6071
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-indistinguishable-reward-processes|Indistinguishable reward processes]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] · description · [[#Evidence r403|r403]] [[#Evidence r404|r404]] ^a-ef35247f679d
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] · description · [[#Evidence r477|r477]] [[#Evidence r479|r479]] ^a-3f9b8f90c2f3

## Coverage

- r01 · Raw 5–7 · PDF page 279 · book page 257 · b01 · [[#Evidence r01|evidence]] for [[#^a-50bf0b532ba3|a-50bf0b532ba3]]
- r02 · Raw 11–14 · PDF page 279 · book page 257 · b02 · navigation · Chapter or section heading.
- r03 · Raw 18–34 · PDF page 279 · book page 257 · b03 · [[#Evidence r03|evidence]] for [[#^a-50bf0b532ba3|a-50bf0b532ba3]] [[#^a-717a7ef3996e|a-717a7ef3996e]] [[#^a-e3710a8d17fb|a-e3710a8d17fb]]
- r04 · Raw 38–42 · PDF page 279 · book page 257 · b04 · [[#Evidence r04|evidence]] for [[#^a-717a7ef3996e|a-717a7ef3996e]] [[#^a-e3710a8d17fb|a-e3710a8d17fb]]
- r05 · Raw 46–50 · PDF page 279 · book page 257 · b05 · [[#Evidence r05|evidence]] for [[#^a-717a7ef3996e|a-717a7ef3996e]] [[#^a-e3710a8d17fb|a-e3710a8d17fb]]
- r06 · Raw 54–61 · PDF page 279 · book page 257 · b06 · [[#Evidence r06|evidence]] for [[#^a-0066e050f256|a-0066e050f256]] [[#^a-e3710a8d17fb|a-e3710a8d17fb]]
- r07 · Raw 65–68 · PDF page 280 · book page 258 · b01 · navigation · Running heading or folio retained at its original page.
- r08 · Raw 72–75 · PDF page 280 · book page 258 · b02 · [[#Evidence r08|evidence]] for [[#^a-e3710a8d17fb|a-e3710a8d17fb]]
- r09 · Raw 79–90 · PDF page 280 · book page 258 · b03 · [[#Evidence r09|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]] [[#^a-e3710a8d17fb|a-e3710a8d17fb]]
- r10 · Raw 94–97 · PDF page 280 · book page 258 · b04 · [[#Evidence r10|evidence]] for [[#^a-717a7ef3996e|a-717a7ef3996e]]
- r11 · Raw 101–103 · PDF page 280 · book page 258 · b05 · [[#Evidence r11|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r12 · Raw 107–117 · PDF page 280 · book page 258 · b06 · [[#Evidence r12|evidence]] for [[#^a-717a7ef3996e|a-717a7ef3996e]] [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r13 · Raw 121–126 · PDF page 280 · book page 258 · b07 · [[#Evidence r13|evidence]] for [[#^a-717a7ef3996e|a-717a7ef3996e]] [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r14 · Raw 130–132 · PDF page 280 · book page 258 · b08 · [[#Evidence r14|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r15 · Raw 136–139 · PDF page 280 · book page 258 · b09 · [[#Evidence r15|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r16 · Raw 143–147 · PDF page 280 · book page 258 · b10 · [[#Evidence r16|evidence]] for [[#^a-0066e050f256|a-0066e050f256]] [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r17 · Raw 151–154 · PDF page 280 · book page 258 · b11 · [[#Evidence r17|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r18 · Raw 158–161 · PDF page 280 · book page 258 · b12 · [[#Evidence r18|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r19 · Raw 165–168 · PDF page 280 · book page 258 · b13 · [[#Evidence r19|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r20 · Raw 172–175 · PDF page 280 · book page 258 · b14 · [[#Evidence r20|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r21 · Raw 179–179 · PDF page 280 · book page 258 · visual evidence · [[#Evidence r21|evidence]] for [[#^a-5bd8a1468b7f|a-5bd8a1468b7f]]
- r22 · Raw 183–186 · PDF page 281 · book page 259 · b01 · navigation · Running heading or folio retained at its original page.
- r23 · Raw 190–192 · PDF page 281 · book page 259 · b02 · [[#Evidence r23|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r24 · Raw 196–199 · PDF page 281 · book page 259 · b03 · [[#Evidence r24|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r25 · Raw 203–205 · PDF page 281 · book page 259 · b04 · [[#Evidence r25|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r26 · Raw 209–212 · PDF page 281 · book page 259 · b05 · [[#Evidence r26|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r27 · Raw 216–218 · PDF page 281 · book page 259 · b06 · [[#Evidence r27|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r28 · Raw 222–224 · PDF page 281 · book page 259 · b07 · [[#Evidence r28|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r29 · Raw 228–231 · PDF page 281 · book page 259 · b08 · [[#Evidence r29|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r30 · Raw 235–237 · PDF page 281 · book page 259 · b09 · [[#Evidence r30|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r31 · Raw 241–243 · PDF page 281 · book page 259 · b10 · [[#Evidence r31|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r32 · Raw 247–249 · PDF page 281 · book page 259 · b11 · [[#Evidence r32|evidence]] for [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r33 · Raw 253–261 · PDF page 281 · book page 259 · b12 · [[#Evidence r33|evidence]] for [[#^a-1150e956da0e|a-1150e956da0e]] [[#^a-e3d18cd1d6ce|a-e3d18cd1d6ce]]
- r34 · Raw 265–269 · PDF page 281 · book page 259 · b13 · [[#Evidence r34|evidence]] for [[#^a-1150e956da0e|a-1150e956da0e]] [[#^a-0c81490ebaa8|a-0c81490ebaa8]]
- r35 · Raw 273–275 · PDF page 281 · book page 259 · b14 · [[#Evidence r35|evidence]] for [[#^a-0c81490ebaa8|a-0c81490ebaa8]]
- r36 · Raw 279–281 · PDF page 281 · book page 259 · b15 · [[#Evidence r36|evidence]] for [[#^a-0c81490ebaa8|a-0c81490ebaa8]]
- r37 · Raw 285–288 · PDF page 281 · book page 259 · b16 · [[#Evidence r37|evidence]] for [[#^a-0c81490ebaa8|a-0c81490ebaa8]]
- r38 · Raw 292–294 · PDF page 281 · book page 259 · b17 · [[#Evidence r38|evidence]] for [[#^a-0c81490ebaa8|a-0c81490ebaa8]]
- r39 · Raw 298–302 · PDF page 281 · book page 259 · b18 · [[#Evidence r39|evidence]] for [[#^a-1150e956da0e|a-1150e956da0e]] [[#^a-0c81490ebaa8|a-0c81490ebaa8]]
- r40 · Raw 306–310 · PDF page 281 · book page 259 · b19 · [[#Evidence r40|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r41 · Raw 314–317 · PDF page 281 · book page 259 · b20 · [[#Evidence r41|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r42 · Raw 321–323 · PDF page 281 · book page 259 · b21 · [[#Evidence r42|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r43 · Raw 327–329 · PDF page 281 · book page 259 · b22 · [[#Evidence r43|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r44 · Raw 333–336 · PDF page 281 · book page 259 · b23 · [[#Evidence r44|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r45 · Raw 340–342 · PDF page 281 · book page 259 · b24 · [[#Evidence r45|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r46 · Raw 346–348 · PDF page 281 · book page 259 · b25 · [[#Evidence r46|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r47 · Raw 352–355 · PDF page 281 · book page 259 · b26 · [[#Evidence r47|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r48 · Raw 359–362 · PDF page 281 · book page 259 · b27 · [[#Evidence r48|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r49 · Raw 366–371 · PDF page 281 · book page 259 · b28 · [[#Evidence r49|evidence]] for [[#^a-1660847b02a2|a-1660847b02a2]]
- r50 · Raw 375–377 · PDF page 281 · book page 259 · b29 · [[#Evidence r50|evidence]] for [[#^a-6bbb4bcfbf88|a-6bbb4bcfbf88]] [[#^a-93fc291388ec|a-93fc291388ec]]
- r51 · Raw 381–383 · PDF page 281 · book page 259 · b30 · [[#Evidence r51|evidence]] for [[#^a-6bbb4bcfbf88|a-6bbb4bcfbf88]]
- r52 · Raw 387–391 · PDF page 281 · book page 259 · b31 · [[#Evidence r52|evidence]] for [[#^a-6bbb4bcfbf88|a-6bbb4bcfbf88]]
- r53 · Raw 395–395 · PDF page 281 · book page 259 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r54 · Raw 399–402 · PDF page 282 · book page 260 · b01 · navigation · Running heading or folio retained at its original page.
- r55 · Raw 406–409 · PDF page 282 · book page 260 · b02 · [[#Evidence r55|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]]
- r56 · Raw 413–418 · PDF page 282 · book page 260 · b03 · [[#Evidence r56|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]] [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r57 · Raw 422–430 · PDF page 282 · book page 260 · b04 · [[#Evidence r57|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]] [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r58 · Raw 434–438 · PDF page 282 · book page 260 · b05 · [[#Evidence r58|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r59 · Raw 442–444 · PDF page 282 · book page 260 · b06 · [[#Evidence r59|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r60 · Raw 448–459 · PDF page 282 · book page 260 · b07 · [[#Evidence r60|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]] [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r61 · Raw 463–466 · PDF page 282 · book page 260 · b08 · [[#Evidence r61|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r62 · Raw 470–472 · PDF page 282 · book page 260 · b09 · [[#Evidence r62|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r63 · Raw 476–478 · PDF page 282 · book page 260 · b10 · [[#Evidence r63|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r64 · Raw 482–484 · PDF page 282 · book page 260 · b11 · [[#Evidence r64|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r65 · Raw 488–490 · PDF page 282 · book page 260 · b12 · [[#Evidence r65|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r66 · Raw 494–496 · PDF page 282 · book page 260 · b13 · [[#Evidence r66|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r67 · Raw 500–503 · PDF page 282 · book page 260 · b14 · [[#Evidence r67|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r68 · Raw 507–517 · PDF page 282 · book page 260 · b15 · [[#Evidence r68|evidence]] for [[#^a-ab7afc298d4f|a-ab7afc298d4f]] [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r69 · Raw 521–524 · PDF page 282 · book page 260 · b16 · [[#Evidence r69|evidence]] for [[#^a-ab7afc298d4f|a-ab7afc298d4f]] [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r70 · Raw 528–528 · PDF page 282 · book page 260 · visual evidence · [[#Evidence r70|evidence]] for [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r71 · Raw 532–535 · PDF page 283 · book page 261 · b01 · navigation · Running heading or folio retained at its original page.
- r72 · Raw 539–551 · PDF page 283 · book page 261 · b02 · [[#Evidence r72|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]] [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r73 · Raw 555–564 · PDF page 283 · book page 261 · b03 · [[#Evidence r73|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]] [[#^a-bd4dcaadda57|a-bd4dcaadda57]]
- r74 · Raw 568–575 · PDF page 283 · book page 261 · b04 · [[#Evidence r74|evidence]] for [[#^a-6506ebe8c82d|a-6506ebe8c82d]] [[#^a-6226fde3639b|a-6226fde3639b]]
- r75 · Raw 579–583 · PDF page 283 · book page 261 · b05 · [[#Evidence r75|evidence]] for [[#^a-d789944daa52|a-d789944daa52]] [[#^a-6226fde3639b|a-6226fde3639b]]
- r76 · Raw 587–594 · PDF page 283 · book page 261 · b06 · [[#Evidence r76|evidence]] for [[#^a-6226fde3639b|a-6226fde3639b]]
- r77 · Raw 598–600 · PDF page 283 · book page 261 · b07 · [[#Evidence r77|evidence]] for [[#^a-6226fde3639b|a-6226fde3639b]]
- r78 · Raw 604–607 · PDF page 283 · book page 261 · b08 · [[#Evidence r78|evidence]] for [[#^a-6226fde3639b|a-6226fde3639b]]
- r79 · Raw 611–613 · PDF page 283 · book page 261 · b09 · [[#Evidence r79|evidence]] for [[#^a-6226fde3639b|a-6226fde3639b]]
- r80 · Raw 617–619 · PDF page 283 · book page 261 · b10 · [[#Evidence r80|evidence]] for [[#^a-6226fde3639b|a-6226fde3639b]]
- r81 · Raw 623–628 · PDF page 283 · book page 261 · b11 · [[#Evidence r81|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-6226fde3639b|a-6226fde3639b]]
- r82 · Raw 632–632 · PDF page 283 · book page 261 · visual evidence · [[#Evidence r82|evidence]] for [[#^a-6226fde3639b|a-6226fde3639b]]
- r83 · Raw 636–639 · PDF page 284 · book page 262 · b01 · navigation · Running heading or folio retained at its original page.
- r84 · Raw 643–651 · PDF page 284 · book page 262 · b02 · [[#Evidence r84|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-6226fde3639b|a-6226fde3639b]]
- r85 · Raw 655–662 · PDF page 284 · book page 262 · b03 · [[#Evidence r85|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-11dc4500d1a8|a-11dc4500d1a8]] [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r86 · Raw 666–668 · PDF page 284 · book page 262 · b04 · [[#Evidence r86|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r87 · Raw 672–674 · PDF page 284 · book page 262 · b05 · [[#Evidence r87|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r88 · Raw 678–680 · PDF page 284 · book page 262 · b06 · [[#Evidence r88|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r89 · Raw 684–686 · PDF page 284 · book page 262 · b07 · [[#Evidence r89|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r90 · Raw 690–692 · PDF page 284 · book page 262 · b08 · [[#Evidence r90|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r91 · Raw 696–698 · PDF page 284 · book page 262 · b09 · [[#Evidence r91|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r92 · Raw 702–704 · PDF page 284 · book page 262 · b10 · [[#Evidence r92|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r93 · Raw 708–710 · PDF page 284 · book page 262 · b11 · [[#Evidence r93|evidence]] for [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r94 · Raw 714–718 · PDF page 284 · book page 262 · b12 · [[#Evidence r94|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r95 · Raw 722–727 · PDF page 284 · book page 262 · b13 · [[#Evidence r95|evidence]] for [[#^a-d789944daa52|a-d789944daa52]] [[#^a-9a2055184cc4|a-9a2055184cc4]]
- r96 · Raw 731–734 · PDF page 284 · book page 262 · b14 · [[#Evidence r96|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r97 · Raw 738–740 · PDF page 284 · book page 262 · b15 · [[#Evidence r97|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r98 · Raw 744–746 · PDF page 284 · book page 262 · b16 · [[#Evidence r98|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r99 · Raw 750–752 · PDF page 284 · book page 262 · b17 · [[#Evidence r99|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r100 · Raw 756–758 · PDF page 284 · book page 262 · b18 · [[#Evidence r100|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r101 · Raw 762–764 · PDF page 284 · book page 262 · b19 · [[#Evidence r101|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r102 · Raw 768–770 · PDF page 284 · book page 262 · b20 · [[#Evidence r102|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r103 · Raw 774–776 · PDF page 284 · book page 262 · b21 · [[#Evidence r103|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r104 · Raw 780–782 · PDF page 284 · book page 262 · b22 · [[#Evidence r104|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r105 · Raw 786–788 · PDF page 284 · book page 262 · b23 · [[#Evidence r105|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r106 · Raw 792–794 · PDF page 284 · book page 262 · b24 · [[#Evidence r106|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r107 · Raw 798–803 · PDF page 284 · book page 262 · b25 · [[#Evidence r107|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r108 · Raw 807–809 · PDF page 284 · book page 262 · b26 · [[#Evidence r108|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r109 · Raw 813–815 · PDF page 284 · book page 262 · b27 · [[#Evidence r109|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r110 · Raw 819–823 · PDF page 284 · book page 262 · b28 · [[#Evidence r110|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-11dc4500d1a8|a-11dc4500d1a8]] [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r111 · Raw 827–827 · PDF page 284 · book page 262 · visual evidence · [[#Evidence r111|evidence]] for [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r112 · Raw 831–834 · PDF page 285 · book page 263 · b01 · navigation · Running heading or folio retained at its original page.
- r113 · Raw 838–843 · PDF page 285 · book page 263 · b02 · [[#Evidence r113|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r114 · Raw 847–857 · PDF page 285 · book page 263 · b03 · [[#Evidence r114|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r115 · Raw 861–871 · PDF page 285 · book page 263 · b04 · [[#Evidence r115|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-1007f2fce41f|a-1007f2fce41f]]
- r116 · Raw 875–878 · PDF page 285 · book page 263 · b05 · [[#Evidence r116|evidence]] for [[#^a-ab74aa67ae04|a-ab74aa67ae04]] [[#^a-8354c1beb538|a-8354c1beb538]] [[#^a-4c52b9ecadde|a-4c52b9ecadde]]
- r117 · Raw 882–884 · PDF page 285 · book page 263 · b06 · [[#Evidence r117|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r118 · Raw 888–891 · PDF page 285 · book page 263 · b07 · [[#Evidence r118|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r119 · Raw 895–897 · PDF page 285 · book page 263 · b08 · [[#Evidence r119|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r120 · Raw 901–911 · PDF page 285 · book page 263 · b09 · [[#Evidence r120|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r121 · Raw 915–919 · PDF page 285 · book page 263 · b10 · [[#Evidence r121|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r122 · Raw 923–925 · PDF page 285 · book page 263 · b11 · [[#Evidence r122|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r123 · Raw 929–931 · PDF page 285 · book page 263 · b12 · [[#Evidence r123|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r124 · Raw 935–937 · PDF page 285 · book page 263 · b13 · [[#Evidence r124|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r125 · Raw 941–943 · PDF page 285 · book page 263 · b14 · [[#Evidence r125|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r126 · Raw 947–949 · PDF page 285 · book page 263 · b15 · [[#Evidence r126|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r127 · Raw 953–955 · PDF page 285 · book page 263 · b16 · [[#Evidence r127|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r128 · Raw 959–961 · PDF page 285 · book page 263 · b17 · [[#Evidence r128|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r129 · Raw 965–968 · PDF page 285 · book page 263 · b18 · [[#Evidence r129|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r130 · Raw 972–975 · PDF page 285 · book page 263 · b19 · [[#Evidence r130|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r131 · Raw 979–981 · PDF page 285 · book page 263 · b20 · [[#Evidence r131|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r132 · Raw 985–987 · PDF page 285 · book page 263 · b21 · [[#Evidence r132|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r133 · Raw 991–993 · PDF page 285 · book page 263 · b22 · [[#Evidence r133|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r134 · Raw 997–999 · PDF page 285 · book page 263 · b23 · [[#Evidence r134|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r135 · Raw 1003–1005 · PDF page 285 · book page 263 · b24 · [[#Evidence r135|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r136 · Raw 1009–1012 · PDF page 285 · book page 263 · b25 · [[#Evidence r136|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r137 · Raw 1016–1022 · PDF page 285 · book page 263 · b26 · [[#Evidence r137|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r138 · Raw 1026–1030 · PDF page 285 · book page 263 · b27 · [[#Evidence r138|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]] [[#^a-4c52b9ecadde|a-4c52b9ecadde]]
- r139 · Raw 1034–1034 · PDF page 285 · book page 263 · visual evidence · [[#Evidence r139|evidence]] for [[#^a-8354c1beb538|a-8354c1beb538]]
- r140 · Raw 1038–1041 · PDF page 286 · book page 264 · b01 · navigation · Running heading or folio retained at its original page.
- r141 · Raw 1045–1051 · PDF page 286 · book page 264 · b02 · [[#Evidence r141|evidence]] for [[#^a-564ad9e6212e|a-564ad9e6212e]] [[#^a-b596b052de79|a-b596b052de79]]
- r142 · Raw 1055–1057 · PDF page 286 · book page 264 · b03 · [[#Evidence r142|evidence]] for [[#^a-2548d0adb1c1|a-2548d0adb1c1]]
- r143 · Raw 1061–1064 · PDF page 286 · book page 264 · b04 · [[#Evidence r143|evidence]] for [[#^a-2548d0adb1c1|a-2548d0adb1c1]]
- r144 · Raw 1068–1071 · PDF page 286 · book page 264 · b05 · [[#Evidence r144|evidence]] for [[#^a-9a73674bad9a|a-9a73674bad9a]]
- r145 · Raw 1075–1079 · PDF page 286 · book page 264 · b06 · [[#Evidence r145|evidence]] for [[#^a-9a73674bad9a|a-9a73674bad9a]] [[#^a-37cb45a79067|a-37cb45a79067]] [[#^a-f281b1e9bf14|a-f281b1e9bf14]] [[#^a-11dc4500d1a8|a-11dc4500d1a8]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]] [[#^a-4c52b9ecadde|a-4c52b9ecadde]]
- r146 · Raw 1083–1085 · PDF page 286 · book page 264 · b07 · [[#Evidence r146|evidence]] for [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r147 · Raw 1089–1092 · PDF page 286 · book page 264 · b08 · [[#Evidence r147|evidence]] for [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r148 · Raw 1096–1098 · PDF page 286 · book page 264 · b09 · [[#Evidence r148|evidence]] for [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r149 · Raw 1102–1105 · PDF page 286 · book page 264 · b10 · [[#Evidence r149|evidence]] for [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r150 · Raw 1109–1111 · PDF page 286 · book page 264 · b11 · [[#Evidence r150|evidence]] for [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r151 · Raw 1115–1119 · PDF page 286 · book page 264 · b12 · [[#Evidence r151|evidence]] for [[#^a-9a73674bad9a|a-9a73674bad9a]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r152 · Raw 1123–1130 · PDF page 286 · book page 264 · b13 · [[#Evidence r152|evidence]] for [[#^a-564ad9e6212e|a-564ad9e6212e]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r153 · Raw 1134–1138 · PDF page 286 · book page 264 · b14 · [[#Evidence r153|evidence]] for [[#^a-564ad9e6212e|a-564ad9e6212e]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r154 · Raw 1142–1149 · PDF page 286 · book page 264 · b15 · [[#Evidence r154|evidence]] for [[#^a-564ad9e6212e|a-564ad9e6212e]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r155 · Raw 1153–1157 · PDF page 286 · book page 264 · b16 · [[#Evidence r155|evidence]] for [[#^a-564ad9e6212e|a-564ad9e6212e]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r156 · Raw 1161–1161 · PDF page 286 · book page 264 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r157 · Raw 1165–1168 · PDF page 287 · book page 265 · b01 · navigation · Running heading or folio retained at its original page.
- r158 · Raw 1172–1179 · PDF page 287 · book page 265 · b02 · [[#Evidence r158|evidence]] for [[#^a-9a73674bad9a|a-9a73674bad9a]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r159 · Raw 1183–1201 · PDF page 287 · book page 265 · b03 · [[#Evidence r159|evidence]] for [[#^a-37cb45a79067|a-37cb45a79067]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r160 · Raw 1205–1211 · PDF page 287 · book page 265 · b04 · [[#Evidence r160|evidence]] for [[#^a-f281b1e9bf14|a-f281b1e9bf14]] [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r161 · Raw 1215–1217 · PDF page 287 · book page 265 · b05 · [[#Evidence r161|evidence]] for [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r162 · Raw 1221–1236 · PDF page 287 · book page 265 · b06 · [[#Evidence r162|evidence]] for [[#^a-bd8bb43c124b|a-bd8bb43c124b]]
- r163 · Raw 1240–1240 · PDF page 287 · book page 265 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r164 · Raw 1244–1247 · PDF page 288 · book page 266 · b01 · navigation · Running heading or folio retained at its original page.
- r165 · Raw 1251–1254 · PDF page 288 · book page 266 · b02 · [[#Evidence r165|evidence]] for [[#^a-4f69bb67c43f|a-4f69bb67c43f]]
- r166 · Raw 1258–1265 · PDF page 288 · book page 266 · b03 · [[#Evidence r166|evidence]] for [[#^a-4f69bb67c43f|a-4f69bb67c43f]] [[#^a-5d81c14063af|a-5d81c14063af]]
- r167 · Raw 1269–1277 · PDF page 288 · book page 266 · b04 · [[#Evidence r167|evidence]] for [[#^a-4f69bb67c43f|a-4f69bb67c43f]] [[#^a-5d81c14063af|a-5d81c14063af]]
- r168 · Raw 1281–1291 · PDF page 288 · book page 266 · b05 · [[#Evidence r168|evidence]] for [[#^a-4f69bb67c43f|a-4f69bb67c43f]] [[#^a-5d81c14063af|a-5d81c14063af]]
- r169 · Raw 1295–1299 · PDF page 288 · book page 266 · b06 · [[#Evidence r169|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r170 · Raw 1303–1315 · PDF page 288 · book page 266 · b07 · [[#Evidence r170|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r171 · Raw 1319–1321 · PDF page 288 · book page 266 · b08 · [[#Evidence r171|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r172 · Raw 1325–1328 · PDF page 288 · book page 266 · b09 · [[#Evidence r172|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r173 · Raw 1332–1334 · PDF page 288 · book page 266 · b10 · [[#Evidence r173|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r174 · Raw 1338–1340 · PDF page 288 · book page 266 · b11 · [[#Evidence r174|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r175 · Raw 1344–1346 · PDF page 288 · book page 266 · b12 · [[#Evidence r175|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r176 · Raw 1350–1352 · PDF page 288 · book page 266 · b13 · [[#Evidence r176|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r177 · Raw 1356–1359 · PDF page 288 · book page 266 · b14 · [[#Evidence r177|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r178 · Raw 1363–1366 · PDF page 288 · book page 266 · b15 · [[#Evidence r178|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r179 · Raw 1370–1370 · PDF page 288 · book page 266 · visual evidence · [[#Evidence r179|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r180 · Raw 1374–1377 · PDF page 289 · book page 267 · b01 · navigation · Running heading or folio retained at its original page.
- r181 · Raw 1381–1383 · PDF page 289 · book page 267 · b02 · [[#Evidence r181|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r182 · Raw 1387–1389 · PDF page 289 · book page 267 · b03 · [[#Evidence r182|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r183 · Raw 1393–1396 · PDF page 289 · book page 267 · b04 · [[#Evidence r183|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r184 · Raw 1400–1402 · PDF page 289 · book page 267 · b05 · [[#Evidence r184|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r185 · Raw 1406–1408 · PDF page 289 · book page 267 · b06 · [[#Evidence r185|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r186 · Raw 1412–1414 · PDF page 289 · book page 267 · b07 · [[#Evidence r186|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r187 · Raw 1418–1420 · PDF page 289 · book page 267 · b08 · [[#Evidence r187|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r188 · Raw 1424–1426 · PDF page 289 · book page 267 · b09 · [[#Evidence r188|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r189 · Raw 1430–1432 · PDF page 289 · book page 267 · b10 · [[#Evidence r189|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r190 · Raw 1436–1438 · PDF page 289 · book page 267 · b11 · [[#Evidence r190|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r191 · Raw 1442–1444 · PDF page 289 · book page 267 · b12 · [[#Evidence r191|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r192 · Raw 1448–1450 · PDF page 289 · book page 267 · b13 · [[#Evidence r192|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r193 · Raw 1454–1456 · PDF page 289 · book page 267 · b14 · [[#Evidence r193|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r194 · Raw 1460–1462 · PDF page 289 · book page 267 · b15 · [[#Evidence r194|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r195 · Raw 1466–1468 · PDF page 289 · book page 267 · b16 · [[#Evidence r195|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r196 · Raw 1472–1474 · PDF page 289 · book page 267 · b17 · [[#Evidence r196|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r197 · Raw 1478–1480 · PDF page 289 · book page 267 · b18 · [[#Evidence r197|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r198 · Raw 1484–1486 · PDF page 289 · book page 267 · b19 · [[#Evidence r198|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r199 · Raw 1490–1492 · PDF page 289 · book page 267 · b20 · [[#Evidence r199|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r200 · Raw 1496–1498 · PDF page 289 · book page 267 · b21 · [[#Evidence r200|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r201 · Raw 1502–1518 · PDF page 289 · book page 267 · b22 · [[#Evidence r201|evidence]] for [[#^a-4f69bb67c43f|a-4f69bb67c43f]] [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r202 · Raw 1522–1525 · PDF page 289 · book page 267 · b23 · [[#Evidence r202|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r203 · Raw 1529–1531 · PDF page 289 · book page 267 · b24 · [[#Evidence r203|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r204 · Raw 1535–1538 · PDF page 289 · book page 267 · b25 · [[#Evidence r204|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r205 · Raw 1542–1544 · PDF page 289 · book page 267 · b26 · [[#Evidence r205|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r206 · Raw 1548–1553 · PDF page 289 · book page 267 · b27 · [[#Evidence r206|evidence]] for [[#^a-4f69bb67c43f|a-4f69bb67c43f]] [[#^a-5d81c14063af|a-5d81c14063af]]
- r207 · Raw 1557–1560 · PDF page 289 · book page 267 · b28 · [[#Evidence r207|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r208 · Raw 1564–1566 · PDF page 289 · book page 267 · b29 · [[#Evidence r208|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r209 · Raw 1570–1572 · PDF page 289 · book page 267 · b30 · [[#Evidence r209|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r210 · Raw 1576–1580 · PDF page 289 · book page 267 · b31 · [[#Evidence r210|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r211 · Raw 1584–1586 · PDF page 289 · book page 267 · b32 · [[#Evidence r211|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r212 · Raw 1590–1592 · PDF page 289 · book page 267 · b33 · [[#Evidence r212|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r213 · Raw 1596–1598 · PDF page 289 · book page 267 · b34 · [[#Evidence r213|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r214 · Raw 1602–1604 · PDF page 289 · book page 267 · b35 · [[#Evidence r214|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r215 · Raw 1608–1608 · PDF page 289 · book page 267 · visual evidence · [[#Evidence r215|evidence]] for [[#^a-7e35fb4415e7|a-7e35fb4415e7]]
- r216 · Raw 1612–1615 · PDF page 290 · book page 268 · b01 · navigation · Running heading or folio retained at its original page.
- r217 · Raw 1619–1621 · PDF page 290 · book page 268 · b02 · [[#Evidence r217|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r218 · Raw 1625–1628 · PDF page 290 · book page 268 · b03 · [[#Evidence r218|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r219 · Raw 1632–1634 · PDF page 290 · book page 268 · b04 · [[#Evidence r219|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r220 · Raw 1638–1640 · PDF page 290 · book page 268 · b05 · [[#Evidence r220|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r221 · Raw 1644–1646 · PDF page 290 · book page 268 · b06 · [[#Evidence r221|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r222 · Raw 1650–1653 · PDF page 290 · book page 268 · b07 · [[#Evidence r222|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r223 · Raw 1657–1663 · PDF page 290 · book page 268 · b08 · [[#Evidence r223|evidence]] for [[#^a-4f69bb67c43f|a-4f69bb67c43f]] [[#^a-5d81c14063af|a-5d81c14063af]]
- r224 · Raw 1667–1670 · PDF page 290 · book page 268 · b09 · [[#Evidence r224|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r225 · Raw 1674–1676 · PDF page 290 · book page 268 · b10 · [[#Evidence r225|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r226 · Raw 1680–1682 · PDF page 290 · book page 268 · b11 · [[#Evidence r226|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r227 · Raw 1686–1689 · PDF page 290 · book page 268 · b12 · [[#Evidence r227|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r228 · Raw 1693–1698 · PDF page 290 · book page 268 · b13 · [[#Evidence r228|evidence]] for [[#^a-60d696d40fac|a-60d696d40fac]] [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r229 · Raw 1702–1704 · PDF page 290 · book page 268 · b14 · [[#Evidence r229|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r230 · Raw 1708–1710 · PDF page 290 · book page 268 · b15 · [[#Evidence r230|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r231 · Raw 1714–1716 · PDF page 290 · book page 268 · b16 · [[#Evidence r231|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r232 · Raw 1720–1722 · PDF page 290 · book page 268 · b17 · [[#Evidence r232|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r233 · Raw 1726–1728 · PDF page 290 · book page 268 · b18 · [[#Evidence r233|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r234 · Raw 1732–1734 · PDF page 290 · book page 268 · b19 · [[#Evidence r234|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r235 · Raw 1738–1740 · PDF page 290 · book page 268 · b20 · [[#Evidence r235|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r236 · Raw 1744–1746 · PDF page 290 · book page 268 · b21 · [[#Evidence r236|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r237 · Raw 1750–1752 · PDF page 290 · book page 268 · b22 · [[#Evidence r237|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r238 · Raw 1756–1759 · PDF page 290 · book page 268 · b23 · [[#Evidence r238|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r239 · Raw 1763–1766 · PDF page 290 · book page 268 · b24 · [[#Evidence r239|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r240 · Raw 1770–1772 · PDF page 290 · book page 268 · b25 · [[#Evidence r240|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r241 · Raw 1776–1778 · PDF page 290 · book page 268 · b26 · [[#Evidence r241|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r242 · Raw 1782–1784 · PDF page 290 · book page 268 · b27 · [[#Evidence r242|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r243 · Raw 1788–1791 · PDF page 290 · book page 268 · b28 · [[#Evidence r243|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r244 · Raw 1795–1798 · PDF page 290 · book page 268 · b29 · [[#Evidence r244|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r245 · Raw 1802–1805 · PDF page 290 · book page 268 · b30 · [[#Evidence r245|evidence]] for [[#^a-60d696d40fac|a-60d696d40fac]] [[#^a-742c370fa63a|a-742c370fa63a]] [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r246 · Raw 1809–1812 · PDF page 290 · book page 268 · b31 · [[#Evidence r246|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r247 · Raw 1816–1818 · PDF page 290 · book page 268 · b32 · [[#Evidence r247|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r248 · Raw 1822–1825 · PDF page 290 · book page 268 · b33 · [[#Evidence r248|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r249 · Raw 1829–1831 · PDF page 290 · book page 268 · b34 · [[#Evidence r249|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r250 · Raw 1835–1837 · PDF page 290 · book page 268 · b35 · [[#Evidence r250|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r251 · Raw 1841–1847 · PDF page 290 · book page 268 · b36 · [[#Evidence r251|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r252 · Raw 1851–1854 · PDF page 290 · book page 268 · b37 · [[#Evidence r252|evidence]] for [[#^a-c1d2e1e11aa0|a-c1d2e1e11aa0]]
- r253 · Raw 1858–1858 · PDF page 290 · book page 268 · visual evidence · [[#Evidence r253|evidence]] for [[#^a-5d81c14063af|a-5d81c14063af]]
- r254 · Raw 1862–1865 · PDF page 291 · book page 269 · b01 · navigation · Running heading or folio retained at its original page.
- r255 · Raw 1869–1871 · PDF page 291 · book page 269 · b02 · [[#Evidence r255|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r256 · Raw 1875–1877 · PDF page 291 · book page 269 · b03 · [[#Evidence r256|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r257 · Raw 1881–1883 · PDF page 291 · book page 269 · b04 · [[#Evidence r257|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r258 · Raw 1887–1890 · PDF page 291 · book page 269 · b05 · [[#Evidence r258|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r259 · Raw 1894–1896 · PDF page 291 · book page 269 · b06 · [[#Evidence r259|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r260 · Raw 1900–1902 · PDF page 291 · book page 269 · b07 · [[#Evidence r260|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r261 · Raw 1906–1908 · PDF page 291 · book page 269 · b08 · [[#Evidence r261|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r262 · Raw 1912–1914 · PDF page 291 · book page 269 · b09 · [[#Evidence r262|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r263 · Raw 1918–1920 · PDF page 291 · book page 269 · b10 · [[#Evidence r263|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r264 · Raw 1924–1932 · PDF page 291 · book page 269 · b11 · [[#Evidence r264|evidence]] for [[#^a-60d696d40fac|a-60d696d40fac]] [[#^a-742c370fa63a|a-742c370fa63a]] [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r265 · Raw 1936–1939 · PDF page 291 · book page 269 · b12 · [[#Evidence r265|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r266 · Raw 1943–1945 · PDF page 291 · book page 269 · b13 · [[#Evidence r266|evidence]] for [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r267 · Raw 1949–1957 · PDF page 291 · book page 269 · b14 · [[#Evidence r267|evidence]] for [[#^a-742c370fa63a|a-742c370fa63a]] [[#^a-aa963ea66fef|a-aa963ea66fef]] [[#^a-135f29ecbd40|a-135f29ecbd40]]
- r268 · Raw 1961–1967 · PDF page 291 · book page 269 · b15 · [[#Evidence r268|evidence]] for [[#^a-aa963ea66fef|a-aa963ea66fef]] [[#^a-819d36711875|a-819d36711875]]
- r269 · Raw 1971–1973 · PDF page 291 · book page 269 · b16 · [[#Evidence r269|evidence]] for [[#^a-819d36711875|a-819d36711875]]
- r270 · Raw 1977–1980 · PDF page 291 · book page 269 · b17 · [[#Evidence r270|evidence]] for [[#^a-819d36711875|a-819d36711875]]
- r271 · Raw 1984–1986 · PDF page 291 · book page 269 · b18 · [[#Evidence r271|evidence]] for [[#^a-819d36711875|a-819d36711875]]
- r272 · Raw 1990–1992 · PDF page 291 · book page 269 · b19 · [[#Evidence r272|evidence]] for [[#^a-819d36711875|a-819d36711875]]
- r273 · Raw 1996–1999 · PDF page 291 · book page 269 · b20 · [[#Evidence r273|evidence]] for [[#^a-819d36711875|a-819d36711875]]
- r274 · Raw 2003–2008 · PDF page 291 · book page 269 · b21 · [[#Evidence r274|evidence]] for [[#^a-819d36711875|a-819d36711875]]
- r275 · Raw 2012–2015 · PDF page 291 · book page 269 · b22 · [[#Evidence r275|evidence]] for [[#^a-e9c3a2e0c25b|a-e9c3a2e0c25b]]
- r276 · Raw 2019–2024 · PDF page 291 · book page 269 · b23 · [[#Evidence r276|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r277 · Raw 2028–2028 · PDF page 291 · book page 269 · visual evidence · [[#Evidence r277|evidence]] for [[#^a-819d36711875|a-819d36711875]]
- r278 · Raw 2032–2035 · PDF page 292 · book page 270 · b01 · navigation · Running heading or folio retained at its original page.
- r279 · Raw 2039–2049 · PDF page 292 · book page 270 · b02 · [[#Evidence r279|evidence]] for [[#^a-e9c3a2e0c25b|a-e9c3a2e0c25b]] [[#^a-83fd4a162408|a-83fd4a162408]]
- r280 · Raw 2053–2062 · PDF page 292 · book page 270 · b03 · [[#Evidence r280|evidence]] for [[#^a-e9c3a2e0c25b|a-e9c3a2e0c25b]] [[#^a-83fd4a162408|a-83fd4a162408]]
- r281 · Raw 2066–2071 · PDF page 292 · book page 270 · b04 · [[#Evidence r281|evidence]] for [[#^a-e9c3a2e0c25b|a-e9c3a2e0c25b]] [[#^a-83fd4a162408|a-83fd4a162408]]
- r282 · Raw 2075–2077 · PDF page 292 · book page 270 · b05 · [[#Evidence r282|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r283 · Raw 2081–2083 · PDF page 292 · book page 270 · b06 · [[#Evidence r283|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r284 · Raw 2087–2089 · PDF page 292 · book page 270 · b07 · [[#Evidence r284|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r285 · Raw 2093–2095 · PDF page 292 · book page 270 · b08 · [[#Evidence r285|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r286 · Raw 2099–2101 · PDF page 292 · book page 270 · b09 · [[#Evidence r286|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r287 · Raw 2105–2107 · PDF page 292 · book page 270 · b10 · [[#Evidence r287|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r288 · Raw 2111–2113 · PDF page 292 · book page 270 · b11 · [[#Evidence r288|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r289 · Raw 2117–2119 · PDF page 292 · book page 270 · b12 · [[#Evidence r289|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r290 · Raw 2123–2125 · PDF page 292 · book page 270 · b13 · [[#Evidence r290|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r291 · Raw 2129–2132 · PDF page 292 · book page 270 · b14 · [[#Evidence r291|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r292 · Raw 2136–2138 · PDF page 292 · book page 270 · b15 · [[#Evidence r292|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r293 · Raw 2142–2144 · PDF page 292 · book page 270 · b16 · [[#Evidence r293|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r294 · Raw 2148–2150 · PDF page 292 · book page 270 · b17 · [[#Evidence r294|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r295 · Raw 2154–2156 · PDF page 292 · book page 270 · b18 · [[#Evidence r295|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r296 · Raw 2160–2162 · PDF page 292 · book page 270 · b19 · [[#Evidence r296|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r297 · Raw 2166–2168 · PDF page 292 · book page 270 · b20 · [[#Evidence r297|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r298 · Raw 2172–2174 · PDF page 292 · book page 270 · b21 · [[#Evidence r298|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r299 · Raw 2178–2181 · PDF page 292 · book page 270 · b22 · [[#Evidence r299|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r300 · Raw 2185–2188 · PDF page 292 · book page 270 · b23 · [[#Evidence r300|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r301 · Raw 2192–2194 · PDF page 292 · book page 270 · b24 · [[#Evidence r301|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r302 · Raw 2198–2200 · PDF page 292 · book page 270 · b25 · [[#Evidence r302|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r303 · Raw 2204–2206 · PDF page 292 · book page 270 · b26 · [[#Evidence r303|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r304 · Raw 2210–2212 · PDF page 292 · book page 270 · b27 · [[#Evidence r304|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r305 · Raw 2216–2218 · PDF page 292 · book page 270 · b28 · [[#Evidence r305|evidence]] for [[#^a-83fd4a162408|a-83fd4a162408]]
- r306 · Raw 2222–2227 · PDF page 292 · book page 270 · b29 · [[#Evidence r306|evidence]] for [[#^a-895bb9c0e88c|a-895bb9c0e88c]] [[#^a-83fd4a162408|a-83fd4a162408]]
- r307 · Raw 2231–2234 · PDF page 292 · book page 270 · b30 · [[#Evidence r307|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r308 · Raw 2238–2240 · PDF page 292 · book page 270 · b31 · [[#Evidence r308|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r309 · Raw 2244–2247 · PDF page 292 · book page 270 · b32 · [[#Evidence r309|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r310 · Raw 2251–2254 · PDF page 292 · book page 270 · b33 · [[#Evidence r310|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r311 · Raw 2258–2260 · PDF page 292 · book page 270 · b34 · [[#Evidence r311|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r312 · Raw 2264–2266 · PDF page 292 · book page 270 · b35 · [[#Evidence r312|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r313 · Raw 2270–2272 · PDF page 292 · book page 270 · b36 · [[#Evidence r313|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r314 · Raw 2276–2280 · PDF page 292 · book page 270 · b37 · [[#Evidence r314|evidence]] for [[#^a-895bb9c0e88c|a-895bb9c0e88c]] [[#^a-1f9099f46755|a-1f9099f46755]]
- r315 · Raw 2284–2284 · PDF page 292 · book page 270 · visual evidence · [[#Evidence r315|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r316 · Raw 2288–2291 · PDF page 293 · book page 271 · b01 · navigation · Running heading or folio retained at its original page.
- r317 · Raw 2295–2297 · PDF page 293 · book page 271 · b02 · [[#Evidence r317|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r318 · Raw 2301–2303 · PDF page 293 · book page 271 · b03 · [[#Evidence r318|evidence]] for [[#^a-1f9099f46755|a-1f9099f46755]]
- r319 · Raw 2307–2310 · PDF page 293 · book page 271 · b04 · [[#Evidence r319|evidence]] for [[#^a-085195715cc6|a-085195715cc6]] [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r320 · Raw 2314–2316 · PDF page 293 · book page 271 · b05 · [[#Evidence r320|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r321 · Raw 2320–2322 · PDF page 293 · book page 271 · b06 · [[#Evidence r321|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r322 · Raw 2326–2328 · PDF page 293 · book page 271 · b07 · [[#Evidence r322|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r323 · Raw 2332–2334 · PDF page 293 · book page 271 · b08 · [[#Evidence r323|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r324 · Raw 2338–2342 · PDF page 293 · book page 271 · b09 · [[#Evidence r324|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r325 · Raw 2346–2358 · PDF page 293 · book page 271 · b10 · [[#Evidence r325|evidence]] for [[#^a-085195715cc6|a-085195715cc6]] [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r326 · Raw 2362–2365 · PDF page 293 · book page 271 · b11 · [[#Evidence r326|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r327 · Raw 2369–2374 · PDF page 293 · book page 271 · b12 · [[#Evidence r327|evidence]] for [[#^a-085195715cc6|a-085195715cc6]] [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r328 · Raw 2378–2381 · PDF page 293 · book page 271 · b13 · [[#Evidence r328|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r329 · Raw 2385–2389 · PDF page 293 · book page 271 · b14 · [[#Evidence r329|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r330 · Raw 2393–2395 · PDF page 293 · book page 271 · b15 · [[#Evidence r330|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]] [[#^a-9bb3ebf713c6|a-9bb3ebf713c6]]
- r331 · Raw 2399–2402 · PDF page 293 · book page 271 · b16 · [[#Evidence r331|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r332 · Raw 2406–2413 · PDF page 293 · book page 271 · b17 · [[#Evidence r332|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r333 · Raw 2417–2423 · PDF page 293 · book page 271 · b18 · [[#Evidence r333|evidence]] for [[#^a-085195715cc6|a-085195715cc6]] [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r334 · Raw 2427–2430 · PDF page 293 · book page 271 · b19 · [[#Evidence r334|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r335 · Raw 2434–2437 · PDF page 293 · book page 271 · b20 · [[#Evidence r335|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r336 · Raw 2441–2448 · PDF page 293 · book page 271 · b21 · [[#Evidence r336|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r337 · Raw 2452–2454 · PDF page 293 · book page 271 · b22 · [[#Evidence r337|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]] [[#^a-9bb3ebf713c6|a-9bb3ebf713c6]]
- r338 · Raw 2458–2461 · PDF page 293 · book page 271 · b23 · [[#Evidence r338|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r339 · Raw 2465–2469 · PDF page 293 · book page 271 · b24 · [[#Evidence r339|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r340 · Raw 2473–2479 · PDF page 293 · book page 271 · b25 · [[#Evidence r340|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r341 · Raw 2483–2486 · PDF page 293 · book page 271 · b26 · [[#Evidence r341|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r342 · Raw 2490–2497 · PDF page 293 · book page 271 · b27 · [[#Evidence r342|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r343 · Raw 2501–2501 · PDF page 293 · book page 271 · visual evidence · [[#Evidence r343|evidence]] for [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r344 · Raw 2505–2508 · PDF page 294 · book page 272 · b01 · navigation · Running heading or folio retained at its original page.
- r345 · Raw 2512–2518 · PDF page 294 · book page 272 · b02 · [[#Evidence r345|evidence]] for [[#^a-085195715cc6|a-085195715cc6]] [[#^a-81ace7e644a9|a-81ace7e644a9]]
- r346 · Raw 2522–2532 · PDF page 294 · book page 272 · b03 · [[#Evidence r346|evidence]] for [[#^a-a217e2d8eae7|a-a217e2d8eae7]] [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r347 · Raw 2536–2538 · PDF page 294 · book page 272 · b04 · [[#Evidence r347|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r348 · Raw 2542–2544 · PDF page 294 · book page 272 · b05 · [[#Evidence r348|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r349 · Raw 2548–2550 · PDF page 294 · book page 272 · b06 · [[#Evidence r349|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r350 · Raw 2554–2556 · PDF page 294 · book page 272 · b07 · [[#Evidence r350|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r351 · Raw 2560–2562 · PDF page 294 · book page 272 · b08 · [[#Evidence r351|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r352 · Raw 2566–2568 · PDF page 294 · book page 272 · b09 · [[#Evidence r352|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r353 · Raw 2572–2574 · PDF page 294 · book page 272 · b10 · [[#Evidence r353|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r354 · Raw 2578–2580 · PDF page 294 · book page 272 · b11 · [[#Evidence r354|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r355 · Raw 2584–2586 · PDF page 294 · book page 272 · b12 · [[#Evidence r355|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r356 · Raw 2590–2592 · PDF page 294 · book page 272 · b13 · [[#Evidence r356|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r357 · Raw 2596–2598 · PDF page 294 · book page 272 · b14 · [[#Evidence r357|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r358 · Raw 2602–2604 · PDF page 294 · book page 272 · b15 · [[#Evidence r358|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r359 · Raw 2608–2610 · PDF page 294 · book page 272 · b16 · [[#Evidence r359|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r360 · Raw 2614–2616 · PDF page 294 · book page 272 · b17 · [[#Evidence r360|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r361 · Raw 2620–2622 · PDF page 294 · book page 272 · b18 · [[#Evidence r361|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r362 · Raw 2626–2628 · PDF page 294 · book page 272 · b19 · [[#Evidence r362|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r363 · Raw 2632–2634 · PDF page 294 · book page 272 · b20 · [[#Evidence r363|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r364 · Raw 2638–2640 · PDF page 294 · book page 272 · b21 · [[#Evidence r364|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r365 · Raw 2644–2646 · PDF page 294 · book page 272 · b22 · [[#Evidence r365|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r366 · Raw 2650–2652 · PDF page 294 · book page 272 · b23 · [[#Evidence r366|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r367 · Raw 2656–2658 · PDF page 294 · book page 272 · b24 · [[#Evidence r367|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r368 · Raw 2662–2664 · PDF page 294 · book page 272 · b25 · [[#Evidence r368|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r369 · Raw 2668–2670 · PDF page 294 · book page 272 · b26 · [[#Evidence r369|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r370 · Raw 2674–2677 · PDF page 294 · book page 272 · b27 · [[#Evidence r370|evidence]] for [[#^a-a217e2d8eae7|a-a217e2d8eae7]] [[#^a-681b66d138e3|a-681b66d138e3]] [[#^a-8a048ce9b16b|a-8a048ce9b16b]]
- r371 · Raw 2681–2688 · PDF page 294 · book page 272 · b28 · [[#Evidence r371|evidence]] for [[#^a-895bb9c0e88c|a-895bb9c0e88c]] [[#^a-8a048ce9b16b|a-8a048ce9b16b]]
- r372 · Raw 2692–2703 · PDF page 294 · book page 272 · b29 · [[#Evidence r372|evidence]] for [[#^a-895bb9c0e88c|a-895bb9c0e88c]] [[#^a-8a048ce9b16b|a-8a048ce9b16b]]
- r373 · Raw 2707–2711 · PDF page 294 · book page 272 · b30 · [[#Evidence r373|evidence]] for [[#^a-895bb9c0e88c|a-895bb9c0e88c]] [[#^a-8a048ce9b16b|a-8a048ce9b16b]]
- r374 · Raw 2715–2715 · PDF page 294 · book page 272 · visual evidence · [[#Evidence r374|evidence]] for [[#^a-b67aff7c49cc|a-b67aff7c49cc]]
- r375 · Raw 2719–2722 · PDF page 295 · book page 273 · b01 · navigation · Running heading or folio retained at its original page.
- r376 · Raw 2726–2729 · PDF page 295 · book page 273 · b02 · [[#Evidence r376|evidence]] for [[#^a-8a048ce9b16b|a-8a048ce9b16b]]
- r377 · Raw 2733–2742 · PDF page 295 · book page 273 · b03 · [[#Evidence r377|evidence]] for [[#^a-a217e2d8eae7|a-a217e2d8eae7]] [[#^a-8a048ce9b16b|a-8a048ce9b16b]]
- r378 · Raw 2746–2748 · PDF page 295 · book page 273 · b04 · [[#Evidence r378|evidence]] for [[#^a-cf3c280d0c55|a-cf3c280d0c55]] [[#^a-3709eea4d145|a-3709eea4d145]] [[#^a-ca7dab6c6071|a-ca7dab6c6071]]
- r379 · Raw 2752–2755 · PDF page 295 · book page 273 · b05 · [[#Evidence r379|evidence]] for [[#^a-3709eea4d145|a-3709eea4d145]]
- r380 · Raw 2759–2762 · PDF page 295 · book page 273 · b06 · [[#Evidence r380|evidence]] for [[#^a-3709eea4d145|a-3709eea4d145]]
- r381 · Raw 2766–2768 · PDF page 295 · book page 273 · b07 · [[#Evidence r381|evidence]] for [[#^a-3709eea4d145|a-3709eea4d145]]
- r382 · Raw 2772–2774 · PDF page 295 · book page 273 · b08 · [[#Evidence r382|evidence]] for [[#^a-3709eea4d145|a-3709eea4d145]]
- r383 · Raw 2778–2782 · PDF page 295 · book page 273 · b09 · [[#Evidence r383|evidence]] for [[#^a-3709eea4d145|a-3709eea4d145]]
- r384 · Raw 2786–2800 · PDF page 295 · book page 273 · b10 · [[#Evidence r384|evidence]] for [[#^a-cf3c280d0c55|a-cf3c280d0c55]] [[#^a-3709eea4d145|a-3709eea4d145]]
- r385 · Raw 2804–2810 · PDF page 295 · book page 273 · b11 · [[#Evidence r385|evidence]] for [[#^a-cf3c280d0c55|a-cf3c280d0c55]] [[#^a-3709eea4d145|a-3709eea4d145]]
- r386 · Raw 2814–2832 · PDF page 295 · book page 273 · b12 · [[#Evidence r386|evidence]] for [[#^a-3709eea4d145|a-3709eea4d145]] [[#^a-ca7dab6c6071|a-ca7dab6c6071]]
- r387 · Raw 2836–2836 · PDF page 295 · book page 273 · visual evidence · [[#Evidence r387|evidence]] for [[#^a-3709eea4d145|a-3709eea4d145]]
- r388 · Raw 2840–2843 · PDF page 296 · book page 274 · b01 · navigation · Running heading or folio retained at its original page.
- r389 · Raw 2847–2855 · PDF page 296 · book page 274 · b02 · [[#Evidence r389|evidence]] for [[#^a-a217e2d8eae7|a-a217e2d8eae7]] [[#^a-3709eea4d145|a-3709eea4d145]]
- r390 · Raw 2859–2864 · PDF page 296 · book page 274 · b03 · [[#Evidence r390|evidence]] for [[#^a-a217e2d8eae7|a-a217e2d8eae7]] [[#^a-3709eea4d145|a-3709eea4d145]]
- r391 · Raw 2868–2871 · PDF page 296 · book page 274 · b04 · [[#Evidence r391|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]]
- r392 · Raw 2875–2889 · PDF page 296 · book page 274 · b05 · [[#Evidence r392|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-05176a286faa|a-05176a286faa]]
- r393 · Raw 2893–2896 · PDF page 296 · book page 274 · b06 · [[#Evidence r393|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r394 · Raw 2900–2905 · PDF page 296 · book page 274 · b07 · [[#Evidence r394|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r395 · Raw 2909–2915 · PDF page 296 · book page 274 · b08 · [[#Evidence r395|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r396 · Raw 2919–2921 · PDF page 296 · book page 274 · b09 · [[#Evidence r396|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r397 · Raw 2925–2931 · PDF page 296 · book page 274 · b10 · [[#Evidence r397|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r398 · Raw 2935–2938 · PDF page 296 · book page 274 · b11 · [[#Evidence r398|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r399 · Raw 2942–2945 · PDF page 296 · book page 274 · b12 · [[#Evidence r399|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r400 · Raw 2949–2949 · PDF page 296 · book page 274 · visual evidence · [[#Evidence r400|evidence]] for [[#^a-05176a286faa|a-05176a286faa]]
- r401 · Raw 2953–2956 · PDF page 297 · book page 275 · b01 · navigation · Running heading or folio retained at its original page.
- r402 · Raw 2960–2969 · PDF page 297 · book page 275 · b02 · [[#Evidence r402|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-05176a286faa|a-05176a286faa]]
- r403 · Raw 2973–2981 · PDF page 297 · book page 275 · b03 · [[#Evidence r403|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-05176a286faa|a-05176a286faa]] [[#^a-ef35247f679d|a-ef35247f679d]]
- r404 · Raw 2985–2993 · PDF page 297 · book page 275 · b04 · [[#Evidence r404|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-05176a286faa|a-05176a286faa]] [[#^a-ef35247f679d|a-ef35247f679d]]
- r405 · Raw 2997–3003 · PDF page 297 · book page 275 · b05 · [[#Evidence r405|evidence]] for [[#^a-e861a8b50eac|a-e861a8b50eac]] [[#^a-6719e303ddea|a-6719e303ddea]]
- r406 · Raw 3007–3009 · PDF page 297 · book page 275 · b06 · [[#Evidence r406|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]]
- r407 · Raw 3013–3015 · PDF page 297 · book page 275 · b07 · [[#Evidence r407|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]]
- r408 · Raw 3019–3021 · PDF page 297 · book page 275 · b08 · [[#Evidence r408|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]]
- r409 · Raw 3025–3027 · PDF page 297 · book page 275 · b09 · [[#Evidence r409|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]]
- r410 · Raw 3031–3034 · PDF page 297 · book page 275 · b10 · [[#Evidence r410|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]] [[#^a-62c23524ee57|a-62c23524ee57]]
- r411 · Raw 3038–3040 · PDF page 297 · book page 275 · b11 · [[#Evidence r411|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]] [[#^a-62c23524ee57|a-62c23524ee57]]
- r412 · Raw 3044–3046 · PDF page 297 · book page 275 · b12 · [[#Evidence r412|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]]
- r413 · Raw 3050–3052 · PDF page 297 · book page 275 · b13 · [[#Evidence r413|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]]
- r414 · Raw 3056–3058 · PDF page 297 · book page 275 · b14 · [[#Evidence r414|evidence]] for [[#^a-6719e303ddea|a-6719e303ddea]]
- r415 · Raw 3062–3066 · PDF page 297 · book page 275 · b15 · [[#Evidence r415|evidence]] for [[#^a-e861a8b50eac|a-e861a8b50eac]] [[#^a-6719e303ddea|a-6719e303ddea]]
- r416 · Raw 3070–3076 · PDF page 297 · book page 275 · b16 · [[#Evidence r416|evidence]] for [[#^a-e861a8b50eac|a-e861a8b50eac]] [[#^a-c719c9dabf07|a-c719c9dabf07]] [[#^a-93fc291388ec|a-93fc291388ec]]
- r417 · Raw 3080–3086 · PDF page 297 · book page 275 · b17 · [[#Evidence r417|evidence]] for [[#^a-8760ee9d524e|a-8760ee9d524e]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r418 · Raw 3090–3090 · PDF page 297 · book page 275 · visual evidence · [[#Evidence r418|evidence]] for [[#^a-62c23524ee57|a-62c23524ee57]]
- r419 · Raw 3094–3097 · PDF page 298 · book page 276 · b01 · navigation · Running heading or folio retained at its original page.
- r420 · Raw 3101–3103 · PDF page 298 · book page 276 · b02 · [[#Evidence r420|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r421 · Raw 3107–3111 · PDF page 298 · book page 276 · b03 · [[#Evidence r421|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r422 · Raw 3115–3118 · PDF page 298 · book page 276 · b04 · [[#Evidence r422|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r423 · Raw 3122–3124 · PDF page 298 · book page 276 · b05 · [[#Evidence r423|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r424 · Raw 3128–3132 · PDF page 298 · book page 276 · b06 · [[#Evidence r424|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r425 · Raw 3136–3138 · PDF page 298 · book page 276 · b07 · [[#Evidence r425|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r426 · Raw 3142–3145 · PDF page 298 · book page 276 · b08 · [[#Evidence r426|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r427 · Raw 3149–3151 · PDF page 298 · book page 276 · b09 · [[#Evidence r427|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r428 · Raw 3155–3157 · PDF page 298 · book page 276 · b10 · [[#Evidence r428|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r429 · Raw 3161–3163 · PDF page 298 · book page 276 · b11 · [[#Evidence r429|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r430 · Raw 3167–3169 · PDF page 298 · book page 276 · b12 · [[#Evidence r430|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r431 · Raw 3173–3180 · PDF page 298 · book page 276 · b13 · [[#Evidence r431|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r432 · Raw 3184–3187 · PDF page 298 · book page 276 · b14 · [[#Evidence r432|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r433 · Raw 3191–3197 · PDF page 298 · book page 276 · b15 · [[#Evidence r433|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r434 · Raw 3201–3207 · PDF page 298 · book page 276 · b16 · [[#Evidence r434|evidence]] for [[#^a-8760ee9d524e|a-8760ee9d524e]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r435 · Raw 3211–3216 · PDF page 298 · book page 276 · b17 · [[#Evidence r435|evidence]] for [[#^a-8760ee9d524e|a-8760ee9d524e]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r436 · Raw 3220–3225 · PDF page 298 · book page 276 · b18 · [[#Evidence r436|evidence]] for [[#^a-8760ee9d524e|a-8760ee9d524e]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r437 · Raw 3229–3238 · PDF page 298 · book page 276 · b19 · [[#Evidence r437|evidence]] for [[#^a-8760ee9d524e|a-8760ee9d524e]] [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r438 · Raw 3242–3245 · PDF page 298 · book page 276 · b20 · [[#Evidence r438|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r439 · Raw 3249–3249 · PDF page 298 · book page 276 · visual evidence · [[#Evidence r439|evidence]] for [[#^a-a915a8b7c988|a-a915a8b7c988]]
- r440 · Raw 3253–3256 · PDF page 299 · book page 277 · b01 · navigation · Running heading or folio retained at its original page.
- r441 · Raw 3260–3262 · PDF page 299 · book page 277 · b02 · [[#Evidence r441|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r442 · Raw 3266–3268 · PDF page 299 · book page 277 · b03 · [[#Evidence r442|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r443 · Raw 3272–3274 · PDF page 299 · book page 277 · b04 · [[#Evidence r443|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r444 · Raw 3278–3280 · PDF page 299 · book page 277 · b05 · [[#Evidence r444|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r445 · Raw 3284–3287 · PDF page 299 · book page 277 · b06 · [[#Evidence r445|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r446 · Raw 3291–3294 · PDF page 299 · book page 277 · b07 · [[#Evidence r446|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r447 · Raw 3298–3301 · PDF page 299 · book page 277 · b08 · [[#Evidence r447|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r448 · Raw 3305–3308 · PDF page 299 · book page 277 · b09 · [[#Evidence r448|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r449 · Raw 3312–3314 · PDF page 299 · book page 277 · b10 · [[#Evidence r449|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r450 · Raw 3318–3320 · PDF page 299 · book page 277 · b11 · [[#Evidence r450|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r451 · Raw 3324–3326 · PDF page 299 · book page 277 · b12 · [[#Evidence r451|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r452 · Raw 3330–3333 · PDF page 299 · book page 277 · b13 · [[#Evidence r452|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r453 · Raw 3337–3339 · PDF page 299 · book page 277 · b14 · [[#Evidence r453|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r454 · Raw 3343–3346 · PDF page 299 · book page 277 · b15 · [[#Evidence r454|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r455 · Raw 3350–3353 · PDF page 299 · book page 277 · b16 · [[#Evidence r455|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r456 · Raw 3357–3360 · PDF page 299 · book page 277 · b17 · [[#Evidence r456|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r457 · Raw 3364–3367 · PDF page 299 · book page 277 · b18 · [[#Evidence r457|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r458 · Raw 3371–3373 · PDF page 299 · book page 277 · b19 · [[#Evidence r458|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r459 · Raw 3377–3379 · PDF page 299 · book page 277 · b20 · [[#Evidence r459|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r460 · Raw 3383–3385 · PDF page 299 · book page 277 · b21 · [[#Evidence r460|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r461 · Raw 3389–3392 · PDF page 299 · book page 277 · b22 · [[#Evidence r461|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r462 · Raw 3396–3398 · PDF page 299 · book page 277 · b23 · [[#Evidence r462|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r463 · Raw 3402–3404 · PDF page 299 · book page 277 · b24 · [[#Evidence r463|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r464 · Raw 3408–3410 · PDF page 299 · book page 277 · b25 · [[#Evidence r464|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r465 · Raw 3414–3416 · PDF page 299 · book page 277 · b26 · [[#Evidence r465|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r466 · Raw 3420–3424 · PDF page 299 · book page 277 · b27 · [[#Evidence r466|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r467 · Raw 3428–3431 · PDF page 299 · book page 277 · b28 · [[#Evidence r467|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r468 · Raw 3435–3437 · PDF page 299 · book page 277 · b29 · [[#Evidence r468|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r469 · Raw 3441–3444 · PDF page 299 · book page 277 · b30 · [[#Evidence r469|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r470 · Raw 3448–3450 · PDF page 299 · book page 277 · b31 · [[#Evidence r470|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r471 · Raw 3454–3465 · PDF page 299 · book page 277 · b32 · [[#Evidence r471|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-e0698762723c|a-e0698762723c]]
- r472 · Raw 3469–3474 · PDF page 299 · book page 277 · b33 · [[#Evidence r472|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-e0698762723c|a-e0698762723c]]
- r473 · Raw 3478–3488 · PDF page 299 · book page 277 · b34 · [[#Evidence r473|evidence]] for [[#^a-0b3e4f2f6ead|a-0b3e4f2f6ead]] [[#^a-e0698762723c|a-e0698762723c]]
- r474 · Raw 3492–3492 · PDF page 299 · book page 277 · visual evidence · [[#Evidence r474|evidence]] for [[#^a-e0698762723c|a-e0698762723c]]
- r475 · Raw 3496–3499 · PDF page 300 · book page 278 · b01 · navigation · Running heading or folio retained at its original page.
- r476 · Raw 3503–3506 · PDF page 300 · book page 278 · b02 · [[#Evidence r476|evidence]] for [[#^a-3350705c3c11|a-3350705c3c11]] [[#^a-7e0ee1815e33|a-7e0ee1815e33]]
- r477 · Raw 3510–3513 · PDF page 300 · book page 278 · b03 · [[#Evidence r477|evidence]] for [[#^a-7e0ee1815e33|a-7e0ee1815e33]] [[#^a-d1873509636a|a-d1873509636a]] [[#^a-3f9b8f90c2f3|a-3f9b8f90c2f3]]
- r478 · Raw 3517–3524 · PDF page 300 · book page 278 · b04 · [[#Evidence r478|evidence]] for [[#^a-3350705c3c11|a-3350705c3c11]] [[#^a-2bc7d1a6b064|a-2bc7d1a6b064]] [[#^a-7e0ee1815e33|a-7e0ee1815e33]] [[#^a-1847dc4d0a79|a-1847dc4d0a79]] [[#^a-d1873509636a|a-d1873509636a]]
- r479 · Raw 3528–3531 · PDF page 300 · book page 278 · b05 · [[#Evidence r479|evidence]] for [[#^a-7e0ee1815e33|a-7e0ee1815e33]] [[#^a-c58658466c80|a-c58658466c80]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]] [[#^a-3f9b8f90c2f3|a-3f9b8f90c2f3]]
- r480 · Raw 3535–3537 · PDF page 300 · book page 278 · b06 · [[#Evidence r480|evidence]] for [[#^a-c58658466c80|a-c58658466c80]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r481 · Raw 3541–3545 · PDF page 300 · book page 278 · b07 · [[#Evidence r481|evidence]] for [[#^a-c58658466c80|a-c58658466c80]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r482 · Raw 3549–3551 · PDF page 300 · book page 278 · b08 · [[#Evidence r482|evidence]] for [[#^a-c58658466c80|a-c58658466c80]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r483 · Raw 3555–3557 · PDF page 300 · book page 278 · b09 · [[#Evidence r483|evidence]] for [[#^a-c58658466c80|a-c58658466c80]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r484 · Raw 3561–3563 · PDF page 300 · book page 278 · b10 · [[#Evidence r484|evidence]] for [[#^a-c58658466c80|a-c58658466c80]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r485 · Raw 3567–3569 · PDF page 300 · book page 278 · b11 · [[#Evidence r485|evidence]] for [[#^a-c58658466c80|a-c58658466c80]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r486 · Raw 3573–3575 · PDF page 300 · book page 278 · b12 · [[#Evidence r486|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r487 · Raw 3579–3581 · PDF page 300 · book page 278 · b13 · [[#Evidence r487|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r488 · Raw 3585–3587 · PDF page 300 · book page 278 · b14 · [[#Evidence r488|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r489 · Raw 3591–3593 · PDF page 300 · book page 278 · b15 · [[#Evidence r489|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r490 · Raw 3597–3600 · PDF page 300 · book page 278 · b16 · [[#Evidence r490|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r491 · Raw 3604–3606 · PDF page 300 · book page 278 · b17 · [[#Evidence r491|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r492 · Raw 3610–3612 · PDF page 300 · book page 278 · b18 · [[#Evidence r492|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r493 · Raw 3616–3618 · PDF page 300 · book page 278 · b19 · [[#Evidence r493|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r494 · Raw 3622–3625 · PDF page 300 · book page 278 · b20 · [[#Evidence r494|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r495 · Raw 3629–3631 · PDF page 300 · book page 278 · b21 · [[#Evidence r495|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r496 · Raw 3635–3637 · PDF page 300 · book page 278 · b22 · [[#Evidence r496|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r497 · Raw 3641–3643 · PDF page 300 · book page 278 · b23 · [[#Evidence r497|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r498 · Raw 3647–3649 · PDF page 300 · book page 278 · b24 · [[#Evidence r498|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r499 · Raw 3653–3655 · PDF page 300 · book page 278 · b25 · [[#Evidence r499|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r500 · Raw 3659–3661 · PDF page 300 · book page 278 · b26 · [[#Evidence r500|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r501 · Raw 3665–3667 · PDF page 300 · book page 278 · b27 · [[#Evidence r501|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r502 · Raw 3671–3673 · PDF page 300 · book page 278 · b28 · [[#Evidence r502|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r503 · Raw 3677–3679 · PDF page 300 · book page 278 · b29 · [[#Evidence r503|evidence]] for [[#^a-1c6be263c003|a-1c6be263c003]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r504 · Raw 3683–3685 · PDF page 300 · book page 278 · b30 · [[#Evidence r504|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r505 · Raw 3689–3691 · PDF page 300 · book page 278 · b31 · [[#Evidence r505|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r506 · Raw 3695–3697 · PDF page 300 · book page 278 · b32 · [[#Evidence r506|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r507 · Raw 3701–3703 · PDF page 300 · book page 278 · b33 · [[#Evidence r507|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r508 · Raw 3707–3709 · PDF page 300 · book page 278 · b34 · [[#Evidence r508|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r509 · Raw 3713–3715 · PDF page 300 · book page 278 · b35 · [[#Evidence r509|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r510 · Raw 3719–3721 · PDF page 300 · book page 278 · b36 · [[#Evidence r510|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r511 · Raw 3725–3727 · PDF page 300 · book page 278 · b37 · [[#Evidence r511|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r512 · Raw 3731–3733 · PDF page 300 · book page 278 · b38 · [[#Evidence r512|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r513 · Raw 3737–3739 · PDF page 300 · book page 278 · b39 · [[#Evidence r513|evidence]] for [[#^a-01a6ee0e0590|a-01a6ee0e0590]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r514 · Raw 3743–3748 · PDF page 300 · book page 278 · b40 · [[#Evidence r514|evidence]] for [[#^a-3350705c3c11|a-3350705c3c11]] [[#^a-7e0ee1815e33|a-7e0ee1815e33]] [[#^a-109707b08184|a-109707b08184]] [[#^a-5ecd18d907a9|a-5ecd18d907a9]] [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- r515 · Raw 3752–3754 · PDF page 300 · book page 278 · b41 · [[#Evidence r515|evidence]] for [[#^a-109707b08184|a-109707b08184]] [[#^a-5ecd18d907a9|a-5ecd18d907a9]] [[#^a-589f867e1357|a-589f867e1357]]
- r516 · Raw 3758–3760 · PDF page 300 · book page 278 · b42 · [[#Evidence r516|evidence]] for [[#^a-109707b08184|a-109707b08184]] [[#^a-5ecd18d907a9|a-5ecd18d907a9]] [[#^a-589f867e1357|a-589f867e1357]]
- r517 · Raw 3764–3766 · PDF page 300 · book page 278 · b43 · [[#Evidence r517|evidence]] for [[#^a-109707b08184|a-109707b08184]] [[#^a-5ecd18d907a9|a-5ecd18d907a9]] [[#^a-589f867e1357|a-589f867e1357]]
- r518 · Raw 3770–3772 · PDF page 300 · book page 278 · b44 · [[#Evidence r518|evidence]] for [[#^a-109707b08184|a-109707b08184]] [[#^a-5ecd18d907a9|a-5ecd18d907a9]] [[#^a-589f867e1357|a-589f867e1357]]
- r519 · Raw 3776–3779 · PDF page 300 · book page 278 · b45 · [[#Evidence r519|evidence]] for [[#^a-109707b08184|a-109707b08184]] [[#^a-5ecd18d907a9|a-5ecd18d907a9]] [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r520 · Raw 3783–3785 · PDF page 300 · book page 278 · b46 · [[#Evidence r520|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r521 · Raw 3789–3791 · PDF page 300 · book page 278 · b47 · [[#Evidence r521|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r522 · Raw 3795–3797 · PDF page 300 · book page 278 · b48 · [[#Evidence r522|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r523 · Raw 3801–3803 · PDF page 300 · book page 278 · b49 · [[#Evidence r523|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r524 · Raw 3807–3809 · PDF page 300 · book page 278 · b50 · [[#Evidence r524|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r525 · Raw 3813–3815 · PDF page 300 · book page 278 · b51 · [[#Evidence r525|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r526 · Raw 3819–3821 · PDF page 300 · book page 278 · b52 · [[#Evidence r526|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r527 · Raw 3825–3827 · PDF page 300 · book page 278 · b53 · [[#Evidence r527|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r528 · Raw 3831–3833 · PDF page 300 · book page 278 · b54 · [[#Evidence r528|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r529 · Raw 3837–3839 · PDF page 300 · book page 278 · b55 · [[#Evidence r529|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r530 · Raw 3843–3845 · PDF page 300 · book page 278 · b56 · [[#Evidence r530|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r531 · Raw 3849–3851 · PDF page 300 · book page 278 · b57 · [[#Evidence r531|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r532 · Raw 3855–3857 · PDF page 300 · book page 278 · b58 · [[#Evidence r532|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r533 · Raw 3861–3863 · PDF page 300 · book page 278 · b59 · [[#Evidence r533|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r534 · Raw 3867–3869 · PDF page 300 · book page 278 · b60 · [[#Evidence r534|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r535 · Raw 3873–3875 · PDF page 300 · book page 278 · b61 · [[#Evidence r535|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r536 · Raw 3879–3881 · PDF page 300 · book page 278 · b62 · [[#Evidence r536|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r537 · Raw 3885–3887 · PDF page 300 · book page 278 · b63 · [[#Evidence r537|evidence]] for [[#^a-c4ef6d150d18|a-c4ef6d150d18]] [[#^a-589f867e1357|a-589f867e1357]]
- r538 · Raw 3891–3894 · PDF page 300 · book page 278 · b64 · [[#Evidence r538|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r539 · Raw 3898–3900 · PDF page 300 · book page 278 · b65 · [[#Evidence r539|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r540 · Raw 3904–3906 · PDF page 300 · book page 278 · b66 · [[#Evidence r540|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r541 · Raw 3910–3912 · PDF page 300 · book page 278 · b67 · [[#Evidence r541|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r542 · Raw 3916–3918 · PDF page 300 · book page 278 · b68 · [[#Evidence r542|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r543 · Raw 3922–3924 · PDF page 300 · book page 278 · b69 · [[#Evidence r543|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r544 · Raw 3928–3930 · PDF page 300 · book page 278 · b70 · [[#Evidence r544|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r545 · Raw 3934–3936 · PDF page 300 · book page 278 · b71 · [[#Evidence r545|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r546 · Raw 3940–3942 · PDF page 300 · book page 278 · b72 · [[#Evidence r546|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r547 · Raw 3946–3948 · PDF page 300 · book page 278 · b73 · [[#Evidence r547|evidence]] for [[#^a-11b2462f4209|a-11b2462f4209]] [[#^a-74750d6c8a33|a-74750d6c8a33]] [[#^a-1890ae98052c|a-1890ae98052c]]
- r548 · Raw 3952–3952 · PDF page 300 · book page 278 · visual evidence · [[#Evidence r548|evidence]] for [[#^a-01f0fd7d0d9b|a-01f0fd7d0d9b]]
- s01 · Structured 3–3 · Off-policy Methods with Approximation · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Off-policy Methods with Approximation · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 279 · book page 257 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=279|PDF page 279]]

> ````text
> Chapter 11
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 279 · book page 257 · b03 · lines 18–34 · [[AI Engineer - Attachments/RLbook2020.pdf#page=279|PDF page 279]]

> ````text
> This book has treated on-policy and o↵-policy learning methods since Chapter 5 primarily
> as two alternative ways of handling the conﬂict between exploitation and exploration
> inherent in learning forms of generalized policy iteration. The two chapters preceding this
> have treated the on-policy case with function approximation, and in this chapter we treat
> the o↵-policy case with function approximation. The extension to function approximation
> turns out to be signiﬁcantly di↵erent and harder for o↵-policy learning than it is for
> on-policy learning. The tabular o↵-policy methods developed in Chapters 6 and 7 readily
> extend to semi-gradient algorithms, but these algorithms do not converge as robustly as
> they do under on-policy training. In this chapter we explore the convergence problems,
> take a closer look at the theory of linear function approximation, introduce a notion of
> learnability, and then discuss new algorithms with stronger convergence guarantees for the
> o↵-policy case. In the end we will have improved methods, but the theoretical results will
> not be as strong, nor the empirical results as satisfying, as they are for on-policy learning.
> Along the way, we will gain a deeper understanding of approximation in reinforcement
> learning for on-policy learning as well as o↵-policy learning.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 279 · book page 257 · b04 · lines 38–42 · [[AI Engineer - Attachments/RLbook2020.pdf#page=279|PDF page 279]]

> ````text
> Recall that in o↵-policy learning we seek to learn a value function for a target policy
> ⇡, given data due to a di↵erent behavior policy b. In the prediction case, both policies
> are static and given, and we seek to learn either state values ˆv ⇡v⇡or action values
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 279 · book page 257 · b05 · lines 46–50 · [[AI Engineer - Attachments/RLbook2020.pdf#page=279|PDF page 279]]

> ````text
> ˆq ⇡q⇡. In the control case, action values are learned, and both policies typically change
> during learning—⇡being the greedy policy with respect to ˆq, and b being something
> more exploratory such as the "-greedy policy with respect to ˆq.
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 279 · book page 257 · b06 · lines 54–61 · [[AI Engineer - Attachments/RLbook2020.pdf#page=279|PDF page 279]]

> ````text
> The challenge of o↵-policy learning can be divided into two parts, one that arises in
> the tabular case and one that arises only with function approximation. The ﬁrst part
> of the challenge has to do with the target of the update (not to be confused with the
> target policy), and the second part has to do with the distribution of the updates. The
> techniques related to importance sampling developed in Chapters 5 and 7 deal with
> the ﬁrst part; these may increase variance but are needed in all successful algorithms,
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b02 · lines 72–75 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> tabular and approximate. The extension of these techniques to function approximation
> are quickly dealt with in the ﬁrst section of this chapter.
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b03 · lines 79–90 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> Something more is needed for the second part of the challenge of o↵-policy learning
> with function approximation because the distribution of updates in the o↵-policy case is
> not according to the on-policy distribution. The on-policy distribution is important to
> the stability of semi-gradient methods. Two general approaches have been explored to
> deal with this. One is to use importance sampling methods again, this time to warp the
> update distribution back to the on-policy distribution, so that semi-gradient methods
> are guaranteed to converge (in the linear case). The other is to develop true gradient
> methods that do not rely on any special distribution for stability. We present methods
> based on both approaches. This is a cutting-edge research area, and it is not clear which
> of these approaches is most e↵ective in practice.
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b04 · lines 94–97 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> 11.1
> Semi-gradient Methods
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b05 · lines 101–103 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> We begin by describing how the methods developed in earlier chapters for the o↵-
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b06 · lines 107–117 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> policy case extend readily to function approximation as semi-gradient methods. These
> methods address the ﬁrst part of the challenge of o↵-policy learning (changing the update
> targets) but not the second part (changing the update distribution). Accordingly, these
> methods may diverge in some cases, and in that sense are not sound, but still they
> are often successfully used. Remember that these methods are guaranteed stable and
> asymptotically unbiased for the tabular case, which corresponds to a special case of
> function approximation. So it may still be possible to combine them with feature selection
> methods in such a way that the combined system could be assured stable. In any event,
> these methods are simple and thus a good place to start.
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b07 · lines 121–126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> In Chapter 7 we described a variety of tabular o↵-policy algorithms. To convert them
> to semi-gradient form, we simply replace the update to an array (V or Q) to an update
> to a weight vector (w), using the approximate value function (ˆv or ˆq) and its gradient.
> Many of these algorithms use the per-step importance sampling ratio:
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b08 · lines 130–132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> ⇢t .= ⇢t:t = ⇡(At|St)
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b09 · lines 136–139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> b(At|St) .
> (11.1)
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b10 · lines 143–147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> For example, the one-step, state-value algorithm is semi-gradient o↵-policy TD(0), which
> is just like the corresponding on-policy algorithm (page 203) except for the addition of
> ⇢t:
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b11 · lines 151–154 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> wt+1 .= wt + ↵⇢tδtrˆv(St,wt),
> (11.2)
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b12 · lines 158–161 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> where δt is deﬁned appropriately depending on whether the problem is episodic and
> discounted, or continuing and undiscounted using average reward:
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b13 · lines 165–168 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> δt .= Rt+1 + γˆv(St+1,wt) −ˆv(St,wt), or
> (11.3)
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · b14 · lines 172–175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> ````text
> δt .= Rt+1 −¯Rt + ˆv(St+1,wt) −ˆv(St,wt).
> (11.4)
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 280 · book page 258 · visual evidence · lines 179–179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=280|PDF page 280]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=280|View original page]]

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b02 · lines 190–192 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> For action values, the one-step algorithm is semi-gradient Expected Sarsa:
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b03 · lines 196–199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> wt+1 .= wt + ↵δtrˆq(St, At, wt), with
> (11.5)
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b04 · lines 203–205 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> δt .= Rt+1 + γ
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b05 · lines 209–212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> ⇡(a|St+1)ˆq(St+1, a, wt) −ˆq(St, At, wt), or
> (episodic)
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b06 · lines 216–218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> a
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b07 · lines 222–224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> X
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b08 · lines 228–231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> ⇡(a|St+1)ˆq(St+1, a, wt) −ˆq(St, At, wt).
> (continuing)
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b09 · lines 235–237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> δt .= Rt+1 −¯Rt +
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b10 · lines 241–243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> a
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b11 · lines 247–249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> X
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b12 · lines 253–261 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> Note that this algorithm does not use importance sampling. In the tabular case it is clear
> that this is appropriate because the only sample action is At, and in learning its value we
> do not have to consider any other actions. With function approximation it is less clear
> because we might want to weight di↵erent state–action pairs di↵erently once they all
> contribute to the same overall approximation. Proper resolution of this issue awaits a
> more thorough understanding of the theory of function approximation in reinforcement
> learning.
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b13 · lines 265–269 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> In the multi-step generalizations of these algorithms, both the state-value and action-
> value algorithms involve importance sampling. The n-step version of semi-gradient Sarsa
> is
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b14 · lines 273–275 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> wt+n .= wt+n−1+↵⇢t+1 · · · ⇢t+n [Gt:t+n −ˆq(St, At, wt+n−1)] rˆq(St, At, wt+n−1) (11.6)
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b15 · lines 279–281 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> with
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b16 · lines 285–288 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> Gt:t+n .= Rt+1 + · · · + γn−1Rt+n + γnˆq(St+n, At+n, wt+n−1), or
> (episodic)
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b17 · lines 292–294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> Gt:t+n .= Rt+1 −¯Rt + · · · + Rt+n −¯Rt+n−1 + ˆq(St+n, At+n, wt+n−1), (continuing)
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b18 · lines 298–302 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> where here we are being slightly informal in our treatment of the ends of episodes. In the
> ﬁrst equation, the ⇢ks for k ≥T (where T is the last time step of the episode) should be
> taken to be 1, and Gt:t+n should be taken to be Gt if t + n ≥T.
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b19 · lines 306–310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> Recall that we also presented in Chapter 7 an o↵-policy algorithm that does not involve
> importance sampling at all: the n-step tree-backup algorithm. Here is its semi-gradient
> version:
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b20 · lines 314–317 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> wt+n .= wt+n−1 + ↵[Gt:t+n −ˆq(St, At, wt+n−1)] rˆq(St, At, wt+n−1),
> (11.7)
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b21 · lines 321–323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> δk
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b22 · lines 327–329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> Gt:t+n .= ˆq(St, At, wt+n−1) +
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b23 · lines 333–336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> γ⇡(Ai|Si),
> (11.8)
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b24 · lines 340–342 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> i=t+1
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b25 · lines 346–348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> k=t
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b26 · lines 352–355 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> t+n−1
> X
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b27 · lines 359–362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> k
> Y
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b28 · lines 366–371 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> with δt as deﬁned at the top of this page for Expected Sarsa. We also deﬁned in Chapter 7
> an algorithm that uniﬁes all action-value algorithms: n-step Q(σ). We leave the semi-
> gradient form of that algorithm, and also of the n-step state-value algorithm, as exercises
> for the reader.
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b29 · lines 375–377 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> Exercise 11.1 Convert the equation of n-step o↵-policy TD (7.9) to semi-gradient form.
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b30 · lines 381–383 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> Give accompanying deﬁnitions of the return for both the episodic and continuing cases. ⇤
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 281 · book page 259 · b31 · lines 387–391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=281|PDF page 281]]

> ````text
> ⇤Exercise 11.2 Convert the equations of n-step Q(σ) (7.11 and 7.17) to semi-gradient
> form. Give deﬁnitions that cover both the episodic and continuing cases.
> ⇤
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b02 · lines 406–409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> 11.2
> Examples of O↵-policy Divergence
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b03 · lines 413–418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> In this section we begin to discuss the second part of the challenge of o↵-policy learning
> with function approximation—that the distribution of updates does not match the on-
> policy distribution. We describe some instructive counterexamples to o↵-policy learning—
> cases where semi-gradient and other simple algorithms are unstable and diverge.
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b04 · lines 422–430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> To establish intuitions, it is best to consider ﬁrst a very simple example. Suppose,
> perhaps as part of a larger MDP, there are two states whose estimated values are of
> the functional form w and 2w, where the parameter vector w consists of only a single
> component w. This occurs under linear function approximation if the feature vectors
> for the two states are each simple numbers (single-component vectors), in this case 1
> and 2. In the ﬁrst state, only one action is available, and it results deterministically in a
> transition to the second state with a reward of 0:
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b05 · lines 434–438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> 2w
> 0
> 2w
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b06 · lines 442–444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> where the expressions inside the two circles indicate the two state’s values.
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b07 · lines 448–459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> Suppose initially w = 10. The transition will then be from a state of estimated value
> 10 to a state of estimated value 20. It will look like a good transition, and w will be
> increased to raise the ﬁrst state’s estimated value. If γ is nearly 1, then the TD error will
> be nearly 10, and, if ↵= 0.1, then w will be increased to nearly 11 in trying to reduce the
> TD error. However, the second state’s estimated value will also be increased, to nearly
> 22. If the transition occurs again, then it will be from a state of estimated value ⇡11 to
> a state of estimated value ⇡22, for a TD error of ⇡11—larger, not smaller, than before.
> It will look even more like the ﬁrst state is undervalued, and its value will be increased
> again, this time to ⇡12.1. This looks bad, and in fact with further updates w will diverge
> to inﬁnity.
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b08 · lines 463–466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> To see this deﬁnitively we have to look more carefully at the sequence of updates. The
> TD error on a transition between the two states is
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b09 · lines 470–472 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> δt = Rt+1 + γˆv(St+1,wt) −ˆv(St,wt) = 0 + γ2wt −wt = (2γ −1)wt,
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b10 · lines 476–478 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> and the o↵-policy semi-gradient TD(0) update (from (11.2)) is
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b11 · lines 482–484 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> wt.
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b12 · lines 488–490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> wt+1 = wt + ↵⇢tδtrˆv(St,wt) = wt + ↵· 1 · (2γ −1)wt · 1 =
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b13 · lines 494–496 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> #
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b14 · lines 500–503 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> 1 + ↵(2γ −1)
> $
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b15 · lines 507–517 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> Note that the importance sampling ratio, ⇢t, is 1 on this transition because there is
> only one action available from the ﬁrst state, so its probabilities of being taken under
> the target and behavior policies must both be 1. In the ﬁnal update above, the new
> parameter is the old parameter times a scalar constant, 1 + ↵(2γ −1). If this constant is
> greater than 1, then the system is unstable and w will go to positive or negative inﬁnity
> depending on its initial value. Here this constant is greater than 1 whenever γ > 0.5.
> Note that stability does not depend on the speciﬁc step size, as long as ↵> 0. Smaller or
> larger step sizes would a↵ect the rate at which w goes to inﬁnity, but not whether it goes
> there or not.
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · b16 · lines 521–524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> ````text
> Key to this example is that the one transition occurs repeatedly without w being
> updated on other transitions. This is possible under o↵-policy training because the
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 282 · book page 260 · visual evidence · lines 528–528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=282|PDF page 282]]

> Page inventory records 0 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=282|View original page]]

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b02 · lines 539–551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> behavior policy might select actions on those other transitions which the target policy
> never would. For these transitions, ⇢t would be zero and no update would be made.
> Under on-policy training, however, ⇢t is always one. Each time there is a transition from
> the w state to the 2w state, increasing w, there would also have to be a transition out
> of the 2w state. That transition would reduce w, unless it were to a state whose value
> was higher (because γ < 1) than 2w, and then that state would have to be followed by a
> state of even higher value, or else again w would be reduced. Each state can support the
> one before only by creating a higher expectation. Eventually the piper must be paid. In
> the on-policy case the promise of future reward must be kept and the system is kept in
> check. But in the o↵-policy case, a promise can be made and then, after taking an action
> that the target policy never would, forgotten and forgiven.
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b03 · lines 555–564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> This simple example communicates much of the reason why o↵-policy training can lead
> to divergence, but it is not completely convincing because it is not complete—it is just a
> fragment of a complete MDP. Can there really be a complete system with instability? A
> simple complete example of divergence is Baird’s counterexample. Consider the episodic
> seven-state, two-action MDP shown in Figure 11.1. The dashed action takes the system
> to one of the six upper states with equal probability, whereas the solid action takes the
> system to the seventh state. The behavior policy b selects the dashed and solid actions
> with probabilities 6
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b04 · lines 568–575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> 7 and 1
> 7, so that the next-state distribution under it is uniform (the
> same for all nonterminal states), which is also the starting distribution for each episode.
> The target policy ⇡always takes the solid action, and so the on-policy distribution (for ⇡)
> is concentrated in the seventh state. The reward is zero on all transitions. The discount
> rate is γ = 0.99.
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b05 · lines 579–583 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> Consider estimating the state-value under the linear parameterization indicated by
> the expression shown in each state circle. For example, the estimated value of the
> leftmost state is 2w1 +w8, where the subscript corresponds to the component of the
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b06 · lines 587–594 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> 2w2+w8
> 2w1+w8
> 2w3+w8
> 2w4+w8
> 2w5+w8
> 2w6+w8
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b07 · lines 598–600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> ⇡(solid|·) = 1
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b08 · lines 604–607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> b(dashed|·) = 6/7
> b(solid|·) = 1/7
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b09 · lines 611–613 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> w7+2w8
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b10 · lines 617–619 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> γ = 0.99
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · b11 · lines 623–628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> ````text
> Figure 11.1: Baird’s counterexample. The approximate state-value function for this Markov
> process is of the form shown by the linear expressions inside each state. The solid action usually
> results in the seventh state, and the dashed action usually results in one of the other six states,
> each with equal probability. The reward is always zero.
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 283 · book page 261 · visual evidence · lines 632–632 · [[AI Engineer - Attachments/RLbook2020.pdf#page=283|PDF page 283]]

> Page inventory records 0 embedded image placements and 69 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=283|View original page]]

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b02 · lines 643–651 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> overall weight vector w 2 R8; this corresponds to a feature vector for the ﬁrst state
> being x(1) = (2, 0, 0, 0, 0, 0, 0, 1)>. The reward is zero on all transitions, so the true value
> function is v⇡(s) = 0, for all s, which can be exactly approximated if w = 0. In fact,
> there are many solutions, as there are more components to the weight vector (8) than
> there are nonterminal states (7). Moreover, the set of feature vectors, {x(s) : s 2 S}, is
> a linearly independent set. In all these ways this task seems a favorable case for linear
> function approximation.
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b03 · lines 655–662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> If we apply semi-gradient TD(0) to this problem (11.2), then the weights diverge
> to inﬁnity, as shown in Figure 11.2 (left). The instability occurs for any positive step
> size, no matter how small. In fact, it even occurs if an expected update is done as in
> dynamic programming (DP), as shown in Figure 11.2 (right). That is, if the weight
> vector, wk, is updated for all states at the same time in a semi-gradient way, using the
> DP (expectation-based) target:
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b04 · lines 666–668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> wk+1 .= wk + ↵
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b05 · lines 672–674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> E⇡[Rt+1 + γˆv(St+1,wk) | St =s] −ˆv(s,wk)
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b06 · lines 678–680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> rˆv(s,wk). (11.9)
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b07 · lines 684–686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> s
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b08 · lines 690–692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> |S|
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b09 · lines 696–698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> ⇣
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b10 · lines 702–704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> ⌘
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b11 · lines 708–710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> X
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b12 · lines 714–718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> In this case, there is no randomness and no asynchrony, just as in a classical DP update.
> The method is conventional except in its use of semi-gradient function approximation.
> Yet still the system is unstable.
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b13 · lines 722–727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> If we alter just the distribution of DP updates in Baird’s counterexample, from the
> uniform distribution to the on-policy distribution (which generally requires asynchronous
> updating), then convergence is guaranteed to a solution with error bounded by (9.14).
> This example is striking because the TD and DP methods used are arguably the simplest
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b14 · lines 731–734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> Semi-gradient Off-policy TD
> Semi-gradient DP
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b15 · lines 738–740 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> 300
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b16 · lines 744–746 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> w8
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b17 · lines 750–752 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> 200
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b18 · lines 756–758 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> w8
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b19 · lines 762–764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> w1– w6
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b20 · lines 768–770 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> w1– w6
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b21 · lines 774–776 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> 100
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b22 · lines 780–782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> w7
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b23 · lines 786–788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> w7
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b24 · lines 792–794 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> 101
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b25 · lines 798–803 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> 1000
> 0
> 1000
> 0
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b26 · lines 807–809 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> Steps
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b27 · lines 813–815 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> Sweeps
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · b28 · lines 819–823 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> ````text
> Figure 11.2: Demonstration of instability on Baird’s counterexample. Shown are the evolution
> of the components of the parameter vector w of the two semi-gradient algorithms. The step size
> was ↵= 0.01, and the initial weights were w = (1, 1, 1, 1, 1, 1, 10, 1)>.
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 284 · book page 262 · visual evidence · lines 827–827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=284|PDF page 284]]

> Page inventory records 2 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=284|View original page]]

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b02 · lines 838–843 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> and best-understood bootstrapping methods, and the linear, semi-descent method used is
> arguably the simplest and best-understood kind of function approximation. The example
> shows that even the simplest combination of bootstrapping and function approximation
> can be unstable if the updates are not done according to the on-policy distribution.
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b03 · lines 847–857 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> There are also counterexamples similar to Baird’s showing divergence for Q-learning.
> This is cause for concern because otherwise Q-learning has the best convergence guarantees
> of all control methods. Considerable e↵ort has gone into trying to ﬁnd a remedy to
> this problem or to obtain some weaker, but still workable, guarantee. For example, it
> may be possible to guarantee convergence of Q-learning as long as the behavior policy is
> suﬃciently close to the target policy, for example, when it is the "-greedy policy. To the
> best of our knowledge, Q-learning has never been found to diverge in this case, but there
> has been no theoretical analysis. In the rest of this section we present several other ideas
> that have been explored.
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b04 · lines 861–871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> Suppose that instead of taking just a step toward the expected one-step return on each
> iteration, as in Baird’s counterexample, we actually change the value function all the way
> to the best, least-squares approximation. Would this solve the instability problem? Of
> course it would if the feature vectors, {x(s) : s 2 S}, formed a linearly independent set,
> as they do in Baird’s counterexample, because then exact approximation is possible on
> each iteration and the method reduces to standard tabular DP. But of course the point
> here is to consider the case when an exact solution is not possible. In this case stability
> is not guaranteed even when forming the best approximation at each iteration, as shown
> in the example.
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b05 · lines 875–878 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> Example 11.1: Tsitsiklis and Van Roy’s Counterexample This example shows
> that linear function approximation would not work with DP even if the least-squares
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b06 · lines 882–884 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> 1 −"
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b07 · lines 888–891 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> w
> 2w
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b08 · lines 895–897 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> "
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b09 · lines 901–911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> solution was found at each step. The counterexample is formed
> by extending the w-to-2w example (from earlier in this section)
> with a terminal state, as shown to the right. As before, the
> estimated value of the ﬁrst state is w, and the estimated value
> of the second state is 2w. The reward is zero on all transitions,
> so the true values are zero at both states, which is exactly
> representable with w = 0. If we set wk+1 at each step so
> as to minimize the VE between the estimated value and the
> expected one-step return, then we have
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b10 · lines 915–919 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> wk+1
> =
> argmin
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b11 · lines 923–925 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> Rt+1 + γˆv(St+1,wk)
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b12 · lines 929–931 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> ˆv(s,w) −E⇡
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b13 · lines 935–937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> w2R
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b14 · lines 941–943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> ⇣
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b15 · lines 947–949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> s2S
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b16 · lines 953–955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> X
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b17 · lines 959–961 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> ⇥
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b18 · lines 965–968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> 44 St = s
> ⇤⌘2
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b19 · lines 972–975 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> =
> argmin
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b20 · lines 979–981 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> w −γ2wk
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b21 · lines 985–987 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> w2R
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b22 · lines 991–993 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> #
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b23 · lines 997–999 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> $2 +
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b24 · lines 1003–1005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> #
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b25 · lines 1009–1012 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> 2w −(1 −")γ2wk
> $2
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b26 · lines 1016–1022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> =
> 6 −4"
> 5
> γwk.
> (11.10)
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · b27 · lines 1026–1030 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> ````text
> The sequence {wk} diverges when γ >
> 5
> 6−4" and w0 6= 0.
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 285 · book page 263 · visual evidence · lines 1034–1034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=285|PDF page 285]]

> Page inventory records 0 embedded image placements and 20 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=285|View original page]]

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b02 · lines 1045–1051 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> Another way to try to prevent instability is to use special methods for function
> approximation. In particular, stability is guaranteed for function approximation methods
> that do not extrapolate from the observed targets. These methods, called averagers,
> include nearest neighbor methods and locally weighted regression, but not popular
> methods such as tile coding and artiﬁcial neural networks (ANNs).
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b03 · lines 1055–1057 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> Exercise 11.3 (programming) Apply one-step semi-gradient Q-learning to Baird’s coun-
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b04 · lines 1061–1064 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> terexample and show empirically that its weights diverge.
> ⇤
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b05 · lines 1068–1071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> 11.3
> The Deadly Triad
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b06 · lines 1075–1079 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> Our discussion so far can be summarized by saying that the danger of instability and
> divergence arises whenever we combine all of the following three elements, making up
> what we call the deadly triad:
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b07 · lines 1083–1085 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> Function approximation A powerful, scalable way of generalizing from a state space
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b08 · lines 1089–1092 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> much larger than the memory and computational resources (e.g., linear function
> approximation or ANNs).
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b09 · lines 1096–1098 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> Bootstrapping Update targets that include existing estimates (as in dynamic pro-
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b10 · lines 1102–1105 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> gramming or TD methods) rather than relying exclusively on actual rewards and
> complete returns (as in MC methods).
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b11 · lines 1109–1111 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> O↵-policy training Training on a distribution of transitions other than that produced
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b12 · lines 1115–1119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> by the target policy. Sweeping through the state space and updating all states
> uniformly, as in dynamic programming, does not respect the target policy and is
> an example of o↵-policy training.
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b13 · lines 1123–1130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> In particular, note that the danger is not due to control or to generalized policy iteration.
> Those cases are more complex to analyze, but the instability arises in the simpler prediction
> case whenever it includes all three elements of the deadly triad. The danger is also not
> due to learning or to uncertainties about the environment, because it occurs just as
> strongly in planning methods, such as dynamic programming, in which the environment
> is completely known.
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b14 · lines 1134–1138 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> If any two elements of the deadly triad are present, but not all three, then instability
> can be avoided. It is natural, then, to go through the three and see if there is any one
> that can be given up.
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b15 · lines 1142–1149 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> Of the three, function approximation most clearly cannot be given up. We need
> methods that scale to large problems and to great expressive power. We need at least
> linear function approximation with many features and parameters. State aggregation or
> nonparametric methods whose complexity grows with data are too weak or too expensive.
> Least-squares methods such as LSTD are of quadratic complexity and are therefore too
> expensive for large problems.
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 286 · book page 264 · b16 · lines 1153–1157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=286|PDF page 286]]

> ````text
> Doing without bootstrapping is possible, at the cost of computational and data eﬃciency.
> Perhaps most important are the losses in computational eﬃciency. Monte Carlo (non-
> bootstrapping) methods require memory to save everything that happens between making
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 287 · book page 265 · b02 · lines 1172–1179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=287|PDF page 287]]

> ````text
> each prediction and obtaining the ﬁnal return, and all their computation is done once the
> ﬁnal return is obtained. The cost of these computational issues is not apparent on serial
> von Neumann computers, but would be on specialized hardware. With bootstrapping and
> eligibility traces (Chapter 12), data can be dealt with when and where it is generated,
> then need never be used again. The savings in communication and memory made possible
> by bootstrapping are great.
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 287 · book page 265 · b03 · lines 1183–1201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=287|PDF page 287]]

> ````text
> The losses in data eﬃciency by giving up bootstrapping are also signiﬁcant.
> We
> have seen this repeatedly, such as in Chapters 7 (Figure 7.2) and 9 (Figure 9.2), where
> some degree of bootstrapping performed much better than Monte Carlo methods on
> the random-walk prediction task, and in Chapter 10 where the same was seen on the
> Mountain-Car control task (Figure 10.4). Many other problems show much faster learning
> with bootstrapping (e.g., see Figure 12.14). Bootstrapping often results in faster learning
> because it allows learning to take advantage of the state property, the ability to recognize
> a state upon returning to it. On the other hand, bootstrapping can impair learning on
> problems where the state representation is poor and causes poor generalization (e.g.,
> this seems to be the case on Tetris, see S¸im¸sek, Alg´orta, and Kothiyal, 2016). A poor
> state representation can also result in bias; this is the reason for the poorer bound on
> the asymptotic approximation quality of bootstrapping methods (Equation 9.14). On
> balance, the ability to bootstrap has to be considered extremely valuable. One may
> sometimes choose not to use it by selecting long n-step updates (or a large bootstrapping
> parameter, λ ⇡1; see Chapter 12) but often bootstrapping greatly increases eﬃciency. It
> is an ability that we would very much like to keep in our toolkit.
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 287 · book page 265 · b04 · lines 1205–1211 · [[AI Engineer - Attachments/RLbook2020.pdf#page=287|PDF page 287]]

> ````text
> Finally, there is o↵-policy learning; can we give that up? On-policy methods are often
> adequate. For model-free reinforcement learning, one can simply use Sarsa rather than
> Q-learning. O↵-policy methods free behavior from the target policy. This could be
> considered an appealing convenience but not a necessity. However, o↵-policy learning
> is essential to other anticipated use cases, cases that we have not yet mentioned in this
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 287 · book page 265 · b05 · lines 1215–1217 · [[AI Engineer - Attachments/RLbook2020.pdf#page=287|PDF page 287]]

> ````text
> book but may be important to the larger goal of creating a powerful intelligent agent.
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 287 · book page 265 · b06 · lines 1221–1236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=287|PDF page 287]]

> ````text
> In these use cases, the agent learns not just a single value function and single policy,
> but large numbers of them in parallel. There is extensive psychological evidence that
> people and animals learn to predict many di↵erent sensory events, not just rewards. We
> can be surprised by unusual events, and correct our predictions about them, even if
> they are of neutral valence (neither good nor bad). This kind of prediction presumably
> underlies predictive models of the world such as are used in planning. We predict what
> we will see after eye movements, how long it will take to walk home, the probability of
> making a jump shot in basketball, and the satisfaction we will get from taking on a new
> project. In all these cases, the events we would like to predict depend on our acting in
> a certain way. To learn them all, in parallel, requires learning from the one stream of
> experience. There are many target policies, and thus the one behavior policy cannot
> equal all of them. Yet parallel learning is conceptually possible because the behavior
> policy may overlap in part with many of the target policies. To take full advantage of
> this requires o↵-policy learning.
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b02 · lines 1251–1254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> 11.4
> Linear Value-function Geometry
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b03 · lines 1258–1265 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> To better understand the stability challenge of o↵-policy learning, it is helpful to think
> about value function approximation more abstractly and independently of how learning
> is done. We can imagine the space of all possible state-value functions—all functions
> from states to real numbers v : S ! R. Most of these value functions do not correspond
> to any policy. More important for our purposes is that most are not representable by the
> function approximator, which by design has far fewer parameters than there are states.
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b04 · lines 1269–1277 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> Given an enumeration of the state space S = {s1, s2, . . . , s|S|}, any value function v
> corresponds to a vector listing the value of each state in order [v(s1), v(s2), . . . , v(s|S|)]>.
> This vector representation of a value function has as many components as there are
> states. In most cases where we want to use function approximation, this would be far
> too many components to represent the vector explicitly. Nevertheless, the idea of this
> vector is conceptually useful. In the following, we treat a value function and its vector
> representation interchangeably.
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b05 · lines 1281–1291 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> To develop intuitions, consider the case with three states S = {s1, s2, s3} and two
> parameters w = (w1, w2)>. We can then view all value functions/vectors as points in
> a three-dimensional space. The parameters provide an alternative coordinate system
> over a two-dimensional subspace. Any weight vector w = (w1, w2)> is a point in the
> two-dimensional subspace and thus also a complete value function vw that assigns values
> to all three states. With general function approximation the relationship between the
> full space and the subspace of representable functions could be complex, but in the case
> of linear value-function approximation the subspace is a simple plane, as suggested by
> Figure 11.3.
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b06 · lines 1295–1299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> Now consider a single ﬁxed policy ⇡. We assume that its true value function, v⇡, is too
> complex to be represented exactly as an approximation. Thus v⇡is not in the subspace;
> in the ﬁgure it is depicted as being above the planar subspace of representable functions.
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b07 · lines 1303–1315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> If v⇡cannot be represented exactly, what representable value function is closest to
> it? This turns out to be a subtle question with multiple answers. To begin, we need
> a measure of the distance between two value functions. Given two value functions v1
> and v2, we can talk about the vector di↵erence between them, v = v1 −v2. If v is small,
> then the two value functions are close to each other. But how are we to measure the size
> of this di↵erence vector? The conventional Euclidean norm is not appropriate because,
> as discussed in Section 9.2, some states are more important than others because they
> occur more frequently or because we are more interested in them (Section 9.11). As
> in Section 9.2, let us use the distribution µ : S ! [0, 1] to specify the degree to which
> we care about di↵erent states being accurately valued (often taken to be the on-policy
> distribution). We can then deﬁne the distance between value functions using the norm
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b08 · lines 1319–1321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> .=
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b09 · lines 1325–1328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> µ(s)v(s)2.
> (11.11)
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b10 · lines 1332–1334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> µ
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b11 · lines 1338–1340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> kvk2
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b12 · lines 1344–1346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> s2S
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b13 · lines 1350–1352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> X
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b14 · lines 1356–1359 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> Note that the VE from Section 9.2 can be written simply using this norm as VE(w) =
> kvw −v⇡k2
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · b15 · lines 1363–1366 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> ````text
> µ. For any value function v, the operation of ﬁnding its closest value function
> in the subspace of representable value functions is a projection operation. We deﬁne a
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 288 · book page 266 · visual evidence · lines 1370–1370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=288|PDF page 288]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=288|View original page]]

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b02 · lines 1381–1383 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> v⇡
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b03 · lines 1387–1389 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> B⇡vw
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b04 · lines 1393–1396 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> The 3D space of 
> all value functions 
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b05 · lines 1400–1402 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> over 3 states
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b06 · lines 1406–1408 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> Value error (VE)
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b07 · lines 1412–1414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> min TDE
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b08 · lines 1418–1420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> (min VE)
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b09 · lines 1424–1426 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> wTD
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b10 · lines 1430–1432 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> ⇧v⇡= vθ⇤
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b11 · lines 1436–1438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> VE
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b12 · lines 1442–1444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> Bellman error vector (BE)
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b13 · lines 1448–1450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> PBE(
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b14 · lines 1454–1456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> PBE =⃗0
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b15 · lines 1460–1462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> ⇧B⇡vw
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b16 · lines 1466–1468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> vw
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b17 · lines 1472–1474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> min BE
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b18 · lines 1478–1480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> The subspace of all value functions representable as 
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b19 · lines 1484–1486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> vw
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b20 · lines 1490–1492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> w1
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b21 · lines 1496–1498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> w2
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b22 · lines 1502–1518 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> Figure 11.3:
> The geometry of linear value-function approximation.
> Shown is the three-
> dimensional space of all value functions over three states, while shown as a plane is the subspace of
> all value functions representable by a linear function approximator with parameter w = (w1, w2)>.
> The true value function v⇡is in the larger space and can be projected down (into the subspace,
> using a projection operator ⇧) to its best approximation in the value error (VE) sense. The
> best approximators in the Bellman error (BE), projected Bellman error (PBE), and temporal
> di↵erence error (TDE) senses are all potentially di↵erent and are shown in the lower right. (VE,
> BE, and PBE are all treated as the corresponding vectors in this ﬁgure.) The Bellman operator
> takes a value function in the plane to one outside, which can then be projected back. If you
> iteratively applied the Bellman operator outside the space (shown in gray above) you would
> reach the true value function, as in conventional dynamic programming. If instead you kept
> projecting back into the subspace at each step, as in the lower step shown in gray, then the ﬁxed
> point would be the point of vector-zero PBE.
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b23 · lines 1522–1525 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> projection operator ⇧that takes an arbitrary value function to the representable function
> that is closest in our norm:
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b24 · lines 1529–1531 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> ⇧v .= vw where w = argmin
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b25 · lines 1535–1538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> µ .
> (11.12)
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b26 · lines 1542–1544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> w2Rd kv −vwk2
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b27 · lines 1548–1553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> The representable value function that is closest to the true value function v⇡is thus its
> projection, ⇧v⇡, as suggested in Figure 11.3. This is the solution asymptotically found
> by Monte Carlo methods, albeit often very slowly. The projection operation is discussed
> more fully in the box on the next page.
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b28 · lines 1557–1560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> TD methods ﬁnd di↵erent solutions. To understand their rationale, recall that the
> Bellman equation for value function v⇡is
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b29 · lines 1564–1566 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> v⇡(s) =
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b30 · lines 1570–1572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> ⇡(a|s)
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b31 · lines 1576–1580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> p(s0, r|s, a) [r + γv⇡(s0)] ,
> for all s 2 S.
> (11.16)
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b32 · lines 1584–1586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> a
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b33 · lines 1590–1592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> s0,r
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b34 · lines 1596–1598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> X
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · b35 · lines 1602–1604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> ````text
> X
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 289 · book page 267 · visual evidence · lines 1608–1608 · [[AI Engineer - Attachments/RLbook2020.pdf#page=289|PDF page 289]]

> Page inventory records 0 embedded image placements and 87 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=289|View original page]]

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b02 · lines 1619–1621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> The projection matrix
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b03 · lines 1625–1628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> For a linear function approximator, the projection operation is linear, which implies
> that it can be represented as an |S| ⇥|S| matrix:
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b04 · lines 1632–1634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> ⇧.= X
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b05 · lines 1638–1640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> X>DX
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b06 · lines 1644–1646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> #
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b07 · lines 1650–1653 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> $−1 X>D,
> (11.13)
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b08 · lines 1657–1663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> where, as in Section 9.4, D denotes the |S| ⇥|S| diagonal matrix with the µ(s)
> on the diagonal, and X denotes the |S| ⇥d matrix whose rows are the feature
> vectors x(s)>, one for each state s. If the inverse in (11.13) does not exist, then the
> pseudoinverse is substituted. Using these matrices, the squared norm of a vector
> can be written
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b09 · lines 1667–1670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> µ = v>Dv,
> (11.14)
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b10 · lines 1674–1676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> kvk2
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b11 · lines 1680–1682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> and the approximate linear value function can be written
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b12 · lines 1686–1689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> vw = Xw.
> (11.15)
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b13 · lines 1693–1698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> The true value function v⇡is the only value function that solves (11.16) exactly. If an
> approximate value function vw were substituted for v⇡, the di↵erence between the right
> and left sides of the modiﬁed equation could be used as a measure of how far o↵vw is
> from v⇡. We call this the Bellman error at state s:
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b14 · lines 1702–1704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> ¯δw(s) .=
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b15 · lines 1708–1710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> 0
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b16 · lines 1714–1716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> 1
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b17 · lines 1720–1722 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> ⇡(a|s)
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b18 · lines 1726–1728 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> p(s0, r|s, a) [r + γvw(s0)]
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b19 · lines 1732–1734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> a
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b20 · lines 1738–1740 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> s0,r
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b21 · lines 1744–1746 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> X
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b22 · lines 1750–1752 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> @X
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b23 · lines 1756–1759 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> A −vw(s)
> (11.17)
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b24 · lines 1763–1766 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> ,
> (11.18)
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b25 · lines 1770–1772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> = E⇡
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b26 · lines 1776–1778 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> Rt+1 + γvw(St+1) −vw(St)
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b27 · lines 1782–1784 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> ⇥
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b28 · lines 1788–1791 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> 44 St = s, At ⇠⇡
> ⇤
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b29 · lines 1795–1798 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> which shows clearly the relationship of the Bellman error to the TD error (11.3). The
> Bellman error is the expectation of the TD error.
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b30 · lines 1802–1805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> The vector of all the Bellman errors, at all states, ¯δw 2 R|S|, is called the Bellman
> error vector (shown as BE in Figure 11.3). The overall size of this vector, in the norm, is
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b31 · lines 1809–1812 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> an overall measure of the error in the value function, called the mean square Bellman
> error:
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b32 · lines 1816–1818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> BE(w) =
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b33 · lines 1822–1825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> µ .
> (11.19)
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b34 · lines 1829–1831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> &&¯δw
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b35 · lines 1835–1837 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> &&2
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b36 · lines 1841–1847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> It is not possible in general to reduce the BE to zero (at which point vw = v⇡), but for
> linear function approximation there is a unique value of w for which the BE is minimized.
> This point in the representable-function subspace (labeled min BE in Figure 11.3) is
> di↵erent in general from that which minimizes the VE (shown as ⇧v⇡). Methods that
> seek to minimize the BE are discussed in the next two sections.
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · b37 · lines 1851–1854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> ````text
> The Bellman error vector is shown in Figure 11.3 as the result of applying the Bellman
> operator B⇡: R|S| ! R|S| to the approximate value function. The Bellman operator is
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 290 · book page 268 · visual evidence · lines 1858–1858 · [[AI Engineer - Attachments/RLbook2020.pdf#page=290|PDF page 290]]

> Page inventory records 0 embedded image placements and 10 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=290|View original page]]

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b02 · lines 1869–1871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> deﬁned by
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b03 · lines 1875–1877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> (B⇡v)(s) .=
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b04 · lines 1881–1883 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> ⇡(a|s)
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b05 · lines 1887–1890 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> p(s0, r|s, a) [r + γv(s0)] ,
> (11.20)
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b06 · lines 1894–1896 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> a
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b07 · lines 1900–1902 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> s0,r
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b08 · lines 1906–1908 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> X
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b09 · lines 1912–1914 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> X
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b10 · lines 1918–1920 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> for all s 2 S, v : S ! R. The Bellman error vector for vw can be written ¯δw = B⇡vw −vw.
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b11 · lines 1924–1932 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> If the Bellman operator is applied to a value function in the representable subspace,
> then, in general, it will produce a new value function that is outside the subspace, as
> suggested in the ﬁgure. In dynamic programming (without function approximation), this
> operator is applied repeatedly to the points outside the representable space, as suggested
> by the gray arrows in the top of Figure 11.3. Eventually that process converges to the
> true value function v⇡, the only ﬁxed point for the Bellman operator, the only value
> function for which
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b12 · lines 1936–1939 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> v⇡= B⇡v⇡,
> (11.21)
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b13 · lines 1943–1945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> which is just another way of writing the Bellman equation for ⇡(11.16).
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b14 · lines 1949–1957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> With function approximation, however, the intermediate value functions lying outside
> the subspace cannot be represented. The gray arrows in the upper part of Figure 11.3
> cannot be followed because after the ﬁrst update (dark line) the value function must
> be projected back into something representable. The next iteration then begins within
> the subspace; the value function is again taken outside of the subspace by the Bellman
> operator and then mapped back by the projection operator, as suggested by the lower
> gray arrow and line. Following these arrows is a DP-like process with approximation.
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b15 · lines 1961–1967 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> In this case we are interested in the projection of the Bellman error vector back into
> the representable space. This is the projected Bellman error vector ⇧¯δw, shown in
> Figure 11.3 as PBE. The size of this vector, in the norm, is another measure of error in
> the approximate value function. For any approximate value function vw, we deﬁne the
> mean square Projected Bellman error, denoted PBE, as
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b16 · lines 1971–1973 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> PBE(w) =
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b17 · lines 1977–1980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> µ .
> (11.22)
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b18 · lines 1984–1986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> &&⇧¯δw
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b19 · lines 1990–1992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> &&2
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b20 · lines 1996–1999 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> With linear function approximation there always exists an approximate value function
> (within the subspace) with zero PBE; this is the TD ﬁxed point, wTD, introduced in
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b21 · lines 2003–2008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> Section 9.4. As we have seen, this point is not always stable under semi-gradient TD
> methods and o↵-policy training. As shown in the ﬁgure, this value function is generally
> di↵erent from those minimizing VE or BE. Methods that are guaranteed to converge to
> it are discussed in Sections 11.7 and 11.8.
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b22 · lines 2012–2015 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> 11.5
> Gradient Descent in the Bellman Error
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · b23 · lines 2019–2024 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> ````text
> Armed with a better understanding of value function approximation and its various
> objectives, we return now to the challenge of stability in o↵-policy learning. We would
> like to apply the approach of stochastic gradient descent (SGD, Section 9.3), in which
> updates are made that in expectation are equal to the negative gradient of an objective
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 291 · book page 269 · visual evidence · lines 2028–2028 · [[AI Engineer - Attachments/RLbook2020.pdf#page=291|PDF page 291]]

> Page inventory records 0 embedded image placements and 6 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=291|View original page]]

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b02 · lines 2039–2049 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> function. These methods always go downhill (in expectation) in the objective and because
> of this are typically stable with excellent convergence properties. Among the algorithms
> investigated so far in this book, only the Monte Carlo methods are true SGD methods.
> These methods converge robustly under both on-policy and o↵-policy training as well
> as for general nonlinear (di↵erentiable) function approximators, though they are often
> slower than semi-gradient methods with bootstrapping, which are not SGD methods.
> Semi-gradient methods may diverge under o↵-policy training, as we have seen earlier in
> this chapter, and under contrived cases of nonlinear function approximation (Tsitsiklis
> and Van Roy, 1997). With a true SGD method such divergence would not be possible.
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b03 · lines 2053–2062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> The appeal of SGD is so strong that great e↵ort has gone into ﬁnding a practical
> way of harnessing it for reinforcement learning. The starting place of all such e↵orts is
> the choice of an error or objective function to optimize. In this and the next section
> we explore the origins and limits of the most popular proposed objective function, that
> based on the Bellman error introduced in the previous section. Although this has been a
> popular and inﬂuential approach, the conclusion that we reach here is that it is a misstep
> and yields no good learning algorithms. On the other hand, this approach fails in an
> interesting way that o↵ers insight into what might constitute a good approach.
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b04 · lines 2066–2071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> To begin, let us consider not the Bellman error, but something more immediate
> and naive. Temporal di↵erence learning is driven by the TD error. Why not take the
> minimization of the expected square of the TD error as the objective? In the general
> function-approximation case, the one-step TD error with discounting is
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b05 · lines 2075–2077 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> δt = Rt+1 + γˆv(St+1,wt) −ˆv(St,wt).
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b06 · lines 2081–2083 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> A possible objective function then is what one might call the mean square TD error:
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b07 · lines 2087–2089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> TDE(w) =
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b08 · lines 2093–2095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> δ2
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b09 · lines 2099–2101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> µ(s)E
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b10 · lines 2105–2107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> t
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b11 · lines 2111–2113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> s2S
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b12 · lines 2117–2119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> X
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b13 · lines 2123–2125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> ⇥
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b14 · lines 2129–2132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> 44 St =s, At ⇠⇡
> ⇤
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b15 · lines 2136–2138 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> =
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b16 · lines 2142–2144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> ⇢tδ2
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b17 · lines 2148–2150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> µ(s)E
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b18 · lines 2154–2156 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> t
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b19 · lines 2160–2162 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> s2S
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b20 · lines 2166–2168 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> X
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b21 · lines 2172–2174 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> ⇥
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b22 · lines 2178–2181 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> 44 St =s, At ⇠b
> ⇤
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b23 · lines 2185–2188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> .
> (if µ is the distribution encountered under b)
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b24 · lines 2192–2194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> ⇢tδ2
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b25 · lines 2198–2200 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> = Eb
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b26 · lines 2204–2206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> t
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b27 · lines 2210–2212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> ⇥
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b28 · lines 2216–2218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> ⇤
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b29 · lines 2222–2227 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> The last equation is of the form needed for SGD; it gives the objective as an expectation
> that can be sampled from experience (remember the experience is due to the behavior
> policy b). Thus, following the standard SGD approach, one can derive the per-step update
> based on a sample of this expected value:
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b30 · lines 2231–2234 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> 2↵r(⇢tδ2
> t )
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b31 · lines 2238–2240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> wt+1 = wt −1
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b32 · lines 2244–2247 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> ,
> (11.23)
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b33 · lines 2251–2254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> = wt −↵⇢tδtrδt
> = wt + ↵⇢tδt
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b34 · lines 2258–2260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> rˆv(St,wt) −γrˆv(St+1,wt)
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b35 · lines 2264–2266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> #
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b36 · lines 2270–2272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> $
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · b37 · lines 2276–2280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> ````text
> which you will recognize as the same as the semi-gradient TD algorithm (11.2) except for
> the additional ﬁnal term. This term completes the gradient and makes this a true SGD
> algorithm with excellent convergence guarantees. Let us call this algorithm the naive
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 292 · book page 270 · visual evidence · lines 2284–2284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=292|PDF page 292]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=292|View original page]]

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b02 · lines 2295–2297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> residual-gradient algorithm (after Baird, 1995). Although the naive residual-gradient
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b03 · lines 2301–2303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> algorithm converges robustly, it does not necessarily converge to a desirable place.
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b04 · lines 2307–2310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> Example 11.2: A-split example,
> showing the naivet´e of the naive residual-gradient algorithm
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b05 · lines 2314–2316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 1
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b06 · lines 2320–2322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> B
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b07 · lines 2326–2328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 0
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b08 · lines 2332–2334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> A
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b09 · lines 2338–2342 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> C
> 0
> 0
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b10 · lines 2346–2358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> Consider the three-state episodic MRP shown to the right.
> Episodes begin in state A and then ‘split’ stochastically, half
> the time going to B (and then invariably going on to terminate
> with a reward of 1) and half the time going to state C (and
> then invariably terminating with a reward of zero). Reward for
> the ﬁrst transition, out of A, is always zero whichever way the
> episode goes. As this is an episodic problem, we can take γ to
> be 1. We also assume on-policy training, so that ⇢t is always
> 1, and tabular function approximation, so that the learning algorithms are free to
> give arbitrary, independent values to all three states. Thus, this should be an easy
> problem.
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b11 · lines 2362–2365 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> What should the values be? From A, half the time the return is 1, and half the
> time the return is 0; A should have value 1
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b12 · lines 2369–2374 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 2. From B the return is always 1, so its
> value should be 1, and similarly from C the return is always 0, so its value should
> be 0. These are the true values and, as this is a tabular problem, all the methods
> presented previously converge to them exactly.
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b13 · lines 2378–2381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> However, the naive residual-gradient algorithm ﬁnds di↵erent values for B and
> C. It converges with B having a value of 3
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b14 · lines 2385–2389 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 4 and C having a value of 1
> 4 (A converges
> correctly to 1
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b15 · lines 2393–2395 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 2). These are in fact the values that minimize the TDE.
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b16 · lines 2399–2402 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> Let us compute the TDE for these values. The ﬁrst transition of each episode is
> either up from A’s 1
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b17 · lines 2406–2413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 2 to B’s 3
> 4, a change of 1
> 4, or down from A’s 1
> 2 to C’s 1
> 4, a change
> of −1
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b18 · lines 2417–2423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 4. Because the reward is zero on these transitions, and γ = 1, these changes are
> the TD errors, and thus the squared TD error is always
> 1
> 16 on the ﬁrst transition.
> The second transition is similar; it is either up from B’s 3
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b19 · lines 2427–2430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 4 to a reward of 1 (and a
> terminal state of value 0), or down from C’s 1
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b20 · lines 2434–2437 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 4 to a reward of 0 (again with a terminal
> state of value 0). Thus, the TD error is always ± 1
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b21 · lines 2441–2448 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 4, for a squared error of
> 1
> 16 on the
> second step. Thus, for this set of values, the TDE on both steps is
> 1
> 16.
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b22 · lines 2452–2454 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> Now let’s compute the TDE for the true values (B at 1, C at 0, and A at 1
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b23 · lines 2458–2461 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 2). In this
> case the ﬁrst transition is either from 1
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b24 · lines 2465–2469 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 2 up to 1, at B, or from 1
> 2 down to 0, at C; in
> either case the absolute error is 1
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b25 · lines 2473–2479 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 2 and the squared error is 1
> 4. The second transition
> has zero error because the starting value, either 1 or 0 depending on whether the
> transition is from B or C, always exactly matches the immediate reward and return.
> Thus the squared TD error is 1
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b26 · lines 2483–2486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 4 on the ﬁrst transition and 0 on the second, for a
> mean reward over the two transitions of 1
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · b27 · lines 2490–2497 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> ````text
> 8. As 1
> 8 is bigger that
> 1
> 16, this solution is
> worse according to the TDE. On this simple problem, the true values do not have
> the smallest TDE.
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 293 · book page 271 · visual evidence · lines 2501–2501 · [[AI Engineer - Attachments/RLbook2020.pdf#page=293|PDF page 293]]

> Page inventory records 0 embedded image placements and 56 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=293|View original page]]

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b02 · lines 2512–2518 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> A tabular representation is used in the A-split example, so the true state values can
> be exactly represented, yet the naive residual-gradient algorithm ﬁnds di↵erent values,
> and these values have lower TDE than do the true values. Minimizing the TDE is naive;
> by penalizing all TD errors it achieves something more like temporal smoothing than
> accurate prediction.
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b03 · lines 2522–2532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> A better idea would seem to be minimizing the mean square Bellman error (BE). If
> the exact values are learned, the Bellman error is zero everywhere. Thus, a Bellman-
> error-minimizing algorithm should have no trouble with the A-split example. We cannot
> expect to achieve zero Bellman error in general, as it would involve ﬁnding the true value
> function, which we presume is outside the space of representable value functions. But
> getting close to this ideal is a natural-seeming goal. As we have seen, the Bellman error
> is also closely related to the TD error. The Bellman error for a state is the expected TD
> error in that state. So let’s repeat the derivation above with the expected TD error (all
> expectations here are implicitly conditional on St):
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b04 · lines 2536–2538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> 2↵r(E⇡[δt]2)
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b05 · lines 2542–2544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> wt+1 = wt −1
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b06 · lines 2548–2550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> 2↵r(Eb[⇢tδt]2)
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b07 · lines 2554–2556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> = wt −1
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b08 · lines 2560–2562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> = wt −↵Eb[⇢tδt] rEb[⇢tδt]
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b09 · lines 2566–2568 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇢t(Rt+1 + γˆv(St+1,w) −ˆv(St,w))
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b10 · lines 2572–2574 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> Eb[⇢trδt]
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b11 · lines 2578–2580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> = wt −↵Eb
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b12 · lines 2584–2586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇥
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b13 · lines 2590–2592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇤
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b14 · lines 2596–2598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> .
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b15 · lines 2602–2604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> = wt + ↵
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b16 · lines 2608–2610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇢t(Rt+1 + γˆv(St+1,w))
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b17 · lines 2614–2616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> Eb
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b18 · lines 2620–2622 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> −ˆv(St,w)
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b19 · lines 2626–2628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> rˆv(St,w) −γEb
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b20 · lines 2632–2634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇢trˆv(St+1,w)
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b21 · lines 2638–2640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> h
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b22 · lines 2644–2646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ih
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b23 · lines 2650–2652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇥
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b24 · lines 2656–2658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇤
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b25 · lines 2662–2664 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇥
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b26 · lines 2668–2670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> ⇤i
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b27 · lines 2674–2677 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> This update and various ways of sampling it are referred to as the residual-gradient
> algorithm. If you simply used the sample values in all the expectations, then the equation
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b28 · lines 2681–2688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> above reduces almost exactly to (11.23), the naive residual-gradient algorithm.1 But
> this is naive, because the equation above involves the next state, St+1, appearing in two
> expectations that are multiplied together. To get an unbiased sample of the product,
> two independent samples of the next state are required, but during normal interaction
> with an external environment only one is obtained. One expectation or the other can be
> sampled, but not both.
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b29 · lines 2692–2703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> There are two ways to make the residual-gradient algorithm work. One is in the case
> of deterministic environments. If the transition to the next state is deterministic, then
> the two samples will necessarily be the same, and the naive algorithm is valid. The
> other way is to obtain two independent samples of the next state, St+1, from St, one for
> the ﬁrst expectation and another for the second expectation. In real interaction with
> an environment, this would not seem possible, but when interacting with a simulated
> environment, it is. One simply rolls back to the previous state and obtains an alternate
> next state before proceeding forward from the ﬁrst next state. In either of these cases the
> residual-gradient algorithm is guaranteed to converge to a minimum of the BE under the
> usual conditions on the step-size parameter. As a true SGD method, this convergence is
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · b30 · lines 2707–2711 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> ````text
> 1For state values there remains a small di↵erence in the treatment of the importance sampling ratio
> ⇢t. In the analagous action-value case (which is the most important case for control algorithms), the
> residual-gradient algorithm would reduce exactly to the naive version.
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 294 · book page 272 · visual evidence · lines 2715–2715 · [[AI Engineer - Attachments/RLbook2020.pdf#page=294|PDF page 294]]

> Page inventory records 0 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=294|View original page]]

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b02 · lines 2726–2729 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> robust, applying to both linear and nonlinear function approximators. In the linear case,
> convergence is always to the unique w that minimizes the BE.
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b03 · lines 2733–2742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> However, there remain at least three ways in which the convergence of the residual-
> gradient method is unsatisfactory. The ﬁrst of these is that empirically it is slow, much
> slower that semi-gradient methods. Indeed, proponents of this method have proposed
> increasing its speed by combining it with faster semi-gradient methods initially, then
> gradually switching over to residual gradient for the convergence guarantee (Baird and
> Moore, 1999). The second way in which the residual-gradient algorithm is unsatisfactory
> is that it still seems to converge to the wrong values. It does get the right values in all
> tabular cases, such as the A-split example, as for those an exact solution to the Bellman
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b04 · lines 2746–2748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> Example 11.3: A-presplit example, a counterexample for the BE
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b05 · lines 2752–2755 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> 0
> 1
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b06 · lines 2759–2762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> A1
> B
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b07 · lines 2766–2768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> A
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b08 · lines 2772–2774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> A2
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b09 · lines 2778–2782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> C
> 0
> 0
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b10 · lines 2786–2800 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> Consider the three-state episodic MRP shown to the
> right: Episodes start in either A1 or A2, with equal
> probability. These two states look exactly the same to
> the function approximator, like a single state A whose
> feature representation is distinct from and unrelated to
> the feature representation of the other two states, B and
> C, which are also distinct from each other. Speciﬁcally,
> the parameter of the function approximator has three
> components, one giving the value of state B, one giving the value of state C, and one
> giving the value of both states A1 and A2. Other than the selection of the initial
> state, the system is deterministic. If it starts in A1, then it transitions to B with a
> reward of 0 and then on to termination with a reward of 1. If it starts in A2, then it
> transitions to C, and then to termination, with both rewards zero.
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b11 · lines 2804–2810 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> To a learning algorithm, seeing only the features, the system looks identical to
> the A-split example. The system seems to always start in A, followed by either
> B or C with equal probability, and then terminating with a 1 or a 0 depending
> deterministically on the previous state. As in the A-split example, the true values
> of B and C are 1 and 0, and the best shared value of A1 and A2 is 1
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · b12 · lines 2814–2832 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> ````text
> 2, by symmetry.
> Because this problem appears externally identical to the A-split example, we
> already know what values will be found by the algorithms. Semi-gradient TD
> converges to the ideal values just mentioned, while the naive residual-gradient
> algorithm converges to values of
> 3
> 4 and
> 1
> 4 for B and C respectively.
> All state
> transitions are deterministic, so the non-naive residual-gradient algorithm will also
> converge to these values (it is the same algorithm in this case). It follows then that
> this ‘naive’ solution must also be the one that minimizes the BE, and so it is. On a
> deterministic problem, the Bellman errors and TD errors are all the same, so the
> BE is always the same as the TDE. Optimizing the BE on this example gives rise to
> the same failure mode as with the naive residual-gradient algorithm on the A-split
> example.
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 295 · book page 273 · visual evidence · lines 2836–2836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=295|PDF page 295]]

> Page inventory records 0 embedded image placements and 37 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=295|View original page]]

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b02 · lines 2847–2855 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> equation is possible. But if we examine examples with genuine function approximation,
> then the residual-gradient algorithm, and indeed the BE objective, seem to ﬁnd the
> wrong value functions. One of the most telling such examples is the variation on the
> A-split example known as the A-presplit example, shown on the preceding page, in which
> the residual-gradient algorithm ﬁnds the same poor solution as its naive version. This
> example shows intuitively that minimizing the BE (which the residual-gradient algorithm
> surely does) may not be a desirable goal.
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b03 · lines 2859–2864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> The third way in which the convergence of the residual-gradient algorithm is not
> satisfactory is explained in the next section. Like the second way, the third way is also
> a problem with the BE objective itself rather than with any particular algorithm for
> achieving it.
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b04 · lines 2868–2871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> 11.6
> The Bellman Error is Not Learnable
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b05 · lines 2875–2889 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> The concept of learnability that we introduce in this section is di↵erent from that
> commonly used in machine learning. There, a hypothesis is said to be “learnable” if
> it is eﬃciently learnable, meaning that it can be learned within a polynomial rather
> than an exponential number of examples. Here we use the term in a more basic way,
> to mean learnable at all, with any amount of experience. It turns out many quantities
> of apparent interest in reinforcement learning cannot be learned even from an inﬁnite
> amount of experiential data. These quantities are well deﬁned and can be computed
> given knowledge of the internal structure of the environment, but cannot be computed
> or estimated from the observed sequence of feature vectors, actions, and rewards.2 We
> say that they are not learnable. It will turn out that the Bellman error objective (BE)
> introduced in the last two sections is not learnable in this sense. That the Bellman error
> objective cannot be learned from the observable data is probably the strongest reason
> not to seek it.
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b06 · lines 2893–2896 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> To make the concept of learnability clear, let’s start with some simple examples.
> Consider the two Markov reward processes3 (MRPs) diagrammed below:
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b07 · lines 2900–2905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> 0
> w
> w
> w
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b08 · lines 2909–2915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> 0
> 2
> 0
> 2
> 2
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b09 · lines 2919–2921 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> Where two edges leave a state, both transitions are assumed to occur with equal probability,
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b10 · lines 2925–2931 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> and the numbers indicate the reward received. All the states appear the same; they all
> produce the same single-component feature vector x = 1 and have approximated value
> w. Thus, the only varying part of the data trajectory is the reward sequence. The left
> MRP stays in the same state and emits an endless stream of 0s and 2s at random, each
> with 0.5 probability. The right MRP, on every step, either stays in its current state or
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b11 · lines 2935–2938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> 2They would of course be estimated if the state sequence were observed rather than only the
> corresponding feature vectors.
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · b12 · lines 2942–2945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> ````text
> 3All MRPs can be considered MDPs with a single action in all states; what we conclude about MRPs
> here applies as well to MDPs.
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 296 · book page 274 · visual evidence · lines 2949–2949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=296|PDF page 296]]

> Page inventory records 0 embedded image placements and 27 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=296|View original page]]

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b02 · lines 2960–2969 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> switches to the other, with equal probability. The reward is deterministic in this MRP,
> always a 0 from one state and always a 2 from the other, but because the each state
> is equally likely on each step, the observable data is again an endless stream of 0s and
> 2s at random, identical to that produced by the left MRP. (We can assume the right
> MRP starts in one of two states at random with equal probability.) Thus, even given
> an inﬁnite amount of data, it would not be possible to tell which of these two MRPs
> was generating it. In particular, we could not tell if the MRP has one state or two, is
> stochastic or deterministic. These things are not learnable.
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b03 · lines 2973–2981 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> This pair of MRPs also illustrates that the VE objective (9.1) is not learnable. If
> γ = 0, then the true values of the three states (in both MRPs), left to right, are 1, 0,
> and 2. Suppose w = 1. Then the VE is 0 for the left MRP and 1 for the right MRP.
> Because the VE is di↵erent in the two problems, yet the data generated has the same
> distribution, the VE cannot be learned. The VE is not a unique function of the data
> distribution. And if it cannot be learned, then how could the VE possibly be useful as
> an objective for learning?
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b04 · lines 2985–2993 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> If an objective cannot be learned, it does indeed draw its utility into question. In
> the case of the VE, however, there is a way out. Note that the same solution, w = 1,
> is optimal for both MRPs above (assuming µ is the same for the two indistinguishable
> states in the right MRP). Is this a coincidence, or could it be generally true that all
> MDPs with the same data distribution also have the same optimal parameter vector? If
> this is true—and we will show next that it is—then the VE remains a usable objective.
> The VE is not learnable, but the parameter that optimizes it is!
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b05 · lines 2997–3003 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> To understand this, it is useful to bring in another natural objective function, this
> time one that is clearly learnable. One error that is always observable is that between the
> value estimate at each time and the return from that time. The mean square return error,
> denoted RE, is the expectation, under µ, of the square of this error. In the on-policy case
> the RE can be written
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b06 · lines 3007–3009 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> RE(w) = E
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b07 · lines 3013–3015 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> Gt −ˆv(St,w)
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b08 · lines 3019–3021 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> h#
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b09 · lines 3025–3027 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> $2i
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b10 · lines 3031–3034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> .
> (11.24)
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b11 · lines 3038–3040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> = VE(w) + E
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b12 · lines 3044–3046 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> Gt −v⇡(St)
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b13 · lines 3050–3052 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> h#
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b14 · lines 3056–3058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> $2i
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b15 · lines 3062–3066 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> Thus, the two objectives are the same except for a variance term that does not depend on
> the parameter vector. The two objectives must therefore have the same optimal parameter
> value w⇤. The overall relationships are summarized in the left side of Figure 11.4.
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b16 · lines 3070–3076 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> ⇤Exercise 11.4 Prove (11.24). Hint: Write the RE as an expectation over possible states
> s of the expectation of the squared error given that St = s. Then add and subtract the
> true value of state s from the error (before squaring), grouping the subtracted true value
> with the return and the added true value with the estimated value. Then, if you expand
> the square, the most complex term will end up being zero, leaving you with (11.24). ⇤
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · b17 · lines 3080–3086 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> ````text
> Now let us return to the BE. The BE is like the VE in that it can be computed from
> knowledge of the MDP but is not learnable from data. But it is not like the VE in that its
> minimum solution is not learnable. The box on the next page presents a counterexample—
> two MRPs that generate the same data distribution but whose minimizing parameter
> vector is di↵erent, proving that the optimal parameter vector is not a function of the
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 297 · book page 275 · visual evidence · lines 3090–3090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=297|PDF page 297]]

> Page inventory records 0 embedded image placements and 19 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=297|View original page]]

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b02 · lines 3101–3103 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> Example 11.4: Counterexample to the learnability of the Bellman error
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b03 · lines 3107–3111 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> To show the full range of possibilities we need a slightly more complex pair of Markov
> reward processes (MRPs) than those considered earlier. Consider the following two
> MRPs:
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b04 · lines 3115–3118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 1
> -1
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b05 · lines 3122–3124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 1
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b06 · lines 3128–3132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> -1
> B
> A
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b07 · lines 3136–3138 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> -1 B
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b08 · lines 3142–3145 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> B
> A
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b09 · lines 3149–3151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 0
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b10 · lines 3155–3157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 0
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b11 · lines 3161–3163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 0
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b12 · lines 3167–3169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> Where two edges leave a state, both transitions are assumed to occur with equal
> ````

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b13 · lines 3173–3180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> probability, and the numbers indicate the reward received. The MRP on the left has
> two states that are represented distinctly. The MRP on the right has three states,
> two of which, B and B0, appear the same and must be given the same approximate
> value. Speciﬁcally, w has two components and the value of state A is given by the ﬁrst
> component and the value of B and B0 is given by the second. The second MRP has
> been designed so that equal time is spent in all three states, so we can take µ(s) = 1
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b14 · lines 3184–3187 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 3,
> for all s.
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b15 · lines 3191–3197 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> Note that the observable data distribution is identical for the two MRPs. In both
> cases the agent will see single occurrences of A followed by a 0, then some number
> of apparent Bs, each followed by a −1 except the last, which is followed by a 1, then
> we start all over again with a single A and a 0, etc. All the statistical details are the
> same as well; in both MRPs, the probability of a string of k Bs is 2−k.
> ````

### Evidence r434

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b16 · lines 3201–3207 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> Now suppose w = 0. In the ﬁrst MRP, this is an exact solution, and the BE is
> zero. In the second MRP, this solution produces a squared error in both B and B0 of
> 1, such that BE = µ(B)1 + µ(B0)1 = 2
> 3. These two MRPs, which generate the same
> data distribution, have di↵erent BEs; the BE is not learnable.
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b17 · lines 3211–3216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> Moreover (and unlike the earlier example for the VE) the minimizing value of w
> is di↵erent for the two MRPs. For the ﬁrst MRP, w = 0 minimizes the BE for any
> γ. For the second MRP, the minimizing w is a complicated function of γ, but in
> the limit, as γ ! 1, it is (−1
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b18 · lines 3220–3225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 2, 0)>. Thus the solution that minimizes BE cannot be
> estimated from data alone; knowledge of the MRP beyond what is revealed in the
> data is required. In this sense, it is impossible in principle to pursue the BE as an
> objective for learning.
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b19 · lines 3229–3238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> It may be surprising that in the second MRP the BE-minimizing value of A is so far
> from zero. Recall that A has a dedicated weight and thus its value is unconstrained
> by function approximation. A is followed by a reward of 0 and transition to a state
> with a value of nearly 0, which suggests vw(A) should be 0; why is its optimal
> value substantially negative rather than 0? The answer is that making vw(A) negative
> reduces the error upon arriving in A from B. The reward on this deterministic transition
> is 1, which implies that B should have a value 1 more than A. Because B’s value is
> approximately zero, A’s value is driven toward −1. The BE-minimizing value of ⇡−1
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · b20 · lines 3242–3245 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> ````text
> 2
> for A is a compromise between reducing the errors on leaving and on entering A.
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 298 · book page 276 · visual evidence · lines 3249–3249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=298|PDF page 298]]

> Page inventory records 0 embedded image placements and 51 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=298|View original page]]

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b02 · lines 3260–3262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> Monte Carlo
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b03 · lines 3266–3268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> Bootstrapping
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b04 · lines 3272–3274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> objectives
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b05 · lines 3278–3280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> objectives
> ````

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b06 · lines 3284–3287 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> Data
> distribution
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b07 · lines 3291–3294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> Data
> distribution
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b08 · lines 3298–3301 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> MDP1
> MDP2
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b09 · lines 3305–3308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> MDP1
> MDP2
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b10 · lines 3312–3314 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> RE
> ````

### Evidence r450

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b11 · lines 3318–3320 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> MSRE
> ````

### Evidence r451

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b12 · lines 3324–3326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> MSTDE
> ````

### Evidence r452

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b13 · lines 3330–3333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> PBE
> TDE
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b14 · lines 3337–3339 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> MSPBE
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b15 · lines 3343–3346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> VE1
> VE2
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b16 · lines 3350–3353 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> MSVE1
> MSVE2
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b17 · lines 3357–3360 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> MSBE1
> MSBE2
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b18 · lines 3364–3367 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> BE2
> BE1
> ````

### Evidence r458

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b19 · lines 3371–3373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> w⇤
> ````

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b20 · lines 3377–3379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> ✓∗
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b21 · lines 3383–3385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> ✓∗
> ````

### Evidence r461

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b22 · lines 3389–3392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 3
> w⇤
> ````

### Evidence r462

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b23 · lines 3396–3398 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 4
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b24 · lines 3402–3404 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 4
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b25 · lines 3408–3410 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 3
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b26 · lines 3414–3416 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> ✓∗
> ````

### Evidence r466

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b27 · lines 3420–3424 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> ✓∗
> w⇤
> w⇤
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b28 · lines 3428–3431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 1
> w⇤
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b29 · lines 3435–3437 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 2
> ````

### Evidence r469

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b30 · lines 3441–3444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 1
> ✓∗
> ````

### Evidence r470

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b31 · lines 3448–3450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> 2
> ````

### Evidence r471

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b32 · lines 3454–3465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> Figure 11.4: Causal relationships among the data distribution, MDPs, and various objectives.
> Left, Monte Carlo objectives: Two di↵erent MDPs can produce the same data distribution
> yet also produce di↵erent VEs, proving that the VE objective cannot be determined from data
> and is not learnable. However, all such VEs must have the same optimal parameter vector, w⇤!
> Moreover, this same w⇤can be determined from another objective, the RE, which is uniquely
> determined from the data distribution. Thus w⇤and the RE are learnable even though the VEs
> are not. Right, Bootstrapping objectives: Two di↵erent MDPs can produce the same data
> distribution yet also produce di↵erent BEs and have di↵erent minimizing parameter vectors;
> these are not learnable from the data distribution. The PBE and TDE objectives and their
> (di↵erent) minima can be directly determined from data and thus are learnable.
> ````

### Evidence r472

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b33 · lines 3469–3474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> data and thus cannot be learned from it. The other bootstrapping objectives that we
> have considered, the PBE and TDE, can be determined from data (are learnable) and
> determine optimal solutions that are in general di↵erent from each other and the BE
> minimums. The general case is summarized in the right side of Figure 11.4.
> ````

### Evidence r473

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · b34 · lines 3478–3488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> ````text
> Thus, the BE is not learnable; it cannot be estimated from feature vectors and other
> observable data. This limits the BE to model-based settings. There can be no algorithm
> that minimizes the BE without access to the underlying MDP states beyond the feature
> vectors. The residual-gradient algorithm is only able to minimize BE because it is allowed
> to double sample from the same state—not a state that has the same feature vector,
> but one that is guaranteed to be the same underlying state. We can see now that there
> is no way around this. Minimizing the BE requires some such access to the nominal,
> underlying MDP. This is an important limitation of the BE beyond that identiﬁed in the
> A-presplit example on page 273. All this directs more attention toward the PBE.
> ````

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 299 · book page 277 · visual evidence · lines 3492–3492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=299|PDF page 299]]

> Page inventory records 0 embedded image placements and 246 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=299|View original page]]

### Evidence r476

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b02 · lines 3503–3506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> 11.7
> Gradient-TD Methods
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b03 · lines 3510–3513 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> We now consider SGD methods for minimizing the PBE. As true SGD methods, these
> Gradient-TD methods have robust convergence properties even under o↵-policy training
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b04 · lines 3517–3524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> and nonlinear function approximation. Remember that in the linear case there is always
> an exact solution, the TD ﬁxed point wTD, at which the PBE is zero. This solution could
> be found by least-squares methods (Section 9.8), but only by methods of quadratic O(d2)
> complexity in the number of parameters. We seek instead an SGD method, which should
> be O(d) and have robust convergence properties. Gradient-TD methods come close to
> achieving these goals, at the cost of a rough doubling of computational complexity.
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b05 · lines 3528–3531 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> To derive an SGD method for the PBE (assuming linear function approximation) we
> begin by expanding and rewriting the objective (11.22) in matrix terms:
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b06 · lines 3535–3537 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> PBE(w) =
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b07 · lines 3541–3545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> µ
> = (⇧¯δw)>D⇧¯δw
> (from (11.14))
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b08 · lines 3549–3551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> &&⇧¯δw
> ````

### Evidence r483

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b09 · lines 3555–3557 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> &&2
> ````

### Evidence r484

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b10 · lines 3561–3563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> = ¯δ>
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b11 · lines 3567–3569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> w⇧>D⇧¯δw
> ````

### Evidence r486

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b12 · lines 3573–3575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> = ¯δ>
> ````

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b13 · lines 3579–3581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>DX
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b14 · lines 3585–3587 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> wDX
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b15 · lines 3591–3593 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> #
> ````

### Evidence r490

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b16 · lines 3597–3600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> $−1X>D¯δw
> (11.25)
> ````

### Evidence r491

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b17 · lines 3604–3606 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> (using (11.13) and the identity ⇧>D⇧= DX
> ````

### Evidence r492

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b18 · lines 3610–3612 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>DX
> ````

### Evidence r493

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b19 · lines 3616–3618 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> =
> ````

### Evidence r494

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b20 · lines 3622–3625 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> .
> (11.26)
> ````

### Evidence r495

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b21 · lines 3629–3631 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>DX
> ````

### Evidence r496

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b22 · lines 3635–3637 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> #
> ````

### Evidence r497

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b23 · lines 3641–3643 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> $−1 X>D)
> ````

### Evidence r498

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b24 · lines 3647–3649 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>D¯δw
> ````

### Evidence r499

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b25 · lines 3653–3655 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>D¯δw
> ````

### Evidence r500

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b26 · lines 3659–3661 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> #
> ````

### Evidence r501

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b27 · lines 3665–3667 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> $>#
> ````

### Evidence r502

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b28 · lines 3671–3673 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> $−1#
> ````

### Evidence r503

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b29 · lines 3677–3679 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> $
> ````

### Evidence r504

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b30 · lines 3683–3685 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> The gradient with respect to w is
> ````

### Evidence r505

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b31 · lines 3689–3691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> .
> ````

### Evidence r506

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b32 · lines 3695–3697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>DX
> ````

### Evidence r507

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b33 · lines 3701–3703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>D¯δw
> ````

### Evidence r508

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b34 · lines 3707–3709 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>D¯δw
> ````

### Evidence r509

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b35 · lines 3713–3715 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> rPBE(w) = 2r
> ````

### Evidence r510

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b36 · lines 3719–3721 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇥
> ````

### Evidence r511

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b37 · lines 3725–3727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> $−1#
> ````

### Evidence r512

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b38 · lines 3731–3733 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> $
> ````

### Evidence r513

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b39 · lines 3737–3739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇤> #
> ````

### Evidence r514

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b40 · lines 3743–3748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> To turn this into an SGD method, we have to sample something on every time step that
> has this quantity as its expected value. Let us take µ to be the distribution of states
> visited under the behavior policy. All three of the factors above can then be written in
> terms of expectations under this distribution. For example, the last factor can be written
> ````

### Evidence r515

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b41 · lines 3752–3754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>D¯δw =
> ````

### Evidence r516

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b42 · lines 3758–3760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> µ(s)x(s)¯δw(s) = E[⇢tδtxt] ,
> ````

### Evidence r517

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b43 · lines 3764–3766 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> s
> ````

### Evidence r518

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b44 · lines 3770–3772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X
> ````

### Evidence r519

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b45 · lines 3776–3779 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> which is just the expectation of the semi-gradient TD(0) update (11.2). The ﬁrst factor
> is the transpose of the gradient of this update:
> ````

### Evidence r520

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b46 · lines 3783–3785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> t
> ````

### Evidence r521

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b47 · lines 3789–3791 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> t x>
> ````

### Evidence r522

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b48 · lines 3795–3797 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> rE[⇢tδtxt]> = E
> ````

### Evidence r523

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b49 · lines 3801–3803 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇢trδ>
> ````

### Evidence r524

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b50 · lines 3807–3809 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> (using episodic δt)
> ````

### Evidence r525

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b51 · lines 3813–3815 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> = E
> ````

### Evidence r526

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b52 · lines 3819–3821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> t
> ````

### Evidence r527

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b53 · lines 3825–3827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇥
> ````

### Evidence r528

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b54 · lines 3831–3833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇤
> ````

### Evidence r529

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b55 · lines 3837–3839 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇢tr(Rt+1 + γw>xt+1 −w>xt)>x>
> ````

### Evidence r530

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b56 · lines 3843–3845 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> .
> ````

### Evidence r531

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b57 · lines 3849–3851 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> = E
> ````

### Evidence r532

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b58 · lines 3855–3857 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> t
> ````

### Evidence r533

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b59 · lines 3861–3863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇥
> ````

### Evidence r534

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b60 · lines 3867–3869 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇤
> ````

### Evidence r535

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b61 · lines 3873–3875 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇢t(γxt+1 −xt)x>
> ````

### Evidence r536

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b62 · lines 3879–3881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇥
> ````

### Evidence r537

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b63 · lines 3885–3887 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇤
> ````

### Evidence r538

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b64 · lines 3891–3894 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> Finally, the middle factor is the inverse of the expected outer-product matrix of the
> feature vectors:
> ````

### Evidence r539

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b65 · lines 3898–3900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> .
> ````

### Evidence r540

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b66 · lines 3904–3906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X>DX =
> ````

### Evidence r541

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b67 · lines 3910–3912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> xtx>
> ````

### Evidence r542

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b68 · lines 3916–3918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> µ(s)x(s)x(s)> = E
> ````

### Evidence r543

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b69 · lines 3922–3924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> t
> ````

### Evidence r544

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b70 · lines 3928–3930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> s
> ````

### Evidence r545

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b71 · lines 3934–3936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> X
> ````

### Evidence r546

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b72 · lines 3940–3942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇥
> ````

### Evidence r547

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · b73 · lines 3946–3948 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> ````text
> ⇤
> ````

### Evidence r548

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation|Source note]] · PDF page 300 · book page 278 · visual evidence · lines 3952–3952 · [[AI Engineer - Attachments/RLbook2020.pdf#page=300|PDF page 300]]

> Page inventory records 0 embedded image placements and 6 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=300|View original page]]

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch11",
  "raw": "Sutton and Barto — RLbook — CH11 Off-policy Methods with Approximation.md",
  "title": "Sutton and Barto · Off-policy Methods with Approximation (PDF 279–300)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 279,
    "last": 300
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-approximation-offpolicy": [
      "Sutton and Barto Chapter 11 on off-policy approximation",
      "artifact",
      "Coverage through the opening of Gradient-TD Methods on book page 278."
    ],
    "off-policy-semi-gradient-td": [
      "Off-policy semi-gradient TD",
      "method",
      "Use behavior data, typically with importance ratios for sampled target choices, and a semi-gradient parameter update."
    ],
    "rl-offpolicy-distribution-mismatch": [
      "Off-policy update distribution mismatch",
      "problem",
      "The behavior trajectory samples states with frequencies unlike those induced by the target policy."
    ],
    "baird-counterexample": [
      "Baird's counterexample",
      "experiment",
      "Linear bootstrapped value updates can diverge under off-policy state update distributions."
    ],
    "rl-deadly-triad": [
      "The deadly triad",
      "concept",
      "Combination of function approximation, bootstrapping and off-policy learning under which unstable updates can arise."
    ],
    "rl-value-projection": [
      "Weighted projection onto the representable value space",
      "method",
      "Find the representable approximation closest in the state-distribution norm."
    ],
    "rl-bellman-operator": [
      "Bellman operator for a policy",
      "method",
      "Map a value estimate to the one-step expected reward plus expected discounted successor estimate."
    ],
    "rl-mean-square-bellman-error": [
      "Mean square Bellman error",
      "metric",
      "Weighted squared difference from the expected Bellman update before projection."
    ],
    "rl-mean-square-projected-bellman-error": [
      "Mean square projected Bellman error",
      "metric",
      "Squared norm of the discrepancy after projecting the Bellman update into the function class."
    ],
    "rl-mean-square-td-error": [
      "Mean square TD error",
      "metric",
      "Expected squared sampled TD error; different from squaring the expected error in each state."
    ],
    "rl-residual-gradient": [
      "Residual-gradient algorithm",
      "method",
      "Minimize an objective based on the Bellman residual using appropriate independent transition samples for a true gradient."
    ],
    "rl-double-sampling": [
      "Independent double-sampling requirement",
      "rule",
      "An unbiased estimate of a product of Bellman expectations can require independent outcomes from the same state."
    ],
    "rl-bellman-error-unlearnability": [
      "Bellman-error non-identifiability from observable features",
      "concept",
      "Different hidden processes can give the same observable data but different Bellman errors for the chosen features."
    ],
    "rlbook-a-split": [
      "Sutton and Barto A-split counterexample",
      "experiment",
      "Stochastic branching demonstrates that minimizing sampled TD squared error can distort correct values."
    ],
    "rlbook-a-presplit": [
      "Sutton and Barto A-presplit example",
      "experiment",
      "State aliasing demonstrates limits of gradient descent on Bellman error."
    ],
    "gradient-td": [
      "Gradient-TD family",
      "method",
      "Use stochastic gradient methods for projected Bellman-error objectives under suitable off-policy conditions."
    ],
    "rl-averaging-approximation": [
      "Averaging function approximation",
      "method",
      "Approximates using averages of observed targets, avoiding extrapolation outside them."
    ],
    "rl-mean-square-return-error": [
      "Mean squared return error",
      "metric",
      "Expected squared discrepancy between a fitted value and its sampled return."
    ],
    "rl-weight-expansion-counterexample": [
      "Single-weight off-policy divergence example",
      "experiment",
      "Repeated updates from a state of estimated value w to one of 2w can cause the shared weight to expand."
    ],
    "rl-pbe-gradient": [
      "Projected Bellman error gradient",
      "rule",
      "The derivative of the projected squared Bellman error for linear value approximation expressed through three expectation factors."
    ],
    "rl-feature-second-moment": [
      "Feature second-moment matrix",
      "concept",
      "The behavior-distribution expectation of the outer product of the feature vector with itself."
    ],
    "rl-expected-td-update-vector": [
      "Expected importance-weighted TD update vector",
      "concept",
      "The expected feature-weighted TD error with the immediate behavior-to-target action ratio."
    ],
    "rlbook-offpolicy-exercises": [
      "Off-policy approximation exercises",
      "task",
      "Derivations and programming exercises on off-policy approximation and learnability."
    ],
    "tsitsiklis-van-roy-counterexample": [
      "Tsitsiklis and Van Roy's counterexample",
      "experiment",
      "A two-dimensional value vector with a shared scalar that diverges under repeated exact least-squares fitting to expected backups."
    ],
    "rlbook-indistinguishable-reward-processes": [
      "Indistinguishable reward processes",
      "experiment",
      "Paired Markov reward processes that agree on observed feature and reward trajectories while differing in underlying objectives."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-approximation-offpolicy",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "off-policy-semi-gradient-td",
      "applies",
      "off-policy-rl",
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r10",
        "r12",
        "r13"
      ]
    ],
    [
      "off-policy-semi-gradient-td",
      "applies",
      "td-bootstrap",
      "description",
      [
        "r33",
        "r34",
        "r39"
      ]
    ],
    [
      "off-policy-semi-gradient-td",
      "warns_about",
      "rl-offpolicy-distribution-mismatch",
      "description",
      [
        "r09",
        "r55",
        "r56",
        "r57",
        "r60",
        "r72",
        "r73",
        "r74"
      ]
    ],
    [
      "baird-counterexample",
      "evaluates",
      "off-policy-semi-gradient-td",
      "illustration",
      [
        "r81",
        "r84",
        "r85",
        "r94",
        "r110",
        "r113",
        "r114",
        "r115",
        "r116"
      ]
    ],
    [
      "rl-deadly-triad",
      "has_part",
      "value-function-approximation",
      "definition",
      [
        "r144",
        "r145",
        "r151",
        "r158"
      ]
    ],
    [
      "rl-deadly-triad",
      "has_part",
      "td-bootstrap",
      "definition",
      [
        "r145",
        "r159"
      ]
    ],
    [
      "rl-deadly-triad",
      "has_part",
      "off-policy-rl",
      "definition",
      [
        "r145",
        "r160"
      ]
    ],
    [
      "rlbook-approximation-offpolicy",
      "uses",
      "baird-counterexample",
      "illustration",
      [
        "r85",
        "r110",
        "r145"
      ]
    ],
    [
      "rl-value-projection",
      "uses",
      "rl-on-policy-state-distribution",
      "description",
      [
        "r165",
        "r166",
        "r167",
        "r168",
        "r201",
        "r206",
        "r223"
      ],
      {
        "scope": "Projection uses the chosen weighting distribution μ, which need not be the target occupancy in off-policy problems."
      }
    ],
    [
      "rl-bellman-operator",
      "uses",
      "bellman-policy-equation",
      "definition",
      [
        "r228",
        "r245",
        "r264"
      ]
    ],
    [
      "rl-mean-square-bellman-error",
      "uses",
      "rl-bellman-operator",
      "definition",
      [
        "r245",
        "r264",
        "r267"
      ]
    ],
    [
      "rl-mean-square-projected-bellman-error",
      "uses",
      "rl-value-projection",
      "definition",
      [
        "r267",
        "r268"
      ]
    ],
    [
      "rl-mean-square-td-error",
      "uses",
      "td-error",
      "definition",
      [
        "r275",
        "r279",
        "r280",
        "r281"
      ]
    ],
    [
      "rlbook-a-split",
      "evaluates",
      "rl-mean-square-td-error",
      "illustration",
      [
        "r319",
        "r325",
        "r327",
        "r333",
        "r345"
      ]
    ],
    [
      "rl-residual-gradient",
      "optimizes",
      "rl-mean-square-bellman-error",
      "description",
      [
        "r346",
        "r370",
        "r377",
        "r389",
        "r390"
      ]
    ],
    [
      "rl-residual-gradient",
      "has_constraint",
      "rl-double-sampling",
      "description",
      [
        "r370"
      ]
    ],
    [
      "rlbook-a-presplit",
      "evaluates",
      "rl-residual-gradient",
      "illustration",
      [
        "r378",
        "r384",
        "r385"
      ]
    ],
    [
      "rl-mean-square-bellman-error",
      "has_constraint",
      "rl-bellman-error-unlearnability",
      "description",
      [
        "r391",
        "r392",
        "r402",
        "r403",
        "r404",
        "r420",
        "r421",
        "r431",
        "r433",
        "r471",
        "r472",
        "r473"
      ]
    ],
    [
      "gradient-td",
      "optimizes",
      "rl-mean-square-projected-bellman-error",
      "description",
      [
        "r476",
        "r478",
        "r514"
      ],
      {
        "scope": "Only the opening derivation lands inside the requested PDF page range."
      }
    ],
    [
      "gradient-td",
      "uses",
      "rl-td-fixed-point",
      "description",
      [
        "r478"
      ],
      {
        "scope": "In the linear case, the PBE is zero at the TD fixed point under the chapter's solvable conditions."
      }
    ],
    [
      "off-policy-semi-gradient-td",
      "uses",
      "importance-sampling",
      "description",
      [
        "r06",
        "r16"
      ],
      {
        "scope": "A one-step ratio corrects the update target; it does not by itself correct the distribution of visited states."
      }
    ],
    [
      "rl-weight-expansion-counterexample",
      "evaluates",
      "off-policy-semi-gradient-td",
      "illustration",
      [
        "r68",
        "r69"
      ],
      {
        "multiplier": "1+α(2γ−1)",
        "condition": "The same update is repeated with no compensatory state updates, even though its ratio equals one."
      }
    ],
    [
      "baird-counterexample",
      "evaluates",
      "rl-on-policy-state-distribution",
      "illustration",
      [
        "r75",
        "r95"
      ],
      {
        "outcome": "Changing the update distribution from uniform to on-policy in the DP example yields convergence with the on-policy error bound."
      }
    ],
    [
      "rl-averaging-approximation",
      "mitigates",
      "rl-deadly-triad",
      "description",
      [
        "r141",
        "r152",
        "r153",
        "r154",
        "r155"
      ],
      {
        "scope": "The source guarantees stability for methods avoiding extrapolation, such as nearest-neighbor or local averaging; ordinary neural approximation is outside this guarantee."
      }
    ],
    [
      "rl-mean-square-return-error",
      "compares",
      "value-approximation-objective",
      "description",
      [
        "r405",
        "r415",
        "r416"
      ],
      {
        "condition": "The on-policy return mean is the true state value.",
        "result": "The return error differs from value error by a return variance term independent of weights; they have the same minimizing parameters."
      }
    ],
    [
      "rl-bellman-error-unlearnability",
      "warns_about",
      "rl-mean-square-bellman-error",
      "illustration",
      [
        "r417",
        "r434",
        "r435",
        "r436",
        "r437"
      ],
      {
        "counterexample": "Two indistinguishable observation distributions paired with different Bellman-optimal approximation parameters."
      }
    ],
    [
      "rl-residual-gradient",
      "requires",
      "rl-double-sampling",
      "description",
      [
        "r306",
        "r314",
        "r371",
        "r372",
        "r373"
      ],
      {
        "scope": "In stochastic dynamics, independent conditional successor draws are needed to estimate the product of expectations without bias."
      }
    ],
    [
      "gradient-td",
      "uses",
      "rl-pbe-gradient",
      "description",
      [
        "r476",
        "r477",
        "r478",
        "r479",
        "r514"
      ],
      {
        "scope": "Gradient methods seek linear per-step cost in the parameter count. The book compares them with quadratic-cost least-squares methods and reports a rough doubling of compute relative to semi-gradient methods."
      }
    ],
    [
      "rl-td-fixed-point",
      "has_value",
      {
        "value": "PBE(w_TD) = 0",
        "datatype": "math"
      },
      "definition",
      [
        "r478"
      ],
      {
        "condition": "Linear value approximation in the stated setting"
      }
    ],
    [
      "rl-mean-square-projected-bellman-error",
      "has_value",
      {
        "value": "PBE(w) = ‖Πδ̄_w‖²_μ = (Πδ̄_w)ᵀDΠδ̄_w = δ̄_wᵀΠᵀDΠδ̄_w",
        "datatype": "math"
      },
      "definition",
      [
        "r479",
        "r480",
        "r481",
        "r482",
        "r483",
        "r484",
        "r485"
      ],
      {
        "notation": "D is diagonal state weighting and δ̄_w is the vector of expected TD errors."
      }
    ],
    [
      "rl-mean-square-projected-bellman-error",
      "has_value",
      {
        "value": "PBE(w) = δ̄_wᵀDX(XᵀDX)⁻¹XᵀDδ̄_w = (XᵀDδ̄_w)ᵀ(XᵀDX)⁻¹(XᵀDδ̄_w)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r499",
        "r500",
        "r501",
        "r502",
        "r503"
      ],
      {
        "equations": "11.25 and 11.26",
        "condition": "Linear feature projection with invertible XᵀDX"
      }
    ],
    [
      "rl-pbe-gradient",
      "has_value",
      {
        "value": "∇PBE(w) = 2 ∇[XᵀDδ̄_w]ᵀ (XᵀDX)⁻¹ (XᵀDδ̄_w)",
        "datatype": "math"
      },
      "definition",
      [
        "r504",
        "r505",
        "r506",
        "r507",
        "r508",
        "r509",
        "r510",
        "r511",
        "r512",
        "r513"
      ]
    ],
    [
      "rl-pbe-gradient",
      "uses",
      "rl-expected-td-update-vector",
      "definition",
      [
        "r514",
        "r515",
        "r516",
        "r517",
        "r518",
        "r519"
      ],
      {
        "distribution": "μ is the distribution of visited states under the behavior policy."
      }
    ],
    [
      "rl-expected-td-update-vector",
      "has_value",
      {
        "value": "XᵀDδ̄_w = Σ_s μ(s)x(s)δ̄_w(s) = E[ρₜδₜxₜ]",
        "datatype": "math"
      },
      "definition",
      [
        "r514",
        "r515",
        "r516",
        "r517",
        "r518",
        "r519"
      ]
    ],
    [
      "rl-expected-td-update-vector",
      "has_value",
      {
        "value": "∇E[ρₜδₜxₜ]ᵀ = E[ρₜ(γxₜ₊₁ − xₜ)xₜᵀ]",
        "datatype": "math"
      },
      "definition",
      [
        "r519",
        "r520",
        "r521",
        "r522",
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
        "r537"
      ],
      {
        "condition": "Episodic δₜ = Rₜ₊₁ + γwᵀxₜ₊₁ − wᵀxₜ"
      }
    ],
    [
      "rl-pbe-gradient",
      "uses",
      "rl-feature-second-moment",
      "definition",
      [
        "r538",
        "r539",
        "r540",
        "r541",
        "r542",
        "r543",
        "r544",
        "r545",
        "r546",
        "r547"
      ],
      {
        "operation": "Inverse of the feature second-moment matrix."
      }
    ],
    [
      "rl-feature-second-moment",
      "has_value",
      {
        "value": "XᵀDX = Σ_s μ(s)x(s)x(s)ᵀ = E[xₜxₜᵀ]",
        "datatype": "math"
      },
      "definition",
      [
        "r538",
        "r539",
        "r540",
        "r541",
        "r542",
        "r543",
        "r544",
        "r545",
        "r546",
        "r547"
      ],
      {
        "distribution": "Behavior-policy state visitation"
      }
    ],
    [
      "rlbook-approximation-offpolicy",
      "has_value",
      {
        "value": "Off-policy approximate prediction and control must handle differences in action choice and differences in which states or pairs receive updates. Importance ratios can correct action probabilities while leaving an off-policy distribution of updated states.",
        "datatype": "text"
      },
      "description",
      [
        "r03",
        "r04",
        "r05",
        "r06",
        "r08",
        "r09"
      ],
      {
        "section": "Chapter 11 introduction"
      }
    ],
    [
      "off-policy-semi-gradient-td",
      "has_value",
      {
        "value": "ρₜ=π(Aₜ∣Sₜ)/b(Aₜ∣Sₜ); wₜ₊₁=wₜ+αρₜδₜ∇v̂(Sₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r21"
      ],
      {
        "equations": "11.1–11.4",
        "targets": "Use reward plus discounted successor estimate in episodic tasks, or differential reward plus undiscounted successor estimate in average-reward tasks."
      }
    ],
    [
      "off-policy-semi-gradient-td",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+αδₜ∇q̂(Sₜ,Aₜ,wₜ); δₜ=Rₜ₊₁+γΣₐπ(a∣Sₜ₊₁)q̂(Sₜ₊₁,a,wₜ)−q̂(Sₜ,Aₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r23",
        "r24",
        "r25",
        "r26",
        "r27",
        "r28",
        "r29",
        "r30",
        "r31",
        "r32",
        "r33"
      ],
      {
        "equation": "11.5",
        "variant": "Semi-gradient Expected Sarsa. The continuing version uses Rₜ₊₁−R̄ₜ and γ=1.",
        "ratio": "The one sampled initial action is conditioned on, and the successor action is averaged."
      }
    ],
    [
      "off-policy-semi-gradient-td",
      "has_value",
      {
        "value": "For n-step Sarsa use w′=w+α(∏ᵢ₌₁ⁿρₜ₊ᵢ)[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,w)]∇q̂(Sₜ,Aₜ,w).",
        "datatype": "math"
      },
      "definition",
      [
        "r34",
        "r35",
        "r36",
        "r37",
        "r38",
        "r39"
      ],
      {
        "equation": "11.6",
        "boundary": "Set ratios after termination to one and use the complete return when the horizon reaches T. The differential case subtracts the time-indexed average reward for each step."
      }
    ],
    [
      "n-step-tree-backup",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ=q̂(Sₜ,Aₜ,w)+Σₖ₌ₜ^{t+n−1}δₖ∏ᵢ₌ₜ₊₁ᵏγπ(Aᵢ∣Sᵢ); w′=w+α[Gₜ:ₜ₊ₙ−q̂(Sₜ,Aₜ,w)]∇q̂(Sₜ,Aₜ,w)",
        "datatype": "math"
      },
      "definition",
      [
        "r40",
        "r41",
        "r42",
        "r43",
        "r44",
        "r45",
        "r46",
        "r47",
        "r48",
        "r49"
      ],
      {
        "equations": "11.7–11.8",
        "variant": "Semi-gradient tree backup with expectation-based TD errors."
      }
    ],
    [
      "rlbook-offpolicy-exercises",
      "has_value",
      {
        "value": "Convert n-step off-policy TD and Q(σ) to semi-gradient algorithms, defining both episodic and continuing returns.",
        "datatype": "text"
      },
      "description",
      [
        "r50",
        "r51",
        "r52"
      ],
      {
        "exercises": "11.1–11.2"
      }
    ],
    [
      "rl-weight-expansion-counterexample",
      "has_value",
      {
        "value": "v̂(S)=w, v̂(S′)=2w, R=0, ρ=1; δ=(2γ−1)w; w′=[1+α(2γ−1)]w",
        "datatype": "math"
      },
      "definition",
      [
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
        "r72",
        "r73"
      ],
      {
        "condition": "Repeated updates on this transition diverge for γ>.5, α>0 and nonzero initial w. Off-policy sampling can suppress updates from the successor that would offset the growth."
      }
    ],
    [
      "baird-counterexample",
      "has_value",
      {
        "value": "Six upper states have values 2wᵢ+w₈ and the lower state w₇+2w₈. The target chooses solid, sending the trajectory to the lower state. Under b, solid probability is 1/7 and dashed probability 6/7, yielding uniform visitation when dashed selects uniformly among the upper states. All rewards are 0 and γ=.99, so true values are exactly representable by zero weights.",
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
        "r84"
      ],
      {
        "figure": "11.1"
      }
    ],
    [
      "baird-counterexample",
      "has_value",
      {
        "value": "wₖ₊₁=wₖ+α|S|⁻¹Σₛ[Eπ(Rₜ₊₁+γv̂(Sₜ₊₁,wₖ)∣Sₜ=s)−v̂(s,wₖ)]∇v̂(s,wₖ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "equation": "11.9",
        "meaning": "Even deterministic expected semi-gradient DP updates can diverge with uniform state weighting. On-policy weighting restores the stated convergence guarantee."
      }
    ],
    [
      "baird-counterexample",
      "has_value",
      {
        "value": "Figure 11.2 compares weight evolution for sampled off-policy TD steps and expected DP sweeps. With α=.01 and initial w=(1,1,1,1,1,1,10,1), both exhibit expanding weights. The following text also discusses related divergence in Q-learning.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r111",
        "r113",
        "r114",
        "r115"
      ],
      {
        "figure": "11.2"
      }
    ],
    [
      "tsitsiklis-van-roy-counterexample",
      "has_value",
      {
        "value": "wₖ₊₁=argmin_w[(w−2γwₖ)²+(2w−2(1−ε)γwₖ)²]=((6−4ε)/5)γwₖ",
        "datatype": "math"
      },
      "definition",
      [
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
        "r139"
      ],
      {
        "example": "11.1",
        "equation": "11.10",
        "condition": "Diverges when γ>5/(6−4ε) and w₀≠0. Feature values are 1 and 2. The second state exits with probability ε and all rewards are zero."
      }
    ],
    [
      "rl-averaging-approximation",
      "has_value",
      {
        "value": "Restricting generalization to averaging can yield useful stability properties, but gives up approximation flexibility.",
        "datatype": "text"
      },
      "description",
      [
        "r141"
      ],
      {
        "section": "11.2"
      }
    ],
    [
      "rlbook-offpolicy-exercises",
      "has_value",
      {
        "value": "Apply approximate Q-learning to Baird’s counterexample and test its weights empirically.",
        "datatype": "text"
      },
      "description",
      [
        "r142",
        "r143"
      ],
      {
        "exercise": "11.3"
      }
    ],
    [
      "rl-deadly-triad",
      "has_value",
      {
        "value": "The interaction of approximation, bootstrapping and an off-policy update distribution can destabilize weight updates. Uniform sweeps and replay can change update distributions. Each component supports an important capability, including scalable generalization, data-efficient backups and parallel learning about multiple target policies.",
        "datatype": "text"
      },
      "description",
      [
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
        "r158",
        "r159",
        "r160",
        "r161",
        "r162"
      ],
      {
        "section": "11.3"
      }
    ],
    [
      "rl-value-projection",
      "has_value",
      {
        "value": "‖v‖²_μ=Σₛ μ(s)v(s)²=vᵀDv; v_w=Xw; Πv=X argmin_w‖v−Xw‖²_μ; Π=X(XᵀDX)⁻¹XᵀD",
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
        "r179",
        "r202",
        "r203",
        "r204",
        "r205",
        "r206",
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
        "r253"
      ],
      {
        "equations": "11.11–11.15",
        "meaning": "Weighted orthogonal projection onto the column space of X."
      }
    ],
    [
      "rl-value-projection",
      "has_value",
      {
        "value": "Figure 11.3 shows a three-state value space and a two-parameter plane of representable functions. The value-error minimizer is Πvπ, while the Bellman error, TD error and projected Bellman error can select distinct points. Reapplying the Bellman operator then projection, when convergent, yields the projected fixed point.",
        "datatype": "text"
      },
      "description",
      [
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
        "r198",
        "r199",
        "r200",
        "r201",
        "r215"
      ],
      {
        "figure": "11.3"
      }
    ],
    [
      "rl-bellman-operator",
      "has_value",
      {
        "value": "(Bπv)(s)=Σₐπ(a∣s)Σₛ′,ᵣ p(s′,r∣s,a)[r+γv(s′)]; vπ=Bπvπ",
        "datatype": "math"
      },
      "definition",
      [
        "r207",
        "r208",
        "r209",
        "r210",
        "r211",
        "r212",
        "r213",
        "r214",
        "r228",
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
        "r267"
      ],
      {
        "equations": "11.16, 11.20–11.21",
        "meaning": "A full expected backup for every state. The true value is its fixed point."
      }
    ],
    [
      "rl-mean-square-bellman-error",
      "has_value",
      {
        "value": "δ̄_w(s)=Eπ[Rₜ₊₁+γv_w(Sₜ₊₁)−v_w(Sₜ)∣Sₜ=s]; BE(w)=‖δ̄_w‖²_μ",
        "datatype": "math"
      },
      "definition",
      [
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
        "r252"
      ],
      {
        "equations": "11.17–11.19",
        "meaning": "Squared expected TD errors, averaged across states."
      }
    ],
    [
      "rl-mean-square-projected-bellman-error",
      "has_value",
      {
        "value": "PBE(w)=‖Πδ̄_w‖²_μ=‖ΠBπv_w−v_w‖²_μ",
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
        "r277"
      ],
      {
        "equation": "11.22",
        "meaning": "Linear TD’s fixed point has zero projected Bellman error even when off-policy semi-gradient updates fail to reach it."
      }
    ],
    [
      "rl-mean-square-td-error",
      "has_value",
      {
        "value": "TDE(w)=Σₛμ(s)Eπ[δₜ²∣Sₜ=s]=E_b[ρₜδₜ²] when μ is b’s distribution",
        "datatype": "math"
      },
      "definition",
      [
        "r276",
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
        "r305",
        "r306"
      ],
      {
        "difference": "Take the square of the sampled TD error before expectation."
      }
    ],
    [
      "rl-residual-gradient",
      "has_value",
      {
        "value": "The naive TDE step is w′=w+αρₜδₜ[∇v̂(Sₜ,w)−γ∇v̂(Sₜ₊₁,w)].",
        "datatype": "math"
      },
      "definition",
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
        "r317",
        "r318"
      ],
      {
        "equation": "11.23"
      }
    ],
    [
      "rlbook-a-split",
      "has_value",
      {
        "value": "A starts each episode and branches to B or C with equal probability at reward 0. B then yields 1 and C 0. True values are (.5,1,0), but naive residual-gradient minimizes TDE at (.5,.75,.25), with 1/16 versus 1/8 for the true values.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r345"
      ],
      {
        "example": "11.2"
      }
    ],
    [
      "rl-residual-gradient",
      "has_value",
      {
        "value": "For the Bellman-error step, w′=w−αE_b[ρₜδₜ∣Sₜ] E_b[ρₜ∇δₜ∣Sₜ].",
        "datatype": "math"
      },
      "definition",
      [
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
        "r374"
      ],
      {
        "scope": "Gradient of squared expected TD error"
      }
    ],
    [
      "rl-double-sampling",
      "has_value",
      {
        "value": "An unbiased estimate of the product of conditional means needs independent successor draws from the same underlying state, or a deterministic transition where successor variability is absent. Standard sequential interaction gives one transition per visit. Model access can provide the extra draw.",
        "datatype": "text"
      },
      "description",
      [
        "r370",
        "r371",
        "r372",
        "r373",
        "r376",
        "r377"
      ],
      {
        "section": "11.5"
      }
    ],
    [
      "rlbook-a-presplit",
      "has_value",
      {
        "value": "Start in A₁ or A₂ equally, and alias them to one feature. The paths from each are deterministic, respectively through B and C, and look like the A-split from features alone. Semi-gradient TD produces the desired shared A estimate .5 and B,C values 1,0. With deterministic transitions BE equals TDE and residual gradients give B,C values .75,.25.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r389",
        "r390"
      ],
      {
        "example": "11.3"
      }
    ],
    [
      "rlbook-indistinguishable-reward-processes",
      "has_value",
      {
        "value": "One process has a single state emitting reward 0 or 2 with equal probability. A second has two indistinguishable states with deterministic reward 0 or 2 according to current state and uniform successors. Both produce the same observed reward distribution and feature x=1. For γ=0 and w=1, VE is 0 or 1 respectively, but the minimizing w is 1 in both.",
        "datatype": "text"
      },
      "illustration",
      [
        "r392",
        "r393",
        "r394",
        "r395",
        "r396",
        "r397",
        "r398",
        "r399",
        "r400",
        "r402",
        "r403",
        "r404"
      ],
      {
        "result": "Value error can differ while the observable process and optimal approximation agree."
      }
    ],
    [
      "rl-mean-square-return-error",
      "has_value",
      {
        "value": "RE(w)=E[(Gₜ−v̂(Sₜ,w))²]=VE(w)+E[(Gₜ−vπ(Sₜ))²]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r415"
      ],
      {
        "equation": "11.24",
        "reason": "The conditional cross term vanishes, yielding the same minimizer for RE and VE under the stated on-policy distribution."
      }
    ],
    [
      "rlbook-offpolicy-exercises",
      "has_value",
      {
        "value": "Prove the return-error decomposition by expanding around the true conditional value.",
        "datatype": "text"
      },
      "description",
      [
        "r416"
      ],
      {
        "exercise": "11.4"
      }
    ],
    [
      "rl-bellman-error-unlearnability",
      "has_value",
      {
        "value": "The two-state MRP has distinguishable states A and B. The three-state MRP has A and two aliased B states, producing the same observed features and rewards. Runs of k apparent Bs have probability 2⁻ᵏ. At w=0 the two-state model has BE=0 and the three-state model BE=2/3. Their minimizers differ. The three-state model’s minimizer approaches (−.5,0) as γ→1.",
        "datatype": "text"
      },
      "illustration",
      [
        "r417",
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
        "r439"
      ],
      {
        "example": "11.4"
      }
    ],
    [
      "rl-bellman-error-unlearnability",
      "has_value",
      {
        "value": "Figure 11.4 shows how identical observable distributions can yield differing latent VE and BE objectives. RE determines the shared VE minimizer, but the BE minimizers can also differ. PBE and TDE are each computable from observable data. Minimizing BE requires additional information such as access to the underlying state.",
        "datatype": "text"
      },
      "description",
      [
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
        "r460",
        "r461",
        "r462",
        "r463",
        "r464",
        "r465",
        "r466",
        "r467",
        "r468",
        "r469",
        "r470",
        "r471",
        "r472",
        "r473",
        "r474"
      ],
      {
        "figure": "11.4"
      }
    ],
    [
      "rl-pbe-gradient",
      "has_value",
      {
        "value": "PBE(w)=δ̄_wᵀΠᵀDΠδ̄_w=(XᵀDδ̄_w)ᵀ(XᵀDX)⁻¹(XᵀDδ̄_w); ∇PBE(w)=2J_zᵀC⁻¹z, z=XᵀDδ̄_w, C=XᵀDX",
        "datatype": "math"
      },
      "definition",
      [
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
        "r548"
      ],
      {
        "equations": "11.25–11.26",
        "meaning": "J_z is the Jacobian of z with respect to the weights."
      }
    ],
    [
      "rl-expected-td-update-vector",
      "has_value",
      {
        "value": "z=XᵀDδ̄_w=E_b[ρₜδₜxₜ]; J_zᵀ=E_b[ρₜ(γxₜ₊₁−xₜ)xₜᵀ]",
        "datatype": "math"
      },
      "definition",
      [
        "r515",
        "r516",
        "r517",
        "r518",
        "r519",
        "r520",
        "r521",
        "r522",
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
        "r537"
      ],
      {
        "scope": "Off-policy expectations for the projected Bellman-error gradient"
      }
    ],
    [
      "rl-feature-second-moment",
      "has_value",
      {
        "value": "C=XᵀDX=Σₛ μ(s)x(s)x(s)ᵀ=E_b[xₜxₜᵀ]",
        "datatype": "math"
      },
      "definition",
      [
        "r538",
        "r539",
        "r540",
        "r541",
        "r542",
        "r543",
        "r544",
        "r545",
        "r546",
        "r547"
      ],
      {
        "scope": "Uncentered second moment under the behavior state distribution."
      }
    ],
    [
      "gradient-td",
      "has_value",
      {
        "value": "Gradient-TD uses true stochastic-gradient updates on projected Bellman error. Linear least-squares methods can find the same fixed point with quadratic computation. Gradient-TD seeks robust convergence with linear per-step work.",
        "datatype": "text"
      },
      "description",
      [
        "r477",
        "r478"
      ],
      {
        "section": "11.7 introduction"
      }
    ],
    [
      "rl-mean-square-return-error",
      "has_value",
      {
        "value": "The rendered equation separates squared prediction error from the variance of the return conditioned on the underlying state.",
        "datatype": "text"
      },
      "description",
      [
        "r418",
        "r410",
        "r411"
      ],
      {
        "equation": "11.24"
      }
    ],
    [
      "rlbook-approximation-offpolicy",
      "contains",
      "rlbook-offpolicy-exercises",
      "description",
      [
        "r50",
        "r416"
      ],
      {}
    ],
    [
      "tsitsiklis-van-roy-counterexample",
      "supports",
      "rl-deadly-triad",
      "description",
      [
        "r116",
        "r138",
        "r145"
      ],
      {}
    ],
    [
      "rlbook-a-split",
      "evaluates",
      "rl-mean-square-td-error",
      "description",
      [
        "r330",
        "r337"
      ],
      {}
    ],
    [
      "rlbook-a-presplit",
      "evaluates",
      "rl-mean-square-bellman-error",
      "description",
      [
        "r378",
        "r386"
      ],
      {}
    ],
    [
      "rlbook-indistinguishable-reward-processes",
      "compares",
      "value-approximation-objective",
      "description",
      [
        "r403",
        "r404"
      ],
      {}
    ],
    [
      "gradient-td",
      "optimizes",
      "rl-mean-square-projected-bellman-error",
      "description",
      [
        "r477",
        "r479"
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
    "r22": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r53": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r54": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r71": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r83": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r112": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r140": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r156": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r157": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r163": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r164": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r180": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r216": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r254": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r278": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r316": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r344": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r375": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r388": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r401": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r419": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r440": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r475": [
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
  "raw_sha256": "20fe023a8f21623ac3a1d0e20d9b5cb8d04d6ad482b3000e4f08d5604af9faa7",
  "summary_sha256": "eafcd5943194aad609bef419ad6ec98223d1fb1b1484daedcadae844feaf7375"
}
-->
