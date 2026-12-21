---
type: kg-source
kg_id: sutton-barto-rlbook-ch13
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: f062cd931e7fd0ca09e2f65c7e60ace4833521cf0b906351e9c117b53f970612
summary_sha256: 46d29801619588a6e7718ef23bff4b33c70c78a3cb8588abd22b4bc0c9cfd5a2
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-policy-optimization", "topic/rl-function-approximation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Policy Gradient Methods (PDF 343–360)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF pages 343–360]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient|Sutton and Barto Chapter 13 on policy gradients]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] [[#Evidence r05|r05]] ^a-530d695ff233
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient|Sutton and Barto Chapter 13 on policy gradients]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · definition · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence r07|r07]] ^a-d83ace7026dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence r07|r07]] ^a-e1ea106b3713
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] · description · [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r178|r178]] ^a-18701ce3b0f2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-softmax-policy-parameterization|Softmax action-preference policy]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r17|r17]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] ^a-92da13d249dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-short-corridor|Short-corridor switched-actions task]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-softmax-policy-parameterization|Softmax action-preference policy]] · illustration · [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r45|r45]] [[#Evidence r244|r244]] [[#Evidence r260|r260]] ^a-00dbc6921485
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · definition · [[#Evidence r203|r203]] [[#Evidence r223|r223]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] ^a-9fafbaedf2a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-log-probability-gradient|Action log-probability gradient]] · definition · [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r235|r235]] ^a-06ebff7dca37
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · scope = Complete sampled return, and the extra γᵗ in the discounted episodic pseudocode. · [[#Evidence r218|r218]] [[#Evidence r221|r221]] [[#Evidence r223|r223]] [[#Evidence r228|r228]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] ^a-82fbee366f3d
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-short-corridor|Short-corridor switched-actions task]] · observation · [[#Evidence r244|r244]] [[#Evidence r260|r260]] ^a-174ab2cb74a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] · definition · [[#Evidence r271|r271]] [[#Evidence r290|r290]] [[#Evidence r296|r296]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] ^a-abd9f39d0631
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-dependent-policy-baseline|State-dependent policy-gradient baseline]] · definition · constraint = Must be independent of sampled action at the given state to preserve the expected gradient. · [[#Evidence r290|r290]] [[#Evidence r296|r296]] [[#Evidence r300|r300]] [[#Evidence r307|r307]] ^a-972ee22c5ff4
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **benchmarked against** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] · observation · setting = Short-corridor experiment; adding a baseline sped learning in the reported setting. · [[#Evidence r329|r329]] [[#Evidence r332|r332]] ^a-a69f32a24f80
- [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · definition · [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] ^a-9275ebdfd62c
- [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-actor|Policy actor]] · definition · [[#Evidence r334|r334]] [[#Evidence r354|r354]] [[#Evidence r356|r356]] ^a-15109503b0df
- [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-critic|Value critic]] · definition · scope = A critic bootstraps for the actor. Ordinary REINFORCE with a baseline estimates values but lacks this bootstrapping role. · [[#Evidence r334|r334]] [[#Evidence r354|r354]] [[#Evidence r356|r356]] ^a-49a9448c6418
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] · definition · [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r365|r365]] ^a-612cd3672127
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-sample-transition|Sample a policy transition]] · description · [[#Evidence r355|r355]] [[#Evidence r356|r356]] ^a-07ff3e61e0d8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-compute-td-error|Compute actor–critic TD error]] · description · [[#Evidence r356|r356]] ^a-d5d2357d6ab8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-critic|Update value critic]] · description · [[#Evidence r356|r356]] ^a-ee2e6c00abf6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] · description · [[#Evidence r356|r356]] ^a-55bc4434cd0f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-sample-transition|Sample a policy transition]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-compute-td-error|Compute actor–critic TD error]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[#Evidence r356|r356]] ^a-440fb88bede4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-compute-td-error|Compute actor–critic TD error]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-critic|Update value critic]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[#Evidence r356|r356]] ^a-d427ed3b3e62
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-critic|Update value critic]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · [[#Evidence r356|r356]] ^a-09082276fde9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-sample-transition|Sample a policy transition]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] · condition = Advance I ← γI and S ← S′, then repeat while the successor is nonterminal. · [[#Evidence r355|r355]] [[#Evidence r356|r356]] ^a-d9eab8b972cc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-ac-update-actor|Update policy actor]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-log-probability-gradient|Action log-probability gradient]] · definition · [[#Evidence r356|r356]] ^a-33cc2deab2d8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] · definition · [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] ^a-2caecc601a77
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · architecture = Separate actor and critic traces and step sizes, with shared TD error. · [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] ^a-58c6dc234800
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient|Continuing reward-rate policy gradient]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r371|r371]] [[#Evidence r376|r376]] [[#Evidence r380|r380]] [[#Evidence r387|r387]] ^a-21f5a562b096
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient|Continuing reward-rate policy gradient]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-steady-state-distribution|Stationary state distribution]] · definition · [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r387|r387]] [[#Evidence r389|r389]] [[#Evidence r458|r458]] ^a-87f99b3dffa6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-differential-return|Differential return]] · description · scope = Continuing reward-rate variant uses a running reward baseline with differential TD error. · [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] ^a-d769cb3d2cbd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gaussian-policy|Gaussian continuous-action policy]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy|Reinforcement learning policy]] · definition · [[#Evidence r536|r536]] [[#Evidence r537|r537]] [[#Evidence r567|r567]] [[#Evidence r568|r568]] [[#Evidence r579|r579]] [[#Evidence r587|r587]] ^a-4d1478a77753
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **has value** θₜ₊₁=θₜ+αGₜ∇ ln π(Aₜ∣Sₜ,θₜ) · definition · equation = 13.8 · discounted episodic pseudocode = Multiply the return-weighted term again by γᵗ. · [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] ^a-e2cbb3ac4680
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **has value** δ=Gₜ−v̂(Sₜ,w); w←w+αʷδ∇v̂(Sₜ,w); θ←θ+αᶿγᵗδ∇ ln π(Aₜ∣Sₜ,θ) · definition · scope = Discounted episodic case · [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r310|r310]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] ^a-f9cf8ebd8e51
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has value** δ=R+γv̂(S′,w)−v̂(S,w); w←w+αʷδ∇v̂(S,w); θ←θ+αᶿIδ∇ ln π(A∣S,θ) · definition · terminal = v̂(terminal,w)=0 · initial = I=1 · [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] ^a-22b76c1b4da7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient|Continuing reward-rate policy gradient]] **has value** J(θ)=r(π)=Σ_s μ(s) Σ_a π(a∣s) Σ_{s′,r}p(s′,r∣s,a)r · definition · equation = 13.15 · condition = Policy's steady-state distribution exists and is independent of the start state. · [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] ^a-323ef9fa49a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gaussian-policy|Gaussian continuous-action policy]] **has value** μ(s,θ)=θ_μᵀx_μ(s); σ(s,θ)=exp(θ_σᵀx_σ(s)) · definition · equation = 13.20 · reason = Exponentiating the scale parameter keeps the standard deviation positive. · [[#Evidence r579|r579]] [[#Evidence r580|r580]] [[#Evidence r581|r581]] [[#Evidence r582|r582]] [[#Evidence r583|r583]] [[#Evidence r584|r584]] [[#Evidence r585|r585]] [[#Evidence r586|r586]] [[#Evidence r587|r587]] ^a-d4b84c69313a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-all-actions-policy-gradient|All-actions policy gradient]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · definition · condition = Evaluate every available action with approximate q̂. · [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] ^a-7ebf6124975b
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-variance|Policy gradient estimator variance]] · description · scope = A suitable action-independent baseline can lower the variance of the score-function update. The expected gradient stays the same. · [[#Evidence r283|r283]] [[#Evidence r290|r290]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] ^a-65f149be745e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gaussian-policy|Gaussian continuous-action policy]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-log-probability-gradient|Action log-probability gradient]] · description · scope = The density is normalized over continuous actions and does not give the probability of an exact single action. · [[#Evidence r536|r536]] [[#Evidence r537|r537]] [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] [[#Evidence r542|r542]] [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] [[#Evidence r548|r548]] [[#Evidence r549|r549]] [[#Evidence r550|r550]] [[#Evidence r551|r551]] [[#Evidence r552|r552]] [[#Evidence r553|r553]] [[#Evidence r554|r554]] [[#Evidence r555|r555]] [[#Evidence r556|r556]] [[#Evidence r557|r557]] [[#Evidence r558|r558]] [[#Evidence r559|r559]] [[#Evidence r560|r560]] [[#Evidence r561|r561]] [[#Evidence r562|r562]] [[#Evidence r563|r563]] [[#Evidence r564|r564]] [[#Evidence r565|r565]] [[#Evidence r566|r566]] [[#Evidence r567|r567]] [[#Evidence r568|r568]] [[#Evidence r569|r569]] [[#Evidence r570|r570]] [[#Evidence r571|r571]] [[#Evidence r572|r572]] [[#Evidence r573|r573]] [[#Evidence r574|r574]] [[#Evidence r575|r575]] [[#Evidence r576|r576]] [[#Evidence r577|r577]] ^a-3da1ed03b6c0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] **has value** ∇J(θ) ∝ Σ_s μ(s)Σₐ q_π(s,a)∇π(a∣s,θ) · definition · equation = 13.5 · scope = Episodic theorem. The factor is average episode length when μ is normalized; the continuing average-reward expression has unit factor. · [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] ^a-fc8564b58480
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-all-actions-policy-gradient|All-actions policy gradient]] **has value** θₜ₊₁=θₜ+αΣₐ q̂(Sₜ,a,w)∇π(a∣Sₜ,θₜ) · definition · equations = 13.6 and 13.7 · [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] ^a-a93ac55089b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-action-log-probability-gradient|Action log-probability gradient]] **has value** ∇ ln π(a∣s,θ)=x(s,a)−Σ_b π(b∣s,θ)x(s,b) · definition · equation = 13.9 · condition = Linear preferences with softmax. · [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] ^a-c282d10f2e26
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] **has value** ∇J(θ) ∝ Σ_s μ(s)Σₐ[q_π(s,a)−b(s)]∇π(a∣s,θ) · definition · equation = 13.10 · reason = Σₐb(s)∇π(a∣s,θ)=b(s)∇1=0. · [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] ^a-06b7744fca05
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] **has value** θₜ₊₁=θₜ+α[Gₜ−b(Sₜ)]∇ ln π(Aₜ∣Sₜ,θₜ) · definition · equation = 13.11 · [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] ^a-cff19314bf89
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has value** θₜ₊₁=θₜ+α[Gₜ:ₜ₊₁−v̂(Sₜ,w)]∇ ln π(Aₜ∣Sₜ,θₜ)=θₜ+αδₜ∇ ln π(Aₜ∣Sₜ,θₜ) · definition · equations = 13.12–13.14 · [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] ^a-e751ec031c9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gaussian-policy|Gaussian continuous-action policy]] **has value** π(a∣s,θ)=[σ(s,θ)√(2π)]⁻¹ exp[−(a−μ(s,θ))²/(2σ(s,θ)²)] · definition · equations = 13.18 and 13.19 · [[#Evidence r536|r536]] [[#Evidence r537|r537]] [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] [[#Evidence r542|r542]] [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] [[#Evidence r548|r548]] [[#Evidence r549|r549]] [[#Evidence r550|r550]] [[#Evidence r551|r551]] [[#Evidence r552|r552]] [[#Evidence r553|r553]] [[#Evidence r554|r554]] [[#Evidence r555|r555]] [[#Evidence r556|r556]] [[#Evidence r557|r557]] [[#Evidence r558|r558]] [[#Evidence r559|r559]] [[#Evidence r560|r560]] [[#Evidence r561|r561]] [[#Evidence r562|r562]] [[#Evidence r563|r563]] [[#Evidence r564|r564]] [[#Evidence r565|r565]] [[#Evidence r566|r566]] [[#Evidence r567|r567]] [[#Evidence r568|r568]] [[#Evidence r569|r569]] [[#Evidence r570|r570]] [[#Evidence r571|r571]] [[#Evidence r572|r572]] [[#Evidence r573|r573]] [[#Evidence r574|r574]] [[#Evidence r575|r575]] [[#Evidence r576|r576]] ^a-78b7dcaa06e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-episodic-policy-gradient-proof|Episodic policy gradient proof]] · description · [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] ^a-14f3b04079a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient-proof|Continuing policy gradient proof]] · description · [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] [[#Evidence r520|r520]] [[#Evidence r521|r521]] [[#Evidence r522|r522]] [[#Evidence r523|r523]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] [[#Evidence r527|r527]] [[#Evidence r528|r528]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r531|r531]] [[#Evidence r532|r532]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] [[#Evidence r535|r535]] [[#Evidence r493|r493]] ^a-71b8e8623813
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-episodic-policy-gradient-proof|Episodic policy gradient proof]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bellman-policy-equation|Bellman expectation equation]] · description · mechanism = Differentiate v_π as a policy-weighted q_π sum, then apply the product rule and differentiate successor values through the transition model. · [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] ^a-badf940fc24d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-episodic-policy-gradient-proof|Episodic policy gradient proof]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-episode-occupancy|Episodic state occupancy]] · description · mechanism = Repeated unrolling makes successor terms weighted by k-step transition probabilities. Their sum is expected occupancy, which normalizes to μ. · [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] ^a-6b93204a526b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient-proof|Continuing policy gradient proof]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-steady-state-distribution|Stationary state distribution]] · description · mechanism = Stationarity equates the successor distribution with μ. Thus the weighted current and next value gradients cancel. · [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] [[#Evidence r520|r520]] [[#Evidence r521|r521]] [[#Evidence r522|r522]] [[#Evidence r523|r523]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] [[#Evidence r527|r527]] [[#Evidence r528|r528]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r531|r531]] [[#Evidence r532|r532]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] [[#Evidence r535|r535]] ^a-26a8a94791e4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-short-corridor|Short-corridor switched-actions task]] **has value** 0.59 · observation · meaning = Approximate optimal probability of a right action for shared state features. · state value = About −11.6 at start; ε=0.1 right- and left-greedy policies give less than −44 and −82 respectively. · dynamics = Three nonterminal states; left/right reversed in the middle, substep reward −1. · [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] ^a-d36329d10a2b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-softmax-policy-parameterization|Softmax action-preference policy]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/epsilon-greedy|Epsilon-greedy action selection]] · description · scope = Learned preferences can approach determinism or learn a specific stochastic mix; fixed ε soaks up probability and argmax switches can be discontinuous. · [[#Evidence r21|r21]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r50|r50]] ^a-365330680ce6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-short-corridor-reinforce-comparison|REINFORCE short-corridor comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce-with-baseline|REINFORCE with baseline]] · observation · measurement = Episode return averaged across 100 runs, with good step sizes as plotted. · [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r332|r332]] ^a-675f29e4b78b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-short-corridor-reinforce-comparison|REINFORCE short-corridor comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] · observation · [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] ^a-9aa47f26c41b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-softmax-policy-parameterization|Softmax action-preference policy]] **has value** π(a∣s,θ)=exp h(s,a,θ) / Σ_b exp h(s,b,θ); h(s,a,θ)=θᵀx(s,a) in the linear example · definition · equations = 13.2 and 13.3 · [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-81f434882ba7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **has value** J(θ)=v_{π_θ}(s₀) in the episodic case · definition · equation = 13.4 · condition = The proof uses a fixed initial state and undiscounted episodic values. · [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] ^a-1e1a1a2fcaac
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-episodic-policy-gradient-proof|Episodic policy gradient proof]] **has value** ∇v_π(s)=Σₐ[q_π(s,a)∇π(a∣s)+π(a∣s)Σ_s′p(s′∣s,a)∇v_π(s′)] · definition · scope = Undiscounted episodic proof · [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] ^a-413e74d7b88c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient-proof|Continuing policy gradient proof]] **has value** ∇r(θ)=Σₐ[q_π(s,a)∇π(a∣s)+π(a∣s)Σ_s′p(s′∣s,a)∇v_π(s′)]−∇v_π(s) · definition · condition = q_π and v_π represent differential values as in equation 13.17. · [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] ^a-dd9246dbbfbb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-bandit|Gradient bandit]] · description · connection = The bandit method develops analogous gradient steps before the MDP treatment. · [[#Evidence r08|r08]] ^a-a8e79c33f96b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-continuing-policy-gradient|Continuing reward-rate policy gradient]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · description · objective = Continuing average reward rate as in Chapter 10. · [[#Evidence r11|r11]] ^a-ca1c94655e5e
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **has constraint** Standard diminishing-step conditions support convergence to a local optimum; Monte Carlo updates can have high variance. · description · [[#Evidence r263|r263]] ^a-8a9f24b328fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · description · scope = Direct policy parameterization can express stochastic or continuous actions, and the gradient theorem does not require differentiating visitation. Baselines can reduce variance; critic methods can trade some bias for convenient and lower-variance updates. · [[#Evidence r616|r616]] [[#Evidence r617|r617]] [[#Evidence r618|r618]] [[#Evidence r619|r619]] [[#Evidence r620|r620]] ^a-fe3d589759fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **has value** Sutton, McAllester, Singh and Mansour 2000 · reported · scope = Terminology and principal treatment; the history also notes early antecedents, natural and deterministic gradients, off-policy gradients, entropy regularization, and Thomas's (2014) discount factor observation. · [[#Evidence r622|r622]] [[#Evidence r623|r623]] [[#Evidence r626|r626]] [[#Evidence r627|r627]] [[#Evidence r628|r628]] ^a-1038c739b6a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-short-corridor|Short-corridor switched-actions task]] **has value** Developed with Eric Graves · reported · [[#Evidence r629|r629]] ^a-cd32219ebd72
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient-theorem|Policy gradient theorem]] **has value** Marbach and Tsitsiklis 1998 and 2001; Sutton et al. 2000 · reported · scope = Independent early derivations; similar expressions and follow-on proofs are cited. · [[#Evidence r630|r630]] ^a-9c4f0f8f50e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **has value** Williams 1987 and 1992 · reported · scope = Attribution and convergence work by Phansalkar and Thathachar (1995) for modified algorithms. · [[#Evidence r631|r631]] [[#Evidence r632|r632]] ^a-6a7727658ec5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-all-actions-policy-gradient|All-actions policy gradient]] **has value** Expected policy gradients; mean actor critic · reported · scope = Related methods developed from an early circulated proposal by Sutton, Singh and McAllester. · [[#Evidence r633|r633]] ^a-8edea83c369a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-dependent-policy-baseline|State-dependent policy-gradient baseline]] **has value** Williams 1987 and 1992 · reported · scope = The chapter cites later optimal-baseline analyses and work arguing for corrected action-dependent baselines. · [[#Evidence r634|r634]] ^a-3e28743d0eb2
- [[AI Engineer - Knowledge Graph/Graph/Entities/actor-critic|Actor–critic]] **has value** Witten 1977; Barto, Sutton and Anderson 1983; Sutton 1984 · reported · scope = Early algorithms. The book’s presentation draws on Degris, White and Sutton 2012. · [[#Evidence r635|r635]] ^a-4e34692c6b7d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gaussian-policy|Gaussian continuous-action policy]] **has value** Williams 1987 and 1992 · reported · scope = Early treatment of continuous actions credited by the book; the source separately records the plot's attribution. · [[#Evidence r636|r636]] ^a-d58c65c18a28
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] **has value** θₜ₊₁=θₜ+α ĝ(θₜ), with E[ĝ(θₜ)] approximating ∇J(θₜ) · definition · equation = 13.1 · notation = θ for policy parameters; w for an optional value approximator. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] ^a-231e596a628c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient-exercises|Policy gradient exercises]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-gradient|Policy-gradient learning]] · description · [[#Evidence r47|r47]] [[#Evidence r243|r243]] [[#Evidence r588|r588]] [[#Evidence r603|r603]] ^a-20cc02a00fc9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient-exercises|Policy gradient exercises]] **has value** Derive the exact right-action probability that optimizes the short corridor. · description · exercise = 13.1 · [[#Evidence r47|r47]] [[#Evidence r48|r48]] ^a-61733e156043
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient-exercises|Policy gradient exercises]] **has value** Extend occupancy, the theorem, the proof and REINFORCE derivation to discounted episodic updates with γᵗ. · description · exercise = 13.2 · [[#Evidence r243|r243]] ^a-d9ffb399ffc5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient-exercises|Policy gradient exercises]] **has value** Derive Gaussian score components: [(a−μ)/σ²]x_μ and [((a−μ)²/σ²)−1]x_σ. · description · exercise = 13.4 · [[#Evidence r588|r588]] [[#Evidence r589|r589]] [[#Evidence r590|r590]] [[#Evidence r591|r591]] [[#Evidence r592|r592]] [[#Evidence r593|r593]] [[#Evidence r594|r594]] [[#Evidence r595|r595]] [[#Evidence r596|r596]] [[#Evidence r597|r597]] [[#Evidence r598|r598]] [[#Evidence r599|r599]] [[#Evidence r600|r600]] [[#Evidence r601|r601]] [[#Evidence r602|r602]] [[#Evidence r613|r613]] ^a-112d64e0bfdb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-policy-gradient-exercises|Policy gradient exercises]] **has value** Show a two-action softmax with linear preference difference yields a logistic Bernoulli policy; derive its REINFORCE update and action score using f′=f(1−f). · description · exercise = 13.5 · [[#Evidence r603|r603]] [[#Evidence r604|r604]] [[#Evidence r605|r605]] [[#Evidence r606|r606]] [[#Evidence r607|r607]] [[#Evidence r608|r608]] [[#Evidence r609|r609]] [[#Evidence r610|r610]] [[#Evidence r611|r611]] [[#Evidence r612|r612]] [[#Evidence r613|r613]] ^a-aa32c74c96fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-one-step-actor-critic|One-step episodic actor–critic]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-critic|Value critic]] · illustration · scope = Box or equation styling on the anchored page comes with the derivation. · [[#Evidence r334|r334]] [[#Evidence r349|r349]] [[#Evidence r351|r351]] ^a-6c6e1853a317
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-average-reward|Average reward objective]] · definition · scope = The continuing algorithm box uses average reward and separate traces. · [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] [[#Evidence r402|r402]] ^a-afe459c25fc0

## Coverage

- r01 · Raw 5–7 · PDF page 343 · book page 321 · b01 · [[#Evidence r01|evidence]] for [[#^a-530d695ff233|a-530d695ff233]]
- r02 · Raw 11–13 · PDF page 343 · book page 321 · b02 · navigation · Chapter, subsection or historical-notes heading.
- r03 · Raw 17–28 · PDF page 343 · book page 321 · b03 · [[#Evidence r03|evidence]] for [[#^a-530d695ff233|a-530d695ff233]] [[#^a-d83ace7026dd|a-d83ace7026dd]] [[#^a-e1ea106b3713|a-e1ea106b3713]] [[#^a-231e596a628c|a-231e596a628c]]
- r04 · Raw 32–34 · PDF page 343 · book page 321 · b04 · [[#Evidence r04|evidence]] for [[#^a-231e596a628c|a-231e596a628c]]
- r05 · Raw 38–43 · PDF page 343 · book page 321 · b05 · [[#Evidence r05|evidence]] for [[#^a-530d695ff233|a-530d695ff233]] [[#^a-d83ace7026dd|a-d83ace7026dd]] [[#^a-e1ea106b3713|a-e1ea106b3713]] [[#^a-231e596a628c|a-231e596a628c]]
- r06 · Raw 47–51 · PDF page 343 · book page 321 · b06 · [[#Evidence r06|evidence]] for [[#^a-231e596a628c|a-231e596a628c]]
- r07 · Raw 55–65 · PDF page 343 · book page 321 · b07 · [[#Evidence r07|evidence]] for [[#^a-d83ace7026dd|a-d83ace7026dd]] [[#^a-e1ea106b3713|a-e1ea106b3713]] [[#^a-231e596a628c|a-231e596a628c]]
- r08 · Raw 69–73 · PDF page 343 · book page 321 · b08 · [[#Evidence r08|evidence]] for [[#^a-a8e79c33f96b|a-a8e79c33f96b]]
- r09 · Raw 77–77 · PDF page 343 · book page 321 · visual evidence · [[#Evidence r09|evidence]] for [[#^a-231e596a628c|a-231e596a628c]]
- r10 · Raw 81–84 · PDF page 344 · book page 322 · b01 · navigation · Running heading or folio retained at its original page.
- r11 · Raw 88–91 · PDF page 344 · book page 322 · b02 · [[#Evidence r11|evidence]] for [[#^a-ca1c94655e5e|a-ca1c94655e5e]]
- r12 · Raw 95–98 · PDF page 344 · book page 322 · b03 · [[#Evidence r12|evidence]] for [[#^a-81f434882ba7|a-81f434882ba7]]
- r13 · Raw 102–112 · PDF page 344 · book page 322 · b04 · [[#Evidence r13|evidence]] for [[#^a-92da13d249dc|a-92da13d249dc]] [[#^a-81f434882ba7|a-81f434882ba7]]
- r14 · Raw 116–122 · PDF page 344 · book page 322 · b05 · [[#Evidence r14|evidence]] for [[#^a-92da13d249dc|a-92da13d249dc]] [[#^a-81f434882ba7|a-81f434882ba7]]
- r15 · Raw 126–129 · PDF page 344 · book page 322 · b06 · [[#Evidence r15|evidence]] for [[#^a-81f434882ba7|a-81f434882ba7]]
- r16 · Raw 133–137 · PDF page 344 · book page 322 · b07 · [[#Evidence r16|evidence]] for [[#^a-81f434882ba7|a-81f434882ba7]]
- r17 · Raw 141–145 · PDF page 344 · book page 322 · b08 · [[#Evidence r17|evidence]] for [[#^a-92da13d249dc|a-92da13d249dc]] [[#^a-81f434882ba7|a-81f434882ba7]]
- r18 · Raw 149–154 · PDF page 344 · book page 322 · b09 · [[#Evidence r18|evidence]] for [[#^a-81f434882ba7|a-81f434882ba7]]
- r19 · Raw 158–161 · PDF page 344 · book page 322 · b10 · [[#Evidence r19|evidence]] for [[#^a-81f434882ba7|a-81f434882ba7]]
- r20 · Raw 165–168 · PDF page 344 · book page 322 · b11 · [[#Evidence r20|evidence]] for [[#^a-81f434882ba7|a-81f434882ba7]]
- r21 · Raw 172–184 · PDF page 344 · book page 322 · b12 · [[#Evidence r21|evidence]] for [[#^a-365330680ce6|a-365330680ce6]] [[#^a-81f434882ba7|a-81f434882ba7]]
- r22 · Raw 188–188 · PDF page 344 · book page 322 · visual evidence · metadata · The rendered graphic parts are ruled typography and equation strokes. The semantic equations are covered by their text blocks.
- r23 · Raw 192–195 · PDF page 345 · book page 323 · b01 · navigation · Running heading or folio retained at its original page.
- r24 · Raw 199–204 · PDF page 345 · book page 323 · b02 · [[#Evidence r24|evidence]] for [[#^a-92da13d249dc|a-92da13d249dc]] [[#^a-365330680ce6|a-365330680ce6]]
- r25 · Raw 208–216 · PDF page 345 · book page 323 · b03 · [[#Evidence r25|evidence]] for [[#^a-92da13d249dc|a-92da13d249dc]] [[#^a-365330680ce6|a-365330680ce6]]
- r26 · Raw 220–222 · PDF page 345 · book page 323 · b04 · [[#Evidence r26|evidence]] for [[#^a-00dbc6921485|a-00dbc6921485]] [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r27 · Raw 226–243 · PDF page 345 · book page 323 · b05 · [[#Evidence r27|evidence]] for [[#^a-00dbc6921485|a-00dbc6921485]] [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r28 · Raw 247–249 · PDF page 345 · book page 323 · b06 · [[#Evidence r28|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r29 · Raw 253–255 · PDF page 345 · book page 323 · b07 · [[#Evidence r29|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r30 · Raw 259–262 · PDF page 345 · book page 323 · b08 · [[#Evidence r30|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r31 · Raw 266–268 · PDF page 345 · book page 323 · b09 · [[#Evidence r31|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r32 · Raw 272–274 · PDF page 345 · book page 323 · b10 · [[#Evidence r32|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r33 · Raw 278–280 · PDF page 345 · book page 323 · b11 · [[#Evidence r33|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r34 · Raw 284–286 · PDF page 345 · book page 323 · b12 · [[#Evidence r34|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r35 · Raw 290–292 · PDF page 345 · book page 323 · b13 · [[#Evidence r35|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r36 · Raw 296–299 · PDF page 345 · book page 323 · b14 · [[#Evidence r36|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r37 · Raw 303–305 · PDF page 345 · book page 323 · b15 · [[#Evidence r37|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r38 · Raw 309–311 · PDF page 345 · book page 323 · b16 · [[#Evidence r38|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r39 · Raw 315–317 · PDF page 345 · book page 323 · b17 · [[#Evidence r39|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r40 · Raw 321–331 · PDF page 345 · book page 323 · b18 · [[#Evidence r40|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r41 · Raw 335–338 · PDF page 345 · book page 323 · b19 · [[#Evidence r41|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r42 · Raw 342–344 · PDF page 345 · book page 323 · b20 · [[#Evidence r42|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r43 · Raw 348–348 · PDF page 345 · book page 323 · visual evidence · [[#Evidence r43|evidence]] for [[#^a-d36329d10a2b|a-d36329d10a2b]]
- r44 · Raw 352–355 · PDF page 346 · book page 324 · b01 · navigation · Running heading or folio retained at its original page.
- r45 · Raw 359–366 · PDF page 346 · book page 324 · b02 · [[#Evidence r45|evidence]] for [[#^a-00dbc6921485|a-00dbc6921485]] [[#^a-365330680ce6|a-365330680ce6]]
- r46 · Raw 370–375 · PDF page 346 · book page 324 · b03 · [[#Evidence r46|evidence]] for [[#^a-365330680ce6|a-365330680ce6]]
- r47 · Raw 379–382 · PDF page 346 · book page 324 · b04 · [[#Evidence r47|evidence]] for [[#^a-20cc02a00fc9|a-20cc02a00fc9]] [[#^a-61733e156043|a-61733e156043]]
- r48 · Raw 386–389 · PDF page 346 · book page 324 · b05 · [[#Evidence r48|evidence]] for [[#^a-61733e156043|a-61733e156043]]
- r49 · Raw 393–396 · PDF page 346 · book page 324 · b06 · [[#Evidence r49|evidence]] for [[#^a-18701ce3b0f2|a-18701ce3b0f2]] [[#^a-1e1a1a2fcaac|a-1e1a1a2fcaac]]
- r50 · Raw 400–410 · PDF page 346 · book page 324 · b07 · [[#Evidence r50|evidence]] for [[#^a-18701ce3b0f2|a-18701ce3b0f2]] [[#^a-365330680ce6|a-365330680ce6]] [[#^a-1e1a1a2fcaac|a-1e1a1a2fcaac]]
- r51 · Raw 414–419 · PDF page 346 · book page 324 · b08 · [[#Evidence r51|evidence]] for [[#^a-1e1a1a2fcaac|a-1e1a1a2fcaac]]
- r52 · Raw 423–428 · PDF page 346 · book page 324 · b09 · [[#Evidence r52|evidence]] for [[#^a-1e1a1a2fcaac|a-1e1a1a2fcaac]]
- r53 · Raw 432–435 · PDF page 346 · book page 324 · b10 · [[#Evidence r53|evidence]] for [[#^a-1e1a1a2fcaac|a-1e1a1a2fcaac]]
- r54 · Raw 439–443 · PDF page 346 · book page 324 · b11 · [[#Evidence r54|evidence]] for [[#^a-1e1a1a2fcaac|a-1e1a1a2fcaac]]
- r55 · Raw 447–454 · PDF page 346 · book page 324 · b12 · [[#Evidence r55|evidence]] for [[#^a-1e1a1a2fcaac|a-1e1a1a2fcaac]]
- r56 · Raw 458–458 · PDF page 346 · book page 324 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r57 · Raw 462–465 · PDF page 347 · book page 325 · b01 · navigation · Running heading or folio retained at its original page.
- r58 · Raw 469–471 · PDF page 347 · book page 325 · b02 · [[#Evidence r58|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r59 · Raw 475–477 · PDF page 347 · book page 325 · b03 · [[#Evidence r59|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r60 · Raw 481–486 · PDF page 347 · book page 325 · b04 · [[#Evidence r60|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r61 · Raw 490–492 · PDF page 347 · book page 325 · b05 · [[#Evidence r61|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r62 · Raw 496–498 · PDF page 347 · book page 325 · b06 · [[#Evidence r62|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r63 · Raw 502–506 · PDF page 347 · book page 325 · b07 · [[#Evidence r63|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r64 · Raw 510–512 · PDF page 347 · book page 325 · b08 · [[#Evidence r64|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r65 · Raw 516–518 · PDF page 347 · book page 325 · b09 · [[#Evidence r65|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r66 · Raw 522–524 · PDF page 347 · book page 325 · b10 · [[#Evidence r66|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r67 · Raw 528–530 · PDF page 347 · book page 325 · b11 · [[#Evidence r67|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r68 · Raw 534–536 · PDF page 347 · book page 325 · b12 · [[#Evidence r68|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r69 · Raw 540–542 · PDF page 347 · book page 325 · b13 · [[#Evidence r69|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r70 · Raw 546–548 · PDF page 347 · book page 325 · b14 · [[#Evidence r70|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r71 · Raw 552–554 · PDF page 347 · book page 325 · b15 · [[#Evidence r71|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r72 · Raw 558–560 · PDF page 347 · book page 325 · b16 · [[#Evidence r72|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r73 · Raw 564–566 · PDF page 347 · book page 325 · b17 · [[#Evidence r73|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r74 · Raw 570–572 · PDF page 347 · book page 325 · b18 · [[#Evidence r74|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r75 · Raw 576–578 · PDF page 347 · book page 325 · b19 · [[#Evidence r75|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r76 · Raw 582–584 · PDF page 347 · book page 325 · b20 · [[#Evidence r76|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r77 · Raw 588–590 · PDF page 347 · book page 325 · b21 · [[#Evidence r77|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r78 · Raw 594–596 · PDF page 347 · book page 325 · b22 · [[#Evidence r78|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r79 · Raw 600–602 · PDF page 347 · book page 325 · b23 · [[#Evidence r79|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r80 · Raw 606–608 · PDF page 347 · book page 325 · b24 · [[#Evidence r80|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r81 · Raw 612–614 · PDF page 347 · book page 325 · b25 · [[#Evidence r81|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r82 · Raw 618–620 · PDF page 347 · book page 325 · b26 · [[#Evidence r82|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r83 · Raw 624–626 · PDF page 347 · book page 325 · b27 · [[#Evidence r83|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r84 · Raw 630–632 · PDF page 347 · book page 325 · b28 · [[#Evidence r84|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r85 · Raw 636–638 · PDF page 347 · book page 325 · b29 · [[#Evidence r85|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r86 · Raw 642–644 · PDF page 347 · book page 325 · b30 · [[#Evidence r86|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r87 · Raw 648–650 · PDF page 347 · book page 325 · b31 · [[#Evidence r87|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r88 · Raw 654–656 · PDF page 347 · book page 325 · b32 · [[#Evidence r88|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r89 · Raw 660–662 · PDF page 347 · book page 325 · b33 · [[#Evidence r89|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r90 · Raw 666–668 · PDF page 347 · book page 325 · b34 · [[#Evidence r90|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r91 · Raw 672–674 · PDF page 347 · book page 325 · b35 · [[#Evidence r91|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r92 · Raw 678–680 · PDF page 347 · book page 325 · b36 · [[#Evidence r92|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r93 · Raw 684–686 · PDF page 347 · book page 325 · b37 · [[#Evidence r93|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r94 · Raw 690–692 · PDF page 347 · book page 325 · b38 · [[#Evidence r94|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r95 · Raw 696–698 · PDF page 347 · book page 325 · b39 · [[#Evidence r95|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r96 · Raw 702–704 · PDF page 347 · book page 325 · b40 · [[#Evidence r96|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r97 · Raw 708–710 · PDF page 347 · book page 325 · b41 · [[#Evidence r97|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r98 · Raw 714–717 · PDF page 347 · book page 325 · b42 · [[#Evidence r98|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r99 · Raw 721–723 · PDF page 347 · book page 325 · b43 · [[#Evidence r99|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r100 · Raw 727–729 · PDF page 347 · book page 325 · b44 · [[#Evidence r100|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r101 · Raw 733–735 · PDF page 347 · book page 325 · b45 · [[#Evidence r101|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r102 · Raw 739–741 · PDF page 347 · book page 325 · b46 · [[#Evidence r102|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r103 · Raw 745–747 · PDF page 347 · book page 325 · b47 · [[#Evidence r103|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r104 · Raw 751–753 · PDF page 347 · book page 325 · b48 · [[#Evidence r104|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r105 · Raw 757–759 · PDF page 347 · book page 325 · b49 · [[#Evidence r105|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r106 · Raw 763–765 · PDF page 347 · book page 325 · b50 · [[#Evidence r106|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r107 · Raw 769–771 · PDF page 347 · book page 325 · b51 · [[#Evidence r107|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r108 · Raw 775–777 · PDF page 347 · book page 325 · b52 · [[#Evidence r108|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r109 · Raw 781–783 · PDF page 347 · book page 325 · b53 · [[#Evidence r109|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r110 · Raw 787–789 · PDF page 347 · book page 325 · b54 · [[#Evidence r110|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r111 · Raw 793–795 · PDF page 347 · book page 325 · b55 · [[#Evidence r111|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-413e74d7b88c|a-413e74d7b88c]]
- r112 · Raw 799–801 · PDF page 347 · book page 325 · b56 · [[#Evidence r112|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r113 · Raw 805–807 · PDF page 347 · book page 325 · b57 · [[#Evidence r113|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r114 · Raw 811–813 · PDF page 347 · book page 325 · b58 · [[#Evidence r114|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r115 · Raw 817–819 · PDF page 347 · book page 325 · b59 · [[#Evidence r115|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r116 · Raw 823–825 · PDF page 347 · book page 325 · b60 · [[#Evidence r116|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r117 · Raw 829–831 · PDF page 347 · book page 325 · b61 · [[#Evidence r117|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r118 · Raw 835–837 · PDF page 347 · book page 325 · b62 · [[#Evidence r118|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r119 · Raw 841–844 · PDF page 347 · book page 325 · b63 · [[#Evidence r119|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r120 · Raw 848–850 · PDF page 347 · book page 325 · b64 · [[#Evidence r120|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r121 · Raw 854–857 · PDF page 347 · book page 325 · b65 · [[#Evidence r121|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-badf940fc24d|a-badf940fc24d]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r122 · Raw 861–863 · PDF page 347 · book page 325 · b66 · [[#Evidence r122|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r123 · Raw 867–869 · PDF page 347 · book page 325 · b67 · [[#Evidence r123|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r124 · Raw 873–875 · PDF page 347 · book page 325 · b68 · [[#Evidence r124|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r125 · Raw 879–881 · PDF page 347 · book page 325 · b69 · [[#Evidence r125|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r126 · Raw 885–887 · PDF page 347 · book page 325 · b70 · [[#Evidence r126|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r127 · Raw 891–893 · PDF page 347 · book page 325 · b71 · [[#Evidence r127|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r128 · Raw 897–899 · PDF page 347 · book page 325 · b72 · [[#Evidence r128|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r129 · Raw 903–905 · PDF page 347 · book page 325 · b73 · [[#Evidence r129|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r130 · Raw 909–912 · PDF page 347 · book page 325 · b74 · [[#Evidence r130|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r131 · Raw 916–918 · PDF page 347 · book page 325 · b75 · [[#Evidence r131|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r132 · Raw 922–924 · PDF page 347 · book page 325 · b76 · [[#Evidence r132|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r133 · Raw 928–930 · PDF page 347 · book page 325 · b77 · [[#Evidence r133|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r134 · Raw 934–937 · PDF page 347 · book page 325 · b78 · [[#Evidence r134|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r135 · Raw 941–943 · PDF page 347 · book page 325 · b79 · [[#Evidence r135|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r136 · Raw 947–949 · PDF page 347 · book page 325 · b80 · [[#Evidence r136|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r137 · Raw 953–955 · PDF page 347 · book page 325 · b81 · [[#Evidence r137|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r138 · Raw 959–961 · PDF page 347 · book page 325 · b82 · [[#Evidence r138|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r139 · Raw 965–967 · PDF page 347 · book page 325 · b83 · [[#Evidence r139|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r140 · Raw 971–973 · PDF page 347 · book page 325 · b84 · [[#Evidence r140|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r141 · Raw 977–979 · PDF page 347 · book page 325 · b85 · [[#Evidence r141|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r142 · Raw 983–985 · PDF page 347 · book page 325 · b86 · [[#Evidence r142|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r143 · Raw 989–991 · PDF page 347 · book page 325 · b87 · [[#Evidence r143|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r144 · Raw 995–997 · PDF page 347 · book page 325 · b88 · [[#Evidence r144|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r145 · Raw 1001–1003 · PDF page 347 · book page 325 · b89 · [[#Evidence r145|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r146 · Raw 1007–1009 · PDF page 347 · book page 325 · b90 · [[#Evidence r146|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r147 · Raw 1013–1015 · PDF page 347 · book page 325 · b91 · [[#Evidence r147|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r148 · Raw 1019–1021 · PDF page 347 · book page 325 · b92 · [[#Evidence r148|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r149 · Raw 1025–1028 · PDF page 347 · book page 325 · b93 · [[#Evidence r149|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r150 · Raw 1032–1034 · PDF page 347 · book page 325 · b94 · [[#Evidence r150|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r151 · Raw 1038–1040 · PDF page 347 · book page 325 · b95 · [[#Evidence r151|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r152 · Raw 1044–1046 · PDF page 347 · book page 325 · b96 · [[#Evidence r152|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r153 · Raw 1050–1053 · PDF page 347 · book page 325 · b97 · [[#Evidence r153|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r154 · Raw 1057–1059 · PDF page 347 · book page 325 · b98 · [[#Evidence r154|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r155 · Raw 1063–1065 · PDF page 347 · book page 325 · b99 · [[#Evidence r155|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r156 · Raw 1069–1071 · PDF page 347 · book page 325 · b100 · [[#Evidence r156|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r157 · Raw 1075–1077 · PDF page 347 · book page 325 · b101 · [[#Evidence r157|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r158 · Raw 1081–1083 · PDF page 347 · book page 325 · b102 · [[#Evidence r158|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r159 · Raw 1087–1089 · PDF page 347 · book page 325 · b103 · [[#Evidence r159|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r160 · Raw 1093–1095 · PDF page 347 · book page 325 · b104 · [[#Evidence r160|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r161 · Raw 1099–1101 · PDF page 347 · book page 325 · b105 · [[#Evidence r161|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r162 · Raw 1105–1108 · PDF page 347 · book page 325 · b106 · [[#Evidence r162|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r163 · Raw 1112–1114 · PDF page 347 · book page 325 · b107 · [[#Evidence r163|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r164 · Raw 1118–1120 · PDF page 347 · book page 325 · b108 · [[#Evidence r164|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r165 · Raw 1124–1126 · PDF page 347 · book page 325 · b109 · [[#Evidence r165|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r166 · Raw 1130–1132 · PDF page 347 · book page 325 · b110 · [[#Evidence r166|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]] [[#^a-6b93204a526b|a-6b93204a526b]]
- r167 · Raw 1136–1136 · PDF page 347 · book page 325 · visual evidence · [[#Evidence r167|evidence]] for [[#^a-14f3b04079a9|a-14f3b04079a9]]
- r168 · Raw 1140–1143 · PDF page 348 · book page 326 · b01 · navigation · Running heading or folio retained at its original page.
- r169 · Raw 1147–1151 · PDF page 348 · book page 326 · b02 · [[#Evidence r169|evidence]] for [[#^a-18701ce3b0f2|a-18701ce3b0f2]] [[#^a-fc8564b58480|a-fc8564b58480]]
- r170 · Raw 1155–1161 · PDF page 348 · book page 326 · b03 · [[#Evidence r170|evidence]] for [[#^a-18701ce3b0f2|a-18701ce3b0f2]] [[#^a-fc8564b58480|a-fc8564b58480]]
- r171 · Raw 1165–1167 · PDF page 348 · book page 326 · b04 · [[#Evidence r171|evidence]] for [[#^a-fc8564b58480|a-fc8564b58480]]
- r172 · Raw 1171–1173 · PDF page 348 · book page 326 · b05 · [[#Evidence r172|evidence]] for [[#^a-fc8564b58480|a-fc8564b58480]]
- r173 · Raw 1177–1180 · PDF page 348 · book page 326 · b06 · [[#Evidence r173|evidence]] for [[#^a-fc8564b58480|a-fc8564b58480]]
- r174 · Raw 1184–1186 · PDF page 348 · book page 326 · b07 · [[#Evidence r174|evidence]] for [[#^a-fc8564b58480|a-fc8564b58480]]
- r175 · Raw 1190–1192 · PDF page 348 · book page 326 · b08 · [[#Evidence r175|evidence]] for [[#^a-fc8564b58480|a-fc8564b58480]]
- r176 · Raw 1196–1198 · PDF page 348 · book page 326 · b09 · [[#Evidence r176|evidence]] for [[#^a-fc8564b58480|a-fc8564b58480]]
- r177 · Raw 1202–1204 · PDF page 348 · book page 326 · b10 · [[#Evidence r177|evidence]] for [[#^a-fc8564b58480|a-fc8564b58480]]
- r178 · Raw 1208–1216 · PDF page 348 · book page 326 · b11 · [[#Evidence r178|evidence]] for [[#^a-18701ce3b0f2|a-18701ce3b0f2]] [[#^a-fc8564b58480|a-fc8564b58480]]
- r179 · Raw 1220–1223 · PDF page 348 · book page 326 · b12 · navigation · Chapter, subsection or historical-notes heading.
- r180 · Raw 1227–1229 · PDF page 348 · book page 326 · b13 · [[#Evidence r180|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r181 · Raw 1233–1244 · PDF page 348 · book page 326 · b14 · [[#Evidence r181|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r182 · Raw 1248–1250 · PDF page 348 · book page 326 · b15 · [[#Evidence r182|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r183 · Raw 1254–1256 · PDF page 348 · book page 326 · b16 · [[#Evidence r183|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r184 · Raw 1260–1262 · PDF page 348 · book page 326 · b17 · [[#Evidence r184|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r185 · Raw 1266–1268 · PDF page 348 · book page 326 · b18 · [[#Evidence r185|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r186 · Raw 1272–1274 · PDF page 348 · book page 326 · b19 · [[#Evidence r186|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r187 · Raw 1278–1280 · PDF page 348 · book page 326 · b20 · [[#Evidence r187|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r188 · Raw 1284–1286 · PDF page 348 · book page 326 · b21 · [[#Evidence r188|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r189 · Raw 1290–1293 · PDF page 348 · book page 326 · b22 · [[#Evidence r189|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r190 · Raw 1297–1299 · PDF page 348 · book page 326 · b23 · [[#Evidence r190|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r191 · Raw 1303–1305 · PDF page 348 · book page 326 · b24 · [[#Evidence r191|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r192 · Raw 1309–1311 · PDF page 348 · book page 326 · b25 · [[#Evidence r192|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r193 · Raw 1315–1317 · PDF page 348 · book page 326 · b26 · [[#Evidence r193|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r194 · Raw 1321–1323 · PDF page 348 · book page 326 · b27 · [[#Evidence r194|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r195 · Raw 1327–1329 · PDF page 348 · book page 326 · b28 · [[#Evidence r195|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r196 · Raw 1333–1335 · PDF page 348 · book page 326 · b29 · [[#Evidence r196|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r197 · Raw 1339–1342 · PDF page 348 · book page 326 · b30 · [[#Evidence r197|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r198 · Raw 1346–1348 · PDF page 348 · book page 326 · b31 · [[#Evidence r198|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r199 · Raw 1352–1354 · PDF page 348 · book page 326 · b32 · [[#Evidence r199|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r200 · Raw 1358–1361 · PDF page 348 · book page 326 · b33 · [[#Evidence r200|evidence]] for [[#^a-7ebf6124975b|a-7ebf6124975b]] [[#^a-a93ac55089b5|a-a93ac55089b5]]
- r201 · Raw 1365–1365 · PDF page 348 · book page 326 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r202 · Raw 1369–1372 · PDF page 349 · book page 327 · b01 · navigation · Running heading or folio retained at its original page.
- r203 · Raw 1376–1379 · PDF page 349 · book page 327 · b02 · [[#Evidence r203|evidence]] for [[#^a-9fafbaedf2a8|a-9fafbaedf2a8]]
- r204 · Raw 1383–1385 · PDF page 349 · book page 327 · b03 · metadata · Continuation of the preceding line identifying the sampled action at time t. Covered by the single-action REINFORCE claim.
- r205 · Raw 1389–1397 · PDF page 349 · book page 327 · b04 · [[#Evidence r205|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r206 · Raw 1401–1403 · PDF page 349 · book page 327 · b05 · [[#Evidence r206|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r207 · Raw 1407–1409 · PDF page 349 · book page 327 · b06 · [[#Evidence r207|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r208 · Raw 1413–1415 · PDF page 349 · book page 327 · b07 · [[#Evidence r208|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r209 · Raw 1419–1421 · PDF page 349 · book page 327 · b08 · [[#Evidence r209|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r210 · Raw 1425–1427 · PDF page 349 · book page 327 · b09 · [[#Evidence r210|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r211 · Raw 1431–1433 · PDF page 349 · book page 327 · b10 · [[#Evidence r211|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r212 · Raw 1437–1439 · PDF page 349 · book page 327 · b11 · [[#Evidence r212|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r213 · Raw 1443–1445 · PDF page 349 · book page 327 · b12 · [[#Evidence r213|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r214 · Raw 1449–1451 · PDF page 349 · book page 327 · b13 · [[#Evidence r214|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r215 · Raw 1455–1458 · PDF page 349 · book page 327 · b14 · [[#Evidence r215|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r216 · Raw 1462–1464 · PDF page 349 · book page 327 · b15 · [[#Evidence r216|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r217 · Raw 1468–1470 · PDF page 349 · book page 327 · b16 · [[#Evidence r217|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r218 · Raw 1474–1476 · PDF page 349 · book page 327 · b17 · [[#Evidence r218|evidence]] for [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r219 · Raw 1480–1482 · PDF page 349 · book page 327 · b18 · [[#Evidence r219|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r220 · Raw 1486–1488 · PDF page 349 · book page 327 · b19 · [[#Evidence r220|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r221 · Raw 1492–1496 · PDF page 349 · book page 327 · b20 · [[#Evidence r221|evidence]] for [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r222 · Raw 1500–1502 · PDF page 349 · book page 327 · b21 · [[#Evidence r222|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r223 · Raw 1506–1511 · PDF page 349 · book page 327 · b22 · [[#Evidence r223|evidence]] for [[#^a-9fafbaedf2a8|a-9fafbaedf2a8]] [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r224 · Raw 1515–1517 · PDF page 349 · book page 327 · b23 · [[#Evidence r224|evidence]] for [[#^a-06ebff7dca37|a-06ebff7dca37]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r225 · Raw 1521–1523 · PDF page 349 · book page 327 · b24 · [[#Evidence r225|evidence]] for [[#^a-06ebff7dca37|a-06ebff7dca37]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r226 · Raw 1527–1530 · PDF page 349 · book page 327 · b25 · [[#Evidence r226|evidence]] for [[#^a-06ebff7dca37|a-06ebff7dca37]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r227 · Raw 1534–1545 · PDF page 349 · book page 327 · b26 · [[#Evidence r227|evidence]] for [[#^a-9fafbaedf2a8|a-9fafbaedf2a8]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r228 · Raw 1549–1555 · PDF page 349 · book page 327 · b27 · [[#Evidence r228|evidence]] for [[#^a-9fafbaedf2a8|a-9fafbaedf2a8]] [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r229 · Raw 1559–1563 · PDF page 349 · book page 327 · b28 · [[#Evidence r229|evidence]] for [[#^a-06ebff7dca37|a-06ebff7dca37]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r230 · Raw 1567–1569 · PDF page 349 · book page 327 · b29 · [[#Evidence r230|evidence]] for [[#^a-06ebff7dca37|a-06ebff7dca37]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r231 · Raw 1573–1575 · PDF page 349 · book page 327 · b30 · [[#Evidence r231|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r232 · Raw 1579–1581 · PDF page 349 · book page 327 · b31 · [[#Evidence r232|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r233 · Raw 1585–1585 · PDF page 349 · book page 327 · visual evidence · metadata · The rendered graphic parts are ruled typography and equation strokes. The semantic equations are covered by their text blocks.
- r234 · Raw 1589–1592 · PDF page 350 · book page 328 · b01 · navigation · Running heading or folio retained at its original page.
- r235 · Raw 1596–1601 · PDF page 350 · book page 328 · b02 · [[#Evidence r235|evidence]] for [[#^a-9fafbaedf2a8|a-9fafbaedf2a8]] [[#^a-06ebff7dca37|a-06ebff7dca37]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r236 · Raw 1605–1607 · PDF page 350 · book page 328 · b03 · [[#Evidence r236|evidence]] for [[#^a-9fafbaedf2a8|a-9fafbaedf2a8]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r237 · Raw 1611–1615 · PDF page 350 · book page 328 · b04 · [[#Evidence r237|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r238 · Raw 1619–1621 · PDF page 350 · book page 328 · b05 · [[#Evidence r238|evidence]] for [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r239 · Raw 1625–1628 · PDF page 350 · book page 328 · b06 · [[#Evidence r239|evidence]] for [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r240 · Raw 1632–1636 · PDF page 350 · book page 328 · b07 · [[#Evidence r240|evidence]] for [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r241 · Raw 1640–1642 · PDF page 350 · book page 328 · b08 · [[#Evidence r241|evidence]] for [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r242 · Raw 1646–1653 · PDF page 350 · book page 328 · b09 · [[#Evidence r242|evidence]] for [[#^a-82fbee366f3d|a-82fbee366f3d]] [[#^a-e2cbb3ac4680|a-e2cbb3ac4680]]
- r243 · Raw 1657–1663 · PDF page 350 · book page 328 · b10 · [[#Evidence r243|evidence]] for [[#^a-20cc02a00fc9|a-20cc02a00fc9]] [[#^a-d9ffb399ffc5|a-d9ffb399ffc5]]
- r244 · Raw 1667–1670 · PDF page 350 · book page 328 · b11 · [[#Evidence r244|evidence]] for [[#^a-00dbc6921485|a-00dbc6921485]] [[#^a-174ab2cb74a8|a-174ab2cb74a8]] [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r245 · Raw 1674–1676 · PDF page 350 · book page 328 · b12 · [[#Evidence r245|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r246 · Raw 1680–1682 · PDF page 350 · book page 328 · b13 · [[#Evidence r246|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r247 · Raw 1686–1688 · PDF page 350 · book page 328 · b14 · [[#Evidence r247|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r248 · Raw 1692–1694 · PDF page 350 · book page 328 · b15 · [[#Evidence r248|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r249 · Raw 1698–1700 · PDF page 350 · book page 328 · b16 · [[#Evidence r249|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r250 · Raw 1704–1706 · PDF page 350 · book page 328 · b17 · [[#Evidence r250|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r251 · Raw 1710–1712 · PDF page 350 · book page 328 · b18 · [[#Evidence r251|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r252 · Raw 1716–1718 · PDF page 350 · book page 328 · b19 · [[#Evidence r252|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r253 · Raw 1722–1724 · PDF page 350 · book page 328 · b20 · [[#Evidence r253|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r254 · Raw 1728–1731 · PDF page 350 · book page 328 · b21 · [[#Evidence r254|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r255 · Raw 1735–1737 · PDF page 350 · book page 328 · b22 · [[#Evidence r255|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r256 · Raw 1741–1743 · PDF page 350 · book page 328 · b23 · [[#Evidence r256|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r257 · Raw 1747–1749 · PDF page 350 · book page 328 · b24 · [[#Evidence r257|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r258 · Raw 1753–1760 · PDF page 350 · book page 328 · b25 · [[#Evidence r258|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r259 · Raw 1764–1766 · PDF page 350 · book page 328 · b26 · [[#Evidence r259|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r260 · Raw 1770–1773 · PDF page 350 · book page 328 · b27 · [[#Evidence r260|evidence]] for [[#^a-00dbc6921485|a-00dbc6921485]] [[#^a-174ab2cb74a8|a-174ab2cb74a8]] [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r261 · Raw 1777–1777 · PDF page 350 · book page 328 · visual evidence · [[#Evidence r261|evidence]] for [[#^a-9aa47f26c41b|a-9aa47f26c41b]]
- r262 · Raw 1781–1784 · PDF page 351 · book page 329 · b01 · navigation · Running heading or folio retained at its original page.
- r263 · Raw 1788–1795 · PDF page 351 · book page 329 · b02 · [[#Evidence r263|evidence]] for [[#^a-8a9f24b328fe|a-8a9f24b328fe]]
- r264 · Raw 1799–1801 · PDF page 351 · book page 329 · b03 · [[#Evidence r264|evidence]] for [[#^a-c282d10f2e26|a-c282d10f2e26]]
- r265 · Raw 1805–1808 · PDF page 351 · book page 329 · b04 · [[#Evidence r265|evidence]] for [[#^a-c282d10f2e26|a-c282d10f2e26]]
- r266 · Raw 1812–1814 · PDF page 351 · book page 329 · b05 · [[#Evidence r266|evidence]] for [[#^a-c282d10f2e26|a-c282d10f2e26]]
- r267 · Raw 1818–1821 · PDF page 351 · book page 329 · b06 · [[#Evidence r267|evidence]] for [[#^a-c282d10f2e26|a-c282d10f2e26]]
- r268 · Raw 1825–1827 · PDF page 351 · book page 329 · b07 · [[#Evidence r268|evidence]] for [[#^a-c282d10f2e26|a-c282d10f2e26]]
- r269 · Raw 1831–1833 · PDF page 351 · book page 329 · b08 · [[#Evidence r269|evidence]] for [[#^a-c282d10f2e26|a-c282d10f2e26]]
- r270 · Raw 1837–1840 · PDF page 351 · book page 329 · b09 · [[#Evidence r270|evidence]] for [[#^a-c282d10f2e26|a-c282d10f2e26]]
- r271 · Raw 1844–1847 · PDF page 351 · book page 329 · b10 · [[#Evidence r271|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-06b7744fca05|a-06b7744fca05]]
- r272 · Raw 1851–1854 · PDF page 351 · book page 329 · b11 · [[#Evidence r272|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r273 · Raw 1858–1860 · PDF page 351 · book page 329 · b12 · [[#Evidence r273|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r274 · Raw 1864–1866 · PDF page 351 · book page 329 · b13 · [[#Evidence r274|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r275 · Raw 1870–1872 · PDF page 351 · book page 329 · b14 · [[#Evidence r275|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r276 · Raw 1876–1879 · PDF page 351 · book page 329 · b15 · [[#Evidence r276|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r277 · Raw 1883–1885 · PDF page 351 · book page 329 · b16 · [[#Evidence r277|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r278 · Raw 1889–1891 · PDF page 351 · book page 329 · b17 · [[#Evidence r278|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r279 · Raw 1895–1897 · PDF page 351 · book page 329 · b18 · [[#Evidence r279|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r280 · Raw 1901–1903 · PDF page 351 · book page 329 · b19 · [[#Evidence r280|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r281 · Raw 1907–1909 · PDF page 351 · book page 329 · b20 · [[#Evidence r281|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r282 · Raw 1913–1915 · PDF page 351 · book page 329 · b21 · [[#Evidence r282|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r283 · Raw 1919–1922 · PDF page 351 · book page 329 · b22 · [[#Evidence r283|evidence]] for [[#^a-65f149be745e|a-65f149be745e]] [[#^a-06b7744fca05|a-06b7744fca05]]
- r284 · Raw 1926–1928 · PDF page 351 · book page 329 · b23 · [[#Evidence r284|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r285 · Raw 1932–1934 · PDF page 351 · book page 329 · b24 · [[#Evidence r285|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r286 · Raw 1938–1940 · PDF page 351 · book page 329 · b25 · [[#Evidence r286|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r287 · Raw 1944–1946 · PDF page 351 · book page 329 · b26 · [[#Evidence r287|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r288 · Raw 1950–1952 · PDF page 351 · book page 329 · b27 · [[#Evidence r288|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r289 · Raw 1956–1958 · PDF page 351 · book page 329 · b28 · [[#Evidence r289|evidence]] for [[#^a-06b7744fca05|a-06b7744fca05]]
- r290 · Raw 1962–1966 · PDF page 351 · book page 329 · b29 · [[#Evidence r290|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-972ee22c5ff4|a-972ee22c5ff4]] [[#^a-65f149be745e|a-65f149be745e]] [[#^a-cff19314bf89|a-cff19314bf89]]
- r291 · Raw 1970–1972 · PDF page 351 · book page 329 · b30 · [[#Evidence r291|evidence]] for [[#^a-cff19314bf89|a-cff19314bf89]]
- r292 · Raw 1976–1978 · PDF page 351 · book page 329 · b31 · [[#Evidence r292|evidence]] for [[#^a-cff19314bf89|a-cff19314bf89]]
- r293 · Raw 1982–1985 · PDF page 351 · book page 329 · b32 · [[#Evidence r293|evidence]] for [[#^a-cff19314bf89|a-cff19314bf89]]
- r294 · Raw 1989–1991 · PDF page 351 · book page 329 · b33 · [[#Evidence r294|evidence]] for [[#^a-cff19314bf89|a-cff19314bf89]]
- r295 · Raw 1995–1997 · PDF page 351 · book page 329 · b34 · [[#Evidence r295|evidence]] for [[#^a-cff19314bf89|a-cff19314bf89]]
- r296 · Raw 2001–2011 · PDF page 351 · book page 329 · b35 · [[#Evidence r296|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-972ee22c5ff4|a-972ee22c5ff4]] [[#^a-65f149be745e|a-65f149be745e]] [[#^a-cff19314bf89|a-cff19314bf89]]
- r297 · Raw 2015–2018 · PDF page 351 · book page 329 · b36 · [[#Evidence r297|evidence]] for [[#^a-65f149be745e|a-65f149be745e]] [[#^a-cff19314bf89|a-cff19314bf89]]
- r298 · Raw 2022–2022 · PDF page 351 · book page 329 · visual evidence · metadata · The rendered graphic parts are ruled typography and equation strokes. The semantic equations are covered by their text blocks.
- r299 · Raw 2026–2029 · PDF page 352 · book page 330 · b01 · navigation · Running heading or folio retained at its original page.
- r300 · Raw 2033–2038 · PDF page 352 · book page 330 · b02 · [[#Evidence r300|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-972ee22c5ff4|a-972ee22c5ff4]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r301 · Raw 2042–2044 · PDF page 352 · book page 330 · b03 · [[#Evidence r301|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r302 · Raw 2048–2053 · PDF page 352 · book page 330 · b04 · [[#Evidence r302|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r303 · Raw 2057–2059 · PDF page 352 · book page 330 · b05 · [[#Evidence r303|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r304 · Raw 2063–2066 · PDF page 352 · book page 330 · b06 · [[#Evidence r304|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r305 · Raw 2070–2072 · PDF page 352 · book page 330 · b07 · [[#Evidence r305|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r306 · Raw 2076–2082 · PDF page 352 · book page 330 · b08 · [[#Evidence r306|evidence]] for [[#^a-abd9f39d0631|a-abd9f39d0631]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r307 · Raw 2086–2090 · PDF page 352 · book page 330 · b09 · [[#Evidence r307|evidence]] for [[#^a-972ee22c5ff4|a-972ee22c5ff4]] [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r308 · Raw 2094–2096 · PDF page 352 · book page 330 · b10 · [[#Evidence r308|evidence]] for [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r309 · Raw 2100–2102 · PDF page 352 · book page 330 · b11 · [[#Evidence r309|evidence]] for [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r310 · Raw 2106–2108 · PDF page 352 · book page 330 · b12 · [[#Evidence r310|evidence]] for [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r311 · Raw 2112–2114 · PDF page 352 · book page 330 · b13 · [[#Evidence r311|evidence]] for [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r312 · Raw 2118–2122 · PDF page 352 · book page 330 · b14 · [[#Evidence r312|evidence]] for [[#^a-f9cf8ebd8e51|a-f9cf8ebd8e51]]
- r313 · Raw 2126–2128 · PDF page 352 · book page 330 · b15 · [[#Evidence r313|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r314 · Raw 2132–2134 · PDF page 352 · book page 330 · b16 · [[#Evidence r314|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r315 · Raw 2138–2141 · PDF page 352 · book page 330 · b17 · [[#Evidence r315|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r316 · Raw 2145–2147 · PDF page 352 · book page 330 · b18 · [[#Evidence r316|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r317 · Raw 2151–2153 · PDF page 352 · book page 330 · b19 · [[#Evidence r317|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r318 · Raw 2157–2159 · PDF page 352 · book page 330 · b20 · [[#Evidence r318|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r319 · Raw 2163–2165 · PDF page 352 · book page 330 · b21 · [[#Evidence r319|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r320 · Raw 2169–2171 · PDF page 352 · book page 330 · b22 · [[#Evidence r320|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r321 · Raw 2175–2177 · PDF page 352 · book page 330 · b23 · [[#Evidence r321|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r322 · Raw 2181–2183 · PDF page 352 · book page 330 · b24 · [[#Evidence r322|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r323 · Raw 2187–2190 · PDF page 352 · book page 330 · b25 · [[#Evidence r323|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r324 · Raw 2194–2196 · PDF page 352 · book page 330 · b26 · [[#Evidence r324|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r325 · Raw 2200–2202 · PDF page 352 · book page 330 · b27 · [[#Evidence r325|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r326 · Raw 2206–2208 · PDF page 352 · book page 330 · b28 · [[#Evidence r326|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r327 · Raw 2212–2219 · PDF page 352 · book page 330 · b29 · [[#Evidence r327|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r328 · Raw 2223–2225 · PDF page 352 · book page 330 · b30 · [[#Evidence r328|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r329 · Raw 2229–2233 · PDF page 352 · book page 330 · b31 · [[#Evidence r329|evidence]] for [[#^a-a69f32a24f80|a-a69f32a24f80]] [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r330 · Raw 2237–2237 · PDF page 352 · book page 330 · visual evidence · [[#Evidence r330|evidence]] for [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r331 · Raw 2241–2244 · PDF page 353 · book page 331 · b01 · navigation · Running heading or folio retained at its original page.
- r332 · Raw 2248–2252 · PDF page 353 · book page 331 · b02 · [[#Evidence r332|evidence]] for [[#^a-a69f32a24f80|a-a69f32a24f80]] [[#^a-675f29e4b78b|a-675f29e4b78b]]
- r333 · Raw 2256–2259 · PDF page 353 · book page 331 · b03 · [[#Evidence r333|evidence]] for [[#^a-9275ebdfd62c|a-9275ebdfd62c]]
- r334 · Raw 2263–2279 · PDF page 353 · book page 331 · b04 · [[#Evidence r334|evidence]] for [[#^a-9275ebdfd62c|a-9275ebdfd62c]] [[#^a-15109503b0df|a-15109503b0df]] [[#^a-49a9448c6418|a-49a9448c6418]] [[#^a-e751ec031c9d|a-e751ec031c9d]] [[#^a-6c6e1853a317|a-6c6e1853a317]]
- r335 · Raw 2283–2290 · PDF page 353 · book page 331 · b05 · [[#Evidence r335|evidence]] for [[#^a-9275ebdfd62c|a-9275ebdfd62c]] [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r336 · Raw 2294–2296 · PDF page 353 · book page 331 · b06 · [[#Evidence r336|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r337 · Raw 2300–2302 · PDF page 353 · book page 331 · b07 · [[#Evidence r337|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r338 · Raw 2306–2308 · PDF page 353 · book page 331 · b08 · [[#Evidence r338|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r339 · Raw 2312–2315 · PDF page 353 · book page 331 · b09 · [[#Evidence r339|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r340 · Raw 2319–2321 · PDF page 353 · book page 331 · b10 · [[#Evidence r340|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r341 · Raw 2325–2327 · PDF page 353 · book page 331 · b11 · [[#Evidence r341|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r342 · Raw 2331–2333 · PDF page 353 · book page 331 · b12 · [[#Evidence r342|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r343 · Raw 2337–2339 · PDF page 353 · book page 331 · b13 · [[#Evidence r343|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r344 · Raw 2343–2346 · PDF page 353 · book page 331 · b14 · [[#Evidence r344|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r345 · Raw 2350–2352 · PDF page 353 · book page 331 · b15 · [[#Evidence r345|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r346 · Raw 2356–2358 · PDF page 353 · book page 331 · b16 · [[#Evidence r346|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r347 · Raw 2362–2364 · PDF page 353 · book page 331 · b17 · [[#Evidence r347|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r348 · Raw 2368–2370 · PDF page 353 · book page 331 · b18 · [[#Evidence r348|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r349 · Raw 2374–2377 · PDF page 353 · book page 331 · b19 · [[#Evidence r349|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]] [[#^a-6c6e1853a317|a-6c6e1853a317]]
- r350 · Raw 2381–2386 · PDF page 353 · book page 331 · b20 · [[#Evidence r350|evidence]] for [[#^a-e751ec031c9d|a-e751ec031c9d]]
- r351 · Raw 2390–2390 · PDF page 353 · book page 331 · visual evidence · [[#Evidence r351|evidence]] for [[#^a-6c6e1853a317|a-6c6e1853a317]]
- r352 · Raw 2394–2397 · PDF page 354 · book page 332 · b01 · navigation · Running heading or folio retained at its original page.
- r353 · Raw 2401–2403 · PDF page 354 · book page 332 · b02 · [[#Evidence r353|evidence]] for [[#^a-612cd3672127|a-612cd3672127]] [[#^a-22b76c1b4da7|a-22b76c1b4da7]]
- r354 · Raw 2407–2413 · PDF page 354 · book page 332 · b03 · [[#Evidence r354|evidence]] for [[#^a-15109503b0df|a-15109503b0df]] [[#^a-49a9448c6418|a-49a9448c6418]] [[#^a-612cd3672127|a-612cd3672127]] [[#^a-22b76c1b4da7|a-22b76c1b4da7]]
- r355 · Raw 2417–2421 · PDF page 354 · book page 332 · b04 · [[#Evidence r355|evidence]] for [[#^a-612cd3672127|a-612cd3672127]] [[#^a-07ff3e61e0d8|a-07ff3e61e0d8]] [[#^a-d9eab8b972cc|a-d9eab8b972cc]] [[#^a-22b76c1b4da7|a-22b76c1b4da7]]
- r356 · Raw 2425–2434 · PDF page 354 · book page 332 · b05 · [[#Evidence r356|evidence]] for [[#^a-15109503b0df|a-15109503b0df]] [[#^a-49a9448c6418|a-49a9448c6418]] [[#^a-612cd3672127|a-612cd3672127]] [[#^a-07ff3e61e0d8|a-07ff3e61e0d8]] [[#^a-d5d2357d6ab8|a-d5d2357d6ab8]] [[#^a-ee2e6c00abf6|a-ee2e6c00abf6]] [[#^a-55bc4434cd0f|a-55bc4434cd0f]] [[#^a-440fb88bede4|a-440fb88bede4]] [[#^a-d427ed3b3e62|a-d427ed3b3e62]] [[#^a-09082276fde9|a-09082276fde9]] [[#^a-d9eab8b972cc|a-d9eab8b972cc]] [[#^a-33cc2deab2d8|a-33cc2deab2d8]] [[#^a-22b76c1b4da7|a-22b76c1b4da7]]
- r357 · Raw 2438–2442 · PDF page 354 · book page 332 · b06 · [[#Evidence r357|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]]
- r358 · Raw 2446–2450 · PDF page 354 · book page 332 · b07 · [[#Evidence r358|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]] [[#^a-58c6dc234800|a-58c6dc234800]]
- r359 · Raw 2454–2456 · PDF page 354 · book page 332 · b08 · [[#Evidence r359|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]] [[#^a-58c6dc234800|a-58c6dc234800]]
- r360 · Raw 2460–2466 · PDF page 354 · book page 332 · b09 · [[#Evidence r360|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]] [[#^a-58c6dc234800|a-58c6dc234800]]
- r361 · Raw 2470–2476 · PDF page 354 · book page 332 · b10 · [[#Evidence r361|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]] [[#^a-58c6dc234800|a-58c6dc234800]]
- r362 · Raw 2480–2488 · PDF page 354 · book page 332 · b11 · [[#Evidence r362|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]] [[#^a-58c6dc234800|a-58c6dc234800]]
- r363 · Raw 2492–2494 · PDF page 354 · book page 332 · b12 · [[#Evidence r363|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]] [[#^a-58c6dc234800|a-58c6dc234800]]
- r364 · Raw 2498–2501 · PDF page 354 · book page 332 · b13 · [[#Evidence r364|evidence]] for [[#^a-2caecc601a77|a-2caecc601a77]] [[#^a-58c6dc234800|a-58c6dc234800]]
- r365 · Raw 2505–2505 · PDF page 354 · book page 332 · visual evidence · [[#Evidence r365|evidence]] for [[#^a-612cd3672127|a-612cd3672127]]
- r366 · Raw 2509–2512 · PDF page 355 · book page 333 · b01 · navigation · Running heading or folio retained at its original page.
- r367 · Raw 2516–2519 · PDF page 355 · book page 333 · b02 · [[#Evidence r367|evidence]] for [[#^a-21f5a562b096|a-21f5a562b096]]
- r368 · Raw 2523–2526 · PDF page 355 · book page 333 · b03 · [[#Evidence r368|evidence]] for [[#^a-21f5a562b096|a-21f5a562b096]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r369 · Raw 2530–2532 · PDF page 355 · book page 333 · b04 · [[#Evidence r369|evidence]] for [[#^a-21f5a562b096|a-21f5a562b096]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r370 · Raw 2536–2539 · PDF page 355 · book page 333 · b05 · [[#Evidence r370|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r371 · Raw 2543–2546 · PDF page 355 · book page 333 · b06 · [[#Evidence r371|evidence]] for [[#^a-21f5a562b096|a-21f5a562b096]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r372 · Raw 2550–2552 · PDF page 355 · book page 333 · b07 · [[#Evidence r372|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r373 · Raw 2556–2558 · PDF page 355 · book page 333 · b08 · [[#Evidence r373|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r374 · Raw 2562–2565 · PDF page 355 · book page 333 · b09 · [[#Evidence r374|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r375 · Raw 2569–2571 · PDF page 355 · book page 333 · b10 · [[#Evidence r375|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r376 · Raw 2575–2577 · PDF page 355 · book page 333 · b11 · [[#Evidence r376|evidence]] for [[#^a-21f5a562b096|a-21f5a562b096]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r377 · Raw 2581–2583 · PDF page 355 · book page 333 · b12 · [[#Evidence r377|evidence]] for [[#^a-87f99b3dffa6|a-87f99b3dffa6]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r378 · Raw 2587–2589 · PDF page 355 · book page 333 · b13 · [[#Evidence r378|evidence]] for [[#^a-87f99b3dffa6|a-87f99b3dffa6]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r379 · Raw 2593–2595 · PDF page 355 · book page 333 · b14 · [[#Evidence r379|evidence]] for [[#^a-87f99b3dffa6|a-87f99b3dffa6]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r380 · Raw 2599–2601 · PDF page 355 · book page 333 · b15 · [[#Evidence r380|evidence]] for [[#^a-21f5a562b096|a-21f5a562b096]] [[#^a-87f99b3dffa6|a-87f99b3dffa6]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r381 · Raw 2605–2607 · PDF page 355 · book page 333 · b16 · [[#Evidence r381|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r382 · Raw 2611–2613 · PDF page 355 · book page 333 · b17 · [[#Evidence r382|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r383 · Raw 2617–2619 · PDF page 355 · book page 333 · b18 · [[#Evidence r383|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r384 · Raw 2623–2625 · PDF page 355 · book page 333 · b19 · [[#Evidence r384|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r385 · Raw 2629–2631 · PDF page 355 · book page 333 · b20 · [[#Evidence r385|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r386 · Raw 2635–2637 · PDF page 355 · book page 333 · b21 · [[#Evidence r386|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]]
- r387 · Raw 2641–2646 · PDF page 355 · book page 333 · b22 · [[#Evidence r387|evidence]] for [[#^a-21f5a562b096|a-21f5a562b096]] [[#^a-87f99b3dffa6|a-87f99b3dffa6]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r388 · Raw 2650–2652 · PDF page 355 · book page 333 · b23 · [[#Evidence r388|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r389 · Raw 2656–2659 · PDF page 355 · book page 333 · b24 · [[#Evidence r389|evidence]] for [[#^a-87f99b3dffa6|a-87f99b3dffa6]] [[#^a-323ef9fa49a1|a-323ef9fa49a1]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r390 · Raw 2663–2665 · PDF page 355 · book page 333 · b25 · [[#Evidence r390|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r391 · Raw 2669–2671 · PDF page 355 · book page 333 · b26 · [[#Evidence r391|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r392 · Raw 2675–2677 · PDF page 355 · book page 333 · b27 · [[#Evidence r392|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r393 · Raw 2681–2683 · PDF page 355 · book page 333 · b28 · [[#Evidence r393|evidence]] for [[#^a-323ef9fa49a1|a-323ef9fa49a1]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r394 · Raw 2687–2690 · PDF page 355 · book page 333 · b29 · [[#Evidence r394|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r395 · Raw 2694–2696 · PDF page 355 · book page 333 · b30 · [[#Evidence r395|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r396 · Raw 2700–2708 · PDF page 355 · book page 333 · b31 · [[#Evidence r396|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r397 · Raw 2712–2716 · PDF page 355 · book page 333 · b32 · [[#Evidence r397|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r398 · Raw 2720–2724 · PDF page 355 · book page 333 · b33 · [[#Evidence r398|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r399 · Raw 2728–2734 · PDF page 355 · book page 333 · b34 · [[#Evidence r399|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r400 · Raw 2738–2740 · PDF page 355 · book page 333 · b35 · [[#Evidence r400|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r401 · Raw 2744–2746 · PDF page 355 · book page 333 · b36 · [[#Evidence r401|evidence]] for [[#^a-d769cb3d2cbd|a-d769cb3d2cbd]] [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r402 · Raw 2750–2750 · PDF page 355 · book page 333 · visual evidence · [[#Evidence r402|evidence]] for [[#^a-afe459c25fc0|a-afe459c25fc0]]
- r403 · Raw 2754–2757 · PDF page 356 · book page 334 · b01 · navigation · Running heading or folio retained at its original page.
- r404 · Raw 2761–2764 · PDF page 356 · book page 334 · b02 · [[#Evidence r404|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r405 · Raw 2768–2772 · PDF page 356 · book page 334 · b03 · [[#Evidence r405|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r406 · Raw 2776–2778 · PDF page 356 · book page 334 · b04 · [[#Evidence r406|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r407 · Raw 2782–2785 · PDF page 356 · book page 334 · b05 · [[#Evidence r407|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r408 · Raw 2789–2791 · PDF page 356 · book page 334 · b06 · [[#Evidence r408|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r409 · Raw 2795–2802 · PDF page 356 · book page 334 · b07 · [[#Evidence r409|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r410 · Raw 2806–2808 · PDF page 356 · book page 334 · b08 · [[#Evidence r410|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r411 · Raw 2812–2814 · PDF page 356 · book page 334 · b09 · [[#Evidence r411|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r412 · Raw 2818–2822 · PDF page 356 · book page 334 · b10 · [[#Evidence r412|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r413 · Raw 2826–2828 · PDF page 356 · book page 334 · b11 · [[#Evidence r413|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r414 · Raw 2832–2834 · PDF page 356 · book page 334 · b12 · [[#Evidence r414|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r415 · Raw 2838–2840 · PDF page 356 · book page 334 · b13 · [[#Evidence r415|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r416 · Raw 2844–2846 · PDF page 356 · book page 334 · b14 · [[#Evidence r416|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r417 · Raw 2850–2852 · PDF page 356 · book page 334 · b15 · [[#Evidence r417|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r418 · Raw 2856–2858 · PDF page 356 · book page 334 · b16 · [[#Evidence r418|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r419 · Raw 2862–2864 · PDF page 356 · book page 334 · b17 · [[#Evidence r419|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r420 · Raw 2868–2870 · PDF page 356 · book page 334 · b18 · [[#Evidence r420|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r421 · Raw 2874–2876 · PDF page 356 · book page 334 · b19 · [[#Evidence r421|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r422 · Raw 2880–2882 · PDF page 356 · book page 334 · b20 · [[#Evidence r422|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r423 · Raw 2886–2888 · PDF page 356 · book page 334 · b21 · [[#Evidence r423|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r424 · Raw 2892–2894 · PDF page 356 · book page 334 · b22 · [[#Evidence r424|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r425 · Raw 2898–2900 · PDF page 356 · book page 334 · b23 · [[#Evidence r425|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r426 · Raw 2904–2906 · PDF page 356 · book page 334 · b24 · [[#Evidence r426|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r427 · Raw 2910–2912 · PDF page 356 · book page 334 · b25 · [[#Evidence r427|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r428 · Raw 2916–2918 · PDF page 356 · book page 334 · b26 · [[#Evidence r428|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r429 · Raw 2922–2924 · PDF page 356 · book page 334 · b27 · [[#Evidence r429|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r430 · Raw 2928–2930 · PDF page 356 · book page 334 · b28 · [[#Evidence r430|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r431 · Raw 2934–2936 · PDF page 356 · book page 334 · b29 · [[#Evidence r431|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r432 · Raw 2940–2942 · PDF page 356 · book page 334 · b30 · [[#Evidence r432|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r433 · Raw 2946–2948 · PDF page 356 · book page 334 · b31 · [[#Evidence r433|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r434 · Raw 2952–2954 · PDF page 356 · book page 334 · b32 · [[#Evidence r434|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r435 · Raw 2958–2960 · PDF page 356 · book page 334 · b33 · [[#Evidence r435|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r436 · Raw 2964–2966 · PDF page 356 · book page 334 · b34 · [[#Evidence r436|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r437 · Raw 2970–2972 · PDF page 356 · book page 334 · b35 · [[#Evidence r437|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r438 · Raw 2976–2978 · PDF page 356 · book page 334 · b36 · [[#Evidence r438|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r439 · Raw 2982–2984 · PDF page 356 · book page 334 · b37 · [[#Evidence r439|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r440 · Raw 2988–2990 · PDF page 356 · book page 334 · b38 · [[#Evidence r440|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r441 · Raw 2994–2996 · PDF page 356 · book page 334 · b39 · [[#Evidence r441|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r442 · Raw 3000–3002 · PDF page 356 · book page 334 · b40 · [[#Evidence r442|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r443 · Raw 3006–3008 · PDF page 356 · book page 334 · b41 · [[#Evidence r443|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r444 · Raw 3012–3014 · PDF page 356 · book page 334 · b42 · [[#Evidence r444|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r445 · Raw 3018–3020 · PDF page 356 · book page 334 · b43 · [[#Evidence r445|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r446 · Raw 3024–3026 · PDF page 356 · book page 334 · b44 · [[#Evidence r446|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r447 · Raw 3030–3032 · PDF page 356 · book page 334 · b45 · [[#Evidence r447|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r448 · Raw 3036–3038 · PDF page 356 · book page 334 · b46 · [[#Evidence r448|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r449 · Raw 3042–3044 · PDF page 356 · book page 334 · b47 · [[#Evidence r449|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r450 · Raw 3048–3050 · PDF page 356 · book page 334 · b48 · [[#Evidence r450|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r451 · Raw 3054–3056 · PDF page 356 · book page 334 · b49 · [[#Evidence r451|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r452 · Raw 3060–3062 · PDF page 356 · book page 334 · b50 · [[#Evidence r452|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r453 · Raw 3066–3068 · PDF page 356 · book page 334 · b51 · [[#Evidence r453|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r454 · Raw 3072–3074 · PDF page 356 · book page 334 · b52 · [[#Evidence r454|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r455 · Raw 3078–3080 · PDF page 356 · book page 334 · b53 · [[#Evidence r455|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r456 · Raw 3084–3086 · PDF page 356 · book page 334 · b54 · [[#Evidence r456|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r457 · Raw 3090–3092 · PDF page 356 · book page 334 · b55 · [[#Evidence r457|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r458 · Raw 3096–3100 · PDF page 356 · book page 334 · b56 · [[#Evidence r458|evidence]] for [[#^a-87f99b3dffa6|a-87f99b3dffa6]] [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r459 · Raw 3104–3106 · PDF page 356 · book page 334 · b57 · [[#Evidence r459|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r460 · Raw 3110–3112 · PDF page 356 · book page 334 · b58 · [[#Evidence r460|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r461 · Raw 3116–3118 · PDF page 356 · book page 334 · b59 · [[#Evidence r461|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r462 · Raw 3122–3124 · PDF page 356 · book page 334 · b60 · [[#Evidence r462|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r463 · Raw 3128–3130 · PDF page 356 · book page 334 · b61 · [[#Evidence r463|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r464 · Raw 3134–3136 · PDF page 356 · book page 334 · b62 · [[#Evidence r464|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r465 · Raw 3140–3142 · PDF page 356 · book page 334 · b63 · [[#Evidence r465|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r466 · Raw 3146–3148 · PDF page 356 · book page 334 · b64 · [[#Evidence r466|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r467 · Raw 3152–3154 · PDF page 356 · book page 334 · b65 · [[#Evidence r467|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r468 · Raw 3158–3160 · PDF page 356 · book page 334 · b66 · [[#Evidence r468|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r469 · Raw 3164–3166 · PDF page 356 · book page 334 · b67 · [[#Evidence r469|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r470 · Raw 3170–3172 · PDF page 356 · book page 334 · b68 · [[#Evidence r470|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r471 · Raw 3176–3178 · PDF page 356 · book page 334 · b69 · [[#Evidence r471|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r472 · Raw 3182–3184 · PDF page 356 · book page 334 · b70 · [[#Evidence r472|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r473 · Raw 3188–3190 · PDF page 356 · book page 334 · b71 · [[#Evidence r473|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r474 · Raw 3194–3196 · PDF page 356 · book page 334 · b72 · [[#Evidence r474|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r475 · Raw 3200–3202 · PDF page 356 · book page 334 · b73 · [[#Evidence r475|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r476 · Raw 3206–3208 · PDF page 356 · book page 334 · b74 · [[#Evidence r476|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r477 · Raw 3212–3214 · PDF page 356 · book page 334 · b75 · [[#Evidence r477|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r478 · Raw 3218–3220 · PDF page 356 · book page 334 · b76 · [[#Evidence r478|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r479 · Raw 3224–3226 · PDF page 356 · book page 334 · b77 · [[#Evidence r479|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r480 · Raw 3230–3232 · PDF page 356 · book page 334 · b78 · [[#Evidence r480|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r481 · Raw 3236–3238 · PDF page 356 · book page 334 · b79 · [[#Evidence r481|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r482 · Raw 3242–3244 · PDF page 356 · book page 334 · b80 · [[#Evidence r482|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r483 · Raw 3248–3250 · PDF page 356 · book page 334 · b81 · [[#Evidence r483|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r484 · Raw 3254–3256 · PDF page 356 · book page 334 · b82 · [[#Evidence r484|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r485 · Raw 3260–3262 · PDF page 356 · book page 334 · b83 · [[#Evidence r485|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r486 · Raw 3266–3268 · PDF page 356 · book page 334 · b84 · [[#Evidence r486|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r487 · Raw 3272–3274 · PDF page 356 · book page 334 · b85 · [[#Evidence r487|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r488 · Raw 3278–3280 · PDF page 356 · book page 334 · b86 · [[#Evidence r488|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r489 · Raw 3284–3286 · PDF page 356 · book page 334 · b87 · [[#Evidence r489|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r490 · Raw 3290–3292 · PDF page 356 · book page 334 · b88 · [[#Evidence r490|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r491 · Raw 3296–3298 · PDF page 356 · book page 334 · b89 · [[#Evidence r491|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r492 · Raw 3302–3304 · PDF page 356 · book page 334 · b90 · [[#Evidence r492|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]] [[#^a-dd9246dbbfbb|a-dd9246dbbfbb]]
- r493 · Raw 3308–3308 · PDF page 356 · book page 334 · visual evidence · [[#Evidence r493|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]]
- r494 · Raw 3312–3315 · PDF page 357 · book page 335 · b01 · navigation · Running heading or folio retained at its original page.
- r495 · Raw 3319–3321 · PDF page 357 · book page 335 · b02 · [[#Evidence r495|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r496 · Raw 3325–3327 · PDF page 357 · book page 335 · b03 · [[#Evidence r496|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r497 · Raw 3331–3333 · PDF page 357 · book page 335 · b04 · [[#Evidence r497|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r498 · Raw 3337–3339 · PDF page 357 · book page 335 · b05 · [[#Evidence r498|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r499 · Raw 3343–3345 · PDF page 357 · book page 335 · b06 · [[#Evidence r499|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r500 · Raw 3349–3351 · PDF page 357 · book page 335 · b07 · [[#Evidence r500|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r501 · Raw 3355–3357 · PDF page 357 · book page 335 · b08 · [[#Evidence r501|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r502 · Raw 3361–3363 · PDF page 357 · book page 335 · b09 · [[#Evidence r502|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r503 · Raw 3367–3369 · PDF page 357 · book page 335 · b10 · [[#Evidence r503|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r504 · Raw 3373–3375 · PDF page 357 · book page 335 · b11 · [[#Evidence r504|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r505 · Raw 3379–3381 · PDF page 357 · book page 335 · b12 · [[#Evidence r505|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r506 · Raw 3385–3387 · PDF page 357 · book page 335 · b13 · [[#Evidence r506|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r507 · Raw 3391–3393 · PDF page 357 · book page 335 · b14 · [[#Evidence r507|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r508 · Raw 3397–3399 · PDF page 357 · book page 335 · b15 · [[#Evidence r508|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r509 · Raw 3403–3405 · PDF page 357 · book page 335 · b16 · [[#Evidence r509|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r510 · Raw 3409–3411 · PDF page 357 · book page 335 · b17 · [[#Evidence r510|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r511 · Raw 3415–3417 · PDF page 357 · book page 335 · b18 · [[#Evidence r511|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r512 · Raw 3421–3423 · PDF page 357 · book page 335 · b19 · [[#Evidence r512|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r513 · Raw 3427–3429 · PDF page 357 · book page 335 · b20 · [[#Evidence r513|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r514 · Raw 3433–3435 · PDF page 357 · book page 335 · b21 · [[#Evidence r514|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r515 · Raw 3439–3441 · PDF page 357 · book page 335 · b22 · [[#Evidence r515|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r516 · Raw 3445–3447 · PDF page 357 · book page 335 · b23 · [[#Evidence r516|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r517 · Raw 3451–3456 · PDF page 357 · book page 335 · b24 · [[#Evidence r517|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r518 · Raw 3460–3462 · PDF page 357 · book page 335 · b25 · [[#Evidence r518|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r519 · Raw 3466–3468 · PDF page 357 · book page 335 · b26 · [[#Evidence r519|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r520 · Raw 3472–3474 · PDF page 357 · book page 335 · b27 · [[#Evidence r520|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r521 · Raw 3478–3480 · PDF page 357 · book page 335 · b28 · [[#Evidence r521|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r522 · Raw 3484–3486 · PDF page 357 · book page 335 · b29 · [[#Evidence r522|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r523 · Raw 3490–3492 · PDF page 357 · book page 335 · b30 · [[#Evidence r523|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r524 · Raw 3496–3498 · PDF page 357 · book page 335 · b31 · [[#Evidence r524|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r525 · Raw 3502–3504 · PDF page 357 · book page 335 · b32 · [[#Evidence r525|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r526 · Raw 3508–3510 · PDF page 357 · book page 335 · b33 · [[#Evidence r526|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r527 · Raw 3514–3516 · PDF page 357 · book page 335 · b34 · [[#Evidence r527|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r528 · Raw 3520–3522 · PDF page 357 · book page 335 · b35 · [[#Evidence r528|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r529 · Raw 3526–3528 · PDF page 357 · book page 335 · b36 · [[#Evidence r529|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r530 · Raw 3532–3534 · PDF page 357 · book page 335 · b37 · [[#Evidence r530|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r531 · Raw 3538–3541 · PDF page 357 · book page 335 · b38 · [[#Evidence r531|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r532 · Raw 3545–3547 · PDF page 357 · book page 335 · b39 · [[#Evidence r532|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r533 · Raw 3551–3553 · PDF page 357 · book page 335 · b40 · [[#Evidence r533|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r534 · Raw 3557–3559 · PDF page 357 · book page 335 · b41 · [[#Evidence r534|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r535 · Raw 3563–3565 · PDF page 357 · book page 335 · b42 · [[#Evidence r535|evidence]] for [[#^a-71b8e8623813|a-71b8e8623813]] [[#^a-26a8a94791e4|a-26a8a94791e4]]
- r536 · Raw 3569–3572 · PDF page 357 · book page 335 · b43 · [[#Evidence r536|evidence]] for [[#^a-4d1478a77753|a-4d1478a77753]] [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r537 · Raw 3576–3582 · PDF page 357 · book page 335 · b44 · [[#Evidence r537|evidence]] for [[#^a-4d1478a77753|a-4d1478a77753]] [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r538 · Raw 3586–3588 · PDF page 357 · book page 335 · b45 · [[#Evidence r538|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r539 · Raw 3592–3595 · PDF page 357 · book page 335 · b46 · [[#Evidence r539|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r540 · Raw 3599–3601 · PDF page 357 · book page 335 · b47 · [[#Evidence r540|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r541 · Raw 3605–3607 · PDF page 357 · book page 335 · b48 · [[#Evidence r541|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r542 · Raw 3611–3613 · PDF page 357 · book page 335 · b49 · [[#Evidence r542|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r543 · Raw 3617–3621 · PDF page 357 · book page 335 · b50 · [[#Evidence r543|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r544 · Raw 3625–3628 · PDF page 357 · book page 335 · b51 · [[#Evidence r544|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r545 · Raw 3632–3634 · PDF page 357 · book page 335 · b52 · [[#Evidence r545|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r546 · Raw 3638–3640 · PDF page 357 · book page 335 · b53 · [[#Evidence r546|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r547 · Raw 3644–3647 · PDF page 357 · book page 335 · b54 · [[#Evidence r547|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r548 · Raw 3651–3655 · PDF page 357 · book page 335 · b55 · [[#Evidence r548|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r549 · Raw 3659–3662 · PDF page 357 · book page 335 · b56 · [[#Evidence r549|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r550 · Raw 3666–3670 · PDF page 357 · book page 335 · b57 · [[#Evidence r550|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r551 · Raw 3674–3676 · PDF page 357 · book page 335 · b58 · [[#Evidence r551|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r552 · Raw 3680–3683 · PDF page 357 · book page 335 · b59 · [[#Evidence r552|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r553 · Raw 3687–3691 · PDF page 357 · book page 335 · b60 · [[#Evidence r553|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r554 · Raw 3695–3698 · PDF page 357 · book page 335 · b61 · [[#Evidence r554|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r555 · Raw 3702–3706 · PDF page 357 · book page 335 · b62 · [[#Evidence r555|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r556 · Raw 3710–3712 · PDF page 357 · book page 335 · b63 · [[#Evidence r556|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r557 · Raw 3716–3718 · PDF page 357 · book page 335 · b64 · [[#Evidence r557|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r558 · Raw 3722–3724 · PDF page 357 · book page 335 · b65 · [[#Evidence r558|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r559 · Raw 3728–3730 · PDF page 357 · book page 335 · b66 · [[#Evidence r559|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r560 · Raw 3734–3736 · PDF page 357 · book page 335 · b67 · [[#Evidence r560|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r561 · Raw 3740–3742 · PDF page 357 · book page 335 · b68 · [[#Evidence r561|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r562 · Raw 3746–3748 · PDF page 357 · book page 335 · b69 · [[#Evidence r562|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r563 · Raw 3752–3754 · PDF page 357 · book page 335 · b70 · [[#Evidence r563|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r564 · Raw 3758–3760 · PDF page 357 · book page 335 · b71 · [[#Evidence r564|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r565 · Raw 3764–3771 · PDF page 357 · book page 335 · b72 · [[#Evidence r565|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r566 · Raw 3775–3782 · PDF page 357 · book page 335 · b73 · [[#Evidence r566|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r567 · Raw 3786–3800 · PDF page 357 · book page 335 · b74 · [[#Evidence r567|evidence]] for [[#^a-4d1478a77753|a-4d1478a77753]] [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r568 · Raw 3804–3808 · PDF page 357 · book page 335 · b75 · [[#Evidence r568|evidence]] for [[#^a-4d1478a77753|a-4d1478a77753]] [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r569 · Raw 3812–3815 · PDF page 357 · book page 335 · b76 · [[#Evidence r569|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r570 · Raw 3819–3821 · PDF page 357 · book page 335 · b77 · [[#Evidence r570|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r571 · Raw 3825–3827 · PDF page 357 · book page 335 · b78 · [[#Evidence r571|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r572 · Raw 3831–3833 · PDF page 357 · book page 335 · b79 · [[#Evidence r572|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r573 · Raw 3837–3841 · PDF page 357 · book page 335 · b80 · [[#Evidence r573|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r574 · Raw 3845–3848 · PDF page 357 · book page 335 · b81 · [[#Evidence r574|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r575 · Raw 3852–3854 · PDF page 357 · book page 335 · b82 · [[#Evidence r575|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r576 · Raw 3858–3860 · PDF page 357 · book page 335 · b83 · [[#Evidence r576|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]] [[#^a-78b7dcaa06e6|a-78b7dcaa06e6]]
- r577 · Raw 3864–3864 · PDF page 357 · book page 335 · visual evidence · [[#Evidence r577|evidence]] for [[#^a-3da1ed03b6c0|a-3da1ed03b6c0]]
- r578 · Raw 3868–3871 · PDF page 358 · book page 336 · b01 · navigation · Running heading or folio retained at its original page.
- r579 · Raw 3875–3882 · PDF page 358 · book page 336 · b02 · [[#Evidence r579|evidence]] for [[#^a-4d1478a77753|a-4d1478a77753]] [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r580 · Raw 3886–3889 · PDF page 358 · book page 336 · b03 · [[#Evidence r580|evidence]] for [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r581 · Raw 3893–3895 · PDF page 358 · book page 336 · b04 · [[#Evidence r581|evidence]] for [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r582 · Raw 3899–3903 · PDF page 358 · book page 336 · b05 · [[#Evidence r582|evidence]] for [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r583 · Raw 3907–3909 · PDF page 358 · book page 336 · b06 · [[#Evidence r583|evidence]] for [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r584 · Raw 3913–3915 · PDF page 358 · book page 336 · b07 · [[#Evidence r584|evidence]] for [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r585 · Raw 3919–3921 · PDF page 358 · book page 336 · b08 · [[#Evidence r585|evidence]] for [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r586 · Raw 3925–3927 · PDF page 358 · book page 336 · b09 · [[#Evidence r586|evidence]] for [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r587 · Raw 3931–3935 · PDF page 358 · book page 336 · b10 · [[#Evidence r587|evidence]] for [[#^a-4d1478a77753|a-4d1478a77753]] [[#^a-d4b84c69313a|a-d4b84c69313a]]
- r588 · Raw 3939–3942 · PDF page 358 · book page 336 · b11 · [[#Evidence r588|evidence]] for [[#^a-20cc02a00fc9|a-20cc02a00fc9]] [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r589 · Raw 3946–3948 · PDF page 358 · book page 336 · b12 · [[#Evidence r589|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r590 · Raw 3952–3954 · PDF page 358 · book page 336 · b13 · [[#Evidence r590|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r591 · Raw 3958–3960 · PDF page 358 · book page 336 · b14 · [[#Evidence r591|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r592 · Raw 3964–3969 · PDF page 358 · book page 336 · b15 · [[#Evidence r592|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r593 · Raw 3973–3975 · PDF page 358 · book page 336 · b16 · [[#Evidence r593|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r594 · Raw 3979–3981 · PDF page 358 · book page 336 · b17 · [[#Evidence r594|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r595 · Raw 3985–3987 · PDF page 358 · book page 336 · b18 · [[#Evidence r595|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r596 · Raw 3991–3994 · PDF page 358 · book page 336 · b19 · [[#Evidence r596|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r597 · Raw 3998–4000 · PDF page 358 · book page 336 · b20 · [[#Evidence r597|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r598 · Raw 4004–4007 · PDF page 358 · book page 336 · b21 · [[#Evidence r598|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r599 · Raw 4011–4013 · PDF page 358 · book page 336 · b22 · [[#Evidence r599|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r600 · Raw 4017–4019 · PDF page 358 · book page 336 · b23 · [[#Evidence r600|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r601 · Raw 4023–4025 · PDF page 358 · book page 336 · b24 · [[#Evidence r601|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r602 · Raw 4029–4032 · PDF page 358 · book page 336 · b25 · [[#Evidence r602|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]]
- r603 · Raw 4036–4039 · PDF page 358 · book page 336 · b26 · [[#Evidence r603|evidence]] for [[#^a-20cc02a00fc9|a-20cc02a00fc9]] [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r604 · Raw 4043–4049 · PDF page 358 · book page 336 · b27 · [[#Evidence r604|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r605 · Raw 4053–4055 · PDF page 358 · book page 336 · b28 · [[#Evidence r605|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r606 · Raw 4059–4061 · PDF page 358 · book page 336 · b29 · [[#Evidence r606|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r607 · Raw 4065–4068 · PDF page 358 · book page 336 · b30 · [[#Evidence r607|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r608 · Raw 4072–4074 · PDF page 358 · book page 336 · b31 · [[#Evidence r608|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r609 · Raw 4078–4080 · PDF page 358 · book page 336 · b32 · [[#Evidence r609|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r610 · Raw 4084–4086 · PDF page 358 · book page 336 · b33 · [[#Evidence r610|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r611 · Raw 4090–4092 · PDF page 358 · book page 336 · b34 · [[#Evidence r611|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r612 · Raw 4096–4102 · PDF page 358 · book page 336 · b35 · [[#Evidence r612|evidence]] for [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r613 · Raw 4106–4106 · PDF page 358 · book page 336 · visual evidence · [[#Evidence r613|evidence]] for [[#^a-112d64e0bfdb|a-112d64e0bfdb]] [[#^a-aa32c74c96fa|a-aa32c74c96fa]]
- r614 · Raw 4110–4113 · PDF page 359 · book page 337 · b01 · navigation · Running heading or folio retained at its original page.
- r615 · Raw 4117–4120 · PDF page 359 · book page 337 · b02 · navigation · Chapter, subsection or historical-notes heading.
- r616 · Raw 4124–4132 · PDF page 359 · book page 337 · b03 · [[#Evidence r616|evidence]] for [[#^a-fe3d589759fb|a-fe3d589759fb]]
- r617 · Raw 4136–4144 · PDF page 359 · book page 337 · b04 · [[#Evidence r617|evidence]] for [[#^a-fe3d589759fb|a-fe3d589759fb]]
- r618 · Raw 4148–4154 · PDF page 359 · book page 337 · b05 · [[#Evidence r618|evidence]] for [[#^a-fe3d589759fb|a-fe3d589759fb]]
- r619 · Raw 4158–4166 · PDF page 359 · book page 337 · b06 · [[#Evidence r619|evidence]] for [[#^a-fe3d589759fb|a-fe3d589759fb]]
- r620 · Raw 4170–4174 · PDF page 359 · book page 337 · b07 · [[#Evidence r620|evidence]] for [[#^a-fe3d589759fb|a-fe3d589759fb]]
- r621 · Raw 4178–4180 · PDF page 359 · book page 337 · b08 · navigation · Chapter, subsection or historical-notes heading.
- r622 · Raw 4184–4193 · PDF page 359 · book page 337 · b09 · [[#Evidence r622|evidence]] for [[#^a-1038c739b6a4|a-1038c739b6a4]]
- r623 · Raw 4197–4200 · PDF page 359 · book page 337 · b10 · [[#Evidence r623|evidence]] for [[#^a-1038c739b6a4|a-1038c739b6a4]]
- r624 · Raw 4204–4204 · PDF page 359 · book page 337 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r625 · Raw 4208–4211 · PDF page 360 · book page 338 · b01 · navigation · Running heading or folio retained at its original page.
- r626 · Raw 4215–4217 · PDF page 360 · book page 338 · b02 · [[#Evidence r626|evidence]] for [[#^a-1038c739b6a4|a-1038c739b6a4]]
- r627 · Raw 4221–4224 · PDF page 360 · book page 338 · b03 · [[#Evidence r627|evidence]] for [[#^a-1038c739b6a4|a-1038c739b6a4]]
- r628 · Raw 4228–4235 · PDF page 360 · book page 338 · b04 · [[#Evidence r628|evidence]] for [[#^a-1038c739b6a4|a-1038c739b6a4]]
- r629 · Raw 4239–4243 · PDF page 360 · book page 338 · b05 · [[#Evidence r629|evidence]] for [[#^a-cd32219ebd72|a-cd32219ebd72]]
- r630 · Raw 4247–4255 · PDF page 360 · book page 338 · b06 · [[#Evidence r630|evidence]] for [[#^a-9c4f0f8f50e1|a-9c4f0f8f50e1]]
- r631 · Raw 4259–4263 · PDF page 360 · book page 338 · b07 · [[#Evidence r631|evidence]] for [[#^a-6a7727658ec5|a-6a7727658ec5]]
- r632 · Raw 4267–4269 · PDF page 360 · book page 338 · b08 · [[#Evidence r632|evidence]] for [[#^a-6a7727658ec5|a-6a7727658ec5]]
- r633 · Raw 4273–4279 · PDF page 360 · book page 338 · b09 · [[#Evidence r633|evidence]] for [[#^a-8edea83c369a|a-8edea83c369a]]
- r634 · Raw 4283–4289 · PDF page 360 · book page 338 · b10 · [[#Evidence r634|evidence]] for [[#^a-3e28743d0eb2|a-3e28743d0eb2]]
- r635 · Raw 4293–4299 · PDF page 360 · book page 338 · b11 · [[#Evidence r635|evidence]] for [[#^a-4e34692c6b7d|a-4e34692c6b7d]]
- r636 · Raw 4303–4308 · PDF page 360 · book page 338 · b12 · [[#Evidence r636|evidence]] for [[#^a-d58c65c18a28|a-d58c65c18a28]]
- r637 · Raw 4312–4312 · PDF page 360 · book page 338 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- s01 · Structured 3–3 · Policy Gradient Methods · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Policy Gradient Methods · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> ````text
> Chapter 13
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · b03 · lines 17–28 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> ````text
> In this chapter we consider something new. So far in this book almost all the methods
> have been action-value methods; they learned the values of actions and then selected
> actions based on their estimated action values1; their policies would not even exist without
> the action-value estimates. In this chapter we consider methods that instead learn a
> parameterized policy that can select actions without consulting a value function. A value
> function may still be used to learn the policy parameter, but is not required for action
> selection. We use the notation ✓2 Rd0 for the policy’s parameter vector. Thus we write
> ⇡(a|s, ✓) = Pr{At =a | St =s, ✓t =✓} for the probability that action a is taken at time t
> given that the environment is in state s at time t with parameter ✓. If a method uses a
> learned value function as well, then the value function’s weight vector is denoted w 2 Rd
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · b04 · lines 32–34 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> ````text
> as usual, as in ˆv(s,w).
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · b05 · lines 38–43 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> ````text
> In this chapter we consider methods for learning the policy parameter based on the
> gradient of some scalar performance measure J(✓) with respect to the policy parameter.
> These methods seek to maximize performance, so their updates approximate gradient
> ascent in J:
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · b06 · lines 47–51 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> ````text
> ✓t+1 = ✓t + ↵\
> rJ(✓t),
> (13.1)
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · b07 · lines 55–65 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> ````text
> where \
> rJ(✓t) 2 Rd0 is a stochastic estimate whose expectation approximates the gradient
> of the performance measure with respect to its argument ✓t. All methods that follow
> this general schema we call policy gradient methods, whether or not they also learn an
> approximate value function. Methods that learn approximations to both policy and value
> functions are often called actor–critic methods, where ‘actor’ is a reference to the learned
> policy, and ‘critic’ refers to the learned value function, usually a state-value function.
> First we treat the episodic case, in which performance is deﬁned as the value of the start
> state under the parameterized policy, before going on to consider the continuing case, in
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · b08 · lines 69–73 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> ````text
> 1The lone exception is the gradient bandit algorithms of Section 2.8. In fact, that section goes through
> many of the same steps, in the single-state bandit case, as we go through here for full MDPs. Reviewing
> that section would be good preparation for fully understanding this chapter.
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 343 · book page 321 · visual evidence · lines 77–77 · [[AI Engineer - Attachments/RLbook2020.pdf#page=343|PDF page 343]]

> Page inventory records 0 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=343|View original page]]

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b02 · lines 88–91 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> which performance is deﬁned as the average reward rate, as in Section 10.3. In the end,
> we are able to express the algorithms for both cases in very similar terms.
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b03 · lines 95–98 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> 13.1
> Policy Approximation and its Advantages
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b04 · lines 102–112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> In policy gradient methods, the policy can be parameterized in any way, as long as
> ⇡(a|s, ✓) is di↵erentiable with respect to its parameters, that is, as long as r⇡(a|s, ✓) (the
> column vector of partial derivatives of ⇡(a|s, ✓) with respect to the components of ✓) exists
> and is ﬁnite for all s 2 S, a 2 A(s), and ✓2 Rd0. In practice, to ensure exploration we
> generally require that the policy never becomes deterministic (i.e., that ⇡(a|s, ✓) 2 (0, 1),
> for all s, a, ✓). In this section we introduce the most common parameterization for
> discrete action spaces and point out the advantages it o↵ers over action-value methods.
> Policy-based methods also o↵er useful ways of dealing with continuous action spaces, as
> we describe later in Section 13.7.
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b05 · lines 116–122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> If the action space is discrete and not too large, then a natural and common kind of
> parameterization is to form parameterized numerical preferences h(s, a, ✓) 2 R for each
> state–action pair. The actions with the highest preferences in each state are given the
> highest probabilities of being selected, for example, according to an exponential soft-max
> distribution:
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b06 · lines 126–129 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> b eh(s,b,✓) ,
> (13.2)
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b07 · lines 133–137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> ⇡(a|s, ✓) .=
> eh(s,a,✓)
> P
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b08 · lines 141–145 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> where e ⇡2.71828 is the base of the natural logarithm. Note that the denominator here
> is just what is required so that the action probabilities in each state sum to one. We call
> this kind of policy parameterization soft-max in action preferences.
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b09 · lines 149–154 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> The action preferences themselves can be parameterized arbitrarily. For example, they
> might be computed by a deep artiﬁcial neural network (ANN), where ✓is the vector
> of all the connection weights of the network (as in the AlphaGo system described in
> Section 16.6). Or the preferences could simply be linear in features,
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b10 · lines 158–161 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> h(s, a, ✓) = ✓>x(s, a),
> (13.3)
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b11 · lines 165–168 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> using feature vectors x(s, a) 2 Rd0 constructed by any of the methods described in
> Section 9.5.
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 344 · book page 322 · b12 · lines 172–184 · [[AI Engineer - Attachments/RLbook2020.pdf#page=344|PDF page 344]]

> ````text
> One advantage of parameterizing policies according to the soft-max in action preferences
> is that the approximate policy can approach a deterministic policy, whereas with "-greedy
> action selection over action values there is always an " probability of selecting a random
> action. Of course, one could select according to a soft-max distribution based on action
> values, but this alone would not allow the policy to approach a deterministic policy.
> Instead, the action-value estimates would converge to their corresponding true values,
> which would di↵er by a ﬁnite amount, translating to speciﬁc probabilities other than 0 and
> 1. If the soft-max distribution included a temperature parameter, then the temperature
> could be reduced over time to approach determinism, but in practice it would be diﬃcult
> to choose the reduction schedule, or even the initial temperature, without more prior
> knowledge of the true action values than we would like to assume. Action preferences
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b02 · lines 199–204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> are di↵erent because they do not approach speciﬁc values; instead they are driven to
> produce the optimal stochastic policy. If the optimal policy is deterministic, then the
> preferences of the optimal actions will be driven inﬁnitely higher than all suboptimal
> actions (if permitted by the parameterization).
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b03 · lines 208–216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> A second advantage of parameterizing policies according to the soft-max in action
> preferences is that it enables the selection of actions with arbitrary probabilities. In
> problems with signiﬁcant function approximation, the best approximate policy may be
> stochastic. For example, in card games with imperfect information the optimal play is
> often to do two di↵erent things with speciﬁc probabilities, such as when bluﬃng in Poker.
> Action-value methods have no natural way of ﬁnding stochastic optimal policies, whereas
> policy approximating methods can, as shown in Example 13.1.
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b04 · lines 220–222 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> Example 13.1 Short corridor with switched actions
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b05 · lines 226–243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> Consider the small corridor gridworld shown inset in the graph below. The reward
> is −1 per step, as usual. In each of the three nonterminal states there are only
> two actions, right and left. These actions have their usual consequences in the
> ﬁrst and third states (left causes no movement in the ﬁrst state), but in the
> second state they are reversed, so that right moves to the left and left moves to
> the right. The problem is diﬃcult because all the states appear identical under
> the function approximation.
> In particular, we deﬁne x(s, right) = [1, 0]> and
> x(s, left) = [0, 1]>, for all s. An action-value method with "-greedy action selection
> is forced to choose between just two policies: choosing right with high probability
> 1 −"/2 on all steps or choosing left with the same high probability on all time
> steps.
> If " = 0.1, then these two policies achieve a value (at the start state)
> of less than −44 and −82, respectively, as shown in the graph. A method can
> do signiﬁcantly better if it can learn a speciﬁc probability with which to select
> right. The best probability is about 0.59, which achieves a value of about −11.6.
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b06 · lines 247–249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> -11.6
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b07 · lines 253–255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> -20
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b08 · lines 259–262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> optimal
> stochastic
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b09 · lines 266–268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> policy 
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b10 · lines 272–274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> -40
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b11 · lines 278–280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> 휀-greedy right 
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b12 · lines 284–286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> J(✓) = v⇡✓(S)
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b13 · lines 290–292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> -60
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b14 · lines 296–299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> G
> S
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b15 · lines 303–305 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> -80
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b16 · lines 309–311 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> 휀-greedy left 
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b17 · lines 315–317 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> -100
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b18 · lines 321–331 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> 0.3
> 0.4
> 0
> 0.6
> 0.7
> 0.8
> 0.9
> 0.5
> 1
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b19 · lines 335–338 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> 0.1
> 0.2
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · b20 · lines 342–344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> ````text
> probability of right action
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 345 · book page 323 · visual evidence · lines 348–348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=345|PDF page 345]]

> Page inventory records 5 embedded image placements and 36 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=345|View original page]]

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b02 · lines 359–366 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> Perhaps the simplest advantage that policy parameterization may have over action-
> value parameterization is that the policy may be a simpler function to approximate.
> Problems vary in the complexity of their policies and action-value functions. For some,
> the action-value function is simpler and thus easier to approximate. For others, the policy
> is simpler. In the latter case a policy-based method will typically learn faster and yield a
> superior asymptotic policy (as in Tetris; see S¸im¸sek, Alg´orta, and Kothiyal, 2016).
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b03 · lines 370–375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> Finally, we note that the choice of policy parameterization is sometimes a good way
> of injecting prior knowledge about the desired form of the policy into the reinforcement
> learning system. This is often the most important reason for using a policy-based learning
> method.
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b04 · lines 379–382 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> Exercise 13.1 Use your knowledge of the gridworld and its dynamics to determine an
> exact symbolic expression for the optimal probability of selecting the right action in
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b05 · lines 386–389 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> Example 13.1.
> ⇤
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b06 · lines 393–396 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> 13.2
> The Policy Gradient Theorem
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b07 · lines 400–410 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> In addition to the practical advantages of policy parameterization over "-greedy action
> selection, there is also an important theoretical advantage. With continuous policy
> parameterization the action probabilities change smoothly as a function of the learned
> parameter, whereas in "-greedy selection the action probabilities may change dramatically
> for an arbitrarily small change in the estimated action values, if that change results in a
> di↵erent action having the maximal value. Largely because of this, stronger convergence
> guarantees are available for policy-gradient methods than for action-value methods. In
> particular, it is the continuity of the policy dependence on the parameters that enables
> policy-gradient methods to approximate gradient ascent (13.1).
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b08 · lines 414–419 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> The episodic and continuing cases deﬁne the performance measure, J(✓), di↵erently
> and thus have to be treated separately to some extent. Nevertheless, we will try to
> present both cases uniformly, and we develop a notation so that the major theoretical
> results can be described with a single set of equations.
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b09 · lines 423–428 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> In this section we treat the episodic case, for which we deﬁne the performance measure
> as the value of the start state of the episode. We can simplify the notation without
> losing any meaningful generality by assuming that every episode starts in some particular
> (non-random) state s0. Then, in the episodic case we deﬁne performance as
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b10 · lines 432–435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> J(✓) .= v⇡✓(s0),
> (13.4)
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b11 · lines 439–443 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> where v⇡✓is the true value function for ⇡✓, the policy determined by ✓. From here on in
> our discussion we will assume no discounting (γ = 1) for the episodic case, although for
> completeness we do include the possibility of discounting in the boxed algorithms.
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 346 · book page 324 · b12 · lines 447–454 · [[AI Engineer - Attachments/RLbook2020.pdf#page=346|PDF page 346]]

> ````text
> With function approximation it may seem challenging to change the policy parameter
> in a way that ensures improvement. The problem is that performance depends on both
> the action selections and the distribution of states in which those selections are made,
> and that both of these are a↵ected by the policy parameter. Given a state, the e↵ect of
> the policy parameter on the actions, and thus on reward, can be computed in a relatively
> straightforward way from knowledge of the parameterization. But the e↵ect of the policy
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b02 · lines 469–471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> Proof of the Policy Gradient Theorem (episodic case)
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b03 · lines 475–477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> With just elementary calculus and re-arranging of terms, we can prove the policy
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b04 · lines 481–486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> gradient theorem from ﬁrst principles. To keep the notation simple, we leave it
> implicit in all cases that ⇡is a function of ✓, and all gradients are also implicitly
> with respect to ✓. First note that the gradient of the state-value function can be
> written in terms of the action-value function as
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b05 · lines 490–492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> rv⇡(s) = r
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b06 · lines 496–498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ⇡(a|s)q⇡(s, a)
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b07 · lines 502–506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ,
> for all s 2 S
> (Exercise 3.18)
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b08 · lines 510–512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> #
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b09 · lines 516–518 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b10 · lines 522–524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> "X
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b11 · lines 528–530 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b12 · lines 534–536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> (product rule of calculus)
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b13 · lines 540–542 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)rq⇡(s, a)
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b14 · lines 546–548 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b15 · lines 552–554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> h
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b16 · lines 558–560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> i
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b17 · lines 564–566 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b18 · lines 570–572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b19 · lines 576–578 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r + v⇡(s0)
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b20 · lines 582–584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)r
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b21 · lines 588–590 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b22 · lines 594–596 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b23 · lines 600–602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s0,r
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b24 · lines 606–608 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> h
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b25 · lines 612–614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b26 · lines 618–620 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b27 · lines 624–626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> #
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b28 · lines 630–632 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> $i
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b29 · lines 636–638 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> (Exercise 3.19 and Equation 3.2)
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b30 · lines 642–644 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b31 · lines 648–650 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> (Eq. 3.4)
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b32 · lines 654–656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b33 · lines 660–662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> p(s0|s, a)rv⇡(s0)
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b34 · lines 666–668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b35 · lines 672–674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s0
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b36 · lines 678–680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> h
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b37 · lines 684–686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> i
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b38 · lines 690–692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b39 · lines 696–698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b40 · lines 702–704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b41 · lines 708–710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b42 · lines 714–717 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> p(s0|s, a)
> (unrolling)
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b43 · lines 721–723 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b44 · lines 727–729 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s0
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b45 · lines 733–735 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> h
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b46 · lines 739–741 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b47 · lines 745–747 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b48 · lines 751–753 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a0|s0)q⇡(s0, a0) + ⇡(a0|s0)
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b49 · lines 757–759 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> p(s00|s0, a0)rv⇡(s00)
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b50 · lines 763–765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a0
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b51 · lines 769–771 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s00
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b52 · lines 775–777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b53 · lines 781–783 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b54 · lines 787–789 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ⇥
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b55 · lines 793–795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ⇤i
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b56 · lines 799–801 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b57 · lines 805–807 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> Pr(s!x, k, ⇡)
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b58 · lines 811–813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|x)q⇡(x, a),
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b59 · lines 817–819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b60 · lines 823–825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> k=0
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b61 · lines 829–831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> x2S
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b62 · lines 835–837 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b63 · lines 841–844 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> 1
> X
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b64 · lines 848–850 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b65 · lines 854–857 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> after repeated unrolling, where Pr(s ! x, k, ⇡) is the probability of transitioning
> from state s to state x in k steps under policy ⇡. It is then immediate that
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b66 · lines 861–863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> rJ(✓) = rv⇡(s0)
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b67 · lines 867–869 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b68 · lines 873–875 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a)
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b69 · lines 879–881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> Pr(s0 !s, k, ⇡)
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b70 · lines 885–887 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b71 · lines 891–893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b72 · lines 897–899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> k=0
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b73 · lines 903–905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b74 · lines 909–912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
>  1
> X
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b75 · lines 916–918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ! X
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b76 · lines 922–924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b77 · lines 928–930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ⌘(s)
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b78 · lines 934–937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a)
> (box page 199)
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b79 · lines 941–943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b80 · lines 947–949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b81 · lines 953–955 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b82 · lines 959–961 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b83 · lines 965–967 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b84 · lines 971–973 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ⌘(s0)
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b85 · lines 977–979 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a)
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b86 · lines 983–985 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s0 ⌘(s0)
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b87 · lines 989–991 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b88 · lines 995–997 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b89 · lines 1001–1003 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s0
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b90 · lines 1007–1009 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b91 · lines 1013–1015 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b92 · lines 1019–1021 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b93 · lines 1025–1028 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ⌘(s)
> P
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b94 · lines 1032–1034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> =
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b95 · lines 1038–1040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> µ(s)
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b96 · lines 1044–1046 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> ⌘(s0)
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b97 · lines 1050–1053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a)
> (Eq. 9.3)
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b98 · lines 1057–1059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b99 · lines 1063–1065 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b100 · lines 1069–1071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s0
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b101 · lines 1075–1077 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b102 · lines 1081–1083 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b103 · lines 1087–1089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b104 · lines 1093–1095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> µ(s)
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b105 · lines 1099–1101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> /
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b106 · lines 1105–1108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> r⇡(a|s)q⇡(s, a)
> (Q.E.D.)
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b107 · lines 1112–1114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> s
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b108 · lines 1118–1120 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> a
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b109 · lines 1124–1126 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · b110 · lines 1130–1132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> ````text
> X
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 347 · book page 325 · visual evidence · lines 1136–1136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=347|PDF page 347]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=347|View original page]]

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b02 · lines 1147–1151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> on the state distribution is a function of the environment and is typically unknown. How
> can we estimate the performance gradient with respect to the policy parameter when the
> gradient depends on the unknown e↵ect of policy changes on the state distribution?
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b03 · lines 1155–1161 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> Fortunately, there is an excellent theoretical answer to this challenge in the form of
> the policy gradient theorem, which provides an analytic expression for the gradient of
> performance with respect to the policy parameter (which is what we need to approximate
> for gradient ascent (13.1)) that does not involve the derivative of the state distribution.
> The policy gradient theorem for the episodic case establishes that
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b04 · lines 1165–1167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> µ(s)
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b05 · lines 1171–1173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> rJ(✓) /
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b06 · lines 1177–1180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> q⇡(s, a)r⇡(a|s, ✓),
> (13.5)
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b07 · lines 1184–1186 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> s
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b08 · lines 1190–1192 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> a
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b09 · lines 1196–1198 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> X
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b10 · lines 1202–1204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> X
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b11 · lines 1208–1216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> where the gradients are column vectors of partial derivatives with respect to the compo-
> nents of ✓, and ⇡denotes the policy corresponding to parameter vector ✓. The symbol /
> here means “proportional to”. In the episodic case, the constant of proportionality is the
> average length of an episode, and in the continuing case it is 1, so that the relationship is
> actually an equality. The distribution µ here (as in Chapters 9 and 10) is the on-policy
> distribution under ⇡(see page 199). The policy gradient theorem is proved for the
> episodic case in the box on the previous page.
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b13 · lines 1227–1229 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> We are now ready to derive our ﬁrst policy-gradient learning algorithm. Recall our overall
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b14 · lines 1233–1244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> strategy of stochastic gradient ascent (13.1), which requires a way to obtain samples such
> that the expectation of the sample gradient is proportional to the actual gradient of the
> performance measure as a function of the parameter. The sample gradients need only be
> proportional to the gradient because any constant of proportionality can be absorbed
> into the step size ↵, which is otherwise arbitrary. The policy gradient theorem gives an
> exact expression proportional to the gradient; all that is needed is some way of sampling
> whose expectation equals or approximates this expression. Notice that the right-hand
> side of the policy gradient theorem is a sum over states weighted by how often the states
> occur under the target policy ⇡; if ⇡is followed, then states will be encountered in these
> proportions. Thus
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b15 · lines 1248–1250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> µ(s)
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b16 · lines 1254–1256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> rJ(✓) /
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b17 · lines 1260–1262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> q⇡(s, a)r⇡(a|s, ✓)
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b18 · lines 1266–1268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> s
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b19 · lines 1272–1274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> a
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b20 · lines 1278–1280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> X
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b21 · lines 1284–1286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> X
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b22 · lines 1290–1293 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> .
> (13.6)
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b23 · lines 1297–1299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> = E⇡
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b24 · lines 1303–1305 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> q⇡(St, a)r⇡(a|St, ✓)
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b25 · lines 1309–1311 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> #
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b26 · lines 1315–1317 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> a
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b27 · lines 1321–1323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> "X
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b28 · lines 1327–1329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> We could stop here and instantiate our stochastic gradient-ascent algorithm (13.1) as
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b29 · lines 1333–1335 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> ✓t+1 .= ✓t + ↵
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b30 · lines 1339–1342 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> ˆq(St, a, w)r⇡(a|St, ✓),
> (13.7)
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b31 · lines 1346–1348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> a
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b32 · lines 1352–1354 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> X
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 348 · book page 326 · b33 · lines 1358–1361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=348|PDF page 348]]

> ````text
> where ˆq is some learned approximation to q⇡. This algorithm, which has been called
> an all-actions method because its update involves all of the actions, is promising and
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b02 · lines 1376–1379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> deserving of further study, but our current interest is the classical REINFORCE algorithm
> (Willams, 1992) whose update at time t involves just At, the one action actually taken at
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b04 · lines 1389–1397 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> We continue our derivation of REINFORCE by introducing At in the same way as we
> introduced St in (13.6)—by replacing a sum over the random variable’s possible values
> by an expectation under ⇡, and then sampling the expectation. Equation (13.6) involves
> an appropriate sum over actions, but each term is not weighted by ⇡(a|St, ✓) as is needed
> for an expectation under ⇡. So we introduce such a weighting, without changing the
> equality, by multiplying and then dividing the summed terms by ⇡(a|St, ✓). Continuing
> from (13.6), we have
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b05 · lines 1401–1403 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> rJ(✓) / E⇡
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b06 · lines 1407–1409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> ⇡(a|St, ✓)q⇡(St, a)r⇡(a|St, ✓)
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b07 · lines 1413–1415 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> #
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b08 · lines 1419–1421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> a
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b09 · lines 1425–1427 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> ⇡(a|St, ✓)
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b10 · lines 1431–1433 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> "X
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b11 · lines 1437–1439 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> q⇡(St, At)r⇡(At|St, ✓)
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b12 · lines 1443–1445 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> = E⇡
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b13 · lines 1449–1451 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> 
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b14 · lines 1455–1458 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> 3
> (replacing a by the sample At ⇠⇡)
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b15 · lines 1462–1464 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> ⇡(At|St, ✓)
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b16 · lines 1468–1470 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> r⇡(At|St, ✓)
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b17 · lines 1474–1476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> Gt
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b18 · lines 1480–1482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> = E⇡
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b19 · lines 1486–1488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> 
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b20 · lines 1492–1496 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> 3
> ,
> (because E⇡[Gt|St, At] = q⇡(St, At))
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b21 · lines 1500–1502 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> ⇡(At|St, ✓)
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b22 · lines 1506–1511 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> where Gt is the return as usual. The ﬁnal expression in brackets is exactly what is needed,
> a quantity that can be sampled on each time step whose expectation is proportional
> to the gradient. Using this sample to instantiate our generic stochastic gradient ascent
> algorithm (13.1) yields the REINFORCE update:
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b23 · lines 1515–1517 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> r⇡(At|St, ✓t)
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b24 · lines 1521–1523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> ✓t+1 .= ✓t + ↵Gt
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b25 · lines 1527–1530 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> ⇡(At|St, ✓t) .
> (13.8)
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b26 · lines 1534–1545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> This update has an intuitive appeal. Each increment is proportional to the product of a
> return Gt and a vector, the gradient of the probability of taking the action actually taken
> divided by the probability of taking that action. The vector is the direction in parameter
> space that most increases the probability of repeating the action At on future visits
> to state St. The update increases the parameter vector in this direction proportional
> to the return, and inversely proportional to the action probability. The former makes
> sense because it causes the parameter to move most in the directions that favor actions
> that yield the highest return. The latter makes sense because otherwise actions that are
> selected frequently are at an advantage (the updates will be more often in their direction)
> and might win out even if they do not yield the highest return.
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b27 · lines 1549–1555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> Note that REINFORCE uses the complete return from time t, which includes all
> future rewards up until the end of the episode. In this sense REINFORCE is a Monte
> Carlo algorithm and is well deﬁned only for the episodic case with all updates made in
> retrospect after the episode is completed (like the Monte Carlo algorithms in Chapter 5).
> This is shown explicitly in the boxed algorithm on the next page.
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b28 · lines 1559–1563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> Notice that the update in the last line of pseudocode appears rather di↵erent from
> the REINFORCE update rule (13.8). One di↵erence is that the pseudocode uses the
> compact expression r ln ⇡(At|St, ✓t) for the fractional vector r⇡(At|St,✓t)
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b29 · lines 1567–1569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> ⇡(At|St,✓t) in (13.8). That
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b30 · lines 1573–1575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> x .
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 349 · book page 327 · b31 · lines 1579–1581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=349|PDF page 349]]

> ````text
> these two expressions for the vector are equivalent follows from the identity r ln x = rx
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b02 · lines 1596–1601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> This vector has been given several names and notations in the literature; we will refer
> to it simply as the eligibility vector.
> Note that it is the only place that the policy
> parameterization appears in the algorithm.
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b03 · lines 1605–1607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> REINFORCE: Monte-Carlo Policy-Gradient Control (episodic) for ⇡⇤
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b04 · lines 1611–1615 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
> Algorithm parameter: step size ↵> 0
> Initialize policy parameter ✓2 Rd0 (e.g., to 0)
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b05 · lines 1619–1621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> Loop forever (for each episode):
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b06 · lines 1625–1628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> Generate an episode S0, A0, R1, . . . , ST −1, AT −1, RT , following ⇡(·|·, ✓)
> Loop for each step of the episode t = 0, 1, . . . , T −1:
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b07 · lines 1632–1636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> k=t+1 γk−t−1Rk
> (Gt)
> ✓ ✓+ ↵γtGr ln ⇡(At|St, ✓)
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b08 · lines 1640–1642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> G PT
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b09 · lines 1646–1653 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> The second di↵erence between the pseudocode update and the REINFORCE update
> equation (13.8) is that the former includes a factor of γt. This is because, as mentioned
> earlier, in the text we are treating the non-discounted case (γ =1) while in the boxed
> algorithms we are giving the algorithms for the general discounted case. All of the ideas
> go through in the discounted case with appropriate adjustments (including to the box on
> page 199) but involve additional complexity that distracts from the main ideas.
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b10 · lines 1657–1663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> ⇤Exercise 13.2 Generalize the box on page 199, the policy gradient theorem (13.5), the
> proof of the policy gradient theorem (page 325), and the steps leading to the REINFORCE
> update equation (13.8), so that (13.8) ends up with a factor of γt and thus aligns with
> the general algorithm given in the pseudocode.
> ⇤
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b11 · lines 1667–1670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> Figure 13.1 shows the performance of REINFORCE on the short-corridor gridworld
> from Example 13.1.
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b12 · lines 1674–1676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> -10
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b13 · lines 1680–1682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> v⇤(s0)
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b14 · lines 1686–1688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> -20
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b15 · lines 1692–1694 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> ↵= 2−13
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b16 · lines 1698–1700 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> ↵= 2−14
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b17 · lines 1704–1706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> ↵= 2−12
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b18 · lines 1710–1712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> -40
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b19 · lines 1716–1718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> G0
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b20 · lines 1722–1724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> Total reward
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b21 · lines 1728–1731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> on episode
> averaged over 100 runs
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b22 · lines 1735–1737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> -60
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b23 · lines 1741–1743 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> -80
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b24 · lines 1747–1749 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> -90
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b25 · lines 1753–1760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> 1000
> 800
> 600
> 400
> 200
> 1
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b26 · lines 1764–1766 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> Episode
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · b27 · lines 1770–1773 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> ````text
> Figure 13.1: REINFORCE on the short-corridor gridworld (Example 13.1). With a good step
> size, the total reward per episode approaches the optimal value of the start state.
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 350 · book page 328 · visual evidence · lines 1777–1777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=350|PDF page 350]]

> Page inventory records 1 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=350|View original page]]

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b02 · lines 1788–1795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> As a stochastic gradient method, REINFORCE has good theoretical convergence
> properties. By construction, the expected update over an episode is in the same direction
> as the performance gradient. This assures an improvement in expected performance for
> suﬃciently small ↵, and convergence to a local optimum under standard stochastic approx-
> imation conditions for decreasing ↵. However, as a Monte Carlo method REINFORCE
> may be of high variance and thus produce slow learning.
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b03 · lines 1799–1801 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> Exercise 13.3 In Section 13.1 we considered policy parameterizations using the soft-max in
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b04 · lines 1805–1808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> action preferences (13.2) with linear action preferences (13.3). For this parameterization,
> prove that the eligibility vector is
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b05 · lines 1812–1814 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> r ln ⇡(a|s, ✓) = x(s, a) −
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b06 · lines 1818–1821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ⇡(b|s, ✓)x(s, b),
> (13.9)
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b07 · lines 1825–1827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> b
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b08 · lines 1831–1833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> X
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b09 · lines 1837–1840 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> using the deﬁnitions and elementary calculus.
> ⇤
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b10 · lines 1844–1847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> 13.4
> REINFORCE with Baseline
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b11 · lines 1851–1854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> The policy gradient theorem (13.5) can be generalized to include a comparison of the
> action value to an arbitrary baseline b(s):
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b12 · lines 1858–1860 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> µ(s)
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b13 · lines 1864–1866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> rJ(✓) /
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b14 · lines 1870–1872 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> q⇡(s, a) −b(s)
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b15 · lines 1876–1879 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> r⇡(a|s, ✓).
> (13.10)
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b16 · lines 1883–1885 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> s
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b17 · lines 1889–1891 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> a
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b18 · lines 1895–1897 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ⇣
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b19 · lines 1901–1903 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ⌘
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b20 · lines 1907–1909 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> X
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b21 · lines 1913–1915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> X
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b22 · lines 1919–1922 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> The baseline can be any function, even a random variable, as long as it does not vary
> with a; the equation remains valid because the subtracted quantity is zero:
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b23 · lines 1926–1928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> b(s)r⇡(a|s, ✓) = b(s)r
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b24 · lines 1932–1934 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ⇡(a|s, ✓) = b(s)r1 = 0.
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b25 · lines 1938–1940 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> a
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b26 · lines 1944–1946 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> a
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b27 · lines 1950–1952 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> X
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b28 · lines 1956–1958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> X
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b29 · lines 1962–1966 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> The policy gradient theorem with baseline (13.10) can be used to derive an update
> rule using similar steps as in the previous section. The update rule that we end up with
> is a new version of REINFORCE that includes a general baseline:
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b30 · lines 1970–1972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ✓t+1 .= ✓t + ↵
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b31 · lines 1976–1978 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> Gt −b(St)
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b32 · lines 1982–1985 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ⇡(At|St, ✓t) .
> (13.11)
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b33 · lines 1989–1991 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ⇣
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b34 · lines 1995–1997 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> ⌘r⇡(At|St, ✓t)
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b35 · lines 2001–2011 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> Because the baseline could be uniformly zero, this update is a strict generalization of
> REINFORCE. In general, the baseline leaves the expected value of the update unchanged,
> but it can have a large e↵ect on its variance. For example, we saw in Section 2.8 that an
> analogous baseline can signiﬁcantly reduce the variance (and thus speed the learning) of
> gradient bandit algorithms. In the bandit algorithms the baseline was just a number (the
> average of the rewards seen so far), but for MDPs the baseline should vary with state.
> In some states all actions have high values and we need a high baseline to di↵erentiate
> the higher valued actions from the less highly valued ones; in other states all actions will
> have low values and a low baseline is appropriate.
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 351 · book page 329 · b36 · lines 2015–2018 · [[AI Engineer - Attachments/RLbook2020.pdf#page=351|PDF page 351]]

> ````text
> One natural choice for the baseline is an estimate of the state value, ˆv(St,w), where
> w 2 Rd is a weight vector learned by one of the methods presented in previous chapters.
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b02 · lines 2033–2038 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> Because REINFORCE is a Monte Carlo method for learning the policy parameter, ✓,
> it seems natural to also use a Monte Carlo method to learn the state-value weights, w.
> A complete pseudocode algorithm for REINFORCE with baseline using such a learned
> state-value function as the baseline is given in the box below.
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b03 · lines 2042–2044 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> REINFORCE with Baseline (episodic), for estimating ⇡✓⇡⇡⇤
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b04 · lines 2048–2053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
> Input: a di↵erentiable state-value function parameterization ˆv(s,w)
> Algorithm parameters: step sizes ↵✓> 0, ↵w > 0
> Initialize policy parameter ✓2 Rd0 and state-value weights w 2 Rd (e.g., to 0)
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b05 · lines 2057–2059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> Loop forever (for each episode):
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b06 · lines 2063–2066 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> Generate an episode S0, A0, R1, . . . , ST −1, AT −1, RT , following ⇡(·|·, ✓)
> Loop for each step of the episode t = 0, 1, . . . , T −1:
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b07 · lines 2070–2072 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> G PT
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b08 · lines 2076–2082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> k=t+1 γk−t−1Rk
> (Gt)
> δ G −ˆv(St,w)
> w w + ↵wδrˆv(St,w)
> ✓ ✓+ ↵✓γtδr ln ⇡(At|St, ✓)
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b09 · lines 2086–2090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> This algorithm has two step sizes, denoted ↵✓and ↵w (where ↵✓is the ↵in (13.11)).
> Choosing the step size for values (here ↵w) is relatively easy; in the linear case we have
> rules of thumb for setting it, such as ↵w = 0.1/E
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b10 · lines 2094–2096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> µ
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b11 · lines 2100–2102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> krˆv(St,w)k2
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b12 · lines 2106–2108 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> ⇥
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b13 · lines 2112–2114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> ⇤
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b14 · lines 2118–2122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> (see Section 9.6). It is
> much less clear how to set the step size for the policy parameters, ↵✓, whose best value
> depends on the range of variation of the rewards and on the policy parameterization.
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b15 · lines 2126–2128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> ↵✓= 2−9, ↵w = 2−6
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b16 · lines 2132–2134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> REINFORCE with baseline
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b17 · lines 2138–2141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> -10
> v⇤(s0)
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b18 · lines 2145–2147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> ↵= 2−9
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b19 · lines 2151–2153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> -20
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b20 · lines 2157–2159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> REINFORCE
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b21 · lines 2163–2165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> ↵= 2−13
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b22 · lines 2169–2171 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> -40
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b23 · lines 2175–2177 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> G0
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b24 · lines 2181–2183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> Total reward
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b25 · lines 2187–2190 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> on episode
> averaged over 100 runs
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b26 · lines 2194–2196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> -60
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b27 · lines 2200–2202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> -80
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b28 · lines 2206–2208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> -90
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b29 · lines 2212–2219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> 1000
> 800
> 600
> 400
> 200
> 1
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b30 · lines 2223–2225 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> Episode
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · b31 · lines 2229–2233 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> ````text
> Figure 13.2: Adding a baseline to REINFORCE can make it learn much faster, as illus-
> trated here on the short-corridor gridworld (Example 13.1). The step size used here for plain
> REINFORCE is that at which it performs best (to the nearest power of two; see Figure 13.1).
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 352 · book page 330 · visual evidence · lines 2237–2237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=352|PDF page 352]]

> Page inventory records 1 embedded image placements and 7 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=352|View original page]]

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b02 · lines 2248–2252 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> Figure 13.2 compares the behavior of REINFORCE with and without a baseline on
> the short-corridor gridword (Example 13.1). Here the approximate state-value function
> used in the baseline is ˆv(s,w) = w. That is, w is a single component, w.
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b03 · lines 2256–2259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> 13.5
> Actor–Critic Methods
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b04 · lines 2263–2279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> In REINFORCE with baseline, the learned state-value function estimates the value of
> the ﬁrst state of each state transition. This estimate sets a baseline for the subsequent
> return, but is made prior to the transition’s action and thus cannot be used to assess that
> action. In actor–critic methods, on the other hand, the state-value function is applied
> also to the second state of the transition. The estimated value of the second state, when
> discounted and added to the reward, constitutes the one-step return, Gt:t+1, which is a
> useful estimate of the actual return and thus is a way of assessing the action. As we have
> seen in the TD learning of value functions throughout this book, the one-step return is
> often superior to the actual return in terms of its variance and computational congeniality,
> even though it introduces bias. We also know how we can ﬂexibly modulate the extent
> of the bias with n-step returns and eligibility traces (Chapters 7 and 12). When the
> state-value function is used to assess actions in this way it is called a critic, and the
> overall policy-gradient method is termed an actor–critic method. Note that the bias in
> the gradient estimate is not due to bootstrapping as such; the actor would be biased even
> if the critic was learned by a Monte Carlo method.
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b05 · lines 2283–2290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> First consider one-step actor–critic methods, the analog of the TD methods introduced
> in Chapter 6 such as TD(0), Sarsa(0), and Q-learning. The main appeal of one-step
> methods is that they are fully online and incremental, yet avoid the complexities of
> eligibility traces. They are a special case of the eligibility trace methods, but easier
> to understand. One-step actor–critic methods replace the full return of REINFORCE
> (13.11) with the one-step return (and use a learned state-value function as the baseline)
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b06 · lines 2294–2296 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> as follows:
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b07 · lines 2300–2302 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ✓t+1 .= ✓t + ↵
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b08 · lines 2306–2308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> Gt:t+1 −ˆv(St,w)
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b09 · lines 2312–2315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ⇡(At|St, ✓t)
> (13.12)
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b10 · lines 2319–2321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ⇣
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b11 · lines 2325–2327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ⌘r⇡(At|St, ✓t)
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b12 · lines 2331–2333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> = ✓t + ↵
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b13 · lines 2337–2339 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> Rt+1 + γˆv(St+1,w) −ˆv(St,w)
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b14 · lines 2343–2346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ⇡(At|St, ✓t)
> (13.13)
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b15 · lines 2350–2352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ⇣
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b16 · lines 2356–2358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ⌘r⇡(At|St, ✓t)
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b17 · lines 2362–2364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> r⇡(At|St, ✓t)
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b18 · lines 2368–2370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> = ✓t + ↵δt
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b19 · lines 2374–2377 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> ⇡(At|St, ✓t) .
> (13.14)
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · b20 · lines 2381–2386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> ````text
> The natural state-value-function learning method to pair with this is semi-gradient TD(0).
> Pseudocode for the complete algorithm is given in the box at the top of the next page.
> Note that it is now a fully online, incremental algorithm, with states, actions, and rewards
> processed as they occur and then never revisited.
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 353 · book page 331 · visual evidence · lines 2390–2390 · [[AI Engineer - Attachments/RLbook2020.pdf#page=353|PDF page 353]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=353|View original page]]

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b02 · lines 2401–2403 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> One-step Actor–Critic (episodic), for estimating ⇡✓⇡⇡⇤
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b03 · lines 2407–2413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
> Input: a di↵erentiable state-value function parameterization ˆv(s,w)
> Parameters: step sizes ↵✓> 0, ↵w > 0
> Initialize policy parameter ✓2 Rd0 and state-value weights w 2 Rd (e.g., to 0)
> Loop forever (for each episode):
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b04 · lines 2417–2421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> Initialize S (ﬁrst state of episode)
> I 1
> Loop while S is not terminal (for each time step):
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b05 · lines 2425–2434 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> A ⇠⇡(·|S, ✓)
> Take action A, observe S0, R
> δ R + γ ˆv(S0,w) −ˆv(S,w)
> (if S0 is terminal, then ˆv(S0,w) .= 0)
> w w + ↵wδrˆv(S,w)
> ✓ ✓+ ↵✓I δr ln ⇡(A|S, ✓)
> I γI
> S S0
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b06 · lines 2438–2442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> The generalizations to the forward view of n-step methods and then to a λ-return
> algorithm are straightforward. The one-step return in (13.12) is merely replaced by Gt:t+n
> or Gλ
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b07 · lines 2446–2450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> t respectively. The backward view of the λ-return algorithm is also straightforward,
> using separate eligibility traces for the actor and critic, each after the patterns in
> Chapter 12. Pseudocode for the complete algorithm is given in the box below.
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b08 · lines 2454–2456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> Actor–Critic with Eligibility Traces (episodic), for estimating ⇡✓⇡⇡⇤
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b09 · lines 2460–2466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
> Input: a di↵erentiable state-value function parameterization ˆv(s,w)
> Parameters: trace-decay rates λ✓2 [0, 1], λw 2 [0, 1]; step sizes ↵✓> 0, ↵w > 0
> Initialize policy parameter ✓2 Rd0 and state-value weights w 2 Rd (e.g., to 0)
> Loop forever (for each episode):
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b10 · lines 2470–2476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> Initialize S (ﬁrst state of episode)
> z✓ 0 (d0-component eligibility trace vector)
> zw 0 (d-component eligibility trace vector)
> I 1
> Loop while S is not terminal (for each time step):
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b11 · lines 2480–2488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> A ⇠⇡(·|S, ✓)
> Take action A, observe S0, R
> δ R + γ ˆv(S0,w) −ˆv(S,w)
> (if S0 is terminal, then ˆv(S0,w) .= 0)
> zw γλwzw + rˆv(S,w)
> z✓ γλ✓z✓+ I r ln ⇡(A|S, ✓)
> w w + ↵wδzw
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b12 · lines 2492–2494 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> ✓ ✓+ ↵✓δz✓
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · b13 · lines 2498–2501 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> ````text
> I γI
> S S0
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 354 · book page 332 · visual evidence · lines 2505–2505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=354|PDF page 354]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=354|View original page]]

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b02 · lines 2516–2519 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> 13.6
> Policy Gradient for Continuing Problems
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b03 · lines 2523–2526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> As discussed in Section 10.3, for continuing problems without episode boundaries we need
> to deﬁne performance in terms of the average rate of reward per time step:
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b04 · lines 2530–2532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> J(✓) .= r(⇡) .= lim
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b05 · lines 2536–2539 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> 1
> h
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b06 · lines 2543–2546 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> E[Rt | S0, A0:t−1 ⇠⇡]
> (13.15)
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b07 · lines 2550–2552 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> h!1
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b08 · lines 2556–2558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> t=1
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b09 · lines 2562–2565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> h
> X
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b10 · lines 2569–2571 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> = lim
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b11 · lines 2575–2577 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> t!1 E[Rt | S0, A0:t−1 ⇠⇡]
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b12 · lines 2581–2583 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> =
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b13 · lines 2587–2589 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> µ(s)
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b14 · lines 2593–2595 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> ⇡(a|s)
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b15 · lines 2599–2601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> p(s0, r|s, a)r,
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b16 · lines 2605–2607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> s
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b17 · lines 2611–2613 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> a
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b18 · lines 2617–2619 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> s0,r
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b19 · lines 2623–2625 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> X
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b20 · lines 2629–2631 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> X
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b21 · lines 2635–2637 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> X
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b22 · lines 2641–2646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> where µ is the steady-state distribution under ⇡, µ(s) .= limt!1 Pr{St =s|A0:t ⇠⇡},
> which is assumed to exist and to be independent of S0 (an ergodicity assumption).
> Remember that this is the special distribution under which, if you select actions according
> to ⇡, you remain in the same distribution:
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b23 · lines 2650–2652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> µ(s)
> ````

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b24 · lines 2656–2659 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> ⇡(a|s, ✓)p(s0|s, a) = µ(s0), for all s0 2 S.
> (13.16)
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b25 · lines 2663–2665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> s
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b26 · lines 2669–2671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> a
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b27 · lines 2675–2677 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> X
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b28 · lines 2681–2683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> X
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b29 · lines 2687–2690 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> Complete pseudocode for the actor–critic algorithm in the continuing case (backward
> view) is given in the box below.
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b30 · lines 2694–2696 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> Actor–Critic with Eligibility Traces (continuing), for estimating ⇡✓⇡⇡⇤
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b31 · lines 2700–2708 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> Input: a di↵erentiable policy parameterization ⇡(a|s, ✓)
> Input: a di↵erentiable state-value function parameterization ˆv(s,w)
> Algorithm parameters: λw 2 [0, 1], λ✓2 [0, 1], ↵w > 0, ↵✓> 0, ↵¯
> R > 0
> Initialize ¯R 2 R (e.g., to 0)
> Initialize state-value weights w 2 Rd and policy parameter ✓2 Rd0 (e.g., to 0)
> Initialize S 2 S (e.g., to s0)
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b32 · lines 2712–2716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> zw 0 (d-component eligibility trace vector)
> z✓ 0 (d0-component eligibility trace vector)
> Loop forever (for each time step):
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b33 · lines 2720–2724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> A ⇠⇡(·|S, ✓)
> Take action A, observe S0, R
> δ R −¯R + ˆv(S0,w) −ˆv(S,w)
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b34 · lines 2728–2734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> ¯R ¯R + ↵¯
> Rδ
> zw λwzw + rˆv(S,w)
> z✓ λ✓z✓+ r ln ⇡(A|S, ✓)
> w w + ↵wδzw
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b35 · lines 2738–2740 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> ✓ ✓+ ↵✓δz✓
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · b36 · lines 2744–2746 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> ````text
> S S0
> ````

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 355 · book page 333 · visual evidence · lines 2750–2750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=355|PDF page 355]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=355|View original page]]

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b02 · lines 2761–2764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> Naturally, in the continuing case, we deﬁne values, v⇡(s) .= E⇡[Gt|St =s] and q⇡(s, a) .=
> E⇡[Gt|St =s, At =a], with respect to the di↵erential return:
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b03 · lines 2768–2772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> Gt
> .= Rt+1 −r(⇡) + Rt+2 −r(⇡) + Rt+3 −r(⇡) + · · · .
> (13.17)
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b04 · lines 2776–2778 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> With these alternate deﬁnitions, the policy gradient theorem as given for the episodic
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b05 · lines 2782–2785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> case (13.5) remains true for the continuing case. A proof is given in the box on the next
> page. The forward and backward view equations also remain the same.
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b06 · lines 2789–2791 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> Proof of the Policy Gradient Theorem (continuing case)
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b07 · lines 2795–2802 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> The proof of the policy gradient theorem for the continuing case begins similarly
> to the episodic case. Again we leave it implicit in all cases that ⇡is a function
> of ✓and that the gradients are with respect to ✓. Recall that in the continuing
> case J(✓) = r(⇡) (13.15) and that v⇡and q⇡denote values with respect to the
> di↵erential return (13.17). The gradient of the state-value function can be written,
> for any s 2 S, as
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b08 · lines 2806–2808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> rv⇡(s) = r
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b09 · lines 2812–2814 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> ⇡(a|s)q⇡(s, a)
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b10 · lines 2818–2822 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> ,
> for all s 2 S
> (Exercise 3.18)
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b11 · lines 2826–2828 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> #
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b12 · lines 2832–2834 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b13 · lines 2838–2840 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> "X
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b14 · lines 2844–2846 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> =
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b15 · lines 2850–2852 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> (product rule of calculus)
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b16 · lines 2856–2858 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)rq⇡(s, a)
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b17 · lines 2862–2864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b18 · lines 2868–2870 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> h
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b19 · lines 2874–2876 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> i
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b20 · lines 2880–2882 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b21 · lines 2886–2888 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> =
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b22 · lines 2892–2894 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)r
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b23 · lines 2898–2900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> p(s0, r|s, a)
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b24 · lines 2904–2906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> r −r(✓) + v⇡(s0)
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b25 · lines 2910–2912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b26 · lines 2916–2918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s0,r
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b27 · lines 2922–2924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> h
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b28 · lines 2928–2930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b29 · lines 2934–2936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b30 · lines 2940–2942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> #
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b31 · lines 2946–2948 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> $i
> ````

### Evidence r434

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b32 · lines 2952–2954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> =
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b33 · lines 2958–2960 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> .
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b34 · lines 2964–2966 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b35 · lines 2970–2972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> −rr(✓) +
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b36 · lines 2976–2978 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> p(s0|s, a)rv⇡(s0)
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b37 · lines 2982–2984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b38 · lines 2988–2990 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s0
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b39 · lines 2994–2996 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> h
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b40 · lines 3000–3002 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b41 · lines 3006–3008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b42 · lines 3012–3014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> ⇥
> ````

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b43 · lines 3018–3020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> ⇤i
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b44 · lines 3024–3026 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> After re-arranging terms, we obtain
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b45 · lines 3030–3032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> rr(✓) =
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b46 · lines 3036–3038 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b47 · lines 3042–3044 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> p(s0|s, a)rv⇡(s0)
> ````

### Evidence r450

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b48 · lines 3048–3050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> −rv⇡(s).
> ````

### Evidence r451

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b49 · lines 3054–3056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r452

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b50 · lines 3060–3062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s0
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b51 · lines 3066–3068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> h
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b52 · lines 3072–3074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> i
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b53 · lines 3078–3080 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b54 · lines 3084–3086 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b55 · lines 3090–3092 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s µ(s) = 1):
> ````

### Evidence r458

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b56 · lines 3096–3100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> Notice that the left-hand side can be written rJ(✓), and that it does not depend
> on s. Thus the right-hand side does not depend on s either, and we can safely sum
> it over all s 2 S, weighted by µ(s), without changing it (because P
> ````

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b57 · lines 3104–3106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> µ(s)
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b58 · lines 3110–3112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> rJ(✓) =
> ````

### Evidence r461

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b59 · lines 3116–3118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> r⇡(a|s)q⇡(s, a) + ⇡(a|s)
> ````

### Evidence r462

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b60 · lines 3122–3124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> p(s0|s, a)rv⇡(s0)
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b61 · lines 3128–3130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> −rv⇡(s)
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b62 · lines 3134–3136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> !
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b63 · lines 3140–3142 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s
> ````

### Evidence r466

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b64 · lines 3146–3148 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b65 · lines 3152–3154 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s0
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b66 · lines 3158–3160 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> h
> ````

### Evidence r469

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b67 · lines 3164–3166 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> i
> ````

### Evidence r470

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b68 · lines 3170–3172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r471

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b69 · lines 3176–3178 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
>  X
> ````

### Evidence r472

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b70 · lines 3182–3184 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r473

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b71 · lines 3188–3190 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> =
> ````

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b72 · lines 3194–3196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> µ(s)
> ````

### Evidence r475

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b73 · lines 3200–3202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> r⇡(a|s)q⇡(s, a)
> ````

### Evidence r476

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b74 · lines 3206–3208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b75 · lines 3212–3214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b76 · lines 3218–3220 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b77 · lines 3224–3226 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b78 · lines 3230–3232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> +
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b79 · lines 3236–3238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> µ(s)
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b80 · lines 3242–3244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> ⇡(a|s)
> ````

### Evidence r483

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b81 · lines 3248–3250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> p(s0|s, a)rv⇡(s0) −
> ````

### Evidence r484

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b82 · lines 3254–3256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> µ(s)rv⇡(s)
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b83 · lines 3260–3262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s
> ````

### Evidence r486

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b84 · lines 3266–3268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> a
> ````

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b85 · lines 3272–3274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b86 · lines 3278–3280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> s0
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b87 · lines 3284–3286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r490

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b88 · lines 3290–3292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r491

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b89 · lines 3296–3298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r492

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · b90 · lines 3302–3304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> ````text
> X
> ````

### Evidence r493

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 356 · book page 334 · visual evidence · lines 3308–3308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=356|PDF page 356]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=356|View original page]]

### Evidence r495

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b02 · lines 3319–3321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> =
> ````

### Evidence r496

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b03 · lines 3325–3327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> µ(s)
> ````

### Evidence r497

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b04 · lines 3331–3333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> r⇡(a|s)q⇡(s, a)
> ````

### Evidence r498

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b05 · lines 3337–3339 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s
> ````

### Evidence r499

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b06 · lines 3343–3345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> a
> ````

### Evidence r500

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b07 · lines 3349–3351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r501

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b08 · lines 3355–3357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r502

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b09 · lines 3361–3363 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> +
> ````

### Evidence r503

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b10 · lines 3367–3369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> µ(s)
> ````

### Evidence r504

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b11 · lines 3373–3375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ⇡(a|s)p(s0|s, a)
> ````

### Evidence r505

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b12 · lines 3379–3381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> rv⇡(s0) −
> ````

### Evidence r506

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b13 · lines 3385–3387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> µ(s)rv⇡(s)
> ````

### Evidence r507

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b14 · lines 3391–3393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s
> ````

### Evidence r508

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b15 · lines 3397–3399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> a
> ````

### Evidence r509

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b16 · lines 3403–3405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s
> ````

### Evidence r510

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b17 · lines 3409–3411 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s0
> ````

### Evidence r511

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b18 · lines 3415–3417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r512

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b19 · lines 3421–3423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r513

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b20 · lines 3427–3429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r514

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b21 · lines 3433–3435 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r515

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b22 · lines 3439–3441 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> =
> ````

### Evidence r516

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b23 · lines 3445–3447 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> µ(s)
> ````

### Evidence r517

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b24 · lines 3451–3456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> |
> {z
> }
> µ(s0) (13.16)
> ````

### Evidence r518

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b25 · lines 3460–3462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> r⇡(a|s)q⇡(s, a) +
> ````

### Evidence r519

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b26 · lines 3466–3468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> µ(s0)rv⇡(s0) −
> ````

### Evidence r520

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b27 · lines 3472–3474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> µ(s)rv⇡(s)
> ````

### Evidence r521

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b28 · lines 3478–3480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s
> ````

### Evidence r522

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b29 · lines 3484–3486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> a
> ````

### Evidence r523

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b30 · lines 3490–3492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s
> ````

### Evidence r524

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b31 · lines 3496–3498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s0
> ````

### Evidence r525

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b32 · lines 3502–3504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r526

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b33 · lines 3508–3510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r527

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b34 · lines 3514–3516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r528

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b35 · lines 3520–3522 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r529

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b36 · lines 3526–3528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> =
> ````

### Evidence r530

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b37 · lines 3532–3534 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> µ(s)
> ````

### Evidence r531

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b38 · lines 3538–3541 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> r⇡(a|s)q⇡(s, a).
> Q.E.D.
> ````

### Evidence r532

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b39 · lines 3545–3547 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> s
> ````

### Evidence r533

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b40 · lines 3551–3553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> a
> ````

### Evidence r534

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b41 · lines 3557–3559 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r535

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b42 · lines 3563–3565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> X
> ````

### Evidence r536

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b43 · lines 3569–3572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 13.7
> Policy Parameterization for Continuous Actions
> ````

### Evidence r537

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b44 · lines 3576–3582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> Policy-based methods o↵er practical ways of dealing with large action spaces, even
> continuous spaces with an inﬁnite number of actions. Instead of computing learned
> probabilities for each of the many actions, we instead learn statistics of the probability
> distribution. For example, the action set might be the real numbers, with actions chosen
> from a normal (Gaussian) distribution.
> ````

### Evidence r538

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b45 · lines 3586–3588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> The probability density function for the normal distribution is conventionally written
> ````

### Evidence r539

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b46 · lines 3592–3595 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ,
> (13.18)
> ````

### Evidence r540

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b47 · lines 3599–3601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> p
> ````

### Evidence r541

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b48 · lines 3605–3607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2σ2
> ````

### Evidence r542

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b49 · lines 3611–3613 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> −(x −µ)2
> ````

### Evidence r543

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b50 · lines 3617–3621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> p(x) .=
> 1
> σ
> ````

### Evidence r544

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b51 · lines 3625–3628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2⇡exp
> ✓
> ````

### Evidence r545

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b52 · lines 3632–3634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ◆
> ````

### Evidence r546

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b53 · lines 3638–3640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 1.0
> ````

### Evidence r547

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b54 · lines 3644–3647 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0,
> µ=
> ````

### Evidence r548

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b55 · lines 3651–3655 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2
> 0.2,
> σ =
> ````

### Evidence r549

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b56 · lines 3659–3662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0,
> µ=
> ````

### Evidence r550

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b57 · lines 3666–3670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2
> 1.0,
> σ =
> ````

### Evidence r551

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b58 · lines 3674–3676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0.8
> ````

### Evidence r552

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b59 · lines 3680–3683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0,
> µ=
> ````

### Evidence r553

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b60 · lines 3687–3691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2
> 5.0,
> σ =
> ````

### Evidence r554

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b61 · lines 3695–3698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> −2,
> µ=
> ````

### Evidence r555

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b62 · lines 3702–3706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2
> 0.5,
> σ =
> ````

### Evidence r556

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b63 · lines 3710–3712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0.6
> ````

### Evidence r557

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b64 · lines 3716–3718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> xp
> ````

### Evidence r558

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b65 · lines 3722–3724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2σ2
> ````

### Evidence r559

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b66 · lines 3728–3730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> −(x −µ)2
> ````

### Evidence r560

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b67 · lines 3734–3736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ◆
> ````

### Evidence r561

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b68 · lines 3740–3742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ✓
> ````

### Evidence r562

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b69 · lines 3746–3748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0.4
> ````

### Evidence r563

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b70 · lines 3752–3754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0.2
> ````

### Evidence r564

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b71 · lines 3758–3760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 0.0
> ````

### Evidence r565

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b72 · lines 3764–3771 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> −1
> 0
> 2
> 4
> −2
> −4
> ````

### Evidence r566

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b73 · lines 3775–3782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> −5
> −3
> 1
> 3
> 5
> x
> ````

### Evidence r567

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b74 · lines 3786–3800 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> where µ and σ here are the mean and stan-
> dard deviation of the normal distribution,
> and of course ⇡here is just the number
> ⇡⇡3.14159. The probability density func-
> tions for several di↵erent means and stan-
> dard deviations are shown to the right. The
> value p(x) is the density of the probability
> at x, not the probability. It can be greater
> than 1; it is the total area under p(x) that
> must sum to 1. In general, one can take
> the integral under p(x) for any range of x
> values to get the probability of x falling
> within that range.
> ````

### Evidence r568

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b75 · lines 3804–3808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> To produce a policy parameterization, the policy can be deﬁned as the normal proba-
> bility density over a real-valued scalar action, with mean and standard deviation given
> by parametric function approximators that depend on the state. That is,
> ````

### Evidence r569

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b76 · lines 3812–3815 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ,
> (13.19)
> ````

### Evidence r570

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b77 · lines 3819–3821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> p
> ````

### Evidence r571

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b78 · lines 3825–3827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2σ(s, ✓)2
> ````

### Evidence r572

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b79 · lines 3831–3833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> −(a −µ(s, ✓))2
> ````

### Evidence r573

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b80 · lines 3837–3841 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ⇡(a|s, ✓) .=
> 1
> σ(s, ✓)
> ````

### Evidence r574

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b81 · lines 3845–3848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> 2⇡exp
> ✓
> ````

### Evidence r575

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b82 · lines 3852–3854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> ◆
> ````

### Evidence r576

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · b83 · lines 3858–3860 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> ````text
> where µ : S⇥Rd0 ! R and σ : S⇥Rd0 ! R+ are two parameterized function approximators.
> ````

### Evidence r577

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 357 · book page 335 · visual evidence · lines 3864–3864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=357|PDF page 357]]

> Page inventory records 0 embedded image placements and 167 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=357|View original page]]

### Evidence r579

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b02 · lines 3875–3882 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> To complete the example we need only give a form for these approximators. For this we
> divide the policy’s parameter vector into two parts, ✓= [✓µ, ✓σ]>, one part to be used
> for the approximation of the mean and one part for the approximation of the standard
> deviation. The mean can be approximated as a linear function. The standard deviation
> must always be positive and is better approximated as the exponential of a linear function.
> Thus
> ````

### Evidence r580

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b03 · lines 3886–3889 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> ,
> (13.20)
> ````

### Evidence r581

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b04 · lines 3893–3895 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> µ(s, ✓) .= ✓µ
> ````

### Evidence r582

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b05 · lines 3899–3903 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> >xµ(s)
> and
> σ(s, ✓) .= exp
> ````

### Evidence r583

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b06 · lines 3907–3909 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> ✓σ
> ````

### Evidence r584

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b07 · lines 3913–3915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> >xσ(s)
> ````

### Evidence r585

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b08 · lines 3919–3921 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> ⇣
> ````

### Evidence r586

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b09 · lines 3925–3927 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> ⌘
> ````

### Evidence r587

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b10 · lines 3931–3935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> where xµ(s) and xσ(s) are state feature vectors perhaps constructed by one of the methods
> described in Section 9.5. With these deﬁnitions, all the algorithms described in the rest
> of this chapter can be applied to learn to select real-valued actions.
> ````

### Evidence r588

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b11 · lines 3939–3942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> Exercise 13.4 Show that for the Gaussian policy parameterization (Equations 13.19 and
> 13.20) the eligibility vector has the following two parts:
> ````

### Evidence r589

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b12 · lines 3946–3948 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> xµ(s), and
> ````

### Evidence r590

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b13 · lines 3952–3954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> r ln ⇡(a|s, ✓µ) = r⇡(a|s, ✓µ)
> ````

### Evidence r591

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b14 · lines 3958–3960 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> a −µ(s, ✓)
> ````

### Evidence r592

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b15 · lines 3964–3969 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> ⇡(a|s, ✓)
> =
> 1
> σ(s, ✓)2
> ````

### Evidence r593

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b16 · lines 3973–3975 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> #
> ````

### Evidence r594

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b17 · lines 3979–3981 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> $
> ````

### Evidence r595

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b18 · lines 3985–3987 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> a −µ(s, ✓)
> ````

### Evidence r596

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b19 · lines 3991–3994 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> xσ(s).
> ⇤
> ````

### Evidence r597

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b20 · lines 3998–4000 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> r ln ⇡(a|s, ✓σ) = r⇡(a|s, ✓σ)
> ````

### Evidence r598

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b21 · lines 4004–4007 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> σ(s, ✓)2
> −1
> ````

### Evidence r599

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b22 · lines 4011–4013 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> !
> ````

### Evidence r600

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b23 · lines 4017–4019 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
>  #
> ````

### Evidence r601

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b24 · lines 4023–4025 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> $2
> ````

### Evidence r602

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b25 · lines 4029–4032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> ⇡(a|s, ✓)
> =
> ````

### Evidence r603

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b26 · lines 4036–4039 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> Exercise 13.5 A Bernoulli-logistic unit is a stochastic neuron-like unit used in some ANNs
> (Section 9.7). Its input at time t is a feature vector x(St); its output, At, is a random
> ````

### Evidence r604

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b27 · lines 4043–4049 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> variable having two values, 0 and 1, with Pr{At = 1} = Pt and Pr{At = 0} = 1 −Pt (the
> Bernoulli distribution). Let h(s, 0, ✓) and h(s, 1, ✓) be the preferences in state s for the
> unit’s two actions given policy parameter ✓. Assume that the di↵erence between the
> action preferences is given by a weighted sum of the unit’s input vector, that is, assume
> that h(s, 1, ✓) −h(s, 0, ✓) = ✓>x(s), where ✓is the unit’s weight vector.
> ````

### Evidence r605

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b28 · lines 4053–4055 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> (a) Show that if the exponential soft-max distribution (13.2) is used to convert action
> ````

### Evidence r606

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b29 · lines 4059–4061 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> preferences to policies, then Pt = ⇡(1|St, ✓t) = 1/(1 + exp(−✓>
> ````

### Evidence r607

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b30 · lines 4065–4068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> t x(St))) (the logistic
> function).
> ````

### Evidence r608

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b31 · lines 4072–4074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> (b) What is the Monte-Carlo REINFORCE update of ✓t to ✓t+1 upon receipt of return
> ````

### Evidence r609

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b32 · lines 4078–4080 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> Gt?
> ````

### Evidence r610

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b33 · lines 4084–4086 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> (c) Express the eligibility r ln ⇡(a|s, ✓) for a Bernoulli-logistic unit, in terms of a, x(s),
> ````

### Evidence r611

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b34 · lines 4090–4092 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> and ⇡(a|s, ✓) by calculating the gradient.
> ````

### Evidence r612

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · b35 · lines 4096–4102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> ````text
> Hint for part (c): Deﬁne P = ⇡(1|s, ✓) and compute the derivative of the logarithm, for
> each action, using the chain rule on P. Combine the two results into one expression that
> depends on a and P, and then use the chain rule again, this time on ✓>x(s), noting that
> the derivative of the logistic function f(x) = 1/(1 + e−x) is f(x)(1 −f(x)).
> ⇤
> ````

### Evidence r613

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 358 · book page 336 · visual evidence · lines 4106–4106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=358|PDF page 358]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=358|View original page]]

### Evidence r616

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 359 · book page 337 · b03 · lines 4124–4132 · [[AI Engineer - Attachments/RLbook2020.pdf#page=359|PDF page 359]]

> ````text
> Prior to this chapter, this book focused on action-value methods—meaning methods that
> learn action values and then use them to determine action selections. In this chapter, on
> the other hand, we considered methods that learn a parameterized policy that enables
> actions to be taken without consulting action-value estimates. In particular, we have
> considered policy-gradient methods—meaning methods that update the policy parameter
> on each step in the direction of an estimate of the gradient of performance with respect
> to the policy parameter.
> ````

### Evidence r617

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 359 · book page 337 · b04 · lines 4136–4144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=359|PDF page 359]]

> ````text
> Methods that learn and store a policy parameter have many advantages. They can
> learn speciﬁc probabilities for taking the actions. They can learn appropriate levels
> of exploration and approach deterministic policies asymptotically. They can naturally
> handle continuous action spaces. All these things are easy for policy-based methods but
> awkward or impossible for "-greedy methods and for action-value methods in general. In
> addition, on some problems the policy is just simpler to represent parametrically than
> the value function; these problems are more suited to parameterized policy methods.
> ````

### Evidence r618

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 359 · book page 337 · b05 · lines 4148–4154 · [[AI Engineer - Attachments/RLbook2020.pdf#page=359|PDF page 359]]

> ````text
> Parameterized policy methods also have an important theoretical advantage over
> action-value methods in the form of the policy gradient theorem, which gives an exact
> formula for how performance is a↵ected by the policy parameter that does not involve
> derivatives of the state distribution. This theorem provides a theoretical foundation for
> all policy gradient methods.
> ````

### Evidence r619

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 359 · book page 337 · b06 · lines 4158–4166 · [[AI Engineer - Attachments/RLbook2020.pdf#page=359|PDF page 359]]

> ````text
> The REINFORCE method follows directly from the policy gradient theorem. Adding
> a state-value function as a baseline reduces REINFORCE’s variance without introducing
> bias. If the state-value function is also used to assess—or criticize—the policy’s action
> selections, then the value function is called a critic and the policy is called an actor;
> the overall method is called an actor–critic method. The critic introduces bias into the
> actor’s gradient estimates, but is often desirable for the same reason that bootstrapping
> TD methods are often superior to Monte Carlo methods (substantially reduced variance).
> ````

### Evidence r620

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 359 · book page 337 · b07 · lines 4170–4174 · [[AI Engineer - Attachments/RLbook2020.pdf#page=359|PDF page 359]]

> ````text
> Overall, policy-gradient methods provide a signiﬁcantly di↵erent set of strengths and
> weaknesses than action-value methods. Today they are less well understood in some
> respects, but a subject of excitement and ongoing research.
> ````

### Evidence r622

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 359 · book page 337 · b09 · lines 4184–4193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=359|PDF page 359]]

> ````text
> Methods that we now see as related to policy gradients were actually some of the earliest
> to be studied in reinforcement learning (Witten, 1977; Barto, Sutton, and Anderson,
> 1983; Sutton, 1984; Williams, 1987, 1992) and in predecessor ﬁelds (see Phansalkar
> and Thathachar, 1995). They were largely supplanted in the 1990s by the action-value
> methods that are the focus of the other chapters of this book. In recent years, however,
> attention has returned to actor–critic methods and to policy-gradient methods in general.
> Among the further developments beyond what we cover here are natural-gradient methods
> (Amari, 1998; Kakade, 2002, Peters, Vijayakumar and Schaal, 2005; Peters and Schaal,
> ````

### Evidence r623

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 359 · book page 337 · b10 · lines 4197–4200 · [[AI Engineer - Attachments/RLbook2020.pdf#page=359|PDF page 359]]

> ````text
> 2008; Park, Kim and Kang, 2005; Bhatnagar, Sutton, Ghavamzadeh and Lee, 2009; see
> Grondman, Busoniu, Lopes and Babuska, 2012), deterministic policy-gradient methods
> ````

### Evidence r626

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b02 · lines 4215–4217 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> (Silver et al., 2014), o↵-policy policy-gradient methods (Degris, White, and Sutton, 2012;
> ````

### Evidence r627

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b03 · lines 4221–4224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> Maei, 2018), and entropy regularization (see Schulman, Chen, and Abbeel, 2017). Major
> applications include acrobatic helicopter autopilots and AlphaGo (Section 16.6).
> ````

### Evidence r628

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b04 · lines 4228–4235 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> Our presentation in this chapter is based primarily on that by Sutton, McAllester,
> Singh, and Mansour (2000), who introduced the term “policy gradient methods.” A
> useful overview is provided by Bhatnagar et al. (2009). One of the earliest related works
> is by Aleksandrov, Sysoyev, and Shemeneva (1968). Thomas (2014) ﬁrst realized that
> the factor of γt, as speciﬁed in the boxed algorithms of this chapter, was needed in the
> case of discounted episodic problems.
> ````

### Evidence r629

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b05 · lines 4239–4243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> 13.1
> Example 13.1 and the results with it in this chapter were developed with Eric
> Graves.
> ````

### Evidence r630

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b06 · lines 4247–4255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> 13.2
> The policy gradient theorem here and on page 334 was ﬁrst obtained by Marbach
> and Tsitsiklis (1998, 2001) and then independently by Sutton et al. (2000). A
> similar expression was obtained by Cao and Chen (1997). Other early results
> are due to Konda and Tsitsiklis (2000, 2003), Baxter and Bartlett (2001), and
> Baxter, Bartlett, and Weaver (2001). Some additional results are developed by
> Sutton, Singh, and McAllester (2000).
> ````

### Evidence r631

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b07 · lines 4259–4263 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> 13.3
> REINFORCE is due to Williams (1987, 1992). Phansalkar and Thathachar
> (1995) proved both local and global convergence theorems for modiﬁed versions
> ````

### Evidence r632

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b08 · lines 4267–4269 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> of REINFORCE algorithms.
> ````

### Evidence r633

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b09 · lines 4273–4279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> The all-actions algorithm was ﬁrst presented in an unpublished but widely
> circulated incomplete paper (Sutton, Singh, and McAllester, 2000) and then
> developed further by Ciosek and Whiteson (2017, 2018), who termed it “expected
> policy gradients,” and by Asadi, Allen, Roderick, Mohamed, Konidaris, and
> Littman (2017), who called it “mean actor critic.”
> ````

### Evidence r634

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b10 · lines 4283–4289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> 13.4
> The baseline was introduced in Williams’s (1987, 1992) original work. Greensmith,
> Bartlett, and Baxter (2004) analyzed an arguably better baseline (see Dick, 2015).
> Thomas and Brunskill (2017) argue that an action-dependent baseline can be
> used without incurring bias.
> ````

### Evidence r635

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b11 · lines 4293–4299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> 13.5–6 Actor–critic methods were among the earliest to be investigated in reinforcement
> learning (Witten, 1977; Barto, Sutton, and Anderson, 1983; Sutton, 1984). The
> algorithms presented here are based on the work of Degris, White, and Sutton
> (2012). Actor–critic methods are sometimes referred to as advantage actor–critic
> (“A2C”) methods in the literature.
> ````

### Evidence r636

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH13 Policy Gradient Methods|Source note]] · PDF page 360 · book page 338 · b12 · lines 4303–4308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=360|PDF page 360]]

> ````text
> 13.7
> The ﬁrst to show how continuous actions could be handled this way appears
> to have been Williams (1987, 1992). The ﬁgure on page 335 is adapted from
> Wikipedia.
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch13",
  "raw": "Sutton and Barto — RLbook — CH13 Policy Gradient Methods.md",
  "title": "Sutton and Barto · Policy Gradient Methods (PDF 343–360)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 343,
    "last": 360
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-policy-gradient": [
      "Sutton and Barto Chapter 13 on policy gradients",
      "artifact",
      "Direct parameterized policy optimization and Monte Carlo and actor–critic gradient methods."
    ],
    "rl-policy-gradient": [
      "Policy-gradient learning",
      "method",
      "Adjusts policy parameters in the direction of a gradient of expected policy performance."
    ],
    "rl-policy-gradient-theorem": [
      "Policy gradient theorem",
      "rule",
      "Expresses the performance gradient using state visitation, action values and policy derivatives, avoiding explicit differentiation of visitation frequencies."
    ],
    "rl-softmax-policy-parameterization": [
      "Softmax action-preference policy",
      "implementation",
      "Normalizes exponentiated action preferences to obtain differentiable action probabilities."
    ],
    "rl-action-log-probability-gradient": [
      "Action log-probability gradient",
      "concept",
      "The derivative of the log of the policy's probability or density of an observed action."
    ],
    "rl-state-dependent-policy-baseline": [
      "State-dependent policy-gradient baseline",
      "concept",
      "A state-dependent or constant value subtracted from sampled returns without changing the expected policy gradient."
    ],
    "reinforce-with-baseline": [
      "REINFORCE with baseline",
      "method",
      "Monte Carlo policy gradient using an action-independent baseline with its own learned weights."
    ],
    "actor-critic": [
      "Actor–critic",
      "method",
      "A policy actor uses feedback from a critic estimating value, usually through bootstrapped TD updates."
    ],
    "rl-actor": [
      "Policy actor",
      "role",
      "Selects actions and adjusts parameters that directly determine the policy."
    ],
    "rl-critic": [
      "Value critic",
      "role",
      "Estimates values used to form the actor's learning signal."
    ],
    "rl-one-step-actor-critic": [
      "One-step episodic actor–critic",
      "process",
      "Takes an action, computes a TD error, and updates both weights and policy with it."
    ],
    "rl-ac-sample-transition": [
      "Sample a policy transition",
      "step",
      "Sample from the actor and observe next reward and state."
    ],
    "rl-ac-compute-td-error": [
      "Compute actor–critic TD error",
      "step",
      "Combine reward and discounted successor value and subtract current value."
    ],
    "rl-ac-update-critic": [
      "Update value critic",
      "step",
      "Use the TD error times the gradient of the current value estimate."
    ],
    "rl-ac-update-actor": [
      "Update policy actor",
      "step",
      "Use the TD error times discounted eligibility of the sampled action."
    ],
    "rl-trace-actor-critic": [
      "Actor–critic with eligibility traces",
      "method",
      "Uses separate policy and value traces to update parameters following TD feedback."
    ],
    "rl-continuing-policy-gradient": [
      "Continuing reward-rate policy gradient",
      "method",
      "Optimizes the average reward under the steady-state policy distribution."
    ],
    "rl-gaussian-policy": [
      "Gaussian continuous-action policy",
      "implementation",
      "Samples a continuous scalar action using a parameterized mean and positive standard deviation."
    ],
    "rlbook-short-corridor": [
      "Short-corridor switched-actions task",
      "environment",
      "A small gridworld with an aliased action interface and best stochastic policy for the chosen representation."
    ],
    "rl-all-actions-policy-gradient": [
      "All-actions policy gradient",
      "method",
      "Computes the policy-gradient update using a sum over every action with a learned approximate action value."
    ],
    "rl-policy-gradient-variance": [
      "Policy gradient estimator variance",
      "problem",
      "Sampling noise in a policy gradient estimate that can make updates inconsistent or slow."
    ],
    "rl-episodic-policy-gradient-proof": [
      "Episodic policy gradient proof",
      "artifact",
      "Unrolls the derivative of state value, then expresses visitation counts as a normalized state distribution."
    ],
    "rl-continuing-policy-gradient-proof": [
      "Continuing policy gradient proof",
      "artifact",
      "Weights the differential value derivative by the stationary distribution and cancels the two successor-gradient terms."
    ],
    "rl-short-corridor-reinforce-comparison": [
      "REINFORCE short-corridor comparison",
      "experiment",
      "Compares episodic returns in short-corridor runs under several step sizes and with a learned baseline."
    ],
    "rlbook-policy-gradient-exercises": [
      "Policy gradient exercises",
      "task",
      "Derivations of optimal mixed policies, discounted gradients and score functions."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-policy-gradient",
      "description",
      [
        "r01",
        "r03",
        "r05"
      ]
    ],
    [
      "rlbook-policy-gradient",
      "contains",
      "rl-policy-gradient",
      "definition",
      [
        "r03",
        "r05",
        "r07"
      ]
    ],
    [
      "rl-policy-gradient",
      "optimizes",
      "rl-policy",
      "definition",
      [
        "r03",
        "r05",
        "r07"
      ]
    ],
    [
      "rl-policy-gradient",
      "uses",
      "rl-policy-gradient-theorem",
      "description",
      [
        "r49",
        "r50",
        "r169",
        "r170",
        "r178"
      ]
    ],
    [
      "rl-softmax-policy-parameterization",
      "implements",
      "rl-policy",
      "definition",
      [
        "r13",
        "r14",
        "r17",
        "r24",
        "r25"
      ]
    ],
    [
      "rlbook-short-corridor",
      "uses",
      "rl-softmax-policy-parameterization",
      "illustration",
      [
        "r26",
        "r27",
        "r45",
        "r244",
        "r260"
      ]
    ],
    [
      "reinforce",
      "subtype_of",
      "rl-policy-gradient",
      "definition",
      [
        "r203",
        "r223",
        "r227",
        "r228",
        "r235",
        "r236"
      ]
    ],
    [
      "reinforce",
      "uses",
      "rl-action-log-probability-gradient",
      "definition",
      [
        "r224",
        "r225",
        "r226",
        "r229",
        "r230",
        "r235"
      ]
    ],
    [
      "reinforce",
      "uses",
      "rl-return",
      "definition",
      [
        "r218",
        "r221",
        "r223",
        "r228",
        "r239",
        "r240",
        "r241",
        "r242"
      ],
      {
        "scope": "Complete sampled return, and the extra γᵗ in the discounted episodic pseudocode."
      }
    ],
    [
      "reinforce",
      "runs_in",
      "rlbook-short-corridor",
      "observation",
      [
        "r244",
        "r260"
      ]
    ],
    [
      "reinforce-with-baseline",
      "subtype_of",
      "reinforce",
      "definition",
      [
        "r271",
        "r290",
        "r296",
        "r300",
        "r301",
        "r302",
        "r303",
        "r304",
        "r305",
        "r306"
      ]
    ],
    [
      "reinforce-with-baseline",
      "uses",
      "rl-state-dependent-policy-baseline",
      "definition",
      [
        "r290",
        "r296",
        "r300",
        "r307"
      ],
      {
        "constraint": "Must be independent of sampled action at the given state to preserve the expected gradient."
      }
    ],
    [
      "reinforce-with-baseline",
      "benchmarked_against",
      "reinforce",
      "observation",
      [
        "r329",
        "r332"
      ],
      {
        "setting": "Short-corridor experiment; adding a baseline sped learning in the reported setting."
      }
    ],
    [
      "actor-critic",
      "subtype_of",
      "rl-policy-gradient",
      "definition",
      [
        "r333",
        "r334",
        "r335"
      ]
    ],
    [
      "actor-critic",
      "has_role",
      "rl-actor",
      "definition",
      [
        "r334",
        "r354",
        "r356"
      ]
    ],
    [
      "actor-critic",
      "has_role",
      "rl-critic",
      "definition",
      [
        "r334",
        "r354",
        "r356"
      ],
      {
        "scope": "A critic bootstraps for the actor. Ordinary REINFORCE with a baseline estimates values but lacks this bootstrapping role."
      }
    ],
    [
      "rl-one-step-actor-critic",
      "subtype_of",
      "actor-critic",
      "definition",
      [
        "r353",
        "r354",
        "r355",
        "r356",
        "r365"
      ]
    ],
    [
      "rl-one-step-actor-critic",
      "has_step",
      "rl-ac-sample-transition",
      "description",
      [
        "r355",
        "r356"
      ]
    ],
    [
      "rl-one-step-actor-critic",
      "has_step",
      "rl-ac-compute-td-error",
      "description",
      [
        "r356"
      ]
    ],
    [
      "rl-one-step-actor-critic",
      "has_step",
      "rl-ac-update-critic",
      "description",
      [
        "r356"
      ]
    ],
    [
      "rl-one-step-actor-critic",
      "has_step",
      "rl-ac-update-actor",
      "description",
      [
        "r356"
      ]
    ],
    [
      "rl-ac-sample-transition",
      "precedes",
      "rl-ac-compute-td-error",
      "description",
      [
        "r356"
      ],
      {
        "workflow": "rl-one-step-actor-critic"
      }
    ],
    [
      "rl-ac-compute-td-error",
      "precedes",
      "rl-ac-update-critic",
      "description",
      [
        "r356"
      ],
      {
        "workflow": "rl-one-step-actor-critic"
      }
    ],
    [
      "rl-ac-update-critic",
      "precedes",
      "rl-ac-update-actor",
      "description",
      [
        "r356"
      ],
      {
        "workflow": "rl-one-step-actor-critic"
      }
    ],
    [
      "rl-ac-update-actor",
      "repeats",
      "rl-ac-sample-transition",
      "description",
      [
        "r355",
        "r356"
      ],
      {
        "workflow": "rl-one-step-actor-critic",
        "condition": "Advance I ← γI and S ← S′, then repeat while the successor is nonterminal."
      }
    ],
    [
      "rl-ac-update-actor",
      "uses",
      "rl-action-log-probability-gradient",
      "definition",
      [
        "r356"
      ]
    ],
    [
      "rl-trace-actor-critic",
      "subtype_of",
      "actor-critic",
      "definition",
      [
        "r357",
        "r358",
        "r359",
        "r360",
        "r361",
        "r362",
        "r363",
        "r364"
      ]
    ],
    [
      "rl-trace-actor-critic",
      "uses",
      "rl-eligibility-trace",
      "definition",
      [
        "r358",
        "r359",
        "r360",
        "r361",
        "r362",
        "r363",
        "r364"
      ],
      {
        "architecture": "Separate actor and critic traces and step sizes, with shared TD error."
      }
    ],
    [
      "rl-continuing-policy-gradient",
      "optimizes",
      "rl-average-reward",
      "definition",
      [
        "r367",
        "r368",
        "r369",
        "r371",
        "r376",
        "r380",
        "r387"
      ]
    ],
    [
      "rl-continuing-policy-gradient",
      "uses",
      "rl-steady-state-distribution",
      "definition",
      [
        "r377",
        "r378",
        "r379",
        "r380",
        "r387",
        "r389",
        "r458"
      ]
    ],
    [
      "rl-trace-actor-critic",
      "uses",
      "rl-differential-return",
      "description",
      [
        "r394",
        "r395",
        "r396",
        "r397",
        "r398",
        "r399",
        "r400",
        "r401"
      ],
      {
        "scope": "Continuing reward-rate variant uses a running reward baseline with differential TD error."
      }
    ],
    [
      "rl-gaussian-policy",
      "implements",
      "rl-policy",
      "definition",
      [
        "r536",
        "r537",
        "r567",
        "r568",
        "r579",
        "r587"
      ]
    ],
    [
      "reinforce",
      "has_value",
      {
        "value": "θₜ₊₁=θₜ+αGₜ∇ ln π(Aₜ∣Sₜ,θₜ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r235",
        "r236",
        "r237",
        "r238",
        "r239",
        "r240",
        "r241",
        "r242"
      ],
      {
        "equation": "13.8",
        "discounted_episodic_pseudocode": "Multiply the return-weighted term again by γᵗ."
      }
    ],
    [
      "reinforce-with-baseline",
      "has_value",
      {
        "value": "δ=Gₜ−v̂(Sₜ,w); w←w+αʷδ∇v̂(Sₜ,w); θ←θ+αᶿγᵗδ∇ ln π(Aₜ∣Sₜ,θ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r311",
        "r312"
      ],
      {
        "scope": "Discounted episodic case"
      }
    ],
    [
      "rl-one-step-actor-critic",
      "has_value",
      {
        "value": "δ=R+γv̂(S′,w)−v̂(S,w); w←w+αʷδ∇v̂(S,w); θ←θ+αᶿIδ∇ ln π(A∣S,θ)",
        "datatype": "math"
      },
      "definition",
      [
        "r353",
        "r354",
        "r355",
        "r356"
      ],
      {
        "terminal": "v̂(terminal,w)=0",
        "initial": "I=1"
      }
    ],
    [
      "rl-continuing-policy-gradient",
      "has_value",
      {
        "value": "J(θ)=r(π)=Σ_s μ(s) Σ_a π(a∣s) Σ_{s′,r}p(s′,r∣s,a)r",
        "datatype": "math"
      },
      "definition",
      [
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
        "r393"
      ],
      {
        "equation": "13.15",
        "condition": "Policy's steady-state distribution exists and is independent of the start state."
      }
    ],
    [
      "rl-gaussian-policy",
      "has_value",
      {
        "value": "μ(s,θ)=θ_μᵀx_μ(s); σ(s,θ)=exp(θ_σᵀx_σ(s))",
        "datatype": "math"
      },
      "definition",
      [
        "r579",
        "r580",
        "r581",
        "r582",
        "r583",
        "r584",
        "r585",
        "r586",
        "r587"
      ],
      {
        "equation": "13.20",
        "reason": "Exponentiating the scale parameter keeps the standard deviation positive."
      }
    ],
    [
      "rl-all-actions-policy-gradient",
      "subtype_of",
      "rl-policy-gradient",
      "definition",
      [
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
        "r198",
        "r199",
        "r200"
      ],
      {
        "condition": "Evaluate every available action with approximate q̂."
      }
    ],
    [
      "reinforce-with-baseline",
      "mitigates",
      "rl-policy-gradient-variance",
      "description",
      [
        "r283",
        "r290",
        "r296",
        "r297"
      ],
      {
        "scope": "A suitable action-independent baseline can lower the variance of the score-function update. The expected gradient stays the same."
      }
    ],
    [
      "rl-gaussian-policy",
      "uses",
      "rl-action-log-probability-gradient",
      "description",
      [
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
        "r548",
        "r549",
        "r550",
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
        "r577"
      ],
      {
        "scope": "The density is normalized over continuous actions and does not give the probability of an exact single action."
      }
    ],
    [
      "rl-policy-gradient-theorem",
      "has_value",
      {
        "value": "∇J(θ) ∝ Σ_s μ(s)Σₐ q_π(s,a)∇π(a∣s,θ)",
        "datatype": "math"
      },
      "definition",
      [
        "r169",
        "r170",
        "r171",
        "r172",
        "r173",
        "r174",
        "r175",
        "r176",
        "r177",
        "r178"
      ],
      {
        "equation": "13.5",
        "scope": "Episodic theorem. The factor is average episode length when μ is normalized; the continuing average-reward expression has unit factor."
      }
    ],
    [
      "rl-all-actions-policy-gradient",
      "has_value",
      {
        "value": "θₜ₊₁=θₜ+αΣₐ q̂(Sₜ,a,w)∇π(a∣Sₜ,θₜ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r198",
        "r199",
        "r200"
      ],
      {
        "equations": "13.6 and 13.7"
      }
    ],
    [
      "rl-action-log-probability-gradient",
      "has_value",
      {
        "value": "∇ ln π(a∣s,θ)=x(s,a)−Σ_b π(b∣s,θ)x(s,b)",
        "datatype": "math"
      },
      "definition",
      [
        "r264",
        "r265",
        "r266",
        "r267",
        "r268",
        "r269",
        "r270"
      ],
      {
        "equation": "13.9",
        "condition": "Linear preferences with softmax."
      }
    ],
    [
      "rl-policy-gradient-theorem",
      "has_value",
      {
        "value": "∇J(θ) ∝ Σ_s μ(s)Σₐ[q_π(s,a)−b(s)]∇π(a∣s,θ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r289"
      ],
      {
        "equation": "13.10",
        "reason": "Σₐb(s)∇π(a∣s,θ)=b(s)∇1=0."
      }
    ],
    [
      "reinforce-with-baseline",
      "has_value",
      {
        "value": "θₜ₊₁=θₜ+α[Gₜ−b(Sₜ)]∇ ln π(Aₜ∣Sₜ,θₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r290",
        "r291",
        "r292",
        "r293",
        "r294",
        "r295",
        "r296",
        "r297"
      ],
      {
        "equation": "13.11"
      }
    ],
    [
      "rl-one-step-actor-critic",
      "has_value",
      {
        "value": "θₜ₊₁=θₜ+α[Gₜ:ₜ₊₁−v̂(Sₜ,w)]∇ ln π(Aₜ∣Sₜ,θₜ)=θₜ+αδₜ∇ ln π(Aₜ∣Sₜ,θₜ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r350"
      ],
      {
        "equations": "13.12–13.14"
      }
    ],
    [
      "rl-gaussian-policy",
      "has_value",
      {
        "value": "π(a∣s,θ)=[σ(s,θ)√(2π)]⁻¹ exp[−(a−μ(s,θ))²/(2σ(s,θ)²)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r548",
        "r549",
        "r550",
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
        "r576"
      ],
      {
        "equations": "13.18 and 13.19"
      }
    ],
    [
      "rl-policy-gradient-theorem",
      "has_part",
      "rl-episodic-policy-gradient-proof",
      "description",
      [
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
        "r167"
      ]
    ],
    [
      "rl-policy-gradient-theorem",
      "has_part",
      "rl-continuing-policy-gradient-proof",
      "description",
      [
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
        "r493"
      ]
    ],
    [
      "rl-episodic-policy-gradient-proof",
      "uses",
      "bellman-policy-equation",
      "description",
      [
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
        "r121"
      ],
      {
        "mechanism": "Differentiate v_π as a policy-weighted q_π sum, then apply the product rule and differentiate successor values through the transition model."
      }
    ],
    [
      "rl-episodic-policy-gradient-proof",
      "uses",
      "rl-on-policy-episode-occupancy",
      "description",
      [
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
        "r166"
      ],
      {
        "mechanism": "Repeated unrolling makes successor terms weighted by k-step transition probabilities. Their sum is expected occupancy, which normalizes to μ."
      }
    ],
    [
      "rl-continuing-policy-gradient-proof",
      "uses",
      "rl-steady-state-distribution",
      "description",
      [
        "r387",
        "r388",
        "r389",
        "r390",
        "r391",
        "r392",
        "r393",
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
        "r535"
      ],
      {
        "mechanism": "Stationarity equates the successor distribution with μ. Thus the weighted current and next value gradients cancel."
      }
    ],
    [
      "rlbook-short-corridor",
      "has_value",
      {
        "value": 0.59,
        "datatype": "decimal"
      },
      "observation",
      [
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
        "r40",
        "r41",
        "r42",
        "r43"
      ],
      {
        "meaning": "Approximate optimal probability of a right action for shared state features.",
        "state_value": "About −11.6 at start; ε=0.1 right- and left-greedy policies give less than −44 and −82 respectively.",
        "dynamics": "Three nonterminal states; left/right reversed in the middle, substep reward −1."
      }
    ],
    [
      "rl-softmax-policy-parameterization",
      "compares",
      "epsilon-greedy",
      "description",
      [
        "r21",
        "r24",
        "r25",
        "r45",
        "r46",
        "r50"
      ],
      {
        "scope": "Learned preferences can approach determinism or learn a specific stochastic mix; fixed ε soaks up probability and argmax switches can be discontinuous."
      }
    ],
    [
      "rl-short-corridor-reinforce-comparison",
      "compares",
      "reinforce-with-baseline",
      "observation",
      [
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
        "r332"
      ],
      {
        "measurement": "Episode return averaged across 100 runs, with good step sizes as plotted."
      }
    ],
    [
      "rl-short-corridor-reinforce-comparison",
      "compares",
      "reinforce",
      "observation",
      [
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
        "r261"
      ]
    ],
    [
      "rl-softmax-policy-parameterization",
      "has_value",
      {
        "value": "π(a∣s,θ)=exp h(s,a,θ) / Σ_b exp h(s,b,θ); h(s,a,θ)=θᵀx(s,a) in the linear example",
        "datatype": "math"
      },
      "definition",
      [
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
        "equations": "13.2 and 13.3"
      }
    ],
    [
      "rl-policy-gradient",
      "has_value",
      {
        "value": "J(θ)=v_{π_θ}(s₀) in the episodic case",
        "datatype": "math"
      },
      "definition",
      [
        "r49",
        "r50",
        "r51",
        "r52",
        "r53",
        "r54",
        "r55"
      ],
      {
        "equation": "13.4",
        "condition": "The proof uses a fixed initial state and undiscounted episodic values."
      }
    ],
    [
      "rl-episodic-policy-gradient-proof",
      "has_value",
      {
        "value": "∇v_π(s)=Σₐ[q_π(s,a)∇π(a∣s)+π(a∣s)Σ_s′p(s′∣s,a)∇v_π(s′)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r111"
      ],
      {
        "scope": "Undiscounted episodic proof"
      }
    ],
    [
      "rl-continuing-policy-gradient-proof",
      "has_value",
      {
        "value": "∇r(θ)=Σₐ[q_π(s,a)∇π(a∣s)+π(a∣s)Σ_s′p(s′∣s,a)∇v_π(s′)]−∇v_π(s)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r492"
      ],
      {
        "condition": "q_π and v_π represent differential values as in equation 13.17."
      }
    ],
    [
      "rl-policy-gradient",
      "uses",
      "gradient-bandit",
      "description",
      [
        "r08"
      ],
      {
        "connection": "The bandit method develops analogous gradient steps before the MDP treatment."
      }
    ],
    [
      "rl-continuing-policy-gradient",
      "uses",
      "rl-policy-gradient",
      "description",
      [
        "r11"
      ],
      {
        "objective": "Continuing average reward rate as in Chapter 10."
      }
    ],
    [
      "reinforce",
      "has_constraint",
      {
        "value": "Standard diminishing-step conditions support convergence to a local optimum; Monte Carlo updates can have high variance.",
        "datatype": "text"
      },
      "description",
      [
        "r263"
      ]
    ],
    [
      "rl-policy-gradient",
      "compares",
      "q-learning",
      "description",
      [
        "r616",
        "r617",
        "r618",
        "r619",
        "r620"
      ],
      {
        "scope": "Direct policy parameterization can express stochastic or continuous actions, and the gradient theorem does not require differentiating visitation. Baselines can reduce variance; critic methods can trade some bias for convenient and lower-variance updates."
      }
    ],
    [
      "rl-policy-gradient",
      "has_value",
      {
        "value": "Sutton, McAllester, Singh and Mansour 2000",
        "datatype": "text"
      },
      "reported",
      [
        "r622",
        "r623",
        "r626",
        "r627",
        "r628"
      ],
      {
        "scope": "Terminology and principal treatment; the history also notes early antecedents, natural and deterministic gradients, off-policy gradients, entropy regularization, and Thomas's (2014) discount factor observation."
      }
    ],
    [
      "rlbook-short-corridor",
      "has_value",
      {
        "value": "Developed with Eric Graves",
        "datatype": "text"
      },
      "reported",
      [
        "r629"
      ]
    ],
    [
      "rl-policy-gradient-theorem",
      "has_value",
      {
        "value": "Marbach and Tsitsiklis 1998 and 2001; Sutton et al. 2000",
        "datatype": "text"
      },
      "reported",
      [
        "r630"
      ],
      {
        "scope": "Independent early derivations; similar expressions and follow-on proofs are cited."
      }
    ],
    [
      "reinforce",
      "has_value",
      {
        "value": "Williams 1987 and 1992",
        "datatype": "text"
      },
      "reported",
      [
        "r631",
        "r632"
      ],
      {
        "scope": "Attribution and convergence work by Phansalkar and Thathachar (1995) for modified algorithms."
      }
    ],
    [
      "rl-all-actions-policy-gradient",
      "has_value",
      {
        "value": "Expected policy gradients; mean actor critic",
        "datatype": "text"
      },
      "reported",
      [
        "r633"
      ],
      {
        "scope": "Related methods developed from an early circulated proposal by Sutton, Singh and McAllester."
      }
    ],
    [
      "rl-state-dependent-policy-baseline",
      "has_value",
      {
        "value": "Williams 1987 and 1992",
        "datatype": "text"
      },
      "reported",
      [
        "r634"
      ],
      {
        "scope": "The chapter cites later optimal-baseline analyses and work arguing for corrected action-dependent baselines."
      }
    ],
    [
      "actor-critic",
      "has_value",
      {
        "value": "Witten 1977; Barto, Sutton and Anderson 1983; Sutton 1984",
        "datatype": "text"
      },
      "reported",
      [
        "r635"
      ],
      {
        "scope": "Early algorithms. The book’s presentation draws on Degris, White and Sutton 2012."
      }
    ],
    [
      "rl-gaussian-policy",
      "has_value",
      {
        "value": "Williams 1987 and 1992",
        "datatype": "text"
      },
      "reported",
      [
        "r636"
      ],
      {
        "scope": "Early treatment of continuous actions credited by the book; the source separately records the plot's attribution."
      }
    ],
    [
      "rl-policy-gradient",
      "has_value",
      {
        "value": "θₜ₊₁=θₜ+α ĝ(θₜ), with E[ĝ(θₜ)] approximating ∇J(θₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r03",
        "r04",
        "r05",
        "r06",
        "r07",
        "r09"
      ],
      {
        "equation": "13.1",
        "notation": "θ for policy parameters; w for an optional value approximator."
      }
    ],
    [
      "rlbook-policy-gradient-exercises",
      "addresses",
      "rl-policy-gradient",
      "description",
      [
        "r47",
        "r243",
        "r588",
        "r603"
      ]
    ],
    [
      "rlbook-policy-gradient-exercises",
      "has_value",
      {
        "value": "Derive the exact right-action probability that optimizes the short corridor.",
        "datatype": "text"
      },
      "description",
      [
        "r47",
        "r48"
      ],
      {
        "exercise": "13.1"
      }
    ],
    [
      "rlbook-policy-gradient-exercises",
      "has_value",
      {
        "value": "Extend occupancy, the theorem, the proof and REINFORCE derivation to discounted episodic updates with γᵗ.",
        "datatype": "text"
      },
      "description",
      [
        "r243"
      ],
      {
        "exercise": "13.2"
      }
    ],
    [
      "rlbook-policy-gradient-exercises",
      "has_value",
      {
        "value": "Derive Gaussian score components: [(a−μ)/σ²]x_μ and [((a−μ)²/σ²)−1]x_σ.",
        "datatype": "text"
      },
      "description",
      [
        "r588",
        "r589",
        "r590",
        "r591",
        "r592",
        "r593",
        "r594",
        "r595",
        "r596",
        "r597",
        "r598",
        "r599",
        "r600",
        "r601",
        "r602",
        "r613"
      ],
      {
        "exercise": "13.4"
      }
    ],
    [
      "rlbook-policy-gradient-exercises",
      "has_value",
      {
        "value": "Show a two-action softmax with linear preference difference yields a logistic Bernoulli policy; derive its REINFORCE update and action score using f′=f(1−f).",
        "datatype": "text"
      },
      "description",
      [
        "r603",
        "r604",
        "r605",
        "r606",
        "r607",
        "r608",
        "r609",
        "r610",
        "r611",
        "r612",
        "r613"
      ],
      {
        "exercise": "13.5"
      }
    ],
    [
      "rl-one-step-actor-critic",
      "has_part",
      "rl-critic",
      "illustration",
      [
        "r334",
        "r349",
        "r351"
      ],
      {
        "scope": "Box or equation styling on the anchored page comes with the derivation."
      }
    ],
    [
      "rl-trace-actor-critic",
      "uses",
      "rl-average-reward",
      "definition",
      [
        "r394",
        "r395",
        "r396",
        "r397",
        "r398",
        "r399",
        "r400",
        "r401",
        "r402"
      ],
      {
        "scope": "The continuing algorithm box uses average reward and separate traces."
      }
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Chapter, subsection or historical-notes heading."
    ],
    "r10": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r22": [
      "metadata",
      "The rendered graphic parts are ruled typography and equation strokes. The semantic equations are covered by their text blocks."
    ],
    "r23": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r44": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r56": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r57": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r168": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r179": [
      "navigation",
      "Chapter, subsection or historical-notes heading."
    ],
    "r201": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r202": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r204": [
      "metadata",
      "Continuation of the preceding line identifying the sampled action at time t. Covered by the single-action REINFORCE claim."
    ],
    "r233": [
      "metadata",
      "The rendered graphic parts are ruled typography and equation strokes. The semantic equations are covered by their text blocks."
    ],
    "r234": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r262": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r298": [
      "metadata",
      "The rendered graphic parts are ruled typography and equation strokes. The semantic equations are covered by their text blocks."
    ],
    "r299": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r331": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r352": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r366": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r403": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r494": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r578": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r614": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r615": [
      "navigation",
      "Chapter, subsection or historical-notes heading."
    ],
    "r621": [
      "navigation",
      "Chapter, subsection or historical-notes heading."
    ],
    "r624": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r625": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r637": [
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
  "raw_sha256": "f062cd931e7fd0ca09e2f65c7e60ace4833521cf0b906351e9c117b53f970612",
  "summary_sha256": "46d29801619588a6e7718ef23bff4b33c70c78a3cb8588abd22b4bc0c9cfd5a2"
}
-->
