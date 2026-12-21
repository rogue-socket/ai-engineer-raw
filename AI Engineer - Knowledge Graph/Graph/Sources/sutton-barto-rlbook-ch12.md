---
type: kg-source
kg_id: sutton-barto-rlbook-ch12
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: 0b391ff9491b4d56e6fd6cf5cd5ec645b8bf0e28257869ee4beec8c5159a47df
summary_sha256: 48bc488890ec35095b22fd7851e5680b257f57c6f2a54e576a98fc663c144967
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/value-estimation", "topic/rl-function-approximation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Eligibility Traces (PDF 309–342)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH12 Eligibility Traces|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF pages 309–342]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-traces|Sutton and Barto Chapter 12 on eligibility traces]] · description · [[#Evidence r01|r01]] [[#Evidence r03|r03]] ^a-961776fea48d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-traces|Sutton and Barto Chapter 12 on eligibility traces]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] ^a-457b22932ab8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence r21|r21]] [[#Evidence r24|r24]] [[#Evidence r32|r32]] [[#Evidence r51|r51]] ^a-a17b9c0e744c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · condition = In the episodic case with λ=1 only the full return survives. · [[#Evidence r51|r51]] [[#Evidence r69|r69]] ^a-cfb493cbd878
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · definition · [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] ^a-5c1bcda91272
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] · observation · scope = The reported 19-state random-walk comparison with n-step methods. · [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r120|r120]] ^a-8ee6da40bf60
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] ^a-d83c3a16767b
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-accumulating-trace|Accumulating trace]] · definition · [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r145|r145]] [[#Evidence r153|r153]] ^a-166a37e51c96
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · definition · [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] ^a-8909ec86f9c0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-accumulating-trace|Accumulating trace]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] ^a-805e512be6be
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · description · condition = λ = 0 · [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] ^a-3946a580df28
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **has constraint** On-policy linear convergence under appropriate step-size conditions · description · [[#Evidence r205|r205]] [[#Evidence r208|r208]] ^a-e56fe5bee972
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · definition · [[#Evidence r217|r217]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r244|r244]] ^a-1e45af3be4d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] · definition · mechanism = Redo updates from the episode's initial weights whenever the data horizon advances. · [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r280|r280]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] ^a-efba4773edac
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-td-lambda|True online TD(λ)]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] · description · scope = Exact sequence of weights for linear function approximation, with O(d) per-step computation. · [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r421|r421]] ^a-449de94f53a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-td-lambda|True online TD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] · definition · [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] ^a-2f70702dfe32
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · [[#Evidence r432|r432]] ^a-1cceeb2f8765
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-replacing-trace|Replacing trace]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · [[#Evidence r435|r435]] [[#Evidence r438|r438]] ^a-87946d7b34fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = Precompute auxiliary vectors while collecting the episode, then apply the update when the return is observed. · [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r482|r482]] [[#Evidence r520|r520]] ^a-81273a8945b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa|Sarsa]] · definition · [[#Evidence r521|r521]] [[#Evidence r522|r522]] [[#Evidence r525|r525]] [[#Evidence r561|r561]] [[#Evidence r562|r562]] [[#Evidence r587|r587]] ^a-a01762b0b9c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] · observation · [[#Evidence r596|r596]] [[#Evidence r635|r635]] ^a-8152d13f3461
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-sarsa-lambda|True online Sarsa(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] · definition · [[#Evidence r597|r597]] [[#Evidence r636|r636]] [[#Evidence r661|r661]] ^a-be3cb1b2d700
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-sarsa-lambda|True online Sarsa(λ)]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] · observation · [[#Evidence r636|r636]] [[#Evidence r657|r657]] ^a-c351cc309b3a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-discount|State-dependent discounting]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-discount-factor|Discount factor]] · definition · scope = Transition-specific factors encode termination by zero. · [[#Evidence r673|r673]] [[#Evidence r675|r675]] [[#Evidence r691|r691]] ^a-0422acb82a52
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-bootstrap-depth|Variable λ]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · definition · scope = Changes the solution method, while discounting can change what return is being predicted. · [[#Evidence r692|r692]] [[#Evidence r701|r701]] ^a-c730bfdea067
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] · description · scope = Off-policy state- and action-value trace variants with importance sampling; variance limits remain. · [[#Evidence r730|r730]] [[#Evidence r731|r731]] [[#Evidence r744|r744]] [[#Evidence r857|r857]] [[#Evidence r858|r858]] [[#Evidence r896|r896]] [[#Evidence r898|r898]] [[#Evidence r905|r905]] [[#Evidence r906|r906]] [[#Evidence r907|r907]] ^a-16223f18b4ef
- [[AI Engineer - Knowledge Graph/Graph/Entities/watkins-q-lambda|Watkins’s Q(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/q-learning|Q-learning]] · definition · [[#Evidence r909|r909]] [[#Evidence r910|r910]] [[#Evidence r911|r911]] [[#Evidence r935|r935]] ^a-4b86934d0b56
- [[AI Engineer - Knowledge Graph/Graph/Entities/watkins-q-lambda|Watkins’s Q(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · definition · termination = Trace ends when a nongreedy action is taken or when the episode ends. · [[#Evidence r935|r935]] ^a-9c67e927932a
- [[AI Engineer - Knowledge Graph/Graph/Entities/tree-backup-lambda|Tree Backup(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-tree-backup|n-step tree backup]] · description · scope = λ-return extension with branches weighted by target-policy probabilities. · [[#Evidence r936|r936]] [[#Evidence r987|r987]] [[#Evidence r988|r988]] ^a-91b0305913f8
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd-lambda|GTD(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] · definition · [[#Evidence r990|r990]] [[#Evidence r991|r991]] [[#Evidence r992|r992]] ^a-aff354c61a9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gq-lambda|GQ(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] · definition · [[#Evidence r1014|r1014]] [[#Evidence r1171|r1171]] ^a-f592000dcf33
- [[AI Engineer - Knowledge Graph/Graph/Entities/htd-lambda|HTD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gtd-lambda|GTD(λ)]] · definition · [[#Evidence r1034|r1034]] [[#Evidence r1062|r1062]] ^a-3db726a84e9b
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td-lambda|Emphatic TD(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] · definition · [[#Evidence r1067|r1067]] [[#Evidence r1075|r1075]] [[#Evidence r1076|r1076]] [[#Evidence r1077|r1077]] [[#Evidence r1078|r1078]] ^a-9c0d1f0dfca5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **has value** Gₜ^λ = (1−λ) Σ_{n=1}^{T−t−1} λⁿ⁻¹Gₜ:ₜ₊ₙ + λ^(T−t−1)Gₜ · definition · equation = 12.3 · scope = Finite episode ending at T · [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] ^a-7b50e144f896
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-accumulating-trace|Accumulating trace]] **has value** z₋₁=0; zₜ=γλzₜ₋₁+∇v̂(Sₜ,wₜ) · definition · equation = 12.5 · [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] ^a-b1e5d4684589
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **has value** δₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · equations = 12.6 and 12.7 · [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] ^a-63581e65dad2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] **has value** zₜ=γλzₜ₋₁+(1−αγλzₜ₋₁ᵀxₜ)xₜ · definition · equation = 12.11 · [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] ^a-3d3ce706a943
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-td-lambda|True online TD(λ)]] **has value** wₜ₊₁=wₜ+αδₜzₜ+α(wₜᵀxₜ−wₜ₋₁ᵀxₜ)(zₜ−xₜ) · definition · [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] ^a-270bc55a035a
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td-lambda|Emphatic TD(λ)]] **has value** Mₜ=λₜIₜ+(1−λₜ)Fₜ; Fₜ=ρₜ₋₁γₜFₜ₋₁+Iₜ · definition · initial = F₀=I₀ · [[#Evidence r1067|r1067]] [[#Evidence r1068|r1068]] [[#Evidence r1069|r1069]] [[#Evidence r1070|r1070]] [[#Evidence r1071|r1071]] [[#Evidence r1072|r1072]] [[#Evidence r1073|r1073]] [[#Evidence r1074|r1074]] [[#Evidence r1075|r1075]] [[#Evidence r1076|r1076]] [[#Evidence r1077|r1077]] [[#Evidence r1078|r1078]] ^a-145928e821bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-trace-random-walk-comparison|TD(λ) and offline λ-return random walk comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] · observation · metric = RMS error at episode end across the first ten episodes. · observation = Near-identical below the optimal step size; TD(λ) had higher error at large α. · [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r215|r215]] ^a-b72c3b0fa8c0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-trace-random-walk-comparison|TD(λ) and offline λ-return random walk comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] · observation · [[#Evidence r204|r204]] ^a-7a18d126c963
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-trace-random-walk-comparison|TD(λ) and offline λ-return random walk comparison]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] · observation · [[#Evidence r204|r204]] ^a-02fb83e26755
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-td-lambda|Truncated TD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] · definition · timing = The first n−1 steps have no update. Finish the delayed updates after termination. · complexity = Efficient per-step computation independent of n, with memory that does depend on n. · [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r243|r243]] [[#Evidence r244|r244]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] [[#Evidence r245|r245]] ^a-8da83704c59f
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **has value** VE(w_∞) ≤ [(1−γλ)/(1−γ)] min_w VE(w) · definition · equation = 12.8 · scope = On-policy linear function approximation, continuing discounted case, and usual step-size conditions. · [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] ^a-ffa2b2424a09
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] **has value** Gₜ:ₕ^λ=(1−λ)Σ_{n=1}^{h−t−1}λⁿ⁻¹Gₜ:ₜ₊ₙ + λ^(h−t−1)Gₜ:ₕ · definition · equation = 12.9 · domain = 0 ≤ t < h ≤ T · [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] ^a-707b2e8edf7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-td-lambda|Truncated TD(λ)]] **has value** wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ^λ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁) · definition · [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r254|r254]] ^a-279f83e8e7c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-lambda-return|Truncated λ-return]] **has value** Gₜ:ₜ₊ₖ^λ=v̂(Sₜ,wₜ₋₁)+Σ_{i=t}^{t+k−1}(γλ)^(i−t)δ′ᵢ; δ′ₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ₋₁) · definition · equation = 12.10 · [[#Evidence r254|r254]] [[#Evidence r255|r255]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] ^a-91f8393b0574
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-discount|State-dependent discounting]] **has value** Gₜ=Rₜ₊₁+γₜ₊₁Gₜ₊₁=Σ_{k=t}^∞ (∏_{i=t+1}^k γᵢ)Rₖ₊₁ · definition · equation = 12.17 · [[#Evidence r679|r679]] [[#Evidence r680|r680]] [[#Evidence r681|r681]] [[#Evidence r682|r682]] [[#Evidence r683|r683]] [[#Evidence r684|r684]] [[#Evidence r685|r685]] [[#Evidence r686|r686]] [[#Evidence r687|r687]] [[#Evidence r688|r688]] [[#Evidence r689|r689]] [[#Evidence r690|r690]] [[#Evidence r691|r691]] ^a-dfecbd01106f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-bootstrap-depth|Variable λ]] **has value** Gₜ^{λs}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)v̂(Sₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λs}] · definition · equation = 12.18 · scope = State-value bootstrap · [[#Evidence r692|r692]] [[#Evidence r693|r693]] [[#Evidence r694|r694]] [[#Evidence r695|r695]] [[#Evidence r696|r696]] [[#Evidence r697|r697]] [[#Evidence r698|r698]] [[#Evidence r699|r699]] [[#Evidence r700|r700]] [[#Evidence r701|r701]] ^a-d045eea38d2b
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **has value** Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)q̂(Sₜ₊₁,Aₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λa}] · definition · equation = 12.19 · [[#Evidence r702|r702]] [[#Evidence r703|r703]] [[#Evidence r704|r704]] [[#Evidence r705|r705]] [[#Evidence r706|r706]] [[#Evidence r707|r707]] [[#Evidence r708|r708]] [[#Evidence r709|r709]] ^a-46323e882506
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-sarsa|Expected Sarsa]] **has value** Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)V̄ₜ(Sₜ₊₁)+λₜ₊₁Gₜ₊₁^{λa}]; V̄ₜ(s)=Σₐπ(a∣s)q̂(s,a,wₜ) · definition · equations = 12.20 and 12.21 · scope = Expected Sarsa with action-value λ-return · [[#Evidence r710|r710]] [[#Evidence r711|r711]] [[#Evidence r712|r712]] [[#Evidence r713|r713]] [[#Evidence r714|r714]] [[#Evidence r715|r715]] [[#Evidence r716|r716]] [[#Evidence r717|r717]] [[#Evidence r718|r718]] [[#Evidence r719|r719]] [[#Evidence r720|r720]] [[#Evidence r721|r721]] [[#Evidence r722|r722]] [[#Evidence r723|r723]] ^a-52b9f8996128
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-monte-carlo|Dutch-trace Monte Carlo update]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] · definition · scope = Same end-of-episode result as a sequence of linear MC updates with a single terminal reward and no discounting. O(d) time and memory per step. · [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r493|r493]] [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r520|r520]] ^a-06b856dcb07c
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-replacing-trace|Replacing trace]] · definition · scope = Binary features allow choice between adding one to active trace entries and replacing them by one. · [[#Evidence r586|r586]] [[#Evidence r587|r587]] [[#Evidence r588|r588]] [[#Evidence r589|r589]] [[#Evidence r590|r590]] [[#Evidence r591|r591]] [[#Evidence r592|r592]] [[#Evidence r593|r593]] [[#Evidence r598|r598]] ^a-473a67231a5c
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-sarsa-lambda|True online Sarsa(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] · definition · scope = Initialize zero trace and old action value at the start of each episode, and use state–action feature vectors. · [[#Evidence r660|r660]] [[#Evidence r661|r661]] [[#Evidence r662|r662]] [[#Evidence r663|r663]] [[#Evidence r664|r664]] [[#Evidence r665|r665]] [[#Evidence r666|r666]] [[#Evidence r667|r667]] [[#Evidence r668|r668]] [[#Evidence r669|r669]] [[#Evidence r670|r670]] [[#Evidence r671|r671]] [[#Evidence r677|r677]] ^a-9c373861dd8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-state-trace|Off-policy state-value trace]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] · definition · scope = Derive a backward trace from the sum over forward updates. Approximation becomes exact for fixed value weights. · [[#Evidence r730|r730]] [[#Evidence r731|r731]] [[#Evidence r732|r732]] [[#Evidence r733|r733]] [[#Evidence r734|r734]] [[#Evidence r735|r735]] [[#Evidence r736|r736]] [[#Evidence r737|r737]] [[#Evidence r738|r738]] [[#Evidence r739|r739]] [[#Evidence r740|r740]] [[#Evidence r741|r741]] [[#Evidence r742|r742]] [[#Evidence r743|r743]] [[#Evidence r744|r744]] [[#Evidence r745|r745]] [[#Evidence r746|r746]] [[#Evidence r747|r747]] [[#Evidence r748|r748]] [[#Evidence r749|r749]] [[#Evidence r750|r750]] [[#Evidence r751|r751]] [[#Evidence r752|r752]] [[#Evidence r753|r753]] [[#Evidence r754|r754]] [[#Evidence r755|r755]] [[#Evidence r756|r756]] [[#Evidence r757|r757]] [[#Evidence r758|r758]] [[#Evidence r762|r762]] [[#Evidence r763|r763]] [[#Evidence r764|r764]] [[#Evidence r765|r765]] [[#Evidence r766|r766]] [[#Evidence r767|r767]] [[#Evidence r768|r768]] [[#Evidence r769|r769]] [[#Evidence r770|r770]] [[#Evidence r771|r771]] [[#Evidence r772|r772]] [[#Evidence r773|r773]] [[#Evidence r774|r774]] [[#Evidence r775|r775]] [[#Evidence r776|r776]] [[#Evidence r777|r777]] [[#Evidence r778|r778]] [[#Evidence r781|r781]] [[#Evidence r782|r782]] [[#Evidence r783|r783]] [[#Evidence r784|r784]] [[#Evidence r785|r785]] [[#Evidence r786|r786]] [[#Evidence r787|r787]] [[#Evidence r788|r788]] [[#Evidence r789|r789]] [[#Evidence r790|r790]] [[#Evidence r791|r791]] [[#Evidence r792|r792]] [[#Evidence r793|r793]] [[#Evidence r794|r794]] [[#Evidence r795|r795]] [[#Evidence r796|r796]] [[#Evidence r797|r797]] [[#Evidence r798|r798]] [[#Evidence r799|r799]] [[#Evidence r800|r800]] [[#Evidence r801|r801]] [[#Evidence r802|r802]] [[#Evidence r803|r803]] [[#Evidence r804|r804]] [[#Evidence r805|r805]] [[#Evidence r806|r806]] [[#Evidence r807|r807]] [[#Evidence r808|r808]] [[#Evidence r809|r809]] [[#Evidence r810|r810]] [[#Evidence r811|r811]] [[#Evidence r812|r812]] [[#Evidence r813|r813]] [[#Evidence r814|r814]] [[#Evidence r815|r815]] [[#Evidence r816|r816]] [[#Evidence r817|r817]] [[#Evidence r818|r818]] [[#Evidence r819|r819]] [[#Evidence r820|r820]] [[#Evidence r821|r821]] [[#Evidence r822|r822]] [[#Evidence r823|r823]] [[#Evidence r824|r824]] [[#Evidence r825|r825]] [[#Evidence r826|r826]] [[#Evidence r827|r827]] [[#Evidence r828|r828]] [[#Evidence r829|r829]] [[#Evidence r830|r830]] [[#Evidence r831|r831]] [[#Evidence r832|r832]] [[#Evidence r833|r833]] [[#Evidence r834|r834]] [[#Evidence r835|r835]] [[#Evidence r836|r836]] [[#Evidence r837|r837]] [[#Evidence r838|r838]] [[#Evidence r839|r839]] [[#Evidence r840|r840]] [[#Evidence r841|r841]] [[#Evidence r842|r842]] [[#Evidence r843|r843]] [[#Evidence r844|r844]] [[#Evidence r845|r845]] [[#Evidence r846|r846]] [[#Evidence r847|r847]] [[#Evidence r848|r848]] [[#Evidence r849|r849]] [[#Evidence r850|r850]] [[#Evidence r851|r851]] [[#Evidence r852|r852]] [[#Evidence r853|r853]] [[#Evidence r854|r854]] [[#Evidence r855|r855]] [[#Evidence r856|r856]] [[#Evidence r857|r857]] ^a-ba72002236e2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] · definition · scope = Off-policy Expected Sarsa(λ) with approximate action values. · [[#Evidence r861|r861]] [[#Evidence r862|r862]] [[#Evidence r863|r863]] [[#Evidence r864|r864]] [[#Evidence r865|r865]] [[#Evidence r866|r866]] [[#Evidence r867|r867]] [[#Evidence r868|r868]] [[#Evidence r869|r869]] [[#Evidence r870|r870]] [[#Evidence r871|r871]] [[#Evidence r872|r872]] [[#Evidence r873|r873]] [[#Evidence r874|r874]] [[#Evidence r875|r875]] [[#Evidence r876|r876]] [[#Evidence r877|r877]] [[#Evidence r878|r878]] [[#Evidence r879|r879]] [[#Evidence r880|r880]] [[#Evidence r881|r881]] [[#Evidence r882|r882]] [[#Evidence r883|r883]] [[#Evidence r884|r884]] [[#Evidence r885|r885]] [[#Evidence r886|r886]] [[#Evidence r887|r887]] [[#Evidence r888|r888]] [[#Evidence r889|r889]] [[#Evidence r890|r890]] [[#Evidence r891|r891]] [[#Evidence r892|r892]] [[#Evidence r896|r896]] [[#Evidence r897|r897]] [[#Evidence r898|r898]] ^a-e3544e4f7614
- [[AI Engineer - Knowledge Graph/Graph/Entities/watkins-q-lambda|Watkins’s Q(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-target-policy|Target policy]] · description · scope = The greedy policy stops the backup at the first nongreedy action. · [[#Evidence r914|r914]] [[#Evidence r915|r915]] [[#Evidence r916|r916]] [[#Evidence r917|r917]] [[#Evidence r918|r918]] [[#Evidence r919|r919]] [[#Evidence r920|r920]] [[#Evidence r921|r921]] [[#Evidence r922|r922]] [[#Evidence r923|r923]] [[#Evidence r924|r924]] [[#Evidence r925|r925]] [[#Evidence r926|r926]] [[#Evidence r927|r927]] [[#Evidence r928|r928]] [[#Evidence r929|r929]] [[#Evidence r930|r930]] [[#Evidence r931|r931]] [[#Evidence r932|r932]] [[#Evidence r933|r933]] [[#Evidence r934|r934]] [[#Evidence r935|r935]] [[#Evidence r967|r967]] ^a-c12ac70d10db
- [[AI Engineer - Knowledge Graph/Graph/Entities/tree-backup-lambda|Tree Backup(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-target-policy|Target policy]] · description · scope = Multiply by target action probability rather than by a ratio. Function approximation can still produce instability. · [[#Evidence r936|r936]] [[#Evidence r937|r937]] [[#Evidence r938|r938]] [[#Evidence r939|r939]] [[#Evidence r940|r940]] [[#Evidence r941|r941]] [[#Evidence r942|r942]] [[#Evidence r943|r943]] [[#Evidence r944|r944]] [[#Evidence r945|r945]] [[#Evidence r946|r946]] [[#Evidence r947|r947]] [[#Evidence r948|r948]] [[#Evidence r949|r949]] [[#Evidence r950|r950]] [[#Evidence r951|r951]] [[#Evidence r952|r952]] [[#Evidence r953|r953]] [[#Evidence r954|r954]] [[#Evidence r955|r955]] [[#Evidence r956|r956]] [[#Evidence r957|r957]] [[#Evidence r958|r958]] [[#Evidence r959|r959]] [[#Evidence r960|r960]] [[#Evidence r961|r961]] [[#Evidence r962|r962]] [[#Evidence r963|r963]] [[#Evidence r964|r964]] [[#Evidence r965|r965]] [[#Evidence r966|r966]] [[#Evidence r969|r969]] [[#Evidence r970|r970]] [[#Evidence r971|r971]] [[#Evidence r972|r972]] [[#Evidence r973|r973]] [[#Evidence r974|r974]] [[#Evidence r975|r975]] [[#Evidence r976|r976]] [[#Evidence r977|r977]] [[#Evidence r978|r978]] [[#Evidence r979|r979]] [[#Evidence r980|r980]] [[#Evidence r981|r981]] [[#Evidence r982|r982]] [[#Evidence r983|r983]] [[#Evidence r984|r984]] [[#Evidence r985|r985]] [[#Evidence r986|r986]] [[#Evidence r987|r987]] [[#Evidence r988|r988]] [[#Evidence r1001|r1001]] ^a-d9c061f76eb5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd-lambda|GTD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-state-trace|Off-policy state-value trace]] · definition · [[#Evidence r990|r990]] [[#Evidence r991|r991]] [[#Evidence r992|r992]] [[#Evidence r993|r993]] [[#Evidence r994|r994]] [[#Evidence r995|r995]] [[#Evidence r996|r996]] [[#Evidence r997|r997]] [[#Evidence r998|r998]] [[#Evidence r999|r999]] [[#Evidence r1000|r1000]] [[#Evidence r1003|r1003]] [[#Evidence r1004|r1004]] [[#Evidence r1005|r1005]] [[#Evidence r1006|r1006]] [[#Evidence r1007|r1007]] [[#Evidence r1008|r1008]] [[#Evidence r1009|r1009]] [[#Evidence r1010|r1010]] [[#Evidence r1011|r1011]] [[#Evidence r1012|r1012]] ^a-49901467dda2
- [[AI Engineer - Knowledge Graph/Graph/Entities/gq-lambda|GQ(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] · definition · scope = Control if the target policy is greedy-biased. · [[#Evidence r1013|r1013]] [[#Evidence r1014|r1014]] [[#Evidence r1015|r1015]] [[#Evidence r1016|r1016]] [[#Evidence r1017|r1017]] [[#Evidence r1018|r1018]] [[#Evidence r1019|r1019]] [[#Evidence r1020|r1020]] [[#Evidence r1021|r1021]] [[#Evidence r1022|r1022]] [[#Evidence r1023|r1023]] [[#Evidence r1024|r1024]] [[#Evidence r1025|r1025]] [[#Evidence r1026|r1026]] [[#Evidence r1027|r1027]] [[#Evidence r1028|r1028]] [[#Evidence r1029|r1029]] [[#Evidence r1030|r1030]] [[#Evidence r1031|r1031]] [[#Evidence r1032|r1032]] [[#Evidence r1033|r1033]] ^a-533fc2515f6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/htd-lambda|HTD(λ)]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] · definition · condition = Identical behavior and target policy imply ratio one and equal traces, so the correction vanishes. · [[#Evidence r1034|r1034]] [[#Evidence r1035|r1035]] [[#Evidence r1036|r1036]] [[#Evidence r1037|r1037]] [[#Evidence r1038|r1038]] [[#Evidence r1039|r1039]] [[#Evidence r1040|r1040]] [[#Evidence r1041|r1041]] [[#Evidence r1042|r1042]] [[#Evidence r1043|r1043]] [[#Evidence r1044|r1044]] [[#Evidence r1045|r1045]] [[#Evidence r1046|r1046]] [[#Evidence r1047|r1047]] [[#Evidence r1048|r1048]] [[#Evidence r1049|r1049]] [[#Evidence r1050|r1050]] [[#Evidence r1051|r1051]] [[#Evidence r1052|r1052]] [[#Evidence r1053|r1053]] [[#Evidence r1054|r1054]] [[#Evidence r1055|r1055]] [[#Evidence r1056|r1056]] [[#Evidence r1057|r1057]] [[#Evidence r1058|r1058]] [[#Evidence r1059|r1059]] [[#Evidence r1060|r1060]] [[#Evidence r1061|r1061]] [[#Evidence r1062|r1062]] ^a-79687e5954ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td-lambda|Emphatic TD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-follow-on-emphasis|Follow-on emphasis]] · definition · scope = Can guarantee linear convergence with state-dependent λ under appropriate assumptions, at a cost of high variance. · [[#Evidence r1063|r1063]] [[#Evidence r1066|r1066]] [[#Evidence r1067|r1067]] [[#Evidence r1068|r1068]] [[#Evidence r1069|r1069]] [[#Evidence r1070|r1070]] [[#Evidence r1071|r1071]] [[#Evidence r1072|r1072]] [[#Evidence r1073|r1073]] [[#Evidence r1074|r1074]] [[#Evidence r1075|r1075]] [[#Evidence r1076|r1076]] [[#Evidence r1077|r1077]] [[#Evidence r1078|r1078]] ^a-64d0655e017c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] **has constraint** A serial implementation can usually keep only nonnegligible traces for recently visited tabular states. · description · scope = Truncating small traces gives an approximation; ratios and slow trace decay affect the cost. · [[#Evidence r1079|r1079]] [[#Evidence r1080|r1080]] [[#Evidence r1081|r1081]] [[#Evidence r1082|r1082]] ^a-389d27cbef2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-decay-comparison|Trace decay across four test problems]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-bootstrap-depth|Variable λ]] · observation · measures = Steps per episode in Mountain Car, cost per episode in Puddle World, RMS value error in random walk, failures per 100,000 steps in cart and pole. · result = Intermediate λ generally gave the best performance in the four reported comparisons. · [[#Evidence r1092|r1092]] [[#Evidence r1093|r1093]] [[#Evidence r1094|r1094]] [[#Evidence r1095|r1095]] [[#Evidence r1096|r1096]] [[#Evidence r1097|r1097]] [[#Evidence r1098|r1098]] [[#Evidence r1099|r1099]] [[#Evidence r1100|r1100]] [[#Evidence r1101|r1101]] [[#Evidence r1102|r1102]] [[#Evidence r1103|r1103]] [[#Evidence r1104|r1104]] [[#Evidence r1105|r1105]] [[#Evidence r1106|r1106]] [[#Evidence r1107|r1107]] [[#Evidence r1108|r1108]] [[#Evidence r1109|r1109]] [[#Evidence r1110|r1110]] [[#Evidence r1111|r1111]] [[#Evidence r1112|r1112]] [[#Evidence r1113|r1113]] [[#Evidence r1114|r1114]] [[#Evidence r1115|r1115]] [[#Evidence r1116|r1116]] [[#Evidence r1117|r1117]] [[#Evidence r1118|r1118]] [[#Evidence r1119|r1119]] [[#Evidence r1120|r1120]] [[#Evidence r1121|r1121]] [[#Evidence r1122|r1122]] [[#Evidence r1123|r1123]] [[#Evidence r1124|r1124]] [[#Evidence r1125|r1125]] [[#Evidence r1126|r1126]] [[#Evidence r1127|r1127]] [[#Evidence r1128|r1128]] [[#Evidence r1129|r1129]] [[#Evidence r1130|r1130]] [[#Evidence r1131|r1131]] [[#Evidence r1132|r1132]] [[#Evidence r1133|r1133]] [[#Evidence r1134|r1134]] [[#Evidence r1135|r1135]] [[#Evidence r1136|r1136]] [[#Evidence r1137|r1137]] [[#Evidence r1138|r1138]] [[#Evidence r1139|r1139]] [[#Evidence r1140|r1140]] [[#Evidence r1141|r1141]] [[#Evidence r1142|r1142]] [[#Evidence r1143|r1143]] [[#Evidence r1144|r1144]] [[#Evidence r1145|r1145]] [[#Evidence r1146|r1146]] ^a-7a808b3db848
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-replacing-trace|Replacing trace]] **has value** zᵢ,ₜ=1 if xᵢ,ₜ=1, otherwise γλzᵢ,ₜ₋₁ · definition · equation = 12.12 · condition = Binary features or tabular state representation. · [[#Evidence r435|r435]] [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] ^a-dba7bbbd3e2a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-monte-carlo|Dutch-trace Monte Carlo update]] **has value** Fₜ=I−αxₜxₜᵀ; zₜ=Fₜzₜ₋₁+xₜ; aₜ=Fₜaₜ₋₁; w_T=a_{T−1}+αGz_{T−1} · definition · equations = 12.13–12.14 · initialization = z₀=x₀, a₀=w₀ as stated in the following derivation. · [[#Evidence r441|r441]] [[#Evidence r442|r442]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] [[#Evidence r458|r458]] [[#Evidence r459|r459]] [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r470|r470]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] [[#Evidence r492|r492]] [[#Evidence r493|r493]] [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r509|r509]] [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r520|r520]] ^a-d2786f7618fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **has value** δₜ=Rₜ₊₁+γq̂(Sₜ₊₁,Aₜ₊₁,wₜ)−q̂(Sₜ,Aₜ,wₜ); zₜ=γλzₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · equations = 12.15 and 12.16 plus the backward trace · [[#Evidence r521|r521]] [[#Evidence r522|r522]] [[#Evidence r523|r523]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] [[#Evidence r527|r527]] [[#Evidence r528|r528]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r531|r531]] [[#Evidence r532|r532]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] [[#Evidence r535|r535]] [[#Evidence r536|r536]] [[#Evidence r537|r537]] [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] ^a-04e751f37ebf
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-state-trace|Off-policy state-value trace]] **has value** Gₜ^{λs}=ρₜ(Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)v̂(Sₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λs}])+(1−ρₜ)v̂(Sₜ,wₜ) · definition · equation = 12.22 · [[#Evidence r730|r730]] [[#Evidence r731|r731]] [[#Evidence r732|r732]] [[#Evidence r733|r733]] [[#Evidence r734|r734]] [[#Evidence r735|r735]] [[#Evidence r736|r736]] [[#Evidence r737|r737]] [[#Evidence r738|r738]] [[#Evidence r739|r739]] [[#Evidence r740|r740]] [[#Evidence r741|r741]] [[#Evidence r742|r742]] [[#Evidence r743|r743]] [[#Evidence r744|r744]] ^a-aaf0ae4b8d6c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-state-trace|Off-policy state-value trace]] **has value** δₜˢ=Rₜ₊₁+γₜ₊₁v̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); zₜ=ρₜ[γₜλₜzₜ₋₁+∇v̂(Sₜ,wₜ)] · definition · equations = 12.23 and 12.25 · [[#Evidence r744|r744]] [[#Evidence r745|r745]] [[#Evidence r746|r746]] [[#Evidence r747|r747]] [[#Evidence r748|r748]] [[#Evidence r749|r749]] [[#Evidence r750|r750]] [[#Evidence r751|r751]] [[#Evidence r752|r752]] [[#Evidence r753|r753]] [[#Evidence r754|r754]] [[#Evidence r755|r755]] [[#Evidence r756|r756]] [[#Evidence r757|r757]] [[#Evidence r758|r758]] [[#Evidence r822|r822]] [[#Evidence r823|r823]] [[#Evidence r824|r824]] [[#Evidence r825|r825]] [[#Evidence r826|r826]] [[#Evidence r827|r827]] [[#Evidence r828|r828]] [[#Evidence r829|r829]] [[#Evidence r830|r830]] [[#Evidence r831|r831]] [[#Evidence r832|r832]] [[#Evidence r833|r833]] [[#Evidence r834|r834]] [[#Evidence r835|r835]] [[#Evidence r836|r836]] [[#Evidence r837|r837]] [[#Evidence r838|r838]] [[#Evidence r839|r839]] [[#Evidence r840|r840]] [[#Evidence r841|r841]] [[#Evidence r842|r842]] [[#Evidence r843|r843]] [[#Evidence r844|r844]] [[#Evidence r845|r845]] [[#Evidence r846|r846]] [[#Evidence r847|r847]] [[#Evidence r848|r848]] [[#Evidence r849|r849]] [[#Evidence r850|r850]] [[#Evidence r851|r851]] [[#Evidence r852|r852]] [[#Evidence r853|r853]] [[#Evidence r854|r854]] [[#Evidence r855|r855]] [[#Evidence r856|r856]] [[#Evidence r857|r857]] ^a-ee861e95da21
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] **has value** Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[V̄ₜ(Sₜ₊₁)+λₜ₊₁ρₜ₊₁(Gₜ₊₁^{λa}−q̂(Sₜ₊₁,Aₜ₊₁,wₜ))] · definition · equation = 12.26 · [[#Evidence r861|r861]] [[#Evidence r862|r862]] [[#Evidence r863|r863]] [[#Evidence r864|r864]] [[#Evidence r865|r865]] [[#Evidence r866|r866]] [[#Evidence r867|r867]] [[#Evidence r868|r868]] [[#Evidence r869|r869]] [[#Evidence r870|r870]] [[#Evidence r871|r871]] [[#Evidence r872|r872]] [[#Evidence r873|r873]] [[#Evidence r874|r874]] [[#Evidence r875|r875]] [[#Evidence r876|r876]] [[#Evidence r877|r877]] [[#Evidence r878|r878]] [[#Evidence r879|r879]] ^a-fb5eb3db1450
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] **has value** δₜᵃ=Rₜ₊₁+γₜ₊₁V̄ₜ(Sₜ₊₁)−q̂(Sₜ,Aₜ,wₜ); zₜ=γₜλₜρₜzₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ) · definition · equations = 12.28 and 12.29 · [[#Evidence r880|r880]] [[#Evidence r881|r881]] [[#Evidence r882|r882]] [[#Evidence r883|r883]] [[#Evidence r884|r884]] [[#Evidence r885|r885]] [[#Evidence r886|r886]] [[#Evidence r887|r887]] [[#Evidence r888|r888]] [[#Evidence r889|r889]] [[#Evidence r890|r890]] [[#Evidence r891|r891]] [[#Evidence r892|r892]] [[#Evidence r896|r896]] [[#Evidence r897|r897]] [[#Evidence r898|r898]] ^a-f8e97f88b0e0
- [[AI Engineer - Knowledge Graph/Graph/Entities/tree-backup-lambda|Tree Backup(λ)]] **has value** zₜ=γₜλₜπ(Aₜ∣Sₜ)zₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ) · definition · condition = Use the expectation-based TD error and the usual weight update. · [[#Evidence r936|r936]] [[#Evidence r937|r937]] [[#Evidence r938|r938]] [[#Evidence r939|r939]] [[#Evidence r940|r940]] [[#Evidence r941|r941]] [[#Evidence r942|r942]] [[#Evidence r943|r943]] [[#Evidence r944|r944]] [[#Evidence r945|r945]] [[#Evidence r946|r946]] [[#Evidence r947|r947]] [[#Evidence r948|r948]] [[#Evidence r949|r949]] [[#Evidence r950|r950]] [[#Evidence r951|r951]] [[#Evidence r952|r952]] [[#Evidence r953|r953]] [[#Evidence r954|r954]] [[#Evidence r955|r955]] [[#Evidence r956|r956]] [[#Evidence r957|r957]] [[#Evidence r958|r958]] [[#Evidence r959|r959]] [[#Evidence r960|r960]] [[#Evidence r961|r961]] [[#Evidence r962|r962]] [[#Evidence r963|r963]] [[#Evidence r964|r964]] [[#Evidence r965|r965]] [[#Evidence r966|r966]] [[#Evidence r988|r988]] ^a-f522fa589a10
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd-lambda|GTD(λ)]] **has value** wₜ₊₁=wₜ+αδₜˢzₜ−αγₜ₊₁(1−λₜ₊₁)(zₜᵀvₜ)xₜ₊₁; vₜ₊₁=vₜ+βδₜˢzₜ−β(vₜᵀxₜ)xₜ · definition · equation = Primary update and auxiliary 12.30 · [[#Evidence r990|r990]] [[#Evidence r991|r991]] [[#Evidence r992|r992]] [[#Evidence r993|r993]] [[#Evidence r994|r994]] [[#Evidence r995|r995]] [[#Evidence r996|r996]] [[#Evidence r997|r997]] [[#Evidence r998|r998]] [[#Evidence r999|r999]] [[#Evidence r1000|r1000]] [[#Evidence r1003|r1003]] [[#Evidence r1004|r1004]] [[#Evidence r1005|r1005]] [[#Evidence r1006|r1006]] [[#Evidence r1007|r1007]] [[#Evidence r1008|r1008]] [[#Evidence r1009|r1009]] [[#Evidence r1010|r1010]] [[#Evidence r1011|r1011]] [[#Evidence r1012|r1012]] ^a-200895bd10b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/gq-lambda|GQ(λ)]] **has value** wₜ₊₁=wₜ+αδₜᵃzₜ−αγₜ₊₁(1−λₜ₊₁)(zₜᵀvₜ)x̄ₜ₊₁; x̄ₜ=Σₐπ(a∣Sₜ)x(Sₜ,a) · definition · secondary = Use the same form as equation 12.30 with the action-value TD error. · [[#Evidence r1013|r1013]] [[#Evidence r1014|r1014]] [[#Evidence r1015|r1015]] [[#Evidence r1016|r1016]] [[#Evidence r1017|r1017]] [[#Evidence r1018|r1018]] [[#Evidence r1019|r1019]] [[#Evidence r1020|r1020]] [[#Evidence r1021|r1021]] [[#Evidence r1022|r1022]] [[#Evidence r1023|r1023]] [[#Evidence r1024|r1024]] [[#Evidence r1025|r1025]] [[#Evidence r1026|r1026]] [[#Evidence r1027|r1027]] [[#Evidence r1028|r1028]] [[#Evidence r1029|r1029]] [[#Evidence r1030|r1030]] [[#Evidence r1031|r1031]] [[#Evidence r1032|r1032]] [[#Evidence r1033|r1033]] ^a-47446a91f9dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td-lambda|Emphatic TD(λ)]] **has value** zₜ=ρₜ(γₜλₜzₜ₋₁+Mₜxₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · [[#Evidence r1066|r1066]] [[#Evidence r1067|r1067]] [[#Evidence r1068|r1068]] [[#Evidence r1069|r1069]] [[#Evidence r1070|r1070]] [[#Evidence r1071|r1071]] [[#Evidence r1072|r1072]] [[#Evidence r1073|r1073]] [[#Evidence r1074|r1074]] [[#Evidence r1075|r1075]] [[#Evidence r1076|r1076]] [[#Evidence r1077|r1077]] [[#Evidence r1078|r1078]] ^a-4b311098394f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-nstep-random-walk-evaluation|Offline λ-return and n-step TD comparison]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] · observation · metric = RMS error over the first ten episodes and all 19 states. · result = Intermediate bootstrapping best for both. The λ-return is slightly better at favorable settings and high α. · [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r122|r122]] ^a-bff32d6f7823
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-nstep-random-walk-evaluation|Offline λ-return and n-step TD comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · observation · [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r120|r120]] ^a-e55525546d18
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-nstep-random-walk-evaluation|Offline λ-return and n-step TD comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] · observation · [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r120|r120]] ^a-c63573042a7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · description · view = At each state, look forward to the rewards and successor states needed for the update. · [[#Evidence r121|r121]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r143|r143]] ^a-e9f0cfd284bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-offline-return-evaluation|Online and offline λ-return comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] · observation · result = The online version is slightly better on the end-of-episode metric; the plotted λ=0 line is equal for both. · [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r401|r401]] ^a-cee423990e01
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-offline-return-evaluation|Online and offline λ-return comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offline-lambda-return|Offline λ-return update]] · observation · [[#Evidence r378|r378]] ^a-cc93ec16b558
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-offline-return-evaluation|Online and offline λ-return comparison]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-nstep-random-walk|n-step TD random-walk comparison]] · observation · [[#Evidence r378|r378]] ^a-642f73856196
- [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-td-lambda|True online TD(λ)]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] · description · derivation = The forward method forms one row of hypothetical weights for each horizon. The backward algorithm reproduces the diagonal weights without replaying each row. · [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r394|r394]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] ^a-c9944ed14a70
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] · illustration · scope = Use n-step action-value returns at each leaf and reserve the last λ-tail weight for full return. · [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] [[#Evidence r548|r548]] [[#Evidence r549|r549]] [[#Evidence r550|r550]] [[#Evidence r551|r551]] [[#Evidence r552|r552]] [[#Evidence r553|r553]] [[#Evidence r554|r554]] [[#Evidence r555|r555]] [[#Evidence r556|r556]] [[#Evidence r557|r557]] [[#Evidence r558|r558]] [[#Evidence r559|r559]] [[#Evidence r560|r560]] [[#Evidence r561|r561]] [[#Evidence r562|r562]] [[#Evidence r584|r584]] ^a-b821ca276ace
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gridworld-credit-assignment-example|Gridworld trace credit assignment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] · illustration · condition = Initial action values zero, all rewards zero except at the goal. · result = One-step Sarsa increases the last action. Ten-step Sarsa credits ten actions equally when γ=1. Traces spread fading credit over the entire past. · [[#Evidence r563|r563]] [[#Evidence r564|r564]] [[#Evidence r565|r565]] [[#Evidence r566|r566]] [[#Evidence r567|r567]] [[#Evidence r568|r568]] [[#Evidence r569|r569]] [[#Evidence r570|r570]] [[#Evidence r571|r571]] [[#Evidence r572|r572]] [[#Evidence r573|r573]] [[#Evidence r574|r574]] [[#Evidence r575|r575]] [[#Evidence r576|r576]] [[#Evidence r577|r577]] [[#Evidence r578|r578]] [[#Evidence r579|r579]] [[#Evidence r580|r580]] [[#Evidence r581|r581]] [[#Evidence r582|r582]] [[#Evidence r583|r583]] [[#Evidence r584|r584]] ^a-70fc5fd9d276
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gridworld-credit-assignment-example|Gridworld trace credit assignment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] · illustration · [[#Evidence r563|r563]] [[#Evidence r583|r583]] ^a-50f6cb279f24
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-mountain-car|Mountain Car example]] · observation · [[#Evidence r600|r600]] [[#Evidence r601|r601]] [[#Evidence r602|r602]] [[#Evidence r603|r603]] [[#Evidence r604|r604]] [[#Evidence r605|r605]] [[#Evidence r606|r606]] [[#Evidence r607|r607]] [[#Evidence r608|r608]] [[#Evidence r609|r609]] [[#Evidence r610|r610]] [[#Evidence r611|r611]] [[#Evidence r612|r612]] [[#Evidence r613|r613]] [[#Evidence r614|r614]] [[#Evidence r615|r615]] [[#Evidence r616|r616]] [[#Evidence r617|r617]] [[#Evidence r618|r618]] [[#Evidence r619|r619]] [[#Evidence r620|r620]] [[#Evidence r621|r621]] [[#Evidence r622|r622]] [[#Evidence r623|r623]] [[#Evidence r624|r624]] [[#Evidence r625|r625]] [[#Evidence r626|r626]] [[#Evidence r627|r627]] [[#Evidence r628|r628]] [[#Evidence r629|r629]] [[#Evidence r630|r630]] [[#Evidence r631|r631]] [[#Evidence r632|r632]] [[#Evidence r633|r633]] [[#Evidence r634|r634]] [[#Evidence r635|r635]] [[#Evidence r636|r636]] [[#Evidence r637|r637]] [[#Evidence r638|r638]] [[#Evidence r639|r639]] [[#Evidence r640|r640]] [[#Evidence r641|r641]] [[#Evidence r642|r642]] [[#Evidence r643|r643]] [[#Evidence r644|r644]] [[#Evidence r645|r645]] [[#Evidence r646|r646]] [[#Evidence r647|r647]] [[#Evidence r648|r648]] [[#Evidence r649|r649]] [[#Evidence r650|r650]] [[#Evidence r651|r651]] [[#Evidence r652|r652]] [[#Evidence r653|r653]] [[#Evidence r654|r654]] [[#Evidence r655|r655]] [[#Evidence r656|r656]] [[#Evidence r657|r657]] [[#Evidence r658|r658]] ^a-18aba4d33f71
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] · observation · metric = Steps per episode over first 50 episodes and 100 runs. · condition = Replacing traces and eight tilings. · [[#Evidence r600|r600]] [[#Evidence r601|r601]] [[#Evidence r602|r602]] [[#Evidence r603|r603]] [[#Evidence r604|r604]] [[#Evidence r605|r605]] [[#Evidence r606|r606]] [[#Evidence r607|r607]] [[#Evidence r608|r608]] [[#Evidence r609|r609]] [[#Evidence r610|r610]] [[#Evidence r611|r611]] [[#Evidence r612|r612]] [[#Evidence r613|r613]] [[#Evidence r614|r614]] [[#Evidence r615|r615]] [[#Evidence r616|r616]] [[#Evidence r617|r617]] [[#Evidence r618|r618]] [[#Evidence r619|r619]] [[#Evidence r620|r620]] [[#Evidence r621|r621]] [[#Evidence r622|r622]] [[#Evidence r623|r623]] [[#Evidence r624|r624]] [[#Evidence r625|r625]] [[#Evidence r626|r626]] [[#Evidence r627|r627]] [[#Evidence r628|r628]] [[#Evidence r629|r629]] [[#Evidence r630|r630]] [[#Evidence r631|r631]] [[#Evidence r632|r632]] [[#Evidence r633|r633]] [[#Evidence r634|r634]] [[#Evidence r635|r635]] ^a-15d34d338761
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-sarsa|n-step Sarsa]] · observation · [[#Evidence r635|r635]] ^a-e15e247f5691
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-sarsa-trace-mountain-car-comparison|Mountain Car trace comparisons]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/true-online-sarsa-lambda|True online Sarsa(λ)]] · observation · metric = Reward per episode over first 20 episodes and 100 runs. · result = True online outperformed regular accumulating and replacing-trace variants at favorable step sizes. · [[#Evidence r636|r636]] [[#Evidence r637|r637]] [[#Evidence r638|r638]] [[#Evidence r639|r639]] [[#Evidence r640|r640]] [[#Evidence r641|r641]] [[#Evidence r642|r642]] [[#Evidence r643|r643]] [[#Evidence r644|r644]] [[#Evidence r645|r645]] [[#Evidence r646|r646]] [[#Evidence r647|r647]] [[#Evidence r648|r648]] [[#Evidence r649|r649]] [[#Evidence r650|r650]] [[#Evidence r651|r651]] [[#Evidence r652|r652]] [[#Evidence r653|r653]] [[#Evidence r654|r654]] [[#Evidence r655|r655]] [[#Evidence r656|r656]] [[#Evidence r657|r657]] ^a-4df934100543
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-forward-backward-views|Forward and backward views of learning updates]] · description · mechanism = A fading short-term vector matches the weight dimensions and applies credit when an error arrives. One trace vector avoids storing the last n feature vectors and delayed updates. · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] ^a-2b1307afd041
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-compound-backup|Compound backup]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · example = Equal mixture of two-step and four-step returns, first available at t+4. Positive weights sum to one; error-reduction results carry across convex mixtures. · [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r21|r21]] [[#Evidence r23|r23]] [[#Evidence r30|r30]] [[#Evidence r52|r52]] ^a-742ec7b02f83
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-compound-backup|Compound backup]] · description · weights = Weight the first backup by 1−λ, each subsequent term by an extra factor of λ, and put remaining terminal mass on the full return. · [[#Evidence r22|r22]] [[#Evidence r24|r24]] [[#Evidence r32|r32]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r80|r80]] ^a-a6d49695439f
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-forward-backward-views|Forward and backward views of learning updates]] · description · backward view = A current error acts through the fading eligibility of the preceding states or features. · [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] ^a-c4e05cc0f8fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = At λ=1 traces preserve the discount. The online algorithm can learn before episode end and apply to discounted continuing tasks. Intermediate λ can balance speed, compute cost and imperfect state representations. · [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r1086|r1086]] [[#Evidence r1087|r1087]] [[#Evidence r1088|r1088]] [[#Evidence r1089|r1089]] ^a-d693d4be5b7c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-td-lambda|Truncated TD(λ)]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] · description · scope = The ideal forward algorithm uses each latest truncated horizon and recomputes the past update sequence; fixed-n truncated TD instead uses one delayed update. · [[#Evidence r214|r214]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r281|r281]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] ^a-7621c18df135
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-forward-sarsa-lambda|Forward Sarsa(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] · reported · [[#Evidence r672|r672]] ^a-f9492335c038
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-discount|State-dependent discounting]] **has value** γₜ = γ(Sₜ) · definition · scope = Termination function changes the definition of return. The bootstrapping degree λ separately controls the algorithm. · [[#Evidence r674|r674]] [[#Evidence r675|r675]] [[#Evidence r676|r676]] ^a-56f61e958fd7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-action-trace|Off-policy action-value trace]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · scope = At λ=1 and even with episode-end updates, the correspondence for the discussed off-policy methods is in expected updates, rather than sample-by-sample. · [[#Evidence r902|r902]] [[#Evidence r905|r905]] ^a-40dd4553e661
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] **has value** Klopf 1972; Sutton and Barto 1981 · reported · history = Klopf’s ideas influenced this development. The authors tentatively date their first use of the term to 1981. · [[#Evidence r1149|r1149]] ^a-de92c119dcec
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **has value** Watkins 1989; Jaakkola, Jordan and Singh 1994 · reported · history = Early λ-return and error reduction, plus the later treatment with van Seijen. · [[#Evidence r1151|r1151]] [[#Evidence r1152|r1152]] ^a-6dfebe508d10
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **has value** Sutton 1984 and 1988; Tsitsiklis and Van Roy 1997 · reported · scope = Accumulating trace method and linear asymptotic error bound, respectively. The history also names several early convergence analyses. · [[#Evidence r1153|r1153]] [[#Evidence r1154|r1154]] ^a-a8f4738ce414
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-truncated-td-lambda|Truncated TD(λ)]] **has value** Cichosz 1995; van Seijen 2016 · reported · [[#Evidence r1155|r1155]] ^a-fc148dc1dc2f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] **has value** Best-match learning · reported · history = van Seijen's original name for the update-redoing approach. · [[#Evidence r1156|r1156]] ^a-ee7f806f7e8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] **has value** van Seijen and Sutton 2014; van Hasselt, independently · reported · scope = Dutch traces are named for the two researchers' contributions. Replacing traces are attributed to Singh and Sutton 1996. · [[#Evidence r1157|r1157]] ^a-1ee6792525f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-monte-carlo|Dutch-trace Monte Carlo update]] **has value** van Hasselt and Sutton 2015 · reported · [[#Evidence r1158|r1158]] ^a-118881d01002
- [[AI Engineer - Knowledge Graph/Graph/Entities/sarsa-lambda|Sarsa(λ)]] **has value** Rummery and Niranjan 1994; van Seijen and Sutton 2014 · reported · scope = Accumulating-control and true-online variants respectively. Figure 12.11 adapts the 2014 evaluation. · [[#Evidence r1159|r1159]] [[#Evidence r1162|r1162]] ^a-13b91b16bca6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-variable-bootstrap-depth|Variable λ]] **has value** Watkins 1989; Sutton, Precup and Singh 1999; Maei and Sutton 2010; Yu 2012 · reported · scope = Watkins noted a temporary zero λ implements cutting; option and GQ work developed variable γ; Yu developed a different variable λ. · [[#Evidence r1163|r1163]] [[#Evidence r1164|r1164]] [[#Evidence r1165|r1165]] [[#Evidence r1166|r1166]] ^a-0bc01ae9b526
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-state-trace|Off-policy state-value trace]] **has value** Precup et al. 2000 and 2001 · reported · scope = Historical account credits later general state-dependent formulations and calls the textbook's Expected Sarsa(λ) formulation apparently novel. · [[#Evidence r1167|r1167]] [[#Evidence r1168|r1168]] ^a-1f0a13a3e1fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/watkins-q-lambda|Watkins’s Q(λ)]] **has value** Watkins 1989; Munos et al. 2016 · reported · scope = Origin and convergence proof for the tabular, episodic, offline version; Tree Backup attributed to Precup, Sutton and Singh 2000. · [[#Evidence r1169|r1169]] [[#Evidence r1170|r1170]] ^a-8dfcaa31a2c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] **has value** Gₜ:ₜ₊ₙ=Σ_{j=1}ⁿγʲ⁻¹Rₜ₊ⱼ+γⁿv̂(Sₜ₊ₙ,wₜ₊ₙ₋₁) · definition · equation = 12.1 · condition = 0 ≤ t ≤ T−n. · [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-8a9ef2c480db
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **has value** Gₜ^λ=(1−λ)Σ_{n=1}^∞ λⁿ⁻¹Gₜ:ₜ₊ₙ · definition · equation = 12.2 · condition = 0 ≤ λ < 1. The terminal tail combines as in 12.3. · [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] ^a-523a5b93120c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-lambda-return|λ-return]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-compound-backup|Compound backup]] · illustration · [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r80|r80]] ^a-223bbb67fbf3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-online-lambda-return|Online λ-return algorithm]] **has value** w_{t+1}^h=w_t^h+α[Gₜ:ₕ^λ−v̂(Sₜ,w_t^h)]∇v̂(Sₜ,w_t^h); wₜ=w_t^t · definition · scope = Replay from the inherited w₀^h on each horizon h, 0≤t<h≤T, and pass w_T^T to the next episode. · [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r290|r290]] [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r304|r304]] [[#Evidence r305|r305]] [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r309|r309]] [[#Evidence r310|r310]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r315|r315]] [[#Evidence r316|r316]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] [[#Evidence r328|r328]] [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r331|r331]] [[#Evidence r332|r332]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] ^a-4330ee976b4c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Derive the one-step recursive expression for the λ-return. · description · exercise = 12.1 · [[#Evidence r70|r70]] [[#Evidence r71|r71]] ^a-be9ead33d86d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Relate the exponential weighting rate λ to its half-life. · description · exercise = 12.2 · [[#Evidence r72|r72]] ^a-14a0fd23b95d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Express the fixed-weight offline λ-return error as a discounted sum of TD errors. · description · exercise = 12.3 · [[#Evidence r209|r209]] [[#Evidence r210|r210]] ^a-e161cea6662b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Show equality of the summed offline and backward update increments with fixed weights. · description · exercise = 12.4 · [[#Evidence r211|r211]] [[#Evidence r212|r212]] ^a-d9d6baee600f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Prove the truncated-return identity as a sum of temporal differences. · description · exercise = 12.5 · [[#Evidence r265|r265]] [[#Evidence r266|r266]] ^a-0193e39f6be2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Substitute Dutch traces in binary-feature linear Sarsa(λ) without making it true-online. · description · exercise = 12.6 · [[#Evidence r594|r594]] [[#Evidence r595|r595]] ^a-40b4631bd6ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Generalize the three state- and action-based recursions to truncated horizons. · description · exercise = 12.7 · [[#Evidence r726|r726]] [[#Evidence r727|r727]] [[#Evidence r728|r728]] [[#Evidence r729|r729]] ^a-93a702e98d19
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Show the off-policy state-value error series is exact for fixed estimates. · description · exercise = 12.8 · [[#Evidence r759|r759]] ^a-e8e6c7092a6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Infer a truncated version of the off-policy state-value λ-return. · description · exercise = 12.9 · [[#Evidence r760|r760]] [[#Evidence r761|r761]] ^a-96f951557aba
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Show the off-policy action-value error series is exact for fixed estimates. · description · exercise = 12.10 · [[#Evidence r893|r893]] [[#Evidence r894|r894]] ^a-ef1d979dd243
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Infer a truncated version of the off-policy action-value λ-return. · description · exercise = 12.11 · [[#Evidence r895|r895]] [[#Evidence r896|r896]] ^a-2ab9325314d8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Derive the off-policy action-value trace from the series definition. · description · exercise = 12.12 · [[#Evidence r899|r899]] [[#Evidence r900|r900]] [[#Evidence r901|r901]] [[#Evidence r902|r902]] ^a-6aa911953343
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Derive Dutch and replacing off-policy state-value and action-value traces. · description · exercise = 12.13 · [[#Evidence r908|r908]] ^a-387415a632d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **has value** Consider adding eligibility traces to Double Expected Sarsa. · description · exercise = 12.14 · [[#Evidence r989|r989]] ^a-858b6c939c8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] · description · [[#Evidence r70|r70]] [[#Evidence r594|r594]] [[#Evidence r726|r726]] [[#Evidence r893|r893]] [[#Evidence r908|r908]] [[#Evidence r989|r989]] ^a-0569db4c42f4

## Coverage

- r01 · Raw 5–7 · PDF page 309 · book page 287 · b01 · [[#Evidence r01|evidence]] for [[#^a-961776fea48d|a-961776fea48d]]
- r02 · Raw 11–13 · PDF page 309 · book page 287 · b02 · navigation · Chapter or section heading used for navigation.
- r03 · Raw 17–22 · PDF page 309 · book page 287 · b03 · [[#Evidence r03|evidence]] for [[#^a-961776fea48d|a-961776fea48d]] [[#^a-457b22932ab8|a-457b22932ab8]]
- r04 · Raw 26–33 · PDF page 309 · book page 287 · b04 · [[#Evidence r04|evidence]] for [[#^a-457b22932ab8|a-457b22932ab8]]
- r05 · Raw 37–40 · PDF page 309 · book page 287 · b05 · [[#Evidence r05|evidence]] for [[#^a-457b22932ab8|a-457b22932ab8]]
- r06 · Raw 44–52 · PDF page 309 · book page 287 · b06 · [[#Evidence r06|evidence]] for [[#^a-2b1307afd041|a-2b1307afd041]]
- r07 · Raw 56–62 · PDF page 309 · book page 287 · b07 · [[#Evidence r07|evidence]] for [[#^a-2b1307afd041|a-2b1307afd041]]
- r08 · Raw 66–72 · PDF page 309 · book page 287 · b08 · [[#Evidence r08|evidence]] for [[#^a-2b1307afd041|a-2b1307afd041]]
- r09 · Raw 76–79 · PDF page 310 · book page 288 · b01 · navigation · Running heading or folio retained at its original page.
- r10 · Raw 83–95 · PDF page 310 · book page 288 · b02 · [[#Evidence r10|evidence]] for [[#^a-2b1307afd041|a-2b1307afd041]]
- r11 · Raw 99–106 · PDF page 310 · book page 288 · b03 · [[#Evidence r11|evidence]] for [[#^a-2b1307afd041|a-2b1307afd041]]
- r12 · Raw 110–113 · PDF page 310 · book page 288 · b04 · [[#Evidence r12|evidence]] for [[#^a-a17b9c0e744c|a-a17b9c0e744c]]
- r13 · Raw 117–121 · PDF page 310 · book page 288 · b05 · [[#Evidence r13|evidence]] for [[#^a-a17b9c0e744c|a-a17b9c0e744c]] [[#^a-8a9ef2c480db|a-8a9ef2c480db]]
- r14 · Raw 125–127 · PDF page 310 · book page 288 · b06 · [[#Evidence r14|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]] [[#^a-8a9ef2c480db|a-8a9ef2c480db]]
- r15 · Raw 131–136 · PDF page 310 · book page 288 · b07 · [[#Evidence r15|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]] [[#^a-8a9ef2c480db|a-8a9ef2c480db]]
- r16 · Raw 140–144 · PDF page 310 · book page 288 · b08 · [[#Evidence r16|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]]
- r17 · Raw 148–160 · PDF page 310 · book page 288 · b09 · [[#Evidence r17|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]]
- r18 · Raw 164–168 · PDF page 310 · book page 288 · b10 · [[#Evidence r18|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]]
- r19 · Raw 172–172 · PDF page 310 · book page 288 · visual evidence · [[#Evidence r19|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]]
- r20 · Raw 176–179 · PDF page 311 · book page 289 · b01 · navigation · Running heading or folio retained at its original page.
- r21 · Raw 183–191 · PDF page 311 · book page 289 · b02 · [[#Evidence r21|evidence]] for [[#^a-a17b9c0e744c|a-a17b9c0e744c]] [[#^a-742ec7b02f83|a-742ec7b02f83]]
- r22 · Raw 195–198 · PDF page 311 · book page 289 · b03 · [[#Evidence r22|evidence]] for [[#^a-a6d49695439f|a-a6d49695439f]] [[#^a-523a5b93120c|a-523a5b93120c]]
- r23 · Raw 202–205 · PDF page 311 · book page 289 · b04 · [[#Evidence r23|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]] [[#^a-523a5b93120c|a-523a5b93120c]]
- r24 · Raw 209–213 · PDF page 311 · book page 289 · b05 · [[#Evidence r24|evidence]] for [[#^a-a17b9c0e744c|a-a17b9c0e744c]] [[#^a-a6d49695439f|a-a6d49695439f]] [[#^a-523a5b93120c|a-523a5b93120c]]
- r25 · Raw 217–219 · PDF page 311 · book page 289 · b06 · [[#Evidence r25|evidence]] for [[#^a-523a5b93120c|a-523a5b93120c]]
- r26 · Raw 223–226 · PDF page 311 · book page 289 · b07 · [[#Evidence r26|evidence]] for [[#^a-523a5b93120c|a-523a5b93120c]]
- r27 · Raw 230–232 · PDF page 311 · book page 289 · b08 · [[#Evidence r27|evidence]] for [[#^a-523a5b93120c|a-523a5b93120c]]
- r28 · Raw 236–238 · PDF page 311 · book page 289 · b09 · [[#Evidence r28|evidence]] for [[#^a-523a5b93120c|a-523a5b93120c]]
- r29 · Raw 242–244 · PDF page 311 · book page 289 · b10 · [[#Evidence r29|evidence]] for [[#^a-523a5b93120c|a-523a5b93120c]]
- r30 · Raw 248–251 · PDF page 311 · book page 289 · b11 · [[#Evidence r30|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]] [[#^a-523a5b93120c|a-523a5b93120c]]
- r31 · Raw 255–258 · PDF page 311 · book page 289 · b12 · [[#Evidence r31|evidence]] for [[#^a-523a5b93120c|a-523a5b93120c]]
- r32 · Raw 262–268 · PDF page 311 · book page 289 · b13 · [[#Evidence r32|evidence]] for [[#^a-a17b9c0e744c|a-a17b9c0e744c]] [[#^a-a6d49695439f|a-a6d49695439f]] [[#^a-523a5b93120c|a-523a5b93120c]]
- r33 · Raw 272–274 · PDF page 311 · book page 289 · b14 · [[#Evidence r33|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r34 · Raw 278–280 · PDF page 311 · book page 289 · b15 · [[#Evidence r34|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r35 · Raw 284–286 · PDF page 311 · book page 289 · b16 · [[#Evidence r35|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r36 · Raw 290–292 · PDF page 311 · book page 289 · b17 · [[#Evidence r36|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r37 · Raw 296–298 · PDF page 311 · book page 289 · b18 · [[#Evidence r37|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r38 · Raw 302–304 · PDF page 311 · book page 289 · b19 · [[#Evidence r38|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r39 · Raw 308–310 · PDF page 311 · book page 289 · b20 · [[#Evidence r39|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r40 · Raw 314–316 · PDF page 311 · book page 289 · b21 · [[#Evidence r40|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r41 · Raw 320–322 · PDF page 311 · book page 289 · b22 · [[#Evidence r41|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r42 · Raw 326–328 · PDF page 311 · book page 289 · b23 · [[#Evidence r42|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r43 · Raw 332–334 · PDF page 311 · book page 289 · b24 · [[#Evidence r43|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r44 · Raw 338–340 · PDF page 311 · book page 289 · b25 · [[#Evidence r44|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r45 · Raw 344–346 · PDF page 311 · book page 289 · b26 · [[#Evidence r45|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r46 · Raw 350–352 · PDF page 311 · book page 289 · b27 · [[#Evidence r46|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r47 · Raw 356–358 · PDF page 311 · book page 289 · b28 · [[#Evidence r47|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r48 · Raw 362–364 · PDF page 311 · book page 289 · b29 · [[#Evidence r48|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r49 · Raw 368–370 · PDF page 311 · book page 289 · b30 · [[#Evidence r49|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r50 · Raw 374–376 · PDF page 311 · book page 289 · b31 · [[#Evidence r50|evidence]] for [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r51 · Raw 380–384 · PDF page 311 · book page 289 · b32 · [[#Evidence r51|evidence]] for [[#^a-a17b9c0e744c|a-a17b9c0e744c]] [[#^a-cfb493cbd878|a-cfb493cbd878]] [[#^a-a6d49695439f|a-a6d49695439f]] [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r52 · Raw 388–388 · PDF page 311 · book page 289 · visual evidence · [[#Evidence r52|evidence]] for [[#^a-742ec7b02f83|a-742ec7b02f83]] [[#^a-a6d49695439f|a-a6d49695439f]] [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r53 · Raw 392–395 · PDF page 312 · book page 290 · b01 · navigation · Running heading or folio retained at its original page.
- r54 · Raw 399–402 · PDF page 312 · book page 290 · b02 · [[#Evidence r54|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r55 · Raw 406–409 · PDF page 312 · book page 290 · b03 · [[#Evidence r55|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r56 · Raw 413–415 · PDF page 312 · book page 290 · b04 · [[#Evidence r56|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r57 · Raw 419–421 · PDF page 312 · book page 290 · b05 · [[#Evidence r57|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r58 · Raw 425–427 · PDF page 312 · book page 290 · b06 · [[#Evidence r58|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r59 · Raw 431–434 · PDF page 312 · book page 290 · b07 · [[#Evidence r59|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r60 · Raw 438–441 · PDF page 312 · book page 290 · b08 · [[#Evidence r60|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r61 · Raw 445–449 · PDF page 312 · book page 290 · b09 · [[#Evidence r61|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r62 · Raw 453–455 · PDF page 312 · book page 290 · b10 · [[#Evidence r62|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r63 · Raw 459–461 · PDF page 312 · book page 290 · b11 · [[#Evidence r63|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r64 · Raw 465–467 · PDF page 312 · book page 290 · b12 · [[#Evidence r64|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r65 · Raw 471–476 · PDF page 312 · book page 290 · b13 · [[#Evidence r65|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r66 · Raw 480–484 · PDF page 312 · book page 290 · b14 · [[#Evidence r66|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r67 · Raw 488–490 · PDF page 312 · book page 290 · b15 · [[#Evidence r67|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r68 · Raw 494–497 · PDF page 312 · book page 290 · b16 · [[#Evidence r68|evidence]] for [[#^a-7b50e144f896|a-7b50e144f896]]
- r69 · Raw 501–507 · PDF page 312 · book page 290 · b17 · [[#Evidence r69|evidence]] for [[#^a-cfb493cbd878|a-cfb493cbd878]] [[#^a-7b50e144f896|a-7b50e144f896]]
- r70 · Raw 511–513 · PDF page 312 · book page 290 · b18 · [[#Evidence r70|evidence]] for [[#^a-be9ead33d86d|a-be9ead33d86d]] [[#^a-0569db4c42f4|a-0569db4c42f4]]
- r71 · Raw 517–521 · PDF page 312 · book page 290 · b19 · [[#Evidence r71|evidence]] for [[#^a-be9ead33d86d|a-be9ead33d86d]]
- r72 · Raw 525–536 · PDF page 312 · book page 290 · b20 · [[#Evidence r72|evidence]] for [[#^a-14a0fd23b95d|a-14a0fd23b95d]]
- r73 · Raw 540–544 · PDF page 312 · book page 290 · b21 · [[#Evidence r73|evidence]] for [[#^a-5c1bcda91272|a-5c1bcda91272]]
- r74 · Raw 548–550 · PDF page 312 · book page 290 · b22 · [[#Evidence r74|evidence]] for [[#^a-5c1bcda91272|a-5c1bcda91272]]
- r75 · Raw 554–556 · PDF page 312 · book page 290 · b23 · [[#Evidence r75|evidence]] for [[#^a-5c1bcda91272|a-5c1bcda91272]]
- r76 · Raw 560–564 · PDF page 312 · book page 290 · b24 · [[#Evidence r76|evidence]] for [[#^a-5c1bcda91272|a-5c1bcda91272]]
- r77 · Raw 568–570 · PDF page 312 · book page 290 · b25 · [[#Evidence r77|evidence]] for [[#^a-5c1bcda91272|a-5c1bcda91272]]
- r78 · Raw 574–576 · PDF page 312 · book page 290 · b26 · [[#Evidence r78|evidence]] for [[#^a-5c1bcda91272|a-5c1bcda91272]]
- r79 · Raw 580–582 · PDF page 312 · book page 290 · b27 · [[#Evidence r79|evidence]] for [[#^a-5c1bcda91272|a-5c1bcda91272]]
- r80 · Raw 586–586 · PDF page 312 · book page 290 · visual evidence · [[#Evidence r80|evidence]] for [[#^a-a6d49695439f|a-a6d49695439f]] [[#^a-223bbb67fbf3|a-223bbb67fbf3]]
- r81 · Raw 590–593 · PDF page 313 · book page 291 · b01 · navigation · Running heading or folio retained at its original page.
- r82 · Raw 597–602 · PDF page 313 · book page 291 · b02 · [[#Evidence r82|evidence]] for [[#^a-8ee6da40bf60|a-8ee6da40bf60]] [[#^a-bff32d6f7823|a-bff32d6f7823]] [[#^a-e55525546d18|a-e55525546d18]] [[#^a-c63573042a7b|a-c63573042a7b]]
- r83 · Raw 606–615 · PDF page 313 · book page 291 · b03 · [[#Evidence r83|evidence]] for [[#^a-8ee6da40bf60|a-8ee6da40bf60]] [[#^a-bff32d6f7823|a-bff32d6f7823]] [[#^a-e55525546d18|a-e55525546d18]] [[#^a-c63573042a7b|a-c63573042a7b]]
- r84 · Raw 619–621 · PDF page 313 · book page 291 · b04 · [[#Evidence r84|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r85 · Raw 625–627 · PDF page 313 · book page 291 · b05 · [[#Evidence r85|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r86 · Raw 631–633 · PDF page 313 · book page 291 · b06 · [[#Evidence r86|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r87 · Raw 637–639 · PDF page 313 · book page 291 · b07 · [[#Evidence r87|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r88 · Raw 643–645 · PDF page 313 · book page 291 · b08 · [[#Evidence r88|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r89 · Raw 649–656 · PDF page 313 · book page 291 · b09 · [[#Evidence r89|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r90 · Raw 660–662 · PDF page 313 · book page 291 · b10 · [[#Evidence r90|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r91 · Raw 666–668 · PDF page 313 · book page 291 · b11 · [[#Evidence r91|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r92 · Raw 672–676 · PDF page 313 · book page 291 · b12 · [[#Evidence r92|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r93 · Raw 680–682 · PDF page 313 · book page 291 · b13 · [[#Evidence r93|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r94 · Raw 686–688 · PDF page 313 · book page 291 · b14 · [[#Evidence r94|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r95 · Raw 692–694 · PDF page 313 · book page 291 · b15 · [[#Evidence r95|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r96 · Raw 698–700 · PDF page 313 · book page 291 · b16 · [[#Evidence r96|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r97 · Raw 704–707 · PDF page 313 · book page 291 · b17 · [[#Evidence r97|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r98 · Raw 711–713 · PDF page 313 · book page 291 · b18 · [[#Evidence r98|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r99 · Raw 717–719 · PDF page 313 · book page 291 · b19 · [[#Evidence r99|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r100 · Raw 723–727 · PDF page 313 · book page 291 · b20 · [[#Evidence r100|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r101 · Raw 731–733 · PDF page 313 · book page 291 · b21 · [[#Evidence r101|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r102 · Raw 737–739 · PDF page 313 · book page 291 · b22 · [[#Evidence r102|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r103 · Raw 743–745 · PDF page 313 · book page 291 · b23 · [[#Evidence r103|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r104 · Raw 749–751 · PDF page 313 · book page 291 · b24 · [[#Evidence r104|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r105 · Raw 755–757 · PDF page 313 · book page 291 · b25 · [[#Evidence r105|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r106 · Raw 761–764 · PDF page 313 · book page 291 · b26 · [[#Evidence r106|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r107 · Raw 768–771 · PDF page 313 · book page 291 · b27 · [[#Evidence r107|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r108 · Raw 775–777 · PDF page 313 · book page 291 · b28 · [[#Evidence r108|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r109 · Raw 781–783 · PDF page 313 · book page 291 · b29 · [[#Evidence r109|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r110 · Raw 787–789 · PDF page 313 · book page 291 · b30 · [[#Evidence r110|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r111 · Raw 793–795 · PDF page 313 · book page 291 · b31 · [[#Evidence r111|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r112 · Raw 799–803 · PDF page 313 · book page 291 · b32 · [[#Evidence r112|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r113 · Raw 807–811 · PDF page 313 · book page 291 · b33 · [[#Evidence r113|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r114 · Raw 815–817 · PDF page 313 · book page 291 · b34 · [[#Evidence r114|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r115 · Raw 821–823 · PDF page 313 · book page 291 · b35 · [[#Evidence r115|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r116 · Raw 827–834 · PDF page 313 · book page 291 · b36 · [[#Evidence r116|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r117 · Raw 838–845 · PDF page 313 · book page 291 · b37 · [[#Evidence r117|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r118 · Raw 849–851 · PDF page 313 · book page 291 · b38 · [[#Evidence r118|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r119 · Raw 855–857 · PDF page 313 · book page 291 · b39 · [[#Evidence r119|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r120 · Raw 861–866 · PDF page 313 · book page 291 · b40 · [[#Evidence r120|evidence]] for [[#^a-8ee6da40bf60|a-8ee6da40bf60]] [[#^a-bff32d6f7823|a-bff32d6f7823]] [[#^a-e55525546d18|a-e55525546d18]] [[#^a-c63573042a7b|a-c63573042a7b]]
- r121 · Raw 870–879 · PDF page 313 · book page 291 · b41 · [[#Evidence r121|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r122 · Raw 883–883 · PDF page 313 · book page 291 · visual evidence · [[#Evidence r122|evidence]] for [[#^a-bff32d6f7823|a-bff32d6f7823]]
- r123 · Raw 887–890 · PDF page 314 · book page 292 · b01 · navigation · Running heading or folio retained at its original page.
- r124 · Raw 894–896 · PDF page 314 · book page 292 · b02 · [[#Evidence r124|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r125 · Raw 900–902 · PDF page 314 · book page 292 · b03 · [[#Evidence r125|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r126 · Raw 906–908 · PDF page 314 · book page 292 · b04 · [[#Evidence r126|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r127 · Raw 912–914 · PDF page 314 · book page 292 · b05 · [[#Evidence r127|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r128 · Raw 918–920 · PDF page 314 · book page 292 · b06 · [[#Evidence r128|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r129 · Raw 924–928 · PDF page 314 · book page 292 · b07 · [[#Evidence r129|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r130 · Raw 932–937 · PDF page 314 · book page 292 · b08 · [[#Evidence r130|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r131 · Raw 941–943 · PDF page 314 · book page 292 · b09 · [[#Evidence r131|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r132 · Raw 947–949 · PDF page 314 · book page 292 · b10 · [[#Evidence r132|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r133 · Raw 953–956 · PDF page 314 · book page 292 · b11 · [[#Evidence r133|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r134 · Raw 960–962 · PDF page 314 · book page 292 · b12 · [[#Evidence r134|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r135 · Raw 966–969 · PDF page 314 · book page 292 · b13 · [[#Evidence r135|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r136 · Raw 973–976 · PDF page 314 · book page 292 · b14 · [[#Evidence r136|evidence]] for [[#^a-d83c3a16767b|a-d83c3a16767b]]
- r137 · Raw 980–986 · PDF page 314 · book page 292 · b15 · [[#Evidence r137|evidence]] for [[#^a-d83c3a16767b|a-d83c3a16767b]]
- r138 · Raw 990–998 · PDF page 314 · book page 292 · b16 · [[#Evidence r138|evidence]] for [[#^a-d83c3a16767b|a-d83c3a16767b]]
- r139 · Raw 1002–1009 · PDF page 314 · book page 292 · b17 · [[#Evidence r139|evidence]] for [[#^a-166a37e51c96|a-166a37e51c96]] [[#^a-b1e5d4684589|a-b1e5d4684589]]
- r140 · Raw 1013–1017 · PDF page 314 · book page 292 · b18 · [[#Evidence r140|evidence]] for [[#^a-166a37e51c96|a-166a37e51c96]] [[#^a-805e512be6be|a-805e512be6be]] [[#^a-b1e5d4684589|a-b1e5d4684589]]
- r141 · Raw 1021–1026 · PDF page 314 · book page 292 · b19 · [[#Evidence r141|evidence]] for [[#^a-166a37e51c96|a-166a37e51c96]] [[#^a-805e512be6be|a-805e512be6be]] [[#^a-b1e5d4684589|a-b1e5d4684589]]
- r142 · Raw 1030–1038 · PDF page 314 · book page 292 · b20 · [[#Evidence r142|evidence]] for [[#^a-166a37e51c96|a-166a37e51c96]] [[#^a-805e512be6be|a-805e512be6be]] [[#^a-b1e5d4684589|a-b1e5d4684589]]
- r143 · Raw 1042–1042 · PDF page 314 · book page 292 · visual evidence · [[#Evidence r143|evidence]] for [[#^a-e9f0cfd284bb|a-e9f0cfd284bb]]
- r144 · Raw 1046–1049 · PDF page 315 · book page 293 · b01 · navigation · Running heading or folio retained at its original page.
- r145 · Raw 1053–1056 · PDF page 315 · book page 293 · b02 · [[#Evidence r145|evidence]] for [[#^a-166a37e51c96|a-166a37e51c96]] [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r146 · Raw 1060–1064 · PDF page 315 · book page 293 · b03 · [[#Evidence r146|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r147 · Raw 1068–1071 · PDF page 315 · book page 293 · b04 · [[#Evidence r147|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r148 · Raw 1075–1078 · PDF page 315 · book page 293 · b05 · [[#Evidence r148|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r149 · Raw 1082–1084 · PDF page 315 · book page 293 · b06 · [[#Evidence r149|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r150 · Raw 1088–1093 · PDF page 315 · book page 293 · b07 · [[#Evidence r150|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r151 · Raw 1097–1099 · PDF page 315 · book page 293 · b08 · [[#Evidence r151|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r152 · Raw 1103–1112 · PDF page 315 · book page 293 · b09 · [[#Evidence r152|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r153 · Raw 1116–1125 · PDF page 315 · book page 293 · b10 · [[#Evidence r153|evidence]] for [[#^a-166a37e51c96|a-166a37e51c96]] [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r154 · Raw 1129–1131 · PDF page 315 · book page 293 · b11 · [[#Evidence r154|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-63581e65dad2|a-63581e65dad2]]
- r155 · Raw 1135–1137 · PDF page 315 · book page 293 · b12 · [[#Evidence r155|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r156 · Raw 1141–1143 · PDF page 315 · book page 293 · b13 · [[#Evidence r156|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r157 · Raw 1147–1154 · PDF page 315 · book page 293 · b14 · [[#Evidence r157|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r158 · Raw 1158–1164 · PDF page 315 · book page 293 · b15 · [[#Evidence r158|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r159 · Raw 1168–1170 · PDF page 315 · book page 293 · b16 · [[#Evidence r159|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r160 · Raw 1174–1177 · PDF page 315 · book page 293 · b17 · [[#Evidence r160|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r161 · Raw 1181–1183 · PDF page 315 · book page 293 · b18 · [[#Evidence r161|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r162 · Raw 1187–1189 · PDF page 315 · book page 293 · b19 · [[#Evidence r162|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r163 · Raw 1193–1195 · PDF page 315 · book page 293 · b20 · [[#Evidence r163|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r164 · Raw 1199–1201 · PDF page 315 · book page 293 · b21 · [[#Evidence r164|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r165 · Raw 1205–1207 · PDF page 315 · book page 293 · b22 · [[#Evidence r165|evidence]] for [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r166 · Raw 1211–1214 · PDF page 315 · book page 293 · b23 · [[#Evidence r166|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r167 · Raw 1218–1218 · PDF page 315 · book page 293 · visual evidence · [[#Evidence r167|evidence]] for [[#^a-8909ec86f9c0|a-8909ec86f9c0]] [[#^a-c4e05cc0f8fd|a-c4e05cc0f8fd]]
- r168 · Raw 1222–1225 · PDF page 316 · book page 294 · b01 · navigation · Running heading or folio retained at its original page.
- r169 · Raw 1229–1237 · PDF page 316 · book page 294 · b02 · [[#Evidence r169|evidence]] for [[#^a-3946a580df28|a-3946a580df28]]
- r170 · Raw 1241–1250 · PDF page 316 · book page 294 · b03 · [[#Evidence r170|evidence]] for [[#^a-3946a580df28|a-3946a580df28]]
- r171 · Raw 1254–1259 · PDF page 316 · book page 294 · b04 · [[#Evidence r171|evidence]] for [[#^a-3946a580df28|a-3946a580df28]]
- r172 · Raw 1263–1271 · PDF page 316 · book page 294 · b05 · [[#Evidence r172|evidence]] for [[#^a-d693d4be5b7c|a-d693d4be5b7c]]
- r173 · Raw 1275–1288 · PDF page 316 · book page 294 · b06 · [[#Evidence r173|evidence]] for [[#^a-d693d4be5b7c|a-d693d4be5b7c]]
- r174 · Raw 1292–1301 · PDF page 316 · book page 294 · b07 · [[#Evidence r174|evidence]] for [[#^a-d693d4be5b7c|a-d693d4be5b7c]]
- r175 · Raw 1305–1305 · PDF page 316 · book page 294 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r176 · Raw 1309–1312 · PDF page 317 · book page 295 · b01 · navigation · Running heading or folio retained at its original page.
- r177 · Raw 1316–1318 · PDF page 317 · book page 295 · b02 · [[#Evidence r177|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r178 · Raw 1322–1324 · PDF page 317 · book page 295 · b03 · [[#Evidence r178|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r179 · Raw 1328–1330 · PDF page 317 · book page 295 · b04 · [[#Evidence r179|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r180 · Raw 1334–1336 · PDF page 317 · book page 295 · b05 · [[#Evidence r180|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r181 · Raw 1340–1344 · PDF page 317 · book page 295 · b06 · [[#Evidence r181|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r182 · Raw 1348–1350 · PDF page 317 · book page 295 · b07 · [[#Evidence r182|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r183 · Raw 1354–1362 · PDF page 317 · book page 295 · b08 · [[#Evidence r183|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r184 · Raw 1366–1368 · PDF page 317 · book page 295 · b09 · [[#Evidence r184|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r185 · Raw 1372–1374 · PDF page 317 · book page 295 · b10 · [[#Evidence r185|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r186 · Raw 1378–1380 · PDF page 317 · book page 295 · b11 · [[#Evidence r186|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r187 · Raw 1384–1386 · PDF page 317 · book page 295 · b12 · [[#Evidence r187|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r188 · Raw 1390–1393 · PDF page 317 · book page 295 · b13 · [[#Evidence r188|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r189 · Raw 1397–1399 · PDF page 317 · book page 295 · b14 · [[#Evidence r189|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r190 · Raw 1403–1405 · PDF page 317 · book page 295 · b15 · [[#Evidence r190|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r191 · Raw 1409–1411 · PDF page 317 · book page 295 · b16 · [[#Evidence r191|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r192 · Raw 1415–1418 · PDF page 317 · book page 295 · b17 · [[#Evidence r192|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r193 · Raw 1422–1424 · PDF page 317 · book page 295 · b18 · [[#Evidence r193|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r194 · Raw 1428–1430 · PDF page 317 · book page 295 · b19 · [[#Evidence r194|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r195 · Raw 1434–1436 · PDF page 317 · book page 295 · b20 · [[#Evidence r195|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r196 · Raw 1440–1442 · PDF page 317 · book page 295 · b21 · [[#Evidence r196|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r197 · Raw 1446–1448 · PDF page 317 · book page 295 · b22 · [[#Evidence r197|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r198 · Raw 1452–1456 · PDF page 317 · book page 295 · b23 · [[#Evidence r198|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r199 · Raw 1460–1462 · PDF page 317 · book page 295 · b24 · [[#Evidence r199|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r200 · Raw 1466–1473 · PDF page 317 · book page 295 · b25 · [[#Evidence r200|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r201 · Raw 1477–1484 · PDF page 317 · book page 295 · b26 · [[#Evidence r201|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r202 · Raw 1488–1490 · PDF page 317 · book page 295 · b27 · [[#Evidence r202|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r203 · Raw 1494–1496 · PDF page 317 · book page 295 · b28 · [[#Evidence r203|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r204 · Raw 1500–1504 · PDF page 317 · book page 295 · b29 · [[#Evidence r204|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]] [[#^a-7a18d126c963|a-7a18d126c963]] [[#^a-02fb83e26755|a-02fb83e26755]]
- r205 · Raw 1508–1514 · PDF page 317 · book page 295 · b30 · [[#Evidence r205|evidence]] for [[#^a-e56fe5bee972|a-e56fe5bee972]] [[#^a-ffa2b2424a09|a-ffa2b2424a09]]
- r206 · Raw 1518–1525 · PDF page 317 · book page 295 · b31 · [[#Evidence r206|evidence]] for [[#^a-ffa2b2424a09|a-ffa2b2424a09]]
- r207 · Raw 1529–1531 · PDF page 317 · book page 295 · b32 · [[#Evidence r207|evidence]] for [[#^a-ffa2b2424a09|a-ffa2b2424a09]]
- r208 · Raw 1535–1540 · PDF page 317 · book page 295 · b33 · [[#Evidence r208|evidence]] for [[#^a-e56fe5bee972|a-e56fe5bee972]] [[#^a-ffa2b2424a09|a-ffa2b2424a09]]
- r209 · Raw 1544–1546 · PDF page 317 · book page 295 · b34 · [[#Evidence r209|evidence]] for [[#^a-e161cea6662b|a-e161cea6662b]]
- r210 · Raw 1550–1556 · PDF page 317 · book page 295 · b35 · [[#Evidence r210|evidence]] for [[#^a-e161cea6662b|a-e161cea6662b]]
- r211 · Raw 1560–1562 · PDF page 317 · book page 295 · b36 · [[#Evidence r211|evidence]] for [[#^a-d9d6baee600f|a-d9d6baee600f]]
- r212 · Raw 1566–1571 · PDF page 317 · book page 295 · b37 · [[#Evidence r212|evidence]] for [[#^a-d9d6baee600f|a-d9d6baee600f]]
- r213 · Raw 1575–1578 · PDF page 317 · book page 295 · b38 · navigation · Chapter or section heading used for navigation.
- r214 · Raw 1582–1585 · PDF page 317 · book page 295 · b39 · [[#Evidence r214|evidence]] for [[#^a-7621c18df135|a-7621c18df135]]
- r215 · Raw 1589–1589 · PDF page 317 · book page 295 · visual evidence · [[#Evidence r215|evidence]] for [[#^a-b72c3b0fa8c0|a-b72c3b0fa8c0]]
- r216 · Raw 1593–1596 · PDF page 318 · book page 296 · b01 · navigation · Running heading or folio retained at its original page.
- r217 · Raw 1600–1607 · PDF page 318 · book page 296 · b02 · [[#Evidence r217|evidence]] for [[#^a-1e45af3be4d5|a-1e45af3be4d5]] [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r218 · Raw 1611–1614 · PDF page 318 · book page 296 · b03 · [[#Evidence r218|evidence]] for [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r219 · Raw 1618–1620 · PDF page 318 · book page 296 · b04 · [[#Evidence r219|evidence]] for [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r220 · Raw 1624–1626 · PDF page 318 · book page 296 · b05 · [[#Evidence r220|evidence]] for [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r221 · Raw 1630–1633 · PDF page 318 · book page 296 · b06 · [[#Evidence r221|evidence]] for [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r222 · Raw 1637–1643 · PDF page 318 · book page 296 · b07 · [[#Evidence r222|evidence]] for [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r223 · Raw 1647–1649 · PDF page 318 · book page 296 · b08 · [[#Evidence r223|evidence]] for [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r224 · Raw 1653–1656 · PDF page 318 · book page 296 · b09 · [[#Evidence r224|evidence]] for [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r225 · Raw 1660–1665 · PDF page 318 · book page 296 · b10 · [[#Evidence r225|evidence]] for [[#^a-1e45af3be4d5|a-1e45af3be4d5]] [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r226 · Raw 1669–1675 · PDF page 318 · book page 296 · b11 · [[#Evidence r226|evidence]] for [[#^a-1e45af3be4d5|a-1e45af3be4d5]] [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-707b2e8edf7f|a-707b2e8edf7f]]
- r227 · Raw 1679–1683 · PDF page 318 · book page 296 · b12 · [[#Evidence r227|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r228 · Raw 1687–1689 · PDF page 318 · book page 296 · b13 · [[#Evidence r228|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r229 · Raw 1693–1695 · PDF page 318 · book page 296 · b14 · [[#Evidence r229|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r230 · Raw 1699–1701 · PDF page 318 · book page 296 · b15 · [[#Evidence r230|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r231 · Raw 1705–1707 · PDF page 318 · book page 296 · b16 · [[#Evidence r231|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r232 · Raw 1711–1713 · PDF page 318 · book page 296 · b17 · [[#Evidence r232|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r233 · Raw 1717–1719 · PDF page 318 · book page 296 · b18 · [[#Evidence r233|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r234 · Raw 1723–1725 · PDF page 318 · book page 296 · b19 · [[#Evidence r234|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r235 · Raw 1729–1733 · PDF page 318 · book page 296 · b20 · [[#Evidence r235|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r236 · Raw 1737–1739 · PDF page 318 · book page 296 · b21 · [[#Evidence r236|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r237 · Raw 1743–1745 · PDF page 318 · book page 296 · b22 · [[#Evidence r237|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r238 · Raw 1749–1751 · PDF page 318 · book page 296 · b23 · [[#Evidence r238|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r239 · Raw 1755–1757 · PDF page 318 · book page 296 · b24 · [[#Evidence r239|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r240 · Raw 1761–1763 · PDF page 318 · book page 296 · b25 · [[#Evidence r240|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r241 · Raw 1767–1770 · PDF page 318 · book page 296 · b26 · [[#Evidence r241|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r242 · Raw 1774–1776 · PDF page 318 · book page 296 · b27 · [[#Evidence r242|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r243 · Raw 1780–1782 · PDF page 318 · book page 296 · b28 · [[#Evidence r243|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r244 · Raw 1786–1788 · PDF page 318 · book page 296 · b29 · [[#Evidence r244|evidence]] for [[#^a-1e45af3be4d5|a-1e45af3be4d5]] [[#^a-8da83704c59f|a-8da83704c59f]]
- r245 · Raw 1792–1792 · PDF page 318 · book page 296 · visual evidence · [[#Evidence r245|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]]
- r246 · Raw 1796–1799 · PDF page 319 · book page 297 · b01 · navigation · Running heading or folio retained at its original page.
- r247 · Raw 1803–1805 · PDF page 319 · book page 297 · b02 · [[#Evidence r247|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]]
- r248 · Raw 1809–1811 · PDF page 319 · book page 297 · b03 · [[#Evidence r248|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]]
- r249 · Raw 1815–1817 · PDF page 319 · book page 297 · b04 · [[#Evidence r249|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]]
- r250 · Raw 1821–1824 · PDF page 319 · book page 297 · b05 · [[#Evidence r250|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]]
- r251 · Raw 1828–1830 · PDF page 319 · book page 297 · b06 · [[#Evidence r251|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]]
- r252 · Raw 1834–1836 · PDF page 319 · book page 297 · b07 · [[#Evidence r252|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]]
- r253 · Raw 1840–1842 · PDF page 319 · book page 297 · b08 · [[#Evidence r253|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]]
- r254 · Raw 1846–1852 · PDF page 319 · book page 297 · b09 · [[#Evidence r254|evidence]] for [[#^a-8da83704c59f|a-8da83704c59f]] [[#^a-279f83e8e7c4|a-279f83e8e7c4]] [[#^a-91f8393b0574|a-91f8393b0574]]
- r255 · Raw 1856–1858 · PDF page 319 · book page 297 · b10 · [[#Evidence r255|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r256 · Raw 1862–1864 · PDF page 319 · book page 297 · b11 · [[#Evidence r256|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r257 · Raw 1868–1871 · PDF page 319 · book page 297 · b12 · [[#Evidence r257|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r258 · Raw 1875–1877 · PDF page 319 · book page 297 · b13 · [[#Evidence r258|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r259 · Raw 1881–1883 · PDF page 319 · book page 297 · b14 · [[#Evidence r259|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r260 · Raw 1887–1890 · PDF page 319 · book page 297 · b15 · [[#Evidence r260|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r261 · Raw 1894–1896 · PDF page 319 · book page 297 · b16 · [[#Evidence r261|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r262 · Raw 1900–1902 · PDF page 319 · book page 297 · b17 · [[#Evidence r262|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r263 · Raw 1906–1908 · PDF page 319 · book page 297 · b18 · [[#Evidence r263|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r264 · Raw 1912–1914 · PDF page 319 · book page 297 · b19 · [[#Evidence r264|evidence]] for [[#^a-91f8393b0574|a-91f8393b0574]]
- r265 · Raw 1918–1920 · PDF page 319 · book page 297 · b20 · [[#Evidence r265|evidence]] for [[#^a-0193e39f6be2|a-0193e39f6be2]]
- r266 · Raw 1924–1928 · PDF page 319 · book page 297 · b21 · [[#Evidence r266|evidence]] for [[#^a-0193e39f6be2|a-0193e39f6be2]]
- r267 · Raw 1932–1935 · PDF page 319 · book page 297 · b22 · [[#Evidence r267|evidence]] for [[#^a-efba4773edac|a-efba4773edac]]
- r268 · Raw 1939–1945 · PDF page 319 · book page 297 · b23 · [[#Evidence r268|evidence]] for [[#^a-efba4773edac|a-efba4773edac]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r269 · Raw 1949–1957 · PDF page 319 · book page 297 · b24 · [[#Evidence r269|evidence]] for [[#^a-efba4773edac|a-efba4773edac]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r270 · Raw 1961–1963 · PDF page 319 · book page 297 · b25 · [[#Evidence r270|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r271 · Raw 1967–1971 · PDF page 319 · book page 297 · b26 · [[#Evidence r271|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r272 · Raw 1975–1977 · PDF page 319 · book page 297 · b27 · [[#Evidence r272|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r273 · Raw 1981–1984 · PDF page 319 · book page 297 · b28 · [[#Evidence r273|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r274 · Raw 1988–1990 · PDF page 319 · book page 297 · b29 · [[#Evidence r274|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r275 · Raw 1994–1997 · PDF page 319 · book page 297 · b30 · [[#Evidence r275|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r276 · Raw 2001–2008 · PDF page 319 · book page 297 · b31 · [[#Evidence r276|evidence]] for [[#^a-7621c18df135|a-7621c18df135]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r277 · Raw 2012–2014 · PDF page 319 · book page 297 · b32 · [[#Evidence r277|evidence]] for [[#^a-7621c18df135|a-7621c18df135]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r278 · Raw 2018–2018 · PDF page 319 · book page 297 · visual evidence · metadata · The rendered page has equation glyphs and a running rule. The equations are addressed by their text-block evidence.
- r279 · Raw 2022–2025 · PDF page 320 · book page 298 · b01 · navigation · Running heading or folio retained at its original page.
- r280 · Raw 2029–2033 · PDF page 320 · book page 298 · b02 · [[#Evidence r280|evidence]] for [[#^a-efba4773edac|a-efba4773edac]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r281 · Raw 2037–2040 · PDF page 320 · book page 298 · b03 · [[#Evidence r281|evidence]] for [[#^a-7621c18df135|a-7621c18df135]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r282 · Raw 2044–2051 · PDF page 320 · book page 298 · b04 · [[#Evidence r282|evidence]] for [[#^a-efba4773edac|a-efba4773edac]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r283 · Raw 2055–2060 · PDF page 320 · book page 298 · b05 · [[#Evidence r283|evidence]] for [[#^a-efba4773edac|a-efba4773edac]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r284 · Raw 2064–2067 · PDF page 320 · book page 298 · b06 · [[#Evidence r284|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r285 · Raw 2071–2074 · PDF page 320 · book page 298 · b07 · [[#Evidence r285|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r286 · Raw 2078–2082 · PDF page 320 · book page 298 · b08 · [[#Evidence r286|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r287 · Raw 2086–2090 · PDF page 320 · book page 298 · b09 · [[#Evidence r287|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r288 · Raw 2094–2097 · PDF page 320 · book page 298 · b10 · [[#Evidence r288|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r289 · Raw 2101–2103 · PDF page 320 · book page 298 · b11 · [[#Evidence r289|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r290 · Raw 2107–2110 · PDF page 320 · book page 298 · b12 · [[#Evidence r290|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r291 · Raw 2114–2116 · PDF page 320 · book page 298 · b13 · [[#Evidence r291|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r292 · Raw 2120–2122 · PDF page 320 · book page 298 · b14 · [[#Evidence r292|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r293 · Raw 2126–2129 · PDF page 320 · book page 298 · b15 · [[#Evidence r293|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r294 · Raw 2133–2137 · PDF page 320 · book page 298 · b16 · [[#Evidence r294|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r295 · Raw 2141–2144 · PDF page 320 · book page 298 · b17 · [[#Evidence r295|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r296 · Raw 2148–2150 · PDF page 320 · book page 298 · b18 · [[#Evidence r296|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r297 · Raw 2154–2157 · PDF page 320 · book page 298 · b19 · [[#Evidence r297|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r298 · Raw 2161–2163 · PDF page 320 · book page 298 · b20 · [[#Evidence r298|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r299 · Raw 2167–2169 · PDF page 320 · book page 298 · b21 · [[#Evidence r299|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r300 · Raw 2173–2175 · PDF page 320 · book page 298 · b22 · [[#Evidence r300|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r301 · Raw 2179–2181 · PDF page 320 · book page 298 · b23 · [[#Evidence r301|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r302 · Raw 2185–2188 · PDF page 320 · book page 298 · b24 · [[#Evidence r302|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r303 · Raw 2192–2194 · PDF page 320 · book page 298 · b25 · [[#Evidence r303|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r304 · Raw 2198–2201 · PDF page 320 · book page 298 · b26 · [[#Evidence r304|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r305 · Raw 2205–2209 · PDF page 320 · book page 298 · b27 · [[#Evidence r305|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r306 · Raw 2213–2215 · PDF page 320 · book page 298 · b28 · [[#Evidence r306|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r307 · Raw 2219–2222 · PDF page 320 · book page 298 · b29 · [[#Evidence r307|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r308 · Raw 2226–2230 · PDF page 320 · book page 298 · b30 · [[#Evidence r308|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r309 · Raw 2234–2237 · PDF page 320 · book page 298 · b31 · [[#Evidence r309|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r310 · Raw 2241–2243 · PDF page 320 · book page 298 · b32 · [[#Evidence r310|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r311 · Raw 2247–2250 · PDF page 320 · book page 298 · b33 · [[#Evidence r311|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r312 · Raw 2254–2256 · PDF page 320 · book page 298 · b34 · [[#Evidence r312|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r313 · Raw 2260–2262 · PDF page 320 · book page 298 · b35 · [[#Evidence r313|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r314 · Raw 2266–2268 · PDF page 320 · book page 298 · b36 · [[#Evidence r314|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r315 · Raw 2272–2274 · PDF page 320 · book page 298 · b37 · [[#Evidence r315|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r316 · Raw 2278–2281 · PDF page 320 · book page 298 · b38 · [[#Evidence r316|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r317 · Raw 2285–2287 · PDF page 320 · book page 298 · b39 · [[#Evidence r317|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r318 · Raw 2291–2294 · PDF page 320 · book page 298 · b40 · [[#Evidence r318|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r319 · Raw 2298–2302 · PDF page 320 · book page 298 · b41 · [[#Evidence r319|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r320 · Raw 2306–2308 · PDF page 320 · book page 298 · b42 · [[#Evidence r320|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r321 · Raw 2312–2314 · PDF page 320 · book page 298 · b43 · [[#Evidence r321|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r322 · Raw 2318–2320 · PDF page 320 · book page 298 · b44 · [[#Evidence r322|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r323 · Raw 2324–2327 · PDF page 320 · book page 298 · b45 · [[#Evidence r323|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r324 · Raw 2331–2333 · PDF page 320 · book page 298 · b46 · [[#Evidence r324|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r325 · Raw 2337–2340 · PDF page 320 · book page 298 · b47 · [[#Evidence r325|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r326 · Raw 2344–2348 · PDF page 320 · book page 298 · b48 · [[#Evidence r326|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r327 · Raw 2352–2354 · PDF page 320 · book page 298 · b49 · [[#Evidence r327|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r328 · Raw 2358–2361 · PDF page 320 · book page 298 · b50 · [[#Evidence r328|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r329 · Raw 2365–2369 · PDF page 320 · book page 298 · b51 · [[#Evidence r329|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r330 · Raw 2373–2375 · PDF page 320 · book page 298 · b52 · [[#Evidence r330|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r331 · Raw 2379–2381 · PDF page 320 · book page 298 · b53 · [[#Evidence r331|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r332 · Raw 2385–2387 · PDF page 320 · book page 298 · b54 · [[#Evidence r332|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r333 · Raw 2391–2393 · PDF page 320 · book page 298 · b55 · [[#Evidence r333|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r334 · Raw 2397–2399 · PDF page 320 · book page 298 · b56 · [[#Evidence r334|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r335 · Raw 2403–2405 · PDF page 320 · book page 298 · b57 · [[#Evidence r335|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r336 · Raw 2409–2411 · PDF page 320 · book page 298 · b58 · [[#Evidence r336|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r337 · Raw 2415–2417 · PDF page 320 · book page 298 · b59 · [[#Evidence r337|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r338 · Raw 2421–2424 · PDF page 320 · book page 298 · b60 · [[#Evidence r338|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r339 · Raw 2428–2430 · PDF page 320 · book page 298 · b61 · [[#Evidence r339|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r340 · Raw 2434–2436 · PDF page 320 · book page 298 · b62 · [[#Evidence r340|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r341 · Raw 2440–2442 · PDF page 320 · book page 298 · b63 · [[#Evidence r341|evidence]] for [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r342 · Raw 2446–2448 · PDF page 320 · book page 298 · b64 · [[#Evidence r342|evidence]] for [[#^a-7621c18df135|a-7621c18df135]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r343 · Raw 2452–2463 · PDF page 320 · book page 298 · b65 · [[#Evidence r343|evidence]] for [[#^a-7621c18df135|a-7621c18df135]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r344 · Raw 2467–2469 · PDF page 320 · book page 298 · b66 · [[#Evidence r344|evidence]] for [[#^a-7621c18df135|a-7621c18df135]] [[#^a-4330ee976b4c|a-4330ee976b4c]]
- r345 · Raw 2473–2473 · PDF page 320 · book page 298 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r346 · Raw 2477–2480 · PDF page 321 · book page 299 · b01 · navigation · Running heading or folio retained at its original page.
- r347 · Raw 2484–2487 · PDF page 321 · book page 299 · b02 · [[#Evidence r347|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r348 · Raw 2491–2493 · PDF page 321 · book page 299 · b03 · [[#Evidence r348|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r349 · Raw 2497–2499 · PDF page 321 · book page 299 · b04 · [[#Evidence r349|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r350 · Raw 2503–2505 · PDF page 321 · book page 299 · b05 · [[#Evidence r350|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r351 · Raw 2509–2511 · PDF page 321 · book page 299 · b06 · [[#Evidence r351|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r352 · Raw 2515–2517 · PDF page 321 · book page 299 · b07 · [[#Evidence r352|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r353 · Raw 2521–2523 · PDF page 321 · book page 299 · b08 · [[#Evidence r353|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r354 · Raw 2527–2529 · PDF page 321 · book page 299 · b09 · [[#Evidence r354|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r355 · Raw 2533–2535 · PDF page 321 · book page 299 · b10 · [[#Evidence r355|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r356 · Raw 2539–2543 · PDF page 321 · book page 299 · b11 · [[#Evidence r356|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r357 · Raw 2547–2549 · PDF page 321 · book page 299 · b12 · [[#Evidence r357|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r358 · Raw 2553–2555 · PDF page 321 · book page 299 · b13 · [[#Evidence r358|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r359 · Raw 2559–2561 · PDF page 321 · book page 299 · b14 · [[#Evidence r359|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r360 · Raw 2565–2567 · PDF page 321 · book page 299 · b15 · [[#Evidence r360|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r361 · Raw 2571–2573 · PDF page 321 · book page 299 · b16 · [[#Evidence r361|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r362 · Raw 2577–2579 · PDF page 321 · book page 299 · b17 · [[#Evidence r362|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r363 · Raw 2583–2585 · PDF page 321 · book page 299 · b18 · [[#Evidence r363|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r364 · Raw 2589–2592 · PDF page 321 · book page 299 · b19 · [[#Evidence r364|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r365 · Raw 2596–2598 · PDF page 321 · book page 299 · b20 · [[#Evidence r365|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r366 · Raw 2602–2604 · PDF page 321 · book page 299 · b21 · [[#Evidence r366|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r367 · Raw 2608–2610 · PDF page 321 · book page 299 · b22 · [[#Evidence r367|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r368 · Raw 2614–2617 · PDF page 321 · book page 299 · b23 · [[#Evidence r368|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r369 · Raw 2621–2623 · PDF page 321 · book page 299 · b24 · [[#Evidence r369|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r370 · Raw 2627–2629 · PDF page 321 · book page 299 · b25 · [[#Evidence r370|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r371 · Raw 2633–2635 · PDF page 321 · book page 299 · b26 · [[#Evidence r371|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r372 · Raw 2639–2643 · PDF page 321 · book page 299 · b27 · [[#Evidence r372|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r373 · Raw 2647–2651 · PDF page 321 · book page 299 · b28 · [[#Evidence r373|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r374 · Raw 2655–2657 · PDF page 321 · book page 299 · b29 · [[#Evidence r374|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r375 · Raw 2661–2668 · PDF page 321 · book page 299 · b30 · [[#Evidence r375|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r376 · Raw 2672–2679 · PDF page 321 · book page 299 · b31 · [[#Evidence r376|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r377 · Raw 2683–2686 · PDF page 321 · book page 299 · b32 · [[#Evidence r377|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r378 · Raw 2690–2695 · PDF page 321 · book page 299 · b33 · [[#Evidence r378|evidence]] for [[#^a-cee423990e01|a-cee423990e01]] [[#^a-cc93ec16b558|a-cc93ec16b558]] [[#^a-642f73856196|a-642f73856196]]
- r379 · Raw 2699–2702 · PDF page 321 · book page 299 · b34 · [[#Evidence r379|evidence]] for [[#^a-449de94f53a2|a-449de94f53a2]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r380 · Raw 2706–2715 · PDF page 321 · book page 299 · b35 · [[#Evidence r380|evidence]] for [[#^a-449de94f53a2|a-449de94f53a2]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r381 · Raw 2719–2724 · PDF page 321 · book page 299 · b36 · [[#Evidence r381|evidence]] for [[#^a-449de94f53a2|a-449de94f53a2]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r382 · Raw 2728–2730 · PDF page 321 · book page 299 · b37 · [[#Evidence r382|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r383 · Raw 2734–2737 · PDF page 321 · book page 299 · b38 · [[#Evidence r383|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r384 · Raw 2741–2744 · PDF page 321 · book page 299 · b39 · [[#Evidence r384|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r385 · Raw 2748–2751 · PDF page 321 · book page 299 · b40 · [[#Evidence r385|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r386 · Raw 2755–2758 · PDF page 321 · book page 299 · b41 · [[#Evidence r386|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r387 · Raw 2762–2765 · PDF page 321 · book page 299 · b42 · [[#Evidence r387|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r388 · Raw 2769–2772 · PDF page 321 · book page 299 · b43 · [[#Evidence r388|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r389 · Raw 2776–2779 · PDF page 321 · book page 299 · b44 · [[#Evidence r389|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r390 · Raw 2783–2786 · PDF page 321 · book page 299 · b45 · [[#Evidence r390|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r391 · Raw 2790–2793 · PDF page 321 · book page 299 · b46 · [[#Evidence r391|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r392 · Raw 2797–2805 · PDF page 321 · book page 299 · b47 · [[#Evidence r392|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r393 · Raw 2809–2812 · PDF page 321 · book page 299 · b48 · [[#Evidence r393|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r394 · Raw 2816–2819 · PDF page 321 · book page 299 · b49 · [[#Evidence r394|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r395 · Raw 2823–2826 · PDF page 321 · book page 299 · b50 · [[#Evidence r395|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r396 · Raw 2830–2832 · PDF page 321 · book page 299 · b51 · [[#Evidence r396|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r397 · Raw 2836–2840 · PDF page 321 · book page 299 · b52 · [[#Evidence r397|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r398 · Raw 2844–2847 · PDF page 321 · book page 299 · b53 · [[#Evidence r398|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r399 · Raw 2851–2853 · PDF page 321 · book page 299 · b54 · [[#Evidence r399|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r400 · Raw 2857–2859 · PDF page 321 · book page 299 · b55 · [[#Evidence r400|evidence]] for [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r401 · Raw 2863–2863 · PDF page 321 · book page 299 · visual evidence · [[#Evidence r401|evidence]] for [[#^a-cee423990e01|a-cee423990e01]]
- r402 · Raw 2867–2870 · PDF page 322 · book page 300 · b01 · navigation · Running heading or folio retained at its original page.
- r403 · Raw 2874–2876 · PDF page 322 · book page 300 · b02 · [[#Evidence r403|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r404 · Raw 2880–2883 · PDF page 322 · book page 300 · b03 · [[#Evidence r404|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r405 · Raw 2887–2891 · PDF page 322 · book page 300 · b04 · [[#Evidence r405|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r406 · Raw 2895–2897 · PDF page 322 · book page 300 · b05 · [[#Evidence r406|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r407 · Raw 2901–2905 · PDF page 322 · book page 300 · b06 · [[#Evidence r407|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]] [[#^a-c9944ed14a70|a-c9944ed14a70]]
- r408 · Raw 2909–2911 · PDF page 322 · book page 300 · b07 · [[#Evidence r408|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]]
- r409 · Raw 2915–2917 · PDF page 322 · book page 300 · b08 · [[#Evidence r409|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]]
- r410 · Raw 2921–2923 · PDF page 322 · book page 300 · b09 · [[#Evidence r410|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]]
- r411 · Raw 2927–2929 · PDF page 322 · book page 300 · b10 · [[#Evidence r411|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]]
- r412 · Raw 2933–2935 · PDF page 322 · book page 300 · b11 · [[#Evidence r412|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]]
- r413 · Raw 2939–2941 · PDF page 322 · book page 300 · b12 · [[#Evidence r413|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]]
- r414 · Raw 2945–2947 · PDF page 322 · book page 300 · b13 · [[#Evidence r414|evidence]] for [[#^a-270bc55a035a|a-270bc55a035a]]
- r415 · Raw 2951–2954 · PDF page 322 · book page 300 · b14 · [[#Evidence r415|evidence]] for [[#^a-3d3ce706a943|a-3d3ce706a943]] [[#^a-270bc55a035a|a-270bc55a035a]]
- r416 · Raw 2958–2961 · PDF page 322 · book page 300 · b15 · [[#Evidence r416|evidence]] for [[#^a-3d3ce706a943|a-3d3ce706a943]] [[#^a-270bc55a035a|a-270bc55a035a]]
- r417 · Raw 2965–2967 · PDF page 322 · book page 300 · b16 · [[#Evidence r417|evidence]] for [[#^a-3d3ce706a943|a-3d3ce706a943]] [[#^a-270bc55a035a|a-270bc55a035a]]
- r418 · Raw 2971–2974 · PDF page 322 · book page 300 · b17 · [[#Evidence r418|evidence]] for [[#^a-3d3ce706a943|a-3d3ce706a943]] [[#^a-270bc55a035a|a-270bc55a035a]]
- r419 · Raw 2978–2980 · PDF page 322 · book page 300 · b18 · [[#Evidence r419|evidence]] for [[#^a-3d3ce706a943|a-3d3ce706a943]] [[#^a-270bc55a035a|a-270bc55a035a]]
- r420 · Raw 2984–2986 · PDF page 322 · book page 300 · b19 · [[#Evidence r420|evidence]] for [[#^a-3d3ce706a943|a-3d3ce706a943]] [[#^a-270bc55a035a|a-270bc55a035a]]
- r421 · Raw 2990–2999 · PDF page 322 · book page 300 · b20 · [[#Evidence r421|evidence]] for [[#^a-449de94f53a2|a-449de94f53a2]] [[#^a-2f70702dfe32|a-2f70702dfe32]] [[#^a-3d3ce706a943|a-3d3ce706a943]] [[#^a-270bc55a035a|a-270bc55a035a]]
- r422 · Raw 3003–3005 · PDF page 322 · book page 300 · b21 · [[#Evidence r422|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r423 · Raw 3009–3014 · PDF page 322 · book page 300 · b22 · [[#Evidence r423|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r424 · Raw 3018–3020 · PDF page 322 · book page 300 · b23 · [[#Evidence r424|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r425 · Raw 3024–3039 · PDF page 322 · book page 300 · b24 · [[#Evidence r425|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r426 · Raw 3043–3048 · PDF page 322 · book page 300 · b25 · [[#Evidence r426|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r427 · Raw 3052–3054 · PDF page 322 · book page 300 · b26 · [[#Evidence r427|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r428 · Raw 3058–3061 · PDF page 322 · book page 300 · b27 · [[#Evidence r428|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r429 · Raw 3065–3071 · PDF page 322 · book page 300 · b28 · [[#Evidence r429|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r430 · Raw 3075–3078 · PDF page 322 · book page 300 · b29 · [[#Evidence r430|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r431 · Raw 3082–3084 · PDF page 322 · book page 300 · b30 · [[#Evidence r431|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r432 · Raw 3088–3091 · PDF page 322 · book page 300 · b31 · [[#Evidence r432|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]] [[#^a-1cceeb2f8765|a-1cceeb2f8765]]
- r433 · Raw 3095–3095 · PDF page 322 · book page 300 · visual evidence · [[#Evidence r433|evidence]] for [[#^a-2f70702dfe32|a-2f70702dfe32]]
- r434 · Raw 3099–3102 · PDF page 323 · book page 301 · b01 · navigation · Running heading or folio retained at its original page.
- r435 · Raw 3106–3111 · PDF page 323 · book page 301 · b02 · [[#Evidence r435|evidence]] for [[#^a-87946d7b34fe|a-87946d7b34fe]] [[#^a-dba7bbbd3e2a|a-dba7bbbd3e2a]]
- r436 · Raw 3115–3117 · PDF page 323 · book page 301 · b03 · [[#Evidence r436|evidence]] for [[#^a-dba7bbbd3e2a|a-dba7bbbd3e2a]]
- r437 · Raw 3121–3127 · PDF page 323 · book page 301 · b04 · [[#Evidence r437|evidence]] for [[#^a-dba7bbbd3e2a|a-dba7bbbd3e2a]]
- r438 · Raw 3131–3136 · PDF page 323 · book page 301 · b05 · [[#Evidence r438|evidence]] for [[#^a-87946d7b34fe|a-87946d7b34fe]] [[#^a-dba7bbbd3e2a|a-dba7bbbd3e2a]]
- r439 · Raw 3140–3143 · PDF page 323 · book page 301 · b06 · [[#Evidence r439|evidence]] for [[#^a-81273a8945b3|a-81273a8945b3]] [[#^a-06b856dcb07c|a-06b856dcb07c]]
- r440 · Raw 3147–3156 · PDF page 323 · book page 301 · b07 · [[#Evidence r440|evidence]] for [[#^a-81273a8945b3|a-81273a8945b3]] [[#^a-06b856dcb07c|a-06b856dcb07c]]
- r441 · Raw 3160–3163 · PDF page 323 · book page 301 · b08 · [[#Evidence r441|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r442 · Raw 3167–3169 · PDF page 323 · book page 301 · b09 · [[#Evidence r442|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r443 · Raw 3173–3175 · PDF page 323 · book page 301 · b10 · [[#Evidence r443|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r444 · Raw 3179–3181 · PDF page 323 · book page 301 · b11 · [[#Evidence r444|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r445 · Raw 3185–3189 · PDF page 323 · book page 301 · b12 · [[#Evidence r445|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r446 · Raw 3193–3195 · PDF page 323 · book page 301 · b13 · [[#Evidence r446|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r447 · Raw 3199–3201 · PDF page 323 · book page 301 · b14 · [[#Evidence r447|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r448 · Raw 3205–3219 · PDF page 323 · book page 301 · b15 · [[#Evidence r448|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r449 · Raw 3223–3223 · PDF page 323 · book page 301 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r450 · Raw 3227–3230 · PDF page 324 · book page 302 · b01 · navigation · Running heading or folio retained at its original page.
- r451 · Raw 3234–3236 · PDF page 324 · book page 302 · b02 · [[#Evidence r451|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r452 · Raw 3240–3242 · PDF page 324 · book page 302 · b03 · [[#Evidence r452|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r453 · Raw 3246–3248 · PDF page 324 · book page 302 · b04 · [[#Evidence r453|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r454 · Raw 3252–3254 · PDF page 324 · book page 302 · b05 · [[#Evidence r454|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r455 · Raw 3258–3260 · PDF page 324 · book page 302 · b06 · [[#Evidence r455|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r456 · Raw 3264–3266 · PDF page 324 · book page 302 · b07 · [[#Evidence r456|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r457 · Raw 3270–3272 · PDF page 324 · book page 302 · b08 · [[#Evidence r457|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r458 · Raw 3276–3278 · PDF page 324 · book page 302 · b09 · [[#Evidence r458|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r459 · Raw 3282–3284 · PDF page 324 · book page 302 · b10 · [[#Evidence r459|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r460 · Raw 3288–3290 · PDF page 324 · book page 302 · b11 · [[#Evidence r460|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r461 · Raw 3294–3296 · PDF page 324 · book page 302 · b12 · [[#Evidence r461|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r462 · Raw 3300–3302 · PDF page 324 · book page 302 · b13 · [[#Evidence r462|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r463 · Raw 3306–3308 · PDF page 324 · book page 302 · b14 · [[#Evidence r463|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r464 · Raw 3312–3314 · PDF page 324 · book page 302 · b15 · [[#Evidence r464|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r465 · Raw 3318–3320 · PDF page 324 · book page 302 · b16 · [[#Evidence r465|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r466 · Raw 3324–3326 · PDF page 324 · book page 302 · b17 · [[#Evidence r466|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r467 · Raw 3330–3332 · PDF page 324 · book page 302 · b18 · [[#Evidence r467|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r468 · Raw 3336–3338 · PDF page 324 · book page 302 · b19 · [[#Evidence r468|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r469 · Raw 3342–3345 · PDF page 324 · book page 302 · b20 · [[#Evidence r469|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r470 · Raw 3349–3351 · PDF page 324 · book page 302 · b21 · [[#Evidence r470|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r471 · Raw 3355–3357 · PDF page 324 · book page 302 · b22 · [[#Evidence r471|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r472 · Raw 3361–3364 · PDF page 324 · book page 302 · b23 · [[#Evidence r472|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r473 · Raw 3368–3370 · PDF page 324 · book page 302 · b24 · [[#Evidence r473|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r474 · Raw 3374–3376 · PDF page 324 · book page 302 · b25 · [[#Evidence r474|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r475 · Raw 3380–3382 · PDF page 324 · book page 302 · b26 · [[#Evidence r475|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r476 · Raw 3386–3389 · PDF page 324 · book page 302 · b27 · [[#Evidence r476|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r477 · Raw 3393–3395 · PDF page 324 · book page 302 · b28 · [[#Evidence r477|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r478 · Raw 3399–3401 · PDF page 324 · book page 302 · b29 · [[#Evidence r478|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r479 · Raw 3405–3408 · PDF page 324 · book page 302 · b30 · [[#Evidence r479|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r480 · Raw 3412–3418 · PDF page 324 · book page 302 · b31 · [[#Evidence r480|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r481 · Raw 3422–3429 · PDF page 324 · book page 302 · b32 · [[#Evidence r481|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r482 · Raw 3433–3438 · PDF page 324 · book page 302 · b33 · [[#Evidence r482|evidence]] for [[#^a-81273a8945b3|a-81273a8945b3]] [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r483 · Raw 3442–3444 · PDF page 324 · book page 302 · b34 · [[#Evidence r483|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r484 · Raw 3448–3451 · PDF page 324 · book page 302 · b35 · [[#Evidence r484|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r485 · Raw 3455–3457 · PDF page 324 · book page 302 · b36 · [[#Evidence r485|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r486 · Raw 3461–3464 · PDF page 324 · book page 302 · b37 · [[#Evidence r486|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r487 · Raw 3468–3470 · PDF page 324 · book page 302 · b38 · [[#Evidence r487|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r488 · Raw 3474–3476 · PDF page 324 · book page 302 · b39 · [[#Evidence r488|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r489 · Raw 3480–3482 · PDF page 324 · book page 302 · b40 · [[#Evidence r489|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r490 · Raw 3486–3489 · PDF page 324 · book page 302 · b41 · [[#Evidence r490|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r491 · Raw 3493–3495 · PDF page 324 · book page 302 · b42 · [[#Evidence r491|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r492 · Raw 3499–3501 · PDF page 324 · book page 302 · b43 · [[#Evidence r492|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r493 · Raw 3505–3507 · PDF page 324 · book page 302 · b44 · [[#Evidence r493|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r494 · Raw 3511–3514 · PDF page 324 · book page 302 · b45 · [[#Evidence r494|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r495 · Raw 3518–3520 · PDF page 324 · book page 302 · b46 · [[#Evidence r495|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r496 · Raw 3524–3526 · PDF page 324 · book page 302 · b47 · [[#Evidence r496|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r497 · Raw 3530–3532 · PDF page 324 · book page 302 · b48 · [[#Evidence r497|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r498 · Raw 3536–3538 · PDF page 324 · book page 302 · b49 · [[#Evidence r498|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r499 · Raw 3542–3544 · PDF page 324 · book page 302 · b50 · [[#Evidence r499|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r500 · Raw 3548–3550 · PDF page 324 · book page 302 · b51 · [[#Evidence r500|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r501 · Raw 3554–3556 · PDF page 324 · book page 302 · b52 · [[#Evidence r501|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r502 · Raw 3560–3562 · PDF page 324 · book page 302 · b53 · [[#Evidence r502|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r503 · Raw 3566–3568 · PDF page 324 · book page 302 · b54 · [[#Evidence r503|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r504 · Raw 3572–3574 · PDF page 324 · book page 302 · b55 · [[#Evidence r504|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r505 · Raw 3578–3580 · PDF page 324 · book page 302 · b56 · [[#Evidence r505|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r506 · Raw 3584–3586 · PDF page 324 · book page 302 · b57 · [[#Evidence r506|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r507 · Raw 3590–3592 · PDF page 324 · book page 302 · b58 · [[#Evidence r507|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r508 · Raw 3596–3598 · PDF page 324 · book page 302 · b59 · [[#Evidence r508|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r509 · Raw 3602–3604 · PDF page 324 · book page 302 · b60 · [[#Evidence r509|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r510 · Raw 3608–3610 · PDF page 324 · book page 302 · b61 · [[#Evidence r510|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r511 · Raw 3614–3616 · PDF page 324 · book page 302 · b62 · [[#Evidence r511|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r512 · Raw 3620–3623 · PDF page 324 · book page 302 · b63 · [[#Evidence r512|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r513 · Raw 3627–3629 · PDF page 324 · book page 302 · b64 · [[#Evidence r513|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r514 · Raw 3633–3635 · PDF page 324 · book page 302 · b65 · [[#Evidence r514|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r515 · Raw 3639–3642 · PDF page 324 · book page 302 · b66 · [[#Evidence r515|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r516 · Raw 3646–3649 · PDF page 324 · book page 302 · b67 · [[#Evidence r516|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r517 · Raw 3653–3656 · PDF page 324 · book page 302 · b68 · [[#Evidence r517|evidence]] for [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r518 · Raw 3660–3660 · PDF page 324 · book page 302 · visual evidence · metadata · Rendered page contains typography rules or equation strokes. Learning content is covered with the formula and text evidence.
- r519 · Raw 3664–3667 · PDF page 325 · book page 303 · b01 · navigation · Running heading or folio retained at its original page.
- r520 · Raw 3671–3682 · PDF page 325 · book page 303 · b02 · [[#Evidence r520|evidence]] for [[#^a-81273a8945b3|a-81273a8945b3]] [[#^a-06b856dcb07c|a-06b856dcb07c]] [[#^a-d2786f7618fc|a-d2786f7618fc]]
- r521 · Raw 3686–3689 · PDF page 325 · book page 303 · b03 · [[#Evidence r521|evidence]] for [[#^a-a01762b0b9c4|a-a01762b0b9c4]] [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r522 · Raw 3693–3696 · PDF page 325 · book page 303 · b04 · [[#Evidence r522|evidence]] for [[#^a-a01762b0b9c4|a-a01762b0b9c4]] [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r523 · Raw 3700–3703 · PDF page 325 · book page 303 · b05 · [[#Evidence r523|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r524 · Raw 3707–3710 · PDF page 325 · book page 303 · b06 · [[#Evidence r524|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r525 · Raw 3714–3718 · PDF page 325 · book page 303 · b07 · [[#Evidence r525|evidence]] for [[#^a-a01762b0b9c4|a-a01762b0b9c4]] [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r526 · Raw 3722–3724 · PDF page 325 · book page 303 · b08 · [[#Evidence r526|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r527 · Raw 3728–3730 · PDF page 325 · book page 303 · b09 · [[#Evidence r527|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r528 · Raw 3734–3738 · PDF page 325 · book page 303 · b10 · [[#Evidence r528|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r529 · Raw 3742–3744 · PDF page 325 · book page 303 · b11 · [[#Evidence r529|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r530 · Raw 3748–3750 · PDF page 325 · book page 303 · b12 · [[#Evidence r530|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r531 · Raw 3754–3756 · PDF page 325 · book page 303 · b13 · [[#Evidence r531|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r532 · Raw 3760–3762 · PDF page 325 · book page 303 · b14 · [[#Evidence r532|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r533 · Raw 3766–3768 · PDF page 325 · book page 303 · b15 · [[#Evidence r533|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r534 · Raw 3772–3774 · PDF page 325 · book page 303 · b16 · [[#Evidence r534|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r535 · Raw 3778–3785 · PDF page 325 · book page 303 · b17 · [[#Evidence r535|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r536 · Raw 3789–3792 · PDF page 325 · book page 303 · b18 · [[#Evidence r536|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r537 · Raw 3796–3798 · PDF page 325 · book page 303 · b19 · [[#Evidence r537|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r538 · Raw 3802–3804 · PDF page 325 · book page 303 · b20 · [[#Evidence r538|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r539 · Raw 3808–3811 · PDF page 325 · book page 303 · b21 · [[#Evidence r539|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r540 · Raw 3815–3817 · PDF page 325 · book page 303 · b22 · [[#Evidence r540|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r541 · Raw 3821–3825 · PDF page 325 · book page 303 · b23 · [[#Evidence r541|evidence]] for [[#^a-04e751f37ebf|a-04e751f37ebf]]
- r542 · Raw 3829–3829 · PDF page 325 · book page 303 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r543 · Raw 3833–3836 · PDF page 326 · book page 304 · b01 · navigation · Running heading or folio retained at its original page.
- r544 · Raw 3840–3842 · PDF page 326 · book page 304 · b02 · [[#Evidence r544|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r545 · Raw 3846–3848 · PDF page 326 · book page 304 · b03 · [[#Evidence r545|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r546 · Raw 3852–3854 · PDF page 326 · book page 304 · b04 · [[#Evidence r546|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r547 · Raw 3858–3860 · PDF page 326 · book page 304 · b05 · [[#Evidence r547|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r548 · Raw 3864–3866 · PDF page 326 · book page 304 · b06 · [[#Evidence r548|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r549 · Raw 3870–3872 · PDF page 326 · book page 304 · b07 · [[#Evidence r549|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r550 · Raw 3876–3878 · PDF page 326 · book page 304 · b08 · [[#Evidence r550|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r551 · Raw 3882–3884 · PDF page 326 · book page 304 · b09 · [[#Evidence r551|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r552 · Raw 3888–3890 · PDF page 326 · book page 304 · b10 · [[#Evidence r552|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r553 · Raw 3894–3896 · PDF page 326 · book page 304 · b11 · [[#Evidence r553|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r554 · Raw 3900–3902 · PDF page 326 · book page 304 · b12 · [[#Evidence r554|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r555 · Raw 3906–3908 · PDF page 326 · book page 304 · b13 · [[#Evidence r555|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r556 · Raw 3912–3914 · PDF page 326 · book page 304 · b14 · [[#Evidence r556|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r557 · Raw 3918–3920 · PDF page 326 · book page 304 · b15 · [[#Evidence r557|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r558 · Raw 3924–3926 · PDF page 326 · book page 304 · b16 · [[#Evidence r558|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r559 · Raw 3930–3932 · PDF page 326 · book page 304 · b17 · [[#Evidence r559|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r560 · Raw 3936–3938 · PDF page 326 · book page 304 · b18 · [[#Evidence r560|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]]
- r561 · Raw 3942–3944 · PDF page 326 · book page 304 · b19 · [[#Evidence r561|evidence]] for [[#^a-a01762b0b9c4|a-a01762b0b9c4]] [[#^a-b821ca276ace|a-b821ca276ace]]
- r562 · Raw 3948–3953 · PDF page 326 · book page 304 · b20 · [[#Evidence r562|evidence]] for [[#^a-a01762b0b9c4|a-a01762b0b9c4]] [[#^a-b821ca276ace|a-b821ca276ace]]
- r563 · Raw 3957–3962 · PDF page 326 · book page 304 · b21 · [[#Evidence r563|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]] [[#^a-50f6cb279f24|a-50f6cb279f24]]
- r564 · Raw 3966–3968 · PDF page 326 · book page 304 · b22 · [[#Evidence r564|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r565 · Raw 3972–3974 · PDF page 326 · book page 304 · b23 · [[#Evidence r565|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r566 · Raw 3978–3980 · PDF page 326 · book page 304 · b24 · [[#Evidence r566|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r567 · Raw 3984–3986 · PDF page 326 · book page 304 · b25 · [[#Evidence r567|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r568 · Raw 3990–3992 · PDF page 326 · book page 304 · b26 · [[#Evidence r568|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r569 · Raw 3996–3998 · PDF page 326 · book page 304 · b27 · [[#Evidence r569|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r570 · Raw 4002–4004 · PDF page 326 · book page 304 · b28 · [[#Evidence r570|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r571 · Raw 4008–4010 · PDF page 326 · book page 304 · b29 · [[#Evidence r571|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r572 · Raw 4014–4016 · PDF page 326 · book page 304 · b30 · [[#Evidence r572|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r573 · Raw 4020–4022 · PDF page 326 · book page 304 · b31 · [[#Evidence r573|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r574 · Raw 4026–4029 · PDF page 326 · book page 304 · b32 · [[#Evidence r574|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r575 · Raw 4033–4035 · PDF page 326 · book page 304 · b33 · [[#Evidence r575|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r576 · Raw 4039–4043 · PDF page 326 · book page 304 · b34 · [[#Evidence r576|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r577 · Raw 4047–4050 · PDF page 326 · book page 304 · b35 · [[#Evidence r577|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r578 · Raw 4054–4056 · PDF page 326 · book page 304 · b36 · [[#Evidence r578|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r579 · Raw 4060–4062 · PDF page 326 · book page 304 · b37 · [[#Evidence r579|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r580 · Raw 4066–4070 · PDF page 326 · book page 304 · b38 · [[#Evidence r580|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r581 · Raw 4074–4076 · PDF page 326 · book page 304 · b39 · [[#Evidence r581|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r582 · Raw 4080–4084 · PDF page 326 · book page 304 · b40 · [[#Evidence r582|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r583 · Raw 4088–4097 · PDF page 326 · book page 304 · b41 · [[#Evidence r583|evidence]] for [[#^a-70fc5fd9d276|a-70fc5fd9d276]] [[#^a-50f6cb279f24|a-50f6cb279f24]]
- r584 · Raw 4101–4101 · PDF page 326 · book page 304 · visual evidence · [[#Evidence r584|evidence]] for [[#^a-b821ca276ace|a-b821ca276ace]] [[#^a-70fc5fd9d276|a-70fc5fd9d276]]
- r585 · Raw 4105–4108 · PDF page 327 · book page 305 · b01 · navigation · Running heading or folio retained at its original page.
- r586 · Raw 4112–4115 · PDF page 327 · book page 305 · b02 · [[#Evidence r586|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r587 · Raw 4119–4124 · PDF page 327 · book page 305 · b03 · [[#Evidence r587|evidence]] for [[#^a-a01762b0b9c4|a-a01762b0b9c4]] [[#^a-473a67231a5c|a-473a67231a5c]]
- r588 · Raw 4128–4130 · PDF page 327 · book page 305 · b04 · [[#Evidence r588|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r589 · Raw 4134–4139 · PDF page 327 · book page 305 · b05 · [[#Evidence r589|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r590 · Raw 4143–4145 · PDF page 327 · book page 305 · b06 · [[#Evidence r590|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r591 · Raw 4149–4152 · PDF page 327 · book page 305 · b07 · [[#Evidence r591|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r592 · Raw 4156–4163 · PDF page 327 · book page 305 · b08 · [[#Evidence r592|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r593 · Raw 4167–4175 · PDF page 327 · book page 305 · b09 · [[#Evidence r593|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r594 · Raw 4179–4181 · PDF page 327 · book page 305 · b10 · [[#Evidence r594|evidence]] for [[#^a-40b4631bd6ce|a-40b4631bd6ce]] [[#^a-0569db4c42f4|a-0569db4c42f4]]
- r595 · Raw 4185–4189 · PDF page 327 · book page 305 · b11 · [[#Evidence r595|evidence]] for [[#^a-40b4631bd6ce|a-40b4631bd6ce]]
- r596 · Raw 4193–4202 · PDF page 327 · book page 305 · b12 · [[#Evidence r596|evidence]] for [[#^a-8152d13f3461|a-8152d13f3461]]
- r597 · Raw 4206–4212 · PDF page 327 · book page 305 · b13 · [[#Evidence r597|evidence]] for [[#^a-be3cb1b2d700|a-be3cb1b2d700]]
- r598 · Raw 4216–4216 · PDF page 327 · book page 305 · visual evidence · [[#Evidence r598|evidence]] for [[#^a-473a67231a5c|a-473a67231a5c]]
- r599 · Raw 4220–4223 · PDF page 328 · book page 306 · b01 · navigation · Running heading or folio retained at its original page.
- r600 · Raw 4227–4230 · PDF page 328 · book page 306 · b02 · [[#Evidence r600|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r601 · Raw 4234–4236 · PDF page 328 · book page 306 · b03 · [[#Evidence r601|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r602 · Raw 4240–4242 · PDF page 328 · book page 306 · b04 · [[#Evidence r602|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r603 · Raw 4246–4249 · PDF page 328 · book page 306 · b05 · [[#Evidence r603|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r604 · Raw 4253–4255 · PDF page 328 · book page 306 · b06 · [[#Evidence r604|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r605 · Raw 4259–4261 · PDF page 328 · book page 306 · b07 · [[#Evidence r605|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r606 · Raw 4265–4267 · PDF page 328 · book page 306 · b08 · [[#Evidence r606|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r607 · Raw 4271–4274 · PDF page 328 · book page 306 · b09 · [[#Evidence r607|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r608 · Raw 4278–4280 · PDF page 328 · book page 306 · b10 · [[#Evidence r608|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r609 · Raw 4284–4286 · PDF page 328 · book page 306 · b11 · [[#Evidence r609|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r610 · Raw 4290–4292 · PDF page 328 · book page 306 · b12 · [[#Evidence r610|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r611 · Raw 4296–4298 · PDF page 328 · book page 306 · b13 · [[#Evidence r611|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r612 · Raw 4302–4304 · PDF page 328 · book page 306 · b14 · [[#Evidence r612|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r613 · Raw 4308–4310 · PDF page 328 · book page 306 · b15 · [[#Evidence r613|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r614 · Raw 4314–4316 · PDF page 328 · book page 306 · b16 · [[#Evidence r614|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r615 · Raw 4320–4322 · PDF page 328 · book page 306 · b17 · [[#Evidence r615|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r616 · Raw 4326–4328 · PDF page 328 · book page 306 · b18 · [[#Evidence r616|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r617 · Raw 4332–4334 · PDF page 328 · book page 306 · b19 · [[#Evidence r617|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r618 · Raw 4338–4341 · PDF page 328 · book page 306 · b20 · [[#Evidence r618|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r619 · Raw 4345–4348 · PDF page 328 · book page 306 · b21 · [[#Evidence r619|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r620 · Raw 4352–4354 · PDF page 328 · book page 306 · b22 · [[#Evidence r620|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r621 · Raw 4358–4360 · PDF page 328 · book page 306 · b23 · [[#Evidence r621|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r622 · Raw 4364–4369 · PDF page 328 · book page 306 · b24 · [[#Evidence r622|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r623 · Raw 4373–4375 · PDF page 328 · book page 306 · b25 · [[#Evidence r623|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r624 · Raw 4379–4384 · PDF page 328 · book page 306 · b26 · [[#Evidence r624|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r625 · Raw 4388–4390 · PDF page 328 · book page 306 · b27 · [[#Evidence r625|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r626 · Raw 4394–4396 · PDF page 328 · book page 306 · b28 · [[#Evidence r626|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r627 · Raw 4400–4402 · PDF page 328 · book page 306 · b29 · [[#Evidence r627|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r628 · Raw 4406–4408 · PDF page 328 · book page 306 · b30 · [[#Evidence r628|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r629 · Raw 4412–4414 · PDF page 328 · book page 306 · b31 · [[#Evidence r629|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r630 · Raw 4418–4420 · PDF page 328 · book page 306 · b32 · [[#Evidence r630|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r631 · Raw 4424–4429 · PDF page 328 · book page 306 · b33 · [[#Evidence r631|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r632 · Raw 4433–4438 · PDF page 328 · book page 306 · b34 · [[#Evidence r632|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r633 · Raw 4442–4445 · PDF page 328 · book page 306 · b35 · [[#Evidence r633|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r634 · Raw 4449–4452 · PDF page 328 · book page 306 · b36 · [[#Evidence r634|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]]
- r635 · Raw 4456–4459 · PDF page 328 · book page 306 · b37 · [[#Evidence r635|evidence]] for [[#^a-8152d13f3461|a-8152d13f3461]] [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-15d34d338761|a-15d34d338761]] [[#^a-e15e247f5691|a-e15e247f5691]]
- r636 · Raw 4463–4468 · PDF page 328 · book page 306 · b38 · [[#Evidence r636|evidence]] for [[#^a-be3cb1b2d700|a-be3cb1b2d700]] [[#^a-c351cc309b3a|a-c351cc309b3a]] [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r637 · Raw 4472–4474 · PDF page 328 · book page 306 · b39 · [[#Evidence r637|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r638 · Raw 4478–4482 · PDF page 328 · book page 306 · b40 · [[#Evidence r638|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r639 · Raw 4486–4488 · PDF page 328 · book page 306 · b41 · [[#Evidence r639|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r640 · Raw 4492–4494 · PDF page 328 · book page 306 · b42 · [[#Evidence r640|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r641 · Raw 4498–4500 · PDF page 328 · book page 306 · b43 · [[#Evidence r641|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r642 · Raw 4504–4506 · PDF page 328 · book page 306 · b44 · [[#Evidence r642|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r643 · Raw 4510–4512 · PDF page 328 · book page 306 · b45 · [[#Evidence r643|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r644 · Raw 4516–4519 · PDF page 328 · book page 306 · b46 · [[#Evidence r644|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r645 · Raw 4523–4526 · PDF page 328 · book page 306 · b47 · [[#Evidence r645|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r646 · Raw 4530–4532 · PDF page 328 · book page 306 · b48 · [[#Evidence r646|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r647 · Raw 4536–4538 · PDF page 328 · book page 306 · b49 · [[#Evidence r647|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r648 · Raw 4542–4545 · PDF page 328 · book page 306 · b50 · [[#Evidence r648|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r649 · Raw 4549–4551 · PDF page 328 · book page 306 · b51 · [[#Evidence r649|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r650 · Raw 4555–4557 · PDF page 328 · book page 306 · b52 · [[#Evidence r650|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r651 · Raw 4561–4563 · PDF page 328 · book page 306 · b53 · [[#Evidence r651|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r652 · Raw 4567–4569 · PDF page 328 · book page 306 · b54 · [[#Evidence r652|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r653 · Raw 4573–4575 · PDF page 328 · book page 306 · b55 · [[#Evidence r653|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r654 · Raw 4579–4581 · PDF page 328 · book page 306 · b56 · [[#Evidence r654|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r655 · Raw 4585–4597 · PDF page 328 · book page 306 · b57 · [[#Evidence r655|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r656 · Raw 4601–4604 · PDF page 328 · book page 306 · b58 · [[#Evidence r656|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r657 · Raw 4608–4613 · PDF page 328 · book page 306 · b59 · [[#Evidence r657|evidence]] for [[#^a-c351cc309b3a|a-c351cc309b3a]] [[#^a-18aba4d33f71|a-18aba4d33f71]] [[#^a-4df934100543|a-4df934100543]]
- r658 · Raw 4617–4617 · PDF page 328 · book page 306 · visual evidence · [[#Evidence r658|evidence]] for [[#^a-18aba4d33f71|a-18aba4d33f71]]
- r659 · Raw 4621–4624 · PDF page 329 · book page 307 · b01 · navigation · Running heading or folio retained at its original page.
- r660 · Raw 4628–4630 · PDF page 329 · book page 307 · b02 · [[#Evidence r660|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r661 · Raw 4634–4639 · PDF page 329 · book page 307 · b03 · [[#Evidence r661|evidence]] for [[#^a-be3cb1b2d700|a-be3cb1b2d700]] [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r662 · Raw 4643–4645 · PDF page 329 · book page 307 · b04 · [[#Evidence r662|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r663 · Raw 4649–4658 · PDF page 329 · book page 307 · b05 · [[#Evidence r663|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r664 · Raw 4662–4671 · PDF page 329 · book page 307 · b06 · [[#Evidence r664|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r665 · Raw 4675–4680 · PDF page 329 · book page 307 · b07 · [[#Evidence r665|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r666 · Raw 4684–4686 · PDF page 329 · book page 307 · b08 · [[#Evidence r666|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r667 · Raw 4690–4693 · PDF page 329 · book page 307 · b09 · [[#Evidence r667|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r668 · Raw 4697–4703 · PDF page 329 · book page 307 · b10 · [[#Evidence r668|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r669 · Raw 4707–4710 · PDF page 329 · book page 307 · b11 · [[#Evidence r669|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r670 · Raw 4714–4717 · PDF page 329 · book page 307 · b12 · [[#Evidence r670|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r671 · Raw 4721–4723 · PDF page 329 · book page 307 · b13 · [[#Evidence r671|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r672 · Raw 4727–4731 · PDF page 329 · book page 307 · b14 · [[#Evidence r672|evidence]] for [[#^a-f9492335c038|a-f9492335c038]]
- r673 · Raw 4735–4738 · PDF page 329 · book page 307 · b15 · [[#Evidence r673|evidence]] for [[#^a-0422acb82a52|a-0422acb82a52]]
- r674 · Raw 4742–4744 · PDF page 329 · book page 307 · b16 · [[#Evidence r674|evidence]] for [[#^a-56f61e958fd7|a-56f61e958fd7]]
- r675 · Raw 4748–4755 · PDF page 329 · book page 307 · b17 · [[#Evidence r675|evidence]] for [[#^a-0422acb82a52|a-0422acb82a52]] [[#^a-56f61e958fd7|a-56f61e958fd7]]
- r676 · Raw 4759–4763 · PDF page 329 · book page 307 · b18 · [[#Evidence r676|evidence]] for [[#^a-56f61e958fd7|a-56f61e958fd7]]
- r677 · Raw 4767–4767 · PDF page 329 · book page 307 · visual evidence · [[#Evidence r677|evidence]] for [[#^a-9c373861dd8c|a-9c373861dd8c]]
- r678 · Raw 4771–4774 · PDF page 330 · book page 308 · b01 · navigation · Running heading or folio retained at its original page.
- r679 · Raw 4778–4780 · PDF page 330 · book page 308 · b02 · [[#Evidence r679|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r680 · Raw 4784–4786 · PDF page 330 · book page 308 · b03 · [[#Evidence r680|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r681 · Raw 4790–4792 · PDF page 330 · book page 308 · b04 · [[#Evidence r681|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r682 · Raw 4796–4798 · PDF page 330 · book page 308 · b05 · [[#Evidence r682|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r683 · Raw 4802–4805 · PDF page 330 · book page 308 · b06 · [[#Evidence r683|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r684 · Raw 4809–4811 · PDF page 330 · book page 308 · b07 · [[#Evidence r684|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r685 · Raw 4815–4817 · PDF page 330 · book page 308 · b08 · [[#Evidence r685|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r686 · Raw 4821–4823 · PDF page 330 · book page 308 · b09 · [[#Evidence r686|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r687 · Raw 4827–4829 · PDF page 330 · book page 308 · b10 · [[#Evidence r687|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r688 · Raw 4833–4836 · PDF page 330 · book page 308 · b11 · [[#Evidence r688|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r689 · Raw 4840–4844 · PDF page 330 · book page 308 · b12 · [[#Evidence r689|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r690 · Raw 4848–4850 · PDF page 330 · book page 308 · b13 · [[#Evidence r690|evidence]] for [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r691 · Raw 4854–4866 · PDF page 330 · book page 308 · b14 · [[#Evidence r691|evidence]] for [[#^a-0422acb82a52|a-0422acb82a52]] [[#^a-dfecbd01106f|a-dfecbd01106f]]
- r692 · Raw 4870–4875 · PDF page 330 · book page 308 · b15 · [[#Evidence r692|evidence]] for [[#^a-c730bfdea067|a-c730bfdea067]] [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r693 · Raw 4879–4881 · PDF page 330 · book page 308 · b16 · [[#Evidence r693|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r694 · Raw 4885–4888 · PDF page 330 · book page 308 · b17 · [[#Evidence r694|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r695 · Raw 4892–4894 · PDF page 330 · book page 308 · b18 · [[#Evidence r695|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r696 · Raw 4898–4900 · PDF page 330 · book page 308 · b19 · [[#Evidence r696|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r697 · Raw 4904–4906 · PDF page 330 · book page 308 · b20 · [[#Evidence r697|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r698 · Raw 4910–4912 · PDF page 330 · book page 308 · b21 · [[#Evidence r698|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r699 · Raw 4916–4918 · PDF page 330 · book page 308 · b22 · [[#Evidence r699|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r700 · Raw 4922–4924 · PDF page 330 · book page 308 · b23 · [[#Evidence r700|evidence]] for [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r701 · Raw 4928–4940 · PDF page 330 · book page 308 · b24 · [[#Evidence r701|evidence]] for [[#^a-c730bfdea067|a-c730bfdea067]] [[#^a-d045eea38d2b|a-d045eea38d2b]]
- r702 · Raw 4944–4946 · PDF page 330 · book page 308 · b25 · [[#Evidence r702|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r703 · Raw 4950–4953 · PDF page 330 · book page 308 · b26 · [[#Evidence r703|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r704 · Raw 4957–4959 · PDF page 330 · book page 308 · b27 · [[#Evidence r704|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r705 · Raw 4963–4965 · PDF page 330 · book page 308 · b28 · [[#Evidence r705|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r706 · Raw 4969–4971 · PDF page 330 · book page 308 · b29 · [[#Evidence r706|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r707 · Raw 4975–4977 · PDF page 330 · book page 308 · b30 · [[#Evidence r707|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r708 · Raw 4981–4983 · PDF page 330 · book page 308 · b31 · [[#Evidence r708|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r709 · Raw 4987–4989 · PDF page 330 · book page 308 · b32 · [[#Evidence r709|evidence]] for [[#^a-46323e882506|a-46323e882506]]
- r710 · Raw 4993–4995 · PDF page 330 · book page 308 · b33 · [[#Evidence r710|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r711 · Raw 4999–5001 · PDF page 330 · book page 308 · b34 · [[#Evidence r711|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r712 · Raw 5005–5008 · PDF page 330 · book page 308 · b35 · [[#Evidence r712|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r713 · Raw 5012–5014 · PDF page 330 · book page 308 · b36 · [[#Evidence r713|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r714 · Raw 5018–5020 · PDF page 330 · book page 308 · b37 · [[#Evidence r714|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r715 · Raw 5024–5026 · PDF page 330 · book page 308 · b38 · [[#Evidence r715|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r716 · Raw 5030–5032 · PDF page 330 · book page 308 · b39 · [[#Evidence r716|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r717 · Raw 5036–5038 · PDF page 330 · book page 308 · b40 · [[#Evidence r717|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r718 · Raw 5042–5044 · PDF page 330 · book page 308 · b41 · [[#Evidence r718|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r719 · Raw 5048–5050 · PDF page 330 · book page 308 · b42 · [[#Evidence r719|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r720 · Raw 5054–5056 · PDF page 330 · book page 308 · b43 · [[#Evidence r720|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r721 · Raw 5060–5063 · PDF page 330 · book page 308 · b44 · [[#Evidence r721|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r722 · Raw 5067–5069 · PDF page 330 · book page 308 · b45 · [[#Evidence r722|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r723 · Raw 5073–5075 · PDF page 330 · book page 308 · b46 · [[#Evidence r723|evidence]] for [[#^a-52b9f8996128|a-52b9f8996128]]
- r724 · Raw 5079–5079 · PDF page 330 · book page 308 · visual evidence · metadata · The rendered page has equation glyphs and a running rule. The equations are addressed by their text-block evidence.
- r725 · Raw 5083–5086 · PDF page 331 · book page 309 · b01 · navigation · Running heading or folio retained at its original page.
- r726 · Raw 5090–5092 · PDF page 331 · book page 309 · b02 · [[#Evidence r726|evidence]] for [[#^a-93a702e98d19|a-93a702e98d19]] [[#^a-0569db4c42f4|a-0569db4c42f4]]
- r727 · Raw 5096–5098 · PDF page 331 · book page 309 · b03 · [[#Evidence r727|evidence]] for [[#^a-93a702e98d19|a-93a702e98d19]]
- r728 · Raw 5102–5105 · PDF page 331 · book page 309 · b04 · [[#Evidence r728|evidence]] for [[#^a-93a702e98d19|a-93a702e98d19]]
- r729 · Raw 5109–5111 · PDF page 331 · book page 309 · b05 · [[#Evidence r729|evidence]] for [[#^a-93a702e98d19|a-93a702e98d19]]
- r730 · Raw 5115–5118 · PDF page 331 · book page 309 · b06 · [[#Evidence r730|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]] [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r731 · Raw 5122–5128 · PDF page 331 · book page 309 · b07 · [[#Evidence r731|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]] [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r732 · Raw 5132–5135 · PDF page 331 · book page 309 · b08 · [[#Evidence r732|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r733 · Raw 5139–5141 · PDF page 331 · book page 309 · b09 · [[#Evidence r733|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r734 · Raw 5145–5147 · PDF page 331 · book page 309 · b10 · [[#Evidence r734|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r735 · Raw 5151–5153 · PDF page 331 · book page 309 · b11 · [[#Evidence r735|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r736 · Raw 5157–5159 · PDF page 331 · book page 309 · b12 · [[#Evidence r736|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r737 · Raw 5163–5165 · PDF page 331 · book page 309 · b13 · [[#Evidence r737|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r738 · Raw 5169–5171 · PDF page 331 · book page 309 · b14 · [[#Evidence r738|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r739 · Raw 5175–5177 · PDF page 331 · book page 309 · b15 · [[#Evidence r739|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r740 · Raw 5181–5183 · PDF page 331 · book page 309 · b16 · [[#Evidence r740|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r741 · Raw 5187–5189 · PDF page 331 · book page 309 · b17 · [[#Evidence r741|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r742 · Raw 5193–5195 · PDF page 331 · book page 309 · b18 · [[#Evidence r742|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r743 · Raw 5199–5201 · PDF page 331 · book page 309 · b19 · [[#Evidence r743|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]]
- r744 · Raw 5205–5209 · PDF page 331 · book page 309 · b20 · [[#Evidence r744|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]] [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-aaf0ae4b8d6c|a-aaf0ae4b8d6c]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r745 · Raw 5213–5215 · PDF page 331 · book page 309 · b21 · [[#Evidence r745|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r746 · Raw 5219–5221 · PDF page 331 · book page 309 · b22 · [[#Evidence r746|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r747 · Raw 5225–5228 · PDF page 331 · book page 309 · b23 · [[#Evidence r747|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r748 · Raw 5232–5234 · PDF page 331 · book page 309 · b24 · [[#Evidence r748|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r749 · Raw 5238–5240 · PDF page 331 · book page 309 · b25 · [[#Evidence r749|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r750 · Raw 5244–5246 · PDF page 331 · book page 309 · b26 · [[#Evidence r750|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r751 · Raw 5250–5253 · PDF page 331 · book page 309 · b27 · [[#Evidence r751|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r752 · Raw 5257–5259 · PDF page 331 · book page 309 · b28 · [[#Evidence r752|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r753 · Raw 5263–5266 · PDF page 331 · book page 309 · b29 · [[#Evidence r753|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r754 · Raw 5270–5272 · PDF page 331 · book page 309 · b30 · [[#Evidence r754|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r755 · Raw 5276–5278 · PDF page 331 · book page 309 · b31 · [[#Evidence r755|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r756 · Raw 5282–5285 · PDF page 331 · book page 309 · b32 · [[#Evidence r756|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r757 · Raw 5289–5292 · PDF page 331 · book page 309 · b33 · [[#Evidence r757|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r758 · Raw 5296–5298 · PDF page 331 · book page 309 · b34 · [[#Evidence r758|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r759 · Raw 5302–5306 · PDF page 331 · book page 309 · b35 · [[#Evidence r759|evidence]] for [[#^a-e8e6c7092a6a|a-e8e6c7092a6a]]
- r760 · Raw 5310–5312 · PDF page 331 · book page 309 · b36 · [[#Evidence r760|evidence]] for [[#^a-96f951557aba|a-96f951557aba]]
- r761 · Raw 5316–5321 · PDF page 331 · book page 309 · b37 · [[#Evidence r761|evidence]] for [[#^a-96f951557aba|a-96f951557aba]]
- r762 · Raw 5325–5327 · PDF page 331 · book page 309 · b38 · [[#Evidence r762|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r763 · Raw 5331–5333 · PDF page 331 · book page 309 · b39 · [[#Evidence r763|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r764 · Raw 5337–5340 · PDF page 331 · book page 309 · b40 · [[#Evidence r764|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r765 · Raw 5344–5346 · PDF page 331 · book page 309 · b41 · [[#Evidence r765|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r766 · Raw 5350–5352 · PDF page 331 · book page 309 · b42 · [[#Evidence r766|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r767 · Raw 5356–5358 · PDF page 331 · book page 309 · b43 · [[#Evidence r767|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r768 · Raw 5362–5364 · PDF page 331 · book page 309 · b44 · [[#Evidence r768|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r769 · Raw 5368–5370 · PDF page 331 · book page 309 · b45 · [[#Evidence r769|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r770 · Raw 5374–5376 · PDF page 331 · book page 309 · b46 · [[#Evidence r770|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r771 · Raw 5380–5382 · PDF page 331 · book page 309 · b47 · [[#Evidence r771|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r772 · Raw 5386–5388 · PDF page 331 · book page 309 · b48 · [[#Evidence r772|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r773 · Raw 5392–5394 · PDF page 331 · book page 309 · b49 · [[#Evidence r773|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r774 · Raw 5398–5400 · PDF page 331 · book page 309 · b50 · [[#Evidence r774|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r775 · Raw 5404–5406 · PDF page 331 · book page 309 · b51 · [[#Evidence r775|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r776 · Raw 5410–5413 · PDF page 331 · book page 309 · b52 · [[#Evidence r776|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r777 · Raw 5417–5420 · PDF page 331 · book page 309 · b53 · [[#Evidence r777|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r778 · Raw 5424–5430 · PDF page 331 · book page 309 · b54 · [[#Evidence r778|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r779 · Raw 5434–5434 · PDF page 331 · book page 309 · visual evidence · metadata · Rendered page contains typography rules or equation strokes. Learning content is covered with the formula and text evidence.
- r780 · Raw 5438–5441 · PDF page 332 · book page 310 · b01 · navigation · Running heading or folio retained at its original page.
- r781 · Raw 5445–5447 · PDF page 332 · book page 310 · b02 · [[#Evidence r781|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r782 · Raw 5451–5453 · PDF page 332 · book page 310 · b03 · [[#Evidence r782|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r783 · Raw 5457–5459 · PDF page 332 · book page 310 · b04 · [[#Evidence r783|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r784 · Raw 5463–5465 · PDF page 332 · book page 310 · b05 · [[#Evidence r784|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r785 · Raw 5469–5471 · PDF page 332 · book page 310 · b06 · [[#Evidence r785|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r786 · Raw 5475–5477 · PDF page 332 · book page 310 · b07 · [[#Evidence r786|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r787 · Raw 5481–5483 · PDF page 332 · book page 310 · b08 · [[#Evidence r787|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r788 · Raw 5487–5489 · PDF page 332 · book page 310 · b09 · [[#Evidence r788|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r789 · Raw 5493–5495 · PDF page 332 · book page 310 · b10 · [[#Evidence r789|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r790 · Raw 5499–5502 · PDF page 332 · book page 310 · b11 · [[#Evidence r790|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r791 · Raw 5506–5509 · PDF page 332 · book page 310 · b12 · [[#Evidence r791|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r792 · Raw 5513–5516 · PDF page 332 · book page 310 · b13 · [[#Evidence r792|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r793 · Raw 5520–5523 · PDF page 332 · book page 310 · b14 · [[#Evidence r793|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r794 · Raw 5527–5529 · PDF page 332 · book page 310 · b15 · [[#Evidence r794|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r795 · Raw 5533–5535 · PDF page 332 · book page 310 · b16 · [[#Evidence r795|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r796 · Raw 5539–5541 · PDF page 332 · book page 310 · b17 · [[#Evidence r796|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r797 · Raw 5545–5547 · PDF page 332 · book page 310 · b18 · [[#Evidence r797|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r798 · Raw 5551–5553 · PDF page 332 · book page 310 · b19 · [[#Evidence r798|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r799 · Raw 5557–5559 · PDF page 332 · book page 310 · b20 · [[#Evidence r799|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r800 · Raw 5563–5565 · PDF page 332 · book page 310 · b21 · [[#Evidence r800|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r801 · Raw 5569–5572 · PDF page 332 · book page 310 · b22 · [[#Evidence r801|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r802 · Raw 5576–5579 · PDF page 332 · book page 310 · b23 · [[#Evidence r802|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r803 · Raw 5583–5586 · PDF page 332 · book page 310 · b24 · [[#Evidence r803|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r804 · Raw 5590–5592 · PDF page 332 · book page 310 · b25 · [[#Evidence r804|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r805 · Raw 5596–5598 · PDF page 332 · book page 310 · b26 · [[#Evidence r805|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r806 · Raw 5602–5604 · PDF page 332 · book page 310 · b27 · [[#Evidence r806|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r807 · Raw 5608–5610 · PDF page 332 · book page 310 · b28 · [[#Evidence r807|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r808 · Raw 5614–5616 · PDF page 332 · book page 310 · b29 · [[#Evidence r808|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r809 · Raw 5620–5622 · PDF page 332 · book page 310 · b30 · [[#Evidence r809|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r810 · Raw 5626–5628 · PDF page 332 · book page 310 · b31 · [[#Evidence r810|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r811 · Raw 5632–5634 · PDF page 332 · book page 310 · b32 · [[#Evidence r811|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r812 · Raw 5638–5640 · PDF page 332 · book page 310 · b33 · [[#Evidence r812|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r813 · Raw 5644–5646 · PDF page 332 · book page 310 · b34 · [[#Evidence r813|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r814 · Raw 5650–5652 · PDF page 332 · book page 310 · b35 · [[#Evidence r814|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r815 · Raw 5656–5658 · PDF page 332 · book page 310 · b36 · [[#Evidence r815|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r816 · Raw 5662–5664 · PDF page 332 · book page 310 · b37 · [[#Evidence r816|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r817 · Raw 5668–5670 · PDF page 332 · book page 310 · b38 · [[#Evidence r817|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r818 · Raw 5674–5676 · PDF page 332 · book page 310 · b39 · [[#Evidence r818|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r819 · Raw 5680–5683 · PDF page 332 · book page 310 · b40 · [[#Evidence r819|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r820 · Raw 5687–5690 · PDF page 332 · book page 310 · b41 · [[#Evidence r820|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r821 · Raw 5694–5697 · PDF page 332 · book page 310 · b42 · [[#Evidence r821|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]]
- r822 · Raw 5701–5706 · PDF page 332 · book page 310 · b43 · [[#Evidence r822|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r823 · Raw 5710–5712 · PDF page 332 · book page 310 · b44 · [[#Evidence r823|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r824 · Raw 5716–5718 · PDF page 332 · book page 310 · b45 · [[#Evidence r824|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r825 · Raw 5722–5724 · PDF page 332 · book page 310 · b46 · [[#Evidence r825|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r826 · Raw 5728–5730 · PDF page 332 · book page 310 · b47 · [[#Evidence r826|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r827 · Raw 5734–5736 · PDF page 332 · book page 310 · b48 · [[#Evidence r827|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r828 · Raw 5740–5743 · PDF page 332 · book page 310 · b49 · [[#Evidence r828|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r829 · Raw 5747–5750 · PDF page 332 · book page 310 · b50 · [[#Evidence r829|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r830 · Raw 5754–5756 · PDF page 332 · book page 310 · b51 · [[#Evidence r830|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r831 · Raw 5760–5762 · PDF page 332 · book page 310 · b52 · [[#Evidence r831|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r832 · Raw 5766–5770 · PDF page 332 · book page 310 · b53 · [[#Evidence r832|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r833 · Raw 5774–5776 · PDF page 332 · book page 310 · b54 · [[#Evidence r833|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r834 · Raw 5780–5782 · PDF page 332 · book page 310 · b55 · [[#Evidence r834|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r835 · Raw 5786–5789 · PDF page 332 · book page 310 · b56 · [[#Evidence r835|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r836 · Raw 5793–5796 · PDF page 332 · book page 310 · b57 · [[#Evidence r836|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r837 · Raw 5800–5802 · PDF page 332 · book page 310 · b58 · [[#Evidence r837|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r838 · Raw 5806–5808 · PDF page 332 · book page 310 · b59 · [[#Evidence r838|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r839 · Raw 5812–5814 · PDF page 332 · book page 310 · b60 · [[#Evidence r839|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r840 · Raw 5818–5821 · PDF page 332 · book page 310 · b61 · [[#Evidence r840|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r841 · Raw 5825–5827 · PDF page 332 · book page 310 · b62 · [[#Evidence r841|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r842 · Raw 5831–5833 · PDF page 332 · book page 310 · b63 · [[#Evidence r842|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r843 · Raw 5837–5840 · PDF page 332 · book page 310 · b64 · [[#Evidence r843|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r844 · Raw 5844–5847 · PDF page 332 · book page 310 · b65 · [[#Evidence r844|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r845 · Raw 5851–5853 · PDF page 332 · book page 310 · b66 · [[#Evidence r845|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r846 · Raw 5857–5859 · PDF page 332 · book page 310 · b67 · [[#Evidence r846|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r847 · Raw 5863–5868 · PDF page 332 · book page 310 · b68 · [[#Evidence r847|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r848 · Raw 5872–5874 · PDF page 332 · book page 310 · b69 · [[#Evidence r848|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r849 · Raw 5878–5880 · PDF page 332 · book page 310 · b70 · [[#Evidence r849|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r850 · Raw 5884–5886 · PDF page 332 · book page 310 · b71 · [[#Evidence r850|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r851 · Raw 5890–5893 · PDF page 332 · book page 310 · b72 · [[#Evidence r851|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r852 · Raw 5897–5900 · PDF page 332 · book page 310 · b73 · [[#Evidence r852|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r853 · Raw 5904–5906 · PDF page 332 · book page 310 · b74 · [[#Evidence r853|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r854 · Raw 5910–5912 · PDF page 332 · book page 310 · b75 · [[#Evidence r854|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r855 · Raw 5916–5918 · PDF page 332 · book page 310 · b76 · [[#Evidence r855|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r856 · Raw 5922–5924 · PDF page 332 · book page 310 · b77 · [[#Evidence r856|evidence]] for [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r857 · Raw 5928–5936 · PDF page 332 · book page 310 · b78 · [[#Evidence r857|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]] [[#^a-ba72002236e2|a-ba72002236e2]] [[#^a-ee861e95da21|a-ee861e95da21]]
- r858 · Raw 5940–5945 · PDF page 332 · book page 310 · b79 · [[#Evidence r858|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]]
- r859 · Raw 5949–5949 · PDF page 332 · book page 310 · visual evidence · metadata · Rendered page contains typography rules or equation strokes. Learning content is covered with the formula and text evidence.
- r860 · Raw 5953–5956 · PDF page 333 · book page 311 · b01 · navigation · Running heading or folio retained at its original page.
- r861 · Raw 5960–5962 · PDF page 333 · book page 311 · b02 · [[#Evidence r861|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r862 · Raw 5966–5968 · PDF page 333 · book page 311 · b03 · [[#Evidence r862|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r863 · Raw 5972–5974 · PDF page 333 · book page 311 · b04 · [[#Evidence r863|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r864 · Raw 5978–5980 · PDF page 333 · book page 311 · b05 · [[#Evidence r864|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r865 · Raw 5984–5986 · PDF page 333 · book page 311 · b06 · [[#Evidence r865|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r866 · Raw 5990–5992 · PDF page 333 · book page 311 · b07 · [[#Evidence r866|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r867 · Raw 5996–5998 · PDF page 333 · book page 311 · b08 · [[#Evidence r867|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r868 · Raw 6002–6004 · PDF page 333 · book page 311 · b09 · [[#Evidence r868|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r869 · Raw 6008–6010 · PDF page 333 · book page 311 · b10 · [[#Evidence r869|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r870 · Raw 6014–6016 · PDF page 333 · book page 311 · b11 · [[#Evidence r870|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r871 · Raw 6020–6022 · PDF page 333 · book page 311 · b12 · [[#Evidence r871|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r872 · Raw 6026–6028 · PDF page 333 · book page 311 · b13 · [[#Evidence r872|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r873 · Raw 6032–6034 · PDF page 333 · book page 311 · b14 · [[#Evidence r873|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r874 · Raw 6038–6040 · PDF page 333 · book page 311 · b15 · [[#Evidence r874|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r875 · Raw 6044–6046 · PDF page 333 · book page 311 · b16 · [[#Evidence r875|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r876 · Raw 6050–6052 · PDF page 333 · book page 311 · b17 · [[#Evidence r876|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r877 · Raw 6056–6058 · PDF page 333 · book page 311 · b18 · [[#Evidence r877|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r878 · Raw 6062–6064 · PDF page 333 · book page 311 · b19 · [[#Evidence r878|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r879 · Raw 6068–6071 · PDF page 333 · book page 311 · b20 · [[#Evidence r879|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-fb5eb3db1450|a-fb5eb3db1450]]
- r880 · Raw 6075–6077 · PDF page 333 · book page 311 · b21 · [[#Evidence r880|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r881 · Raw 6081–6083 · PDF page 333 · book page 311 · b22 · [[#Evidence r881|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r882 · Raw 6087–6090 · PDF page 333 · book page 311 · b23 · [[#Evidence r882|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r883 · Raw 6094–6096 · PDF page 333 · book page 311 · b24 · [[#Evidence r883|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r884 · Raw 6100–6103 · PDF page 333 · book page 311 · b25 · [[#Evidence r884|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r885 · Raw 6107–6109 · PDF page 333 · book page 311 · b26 · [[#Evidence r885|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r886 · Raw 6113–6115 · PDF page 333 · book page 311 · b27 · [[#Evidence r886|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r887 · Raw 6119–6122 · PDF page 333 · book page 311 · b28 · [[#Evidence r887|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r888 · Raw 6126–6129 · PDF page 333 · book page 311 · b29 · [[#Evidence r888|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r889 · Raw 6133–6135 · PDF page 333 · book page 311 · b30 · [[#Evidence r889|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r890 · Raw 6139–6141 · PDF page 333 · book page 311 · b31 · [[#Evidence r890|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r891 · Raw 6145–6148 · PDF page 333 · book page 311 · b32 · [[#Evidence r891|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r892 · Raw 6152–6155 · PDF page 333 · book page 311 · b33 · [[#Evidence r892|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r893 · Raw 6159–6163 · PDF page 333 · book page 311 · b34 · [[#Evidence r893|evidence]] for [[#^a-ef1d979dd243|a-ef1d979dd243]] [[#^a-0569db4c42f4|a-0569db4c42f4]]
- r894 · Raw 6167–6172 · PDF page 333 · book page 311 · b35 · [[#Evidence r894|evidence]] for [[#^a-ef1d979dd243|a-ef1d979dd243]]
- r895 · Raw 6176–6178 · PDF page 333 · book page 311 · b36 · [[#Evidence r895|evidence]] for [[#^a-2ab9325314d8|a-2ab9325314d8]]
- r896 · Raw 6182–6189 · PDF page 333 · book page 311 · b37 · [[#Evidence r896|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]] [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]] [[#^a-2ab9325314d8|a-2ab9325314d8]]
- r897 · Raw 6193–6196 · PDF page 333 · book page 311 · b38 · [[#Evidence r897|evidence]] for [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r898 · Raw 6200–6209 · PDF page 333 · book page 311 · b39 · [[#Evidence r898|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]] [[#^a-e3544e4f7614|a-e3544e4f7614]] [[#^a-f8e97f88b0e0|a-f8e97f88b0e0]]
- r899 · Raw 6213–6215 · PDF page 333 · book page 311 · b40 · [[#Evidence r899|evidence]] for [[#^a-6aa911953343|a-6aa911953343]]
- r900 · Raw 6219–6221 · PDF page 333 · book page 311 · b41 · [[#Evidence r900|evidence]] for [[#^a-6aa911953343|a-6aa911953343]]
- r901 · Raw 6225–6228 · PDF page 333 · book page 311 · b42 · [[#Evidence r901|evidence]] for [[#^a-6aa911953343|a-6aa911953343]]
- r902 · Raw 6232–6241 · PDF page 333 · book page 311 · b43 · [[#Evidence r902|evidence]] for [[#^a-40dd4553e661|a-40dd4553e661]] [[#^a-6aa911953343|a-6aa911953343]]
- r903 · Raw 6245–6245 · PDF page 333 · book page 311 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r904 · Raw 6249–6252 · PDF page 334 · book page 312 · b01 · navigation · Running heading or folio retained at its original page.
- r905 · Raw 6256–6268 · PDF page 334 · book page 312 · b02 · [[#Evidence r905|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]] [[#^a-40dd4553e661|a-40dd4553e661]]
- r906 · Raw 6272–6276 · PDF page 334 · book page 312 · b03 · [[#Evidence r906|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]]
- r907 · Raw 6280–6291 · PDF page 334 · book page 312 · b04 · [[#Evidence r907|evidence]] for [[#^a-16223f18b4ef|a-16223f18b4ef]]
- r908 · Raw 6295–6300 · PDF page 334 · book page 312 · b05 · [[#Evidence r908|evidence]] for [[#^a-387415a632d3|a-387415a632d3]] [[#^a-0569db4c42f4|a-0569db4c42f4]]
- r909 · Raw 6304–6307 · PDF page 334 · book page 312 · b06 · [[#Evidence r909|evidence]] for [[#^a-4b86934d0b56|a-4b86934d0b56]]
- r910 · Raw 6311–6321 · PDF page 334 · book page 312 · b07 · [[#Evidence r910|evidence]] for [[#^a-4b86934d0b56|a-4b86934d0b56]]
- r911 · Raw 6325–6330 · PDF page 334 · book page 312 · b08 · [[#Evidence r911|evidence]] for [[#^a-4b86934d0b56|a-4b86934d0b56]]
- r912 · Raw 6334–6334 · PDF page 334 · book page 312 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r913 · Raw 6338–6342 · PDF page 335 · book page 313 · b01 · navigation · Running heading or folio retained at its original page.
- r914 · Raw 6346–6348 · PDF page 335 · book page 313 · b02 · [[#Evidence r914|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r915 · Raw 6352–6354 · PDF page 335 · book page 313 · b03 · [[#Evidence r915|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r916 · Raw 6358–6360 · PDF page 335 · book page 313 · b04 · [[#Evidence r916|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r917 · Raw 6364–6366 · PDF page 335 · book page 313 · b05 · [[#Evidence r917|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r918 · Raw 6370–6372 · PDF page 335 · book page 313 · b06 · [[#Evidence r918|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r919 · Raw 6376–6378 · PDF page 335 · book page 313 · b07 · [[#Evidence r919|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r920 · Raw 6382–6384 · PDF page 335 · book page 313 · b08 · [[#Evidence r920|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r921 · Raw 6388–6390 · PDF page 335 · book page 313 · b09 · [[#Evidence r921|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r922 · Raw 6394–6396 · PDF page 335 · book page 313 · b10 · [[#Evidence r922|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r923 · Raw 6400–6402 · PDF page 335 · book page 313 · b11 · [[#Evidence r923|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r924 · Raw 6406–6408 · PDF page 335 · book page 313 · b12 · [[#Evidence r924|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r925 · Raw 6412–6414 · PDF page 335 · book page 313 · b13 · [[#Evidence r925|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r926 · Raw 6418–6420 · PDF page 335 · book page 313 · b14 · [[#Evidence r926|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r927 · Raw 6424–6426 · PDF page 335 · book page 313 · b15 · [[#Evidence r927|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r928 · Raw 6430–6432 · PDF page 335 · book page 313 · b16 · [[#Evidence r928|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r929 · Raw 6436–6438 · PDF page 335 · book page 313 · b17 · [[#Evidence r929|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r930 · Raw 6442–6444 · PDF page 335 · book page 313 · b18 · [[#Evidence r930|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r931 · Raw 6448–6450 · PDF page 335 · book page 313 · b19 · [[#Evidence r931|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r932 · Raw 6454–6456 · PDF page 335 · book page 313 · b20 · [[#Evidence r932|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r933 · Raw 6460–6462 · PDF page 335 · book page 313 · b21 · [[#Evidence r933|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r934 · Raw 6466–6468 · PDF page 335 · book page 313 · b22 · [[#Evidence r934|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r935 · Raw 6472–6475 · PDF page 335 · book page 313 · b23 · [[#Evidence r935|evidence]] for [[#^a-4b86934d0b56|a-4b86934d0b56]] [[#^a-9c67e927932a|a-9c67e927932a]] [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r936 · Raw 6479–6486 · PDF page 335 · book page 313 · b24 · [[#Evidence r936|evidence]] for [[#^a-91b0305913f8|a-91b0305913f8]] [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r937 · Raw 6490–6492 · PDF page 335 · book page 313 · b25 · [[#Evidence r937|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r938 · Raw 6496–6498 · PDF page 335 · book page 313 · b26 · [[#Evidence r938|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r939 · Raw 6502–6504 · PDF page 335 · book page 313 · b27 · [[#Evidence r939|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r940 · Raw 6508–6510 · PDF page 335 · book page 313 · b28 · [[#Evidence r940|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r941 · Raw 6514–6516 · PDF page 335 · book page 313 · b29 · [[#Evidence r941|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r942 · Raw 6520–6522 · PDF page 335 · book page 313 · b30 · [[#Evidence r942|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r943 · Raw 6526–6528 · PDF page 335 · book page 313 · b31 · [[#Evidence r943|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r944 · Raw 6532–6534 · PDF page 335 · book page 313 · b32 · [[#Evidence r944|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r945 · Raw 6538–6540 · PDF page 335 · book page 313 · b33 · [[#Evidence r945|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r946 · Raw 6544–6546 · PDF page 335 · book page 313 · b34 · [[#Evidence r946|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r947 · Raw 6550–6552 · PDF page 335 · book page 313 · b35 · [[#Evidence r947|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r948 · Raw 6556–6558 · PDF page 335 · book page 313 · b36 · [[#Evidence r948|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r949 · Raw 6562–6564 · PDF page 335 · book page 313 · b37 · [[#Evidence r949|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r950 · Raw 6568–6570 · PDF page 335 · book page 313 · b38 · [[#Evidence r950|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r951 · Raw 6574–6576 · PDF page 335 · book page 313 · b39 · [[#Evidence r951|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r952 · Raw 6580–6582 · PDF page 335 · book page 313 · b40 · [[#Evidence r952|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r953 · Raw 6586–6588 · PDF page 335 · book page 313 · b41 · [[#Evidence r953|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r954 · Raw 6592–6595 · PDF page 335 · book page 313 · b42 · [[#Evidence r954|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r955 · Raw 6599–6601 · PDF page 335 · book page 313 · b43 · [[#Evidence r955|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r956 · Raw 6605–6607 · PDF page 335 · book page 313 · b44 · [[#Evidence r956|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r957 · Raw 6611–6613 · PDF page 335 · book page 313 · b45 · [[#Evidence r957|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r958 · Raw 6617–6620 · PDF page 335 · book page 313 · b46 · [[#Evidence r958|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r959 · Raw 6624–6626 · PDF page 335 · book page 313 · b47 · [[#Evidence r959|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r960 · Raw 6630–6632 · PDF page 335 · book page 313 · b48 · [[#Evidence r960|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r961 · Raw 6636–6638 · PDF page 335 · book page 313 · b49 · [[#Evidence r961|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r962 · Raw 6642–6645 · PDF page 335 · book page 313 · b50 · [[#Evidence r962|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r963 · Raw 6649–6652 · PDF page 335 · book page 313 · b51 · [[#Evidence r963|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r964 · Raw 6656–6658 · PDF page 335 · book page 313 · b52 · [[#Evidence r964|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r965 · Raw 6662–6665 · PDF page 335 · book page 313 · b53 · [[#Evidence r965|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r966 · Raw 6669–6671 · PDF page 335 · book page 313 · b54 · [[#Evidence r966|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r967 · Raw 6675–6675 · PDF page 335 · book page 313 · visual evidence · [[#Evidence r967|evidence]] for [[#^a-c12ac70d10db|a-c12ac70d10db]]
- r968 · Raw 6679–6682 · PDF page 336 · book page 314 · b01 · navigation · Running heading or folio retained at its original page.
- r969 · Raw 6686–6688 · PDF page 336 · book page 314 · b02 · [[#Evidence r969|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r970 · Raw 6692–6694 · PDF page 336 · book page 314 · b03 · [[#Evidence r970|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r971 · Raw 6698–6700 · PDF page 336 · book page 314 · b04 · [[#Evidence r971|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r972 · Raw 6704–6706 · PDF page 336 · book page 314 · b05 · [[#Evidence r972|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r973 · Raw 6710–6712 · PDF page 336 · book page 314 · b06 · [[#Evidence r973|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r974 · Raw 6716–6718 · PDF page 336 · book page 314 · b07 · [[#Evidence r974|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r975 · Raw 6722–6724 · PDF page 336 · book page 314 · b08 · [[#Evidence r975|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r976 · Raw 6728–6730 · PDF page 336 · book page 314 · b09 · [[#Evidence r976|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r977 · Raw 6734–6736 · PDF page 336 · book page 314 · b10 · [[#Evidence r977|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r978 · Raw 6740–6742 · PDF page 336 · book page 314 · b11 · [[#Evidence r978|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r979 · Raw 6746–6748 · PDF page 336 · book page 314 · b12 · [[#Evidence r979|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r980 · Raw 6752–6754 · PDF page 336 · book page 314 · b13 · [[#Evidence r980|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r981 · Raw 6758–6760 · PDF page 336 · book page 314 · b14 · [[#Evidence r981|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r982 · Raw 6764–6766 · PDF page 336 · book page 314 · b15 · [[#Evidence r982|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r983 · Raw 6770–6772 · PDF page 336 · book page 314 · b16 · [[#Evidence r983|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r984 · Raw 6776–6778 · PDF page 336 · book page 314 · b17 · [[#Evidence r984|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r985 · Raw 6782–6784 · PDF page 336 · book page 314 · b18 · [[#Evidence r985|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r986 · Raw 6788–6790 · PDF page 336 · book page 314 · b19 · [[#Evidence r986|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r987 · Raw 6794–6796 · PDF page 336 · book page 314 · b20 · [[#Evidence r987|evidence]] for [[#^a-91b0305913f8|a-91b0305913f8]] [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r988 · Raw 6800–6805 · PDF page 336 · book page 314 · b21 · [[#Evidence r988|evidence]] for [[#^a-91b0305913f8|a-91b0305913f8]] [[#^a-d9c061f76eb5|a-d9c061f76eb5]] [[#^a-f522fa589a10|a-f522fa589a10]]
- r989 · Raw 6809–6811 · PDF page 336 · book page 314 · b22 · [[#Evidence r989|evidence]] for [[#^a-858b6c939c8d|a-858b6c939c8d]] [[#^a-0569db4c42f4|a-0569db4c42f4]]
- r990 · Raw 6815–6818 · PDF page 336 · book page 314 · b23 · [[#Evidence r990|evidence]] for [[#^a-aff354c61a9b|a-aff354c61a9b]] [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r991 · Raw 6822–6829 · PDF page 336 · book page 314 · b24 · [[#Evidence r991|evidence]] for [[#^a-aff354c61a9b|a-aff354c61a9b]] [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r992 · Raw 6833–6837 · PDF page 336 · book page 314 · b25 · [[#Evidence r992|evidence]] for [[#^a-aff354c61a9b|a-aff354c61a9b]] [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r993 · Raw 6841–6844 · PDF page 336 · book page 314 · b26 · [[#Evidence r993|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r994 · Raw 6848–6850 · PDF page 336 · book page 314 · b27 · [[#Evidence r994|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r995 · Raw 6854–6856 · PDF page 336 · book page 314 · b28 · [[#Evidence r995|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r996 · Raw 6860–6862 · PDF page 336 · book page 314 · b29 · [[#Evidence r996|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r997 · Raw 6866–6868 · PDF page 336 · book page 314 · b30 · [[#Evidence r997|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r998 · Raw 6872–6874 · PDF page 336 · book page 314 · b31 · [[#Evidence r998|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r999 · Raw 6878–6880 · PDF page 336 · book page 314 · b32 · [[#Evidence r999|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1000 · Raw 6884–6886 · PDF page 336 · book page 314 · b33 · [[#Evidence r1000|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1001 · Raw 6890–6890 · PDF page 336 · book page 314 · visual evidence · [[#Evidence r1001|evidence]] for [[#^a-d9c061f76eb5|a-d9c061f76eb5]]
- r1002 · Raw 6894–6898 · PDF page 337 · book page 315 · b01 · navigation · Running heading or folio retained at its original page.
- r1003 · Raw 6902–6904 · PDF page 337 · book page 315 · b02 · [[#Evidence r1003|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1004 · Raw 6908–6910 · PDF page 337 · book page 315 · b03 · [[#Evidence r1004|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1005 · Raw 6914–6916 · PDF page 337 · book page 315 · b04 · [[#Evidence r1005|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1006 · Raw 6920–6923 · PDF page 337 · book page 315 · b05 · [[#Evidence r1006|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1007 · Raw 6927–6929 · PDF page 337 · book page 315 · b06 · [[#Evidence r1007|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1008 · Raw 6933–6935 · PDF page 337 · book page 315 · b07 · [[#Evidence r1008|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1009 · Raw 6939–6941 · PDF page 337 · book page 315 · b08 · [[#Evidence r1009|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1010 · Raw 6945–6947 · PDF page 337 · book page 315 · b09 · [[#Evidence r1010|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1011 · Raw 6951–6953 · PDF page 337 · book page 315 · b10 · [[#Evidence r1011|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1012 · Raw 6957–6960 · PDF page 337 · book page 315 · b11 · [[#Evidence r1012|evidence]] for [[#^a-49901467dda2|a-49901467dda2]] [[#^a-200895bd10b0|a-200895bd10b0]]
- r1013 · Raw 6964–6967 · PDF page 337 · book page 315 · b12 · [[#Evidence r1013|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1014 · Raw 6971–6975 · PDF page 337 · book page 315 · b13 · [[#Evidence r1014|evidence]] for [[#^a-f592000dcf33|a-f592000dcf33]] [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1015 · Raw 6979–6981 · PDF page 337 · book page 315 · b14 · [[#Evidence r1015|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1016 · Raw 6985–6987 · PDF page 337 · book page 315 · b15 · [[#Evidence r1016|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1017 · Raw 6991–6993 · PDF page 337 · book page 315 · b16 · [[#Evidence r1017|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1018 · Raw 6997–6999 · PDF page 337 · book page 315 · b17 · [[#Evidence r1018|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1019 · Raw 7003–7005 · PDF page 337 · book page 315 · b18 · [[#Evidence r1019|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1020 · Raw 7009–7011 · PDF page 337 · book page 315 · b19 · [[#Evidence r1020|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1021 · Raw 7015–7017 · PDF page 337 · book page 315 · b20 · [[#Evidence r1021|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1022 · Raw 7021–7023 · PDF page 337 · book page 315 · b21 · [[#Evidence r1022|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1023 · Raw 7027–7029 · PDF page 337 · book page 315 · b22 · [[#Evidence r1023|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1024 · Raw 7033–7035 · PDF page 337 · book page 315 · b23 · [[#Evidence r1024|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1025 · Raw 7039–7041 · PDF page 337 · book page 315 · b24 · [[#Evidence r1025|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1026 · Raw 7045–7047 · PDF page 337 · book page 315 · b25 · [[#Evidence r1026|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1027 · Raw 7051–7053 · PDF page 337 · book page 315 · b26 · [[#Evidence r1027|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1028 · Raw 7057–7059 · PDF page 337 · book page 315 · b27 · [[#Evidence r1028|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1029 · Raw 7063–7065 · PDF page 337 · book page 315 · b28 · [[#Evidence r1029|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1030 · Raw 7069–7071 · PDF page 337 · book page 315 · b29 · [[#Evidence r1030|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1031 · Raw 7075–7077 · PDF page 337 · book page 315 · b30 · [[#Evidence r1031|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1032 · Raw 7081–7083 · PDF page 337 · book page 315 · b31 · [[#Evidence r1032|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1033 · Raw 7087–7090 · PDF page 337 · book page 315 · b32 · [[#Evidence r1033|evidence]] for [[#^a-533fc2515f6d|a-533fc2515f6d]] [[#^a-47446a91f9dc|a-47446a91f9dc]]
- r1034 · Raw 7094–7101 · PDF page 337 · book page 315 · b33 · [[#Evidence r1034|evidence]] for [[#^a-3db726a84e9b|a-3db726a84e9b]] [[#^a-79687e5954ba|a-79687e5954ba]]
- r1035 · Raw 7105–7107 · PDF page 337 · book page 315 · b34 · [[#Evidence r1035|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1036 · Raw 7111–7113 · PDF page 337 · book page 315 · b35 · [[#Evidence r1036|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1037 · Raw 7117–7119 · PDF page 337 · book page 315 · b36 · [[#Evidence r1037|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1038 · Raw 7123–7125 · PDF page 337 · book page 315 · b37 · [[#Evidence r1038|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1039 · Raw 7129–7131 · PDF page 337 · book page 315 · b38 · [[#Evidence r1039|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1040 · Raw 7135–7137 · PDF page 337 · book page 315 · b39 · [[#Evidence r1040|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1041 · Raw 7141–7143 · PDF page 337 · book page 315 · b40 · [[#Evidence r1041|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1042 · Raw 7147–7149 · PDF page 337 · book page 315 · b41 · [[#Evidence r1042|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1043 · Raw 7153–7155 · PDF page 337 · book page 315 · b42 · [[#Evidence r1043|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1044 · Raw 7159–7161 · PDF page 337 · book page 315 · b43 · [[#Evidence r1044|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1045 · Raw 7165–7167 · PDF page 337 · book page 315 · b44 · [[#Evidence r1045|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1046 · Raw 7171–7173 · PDF page 337 · book page 315 · b45 · [[#Evidence r1046|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1047 · Raw 7177–7180 · PDF page 337 · book page 315 · b46 · [[#Evidence r1047|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1048 · Raw 7184–7186 · PDF page 337 · book page 315 · b47 · [[#Evidence r1048|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1049 · Raw 7190–7192 · PDF page 337 · book page 315 · b48 · [[#Evidence r1049|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1050 · Raw 7196–7198 · PDF page 337 · book page 315 · b49 · [[#Evidence r1050|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1051 · Raw 7202–7204 · PDF page 337 · book page 315 · b50 · [[#Evidence r1051|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1052 · Raw 7208–7211 · PDF page 337 · book page 315 · b51 · [[#Evidence r1052|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1053 · Raw 7215–7217 · PDF page 337 · book page 315 · b52 · [[#Evidence r1053|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1054 · Raw 7221–7223 · PDF page 337 · book page 315 · b53 · [[#Evidence r1054|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1055 · Raw 7227–7229 · PDF page 337 · book page 315 · b54 · [[#Evidence r1055|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1056 · Raw 7233–7235 · PDF page 337 · book page 315 · b55 · [[#Evidence r1056|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1057 · Raw 7239–7241 · PDF page 337 · book page 315 · b56 · [[#Evidence r1057|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1058 · Raw 7245–7247 · PDF page 337 · book page 315 · b57 · [[#Evidence r1058|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1059 · Raw 7251–7254 · PDF page 337 · book page 315 · b58 · [[#Evidence r1059|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1060 · Raw 7258–7260 · PDF page 337 · book page 315 · b59 · [[#Evidence r1060|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1061 · Raw 7264–7267 · PDF page 337 · book page 315 · b60 · [[#Evidence r1061|evidence]] for [[#^a-79687e5954ba|a-79687e5954ba]]
- r1062 · Raw 7271–7276 · PDF page 337 · book page 315 · b61 · [[#Evidence r1062|evidence]] for [[#^a-3db726a84e9b|a-3db726a84e9b]] [[#^a-79687e5954ba|a-79687e5954ba]]
- r1063 · Raw 7280–7284 · PDF page 337 · book page 315 · b62 · [[#Evidence r1063|evidence]] for [[#^a-64d0655e017c|a-64d0655e017c]]
- r1064 · Raw 7288–7288 · PDF page 337 · book page 315 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r1065 · Raw 7292–7295 · PDF page 338 · book page 316 · b01 · navigation · Running heading or folio retained at its original page.
- r1066 · Raw 7299–7301 · PDF page 338 · book page 316 · b02 · [[#Evidence r1066|evidence]] for [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1067 · Raw 7305–7307 · PDF page 338 · book page 316 · b03 · [[#Evidence r1067|evidence]] for [[#^a-9c0d1f0dfca5|a-9c0d1f0dfca5]] [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1068 · Raw 7311–7313 · PDF page 338 · book page 316 · b04 · [[#Evidence r1068|evidence]] for [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1069 · Raw 7317–7319 · PDF page 338 · book page 316 · b05 · [[#Evidence r1069|evidence]] for [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1070 · Raw 7323–7326 · PDF page 338 · book page 316 · b06 · [[#Evidence r1070|evidence]] for [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1071 · Raw 7330–7332 · PDF page 338 · book page 316 · b07 · [[#Evidence r1071|evidence]] for [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1072 · Raw 7336–7339 · PDF page 338 · book page 316 · b08 · [[#Evidence r1072|evidence]] for [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1073 · Raw 7343–7345 · PDF page 338 · book page 316 · b09 · [[#Evidence r1073|evidence]] for [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1074 · Raw 7349–7351 · PDF page 338 · book page 316 · b10 · [[#Evidence r1074|evidence]] for [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1075 · Raw 7355–7357 · PDF page 338 · book page 316 · b11 · [[#Evidence r1075|evidence]] for [[#^a-9c0d1f0dfca5|a-9c0d1f0dfca5]] [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1076 · Raw 7361–7364 · PDF page 338 · book page 316 · b12 · [[#Evidence r1076|evidence]] for [[#^a-9c0d1f0dfca5|a-9c0d1f0dfca5]] [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1077 · Raw 7368–7374 · PDF page 338 · book page 316 · b13 · [[#Evidence r1077|evidence]] for [[#^a-9c0d1f0dfca5|a-9c0d1f0dfca5]] [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1078 · Raw 7378–7384 · PDF page 338 · book page 316 · b14 · [[#Evidence r1078|evidence]] for [[#^a-9c0d1f0dfca5|a-9c0d1f0dfca5]] [[#^a-145928e821bd|a-145928e821bd]] [[#^a-64d0655e017c|a-64d0655e017c]] [[#^a-4b311098394f|a-4b311098394f]]
- r1079 · Raw 7388–7391 · PDF page 338 · book page 316 · b15 · [[#Evidence r1079|evidence]] for [[#^a-389d27cbef2d|a-389d27cbef2d]]
- r1080 · Raw 7395–7406 · PDF page 338 · book page 316 · b16 · [[#Evidence r1080|evidence]] for [[#^a-389d27cbef2d|a-389d27cbef2d]]
- r1081 · Raw 7410–7421 · PDF page 338 · book page 316 · b17 · [[#Evidence r1081|evidence]] for [[#^a-389d27cbef2d|a-389d27cbef2d]]
- r1082 · Raw 7425–7427 · PDF page 338 · book page 316 · b18 · [[#Evidence r1082|evidence]] for [[#^a-389d27cbef2d|a-389d27cbef2d]]
- r1083 · Raw 7431–7431 · PDF page 338 · book page 316 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r1084 · Raw 7435–7439 · PDF page 339 · book page 317 · b01 · navigation · Running heading or folio retained at its original page.
- r1085 · Raw 7443–7446 · PDF page 339 · book page 317 · b02 · navigation · Chapter or section heading used for navigation.
- r1086 · Raw 7450–7465 · PDF page 339 · book page 317 · b03 · [[#Evidence r1086|evidence]] for [[#^a-d693d4be5b7c|a-d693d4be5b7c]]
- r1087 · Raw 7469–7477 · PDF page 339 · book page 317 · b04 · [[#Evidence r1087|evidence]] for [[#^a-d693d4be5b7c|a-d693d4be5b7c]]
- r1088 · Raw 7481–7493 · PDF page 339 · book page 317 · b05 · [[#Evidence r1088|evidence]] for [[#^a-d693d4be5b7c|a-d693d4be5b7c]]
- r1089 · Raw 7497–7507 · PDF page 339 · book page 317 · b06 · [[#Evidence r1089|evidence]] for [[#^a-d693d4be5b7c|a-d693d4be5b7c]]
- r1090 · Raw 7511–7511 · PDF page 339 · book page 317 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r1091 · Raw 7515–7518 · PDF page 340 · book page 318 · b01 · navigation · Running heading or folio retained at its original page.
- r1092 · Raw 7522–7524 · PDF page 340 · book page 318 · b02 · [[#Evidence r1092|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1093 · Raw 7528–7530 · PDF page 340 · book page 318 · b03 · [[#Evidence r1093|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1094 · Raw 7534–7536 · PDF page 340 · book page 318 · b04 · [[#Evidence r1094|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1095 · Raw 7540–7542 · PDF page 340 · book page 318 · b05 · [[#Evidence r1095|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1096 · Raw 7546–7548 · PDF page 340 · book page 318 · b06 · [[#Evidence r1096|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1097 · Raw 7552–7554 · PDF page 340 · book page 318 · b07 · [[#Evidence r1097|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1098 · Raw 7558–7560 · PDF page 340 · book page 318 · b08 · [[#Evidence r1098|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1099 · Raw 7564–7566 · PDF page 340 · book page 318 · b09 · [[#Evidence r1099|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1100 · Raw 7570–7572 · PDF page 340 · book page 318 · b10 · [[#Evidence r1100|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1101 · Raw 7576–7578 · PDF page 340 · book page 318 · b11 · [[#Evidence r1101|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1102 · Raw 7582–7584 · PDF page 340 · book page 318 · b12 · [[#Evidence r1102|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1103 · Raw 7588–7590 · PDF page 340 · book page 318 · b13 · [[#Evidence r1103|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1104 · Raw 7594–7596 · PDF page 340 · book page 318 · b14 · [[#Evidence r1104|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1105 · Raw 7600–7602 · PDF page 340 · book page 318 · b15 · [[#Evidence r1105|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1106 · Raw 7606–7608 · PDF page 340 · book page 318 · b16 · [[#Evidence r1106|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1107 · Raw 7612–7614 · PDF page 340 · book page 318 · b17 · [[#Evidence r1107|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1108 · Raw 7618–7620 · PDF page 340 · book page 318 · b18 · [[#Evidence r1108|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1109 · Raw 7624–7626 · PDF page 340 · book page 318 · b19 · [[#Evidence r1109|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1110 · Raw 7630–7632 · PDF page 340 · book page 318 · b20 · [[#Evidence r1110|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1111 · Raw 7636–7638 · PDF page 340 · book page 318 · b21 · [[#Evidence r1111|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1112 · Raw 7642–7644 · PDF page 340 · book page 318 · b22 · [[#Evidence r1112|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1113 · Raw 7648–7650 · PDF page 340 · book page 318 · b23 · [[#Evidence r1113|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1114 · Raw 7654–7656 · PDF page 340 · book page 318 · b24 · [[#Evidence r1114|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1115 · Raw 7660–7662 · PDF page 340 · book page 318 · b25 · [[#Evidence r1115|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1116 · Raw 7666–7674 · PDF page 340 · book page 318 · b26 · [[#Evidence r1116|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1117 · Raw 7678–7686 · PDF page 340 · book page 318 · b27 · [[#Evidence r1117|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1118 · Raw 7690–7692 · PDF page 340 · book page 318 · b28 · [[#Evidence r1118|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1119 · Raw 7696–7698 · PDF page 340 · book page 318 · b29 · [[#Evidence r1119|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1120 · Raw 7702–7704 · PDF page 340 · book page 318 · b30 · [[#Evidence r1120|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1121 · Raw 7708–7710 · PDF page 340 · book page 318 · b31 · [[#Evidence r1121|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1122 · Raw 7714–7716 · PDF page 340 · book page 318 · b32 · [[#Evidence r1122|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1123 · Raw 7720–7722 · PDF page 340 · book page 318 · b33 · [[#Evidence r1123|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1124 · Raw 7726–7728 · PDF page 340 · book page 318 · b34 · [[#Evidence r1124|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1125 · Raw 7732–7734 · PDF page 340 · book page 318 · b35 · [[#Evidence r1125|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1126 · Raw 7738–7740 · PDF page 340 · book page 318 · b36 · [[#Evidence r1126|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1127 · Raw 7744–7746 · PDF page 340 · book page 318 · b37 · [[#Evidence r1127|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1128 · Raw 7750–7752 · PDF page 340 · book page 318 · b38 · [[#Evidence r1128|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1129 · Raw 7756–7759 · PDF page 340 · book page 318 · b39 · [[#Evidence r1129|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1130 · Raw 7763–7765 · PDF page 340 · book page 318 · b40 · [[#Evidence r1130|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1131 · Raw 7769–7771 · PDF page 340 · book page 318 · b41 · [[#Evidence r1131|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1132 · Raw 7775–7777 · PDF page 340 · book page 318 · b42 · [[#Evidence r1132|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1133 · Raw 7781–7783 · PDF page 340 · book page 318 · b43 · [[#Evidence r1133|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1134 · Raw 7787–7789 · PDF page 340 · book page 318 · b44 · [[#Evidence r1134|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1135 · Raw 7793–7795 · PDF page 340 · book page 318 · b45 · [[#Evidence r1135|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1136 · Raw 7799–7801 · PDF page 340 · book page 318 · b46 · [[#Evidence r1136|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1137 · Raw 7805–7807 · PDF page 340 · book page 318 · b47 · [[#Evidence r1137|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1138 · Raw 7811–7813 · PDF page 340 · book page 318 · b48 · [[#Evidence r1138|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1139 · Raw 7817–7819 · PDF page 340 · book page 318 · b49 · [[#Evidence r1139|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1140 · Raw 7823–7825 · PDF page 340 · book page 318 · b50 · [[#Evidence r1140|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1141 · Raw 7829–7831 · PDF page 340 · book page 318 · b51 · [[#Evidence r1141|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1142 · Raw 7835–7837 · PDF page 340 · book page 318 · b52 · [[#Evidence r1142|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1143 · Raw 7841–7849 · PDF page 340 · book page 318 · b53 · [[#Evidence r1143|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1144 · Raw 7853–7861 · PDF page 340 · book page 318 · b54 · [[#Evidence r1144|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1145 · Raw 7865–7873 · PDF page 340 · book page 318 · b55 · [[#Evidence r1145|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1146 · Raw 7877–7877 · PDF page 340 · book page 318 · visual evidence · [[#Evidence r1146|evidence]] for [[#^a-7a808b3db848|a-7a808b3db848]]
- r1147 · Raw 7881–7885 · PDF page 341 · book page 319 · b01 · navigation · Running heading or folio retained at its original page.
- r1148 · Raw 7889–7891 · PDF page 341 · book page 319 · b02 · navigation · Chapter or section heading used for navigation.
- r1149 · Raw 7895–7904 · PDF page 341 · book page 319 · b03 · [[#Evidence r1149|evidence]] for [[#^a-de92c119dcec|a-de92c119dcec]]
- r1150 · Raw 7908–7912 · PDF page 341 · book page 319 · b04 · metadata · Historical terminology crosswalk. The first edition called compound updates complex backups.
- r1151 · Raw 7916–7921 · PDF page 341 · book page 319 · b05 · [[#Evidence r1151|evidence]] for [[#^a-6dfebe508d10|a-6dfebe508d10]]
- r1152 · Raw 7925–7929 · PDF page 341 · book page 319 · b06 · [[#Evidence r1152|evidence]] for [[#^a-6dfebe508d10|a-6dfebe508d10]]
- r1153 · Raw 7933–7939 · PDF page 341 · book page 319 · b07 · [[#Evidence r1153|evidence]] for [[#^a-a8f4738ce414|a-a8f4738ce414]]
- r1154 · Raw 7943–7946 · PDF page 341 · book page 319 · b08 · [[#Evidence r1154|evidence]] for [[#^a-a8f4738ce414|a-a8f4738ce414]]
- r1155 · Raw 7950–7953 · PDF page 341 · book page 319 · b09 · [[#Evidence r1155|evidence]] for [[#^a-fc148dc1dc2f|a-fc148dc1dc2f]]
- r1156 · Raw 7957–7962 · PDF page 341 · book page 319 · b10 · [[#Evidence r1156|evidence]] for [[#^a-ee7f806f7e8c|a-ee7f806f7e8c]]
- r1157 · Raw 7966–7973 · PDF page 341 · book page 319 · b11 · [[#Evidence r1157|evidence]] for [[#^a-1ee6792525f3|a-1ee6792525f3]]
- r1158 · Raw 7977–7980 · PDF page 341 · book page 319 · b12 · [[#Evidence r1158|evidence]] for [[#^a-118881d01002|a-118881d01002]]
- r1159 · Raw 7984–7988 · PDF page 341 · book page 319 · b13 · [[#Evidence r1159|evidence]] for [[#^a-13b91b16bca6|a-13b91b16bca6]]
- r1160 · Raw 7992–7992 · PDF page 341 · book page 319 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r1161 · Raw 7996–7999 · PDF page 342 · book page 320 · b01 · navigation · Running heading or folio retained at its original page.
- r1162 · Raw 8003–8008 · PDF page 342 · book page 320 · b02 · [[#Evidence r1162|evidence]] for [[#^a-13b91b16bca6|a-13b91b16bca6]]
- r1163 · Raw 8012–8018 · PDF page 342 · book page 320 · b03 · [[#Evidence r1163|evidence]] for [[#^a-0bc01ae9b526|a-0bc01ae9b526]]
- r1164 · Raw 8022–8026 · PDF page 342 · book page 320 · b04 · [[#Evidence r1164|evidence]] for [[#^a-0bc01ae9b526|a-0bc01ae9b526]]
- r1165 · Raw 8030–8032 · PDF page 342 · book page 320 · b05 · [[#Evidence r1165|evidence]] for [[#^a-0bc01ae9b526|a-0bc01ae9b526]]
- r1166 · Raw 8036–8038 · PDF page 342 · book page 320 · b06 · [[#Evidence r1166|evidence]] for [[#^a-0bc01ae9b526|a-0bc01ae9b526]]
- r1167 · Raw 8042–8050 · PDF page 342 · book page 320 · b07 · [[#Evidence r1167|evidence]] for [[#^a-1f0a13a3e1fa|a-1f0a13a3e1fa]]
- r1168 · Raw 8054–8058 · PDF page 342 · book page 320 · b08 · [[#Evidence r1168|evidence]] for [[#^a-1f0a13a3e1fa|a-1f0a13a3e1fa]]
- r1169 · Raw 8062–8067 · PDF page 342 · book page 320 · b09 · [[#Evidence r1169|evidence]] for [[#^a-8dfcaa31a2c1|a-8dfcaa31a2c1]]
- r1170 · Raw 8071–8074 · PDF page 342 · book page 320 · b10 · [[#Evidence r1170|evidence]] for [[#^a-8dfcaa31a2c1|a-8dfcaa31a2c1]]
- r1171 · Raw 8078–8089 · PDF page 342 · book page 320 · b11 · [[#Evidence r1171|evidence]] for [[#^a-f592000dcf33|a-f592000dcf33]]
- r1172 · Raw 8093–8093 · PDF page 342 · book page 320 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- s01 · Structured 3–3 · Eligibility Traces · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Eligibility Traces · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 309 · book page 287 · b01 · lines 5–7 · [[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF page 309]]

> ````text
> Chapter 12
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 309 · book page 287 · b03 · lines 17–22 · [[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF page 309]]

> ````text
> Eligibility traces are one of the basic mechanisms of reinforcement learning. For example,
> in the popular TD(λ) algorithm, the λ refers to the use of an eligibility trace. Almost any
> temporal-di↵erence (TD) method, such as Q-learning or Sarsa, can be combined with
> eligibility traces to obtain a more general method that may learn more eﬃciently.
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 309 · book page 287 · b04 · lines 26–33 · [[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF page 309]]

> ````text
> Eligibility traces unify and generalize TD and Monte Carlo methods. When TD
> methods are augmented with eligibility traces, they produce a family of methods spanning
> a spectrum that has Monte Carlo methods at one end (λ=1) and one-step TD methods
> at the other (λ = 0). In between are intermediate methods that are often better than
> either extreme method. Eligibility traces also provide a way of implementing Monte Carlo
> methods online and on continuing problems without episodes.
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 309 · book page 287 · b05 · lines 37–40 · [[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF page 309]]

> ````text
> Of course, we have already seen one way of unifying TD and Monte Carlo methods: the
> n-step TD methods of Chapter 7. What eligibility traces o↵er beyond these is an elegant
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 309 · book page 287 · b06 · lines 44–52 · [[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF page 309]]

> ````text
> algorithmic mechanism with signiﬁcant computational advantages. The mechanism is
> a short-term memory vector, the eligibility trace zt 2 Rd, that parallels the long-term
> weight vector wt 2 Rd. The rough idea is that when a component of wt participates in
> producing an estimated value, then the corresponding component of zt is bumped up and
> then begins to fade away. Learning will then occur in that component of wt if a nonzero
> TD error occurs before the trace falls back to zero. The trace-decay parameter λ 2 [0, 1]
> determines the rate at which the trace falls.
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 309 · book page 287 · b07 · lines 56–62 · [[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF page 309]]

> ````text
> The primary computational advantage of eligibility traces over n-step methods is that
> only a single trace vector is required rather than a store of the last n feature vectors.
> Learning also occurs continually and uniformly in time rather than being delayed and
> then catching up at the end of the episode. In addition learning can occur and a↵ect
> behavior immediately after a state is encountered rather than being delayed n steps.
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 309 · book page 287 · b08 · lines 66–72 · [[AI Engineer - Attachments/RLbook2020.pdf#page=309|PDF page 309]]

> ````text
> Eligibility traces illustrate that a learning algorithm can sometimes be implemented in
> a di↵erent way to obtain computational advantages. Many algorithms are most naturally
> formulated and understood as an update of a state’s value based on events that follow
> that state over multiple future time steps. For example, Monte Carlo methods (Chapter 5)
> update a state based on all the future rewards, and n-step TD methods (Chapter 7)
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b02 · lines 83–95 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> update based on the next n rewards and state n steps in the future. Such formulations,
> based on looking forward from the updated state, are called forward views. Forward views
> are always somewhat complex to implement because the update depends on later things
> that are not available at the time. However, as we show in this chapter it is often possible
> to achieve nearly the same updates—and sometimes exactly the same updates—with an
> algorithm that uses the current TD error, looking backward to recently visited states
> using an eligibility trace. These alternate ways of looking at and implementing learning
> algorithms are called backward views. Backward views, transformations between forward
> views and backward views, and equivalences between them, date back to the introduction
> of temporal di↵erence learning but have become much more powerful and sophisticated
> since 2014. Here we present the basics of the modern view.
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b03 · lines 99–106 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> As usual, ﬁrst we fully develop the ideas for state values and prediction, then extend
> them to action values and control. We develop them ﬁrst for the on-policy case then
> extend them to o↵-policy learning. Our treatment pays special attention to the case of
> linear function approximation, for which the results with eligibility traces are stronger.
> All these results apply also to the tabular and state aggregation cases because these are
> special cases of linear function approximation.
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b04 · lines 110–113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> 12.1
> The λ-return
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b05 · lines 117–121 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> In Chapter 7 we deﬁned an n-step return as the sum of the ﬁrst n rewards plus the
> estimated value of the state reached in n steps, each appropriately discounted (7.1). The
> general form of that equation, for any parameterized function approximator, is
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b06 · lines 125–127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> Gt:t+n .= Rt+1 +γRt+2 +· · ·+γn−1Rt+n +γnˆv(St+n,wt+n−1), 0 t T −n, (12.1)
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b07 · lines 131–136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> where ˆv(s,w) is the approximate value of state s given weight vector w (Chapter 9), and
> T is the time of episode termination, if any. We noted in Chapter 7 that each n-step
> return, for n ≥1, is a valid update target for a tabular learning update, just as it is for
> an approximate SGD learning update such as (9.7).
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b08 · lines 140–144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> Now we note that a valid update can be done not just toward any n-step return, but
> toward any average of n-step returns for di↵erent ns. For example, an update can be
> done toward a target that is half of a two-step return and half of a four-step return:
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b09 · lines 148–160 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> 1
> 2Gt:t+2 + 1
> 2Gt:t+4. Any set of n-step returns can be averaged in this way, even an inﬁnite
> set, as long as the weights on the component returns are positive and sum to 1. The
> composite return possesses an error reduction property similar to that of individual n-step
> returns (7.3) and thus can be used to construct updates with guaranteed convergence
> properties. Averaging produces a substantial new range of algorithms. For example, one
> could average one-step and inﬁnite-step returns to obtain another way of interrelating TD
> and Monte Carlo methods. In principle, one could even average experience-based updates
> with DP updates to get a simple combination of experience-based and model-based
> methods (cf. Chapter 8).
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · b10 · lines 164–168 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> ````text
> An update that averages simpler component updates is called a compound update. The
> backup diagram for a compound update consists of the backup diagrams for each of the
> component updates with a horizontal line above them and the weighting fractions below.
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 310 · book page 288 · visual evidence · lines 172–172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=310|PDF page 310]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=310|View original page]]

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b02 · lines 183–191 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> For example, the compound update for the case mentioned at the start of
> this section, mixing half of a two-step return and half of a four-step return,
> has the diagram shown to the right. A compound update can only be done
> when the longest of its component updates is complete. The update at the
> right, for example, could only be done at time t+4 for the estimate formed at
> time t. In general one would like to limit the length of the longest component
> update because of the corresponding delay in the updates.
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b03 · lines 195–198 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> The TD(λ) algorithm can be understood as one particular way of averaging
> n-step updates. This average contains all the n-step updates, each weighted
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b04 · lines 202–205 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> 1
> 2
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b05 · lines 209–213 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> proportionally to λn−1 (where λ 2 [0, 1)), and is normalized by a factor of
> 1−λ to ensure that the weights sum to 1 (Figure 12.1). The resulting update
> is toward a return, called the λ-return, deﬁned in its state-based form by
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b06 · lines 217–219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> Gλ
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b07 · lines 223–226 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> λn−1Gt:t+n.
> (12.2)
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b08 · lines 230–232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> t
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b09 · lines 236–238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> .= (1 −λ)
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b10 · lines 242–244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> n=1
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b11 · lines 248–251 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> 1
> 2
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b12 · lines 255–258 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> 1
> X
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b13 · lines 262–268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> Figure 12.2 further illustrates the weighting on the sequence of n-step returns in the
> λ-return. The one-step return is given the largest weight, 1 −λ; the two-step return is
> given the next largest weight, (1−λ)λ; the three-step return is given the weight (1−λ)λ2;
> and so on. The weight fades by λ with each additional step. After a terminal state has
> been reached, all subsequent n-step returns are equal to the conventional return, Gt. If
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b14 · lines 272–274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> TD(λ)
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b15 · lines 278–280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> St
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b16 · lines 284–286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> At
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b17 · lines 290–292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> St+1 Rt+1
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b18 · lines 296–298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> At+1
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b19 · lines 302–304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> 1 −λ
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b20 · lines 308–310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> St+2 Rt+2
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b21 · lines 314–316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> · · ·
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b22 · lines 320–322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> At+2
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b23 · lines 326–328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> (1 −λ)λ
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b24 · lines 332–334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> · · ·
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b25 · lines 338–340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> AT −1
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b26 · lines 344–346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> (1 −λ)λ2
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b27 · lines 350–352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> ST RT
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b28 · lines 356–358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> = 1
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b29 · lines 362–364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> · · ·
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b30 · lines 368–370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> λT −t−1
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b31 · lines 374–376 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> X
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · b32 · lines 380–384 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> ````text
> Figure 12.1: The backup diagram for TD(λ). If λ = 0, then the overall update reduces to its
> ﬁrst component, the one-step TD update, whereas if λ = 1, then the overall update reduces to
> its last component, the Monte Carlo update.
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 311 · book page 289 · visual evidence · lines 388–388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=311|PDF page 311]]

> Page inventory records 0 embedded image placements and 189 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=311|View original page]]

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b02 · lines 399–402 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> weight given to
> the 3-step return
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b03 · lines 406–409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> total area = 1
> is (1 −λ)λ2
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b04 · lines 413–415 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> decay by "
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b05 · lines 419–421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> Weight
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b06 · lines 425–427 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> 1!"
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b07 · lines 431–434 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> weight given to
> actual, final return
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b08 · lines 438–441 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> is λT −t−1
> Weighting
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b09 · lines 445–449 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> t
> T
> Time
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b10 · lines 453–455 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> Figure 12.2: Weighting given in the λ-return to each of the n-step returns.
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b11 · lines 459–461 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> we want, we can separate these post-termination terms from the main sum, yielding
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b12 · lines 465–467 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> Gλ
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b13 · lines 471–476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> λn−1Gt:t+n
> +
> λT −t−1Gt,
> (12.3)
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b14 · lines 480–484 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> t
> =
> (1 −λ)
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b15 · lines 488–490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> n=1
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b16 · lines 494–497 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> T −t−1
> X
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b17 · lines 501–507 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> as indicated in the ﬁgures. This equation makes it clearer what happens when λ = 1. In
> this case the main sum goes to zero, and the remaining term reduces to the conventional
> return. Thus, for λ = 1, updating according to the λ-return is a Monte Carlo algorithm.
> On the other hand, if λ = 0, then the λ-return reduces to Gt:t+1, the one-step return.
> Thus, for λ = 0, updating according to the λ-return is a one-step TD method.
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b18 · lines 511–513 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> Exercise 12.1 Just as the return can be written recursively in terms of the ﬁrst reward and
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b19 · lines 517–521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> itself one-step later (3.9), so can the λ-return. Derive the analogous recursive relationship
> from (12.2) and (12.1).
> ⇤
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b20 · lines 525–536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> Exercise 12.2
> The parameter λ characterizes how fast the exponential weighting in
> Figure 12.2 falls o↵, and thus how far into the future the λ-return algorithm looks in
> determining its update. But a rate factor such as λ is sometimes an awkward way of
> characterizing the speed of the decay. For some purposes it is better to specify a time
> constant, or half-life. What is the equation relating λ and the half-life, ⌧λ, the time by
> which the weighting sequence will have fallen to half of its initial value?
> ⇤
> We are now ready to deﬁne our ﬁrst learning algorithm based on the λ-return: the
> o↵-line λ-return algorithm. As an o↵-line algorithm, it makes no changes to the weight
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b21 · lines 540–544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> vector during the episode. Then, at the end of the episode, a whole sequence of o↵-line
> updates are made according to our usual semi-gradient rule, using the λ-return as the
> target:
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b22 · lines 548–550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> Gλ
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b23 · lines 554–556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b24 · lines 560–564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> rˆv(St,wt),
> t = 0, . . . , T −1.
> (12.4)
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b25 · lines 568–570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> t −ˆv(St,wt)
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b26 · lines 574–576 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> h
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · b27 · lines 580–582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> ````text
> i
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 312 · book page 290 · visual evidence · lines 586–586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=312|PDF page 312]]

> Page inventory records 0 embedded image placements and 33 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=312|View original page]]

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b02 · lines 597–602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> The λ-return gives us an alternative way of moving smoothly between Monte Carlo
> and one-step TD methods that can be compared with the n-step bootstrapping way
> developed in Chapter 7. There we assessed e↵ectiveness on a 19-state random walk task
> (Example 7.1, page 144). Figure 12.3 shows the performance of the o↵-line λ-return
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b03 · lines 606–615 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> algorithm on this task alongside that of the n-step methods (repeated from Figure 7.2).
> The experiment was just as described earlier except that for the λ-return algorithm we
> varied λ instead of n. The performance measure used is the estimated root-mean-square
> error between the correct and estimated values of each state measured at the end of
> the episode, averaged over the ﬁrst 10 episodes and the 19 states. Note that overall
> performance of the o↵-line λ-return algorithms is comparable to that of the n-step
> algorithms. In both cases we get best performance with an intermediate value of the
> bootstrapping parameter, n for n-step methods and λ for the o↵-line λ-return algorithm.
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b04 · lines 619–621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> n-step TD methods
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b05 · lines 625–627 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> -
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b06 · lines 631–633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> Offline λ-return algorithm
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b07 · lines 637–639 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> (from Chapter 7)
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b08 · lines 643–645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.55
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b09 · lines 649–656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> n=32
> n=64
> 128
> 512
> 256
> 0.55
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b10 · lines 660–662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.5
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b11 · lines 666–668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.5
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b12 · lines 672–676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> λ=.975
> λ=.99
> λ=1
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b13 · lines 680–682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> λ=.95
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b14 · lines 686–688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> RMS error
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b15 · lines 692–694 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.45
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b16 · lines 698–700 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.45
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b17 · lines 704–707 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> at the end 
> of the episode
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b18 · lines 711–713 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.4
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b19 · lines 717–719 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.4
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b20 · lines 723–727 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> Average
> RMS error
> over 19 states
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b21 · lines 731–733 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> over the ﬁrst
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b22 · lines 737–739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> and ﬁrst 10 
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b23 · lines 743–745 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> n=32
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b24 · lines 749–751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.35
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b25 · lines 755–757 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.35
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b26 · lines 761–764 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 10 episodes
> λ=0
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b27 · lines 768–771 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> episodes
> n=1
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b28 · lines 775–777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> λ=.95
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b29 · lines 781–783 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> n=16
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b30 · lines 787–789 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.3
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b31 · lines 793–795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.3
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b32 · lines 799–803 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> n=2
> n=4
> n=8
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b33 · lines 807–811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> λ=.4
> λ=.8
> λ=.9
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b34 · lines 815–817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.25
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b35 · lines 821–823 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.25
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b36 · lines 827–834 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b37 · lines 838–845 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b38 · lines 849–851 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> ↵
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b39 · lines 855–857 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> ↵
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b40 · lines 861–866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> Figure 12.3: 19-state Random walk results (Example 7.1): Performance of the o↵-line λ-return
> algorithm alongside that of the n-step TD methods. In both case, intermediate values of the
> bootstrapping parameter (λ or n) performed best. The results with the o↵-line λ-return algorithm
> are slightly better at the best values of ↵and λ, and at high ↵.
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · b41 · lines 870–879 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> ````text
> The approach that we have been taking so far is what we call the theoretical, or
> forward, view of a learning algorithm. For each state visited, we look forward in time to
> all the future rewards and decide how best to combine them. We might imagine ourselves
> riding the stream of states, looking forward from each state to determine its update, as
> suggested by Figure 12.4. After looking forward from and updating one state, we move
> on to the next and never have to work with the preceding state again. Future states,
> on the other hand, are viewed and processed repeatedly, once from each vantage point
> preceding them.
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 313 · book page 291 · visual evidence · lines 883–883 · [[AI Engineer - Attachments/RLbook2020.pdf#page=313|PDF page 313]]

> Page inventory records 2 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=313|View original page]]

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b02 · lines 894–896 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> RT
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b03 · lines 900–902 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> rT
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b04 · lines 906–908 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> st+3
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b05 · lines 912–914 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> St+2
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b06 · lines 918–920 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> st+2
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b07 · lines 924–928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> rt+3
> rt+2
> rt+1
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b08 · lines 932–937 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> St+3
> Rt+3
> Rt+2
> Rt+1
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b09 · lines 941–943 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> st+1
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b10 · lines 947–949 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> st
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b11 · lines 953–956 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> St+1
> St
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b12 · lines 960–962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> Time
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b13 · lines 966–969 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> Figure 12.4: The forward view. We decide how to update each state by looking forward to
> future rewards and states.
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b14 · lines 973–976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> 12.2
> TD(λ)
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b15 · lines 980–986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> TD(λ) is one of the oldest and most widely used algorithms in reinforcement learning.
> It was the ﬁrst algorithm for which a formal relationship was shown between a more
> theoretical forward view and a more computationally-congenial backward view using
> eligibility traces. Here we will show empirically that it approximates the o↵-line λ-return
> algorithm presented in the previous section.
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b16 · lines 990–998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> TD(λ) improves over the o↵-line λ-return algorithm in three ways. First it updates
> the weight vector on every step of an episode rather than only at the end, and thus
> its estimates may be better sooner. Second, its computations are equally distributed
> in time rather than all at the end of the episode.
> And third, it can be applied to
> continuing problems rather than just to episodic problems. In this section we present the
> semi-gradient version of TD(λ) with function approximation.
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b17 · lines 1002–1009 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> With function approximation, the eligibility trace is a vector zt 2 Rd with the same
> number of components as the weight vector wt. Whereas the weight vector is a long-term
> memory, accumulating over the lifetime of the system, the eligibility trace is a short-term
> memory, typically lasting less time than the length of an episode. Eligibility traces assist
> in the learning process; their only consequence is that they a↵ect the weight vector, and
> then the weight vector determines the estimated value.
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b18 · lines 1013–1017 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> In TD(λ), the eligibility trace vector is initialized to zero at the beginning of the
> episode, is incremented on each time step by the value gradient, and then fades away by
> γλ:
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b19 · lines 1021–1026 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> z−1 .= 0,
> zt .= γλzt−1 + rˆv(St,wt),
> 0 t T,
> (12.5)
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · b20 · lines 1030–1038 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> ````text
> where γ is the discount rate and λ is the parameter introduced in the previous section,
> which we henceforth call the trace-decay parameter. The eligibility trace keeps track
> of which components of the weight vector have contributed, positively or negatively, to
> recent state valuations, where “recent” is deﬁned in terms of γλ. (Recall that in linear
> function approximation, rˆv(St,wt) is the feature vector, xt, in which case the eligibility
> trace vector is just a sum of past, fading, input vectors.) The trace is said to indicate
> the eligibility of each component of the weight vector for undergoing learning changes
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 314 · book page 292 · visual evidence · lines 1042–1042 · [[AI Engineer - Attachments/RLbook2020.pdf#page=314|PDF page 314]]

> Page inventory records 0 embedded image placements and 63 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=314|View original page]]

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b02 · lines 1053–1056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> should a reinforcing event occur. The reinforcing events we are concerned with are the
> moment-by-moment one-step TD errors. The TD error for state-value prediction is
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b03 · lines 1060–1064 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> δt
> .= Rt+1 + γˆv(St+1,wt) −ˆv(St,wt).
> (12.6)
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b04 · lines 1068–1071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> In TD(λ), the weight vector is updated on each step proportional to the scalar TD error
> and the vector eligibility trace:
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b05 · lines 1075–1078 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> wt+1 .= wt + ↵δtzt.
> (12.7)
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b06 · lines 1082–1084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> Semi-gradient TD(λ) for estimating ˆv ⇡v⇡
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b07 · lines 1088–1093 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> Input: the policy ⇡to be evaluated
> Input: a di↵erentiable function ˆv : S+ ⇥Rd ! R such that ˆv(terminal,·) = 0
> Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1]
> Initialize value-function weights w arbitrarily (e.g., w = 0)
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b08 · lines 1097–1099 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> Loop for each episode:
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b09 · lines 1103–1112 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> Initialize S
> z 0
> (a d-dimensional vector)
> Loop for each step of episode:
> |
> Choose A ⇠⇡(·|S)
> |
> Take action A, observe R, S0
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b10 · lines 1116–1125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> |
> z γλz + rˆv(S,w)
> |
> δ R + γˆv(S0,w) −ˆv(S,w)
> |
> w w + ↵δz
> |
> S S0
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b11 · lines 1129–1131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> until S0 is terminal
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b12 · lines 1135–1137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> st-3
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b13 · lines 1141–1143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> st-2
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b14 · lines 1147–1154 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> St-3
> δt
> zt
> zt
> zt
> zt
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b15 · lines 1158–1164 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> !t
> et
> et
> et
> et
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b16 · lines 1168–1170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> st-1
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b17 · lines 1174–1177 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> St-1
> St-2
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b18 · lines 1181–1183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> st
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b19 · lines 1187–1189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> St
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b20 · lines 1193–1195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> Time
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b21 · lines 1199–1201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> st+1
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b22 · lines 1205–1207 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> St+1
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · b23 · lines 1211–1214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> ````text
> Figure 12.5: The backward or mechanistic view of TD(λ). Each update depends on the current
> TD error combined with the current eligibility traces of past events.
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 315 · book page 293 · visual evidence · lines 1218–1218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=315|PDF page 315]]

> Page inventory records 0 embedded image placements and 63 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=315|View original page]]

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 316 · book page 294 · b02 · lines 1229–1237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=316|PDF page 316]]

> ````text
> TD(λ) is oriented backward in time. At each moment we look at the current TD error
> and assign it backward to each prior state according to how much that state contributed
> to the current eligibility trace at that time. We might imagine ourselves riding along the
> stream of states, computing TD errors, and shouting them back to the previously visited
> states, as suggested by Figure 12.5. Where the TD error and traces come together, we
> get the update given by (12.7), changing the values of those past states for when they
> occur again in the future.
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 316 · book page 294 · b03 · lines 1241–1250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=316|PDF page 316]]

> ````text
> To better understand the backward view of TD(λ), consider what happens at various
> values of λ.
> If λ = 0, then by (12.5) the trace at t is exactly the value gradient
> corresponding to St. Thus the TD(λ) update (12.7) reduces to the one-step semi-gradient
> TD update treated in Chapter 9 (and, in the tabular case, to the simple TD rule (6.2)).
> This is why that algorithm was called TD(0). In terms of Figure 12.5, TD(0) is the
> case in which only the one state preceding the current one is updated by the TD error
> (other states may have their value estimates changed by generalization due to function
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 316 · book page 294 · b04 · lines 1254–1259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=316|PDF page 316]]

> ````text
> approximation). For larger values of λ, but still λ < 1, more of the preceding states are
> updated, but each more temporally distant state is updated less because the corresponding
> eligibility trace is smaller, as suggested by the ﬁgure. We say that the earlier states are
> given less credit for the TD error.
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 316 · book page 294 · b05 · lines 1263–1271 · [[AI Engineer - Attachments/RLbook2020.pdf#page=316|PDF page 316]]

> ````text
> If λ = 1, then the credit given to earlier states falls only by γ per step. This turns out
> to be just the right thing to do to achieve Monte Carlo behavior. For example, remember
> that the TD error, δt, includes an undiscounted term of Rt+1. In passing this back k
> steps it needs to be discounted, like any reward in a return, by γk, which is just what
> the falling eligibility trace achieves. If λ = 1 and γ = 1, then the eligibility traces do not
> decay at all with time. In this case the method behaves like a Monte Carlo method for
> an undiscounted, episodic task. If λ = 1, the algorithm is also known as TD(1).
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 316 · book page 294 · b06 · lines 1275–1288 · [[AI Engineer - Attachments/RLbook2020.pdf#page=316|PDF page 316]]

> ````text
> TD(1) is a way of implementing Monte Carlo algorithms that is more general than those
> presented earlier and that signiﬁcantly increases their range of applicability. Whereas
> the earlier Monte Carlo methods were limited to episodic tasks, TD(1) can be applied to
> discounted continuing tasks as well. Moreover, TD(1) can be performed incrementally
> and online. One disadvantage of Monte Carlo methods is that they learn nothing from
> an episode until it is over. For example, if a Monte Carlo control method takes an action
> that produces a very poor reward but does not end the episode, then the agent’s tendency
> to repeat the action will be undiminished during the episode. Online TD(1), on the other
> hand, learns in an n-step TD way from the incomplete ongoing episode, where the n
> steps are all the way up to the current step. If something unusually good or bad happens
> during an episode, control methods based on TD(1) can learn immediately and alter their
> behavior on that same episode.
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 316 · book page 294 · b07 · lines 1292–1301 · [[AI Engineer - Attachments/RLbook2020.pdf#page=316|PDF page 316]]

> ````text
> It is revealing to revisit the 19-state random walk example (Example 7.1) to see how
> well TD(λ) does in approximating the o↵-line λ-return algorithm. The results for both
> algorithms are shown in Figure 12.6. For each λ value, if ↵is selected optimally for it (or
> smaller), then the two algorithms perform virtually identically. If ↵is chosen larger than
> is optimal, however, then the λ-return algorithm is only a little worse whereas TD(λ)
> is much worse and may even be unstable. This is not catastrophic for TD(λ) on this
> problem, as these higher parameter values are not what one would want to use anyway,
> but for other problems it can be a signiﬁcant weakness.
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b02 · lines 1316–1318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> -
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b03 · lines 1322–1324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> Offline λ-return algorithm
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b04 · lines 1328–1330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> (from the previous section)
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b05 · lines 1334–1336 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.55
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b06 · lines 1340–1344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.975
> λ=.99
> λ=1
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b07 · lines 1348–1350 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.5
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b08 · lines 1354–1362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.8
> λ=.9
> λ=.95
> .975
> .99
> 1
> TD(λ)
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b09 · lines 1366–1368 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.95
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b10 · lines 1372–1374 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> RMS error
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b11 · lines 1378–1380 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.45
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b12 · lines 1384–1386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.4
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b13 · lines 1390–1393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> at the end 
> of the episode
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b14 · lines 1397–1399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=0
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b15 · lines 1403–1405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.35
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b16 · lines 1409–1411 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=0
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b17 · lines 1415–1418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> over the ﬁrst
> 10 episodes
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b18 · lines 1422–1424 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.95
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b19 · lines 1428–1430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.3
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b20 · lines 1434–1436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.4
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b21 · lines 1440–1442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.9
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b22 · lines 1446–1448 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.8
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b23 · lines 1452–1456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> λ=.4
> λ=.8
> λ=.9
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b24 · lines 1460–1462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.25
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b25 · lines 1466–1473 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b26 · lines 1477–1484 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b27 · lines 1488–1490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> ↵
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b28 · lines 1494–1496 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> ↵
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b29 · lines 1500–1504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> Figure 12.6: 19-state Random walk results (Example 7.1): Performance of TD(λ) alongside
> that of the o↵-line λ-return algorithm. The two algorithms performed virtually identically at
> low (less than optimal) ↵values, but TD(λ) was worse at high ↵values.
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b30 · lines 1508–1514 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> Linear TD(λ) has been proved to converge in the on-policy case if the step-size
> parameter is reduced over time according to the usual conditions (2.7). Just as discussed
> in Section 9.4, convergence is not to the minimum-error weight vector, but to a nearby
> weight vector that depends on λ. The bound on solution quality presented in that section
> (9.14) can now be generalized to apply for any λ. For the continuing discounted case,
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b31 · lines 1518–1525 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> VE(w1)
> 
> 1 −γλ
> 1 −γ min
> w VE(w).
> (12.8)
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b32 · lines 1529–1531 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> That is, the asymptotic error is no more than 1−γλ
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b33 · lines 1535–1540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> 1−γ times the smallest possible error. As
> λ approaches 1, the bound approaches the minimum error (and it is loosest at λ = 0).
> In practice, however, λ = 1 is often the poorest choice, as will be illustrated later in
> Figure 12.14.
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b34 · lines 1544–1546 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> Exercise 12.3 Some insight into how TD(λ) can closely approximate the o↵-line λ-return
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b35 · lines 1550–1556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> algorithm can be gained by seeing that the latter’s error term (in brackets in (12.4)) can
> be written as the sum of TD errors (12.6) for a single ﬁxed w. Show this, following the
> pattern of (6.6), and using the recursive relationship for the λ-return you obtained in
> Exercise 12.1.
> ⇤
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b36 · lines 1560–1562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> Exercise 12.4 Use your result from the preceding exercise to show that, if the weight
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b37 · lines 1566–1571 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> updates over an episode were computed on each step but not actually used to change the
> weights (w remained ﬁxed), then the sum of TD(λ)’s weight updates would be the same
> as the sum of the o↵-line λ-return algorithm’s updates.
> ⇤
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · b39 · lines 1582–1585 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> ````text
> The o↵-line λ-return algorithm is an important ideal, but it is of limited utility because
> it uses the λ-return (12.2), which is not known until the end of the episode. In the
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 317 · book page 295 · visual evidence · lines 1589–1589 · [[AI Engineer - Attachments/RLbook2020.pdf#page=317|PDF page 317]]

> Page inventory records 2 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=317|View original page]]

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b02 · lines 1600–1607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> continuing case, the λ-return is technically never known, as it depends on n-step returns
> for arbitrarily large n, and thus on rewards arbitrarily far in the future. However, the
> dependence becomes weaker for longer-delayed rewards, falling by γλ for each step of
> delay. A natural approximation, then, would be to truncate the sequence after some
> number of steps. Our existing notion of n-step returns provides a natural way to do this
> in which the missing rewards are replaced with estimated values.
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b03 · lines 1611–1614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> In general, we deﬁne the truncated λ-return for time t, given data only up to some
> later horizon, h, as
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b04 · lines 1618–1620 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> Gλ
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b05 · lines 1624–1626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> t:h
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b06 · lines 1630–1633 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> .=
> (1 −λ)
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b07 · lines 1637–1643 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> λn−1Gt:t+n
> +
> λh−t−1Gt:h,
> 0 t < h T.
> (12.9)
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b08 · lines 1647–1649 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> n=1
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b09 · lines 1653–1656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> h−t−1
> X
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b10 · lines 1660–1665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> If you compare this equation with the λ-return (12.3), it is clear that the horizon h is
> playing the same role as was previously played by T, the time of termination. Whereas
> in the λ-return there is a residual weight given to the conventional return Gt, here it is
> given to the longest available n-step return, Gt:h (Figure 12.2).
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b11 · lines 1669–1675 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> The truncated λ-return immediately gives rise to a family of n-step λ-return algorithms
> similar to the n-step methods of Chapter 7. In all of these algorithms, updates are
> delayed by n steps and only take into account the ﬁrst n rewards, but now all the k-step
> returns are included for 1 k n (whereas the earlier n-step algorithms used only the
> n-step return), weighted geometrically as in Figure 12.2. In the state-value case, this
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b12 · lines 1679–1683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> family of algorithms is known as Truncated TD(λ), or TTD(λ). The compound backup
> diagram, shown in Figure 12.7, is similar to that for TD(λ) (Figure 12.1) except that the
> longest component update is at most n steps rather than always going all the way to the
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b13 · lines 1687–1689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> n-step truncated TD(λ)
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b14 · lines 1693–1695 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> St
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b15 · lines 1699–1701 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> At
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b16 · lines 1705–1707 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> St+1 Rt+1
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b17 · lines 1711–1713 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> At+1
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b18 · lines 1717–1719 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> 1 −λ
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b19 · lines 1723–1725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> · · ·
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b20 · lines 1729–1733 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> or,
> if t + n≥T
> · · ·
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b21 · lines 1737–1739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> AT −1
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b22 · lines 1743–1745 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> (1 −λ)λ
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b23 · lines 1749–1751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> ST RT
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b24 · lines 1755–1757 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> · · ·
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b25 · lines 1761–1763 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> At+n−1
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b26 · lines 1767–1770 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> (1 −λ)λ2
> λT −t−1
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b27 · lines 1774–1776 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> St+n Rt+n
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b28 · lines 1780–1782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> λn−1
> ````

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · b29 · lines 1786–1788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> ````text
> Figure 12.7: The backup diagram for Truncated TD(λ).
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 318 · book page 296 · visual evidence · lines 1792–1792 · [[AI Engineer - Attachments/RLbook2020.pdf#page=318|PDF page 318]]

> Page inventory records 0 embedded image placements and 140 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=318|View original page]]

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b02 · lines 1803–1805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> end of the episode. TTD(λ) is deﬁned by (cf. (9.15)):
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b03 · lines 1809–1811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> Gλ
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b04 · lines 1815–1817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> wt+n .= wt+n−1 + ↵
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b05 · lines 1821–1824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> rˆv(St,wt+n−1),
> 0 t < T.
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b06 · lines 1828–1830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> t:t+n −ˆv(St,wt+n−1)
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b07 · lines 1834–1836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> ⇥
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b08 · lines 1840–1842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> ⇤
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b09 · lines 1846–1852 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> This algorithm can be implemented eﬃciently so that per-step computation does not scale
> with n (though of course memory must). Much as in n-step TD methods, no updates are
> made on the ﬁrst n −1 time steps of each episode, and n −1 additional updates are made
> upon termination. Eﬃcient implementation relies on the fact that the k-step λ-return
> can be written exactly as
> ````

### Evidence r255

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b10 · lines 1856–1858 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> Gλ
> ````

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b11 · lines 1862–1864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> (γλ)i−tδ0
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b12 · lines 1868–1871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> i,
> (12.10)
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b13 · lines 1875–1877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> t:t+k = ˆv(St,wt−1) +
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b14 · lines 1881–1883 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> i=t
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b15 · lines 1887–1890 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> t+k−1
> X
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b16 · lines 1894–1896 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> where
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b17 · lines 1900–1902 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> δ0
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b18 · lines 1906–1908 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> t
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b19 · lines 1912–1914 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> .= Rt+1 + γˆv(St+1,wt) −ˆv(St,wt−1).
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b20 · lines 1918–1920 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> Exercise 12.5 Several times in this book (often in exercises) we have established that
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b21 · lines 1924–1928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> returns can be written as sums of TD errors if the value function is held constant. Why
> is (12.10) another instance of this? Prove (12.10).
> ⇤
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b22 · lines 1932–1935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> 12.4
> Redoing Updates: Online λ-return Algorithm
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b23 · lines 1939–1945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> Choosing the truncation parameter n in Truncated TD(λ) involves a tradeo↵. n should
> be large so that the method closely approximates the o↵-line λ-return algorithm, but it
> should also be small so that the updates can be made sooner and can inﬂuence behavior
> sooner. Can we get the best of both? Well, yes, in principle we can, albeit at the cost of
> computational complexity.
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b24 · lines 1949–1957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> The idea is that, on each time step as you gather a new increment of data, you go back
> and redo all the updates since the beginning of the current episode. The new updates
> will be better than the ones you previously made because now they can take into account
> the time step’s new data. That is, the updates are always towards an n-step truncated
> λ-return target, but they always use the latest horizon. In each pass over that episode
> you can use a slightly longer horizon and obtain slightly better results. Recall that the
> truncated λ-return is deﬁned in (12.9) as
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b25 · lines 1961–1963 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> Gλ
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b26 · lines 1967–1971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> λn−1Gt:t+n
> +
> λh−t−1Gt:h.
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b27 · lines 1975–1977 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> t:h
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b28 · lines 1981–1984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> .=
> (1 −λ)
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b29 · lines 1988–1990 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> n=1
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b30 · lines 1994–1997 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> h−t−1
> X
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b31 · lines 2001–2008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> Let us step through how this target could ideally be used if computational complexity was
> not an issue. The episode begins with an estimate at time 0 using the weights w0 from
> the end of the previous episode. Learning begins when the data horizon is extended to
> time step 1. The target for the estimate at step 0, given the data up to horizon 1, could
> only be the one-step return G0:1, which includes R1 and bootstraps from the estimate
> ˆv(S1,w0). Note that this is exactly what Gλ
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 319 · book page 297 · b32 · lines 2012–2014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=319|PDF page 319]]

> ````text
> 0:1 is, with the sum in the ﬁrst term of the
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b02 · lines 2029–2033 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> equation degenerating to zero. Using this update target, we construct w1. Then, after
> advancing the data horizon to step 2, what do we do? We have new data in the form of
> R2 and S2, as well as the new w1, so now we can construct a better update target Gλ
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b03 · lines 2037–2040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0:2
> for the ﬁrst update from S0 as well as a better update target Gλ
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b04 · lines 2044–2051 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1:2 for the second update
> from S1. Using these improved targets, we redo the updates at S1 and S2, starting again
> from w0, to produce w2. Now we advance the horizon to step 3 and repeat, going all the
> way back to produce three new targets, redoing all updates starting from the original w0
> to produce w3, and so on. Each time the horizon is advanced, all the updates are redone
> starting from w0 using the weight vector from the preceding horizon.
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b05 · lines 2055–2060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> This conceptual algorithm involves multiple passes over the episode, one at each
> horizon, each generating a di↵erent sequence of weight vectors. To describe it clearly we
> have to distinguish between the weight vectors computed at the di↵erent horizons. Let us
> use wh
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b06 · lines 2064–2067 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t to denote the weights used to generate the value at time t in the sequence up to
> horizon h. The ﬁrst weight vector wh
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b07 · lines 2071–2074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0 in each sequence is that inherited from the previous
> episode (so they are the same for all h), and the last weight vector wh
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b08 · lines 2078–2082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> h in each sequence
> deﬁnes the ultimate weight-vector sequence of the algorithm. At the ﬁnal horizon h = T
> we obtain the ﬁnal weights wT
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b09 · lines 2086–2090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> T which will be passed on to form the initial weights of the
> next episode. With these conventions, the three ﬁrst sequences described in the previous
> paragraph can be given explicitly:
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b10 · lines 2094–2097 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> h = 1 :
> w1
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b11 · lines 2101–2103 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> Gλ
> ````

### Evidence r290

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b12 · lines 2107–2110 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1
> .= w1
> ````

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b13 · lines 2114–2116 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0),
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b14 · lines 2120–2122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> rˆv(S0,w1
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b15 · lines 2126–2129 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0 + ↵
> ⇥
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b16 · lines 2133–2137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0:1 −ˆv(S0,w1
> 0)
> ⇤
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b17 · lines 2141–2144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> h = 2 :
> w2
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b18 · lines 2148–2150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> Gλ
> ````

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b19 · lines 2154–2157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1
> .= w2
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b20 · lines 2161–2163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0),
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b21 · lines 2167–2169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> rˆv(S0,w2
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b22 · lines 2173–2175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> w2
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b23 · lines 2179–2181 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> Gλ
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b24 · lines 2185–2188 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 2
> .= w2
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b25 · lines 2192–2194 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1),
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b26 · lines 2198–2201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0 + ↵
> ⇥
> ````

### Evidence r305

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b27 · lines 2205–2209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0:2 −ˆv(S0,w2
> 0)
> ⇤
> ````

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b28 · lines 2213–2215 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> rˆv(S1,w2
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b29 · lines 2219–2222 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1 + ↵
> ⇥
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b30 · lines 2226–2230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1:2 −ˆv(S1,w2
> 1)
> ⇤
> ````

### Evidence r309

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b31 · lines 2234–2237 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> h = 3 :
> w3
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b32 · lines 2241–2243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> Gλ
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b33 · lines 2247–2250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1
> .= w3
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b34 · lines 2254–2256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0),
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b35 · lines 2260–2262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> rˆv(S0,w3
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b36 · lines 2266–2268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> w3
> ````

### Evidence r315

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b37 · lines 2272–2274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> Gλ
> ````

### Evidence r316

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b38 · lines 2278–2281 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 2
> .= w3
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b39 · lines 2285–2287 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1),
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b40 · lines 2291–2294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0 + ↵
> ⇥
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b41 · lines 2298–2302 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 0:3 −ˆv(S0,w3
> 0)
> ⇤
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b42 · lines 2306–2308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> rˆv(S1,w3
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b43 · lines 2312–2314 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> w3
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b44 · lines 2318–2320 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> Gλ
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b45 · lines 2324–2327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 3
> .= w3
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b46 · lines 2331–2333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 2).
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b47 · lines 2337–2340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1 + ↵
> ⇥
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b48 · lines 2344–2348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 1:3 −ˆv(S1,w3
> 1)
> ⇤
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b49 · lines 2352–2354 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> rˆv(S2,w3
> ````

### Evidence r328

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b50 · lines 2358–2361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 2 + ↵
> ⇥
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b51 · lines 2365–2369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> 2:3 −ˆv(S2,w3
> 2)
> ⇤
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b52 · lines 2373–2375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> The general form for the update is
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b53 · lines 2379–2381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> wh
> ````

### Evidence r332

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b54 · lines 2385–2387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> .= wh
> ````

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b55 · lines 2391–2393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> Gλ
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b56 · lines 2397–2399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t+1
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b57 · lines 2403–2405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t + ↵
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b58 · lines 2409–2411 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t )
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b59 · lines 2415–2417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> rˆv(St,wh
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b60 · lines 2421–2424 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t ),
> 0 t < h T.
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b61 · lines 2428–2430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t:h −ˆv(St,wh
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b62 · lines 2434–2436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> ⇥
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b63 · lines 2440–2442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> ⇤
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b64 · lines 2446–2448 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> This update, together with wt .= wt
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b65 · lines 2452–2463 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t deﬁnes the online λ-return algorithm.
> The online λ-return algorithm is fully online, determining a new weight vector wt
> at each step t during an episode, using only information available at time t. Its main
> drawback is that it is computationally complex, passing over the portion of the episode
> experienced so far on every step. Note that it is strictly more complex than the o↵-line
> λ-return algorithm, which passes through all the steps at the time of termination but does
> not make any updates during the episode. In return, the online algorithm can be expected
> to perform better than the o↵-line one, not only during the episode when it makes an
> update while the o↵-line algorithm makes none, but also at the end of the episode because
> the weight vector used in bootstrapping (in Gλ
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 320 · book page 298 · b66 · lines 2467–2469 · [[AI Engineer - Attachments/RLbook2020.pdf#page=320|PDF page 320]]

> ````text
> t:h) has had a larger number of informative
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b02 · lines 2484–2487 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> updates. This e↵ect can be seen if one looks carefully at Figure 12.8, which compares the
> two algorithms on the 19-state random walk task.
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b03 · lines 2491–2493 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> -
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b04 · lines 2497–2499 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> Offline λ-return algorithm
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b05 · lines 2503–2505 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> On-line λ-return algorithm
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b06 · lines 2509–2511 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> = true online TD(λ)
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b07 · lines 2515–2517 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> (from Section 12.1)
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b08 · lines 2521–2523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.55
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b09 · lines 2527–2529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=1
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b10 · lines 2533–2535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.99
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b11 · lines 2539–2543 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.975
> λ=.99
> λ=1
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b12 · lines 2547–2549 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.5
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b13 · lines 2553–2555 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.975
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b14 · lines 2559–2561 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.95
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b15 · lines 2565–2567 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> RMS error
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b16 · lines 2571–2573 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.45
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b17 · lines 2577–2579 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.95
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b18 · lines 2583–2585 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.4
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b19 · lines 2589–2592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> at the end 
> of the episode
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b20 · lines 2596–2598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=0
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b21 · lines 2602–2604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.35
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b22 · lines 2608–2610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=0
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b23 · lines 2614–2617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> over the ﬁrst
> 10 episodes
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b24 · lines 2621–2623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.95
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b25 · lines 2627–2629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.95
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b26 · lines 2633–2635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.3
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b27 · lines 2639–2643 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.4
> λ=.8
> λ=.9
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b28 · lines 2647–2651 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> λ=.4
> λ=.8
> λ=.9
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b29 · lines 2655–2657 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.25
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b30 · lines 2661–2668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b31 · lines 2672–2679 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b32 · lines 2683–2686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> ↵
> ↵
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b33 · lines 2690–2695 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> Figure 12.8: 19-state Random walk results (Example 7.1): Performance of online and o↵-line
> λ-return algorithms. The performance measure here is the VE at the end of the episode, which
> should be the best case for the o↵-line algorithm. Nevertheless, the online algorithm performs
> subtly better. For comparison, the λ=0 line is the same for both methods.
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b34 · lines 2699–2702 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 12.5
> True Online TD(λ)
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b35 · lines 2706–2715 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> The online λ-return algorithm just presented is currently the best performing temporal-
> di↵erence algorithm. It is an ideal which online TD(λ) only approximates. As presented,
> however, the online λ-return algorithm is very complex. Is there a way to invert this
> forward-view algorithm to produce an eﬃcient backward-view algorithm using eligibility
> traces? It turns out that there is indeed an exact computationally congenial implementa-
> tion of the online λ-return algorithm for the case of linear function approximation. This
> implementation is known as the true online TD(λ) algorithm because it is “truer” to the
> ideal of the online λ-return algorithm than the TD(λ) algorithm is.
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b36 · lines 2719–2724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> The derivation of true online TD(λ) is a little too complex to present here (see the
> next section and the appendix to the paper by van Seijen et al., 2016) but its strategy is
> simple. The sequence of weight vectors produced by the online λ-return algorithm can
> be arranged in a triangle:
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b37 · lines 2728–2730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> w0
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b38 · lines 2734–2737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0
> w1
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b39 · lines 2741–2744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0
> w1
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b40 · lines 2748–2751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 1
> w2
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b41 · lines 2755–2758 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0
> w2
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b42 · lines 2762–2765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 1
> w2
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b43 · lines 2769–2772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 2
> w3
> ````

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b44 · lines 2776–2779 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0
> w3
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b45 · lines 2783–2786 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 1
> w3
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b46 · lines 2790–2793 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 2
> w3
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b47 · lines 2797–2805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 3
> ...
> ...
> ...
> ...
> ...
> wT
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b48 · lines 2809–2812 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0
> wT
> ````

### Evidence r394

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b49 · lines 2816–2819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 1
> wT
> ````

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b50 · lines 2823–2826 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 2
> wT
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b51 · lines 2830–2832 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> T
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b52 · lines 2836–2840 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 3
> · · ·
> wT
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b53 · lines 2844–2847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> One row of this triangle is produced on each time step. It turns out that the weight vectors
> on the diagonal, the wt
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b54 · lines 2851–2853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> t, are the only ones really needed. The ﬁrst, w0
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · b55 · lines 2857–2859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> ````text
> 0, is the initial weight
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 321 · book page 299 · visual evidence · lines 2863–2863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=321|PDF page 321]]

> Page inventory records 2 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=321|View original page]]

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b02 · lines 2874–2876 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> vector of the episode, the last, wT
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b03 · lines 2880–2883 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> T , is the ﬁnal weight vector, and each weight vector
> along the way, wt
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b04 · lines 2887–2891 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> t, plays a role in bootstrapping in the n-step returns of the updates.
> In the ﬁnal algorithm the diagonal weight vectors are renamed without a superscript,
> wt .= wt
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b05 · lines 2895–2897 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> t. The strategy then is to ﬁnd a compact, eﬃcient way of computing each wt
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b06 · lines 2901–2905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> t
> from the one before. If this is done, for the linear case in which ˆv(s,w) = w>x(s), then
> we arrive at the true online TD(λ) algorithm:
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b07 · lines 2909–2911 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> w>
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b08 · lines 2915–2917 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> wt+1 .= wt + ↵δtzt + ↵
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b09 · lines 2921–2923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> t−1xt
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b10 · lines 2927–2929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> t xt −w>
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b11 · lines 2933–2935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> (zt −xt),
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b12 · lines 2939–2941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> #
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b13 · lines 2945–2947 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> $
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b14 · lines 2951–2954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> where we have used the shorthand xt .= x(St), δt is deﬁned as in TD(λ) (12.6), and zt is
> deﬁned by
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b15 · lines 2958–2961 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> xt.
> (12.11)
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b16 · lines 2965–2967 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> zt .= γλzt−1 +
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b17 · lines 2971–2974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> 1 −↵γλz>
> t−1xt
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b18 · lines 2978–2980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> #
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b19 · lines 2984–2986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> $
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b20 · lines 2990–2999 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> This algorithm has been proven to produce exactly the same sequence of weight vectors,
> wt, 0 t T, as the online λ-return algorithm (van Seijen et al. 2016). Thus the results
> on the random walk task on the left of Figure 12.8 are also its results on that task. Now,
> however, the algorithm is much less expensive. The memory requirements of true online
> TD(λ) are identical to those of conventional TD(λ), while the per-step computation is
> increased by about 50% (there is one more inner product in the eligibility-trace update).
> Overall, the per-step computational complexity remains of O(d), the same as TD(λ).
> Pseudocode for the complete algorithm is given in the box.
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b21 · lines 3003–3005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> True online TD(λ) for estimating w>x ⇡v⇡
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b22 · lines 3009–3014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> Input: the policy ⇡to be evaluated
> Input: a feature function x : S+ ! Rd such that x(terminal, ·) = 0
> Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1]
> Initialize value-function weights w 2 Rd (e.g., w = 0)
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b23 · lines 3018–3020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> Loop for each episode:
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b24 · lines 3024–3039 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> Initialize state and obtain initial feature vector x
> z 0
> (a d-dimensional vector)
> Vold 0
> (a temporary scalar variable)
> Loop for each step of episode:
> |
> Choose A ⇠⇡
> |
> Take action A, observe R, x0 (feature vector of the next state)
> |
> V w>x
> |
> V 0 w>x0
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b25 · lines 3043–3048 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> |
> δ R + γV 0 −V
> |
> z γλz +
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b26 · lines 3052–3054 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> #
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b27 · lines 3058–3061 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> 1 −↵γλz>x
> $
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b28 · lines 3065–3071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> x
> |
> w w + ↵(δ + V −Vold)z −↵(V −Vold)x
> |
> Vold V 0
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b29 · lines 3075–3078 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> |
> x x0
> ````

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b30 · lines 3082–3084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> until x0 = 0 (signaling arrival at a terminal state)
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · b31 · lines 3088–3091 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> ````text
> The eligibility trace (12.11) used in true online TD(λ) is called a dutch trace to
> distinguish it from the trace (12.5) used in TD(λ), which is called an accumulating trace.
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 322 · book page 300 · visual evidence · lines 3095–3095 · [[AI Engineer - Attachments/RLbook2020.pdf#page=322|PDF page 322]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=322|View original page]]

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b02 · lines 3106–3111 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> Earlier work often used a third kind of trace called the replacing trace, deﬁned only for
> the tabular case or for binary feature vectors such as those produced by tile coding. The
> replacing trace is deﬁned on a component-by-component basis depending on whether the
> component of the feature vector was 1 or 0:
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b03 · lines 3115–3117 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> zi,t .=
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b04 · lines 3121–3127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> ⇢1
> if xi,t = 1
> γλzi,t−1
> otherwise.
> (12.12)
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b05 · lines 3131–3136 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> Nowadays, we see replacing traces as crude approximations to dutch traces, which largely
> supersede them. Dutch traces usually perform better than replacing traces and have a
> clearer theoretical basis. Accumulating traces remain of interest for nonlinear function
> approximations where dutch traces are not available.
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b06 · lines 3140–3143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> 12.6
> *Dutch Traces in Monte Carlo Learning
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b07 · lines 3147–3156 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> Although eligibility traces are closely associated historically with TD learning, in fact
> they have nothing to do with it. In fact, eligibility traces arise even in Monte Carlo
> learning, as we show in this section. We show that the linear MC algorithm (Chapter 9),
> taken as a forward view, can be used to derive an equivalent yet computationally cheaper
> backward-view algorithm using dutch traces. This is the only equivalence of forward- and
> backward-views that we explicitly demonstrate in this book. It gives some of the ﬂavor
> of the proof of equivalence of true online TD(λ) and the online λ-return algorithm, but is
> much simpler.
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b08 · lines 3160–3163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> The linear version of the gradient Monte Carlo prediction algorithm (page 202) makes
> the following sequence of updates, one for each time step of the episode:
> ````

### Evidence r442

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b09 · lines 3167–3169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b10 · lines 3173–3175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> t xt
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b11 · lines 3179–3181 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> G −w>
> ````

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b12 · lines 3185–3189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> xt,
> 0 t < T.
> (12.13)
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b13 · lines 3193–3195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> ⇥
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b14 · lines 3199–3201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> ⇤
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 323 · book page 301 · b15 · lines 3205–3219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=323|PDF page 323]]

> ````text
> To simplify the example, we assume here that the return G is a single reward received at
> the end of the episode (this is why G is not subscripted by time) and that there is no
> discounting. In this case the update is also known as the Least Mean Square (LMS) rule.
> As a Monte Carlo algorithm, all the updates depend on the ﬁnal reward/return, so none
> can be made until the end of the episode. The MC algorithm is an o↵-line algorithm and
> we do not seek to improve this aspect of it. Rather we seek merely an implementation of
> this algorithm with computational advantages. We will still update the weight vector
> only at the end of the episode, but we will do some computation during each step of the
> episode and less at its end. This will give a more equal distribution of computation—O(d)
> per step—and also remove the need to store the feature vectors at each step for use later
> at the end of each episode. Instead, we will introduce an additional vector memory, the
> eligibility trace, keeping in it a summary of all the feature vectors seen so far. This will
> be suﬃcient to eﬃciently recreate exactly the same overall update as the sequence of MC
> ````

### Evidence r451

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b02 · lines 3234–3236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> updates (12.13), by the end of the episode:
> ````

### Evidence r452

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b03 · lines 3240–3242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> xT −1
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b04 · lines 3246–3248 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> wT = wT −1 + ↵
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b05 · lines 3252–3254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> T −1xT −1
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b06 · lines 3258–3260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> G −w>
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b07 · lines 3264–3266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> #
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b08 · lines 3270–3272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> $
> ````

### Evidence r458

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b09 · lines 3276–3278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = wT −1 + ↵xT −1
> ````

### Evidence r459

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b10 · lines 3282–3284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> + ↵GxT −1
> ````

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b11 · lines 3288–3290 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> T −1wT −1
> ````

### Evidence r461

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b12 · lines 3294–3296 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> −x>
> ````

### Evidence r462

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b13 · lines 3300–3302 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> =
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b14 · lines 3306–3308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> #
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b15 · lines 3312–3314 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> $
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b16 · lines 3318–3320 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> T −1
> ````

### Evidence r466

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b17 · lines 3324–3326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> I −↵xT −1x>
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b18 · lines 3330–3332 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> #
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b19 · lines 3336–3338 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> $
> ````

### Evidence r469

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b20 · lines 3342–3345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> wT −1 + ↵GxT −1
> = FT −1wT −1 + ↵GxT −1
> ````

### Evidence r470

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b21 · lines 3349–3351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t is a forgetting, or fading, matrix. Now, recursing,
> ````

### Evidence r471

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b22 · lines 3355–3357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> where Ft .= I −↵xtx>
> ````

### Evidence r472

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b23 · lines 3361–3364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = FT −1 (FT −2wT −2 + ↵GxT −2) + ↵GxT −1
> = FT −1FT −2wT −2 + ↵G (FT −1xT −2 + xT −1)
> ````

### Evidence r473

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b24 · lines 3368–3370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = FT −1FT −2 (FT −3wT −3 + ↵GxT −3) + ↵G (FT −1xT −2 + xT −1)
> ````

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b25 · lines 3374–3376 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = FT −1FT −2FT −3wT −3 + ↵G (FT −1FT −2xT −3 + FT −1xT −2 + xT −1)
> ````

### Evidence r475

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b26 · lines 3380–3382 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> ...
> ````

### Evidence r476

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b27 · lines 3386–3389 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> +
> ↵G
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b28 · lines 3393–3395 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> FT −1FT −2 · · · Fk+1xk
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b29 · lines 3399–3401 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> k=0
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b30 · lines 3405–3408 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> T −1
> X
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b31 · lines 3412–3418 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = FT −1FT −2 · · · F0w0
> |
> {z
> }
> aT −1
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b32 · lines 3422–3429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> |
> {z
> }
> zT −1
> = aT −1 + ↵GzT −1,
> (12.14)
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b33 · lines 3433–3438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> where aT −1 and zT −1 are the values at time T −1 of two auxiliary memory vectors that
> can be updated incrementally without knowledge of G and with O(d) complexity per time
> step. The zt vector is in fact a dutch-style eligibility trace. It is initialized to z0 = x0
> and then updated according to
> ````

### Evidence r483

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b34 · lines 3442–3444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> zt .=
> ````

### Evidence r484

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b35 · lines 3448–3451 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> FtFt−1 · · · Fk+1xk,
> 1 t < T
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b36 · lines 3455–3457 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> k=0
> ````

### Evidence r486

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b37 · lines 3461–3464 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t
> X
> ````

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b38 · lines 3468–3470 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> =
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b39 · lines 3474–3476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> FtFt−1 · · · Fk+1xk + xt
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b40 · lines 3480–3482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> k=0
> ````

### Evidence r490

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b41 · lines 3486–3489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t−1
> X
> ````

### Evidence r491

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b42 · lines 3493–3495 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = Ft
> ````

### Evidence r492

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b43 · lines 3499–3501 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> Ft−1Ft−2 · · · Fk+1xk + xt
> ````

### Evidence r493

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b44 · lines 3505–3507 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> k=0
> ````

### Evidence r494

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b45 · lines 3511–3514 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t−1
> X
> ````

### Evidence r495

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b46 · lines 3518–3520 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = Ftzt−1 + xt
> ````

### Evidence r496

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b47 · lines 3524–3526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> =
> ````

### Evidence r497

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b48 · lines 3530–3532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t
> ````

### Evidence r498

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b49 · lines 3536–3538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> zt−1 + xt
> ````

### Evidence r499

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b50 · lines 3542–3544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> I −↵xtx>
> ````

### Evidence r500

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b51 · lines 3548–3550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> #
> ````

### Evidence r501

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b52 · lines 3554–3556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> $
> ````

### Evidence r502

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b53 · lines 3560–3562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t zt−1 + xt
> ````

### Evidence r503

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b54 · lines 3566–3568 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = zt−1 −↵xtx>
> ````

### Evidence r504

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b55 · lines 3572–3574 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> z>
> ````

### Evidence r505

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b56 · lines 3578–3580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> xt + xt
> ````

### Evidence r506

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b57 · lines 3584–3586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t−1xt
> ````

### Evidence r507

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b58 · lines 3590–3592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = zt−1 −↵
> ````

### Evidence r508

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b59 · lines 3596–3598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> xt,
> ````

### Evidence r509

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b60 · lines 3602–3604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> #
> ````

### Evidence r510

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b61 · lines 3608–3610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> $
> ````

### Evidence r511

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b62 · lines 3614–3616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> = zt−1 +
> ````

### Evidence r512

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b63 · lines 3620–3623 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> 1 −↵z>
> t−1xt
> ````

### Evidence r513

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b64 · lines 3627–3629 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> #
> ````

### Evidence r514

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b65 · lines 3633–3635 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> $
> ````

### Evidence r515

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b66 · lines 3639–3642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> which is the dutch trace for the case of γλ=1 (cf. Eq. 12.11). The at auxiliary vector is
> initialized to a0 = w0 and then updated according to
> ````

### Evidence r516

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b67 · lines 3646–3649 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> t at−1,
> 1 t < T.
> ````

### Evidence r517

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 324 · book page 302 · b68 · lines 3653–3656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=324|PDF page 324]]

> ````text
> at
> .= FtFt−1 · · · F0w0 = Ftat−1 = at−1 −↵xtx>
> ````

### Evidence r520

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b02 · lines 3671–3682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> The auxiliary vectors, at and zt, are updated on each time step t < T and then, at time
> T when G is observed, they are used in (12.14) to compute wT . In this way we achieve
> exactly the same ﬁnal result as the MC/LMS algorithm that has poor computational
> properties (12.13), but now with an incremental algorithm whose time and memory
> complexity per step is O(d). This is surprising and intriguing because the notion of
> an eligibility trace (and the dutch trace in particular) has arisen in a setting without
> temporal-di↵erence (TD) learning (in contrast to van Seijen and Sutton, 2014). It seems
> eligibility traces are not speciﬁc to TD learning at all; they are more fundamental than
> that. The need for eligibility traces seems to arise whenever one tries to learn long-term
> predictions in an eﬃcient manner.
> ````

### Evidence r521

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b03 · lines 3686–3689 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> 12.7
> Sarsa(λ)
> ````

### Evidence r522

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b04 · lines 3693–3696 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> Very few changes in the ideas already presented in this chapter are required in order to
> extend eligibility-traces to action-value methods. To learn approximate action values,
> ````

### Evidence r523

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b05 · lines 3700–3703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> ˆq(s, a, w), rather than approximate state values, ˆv(s,w), we need to use the action-value
> form of the n-step return, from Chapter 10:
> ````

### Evidence r524

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b06 · lines 3707–3710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> Gt:t+n .= Rt+1 + · · · + γn−1Rt+n + γnˆq(St+n, At+n, wt+n−1),
> t + n < T,
> ````

### Evidence r525

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b07 · lines 3714–3718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> with Gt:t+n .= Gt if t + n ≥T. Using this, we can form the action-value form of the
> λ-return, which is otherwise identical to the state-value form (12.3). The action-value
> form of the o↵-line λ-return algorithm (12.4) simply uses ˆq rather than ˆv:
> ````

### Evidence r526

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b08 · lines 3722–3724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> Gλ
> ````

### Evidence r527

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b09 · lines 3728–3730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r528

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b10 · lines 3734–3738 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> rˆq(St, At, wt),
> t = 0, . . . , T −1,
> (12.15)
> ````

### Evidence r529

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b11 · lines 3742–3744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> t −ˆq(St, At, wt)
> ````

### Evidence r530

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b12 · lines 3748–3750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> h
> ````

### Evidence r531

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b13 · lines 3754–3756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> i
> ````

### Evidence r532

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b14 · lines 3760–3762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> where Gλ
> ````

### Evidence r533

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b15 · lines 3766–3768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> .= Gλ
> ````

### Evidence r534

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b16 · lines 3772–3774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> t
> ````

### Evidence r535

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b17 · lines 3778–3785 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> t:1. The compound backup diagram for this forward view is shown in
> Figure 12.9. Notice the similarity to the diagram of the TD(λ) algorithm (Figure 12.1).
> The ﬁrst update looks ahead one full step, to the next state–action pair, the second looks
> ahead two steps, to the second state–action pair, and so on. A ﬁnal update is based on
> the complete return. The weighting of each n-step update in the λ-return is just as in
> TD(λ) and the λ-return algorithm (12.3).
> ````

### Evidence r536

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b18 · lines 3789–3792 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> The temporal-di↵erence method for action values, known as Sarsa(λ), approximates
> this forward view. It has the same update rule as given earlier for TD(λ):
> ````

### Evidence r537

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b19 · lines 3796–3798 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> wt+1 .= wt + ↵δtzt,
> ````

### Evidence r538

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b20 · lines 3802–3804 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> except, naturally, using the action-value form of the TD error:
> ````

### Evidence r539

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b21 · lines 3808–3811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> δt .= Rt+1 + γˆq(St+1, At+1, wt) −ˆq(St, At, wt),
> (12.16)
> ````

### Evidence r540

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b22 · lines 3815–3817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> and the action-value form of the eligibility trace:
> ````

### Evidence r541

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 325 · book page 303 · b23 · lines 3821–3825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=325|PDF page 325]]

> ````text
> z−1 .= 0,
> zt .= γλzt−1 + rˆq(St, At, wt),
> 0 t T.
> ````

### Evidence r544

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b02 · lines 3840–3842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Sarsa(λ)
> ````

### Evidence r545

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b03 · lines 3846–3848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> St At
> ````

### Evidence r546

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b04 · lines 3852–3854 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> St+1 Rt+1
> ````

### Evidence r547

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b05 · lines 3858–3860 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> At+1
> ````

### Evidence r548

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b06 · lines 3864–3866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> 1 −λ
> ````

### Evidence r549

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b07 · lines 3870–3872 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> St+2 Rt+2
> ````

### Evidence r550

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b08 · lines 3876–3878 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> At+2
> ````

### Evidence r551

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b09 · lines 3882–3884 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> · · ·
> ````

### Evidence r552

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b10 · lines 3888–3890 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> (1 −λ)λ
> ````

### Evidence r553

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b11 · lines 3894–3896 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> · · ·
> ````

### Evidence r554

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b12 · lines 3900–3902 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> AT −1
> ````

### Evidence r555

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b13 · lines 3906–3908 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> (1 −λ)λ2
> ````

### Evidence r556

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b14 · lines 3912–3914 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> ST RT
> ````

### Evidence r557

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b15 · lines 3918–3920 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> = 1
> ````

### Evidence r558

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b16 · lines 3924–3926 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> · · ·
> ````

### Evidence r559

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b17 · lines 3930–3932 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> λT −t−1
> ````

### Evidence r560

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b18 · lines 3936–3938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> X
> ````

### Evidence r561

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b19 · lines 3942–3944 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Figure 12.9: Sarsa(λ)’s backup diagram. Compare with Figure 12.1.
> ````

### Evidence r562

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b20 · lines 3948–3953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Complete pseudocode for Sarsa(λ) with linear function approximation, binary features,
> and either accumulating or replacing traces is given in the box on the next page. This
> pseudocode highlights a few optimizations possible in the special case of binary features
> (features are either active (=1) or inactive (=0)).
> ````

### Evidence r563

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b21 · lines 3957–3962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Example 12.1: Traces in Gridworld
> The use of eligibility traces can substantially
> increase the eﬃciency of control algorithms over one-step methods and even over n-step
> methods. The reason for this is illustrated by the gridworld example below.
> ````

### Evidence r564

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b22 · lines 3966–3968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Action values increased
> ````

### Evidence r565

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b23 · lines 3972–3974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Action values increased
> ````

### Evidence r566

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b24 · lines 3978–3980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Action values increased
> ````

### Evidence r567

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b25 · lines 3984–3986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Action values increased
> ````

### Evidence r568

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b26 · lines 3990–3992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Path taken
> ````

### Evidence r569

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b27 · lines 3996–3998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Path taken
> ````

### Evidence r570

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b28 · lines 4002–4004 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Path taken
> ````

### Evidence r571

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b29 · lines 4008–4010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> by one-step Sarsa
> ````

### Evidence r572

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b30 · lines 4014–4016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> by one-step Sarsa
> ````

### Evidence r573

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b31 · lines 4020–4022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> by one-step Sarsa
> ````

### Evidence r574

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b32 · lines 4026–4029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Action values increased
> by Sarsa( ) with =0.9
> ````

### Evidence r575

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b33 · lines 4033–4035 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
>  by 10-step Sarsa
> ````

### Evidence r576

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b34 · lines 4039–4043 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> Action values increased
> by Sarsa( ) with  =0.9
> by 10-step Sarsa
> ````

### Evidence r577

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b35 · lines 4047–4050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> h
> h
> ````

### Evidence r578

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b36 · lines 4054–4056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> G
> ````

### Evidence r579

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b37 · lines 4060–4062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> G
> ````

### Evidence r580

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b38 · lines 4066–4070 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> G
> G
> G
> ````

### Evidence r581

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b39 · lines 4074–4076 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> G
> ````

### Evidence r582

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b40 · lines 4080–4084 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> G
> G
> G
> ````

### Evidence r583

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · b41 · lines 4088–4097 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> ````text
> The ﬁrst panel shows the path taken by an agent in a single episode. The initial estimated
> values were zero, and all rewards were zero except for a positive reward at the goal
> location marked by G. The arrows in the other panels show, for various algorithms, which
> action-values would be increased, and by how much, upon reaching the goal. A one-step
> method would increment only the last action value, whereas an n-step method would
> equally increment the last n actions’ values (assuming γ = 1), and an eligibility trace
> method would update all the action values up to the beginning of the episode, to di↵erent
> degrees, fading with recency. The fading strategy is often the best.
> ````

### Evidence r584

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 326 · book page 304 · visual evidence · lines 4101–4101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=326|PDF page 326]]

> Page inventory records 0 embedded image placements and 348 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=326|View original page]]

### Evidence r586

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b02 · lines 4112–4115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> Sarsa(λ) with binary features and linear function approximation
> for estimating w>x ⇡q⇡or q⇤
> ````

### Evidence r587

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b03 · lines 4119–4124 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> Input: a function F(s, a) returning the set of (indices of) active features for s, a
> Input: a policy ⇡
> Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1], small " > 0
> Initialize: w = (w1, . . . , wd)> 2 Rd (e.g., w = 0), z = (z1, . . . , zd)> 2 Rd
> ````

### Evidence r588

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b04 · lines 4128–4130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> Loop for each episode:
> ````

### Evidence r589

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b05 · lines 4134–4139 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> Initialize S
> Choose A ⇠⇡(·|S) or "-greedy according to ˆq(S, ·, w)
> z 0
> Loop for each step of episode:
> ````

### Evidence r590

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b06 · lines 4143–4145 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> Take action A, observe R, S0
> ````

### Evidence r591

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b07 · lines 4149–4152 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> δ R
> Loop for i in F(S, A):
> ````

### Evidence r592

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b08 · lines 4156–4163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> δ δ −wi
> zi zi + 1
> (accumulating traces)
> or zi 1
> (replacing traces)
> If S0 is terminal then:
> ````

### Evidence r593

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b09 · lines 4167–4175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> w w + ↵δz
> Go to next episode
> Choose A0 ⇠⇡(·|S0) or "-greedy according to ˆq(S0, ·, w)
> Loop for i in F(S0, A0): δ δ + γwi
> w w + ↵δz
> z γλz
> S S0; A A0
> ````

### Evidence r594

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b10 · lines 4179–4181 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> Exercise 12.6 Modify the pseudocode for Sarsa(λ) to use dutch traces (12.11) without the
> ````

### Evidence r595

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b11 · lines 4185–4189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> other distinctive features of a true online algorithm. Assume linear function approximation
> and binary features.
> ⇤
> ````

### Evidence r596

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b12 · lines 4193–4202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> Example 12.2: Sarsa(λ) on Mountain Car Figure 12.10 (left) on the next page
> shows results with Sarsa(λ) on the Mountain Car task introduced in Example 10.1. The
> function approximation, action selection, and environmental details were exactly as in
> Chapter 10, and thus it is appropriate to numerically compare these results with the
> Chapter 10 results for n-step Sarsa (right side of the ﬁgure). The earlier results varied the
> update length n whereas here for Sarsa(λ) we vary the trace parameter λ, which plays
> a similar role. The fading-trace bootstrapping strategy of Sarsa(λ) appears to result in
> more eﬃcient learning on this problem.
> ````

### Evidence r597

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · b13 · lines 4206–4212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> ````text
> There is also an action-value version of our ideal TD method, the online λ-return algo-
> rithm (Section 12.4) and its eﬃcient implementation as true online TD(λ) (Section 12.5).
> Everything in Section 12.4 goes through without change other than to use the action-value
> form of the n-step return given at the beginning of the current section. The analyses in
> Sections 12.5 and 12.6 also carry through for action values, the only change being the use
> ````

### Evidence r598

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 327 · book page 305 · visual evidence · lines 4216–4216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=327|PDF page 327]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=327|View original page]]

### Evidence r600

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b02 · lines 4227–4230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Sarsa(λ) with replacing traces
> n-step Sarsa
> ````

### Evidence r601

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b03 · lines 4234–4236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 300
> ````

### Evidence r602

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b04 · lines 4240–4242 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 300
> ````

### Evidence r603

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b05 · lines 4246–4249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> n=16
> n=1
> ````

### Evidence r604

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b06 · lines 4253–4255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> n=8
> ````

### Evidence r605

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b07 · lines 4259–4261 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 280
> ````

### Evidence r606

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b08 · lines 4265–4267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 280
> ````

### Evidence r607

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b09 · lines 4271–4274 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=.99
> λ=.84
> ````

### Evidence r608

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b10 · lines 4278–4280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> n=4
> ````

### Evidence r609

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b11 · lines 4284–4286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 260
> ````

### Evidence r610

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b12 · lines 4290–4292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 260
> ````

### Evidence r611

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b13 · lines 4296–4298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=.98
> ````

### Evidence r612

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b14 · lines 4302–4304 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> n=2
> ````

### Evidence r613

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b15 · lines 4308–4310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> n=16
> ````

### Evidence r614

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b16 · lines 4314–4316 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 240
> ````

### Evidence r615

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b17 · lines 4320–4322 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 240
> ````

### Evidence r616

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b18 · lines 4326–4328 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=.92
> ````

### Evidence r617

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b19 · lines 4332–4334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=0
> ````

### Evidence r618

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b20 · lines 4338–4341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Mountain Car
> Steps per episode
> ````

### Evidence r619

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b21 · lines 4345–4348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> averaged over
> ﬁrst 50 episodes
> ````

### Evidence r620

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b22 · lines 4352–4354 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 220
> ````

### Evidence r621

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b23 · lines 4358–4360 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 220
> ````

### Evidence r622

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b24 · lines 4364–4369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> n=1
> n=2
> n=4
> n=8
> ````

### Evidence r623

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b25 · lines 4373–4375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=.68
> ````

### Evidence r624

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b26 · lines 4379–4384 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 0
> 0.5
> 1
> 1.5
> ````

### Evidence r625

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b27 · lines 4388–4390 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> and 100 runs
> ````

### Evidence r626

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b28 · lines 4394–4396 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=.84
> ````

### Evidence r627

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b29 · lines 4400–4402 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 200
> ````

### Evidence r628

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b30 · lines 4406–4408 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=.96
> ````

### Evidence r629

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b31 · lines 4412–4414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 180
> ````

### Evidence r630

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b32 · lines 4418–4420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> λ=.92
> ````

### Evidence r631

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b33 · lines 4424–4429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 0
> 0.5
> 1
> 1.5
> ````

### Evidence r632

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b34 · lines 4433–4438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 0
> 0.5
> 1
> 1.5
> ````

### Evidence r633

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b35 · lines 4442–4445 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> ×  number of tilings (8)
> ↵
> ````

### Evidence r634

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b36 · lines 4449–4452 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> ×  number of tilings (8)
> ↵
> ````

### Evidence r635

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b37 · lines 4456–4459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Figure 12.10: Early performance on the Mountain Car task of Sarsa(λ) with replacing traces
> and n-step Sarsa (copied from Figure 10.4) as a function of the step size, ↵.
> ````

### Evidence r636

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b38 · lines 4463–4468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> of state–action feature vectors xt = x(St, At) instead of state feature vectors xt = x(St).
> Pseudocode for the resulting eﬃcient algorithm, called true online Sarsa(λ) is given in
> the box on the next page. The ﬁgure below compares the performance of various versions
> of Sarsa(λ) on the Mountain Car example.
> ````

### Evidence r637

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b39 · lines 4472–4474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −150
> ````

### Evidence r638

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b40 · lines 4478–4482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 7UXHRQOLQH6DUVD
> λ
>
> ````

### Evidence r639

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b41 · lines 4486–4488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −200
> ````

### Evidence r640

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b42 · lines 4492–4494 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Sarsa(λ) with replacing traces
> ````

### Evidence r641

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b43 · lines 4498–4500 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −250
> ````

### Evidence r642

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b44 · lines 4504–4506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Sarsa(λ), replacing, clearing
> ````

### Evidence r643

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b45 · lines 4510–4512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −300
> ````

### Evidence r644

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b46 · lines 4516–4519 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Sarsa(λ) with replacing traces
> and clearing the traces of other actions
> ````

### Evidence r645

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b47 · lines 4523–4526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Mountain Car
> Reward per episode
> ````

### Evidence r646

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b48 · lines 4530–4532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −350
> ````

### Evidence r647

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b49 · lines 4536–4538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Sarsa(λ), replacing, no clearing
> ````

### Evidence r648

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b50 · lines 4542–4545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> averaged over
> ﬁrst 20 episodes
> ````

### Evidence r649

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b51 · lines 4549–4551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −400
> ````

### Evidence r650

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b52 · lines 4555–4557 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> and 100 runs
> ````

### Evidence r651

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b53 · lines 4561–4563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −450
> ````

### Evidence r652

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b54 · lines 4567–4569 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Sarsa(λ) with accumulating traces
> ````

### Evidence r653

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b55 · lines 4573–4575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> −500
> ````

### Evidence r654

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b56 · lines 4579–4581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Sarsa(λ), accumulating
> ````

### Evidence r655

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b57 · lines 4585–4597 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> 0.2
> 0.4
> 0.6
> 0.8
> 1
> 1.2
> 1.4
> 1.6
> 1.8
> 2
> −550
> ````

### Evidence r656

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b58 · lines 4601–4604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> ×  number of tilings (8)
> ↵
> ````

### Evidence r657

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · b59 · lines 4608–4613 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> ````text
> Figure 12.11: Summary comparison of Sarsa(λ) algorithms on the Mountain Car task. True
> online Sarsa(λ) performed better than regular Sarsa(λ) with both accumulating and replacing
> traces. Also included is a version of Sarsa(λ) with replacing traces in which, on each time step,
> the traces for the state and the actions not selected were set to zero.
> ````

### Evidence r658

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 328 · book page 306 · visual evidence · lines 4617–4617 · [[AI Engineer - Attachments/RLbook2020.pdf#page=328|PDF page 328]]

> Page inventory records 3 embedded image placements and 355 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=328|View original page]]

### Evidence r660

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b02 · lines 4628–4630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> True online Sarsa(λ) for estimating w>x ⇡q⇡or q⇤
> ````

### Evidence r661

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b03 · lines 4634–4639 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> Input: a feature function x : S+ ⇥A ! Rd such that x(terminal, ·) = 0
> Input: a policy ⇡(if estimating q⇡)
> Algorithm parameters: step size ↵> 0, trace decay rate λ 2 [0, 1], small " > 0
> Initialize: w 2 Rd (e.g., w = 0)
> ````

### Evidence r662

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b04 · lines 4643–4645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> Loop for each episode:
> ````

### Evidence r663

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b05 · lines 4649–4658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> Initialize S
> Choose A ⇠⇡(·|S) or "-greedy according to ˆq(S, ·, w)
> x x(S, A)
> z 0
> Qold 0
> Loop for each step of episode:
> |
> Take action A, observe R, S0
> ````

### Evidence r664

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b06 · lines 4662–4671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> |
> Choose A0 ⇠⇡(·|S0) or "-greedy according to ˆq(S0, ·, w)
> |
> x0 x(S0, A0)
> |
> Q w>x
> |
> Q0 w>x0
> ````

### Evidence r665

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b07 · lines 4675–4680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> |
> δ R + γQ0 −Q
> |
> z γλz +
> ````

### Evidence r666

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b08 · lines 4684–4686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> #
> ````

### Evidence r667

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b09 · lines 4690–4693 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> 1 −↵γλz>x
> $
> ````

### Evidence r668

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b10 · lines 4697–4703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> x
> |
> w w + ↵(δ + Q −Qold)z −↵(Q −Qold)x
> |
> Qold Q0
> ````

### Evidence r669

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b11 · lines 4707–4710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> |
> x x0
> ````

### Evidence r670

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b12 · lines 4714–4717 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> |
> A A0
> ````

### Evidence r671

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b13 · lines 4721–4723 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> until S0 is terminal
> ````

### Evidence r672

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b14 · lines 4727–4731 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> Finally, there is also a truncated version of Sarsa(λ), called forward Sarsa(λ) (van
> Seijen, 2016), which appears to be a particularly e↵ective model-free control method for
> use in conjunction with multi-layer artiﬁcial neural networks.
> ````

### Evidence r673

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b15 · lines 4735–4738 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> 12.8
> Variable λ and γ
> ````

### Evidence r674

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b16 · lines 4742–4744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> We are starting now to reach the end of our development of fundamental TD learning
> ````

### Evidence r675

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b17 · lines 4748–4755 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> algorithms. To present the ﬁnal algorithms in their most general forms, it is useful to
> generalize the degree of bootstrapping and discounting beyond constant parameters to
> functions potentially dependent on the state and action. That is, each time step will have
> a di↵erent λ and γ, denoted λt and γt. We change notation now so that λ : S⇥A ! [0, 1]
> is now a function from states and actions to the unit interval such that λt .= λ(St, At), and
> similarly, γ : S ! [0, 1] is a function from states to the unit interval such that γt
> ````

### Evidence r676

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · b18 · lines 4759–4763 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> ````text
> .= γ(St).
> Introducing the function γ, the termination function, is particularly signiﬁcant because
> it changes the return, the fundamental random variable whose expectation we seek to
> ````

### Evidence r677

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 329 · book page 307 · visual evidence · lines 4767–4767 · [[AI Engineer - Attachments/RLbook2020.pdf#page=329|PDF page 329]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=329|View original page]]

### Evidence r679

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b02 · lines 4778–4780 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> estimate. Now the return is deﬁned more generally as
> ````

### Evidence r680

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b03 · lines 4784–4786 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> Gt .= Rt+1 + γt+1Gt+1
> ````

### Evidence r681

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b04 · lines 4790–4792 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> = Rt+1 + γt+1Rt+2 + γt+1γt+2Rt+3 + γt+1γt+2γt+3Rt+4 + · · ·
> ````

### Evidence r682

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b05 · lines 4796–4798 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> =
> ````

### Evidence r683

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b06 · lines 4802–4805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> Rk+1,
> (12.17)
> ````

### Evidence r684

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b07 · lines 4809–4811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> γi
> ````

### Evidence r685

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b08 · lines 4815–4817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> !
> ````

### Evidence r686

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b09 · lines 4821–4823 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> i=t+1
> ````

### Evidence r687

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b10 · lines 4827–4829 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> k=t
> ````

### Evidence r688

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b11 · lines 4833–4836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> 1
> X
> ````

### Evidence r689

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b12 · lines 4840–4844 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
>  
> k
> Y
> ````

### Evidence r690

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b13 · lines 4848–4850 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> where, to assure the sums are ﬁnite, we require that Q1
> ````

### Evidence r691

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b14 · lines 4854–4866 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> k=t γk = 0 with probability one for
> all t. One convenient aspect of this deﬁnition is that it enables the episodic setting and
> its algorithms to be presented in terms of a single stream of experience, without special
> terminal states, start distributions, or termination times. An erstwhile terminal state
> becomes a state at which γ(s) = 0 and which transitions to the start distribution. In that
> way (and by choosing γ(·) as a constant in all other states) we can recover the classical
> episodic setting as a special case. State dependent termination includes other prediction
> cases such as pseudo termination, in which we seek to predict a quantity without altering
> the ﬂow of the Markov process. Discounted returns can be thought of as such a quantity,
> in which case state-dependent termination uniﬁes the episodic and discounted-continuing
> cases. (The undiscounted-continuing case still needs some special treatment.)
> ````

### Evidence r692

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b15 · lines 4870–4875 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> The generalization to variable bootstrapping is not a change in the problem, like
> discounting, but a change in the solution strategy. The generalization a↵ects the λ-
> returns for states and actions. The new state-based λ-return can be written recursively
> as
> ````

### Evidence r693

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b16 · lines 4879–4881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> Gλs
> ````

### Evidence r694

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b17 · lines 4885–4888 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ,
> (12.18)
> ````

### Evidence r695

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b18 · lines 4892–4894 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> .= Rt+1 + γt+1
> ````

### Evidence r696

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b19 · lines 4898–4900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> t
> ````

### Evidence r697

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b20 · lines 4904–4906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> t+1
> ````

### Evidence r698

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b21 · lines 4910–4912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> (1 −λt+1)ˆv(St+1,wt) + λt+1Gλs
> ````

### Evidence r699

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b22 · lines 4916–4918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> #
> ````

### Evidence r700

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b23 · lines 4922–4924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> $
> ````

### Evidence r701

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b24 · lines 4928–4940 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> where now we have added the “s” to the superscript λ to remind us that this is a return
> that bootstraps from state values, distinguishing it from returns that bootstrap from
> action values, which we present below with “a” in the superscript. This equation says
> that the λ-return is the ﬁrst reward, undiscounted and una↵ected by bootstrapping, plus
> possibly a second term to the extent that we are not discounting at the next state (that
> is, according to γt+1; recall that this is zero if the next state is terminal). To the extent
> that we aren’t terminating at the next state, we have a second term which is itself divided
> into two cases depending on the degree of bootstrapping in the state. To the extent we
> are bootstrapping, this term is the estimated value at the state, whereas, to the extent
> that we are not bootstrapping, the term is the λ-return for the next time step. The
> action-based λ-return is either the Sarsa form
> ````

### Evidence r702

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b25 · lines 4944–4946 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> Gλa
> ````

### Evidence r703

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b26 · lines 4950–4953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ,
> (12.19)
> ````

### Evidence r704

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b27 · lines 4957–4959 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> .= Rt+1 + γt+1
> ````

### Evidence r705

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b28 · lines 4963–4965 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> t
> ````

### Evidence r706

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b29 · lines 4969–4971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> t+1
> ````

### Evidence r707

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b30 · lines 4975–4977 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> (1 −λt+1)ˆq(St+1, At+1, wt) + λt+1Gλa
> ````

### Evidence r708

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b31 · lines 4981–4983 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ⇣
> ````

### Evidence r709

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b32 · lines 4987–4989 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ⌘
> ````

### Evidence r710

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b33 · lines 4993–4995 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> or the Expected Sarsa form,
> ````

### Evidence r711

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b34 · lines 4999–5001 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> Gλa
> ````

### Evidence r712

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b35 · lines 5005–5008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ,
> (12.20)
> ````

### Evidence r713

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b36 · lines 5012–5014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> .= Rt+1 + γt+1
> ````

### Evidence r714

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b37 · lines 5018–5020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> t
> ````

### Evidence r715

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b38 · lines 5024–5026 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> t+1
> ````

### Evidence r716

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b39 · lines 5030–5032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> (1 −λt+1) ¯Vt(St+1) + λt+1Gλa
> ````

### Evidence r717

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b40 · lines 5036–5038 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ⇣
> ````

### Evidence r718

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b41 · lines 5042–5044 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ⌘
> ````

### Evidence r719

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b42 · lines 5048–5050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> where (7.8) is generalized to function approximation as
> ````

### Evidence r720

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b43 · lines 5054–5056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ¯Vt(s) .=
> ````

### Evidence r721

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b44 · lines 5060–5063 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> ⇡(a|s)ˆq(s, a, wt).
> (12.21)
> ````

### Evidence r722

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b45 · lines 5067–5069 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> a
> ````

### Evidence r723

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 330 · book page 308 · b46 · lines 5073–5075 · [[AI Engineer - Attachments/RLbook2020.pdf#page=330|PDF page 330]]

> ````text
> X
> ````

### Evidence r726

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b02 · lines 5090–5092 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> Exercise 12.7 Generalize the three recursive equations above to their truncated versions,
> ````

### Evidence r727

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b03 · lines 5096–5098 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> deﬁning Gλs
> ````

### Evidence r728

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b04 · lines 5102–5105 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t:h.
> ⇤
> ````

### Evidence r729

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b05 · lines 5109–5111 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t:h and Gλa
> ````

### Evidence r730

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b06 · lines 5115–5118 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> 12.9
> O↵-policy Traces with Control Variates
> ````

### Evidence r731

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b07 · lines 5122–5128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> The ﬁnal step is to incorporate importance sampling. For methods using non-truncated
> λ-returns, there is not a practical option in which the importance-sampling weighting is
> applied to the target return (as there is for n-step methods as explained in Section 7.3).
> Instead, we move directly to the bootstrapping generalization of per-decision importance
> sampling with control variates (Section 7.4).
> ````

### Evidence r732

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b08 · lines 5132–5135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> In the state case, our ﬁnal deﬁnition of the λ-return generalizes (12.18), after the model
> of (7.13), to
> ````

### Evidence r733

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b09 · lines 5139–5141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> Gλs
> ````

### Evidence r734

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b10 · lines 5145–5147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> .= ⇢t
> ````

### Evidence r735

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b11 · lines 5151–5153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> Rt+1 +γt+1
> ````

### Evidence r736

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b12 · lines 5157–5159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t
> ````

### Evidence r737

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b13 · lines 5163–5165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t+1
> ````

### Evidence r738

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b14 · lines 5169–5171 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> (1−λt+1)ˆv(St+1,wt)+λt+1Gλs
> ````

### Evidence r739

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b15 · lines 5175–5177 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> +(1−⇢t)ˆv(St,wt), (12.22)
> ````

### Evidence r740

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b16 · lines 5181–5183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> ⇣
> ````

### Evidence r741

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b17 · lines 5187–5189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> #
> ````

### Evidence r742

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b18 · lines 5193–5195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> $⌘
> ````

### Evidence r743

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b19 · lines 5199–5201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> where ⇢t = ⇡(At|St)
> ````

### Evidence r744

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b20 · lines 5205–5209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> b(At|St) is the usual single-step importance sampling ratio. Much like the
> other returns we have seen in this book, this ﬁnal λ-return can be approximated simply
> in terms of sums of the state-based TD error,
> ````

### Evidence r745

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b21 · lines 5213–5215 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> δs
> ````

### Evidence r746

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b22 · lines 5219–5221 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t
> ````

### Evidence r747

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b23 · lines 5225–5228 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> .= Rt+1 + γt+1ˆv(St+1,wt) −ˆv(St,wt),
> (12.23)
> ````

### Evidence r748

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b24 · lines 5232–5234 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> as
> ````

### Evidence r749

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b25 · lines 5238–5240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> Gλs
> ````

### Evidence r750

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b26 · lines 5244–5246 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> δs
> ````

### Evidence r751

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b27 · lines 5250–5253 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> γiλi⇢i,
> (12.24)
> ````

### Evidence r752

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b28 · lines 5257–5259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> k
> ````

### Evidence r753

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b29 · lines 5263–5266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t
> ⇡ˆv(St,wt) + ⇢t
> ````

### Evidence r754

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b30 · lines 5270–5272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> i=t+1
> ````

### Evidence r755

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b31 · lines 5276–5278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> k=t
> ````

### Evidence r756

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b32 · lines 5282–5285 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> 1
> X
> ````

### Evidence r757

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b33 · lines 5289–5292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> k
> Y
> ````

### Evidence r758

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b34 · lines 5296–5298 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> with the approximation becoming exact if the approximate value function does not change.
> ````

### Evidence r759

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b35 · lines 5302–5306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> Exercise 12.8 Prove that (12.24) becomes exact if the value function does not change.
> To save writing, consider the case of t = 0, and use the notation Vk .= ˆv(Sk,w).
> ⇤
> ````

### Evidence r760

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b36 · lines 5310–5312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> Exercise 12.9 The truncated version of the general o↵-policy return is denoted Gλs
> ````

### Evidence r761

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b37 · lines 5316–5321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t:h.
> Guess the correct equation, based on (12.24).
> ⇤
> The above form of the λ-return (12.24) is convenient to use in a forward-view update,
> ````

### Evidence r762

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b38 · lines 5325–5327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> Gλs
> ````

### Evidence r763

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b39 · lines 5331–5333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> wt+1 = wt + ↵
> ````

### Evidence r764

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b40 · lines 5337–5340 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> t
> −ˆv(St,wt)
> ````

### Evidence r765

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b41 · lines 5344–5346 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> rˆv(St,wt)
> ````

### Evidence r766

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b42 · lines 5350–5352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> #
> ````

### Evidence r767

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b43 · lines 5356–5358 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> $
> ````

### Evidence r768

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b44 · lines 5362–5364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> δs
> ````

### Evidence r769

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b45 · lines 5368–5370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> γiλi⇢i
> ````

### Evidence r770

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b46 · lines 5374–5376 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> k
> ````

### Evidence r771

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b47 · lines 5380–5382 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> ⇡wt + ↵⇢t
> ````

### Evidence r772

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b48 · lines 5386–5388 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> rˆv(St,wt),
> ````

### Evidence r773

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b49 · lines 5392–5394 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> !
> ````

### Evidence r774

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b50 · lines 5398–5400 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> i=t+1
> ````

### Evidence r775

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b51 · lines 5404–5406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> k=t
> ````

### Evidence r776

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b52 · lines 5410–5413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
>  1
> X
> ````

### Evidence r777

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b53 · lines 5417–5420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> k
> Y
> ````

### Evidence r778

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 331 · book page 309 · b54 · lines 5424–5430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=331|PDF page 331]]

> ````text
> which to the experienced eye looks like an eligibility-based TD update—the product is
> like an eligibility trace and it is multiplied by TD errors. But this is just one time step of
> a forward view. The relationship that we are looking for is that the forward-view update,
> summed over time, is approximately equal to a backward-view update, summed over
> time (this relationship is only approximate because again we ignore changes in the value
> ````

### Evidence r781

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b02 · lines 5445–5447 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> function). The sum of the forward-view update over time is
> ````

### Evidence r782

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b03 · lines 5451–5453 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ↵⇢tδs
> ````

### Evidence r783

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b04 · lines 5457–5459 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γiλi⇢i
> ````

### Evidence r784

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b05 · lines 5463–5465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> krˆv(St,wt)
> ````

### Evidence r785

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b06 · lines 5469–5471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> (wt+1 −wt) ⇡
> ````

### Evidence r786

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b07 · lines 5475–5477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=0
> ````

### Evidence r787

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b08 · lines 5481–5483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=0
> ````

### Evidence r788

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b09 · lines 5487–5489 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> i=t+1
> ````

### Evidence r789

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b10 · lines 5493–5495 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k=t
> ````

### Evidence r790

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b11 · lines 5499–5502 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> 1
> X
> ````

### Evidence r791

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b12 · lines 5506–5509 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> 1
> X
> ````

### Evidence r792

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b13 · lines 5513–5516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> 1
> X
> ````

### Evidence r793

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b14 · lines 5520–5523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> Y
> ````

### Evidence r794

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b15 · lines 5527–5529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> =
> ````

### Evidence r795

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b16 · lines 5533–5535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γiλi⇢i
> ````

### Evidence r796

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b17 · lines 5539–5541 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> ````

### Evidence r797

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b18 · lines 5545–5547 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ↵⇢trˆv(St,wt)δs
> ````

### Evidence r798

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b19 · lines 5551–5553 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=0
> ````

### Evidence r799

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b20 · lines 5557–5559 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> i=t+1
> ````

### Evidence r800

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b21 · lines 5563–5565 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k=0
> ````

### Evidence r801

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b22 · lines 5569–5572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> 1
> X
> ````

### Evidence r802

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b23 · lines 5576–5579 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> X
> ````

### Evidence r803

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b24 · lines 5583–5586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> Y
> ````

### Evidence r804

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b25 · lines 5590–5592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=x
> ````

### Evidence r805

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b26 · lines 5596–5598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k=x
> ````

### Evidence r806

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b27 · lines 5602–5604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=x)
> ````

### Evidence r807

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b28 · lines 5608–5610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> Py
> ````

### Evidence r808

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b29 · lines 5614–5616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> Pk
> ````

### Evidence r809

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b30 · lines 5620–5622 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> =
> ````

### Evidence r810

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b31 · lines 5626–5628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ↵δs
> ````

### Evidence r811

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b32 · lines 5632–5634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> (using the summation rule: Py
> ````

### Evidence r812

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b33 · lines 5638–5640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k=t = Py
> ````

### Evidence r813

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b34 · lines 5644–5646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γiλi⇢i,
> ````

### Evidence r814

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b35 · lines 5650–5652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> ````

### Evidence r815

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b36 · lines 5656–5658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ⇢trˆv(St,wt)
> ````

### Evidence r816

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b37 · lines 5662–5664 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=0
> ````

### Evidence r817

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b38 · lines 5668–5670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> i=t+1
> ````

### Evidence r818

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b39 · lines 5674–5676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k=0
> ````

### Evidence r819

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b40 · lines 5680–5683 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> 1
> X
> ````

### Evidence r820

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b41 · lines 5687–5690 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> X
> ````

### Evidence r821

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b42 · lines 5694–5697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> Y
> ````

### Evidence r822

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b43 · lines 5701–5706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> which would be in the form of the sum of a backward-view TD update if the entire
> expression from the second sum on could be written and updated incrementally as an
> eligibility trace, which we now show can be done. That is, we show that if this expression
> was the trace at time k, then we could update it from its value at time k −1 by:
> ````

### Evidence r823

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b44 · lines 5710–5712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> zk =
> ````

### Evidence r824

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b45 · lines 5716–5718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γiλi⇢i
> ````

### Evidence r825

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b46 · lines 5722–5724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ⇢trˆv(St,wt)
> ````

### Evidence r826

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b47 · lines 5728–5730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=0
> ````

### Evidence r827

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b48 · lines 5734–5736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> i=t+1
> ````

### Evidence r828

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b49 · lines 5740–5743 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> X
> ````

### Evidence r829

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b50 · lines 5747–5750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> Y
> ````

### Evidence r830

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b51 · lines 5754–5756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> =
> ````

### Evidence r831

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b52 · lines 5760–5762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ⇢trˆv(St,wt)
> ````

### Evidence r832

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b53 · lines 5766–5770 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γiλi⇢i
> +
> ⇢krˆv(Sk,wk)
> ````

### Evidence r833

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b54 · lines 5774–5776 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=0
> ````

### Evidence r834

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b55 · lines 5780–5782 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> i=t+1
> ````

### Evidence r835

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b56 · lines 5786–5789 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k−1
> X
> ````

### Evidence r836

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b57 · lines 5793–5796 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k
> Y
> ````

### Evidence r837

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b58 · lines 5800–5802 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> = γkλk⇢k
> ````

### Evidence r838

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b59 · lines 5806–5808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γiλi⇢i
> ````

### Evidence r839

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b60 · lines 5812–5814 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ⇢trˆv(St,wt)
> ````

### Evidence r840

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b61 · lines 5818–5821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> +
> ⇢krˆv(Sk,wk)
> ````

### Evidence r841

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b62 · lines 5825–5827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> t=0
> ````

### Evidence r842

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b63 · lines 5831–5833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> i=t+1
> ````

### Evidence r843

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b64 · lines 5837–5840 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k−1
> X
> ````

### Evidence r844

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b65 · lines 5844–5847 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> k−1
> Y
> ````

### Evidence r845

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b66 · lines 5851–5853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ,
> ````

### Evidence r846

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b67 · lines 5857–5859 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> = ⇢k
> ````

### Evidence r847

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b68 · lines 5863–5868 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> |
> {z
> }
> zk−1
> ````

### Evidence r848

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b69 · lines 5872–5874 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γkλkzk−1 + rˆv(Sk,wk)
> ````

### Evidence r849

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b70 · lines 5878–5880 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> #
> ````

### Evidence r850

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b71 · lines 5884–5886 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> $
> ````

### Evidence r851

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b72 · lines 5890–5893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> which, changing the index from k to t, is the general accumulating trace update for state
> values:
> ````

### Evidence r852

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b73 · lines 5897–5900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> ,
> (12.25)
> ````

### Evidence r853

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b74 · lines 5904–5906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> zt .= ⇢t
> ````

### Evidence r854

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b75 · lines 5910–5912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> γtλtzt−1 + rˆv(St,wt)
> ````

### Evidence r855

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b76 · lines 5916–5918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> #
> ````

### Evidence r856

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b77 · lines 5922–5924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> $
> ````

### Evidence r857

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b78 · lines 5928–5936 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> This eligibility trace, together with the usual semi-gradient parameter-update rule for
> TD(λ) (12.7), forms a general TD(λ) algorithm that can be applied to either on-policy or
> o↵-policy data. In the on-policy case, the algorithm is exactly TD(λ) because ⇢t is alway
> 1 and (12.25) becomes the usual accumulating trace (12.5) (extended to variable λ and
> γ). In the o↵-policy case, the algorithm often works well but, as a semi-gradient method,
> is not guaranteed to be stable. In the next few sections we will consider extensions of it
> that do guarantee stability.
> ````

### Evidence r858

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 332 · book page 310 · b79 · lines 5940–5945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=332|PDF page 332]]

> ````text
> A very similar series of steps can be followed to derive the o↵-policy eligibility traces
> for action-value methods and corresponding general Sarsa(λ) algorithms. One could start
> with either recursive form for the general action-based λ-return, (12.19) or (12.20), but
> the latter (the Expected Sarsa form) works out to be simpler. We extend (12.20) to the
> ````

### Evidence r861

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b02 · lines 5960–5962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> o↵-policy case after the model of (7.14) to produce
> ````

### Evidence r862

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b03 · lines 5966–5968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> Gλa
> ````

### Evidence r863

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b04 · lines 5972–5974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ⇢t+1Gλa
> ````

### Evidence r864

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b05 · lines 5978–5980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> .= Rt+1+γt+1
> ````

### Evidence r865

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b06 · lines 5984–5986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t
> ````

### Evidence r866

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b07 · lines 5990–5992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> (1−λt+1) ¯Vt(St+1)+λt+1
> ````

### Evidence r867

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b08 · lines 5996–5998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t+1+ ¯Vt(St+1)−⇢t+1ˆq(St+1, At+1, wt)
> ````

### Evidence r868

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b09 · lines 6002–6004 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ⇣
> ````

### Evidence r869

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b10 · lines 6008–6010 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ⇤⌘
> ````

### Evidence r870

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b11 · lines 6014–6016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ⇥
> ````

### Evidence r871

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b12 · lines 6020–6022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> Gλa
> ````

### Evidence r872

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b13 · lines 6026–6028 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> (12.26)
> ````

### Evidence r873

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b14 · lines 6032–6034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ¯Vt(St+1) + λt+1⇢t+1
> ````

### Evidence r874

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b15 · lines 6038–6040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> = Rt+1 + γt+1
> ````

### Evidence r875

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b16 · lines 6044–6046 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t+1 −ˆq(St+1, At+1, wt)
> ````

### Evidence r876

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b17 · lines 6050–6052 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ⇣
> ````

### Evidence r877

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b18 · lines 6056–6058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ⇥
> ````

### Evidence r878

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b19 · lines 6062–6064 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> ⇤⌘
> ````

### Evidence r879

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b20 · lines 6068–6071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> where ¯Vt(St+1) is as given by (12.21). Again the λ-return can be written approximately
> as the sum of TD errors,
> ````

### Evidence r880

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b21 · lines 6075–6077 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> Gλa
> ````

### Evidence r881

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b22 · lines 6081–6083 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> δa
> ````

### Evidence r882

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b23 · lines 6087–6090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> γiλi⇢i,
> (12.27)
> ````

### Evidence r883

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b24 · lines 6094–6096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> k
> ````

### Evidence r884

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b25 · lines 6100–6103 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t
> ⇡ˆq(St, At, wt) +
> ````

### Evidence r885

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b26 · lines 6107–6109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> i=t+1
> ````

### Evidence r886

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b27 · lines 6113–6115 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> k=t
> ````

### Evidence r887

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b28 · lines 6119–6122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> 1
> X
> ````

### Evidence r888

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b29 · lines 6126–6129 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> k
> Y
> ````

### Evidence r889

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b30 · lines 6133–6135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> using the expectation form of the action-based TD error:
> ````

### Evidence r890

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b31 · lines 6139–6141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> δa
> ````

### Evidence r891

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b32 · lines 6145–6148 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t = Rt+1 + γt+1 ¯Vt(St+1) −ˆq(St, At, wt).
> (12.28)
> ````

### Evidence r892

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b33 · lines 6152–6155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> As before, the approximation becomes exact if the approximate value function does not
> change.
> ````

### Evidence r893

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b34 · lines 6159–6163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> Exercise 12.10 Prove that (12.27) becomes exact if the value function does not change.
> To save writing, consider the case of t = 0, and use the notation Qk = ˆq(Sk, Ak, w). Hint:
> Start by writing out δa
> ````

### Evidence r894

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b35 · lines 6167–6172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> 0 and Gλa
> 0 , then Gλa
> 0 −Q0.
> ⇤
> ````

### Evidence r895

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b36 · lines 6176–6178 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> Exercise 12.11 The truncated version of the general o↵-policy return is denoted Gλa
> ````

### Evidence r896

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b37 · lines 6182–6189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t:h.
> Guess the correct equation for it, based on (12.27).
> ⇤
> Using steps entirely analogous to those for the state case, one can write a forward-view
> update based on (12.27), transform the sum of the updates using the summation rule,
> and ﬁnally derive the following form for the eligibility trace for action values:
> ````

### Evidence r897

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b38 · lines 6193–6196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> zt .= γtλt⇢tzt−1 + rˆq(St, At, wt).
> (12.29)
> ````

### Evidence r898

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b39 · lines 6200–6209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> This eligibility trace, together with the expectation-based TD error (12.28) and the usual
> semi-gradient parameter-update rule (12.7), forms an elegant, eﬃcient Expected Sarsa(λ)
> algorithm that can be applied to either on-policy or o↵-policy data. It is probably the
> best algorithm of this type at the current time (though of course it is not guaranteed to
> be stable until combined in some way with one of the methods presented in the following
> sections). In the on-policy case with constant λ and γ, and the usual state–action TD
> error (12.16), the algorithm would be identical to the Sarsa(λ) algorithm presented in
> Section 12.7.
> ````

### Evidence r899

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b40 · lines 6213–6215 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> Exercise 12.12 Show in detail the steps outlined above for deriving (12.29) from (12.27).
> ````

### Evidence r900

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b41 · lines 6219–6221 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> Start with the update (12.15), substitute Gλa
> ````

### Evidence r901

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b42 · lines 6225–6228 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t
> from (12.26) for Gλ
> ````

### Evidence r902

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 333 · book page 311 · b43 · lines 6232–6241 · [[AI Engineer - Attachments/RLbook2020.pdf#page=333|PDF page 333]]

> ````text
> t , then follow similar
> steps as led to (12.25).
> ⇤
> At λ = 1, these algorithms become closely related to corresponding Monte Carlo
> algorithms. One might expect that an exact equivalence would hold for episodic problems
> and o↵-line updating, but in fact the relationship is subtler and slightly weaker than that.
> Under these most favorable conditions still there is not an episode by episode equiva-
> lence of updates, only of their expectations. This should not be surprising as these methods
> ````

### Evidence r905

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 334 · book page 312 · b02 · lines 6256–6268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=334|PDF page 334]]

> ````text
> make irrevocable updates as a trajectory unfolds, whereas true Monte Carlo methods
> would make no update for a trajectory if any action within it has zero probability under
> the target policy. In particular, all of these methods, even at λ = 1, still bootstrap in
> the sense that their targets depend on the current value estimates—it’s just that the
> dependence cancels out in expected value. Whether this is a good or bad property in
> practice is another question. Recently, methods have been proposed that do achieve an
> exact equivalence (Sutton, Mahmood, Precup and van Hasselt, 2014). These methods
> require an additional vector of “provisional weights” that keep track of updates which
> have been made but may need to be retracted (or emphasized) depending on the actions
> taken later. The state and state–action versions of these methods are called PTD(λ) and
> PQ(λ) respectively, where the ‘P’ stands for Provisional.
> ````

### Evidence r906

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 334 · book page 312 · b03 · lines 6272–6276 · [[AI Engineer - Attachments/RLbook2020.pdf#page=334|PDF page 334]]

> ````text
> The practical consequences of all these new o↵-policy methods have not yet been
> established. Undoubtedly, issues of high variance will arise as they do in all o↵-policy
> methods using importance sampling (Section 11.9).
> ````

### Evidence r907

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 334 · book page 312 · b04 · lines 6280–6291 · [[AI Engineer - Attachments/RLbook2020.pdf#page=334|PDF page 334]]

> ````text
> If λ < 1, then all these o↵-policy algorithms involve bootstrapping and the deadly
> triad applies (Section 11.3), meaning that they can be guaranteed stable only for the
> tabular case, for state aggregation, and for other limited forms of function approximation.
> For linear and more-general forms of function approximation the parameter vector may
> diverge to inﬁnity as in the examples in Chapter 11. As we discussed there, the challenge
> of o↵-policy learning has two parts. O↵-policy eligibility traces deal e↵ectively with the
> ﬁrst part of the challenge, correcting for the expected value of the targets, but not at
> all with the second part of the challenge, having to do with the distribution of updates.
> Algorithmic strategies for meeting the second part of the challenge of o↵-policy learning
> with eligibility traces are summarized in Section 12.11.
> ````

### Evidence r908

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 334 · book page 312 · b05 · lines 6295–6300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=334|PDF page 334]]

> ````text
> Exercise 12.13
> What are the dutch-trace and replacing-trace versions of o↵-policy
> eligibility traces for state-value and action-value methods?
> ⇤
> ````

### Evidence r909

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 334 · book page 312 · b06 · lines 6304–6307 · [[AI Engineer - Attachments/RLbook2020.pdf#page=334|PDF page 334]]

> ````text
> 12.10
> Watkins’s Q(λ) to Tree-Backup(λ)
> ````

### Evidence r910

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 334 · book page 312 · b07 · lines 6311–6321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=334|PDF page 334]]

> ````text
> Several methods have been proposed over the years to extend Q-learning to eligibility
> traces. The original is Watkins’s Q(λ), which decays its eligibility traces in the usual way
> as long as a greedy action was taken, then cuts the traces to zero after the ﬁrst non-greedy
> action. The backup diagram for Watkins’s Q(λ) is shown in Figure 12.12. In Chapter 6,
> we uniﬁed Q-learning and Expected Sarsa in the o↵-policy version of the latter, which
> includes Q-learning as a special case, and generalizes it to arbitrary target policies, and
> in the previous section of this chapter we completed our treatment of Expected Sarsa by
> generalizing it to o↵-policy eligibility traces. In Chapter 7, however, we distinguished
> n-step Expected Sarsa from n-step Tree Backup, where the latter retained the property
> ````

### Evidence r911

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 334 · book page 312 · b08 · lines 6325–6330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=334|PDF page 334]]

> ````text
> of not using importance sampling. It remains then to present the eligibility trace version
> of Tree Backup, which we will call Tree-Backup(λ), or TB(λ) for short. This is arguably
> the true successor to Q-learning because it retains its appealing absence of importance
> sampling even though it can be applied to o↵-policy data.
> ````

### Evidence r914

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b02 · lines 6346–6348 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> Watkins’s Q(λ)
> ````

### Evidence r915

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b03 · lines 6352–6354 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> St At
> ````

### Evidence r916

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b04 · lines 6358–6360 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> St+1 Rt+1
> ````

### Evidence r917

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b05 · lines 6364–6366 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> At+1
> ````

### Evidence r918

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b06 · lines 6370–6372 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> 1 −λ
> ````

### Evidence r919

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b07 · lines 6376–6378 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> St+2 Rt+2
> ````

### Evidence r920

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b08 · lines 6382–6384 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> OR
> ````

### Evidence r921

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b09 · lines 6388–6390 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> At+2
> ````

### Evidence r922

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b10 · lines 6394–6396 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> · · ·
> ````

### Evidence r923

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b11 · lines 6400–6402 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> (1 −λ)λ
> ````

### Evidence r924

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b12 · lines 6406–6408 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> · · ·
> ````

### Evidence r925

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b13 · lines 6412–6414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> · · ·
> ````

### Evidence r926

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b14 · lines 6418–6420 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> (1 −λ)λ2
> ````

### Evidence r927

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b15 · lines 6424–6426 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> ST RT
> ````

### Evidence r928

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b16 · lines 6430–6432 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> St+n Rt+n
> ````

### Evidence r929

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b17 · lines 6436–6438 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> = 1
> ````

### Evidence r930

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b18 · lines 6442–6444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> · · ·
> ````

### Evidence r931

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b19 · lines 6448–6450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> λT −t−1
> ````

### Evidence r932

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b20 · lines 6454–6456 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> First non-greedy action
> ````

### Evidence r933

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b21 · lines 6460–6462 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> X
> ````

### Evidence r934

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b22 · lines 6466–6468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> λn−1
> ````

### Evidence r935

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b23 · lines 6472–6475 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> Figure 12.12: The backup diagram for Watkins’s Q(λ). The series of component updates ends
> either with the end of the episode or with the ﬁrst nongreedy action, whichever comes ﬁrst.
> ````

### Evidence r936

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b24 · lines 6479–6486 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> The concept of TB(λ) is straightforward. As shown in its backup diagram in Fig-
> ure 12.13, the tree-backup updates of each length (from Section 7.5) are weighted in the
> usual way dependent on the bootstrapping parameter λ. To get the detailed equations,
> with the right indices on the general bootstrapping and discounting parameters, it is
> best to start with a recursive form (12.20) for the λ-return using action values, and then
> expand the bootstrapping case of the target after the model of (7.16):
> ````

### Evidence r937

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b25 · lines 6490–6492 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> Gλa
> ````

### Evidence r938

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b26 · lines 6496–6498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> .= Rt+1+γt+1
> ````

### Evidence r939

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b27 · lines 6502–6504 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> t
> ````

### Evidence r940

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b28 · lines 6508–6510 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> t+1
> ````

### Evidence r941

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b29 · lines 6514–6516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> (1−λt+1) ¯Vt(St+1)+λt+1
> ````

### Evidence r942

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b30 · lines 6520–6522 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> ⇡(a|St+1)ˆq(St+1, a, wt)+⇡(At+1|St+1)Gλa
> ````

### Evidence r943

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b31 · lines 6526–6528 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> ✓
> ````

### Evidence r944

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b32 · lines 6532–6534 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> i◆
> ````

### Evidence r945

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b33 · lines 6538–6540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> a6=At+1
> ````

### Evidence r946

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b34 · lines 6544–6546 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> h X
> ````

### Evidence r947

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b35 · lines 6550–6552 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> Gλa
> ````

### Evidence r948

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b36 · lines 6556–6558 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> = Rt+1 + γt+1
> ````

### Evidence r949

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b37 · lines 6562–6564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> ¯Vt(St+1) + λt+1⇡(At+1|St+1)
> ````

### Evidence r950

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b38 · lines 6568–6570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> t+1 −ˆq(St+1, At+1, wt)
> ````

### Evidence r951

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b39 · lines 6574–6576 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> ✓
> ````

### Evidence r952

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b40 · lines 6580–6582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> ⇣
> ````

### Evidence r953

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b41 · lines 6586–6588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> ⌘◆
> ````

### Evidence r954

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b42 · lines 6592–6595 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> As per the usual pattern, it can also be written approximately (ignoring changes in the
> approximate value function) as a sum of TD errors,
> ````

### Evidence r955

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b43 · lines 6599–6601 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> Gλa
> ````

### Evidence r956

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b44 · lines 6605–6607 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> δa
> ````

### Evidence r957

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b45 · lines 6611–6613 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> k
> ````

### Evidence r958

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b46 · lines 6617–6620 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> t
> ⇡ˆq(St, At, wt) +
> ````

### Evidence r959

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b47 · lines 6624–6626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> γiλi⇡(Ai|Si),
> ````

### Evidence r960

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b48 · lines 6630–6632 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> i=t+1
> ````

### Evidence r961

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b49 · lines 6636–6638 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> k=t
> ````

### Evidence r962

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b50 · lines 6642–6645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> 1
> X
> ````

### Evidence r963

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b51 · lines 6649–6652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> k
> Y
> ````

### Evidence r964

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b52 · lines 6656–6658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> using the expectation form of the action-based TD error (12.28).
> ````

### Evidence r965

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b53 · lines 6662–6665 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> Following the same steps as in the previous section, we arrive at a special eligibility
> trace update involving the target-policy probabilities of the selected actions,
> ````

### Evidence r966

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · b54 · lines 6669–6671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> ````text
> zt .= γtλt⇡(At|St)zt−1 + rˆq(St, At, wt).
> ````

### Evidence r967

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 335 · book page 313 · visual evidence · lines 6675–6675 · [[AI Engineer - Attachments/RLbook2020.pdf#page=335|PDF page 335]]

> Page inventory records 0 embedded image placements and 155 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=335|View original page]]

### Evidence r969

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b02 · lines 6686–6688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> Tree Backup(λ)
> ````

### Evidence r970

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b03 · lines 6692–6694 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> St At
> ````

### Evidence r971

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b04 · lines 6698–6700 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> St+1 Rt+1
> ````

### Evidence r972

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b05 · lines 6704–6706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> At+1
> ````

### Evidence r973

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b06 · lines 6710–6712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> 1 −λ
> ````

### Evidence r974

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b07 · lines 6716–6718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> St+2 Rt+2
> ````

### Evidence r975

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b08 · lines 6722–6724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> At+2
> ````

### Evidence r976

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b09 · lines 6728–6730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> · · ·
> ````

### Evidence r977

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b10 · lines 6734–6736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> (1 −λ)λ
> ````

### Evidence r978

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b11 · lines 6740–6742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> · · ·
> ````

### Evidence r979

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b12 · lines 6746–6748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> ST −1
> ````

### Evidence r980

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b13 · lines 6752–6754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> (1 −λ)λ2
> ````

### Evidence r981

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b14 · lines 6758–6760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> AT −1
> ````

### Evidence r982

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b15 · lines 6764–6766 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> ST RT
> ````

### Evidence r983

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b16 · lines 6770–6772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> · · ·
> ````

### Evidence r984

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b17 · lines 6776–6778 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> = 1
> ````

### Evidence r985

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b18 · lines 6782–6784 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> λT −t−1
> ````

### Evidence r986

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b19 · lines 6788–6790 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> X
> ````

### Evidence r987

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b20 · lines 6794–6796 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> Figure 12.13: The backup diagram for the λ version of the Tree Backup algorithm.
> ````

### Evidence r988

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b21 · lines 6800–6805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> This, together with the usual parameter-update rule (12.7), deﬁnes the TB(λ) algorithm.
> Like all semi-gradient algorithms, TB(λ) is not guaranteed to be stable when used with
> o↵-policy data and with a powerful function approximator. To obtain those assurances,
> TB(λ) would have to be combined with one of the methods presented in the next section.
> ````

### Evidence r989

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b22 · lines 6809–6811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> ⇤Exercise 12.14 How might Double Expected Sarsa be extended to eligibility traces? ⇤
> ````

### Evidence r990

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b23 · lines 6815–6818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> 12.11
> Stable O↵-policy Methods with Traces
> ````

### Evidence r991

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b24 · lines 6822–6829 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> Several methods using eligibility traces have been proposed that achieve guarantees
> of stability under o↵-policy training, and here we present four of the most important
> using this book’s standard notation, including general bootstrapping and discounting
> functions. All are based on either the Gradient-TD or the Emphatic-TD ideas presented
> in Sections 11.7 and 11.8. All the algorithms assume linear function approximation,
> though extensions to nonlinear function approximation can also be found in the literature.
> ````

### Evidence r992

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b25 · lines 6833–6837 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> GTD(λ) is the eligibility-trace algorithm analogous to TDC, the better of the two
> state-value Gradient-TD prediction algorithms discussed in Section 11.7. Its goal is to
> learn a parameter wt such that ˆv(s,w) .= w>
> ````

### Evidence r993

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b26 · lines 6841–6844 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> t x(s) ⇡v⇡(s), even from data that is due to
> following another policy b. Its update is
> ````

### Evidence r994

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b27 · lines 6848–6850 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> z>
> ````

### Evidence r995

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b28 · lines 6854–6856 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> xt+1,
> ````

### Evidence r996

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b29 · lines 6860–6862 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> wt+1 .= wt + ↵δs
> ````

### Evidence r997

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b30 · lines 6866–6868 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> t vt
> ````

### Evidence r998

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b31 · lines 6872–6874 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> t zt −↵γt+1(1 −λt+1)
> ````

### Evidence r999

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b32 · lines 6878–6880 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> #
> ````

### Evidence r1000

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · b33 · lines 6884–6886 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> ````text
> $
> ````

### Evidence r1001

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 336 · book page 314 · visual evidence · lines 6890–6890 · [[AI Engineer - Attachments/RLbook2020.pdf#page=336|PDF page 336]]

> Page inventory records 0 embedded image placements and 251 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=336|View original page]]

### Evidence r1003

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b02 · lines 6902–6904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> with δs
> ````

### Evidence r1004

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b03 · lines 6908–6910 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t , zt, and ⇢t deﬁned in the usual ways for state values (12.23) (12.25) (11.1), and
> ````

### Evidence r1005

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b04 · lines 6914–6916 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> v>
> ````

### Evidence r1006

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b05 · lines 6920–6923 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> xt,
> (12.30)
> ````

### Evidence r1007

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b06 · lines 6927–6929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> vt+1 .= vt + βδs
> ````

### Evidence r1008

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b07 · lines 6933–6935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t xt
> ````

### Evidence r1009

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b08 · lines 6939–6941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t zt −β
> ````

### Evidence r1010

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b09 · lines 6945–6947 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> #
> ````

### Evidence r1011

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b10 · lines 6951–6953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> $
> ````

### Evidence r1012

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b11 · lines 6957–6960 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> where, as in Section 11.7, v 2 Rd is a vector of the same dimension as w, initialized to
> v0 = 0, and β > 0 is a second step-size parameter.
> ````

### Evidence r1013

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b12 · lines 6964–6967 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> GQ(λ) is the Gradient-TD algorithm for action values with eligibility traces. Its goal
> is to learn a parameter wt such that ˆq(s, a, wt) .= w>
> ````

### Evidence r1014

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b13 · lines 6971–6975 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t x(s, a) ⇡q⇡(s, a) from o↵-policy
> data. If the target policy is "-greedy, or otherwise biased toward the greedy policy for ˆq,
> then GQ(λ) can be used as a control algorithm. Its update is
> ````

### Evidence r1015

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b14 · lines 6979–6981 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> z>
> ````

### Evidence r1016

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b15 · lines 6985–6987 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> wt+1 .= wt + ↵δa
> ````

### Evidence r1017

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b16 · lines 6991–6993 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t vt
> ````

### Evidence r1018

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b17 · lines 6997–6999 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t zt −↵γt+1(1 −λt+1)
> ````

### Evidence r1019

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b18 · lines 7003–7005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> #
> ````

### Evidence r1020

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b19 · lines 7009–7011 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> $ ¯xt+1,
> ````

### Evidence r1021

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b20 · lines 7015–7017 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> where ¯xt is the average feature vector for St under the target policy,
> ````

### Evidence r1022

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b21 · lines 7021–7023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> ¯xt .=
> ````

### Evidence r1023

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b22 · lines 7027–7029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> ⇡(a|St)x(St, a),
> ````

### Evidence r1024

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b23 · lines 7033–7035 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> a
> ````

### Evidence r1025

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b24 · lines 7039–7041 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> X
> ````

### Evidence r1026

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b25 · lines 7045–7047 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> δa
> ````

### Evidence r1027

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b26 · lines 7051–7053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t is the expectation form of the TD error, which can be written
> ````

### Evidence r1028

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b27 · lines 7057–7059 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> δa
> ````

### Evidence r1029

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b28 · lines 7063–7065 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> .= Rt+1 + γt+1w>
> ````

### Evidence r1030

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b29 · lines 7069–7071 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t
> ````

### Evidence r1031

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b30 · lines 7075–7077 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t xt,
> ````

### Evidence r1032

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b31 · lines 7081–7083 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t ¯xt+1 −w>
> ````

### Evidence r1033

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b32 · lines 7087–7090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> zt is deﬁned in the usual way for action values (12.29), and the rest is as in GTD(λ),
> including the update for vt (12.30).
> ````

### Evidence r1034

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b33 · lines 7094–7101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> HTD(λ) is a hybrid state-value algorithm combining aspects of GTD(λ) and TD(λ). Its
> most appealing feature is that it is a strict generalization of TD(λ) to o↵-policy learning,
> meaning that if the behavior policy happens to be the same as the target policy, then
> HTD(λ) becomes the same as TD(λ), which is not true for GTD(λ). This is appealing
> because TD(λ) is often faster than GTD(λ) when both algorithms converge, and TD(λ)
> requires setting only a single step size. HTD(λ) is deﬁned by
> ````

### Evidence r1035

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b34 · lines 7105–7107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> wt+1 .= wt + ↵δs
> ````

### Evidence r1036

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b35 · lines 7111–7113 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t)>vt
> ````

### Evidence r1037

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b36 · lines 7117–7119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t zt + ↵
> ````

### Evidence r1038

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b37 · lines 7123–7125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> (zt −zb
> ````

### Evidence r1039

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b38 · lines 7129–7131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> (xt −γt+1xt+1),
> ````

### Evidence r1040

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b39 · lines 7135–7137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> #
> ````

### Evidence r1041

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b40 · lines 7141–7143 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> $
> ````

### Evidence r1042

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b41 · lines 7147–7149 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> zb
> ````

### Evidence r1043

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b42 · lines 7153–7155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> >vt
> ````

### Evidence r1044

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b43 · lines 7159–7161 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> vt+1 .= vt + βδs
> ````

### Evidence r1045

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b44 · lines 7165–7167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t
> ````

### Evidence r1046

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b45 · lines 7171–7173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t zt −β
> ````

### Evidence r1047

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b46 · lines 7177–7180 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> (xt −γt+1xt+1),
> with v0 .= 0,
> ````

### Evidence r1048

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b47 · lines 7184–7186 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> ⇣
> ````

### Evidence r1049

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b48 · lines 7190–7192 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> ⌘
> ````

### Evidence r1050

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b49 · lines 7196–7198 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> zt .= ⇢t
> ````

### Evidence r1051

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b50 · lines 7202–7204 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> γtλtzt−1 + xt
> ````

### Evidence r1052

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b51 · lines 7208–7211 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> ,
> with z−1 .= 0,
> ````

### Evidence r1053

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b52 · lines 7215–7217 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> zb
> ````

### Evidence r1054

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b53 · lines 7221–7223 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> .= 0,
> ````

### Evidence r1055

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b54 · lines 7227–7229 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> .= γtλtzb
> ````

### Evidence r1056

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b55 · lines 7233–7235 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t
> ````

### Evidence r1057

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b56 · lines 7239–7241 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> #
> ````

### Evidence r1058

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b57 · lines 7245–7247 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> $
> ````

### Evidence r1059

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b58 · lines 7251–7254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t−1 + xt,
> with zb
> ````

### Evidence r1060

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b59 · lines 7258–7260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> −1
> ````

### Evidence r1061

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b60 · lines 7264–7267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> where β > 0 again is a second step-size parameter. In addition to the second set of
> weights, vt, HTD(λ) also has a second set of eligibility traces, zb
> ````

### Evidence r1062

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b61 · lines 7271–7276 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> t. These are conventional
> accumulating eligibility traces for the behavior policy and become equal to zt if all the ⇢t
> are 1, which causes the last term in the wt update to be zero and the overall update to
> reduce to TD(λ).
> ````

### Evidence r1063

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 337 · book page 315 · b62 · lines 7280–7284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=337|PDF page 337]]

> ````text
> Emphatic TD(λ) is the extension of the one-step Emphatic-TD algorithm (Sections
> 9.11 and 11.8) to eligibility traces. The resultant algorithm retains strong o↵-policy
> convergence guarantees while enabling any degree of bootstrapping, albeit at the cost of
> ````

### Evidence r1066

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b02 · lines 7299–7301 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> high variance and potentially slow convergence. Emphatic TD(λ) is deﬁned by
> ````

### Evidence r1067

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b03 · lines 7305–7307 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> wt+1 .= wt + ↵δtzt
> ````

### Evidence r1068

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b04 · lines 7311–7313 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> δt .= Rt+1 + γt+1w>
> ````

### Evidence r1069

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b05 · lines 7317–7319 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> t xt+1 −w>
> ````

### Evidence r1070

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b06 · lines 7323–7326 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> t xt
> zt .= ⇢t
> ````

### Evidence r1071

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b07 · lines 7330–7332 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> γtλtzt−1 + Mtxt
> ````

### Evidence r1072

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b08 · lines 7336–7339 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> ,
> with z−1 .= 0,
> ````

### Evidence r1073

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b09 · lines 7343–7345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> #
> ````

### Evidence r1074

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b10 · lines 7349–7351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> $
> ````

### Evidence r1075

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b11 · lines 7355–7357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> Mt .= λtIt + (1 −λt)Ft
> ````

### Evidence r1076

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b12 · lines 7361–7364 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> Ft .= ⇢t−1γtFt−1 + It,
> with F0 .= i(S0),
> ````

### Evidence r1077

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b13 · lines 7368–7374 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> where Mt ≥0 is the general form of emphasis, Ft ≥0 is termed the followon trace, and
> It ≥0 is the interest, as described in Section 11.8. Note that Mt, like δt, is not really an
> additional memory variable. It can be removed from the algorithm by substituting its
> deﬁnition into the eligibility-trace equation. Pseudocode and software for the true online
> version of Emphatic-TD(λ) are available on the web (Sutton, 2015b).
> ````

### Evidence r1078

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b14 · lines 7378–7384 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> In the on-policy case (⇢t = 1, for all t), Emphatic-TD(λ) is similar to conventional
> TD(λ), but still signiﬁcantly di↵erent. In fact, whereas Emphatic-TD(λ) is guaranteed
> to converge for all state-dependent λ functions, TD(λ) is not. TD(λ) is guaranteed
> convergent only for all constant λ. See Yu’s counterexample (Ghiassian, Raﬁee, and
> Sutton, 2016).
> ````

### Evidence r1079

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b15 · lines 7388–7391 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> 12.12
> Implementation Issues
> ````

### Evidence r1080

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b16 · lines 7395–7406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> It might at ﬁrst appear that tabular methods using eligibility traces are much more
> complex than one-step methods. A naive implementation would require every state (or
> state–action pair) to update both its value estimate and its eligibility trace on every time
> step. This would not be a problem for implementations on single-instruction, multiple-
> data, parallel computers or in plausible artiﬁcial neural network (ANN) implementations,
> but it is a problem for implementations on conventional serial computers. Fortunately,
> for typical values of λ and γ the eligibility traces of almost all states are almost always
> nearly zero; only those states that have recently been visited will have traces signiﬁcantly
> greater than zero and only these few states need to be updated to closely approximate
> these algorithms.
> ````

### Evidence r1081

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b17 · lines 7410–7421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> In practice, then, implementations on conventional computers may keep track of and
> update only the few traces that are signiﬁcantly greater than zero. Using this trick, the
> computational expense of using traces in tabular methods is typically just a few times
> that of a one-step method. The exact multiple of course depends on λ and γ and on the
> expense of the other computations. Note that the tabular case is in some sense the worst
> case for the computational complexity of eligibility traces. When function approximation
> is used, the computational advantages of not using traces generally decrease. For example,
> if ANNs and backpropagation are used, then eligibility traces generally cause only a
> doubling of the required memory and computation per step. Truncated λ-return methods
> (Section 12.3) can be computationally eﬃcient on conventional computers though they
> ````

### Evidence r1082

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 338 · book page 316 · b18 · lines 7425–7427 · [[AI Engineer - Attachments/RLbook2020.pdf#page=338|PDF page 338]]

> ````text
> always require some additional memory.
> ````

### Evidence r1086

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 339 · book page 317 · b03 · lines 7450–7465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=339|PDF page 339]]

> ````text
> Eligibility traces in conjunction with TD errors provide an eﬃcient, incremental way of
> shifting and choosing between Monte Carlo and TD methods. The n-step methods of
> Chapter 7 also enabled this, but eligibility trace methods are more general, often faster to
> learn, and o↵er di↵erent computational complexity tradeo↵s. This chapter has o↵ered an
> introduction to the elegant, emerging theoretical understanding of eligibility traces for on-
> and o↵-policy learning and for variable bootstrapping and discounting. One aspect of this
> elegant theory is true online methods, which exactly reproduce the behavior of expensive
> ideal methods while retaining the computational congeniality of conventional TD methods.
> Another aspect is the possibility of derivations that automatically convert from intuitive
> forward-view methods to more eﬃcient incremental backward-view algorithms.
> We
> illustrated this general idea in a derivation that started with a classical, expensive Monte
> Carlo algorithm and ended with a cheap incremental non-TD implementation using the
> same novel eligibility trace used in true online TD methods.
> ````

### Evidence r1087

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 339 · book page 317 · b04 · lines 7469–7477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=339|PDF page 339]]

> ````text
> As we mentioned in Chapter 5, Monte Carlo methods may have advantages in non-
> Markov tasks because they do not bootstrap. Because eligibility traces make TD methods
> more like Monte Carlo methods, they also can have advantages in these cases. If one
> wants to use TD methods because of their other advantages, but the task is at least
> partially non-Markov, then the use of an eligibility trace method is indicated. Eligibility
> traces are the ﬁrst line of defense against both long-delayed rewards and non-Markov
> tasks.
> ````

### Evidence r1088

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 339 · book page 317 · b05 · lines 7481–7493 · [[AI Engineer - Attachments/RLbook2020.pdf#page=339|PDF page 339]]

> ````text
> By adjusting λ, we can place eligibility trace methods anywhere along a continuum
> from Monte Carlo to one-step TD methods. Where shall we place them? We do not yet
> have a good theoretical answer to this question, but a clear empirical answer appears to
> be emerging. On tasks with many steps per episode, or many steps within the half-life of
> discounting, it appears signiﬁcantly better to use eligibility traces than not to (e.g., see
> Figure 12.14). On the other hand, if the traces are so long as to produce a pure Monte
> Carlo method, or nearly so, then performance degrades sharply. An intermediate mixture
> appears to be the best choice. Eligibility traces should be used to bring us toward Monte
> Carlo methods, but not all the way there. In the future it may be possible to more ﬁnely
> vary the trade-o↵between TD and Monte Carlo methods by using variable λ, but at
> present it is not clear how this can be done reliably and usefully.
> ````

### Evidence r1089

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 339 · book page 317 · b06 · lines 7497–7507 · [[AI Engineer - Attachments/RLbook2020.pdf#page=339|PDF page 339]]

> ````text
> Methods using eligibility traces require more computation than one-step methods, but
> in return they o↵er signiﬁcantly faster learning, particularly when rewards are delayed by
> many steps. Thus it often makes sense to use eligibility traces when data are scarce and
> cannot be repeatedly processed, as is often the case in online applications. On the other
> hand, in o↵-line applications in which data can be generated cheaply, perhaps from an
> inexpensive simulation, then it often does not pay to use eligibility traces. In these cases
> the objective is not to get more out of a limited amount of data, but simply to process as
> much data as possible as quickly as possible. In these cases the speedup per datum due to
> traces is typically not worth their computational cost, and one-step methods are favored.
> ````

### Evidence r1092

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b02 · lines 7522–7524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> MOUNTAIN CAR
> ````

### Evidence r1093

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b03 · lines 7528–7530 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> RANDOM WALK
> ````

### Evidence r1094

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b04 · lines 7534–7536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 700
> ````

### Evidence r1095

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b05 · lines 7540–7542 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0.5
> ````

### Evidence r1096

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b06 · lines 7546–7548 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 650
> ````

### Evidence r1097

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b07 · lines 7552–7554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0.4
> ````

### Evidence r1098

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b08 · lines 7558–7560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 600
> ````

### Evidence r1099

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b09 · lines 7564–7566 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> accumulating
> ````

### Evidence r1100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b10 · lines 7570–7572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> accumulating
> ````

### Evidence r1101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b11 · lines 7576–7578 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> traces  
> ````

### Evidence r1102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b12 · lines 7582–7584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> traces 
> ````

### Evidence r1103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b13 · lines 7588–7590 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
>  Steps per
> ````

### Evidence r1104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b14 · lines 7594–7596 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 550
> ````

### Evidence r1105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b15 · lines 7600–7602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> RMS error
> ````

### Evidence r1106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b16 · lines 7606–7608 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> episode
> ````

### Evidence r1107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b17 · lines 7612–7614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0.3
> ````

### Evidence r1108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b18 · lines 7618–7620 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 500
> ````

### Evidence r1109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b19 · lines 7624–7626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 450
> ````

### Evidence r1110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b20 · lines 7630–7632 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> replacing
> ````

### Evidence r1111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b21 · lines 7636–7638 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> replacing
> ````

### Evidence r1112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b22 · lines 7642–7644 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0.2
> ````

### Evidence r1113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b23 · lines 7648–7650 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> traces
> ````

### Evidence r1114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b24 · lines 7654–7656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> traces
> ````

### Evidence r1115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b25 · lines 7660–7662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 400
> ````

### Evidence r1116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b26 · lines 7666–7674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0
> 0.2
> 0.4
> 0.6
> 0.8
> 1
> !
> ````

### Evidence r1117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b27 · lines 7678–7686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0
> 0.2
> 0.4
> 0.6
> 0.8
> 1
> !
> ````

### Evidence r1118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b28 · lines 7690–7692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> CART AND POLE
> ````

### Evidence r1119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b29 · lines 7696–7698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> PUDDLE WORLD
> ````

### Evidence r1120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b30 · lines 7702–7704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 300
> ````

### Evidence r1121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b31 · lines 7708–7710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 240
> ````

### Evidence r1122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b32 · lines 7714–7716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 230
> ````

### Evidence r1123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b33 · lines 7720–7722 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 250
> ````

### Evidence r1124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b34 · lines 7726–7728 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 220
> ````

### Evidence r1125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b35 · lines 7732–7734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 210
> ````

### Evidence r1126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b36 · lines 7738–7740 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 200
> ````

### Evidence r1127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b37 · lines 7744–7746 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 200
> ````

### Evidence r1128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b38 · lines 7750–7752 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> Cost per
> ````

### Evidence r1129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b39 · lines 7756–7759 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> Failures per
> 100,000 steps
> ````

### Evidence r1130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b40 · lines 7763–7765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> replacing
> ````

### Evidence r1131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b41 · lines 7769–7771 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> episode
> ````

### Evidence r1132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b42 · lines 7775–7777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 190
> ````

### Evidence r1133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b43 · lines 7781–7783 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> accumulating
> ````

### Evidence r1134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b44 · lines 7787–7789 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 150
> ````

### Evidence r1135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b45 · lines 7793–7795 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> traces
> ````

### Evidence r1136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b46 · lines 7799–7801 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> traces
> ````

### Evidence r1137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b47 · lines 7805–7807 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 180
> ````

### Evidence r1138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b48 · lines 7811–7813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 170
> ````

### Evidence r1139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b49 · lines 7817–7819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 100
> ````

### Evidence r1140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b50 · lines 7823–7825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 160
> ````

### Evidence r1141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b51 · lines 7829–7831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 50
> ````

### Evidence r1142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b52 · lines 7835–7837 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 150
> ````

### Evidence r1143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b53 · lines 7841–7849 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0
> 0.2
> 0.4
> 0.6
> 0.8
> 1
> !
> ````

### Evidence r1144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b54 · lines 7853–7861 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> 0
> 0.2
> 0.4
> 0.6
> 0.8
> 1
> !
> ````

### Evidence r1145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · b55 · lines 7865–7873 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> ````text
> Figure 12.14: The e↵ect of λ on reinforcement learning performance in four di↵erent test
> problems. In all cases, performance is generally best (a lower number in the graph) at an
> intermediate value of λ. The two left panels are applications to simple continuous-state control
> tasks using the Sarsa(λ) algorithm and tile coding, with either replacing or accumulating traces
> (Sutton, 1996). The upper-right panel is for policy evaluation on a random walk task using TD(λ)
> (Singh and Sutton, 1996). The lower right panel is unpublished data for the pole-balancing task
> (Example 3.4) from an earlier study (Sutton, 1984).
> ````

### Evidence r1146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 340 · book page 318 · visual evidence · lines 7877–7877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=340|PDF page 340]]

> Page inventory records 0 embedded image placements and 99 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=340|View original page]]

### Evidence r1149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b03 · lines 7895–7904 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> Eligibility traces came into reinforcement learning via the fecund ideas of Klopf (1972).
> Our use of eligibility traces is based on Klopf’s work (Sutton, 1978a, 1978b, 1978c; Barto
> and Sutton, 1981a, 1981b; Sutton and Barto, 1981a; Barto, Sutton, and Anderson, 1983;
> Sutton, 1984). We may have been the ﬁrst to use the term “eligibility trace” (Sutton
> and Barto, 1981a). The idea that stimuli produce after e↵ects in the nervous system
> that are important for learning is very old (see Chapter 14). Some of the earliest uses of
> eligibility traces were in the actor–critic methods discussed in Chapter 13 (Barto, Sutton,
> and Anderson, 1983; Sutton, 1984).
> ````

### Evidence r1151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b05 · lines 7916–7921 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> The λ-return and its error-reduction properties were introduced by Watkins (1989)
> and further developed by Jaakkola, Jordan, and Singh (1994). The random walk
> results in this and subsequent sections are new to this text, as are the terms
> “forward view” and “backward view.” The notion of a λ-return algorithm was
> ````

### Evidence r1152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b06 · lines 7925–7929 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> introduced in the ﬁrst edition of this text. The more reﬁned treatment presented
> here was developed in conjunction with Harm van Seijen (e.g., van Seijen and
> Sutton, 2014).
> ````

### Evidence r1153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b07 · lines 7933–7939 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> 12.2
> TD(λ) with accumulating traces was introduced by Sutton (1988, 1984). Con-
> vergence in the mean was proved by Dayan (1992), and with probability 1 by
> many researchers, including Peng (1993), Dayan and Sejnowski (1994), Tsitsiklis
> (1994), and Gurvits, Lin, and Hanson (1994). The bound on the error of the
> ````

### Evidence r1154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b08 · lines 7943–7946 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> asymptotic λ-dependent solution of linear TD(λ) is due to Tsitsiklis and Van
> Roy (1997).
> ````

### Evidence r1155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b09 · lines 7950–7953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> 12.3
> Truncated TD methods were developed by Cichosz (1995) and van Seijen (2016).
> ````

### Evidence r1156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b10 · lines 7957–7962 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> 12.4
> The idea of redoing updates was extensively developed by van Seijen, originally
> under the name “best-match learning” (van Seijen, 2011; van Seijen, Whiteson,
> van Hasselt, and Weiring, 2011).
> ````

### Evidence r1157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b11 · lines 7966–7973 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> 12.5
> True online TD(λ) is primarily due to Harm van Seijen (van Seijen and Sutton,
> 2014; van Seijen et al., 2016) though some of its key ideas were discovered
> independently by Hado van Hasselt (personal communication). The name “dutch
> traces” is in recognition of the contributions of both scientists. Replacing traces
> are due to Singh and Sutton (1996).
> ````

### Evidence r1158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b12 · lines 7977–7980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> 12.6
> The material in this section is from van Hasselt and Sutton (2015).
> ````

### Evidence r1159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 341 · book page 319 · b13 · lines 7984–7988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=341|PDF page 341]]

> ````text
> 12.7
> Sarsa(λ) with accumulating traces was ﬁrst explored as a control method by
> Rummery and Niranjan (1994; Rummery, 1995). True Online Sarsa(λ) was
> ````

### Evidence r1162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b02 · lines 8003–8008 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> introduced by van Seijen and Sutton (2014). The algorithm on page 307 was
> adapted from van Seijen et al. (2016). The Mountain Car results were made for
> this text, except for Figure 12.11 which is adapted from van Seijen and Sutton
> (2014).
> ````

### Evidence r1163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b03 · lines 8012–8018 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> 12.8
> Perhaps the ﬁrst published discussion of variable λ was by Watkins (1989), who
> pointed out that the cutting o↵of the update sequence (Figure 12.12) in his
> Q(λ) when a nongreedy action was selected could be implemented by temporarily
> setting λ to 0.
> ````

### Evidence r1164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b04 · lines 8022–8026 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> Variable λ was introduced in the ﬁrst edition of this text. The roots of variable γ
> are in the work on options (Sutton, Precup, and Singh, 1999) and its precursors
> (Sutton, 1995a), becoming explicit in the GQ(λ) paper (Maei and Sutton, 2010),
> ````

### Evidence r1165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b05 · lines 8030–8032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> which also introduced some of these recursive forms for the λ-returns.
> ````

### Evidence r1166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b06 · lines 8036–8038 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> A di↵erent notion of variable λ has been developed by Yu (2012).
> ````

### Evidence r1167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b07 · lines 8042–8050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> 12.9
> O↵-policy eligibility traces were introduced by Precup et al. (2000, 2001), then
> further developed by Bertsekas and Yu (2009), Maei (2011; Maei and Sutton,
> 2010), Yu (2012), and by Sutton, Mahmood, Precup, and van Hasselt (2014).
> The last reference in particular gives a powerful forward view for o↵-policy TD
> methods with general state-dependent λ and γ. The presentation here seems to
> be new.
> ````

### Evidence r1168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b08 · lines 8054–8058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> This section ends with an elegant Expected Sarsa(λ) algorithm. Although it is
> a natural algorithm, to our knowledge it has not previously been described or
> tested in the literature.
> ````

### Evidence r1169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b09 · lines 8062–8067 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> 12.10
> Watkins’s Q(λ) is due to Watkins (1989). The tabular, episodic, o↵-line version
> has been proven convergent by Munos, Stepleton, Harutyunyan, and Bellemare
> (2016). Alternative Q(λ) algorithms were proposed by Peng and Williams (1994,
> ````

### Evidence r1170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b10 · lines 8071–8074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> 1996) and by Sutton, Mahmood, Precup, and van Hasselt (2014). Tree Backup(λ)
> is due to Precup, Sutton, and Singh (2000).
> ````

### Evidence r1171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH12 Eligibility Traces|Source note]] · PDF page 342 · book page 320 · b11 · lines 8078–8089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=342|PDF page 342]]

> ````text
> 12.11
> GTD(λ) is due to Maei (2011).
> GQ(λ) is due to Maei and Sutton (2010).
> HTD(λ) is due to White and White (2016) based on the one-step HTD algorithm
> introduced by Hackman (2012).
> The latest developments in the theory of
> Gradient-TD methods are by Yu (2017). Emphatic TD(λ) was introduced by
> Sutton, Mahmood, and White (2016), who proved its stability. Yu (2015, 2016)
> proved its convergence, and the algorithm was developed further by Hallak et
> al. (2015, 2016).
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch12",
  "raw": "Sutton and Barto — RLbook — CH12 Eligibility Traces.md",
  "title": "Sutton and Barto · Eligibility Traces (PDF 309–342)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 309,
    "last": 342
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-eligibility-traces": [
      "Sutton and Barto Chapter 12 on eligibility traces",
      "artifact",
      "Forward λ-returns and backward trace algorithms for prediction and control."
    ],
    "rl-eligibility-trace": [
      "Eligibility trace",
      "concept",
      "A decaying record of how eligible earlier visits or features are for learning updates."
    ],
    "rl-lambda-return": [
      "λ-return",
      "concept",
      "A geometrically weighted mixture of n-step returns."
    ],
    "rl-offline-lambda-return": [
      "Offline λ-return update",
      "method",
      "After the episode, uses each completed λ-return as a semi-gradient target."
    ],
    "td-lambda": [
      "TD(λ)",
      "method",
      "Temporal-difference prediction with backward allocation of each TD error through an eligibility trace."
    ],
    "rl-accumulating-trace": [
      "Accumulating trace",
      "rule",
      "Decay the previous eligibility vector then add the current value gradient or feature vector."
    ],
    "rl-truncated-lambda-return": [
      "Truncated λ-return",
      "concept",
      "A λ-return stopped at the available data horizon, with remaining weight on the longest available return."
    ],
    "rl-online-lambda-return": [
      "Online λ-return algorithm",
      "method",
      "Replays prior updates with progressively improved targets as more of the episode arrives."
    ],
    "true-online-td-lambda": [
      "True online TD(λ)",
      "method",
      "Linear-time implementation that matches the weight sequence of the online λ-return algorithm."
    ],
    "rl-dutch-trace": [
      "Dutch trace",
      "rule",
      "Eligibility trace with a correction depending on its overlap with current features."
    ],
    "rl-replacing-trace": [
      "Replacing trace",
      "rule",
      "A tabular or binary-feature trace that resets active components to one."
    ],
    "sarsa-lambda": [
      "Sarsa(λ)",
      "method",
      "Extends Sarsa control and prediction to action-value eligibility traces."
    ],
    "true-online-sarsa-lambda": [
      "True online Sarsa(λ)",
      "method",
      "Action-value version of true online TD(λ) with state–action features."
    ],
    "rl-variable-discount": [
      "State-dependent discounting",
      "concept",
      "Allows transition-specific discount factors, including zero at a terminal transition."
    ],
    "rl-variable-bootstrap-depth": [
      "Variable λ",
      "concept",
      "Changes the amount of bootstrapping over states or transitions."
    ],
    "watkins-q-lambda": [
      "Watkins’s Q(λ)",
      "method",
      "Cuts the trace when behavior takes an action outside the greedy target policy."
    ],
    "tree-backup-lambda": [
      "Tree Backup(λ)",
      "method",
      "An off-policy λ-backup that weights sampled branches by their target-policy probabilities."
    ],
    "gtd-lambda": [
      "GTD(λ)",
      "method",
      "Trace-based state-value prediction extending TD with gradient correction."
    ],
    "gq-lambda": [
      "GQ(λ)",
      "method",
      "An action-value method that applies Gradient-TD corrections with eligibility traces."
    ],
    "htd-lambda": [
      "HTD(λ)",
      "method",
      "Hybrid temporal-difference algorithm with a correction for off-policy training and TD(λ) behavior in the on-policy case."
    ],
    "emphatic-td-lambda": [
      "Emphatic TD(λ)",
      "method",
      "A trace-based extension of Emphatic TD with variable bootstrapping and follow-on emphasis."
    ],
    "rl-truncated-td-lambda": [
      "Truncated TD(λ)",
      "method",
      "Delay each update until its n-step truncation horizon and fit to the truncated λ-return."
    ],
    "rlbook-trace-random-walk-comparison": [
      "TD(λ) and offline λ-return random walk comparison",
      "experiment",
      "The 19-state random walk experiment shown in Figure 12.6."
    ],
    "rl-dutch-monte-carlo": [
      "Dutch-trace Monte Carlo update",
      "implementation",
      "Accumulates two vectors online to recover all linear Monte Carlo updates once a shared terminal return is observed."
    ],
    "rl-offpolicy-state-trace": [
      "Off-policy state-value trace",
      "rule",
      "An accumulating eligibility trace for state values with per-decision importance weighting and control variates."
    ],
    "rl-offpolicy-action-trace": [
      "Off-policy action-value trace",
      "rule",
      "A trace for action values that weights previous eligibility by the probability ratio while allowing action-value gradient updates."
    ],
    "rl-trace-decay-comparison": [
      "Trace decay across four test problems",
      "experiment",
      "Figure 12.14 compares outcomes across trace-decay settings under different tasks and metrics."
    ],
    "rl-offline-nstep-random-walk-evaluation": [
      "Offline λ-return and n-step TD comparison",
      "experiment",
      "Figure 12.3 compares error across bootstrapping settings in the 19-state random walk."
    ],
    "rl-online-offline-return-evaluation": [
      "Online and offline λ-return comparison",
      "experiment",
      "Figure 12.8 compares the update methods in the 19-state random walk."
    ],
    "rl-gridworld-credit-assignment-example": [
      "Gridworld trace credit assignment",
      "experiment",
      "A single rewarding episode used to show how far earlier actions receive credit under three methods."
    ],
    "rlbook-sarsa-trace-mountain-car-comparison": [
      "Mountain Car trace comparisons",
      "experiment",
      "Figure 12.10 and 12.11 compare multistep and trace-based Sarsa under different step sizes."
    ],
    "rl-forward-backward-views": [
      "Forward and backward views of learning updates",
      "concept",
      "An update may be expressed as a target constructed from future events, or as current errors assigned to past events through traces."
    ],
    "rl-compound-backup": [
      "Compound backup",
      "concept",
      "A convex mixture of simpler backup targets, possibly with different horizons."
    ],
    "rlbook-eligibility-trace-exercises": [
      "Eligibility trace exercises",
      "task",
      "Exercises in deriving returns, equivalences and off-policy traces."
    ],
    "rl-forward-sarsa-lambda": [
      "Forward Sarsa(λ)",
      "method",
      "A truncated action-value λ-return method studied for nonlinear function approximation."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-eligibility-traces",
      "description",
      [
        "r01",
        "r03"
      ]
    ],
    [
      "rlbook-eligibility-traces",
      "contains",
      "rl-eligibility-trace",
      "description",
      [
        "r03",
        "r04",
        "r05"
      ]
    ],
    [
      "rl-lambda-return",
      "uses",
      "rl-n-step-return",
      "definition",
      [
        "r12",
        "r13",
        "r21",
        "r24",
        "r32",
        "r51"
      ]
    ],
    [
      "rl-lambda-return",
      "uses",
      "monte-carlo-rl",
      "description",
      [
        "r51",
        "r69"
      ],
      {
        "condition": "In the episodic case with λ=1 only the full return survives."
      }
    ],
    [
      "rl-offline-lambda-return",
      "uses",
      "rl-lambda-return",
      "definition",
      [
        "r73",
        "r74",
        "r75",
        "r76",
        "r77",
        "r78",
        "r79"
      ]
    ],
    [
      "rl-offline-lambda-return",
      "runs_in",
      "rlbook-nstep-random-walk",
      "observation",
      [
        "r82",
        "r83",
        "r120"
      ],
      {
        "scope": "The reported 19-state random-walk comparison with n-step methods."
      }
    ],
    [
      "td-lambda",
      "subtype_of",
      "temporal-difference-learning",
      "definition",
      [
        "r136",
        "r137",
        "r138"
      ]
    ],
    [
      "td-lambda",
      "uses",
      "rl-accumulating-trace",
      "definition",
      [
        "r139",
        "r140",
        "r141",
        "r142",
        "r145",
        "r153"
      ]
    ],
    [
      "td-lambda",
      "uses",
      "td-error",
      "definition",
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
        "r166",
        "r167"
      ]
    ],
    [
      "rl-accumulating-trace",
      "subtype_of",
      "rl-eligibility-trace",
      "definition",
      [
        "r140",
        "r141",
        "r142"
      ]
    ],
    [
      "td-lambda",
      "implements",
      "td-zero",
      "description",
      [
        "r169",
        "r170",
        "r171"
      ],
      {
        "condition": "λ = 0"
      }
    ],
    [
      "td-lambda",
      "has_constraint",
      {
        "value": "On-policy linear convergence under appropriate step-size conditions",
        "datatype": "text"
      },
      "description",
      [
        "r205",
        "r208"
      ]
    ],
    [
      "rl-truncated-lambda-return",
      "subtype_of",
      "rl-lambda-return",
      "definition",
      [
        "r217",
        "r225",
        "r226",
        "r244"
      ]
    ],
    [
      "rl-online-lambda-return",
      "uses",
      "rl-truncated-lambda-return",
      "definition",
      [
        "r267",
        "r268",
        "r269",
        "r280",
        "r282",
        "r283"
      ],
      {
        "mechanism": "Redo updates from the episode's initial weights whenever the data horizon advances."
      }
    ],
    [
      "true-online-td-lambda",
      "implements",
      "rl-online-lambda-return",
      "description",
      [
        "r379",
        "r380",
        "r381",
        "r421"
      ],
      {
        "scope": "Exact sequence of weights for linear function approximation, with O(d) per-step computation."
      }
    ],
    [
      "true-online-td-lambda",
      "uses",
      "rl-dutch-trace",
      "definition",
      [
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
        "r433"
      ]
    ],
    [
      "rl-dutch-trace",
      "subtype_of",
      "rl-eligibility-trace",
      "definition",
      [
        "r432"
      ]
    ],
    [
      "rl-replacing-trace",
      "subtype_of",
      "rl-eligibility-trace",
      "definition",
      [
        "r435",
        "r438"
      ]
    ],
    [
      "rl-dutch-trace",
      "supports",
      "monte-carlo-rl",
      "description",
      [
        "r439",
        "r440",
        "r482",
        "r520"
      ],
      {
        "scope": "Precompute auxiliary vectors while collecting the episode, then apply the update when the return is observed."
      }
    ],
    [
      "sarsa-lambda",
      "subtype_of",
      "sarsa",
      "definition",
      [
        "r521",
        "r522",
        "r525",
        "r561",
        "r562",
        "r587"
      ]
    ],
    [
      "sarsa-lambda",
      "runs_in",
      "rlbook-mountain-car",
      "observation",
      [
        "r596",
        "r635"
      ]
    ],
    [
      "true-online-sarsa-lambda",
      "subtype_of",
      "sarsa-lambda",
      "definition",
      [
        "r597",
        "r636",
        "r661"
      ]
    ],
    [
      "true-online-sarsa-lambda",
      "runs_in",
      "rlbook-mountain-car",
      "observation",
      [
        "r636",
        "r657"
      ]
    ],
    [
      "rl-variable-discount",
      "uses",
      "rl-discount-factor",
      "definition",
      [
        "r673",
        "r675",
        "r691"
      ],
      {
        "scope": "Transition-specific factors encode termination by zero."
      }
    ],
    [
      "rl-variable-bootstrap-depth",
      "uses",
      "rl-lambda-return",
      "definition",
      [
        "r692",
        "r701"
      ],
      {
        "scope": "Changes the solution method, while discounting can change what return is being predicted."
      }
    ],
    [
      "rl-eligibility-trace",
      "uses",
      "n-step-control-variate",
      "description",
      [
        "r730",
        "r731",
        "r744",
        "r857",
        "r858",
        "r896",
        "r898",
        "r905",
        "r906",
        "r907"
      ],
      {
        "scope": "Off-policy state- and action-value trace variants with importance sampling; variance limits remain."
      }
    ],
    [
      "watkins-q-lambda",
      "subtype_of",
      "q-learning",
      "definition",
      [
        "r909",
        "r910",
        "r911",
        "r935"
      ]
    ],
    [
      "watkins-q-lambda",
      "uses",
      "rl-eligibility-trace",
      "definition",
      [
        "r935"
      ],
      {
        "termination": "Trace ends when a nongreedy action is taken or when the episode ends."
      }
    ],
    [
      "tree-backup-lambda",
      "subtype_of",
      "n-step-tree-backup",
      "description",
      [
        "r936",
        "r987",
        "r988"
      ],
      {
        "scope": "λ-return extension with branches weighted by target-policy probabilities."
      }
    ],
    [
      "gtd-lambda",
      "subtype_of",
      "tdc",
      "definition",
      [
        "r990",
        "r991",
        "r992"
      ]
    ],
    [
      "gq-lambda",
      "subtype_of",
      "gradient-td",
      "definition",
      [
        "r1014",
        "r1171"
      ]
    ],
    [
      "htd-lambda",
      "uses",
      "gtd-lambda",
      "definition",
      [
        "r1034",
        "r1062"
      ]
    ],
    [
      "emphatic-td-lambda",
      "subtype_of",
      "emphatic-td",
      "definition",
      [
        "r1067",
        "r1075",
        "r1076",
        "r1077",
        "r1078"
      ]
    ],
    [
      "rl-lambda-return",
      "has_value",
      {
        "value": "Gₜ^λ = (1−λ) Σ_{n=1}^{T−t−1} λⁿ⁻¹Gₜ:ₜ₊ₙ + λ^(T−t−1)Gₜ",
        "datatype": "math"
      },
      "definition",
      [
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
        "r69"
      ],
      {
        "equation": "12.3",
        "scope": "Finite episode ending at T"
      }
    ],
    [
      "rl-accumulating-trace",
      "has_value",
      {
        "value": "z₋₁=0; zₜ=γλzₜ₋₁+∇v̂(Sₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r139",
        "r140",
        "r141",
        "r142"
      ],
      {
        "equation": "12.5"
      }
    ],
    [
      "td-lambda",
      "has_value",
      {
        "value": "δₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ",
        "datatype": "math"
      },
      "definition",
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
        "r154"
      ],
      {
        "equations": "12.6 and 12.7"
      }
    ],
    [
      "rl-dutch-trace",
      "has_value",
      {
        "value": "zₜ=γλzₜ₋₁+(1−αγλzₜ₋₁ᵀxₜ)xₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r415",
        "r416",
        "r417",
        "r418",
        "r419",
        "r420",
        "r421"
      ],
      {
        "equation": "12.11"
      }
    ],
    [
      "true-online-td-lambda",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+αδₜzₜ+α(wₜᵀxₜ−wₜ₋₁ᵀxₜ)(zₜ−xₜ)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r421"
      ],
      {}
    ],
    [
      "emphatic-td-lambda",
      "has_value",
      {
        "value": "Mₜ=λₜIₜ+(1−λₜ)Fₜ; Fₜ=ρₜ₋₁γₜFₜ₋₁+Iₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r1067",
        "r1068",
        "r1069",
        "r1070",
        "r1071",
        "r1072",
        "r1073",
        "r1074",
        "r1075",
        "r1076",
        "r1077",
        "r1078"
      ],
      {
        "initial": "F₀=I₀"
      }
    ],
    [
      "rlbook-trace-random-walk-comparison",
      "compares",
      "td-lambda",
      "observation",
      [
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
        "r215"
      ],
      {
        "metric": "RMS error at episode end across the first ten episodes.",
        "observation": "Near-identical below the optimal step size; TD(λ) had higher error at large α."
      }
    ],
    [
      "rlbook-trace-random-walk-comparison",
      "compares",
      "rl-offline-lambda-return",
      "observation",
      [
        "r204"
      ]
    ],
    [
      "rlbook-trace-random-walk-comparison",
      "runs_in",
      "rlbook-nstep-random-walk",
      "observation",
      [
        "r204"
      ]
    ],
    [
      "rl-truncated-td-lambda",
      "uses",
      "rl-truncated-lambda-return",
      "definition",
      [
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
        "r247",
        "r248",
        "r249",
        "r250",
        "r251",
        "r252",
        "r253",
        "r254",
        "r245"
      ],
      {
        "timing": "The first n−1 steps have no update. Finish the delayed updates after termination.",
        "complexity": "Efficient per-step computation independent of n, with memory that does depend on n."
      }
    ],
    [
      "td-lambda",
      "has_value",
      {
        "value": "VE(w_∞) ≤ [(1−γλ)/(1−γ)] min_w VE(w)",
        "datatype": "math"
      },
      "definition",
      [
        "r205",
        "r206",
        "r207",
        "r208"
      ],
      {
        "equation": "12.8",
        "scope": "On-policy linear function approximation, continuing discounted case, and usual step-size conditions."
      }
    ],
    [
      "rl-truncated-lambda-return",
      "has_value",
      {
        "value": "Gₜ:ₕ^λ=(1−λ)Σ_{n=1}^{h−t−1}λⁿ⁻¹Gₜ:ₜ₊ₙ + λ^(h−t−1)Gₜ:ₕ",
        "datatype": "math"
      },
      "definition",
      [
        "r217",
        "r218",
        "r219",
        "r220",
        "r221",
        "r222",
        "r223",
        "r224",
        "r225",
        "r226"
      ],
      {
        "equation": "12.9",
        "domain": "0 ≤ t < h ≤ T"
      }
    ],
    [
      "rl-truncated-td-lambda",
      "has_value",
      {
        "value": "wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ^λ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁)",
        "datatype": "math"
      },
      "definition",
      [
        "r247",
        "r248",
        "r249",
        "r250",
        "r251",
        "r252",
        "r253",
        "r254"
      ],
      {}
    ],
    [
      "rl-truncated-lambda-return",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₖ^λ=v̂(Sₜ,wₜ₋₁)+Σ_{i=t}^{t+k−1}(γλ)^(i−t)δ′ᵢ; δ′ₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ₋₁)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r264"
      ],
      {
        "equation": "12.10"
      }
    ],
    [
      "rl-variable-discount",
      "has_value",
      {
        "value": "Gₜ=Rₜ₊₁+γₜ₊₁Gₜ₊₁=Σ_{k=t}^∞ (∏_{i=t+1}^k γᵢ)Rₖ₊₁",
        "datatype": "math"
      },
      "definition",
      [
        "r679",
        "r680",
        "r681",
        "r682",
        "r683",
        "r684",
        "r685",
        "r686",
        "r687",
        "r688",
        "r689",
        "r690",
        "r691"
      ],
      {
        "equation": "12.17"
      }
    ],
    [
      "rl-variable-bootstrap-depth",
      "has_value",
      {
        "value": "Gₜ^{λs}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)v̂(Sₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λs}]",
        "datatype": "math"
      },
      "definition",
      [
        "r692",
        "r693",
        "r694",
        "r695",
        "r696",
        "r697",
        "r698",
        "r699",
        "r700",
        "r701"
      ],
      {
        "equation": "12.18",
        "scope": "State-value bootstrap"
      }
    ],
    [
      "sarsa-lambda",
      "has_value",
      {
        "value": "Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)q̂(Sₜ₊₁,Aₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λa}]",
        "datatype": "math"
      },
      "definition",
      [
        "r702",
        "r703",
        "r704",
        "r705",
        "r706",
        "r707",
        "r708",
        "r709"
      ],
      {
        "equation": "12.19"
      }
    ],
    [
      "expected-sarsa",
      "has_value",
      {
        "value": "Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)V̄ₜ(Sₜ₊₁)+λₜ₊₁Gₜ₊₁^{λa}]; V̄ₜ(s)=Σₐπ(a∣s)q̂(s,a,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r710",
        "r711",
        "r712",
        "r713",
        "r714",
        "r715",
        "r716",
        "r717",
        "r718",
        "r719",
        "r720",
        "r721",
        "r722",
        "r723"
      ],
      {
        "equations": "12.20 and 12.21",
        "scope": "Expected Sarsa with action-value λ-return"
      }
    ],
    [
      "rl-dutch-monte-carlo",
      "uses",
      "rl-dutch-trace",
      "definition",
      [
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
        "r515",
        "r516",
        "r517",
        "r520"
      ],
      {
        "scope": "Same end-of-episode result as a sequence of linear MC updates with a single terminal reward and no discounting. O(d) time and memory per step."
      }
    ],
    [
      "sarsa-lambda",
      "uses",
      "rl-replacing-trace",
      "definition",
      [
        "r586",
        "r587",
        "r588",
        "r589",
        "r590",
        "r591",
        "r592",
        "r593",
        "r598"
      ],
      {
        "scope": "Binary features allow choice between adding one to active trace entries and replacing them by one."
      }
    ],
    [
      "true-online-sarsa-lambda",
      "uses",
      "rl-dutch-trace",
      "definition",
      [
        "r660",
        "r661",
        "r662",
        "r663",
        "r664",
        "r665",
        "r666",
        "r667",
        "r668",
        "r669",
        "r670",
        "r671",
        "r677"
      ],
      {
        "scope": "Initialize zero trace and old action value at the start of each episode, and use state–action feature vectors."
      }
    ],
    [
      "rl-offpolicy-state-trace",
      "uses",
      "n-step-control-variate",
      "definition",
      [
        "r730",
        "r731",
        "r732",
        "r733",
        "r734",
        "r735",
        "r736",
        "r737",
        "r738",
        "r739",
        "r740",
        "r741",
        "r742",
        "r743",
        "r744",
        "r745",
        "r746",
        "r747",
        "r748",
        "r749",
        "r750",
        "r751",
        "r752",
        "r753",
        "r754",
        "r755",
        "r756",
        "r757",
        "r758",
        "r762",
        "r763",
        "r764",
        "r765",
        "r766",
        "r767",
        "r768",
        "r769",
        "r770",
        "r771",
        "r772",
        "r773",
        "r774",
        "r775",
        "r776",
        "r777",
        "r778",
        "r781",
        "r782",
        "r783",
        "r784",
        "r785",
        "r786",
        "r787",
        "r788",
        "r789",
        "r790",
        "r791",
        "r792",
        "r793",
        "r794",
        "r795",
        "r796",
        "r797",
        "r798",
        "r799",
        "r800",
        "r801",
        "r802",
        "r803",
        "r804",
        "r805",
        "r806",
        "r807",
        "r808",
        "r809",
        "r810",
        "r811",
        "r812",
        "r813",
        "r814",
        "r815",
        "r816",
        "r817",
        "r818",
        "r819",
        "r820",
        "r821",
        "r822",
        "r823",
        "r824",
        "r825",
        "r826",
        "r827",
        "r828",
        "r829",
        "r830",
        "r831",
        "r832",
        "r833",
        "r834",
        "r835",
        "r836",
        "r837",
        "r838",
        "r839",
        "r840",
        "r841",
        "r842",
        "r843",
        "r844",
        "r845",
        "r846",
        "r847",
        "r848",
        "r849",
        "r850",
        "r851",
        "r852",
        "r853",
        "r854",
        "r855",
        "r856",
        "r857"
      ],
      {
        "scope": "Derive a backward trace from the sum over forward updates. Approximation becomes exact for fixed value weights."
      }
    ],
    [
      "rl-offpolicy-action-trace",
      "uses",
      "n-step-control-variate",
      "definition",
      [
        "r861",
        "r862",
        "r863",
        "r864",
        "r865",
        "r866",
        "r867",
        "r868",
        "r869",
        "r870",
        "r871",
        "r872",
        "r873",
        "r874",
        "r875",
        "r876",
        "r877",
        "r878",
        "r879",
        "r880",
        "r881",
        "r882",
        "r883",
        "r884",
        "r885",
        "r886",
        "r887",
        "r888",
        "r889",
        "r890",
        "r891",
        "r892",
        "r896",
        "r897",
        "r898"
      ],
      {
        "scope": "Off-policy Expected Sarsa(λ) with approximate action values."
      }
    ],
    [
      "watkins-q-lambda",
      "uses",
      "rl-target-policy",
      "description",
      [
        "r914",
        "r915",
        "r916",
        "r917",
        "r918",
        "r919",
        "r920",
        "r921",
        "r922",
        "r923",
        "r924",
        "r925",
        "r926",
        "r927",
        "r928",
        "r929",
        "r930",
        "r931",
        "r932",
        "r933",
        "r934",
        "r935",
        "r967"
      ],
      {
        "scope": "The greedy policy stops the backup at the first nongreedy action."
      }
    ],
    [
      "tree-backup-lambda",
      "uses",
      "rl-target-policy",
      "description",
      [
        "r936",
        "r937",
        "r938",
        "r939",
        "r940",
        "r941",
        "r942",
        "r943",
        "r944",
        "r945",
        "r946",
        "r947",
        "r948",
        "r949",
        "r950",
        "r951",
        "r952",
        "r953",
        "r954",
        "r955",
        "r956",
        "r957",
        "r958",
        "r959",
        "r960",
        "r961",
        "r962",
        "r963",
        "r964",
        "r965",
        "r966",
        "r969",
        "r970",
        "r971",
        "r972",
        "r973",
        "r974",
        "r975",
        "r976",
        "r977",
        "r978",
        "r979",
        "r980",
        "r981",
        "r982",
        "r983",
        "r984",
        "r985",
        "r986",
        "r987",
        "r988",
        "r1001"
      ],
      {
        "scope": "Multiply by target action probability rather than by a ratio. Function approximation can still produce instability."
      }
    ],
    [
      "gtd-lambda",
      "uses",
      "rl-offpolicy-state-trace",
      "definition",
      [
        "r990",
        "r991",
        "r992",
        "r993",
        "r994",
        "r995",
        "r996",
        "r997",
        "r998",
        "r999",
        "r1000",
        "r1003",
        "r1004",
        "r1005",
        "r1006",
        "r1007",
        "r1008",
        "r1009",
        "r1010",
        "r1011",
        "r1012"
      ]
    ],
    [
      "gq-lambda",
      "uses",
      "rl-offpolicy-action-trace",
      "definition",
      [
        "r1013",
        "r1014",
        "r1015",
        "r1016",
        "r1017",
        "r1018",
        "r1019",
        "r1020",
        "r1021",
        "r1022",
        "r1023",
        "r1024",
        "r1025",
        "r1026",
        "r1027",
        "r1028",
        "r1029",
        "r1030",
        "r1031",
        "r1032",
        "r1033"
      ],
      {
        "scope": "Control if the target policy is greedy-biased."
      }
    ],
    [
      "htd-lambda",
      "implements",
      "td-lambda",
      "definition",
      [
        "r1034",
        "r1035",
        "r1036",
        "r1037",
        "r1038",
        "r1039",
        "r1040",
        "r1041",
        "r1042",
        "r1043",
        "r1044",
        "r1045",
        "r1046",
        "r1047",
        "r1048",
        "r1049",
        "r1050",
        "r1051",
        "r1052",
        "r1053",
        "r1054",
        "r1055",
        "r1056",
        "r1057",
        "r1058",
        "r1059",
        "r1060",
        "r1061",
        "r1062"
      ],
      {
        "condition": "Identical behavior and target policy imply ratio one and equal traces, so the correction vanishes."
      }
    ],
    [
      "emphatic-td-lambda",
      "uses",
      "rl-follow-on-emphasis",
      "definition",
      [
        "r1063",
        "r1066",
        "r1067",
        "r1068",
        "r1069",
        "r1070",
        "r1071",
        "r1072",
        "r1073",
        "r1074",
        "r1075",
        "r1076",
        "r1077",
        "r1078"
      ],
      {
        "scope": "Can guarantee linear convergence with state-dependent λ under appropriate assumptions, at a cost of high variance."
      }
    ],
    [
      "rl-eligibility-trace",
      "has_constraint",
      {
        "datatype": "text",
        "value": "A serial implementation can usually keep only nonnegligible traces for recently visited tabular states."
      },
      "description",
      [
        "r1079",
        "r1080",
        "r1081",
        "r1082"
      ],
      {
        "scope": "Truncating small traces gives an approximation; ratios and slow trace decay affect the cost."
      }
    ],
    [
      "rl-trace-decay-comparison",
      "evaluates",
      "rl-variable-bootstrap-depth",
      "observation",
      [
        "r1092",
        "r1093",
        "r1094",
        "r1095",
        "r1096",
        "r1097",
        "r1098",
        "r1099",
        "r1100",
        "r1101",
        "r1102",
        "r1103",
        "r1104",
        "r1105",
        "r1106",
        "r1107",
        "r1108",
        "r1109",
        "r1110",
        "r1111",
        "r1112",
        "r1113",
        "r1114",
        "r1115",
        "r1116",
        "r1117",
        "r1118",
        "r1119",
        "r1120",
        "r1121",
        "r1122",
        "r1123",
        "r1124",
        "r1125",
        "r1126",
        "r1127",
        "r1128",
        "r1129",
        "r1130",
        "r1131",
        "r1132",
        "r1133",
        "r1134",
        "r1135",
        "r1136",
        "r1137",
        "r1138",
        "r1139",
        "r1140",
        "r1141",
        "r1142",
        "r1143",
        "r1144",
        "r1145",
        "r1146"
      ],
      {
        "measures": "Steps per episode in Mountain Car, cost per episode in Puddle World, RMS value error in random walk, failures per 100,000 steps in cart and pole.",
        "result": "Intermediate λ generally gave the best performance in the four reported comparisons."
      }
    ],
    [
      "rl-replacing-trace",
      "has_value",
      {
        "value": "zᵢ,ₜ=1 if xᵢ,ₜ=1, otherwise γλzᵢ,ₜ₋₁",
        "datatype": "math"
      },
      "definition",
      [
        "r435",
        "r436",
        "r437",
        "r438"
      ],
      {
        "equation": "12.12",
        "condition": "Binary features or tabular state representation."
      }
    ],
    [
      "rl-dutch-monte-carlo",
      "has_value",
      {
        "value": "Fₜ=I−αxₜxₜᵀ; zₜ=Fₜzₜ₋₁+xₜ; aₜ=Fₜaₜ₋₁; w_T=a_{T−1}+αGz_{T−1}",
        "datatype": "math"
      },
      "definition",
      [
        "r441",
        "r442",
        "r443",
        "r444",
        "r445",
        "r446",
        "r447",
        "r448",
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
        "r515",
        "r516",
        "r517",
        "r520"
      ],
      {
        "equations": "12.13–12.14",
        "initialization": "z₀=x₀, a₀=w₀ as stated in the following derivation."
      }
    ],
    [
      "sarsa-lambda",
      "has_value",
      {
        "value": "δₜ=Rₜ₊₁+γq̂(Sₜ₊₁,Aₜ₊₁,wₜ)−q̂(Sₜ,Aₜ,wₜ); zₜ=γλzₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ); wₜ₊₁=wₜ+αδₜzₜ",
        "datatype": "math"
      },
      "definition",
      [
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
        "r537",
        "r538",
        "r539",
        "r540",
        "r541"
      ],
      {
        "equations": "12.15 and 12.16 plus the backward trace"
      }
    ],
    [
      "rl-offpolicy-state-trace",
      "has_value",
      {
        "value": "Gₜ^{λs}=ρₜ(Rₜ₊₁+γₜ₊₁[(1−λₜ₊₁)v̂(Sₜ₊₁,wₜ)+λₜ₊₁Gₜ₊₁^{λs}])+(1−ρₜ)v̂(Sₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r730",
        "r731",
        "r732",
        "r733",
        "r734",
        "r735",
        "r736",
        "r737",
        "r738",
        "r739",
        "r740",
        "r741",
        "r742",
        "r743",
        "r744"
      ],
      {
        "equation": "12.22"
      }
    ],
    [
      "rl-offpolicy-state-trace",
      "has_value",
      {
        "value": "δₜˢ=Rₜ₊₁+γₜ₊₁v̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); zₜ=ρₜ[γₜλₜzₜ₋₁+∇v̂(Sₜ,wₜ)]",
        "datatype": "math"
      },
      "definition",
      [
        "r744",
        "r745",
        "r746",
        "r747",
        "r748",
        "r749",
        "r750",
        "r751",
        "r752",
        "r753",
        "r754",
        "r755",
        "r756",
        "r757",
        "r758",
        "r822",
        "r823",
        "r824",
        "r825",
        "r826",
        "r827",
        "r828",
        "r829",
        "r830",
        "r831",
        "r832",
        "r833",
        "r834",
        "r835",
        "r836",
        "r837",
        "r838",
        "r839",
        "r840",
        "r841",
        "r842",
        "r843",
        "r844",
        "r845",
        "r846",
        "r847",
        "r848",
        "r849",
        "r850",
        "r851",
        "r852",
        "r853",
        "r854",
        "r855",
        "r856",
        "r857"
      ],
      {
        "equations": "12.23 and 12.25"
      }
    ],
    [
      "rl-offpolicy-action-trace",
      "has_value",
      {
        "value": "Gₜ^{λa}=Rₜ₊₁+γₜ₊₁[V̄ₜ(Sₜ₊₁)+λₜ₊₁ρₜ₊₁(Gₜ₊₁^{λa}−q̂(Sₜ₊₁,Aₜ₊₁,wₜ))]",
        "datatype": "math"
      },
      "definition",
      [
        "r861",
        "r862",
        "r863",
        "r864",
        "r865",
        "r866",
        "r867",
        "r868",
        "r869",
        "r870",
        "r871",
        "r872",
        "r873",
        "r874",
        "r875",
        "r876",
        "r877",
        "r878",
        "r879"
      ],
      {
        "equation": "12.26"
      }
    ],
    [
      "rl-offpolicy-action-trace",
      "has_value",
      {
        "value": "δₜᵃ=Rₜ₊₁+γₜ₊₁V̄ₜ(Sₜ₊₁)−q̂(Sₜ,Aₜ,wₜ); zₜ=γₜλₜρₜzₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r880",
        "r881",
        "r882",
        "r883",
        "r884",
        "r885",
        "r886",
        "r887",
        "r888",
        "r889",
        "r890",
        "r891",
        "r892",
        "r896",
        "r897",
        "r898"
      ],
      {
        "equations": "12.28 and 12.29"
      }
    ],
    [
      "tree-backup-lambda",
      "has_value",
      {
        "value": "zₜ=γₜλₜπ(Aₜ∣Sₜ)zₜ₋₁+∇q̂(Sₜ,Aₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r936",
        "r937",
        "r938",
        "r939",
        "r940",
        "r941",
        "r942",
        "r943",
        "r944",
        "r945",
        "r946",
        "r947",
        "r948",
        "r949",
        "r950",
        "r951",
        "r952",
        "r953",
        "r954",
        "r955",
        "r956",
        "r957",
        "r958",
        "r959",
        "r960",
        "r961",
        "r962",
        "r963",
        "r964",
        "r965",
        "r966",
        "r988"
      ],
      {
        "condition": "Use the expectation-based TD error and the usual weight update."
      }
    ],
    [
      "gtd-lambda",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+αδₜˢzₜ−αγₜ₊₁(1−λₜ₊₁)(zₜᵀvₜ)xₜ₊₁; vₜ₊₁=vₜ+βδₜˢzₜ−β(vₜᵀxₜ)xₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r990",
        "r991",
        "r992",
        "r993",
        "r994",
        "r995",
        "r996",
        "r997",
        "r998",
        "r999",
        "r1000",
        "r1003",
        "r1004",
        "r1005",
        "r1006",
        "r1007",
        "r1008",
        "r1009",
        "r1010",
        "r1011",
        "r1012"
      ],
      {
        "equation": "Primary update and auxiliary 12.30"
      }
    ],
    [
      "gq-lambda",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+αδₜᵃzₜ−αγₜ₊₁(1−λₜ₊₁)(zₜᵀvₜ)x̄ₜ₊₁; x̄ₜ=Σₐπ(a∣Sₜ)x(Sₜ,a)",
        "datatype": "math"
      },
      "definition",
      [
        "r1013",
        "r1014",
        "r1015",
        "r1016",
        "r1017",
        "r1018",
        "r1019",
        "r1020",
        "r1021",
        "r1022",
        "r1023",
        "r1024",
        "r1025",
        "r1026",
        "r1027",
        "r1028",
        "r1029",
        "r1030",
        "r1031",
        "r1032",
        "r1033"
      ],
      {
        "secondary": "Use the same form as equation 12.30 with the action-value TD error."
      }
    ],
    [
      "emphatic-td-lambda",
      "has_value",
      {
        "value": "zₜ=ρₜ(γₜλₜzₜ₋₁+Mₜxₜ); wₜ₊₁=wₜ+αδₜzₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r1066",
        "r1067",
        "r1068",
        "r1069",
        "r1070",
        "r1071",
        "r1072",
        "r1073",
        "r1074",
        "r1075",
        "r1076",
        "r1077",
        "r1078"
      ],
      {}
    ],
    [
      "rl-offline-nstep-random-walk-evaluation",
      "runs_in",
      "rlbook-nstep-random-walk",
      "observation",
      [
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
        "r122"
      ],
      {
        "metric": "RMS error over the first ten episodes and all 19 states.",
        "result": "Intermediate bootstrapping best for both. The λ-return is slightly better at favorable settings and high α."
      }
    ],
    [
      "rl-offline-nstep-random-walk-evaluation",
      "compares",
      "n-step-td",
      "observation",
      [
        "r82",
        "r83",
        "r120"
      ]
    ],
    [
      "rl-offline-nstep-random-walk-evaluation",
      "compares",
      "rl-offline-lambda-return",
      "observation",
      [
        "r82",
        "r83",
        "r120"
      ]
    ],
    [
      "rl-offline-lambda-return",
      "uses",
      "rl-lambda-return",
      "description",
      [
        "r121",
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
        "r143"
      ],
      {
        "view": "At each state, look forward to the rewards and successor states needed for the update."
      }
    ],
    [
      "rl-online-offline-return-evaluation",
      "compares",
      "rl-online-lambda-return",
      "observation",
      [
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
        "r401"
      ],
      {
        "result": "The online version is slightly better on the end-of-episode metric; the plotted λ=0 line is equal for both."
      }
    ],
    [
      "rl-online-offline-return-evaluation",
      "compares",
      "rl-offline-lambda-return",
      "observation",
      [
        "r378"
      ]
    ],
    [
      "rl-online-offline-return-evaluation",
      "runs_in",
      "rlbook-nstep-random-walk",
      "observation",
      [
        "r378"
      ]
    ],
    [
      "true-online-td-lambda",
      "depends_on",
      "rl-online-lambda-return",
      "description",
      [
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
        "r403",
        "r404",
        "r405",
        "r406",
        "r407"
      ],
      {
        "derivation": "The forward method forms one row of hypothetical weights for each horizon. The backward algorithm reproduces the diagonal weights without replaying each row."
      }
    ],
    [
      "sarsa-lambda",
      "uses",
      "rl-lambda-return",
      "illustration",
      [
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
        "r584"
      ],
      {
        "scope": "Use n-step action-value returns at each leaf and reserve the last λ-tail weight for full return."
      }
    ],
    [
      "rl-gridworld-credit-assignment-example",
      "compares",
      "sarsa-lambda",
      "illustration",
      [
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
        "r584"
      ],
      {
        "condition": "Initial action values zero, all rewards zero except at the goal.",
        "result": "One-step Sarsa increases the last action. Ten-step Sarsa credits ten actions equally when γ=1. Traces spread fading credit over the entire past."
      }
    ],
    [
      "rl-gridworld-credit-assignment-example",
      "compares",
      "n-step-sarsa",
      "illustration",
      [
        "r563",
        "r583"
      ]
    ],
    [
      "rlbook-sarsa-trace-mountain-car-comparison",
      "runs_in",
      "rlbook-mountain-car",
      "observation",
      [
        "r600",
        "r601",
        "r602",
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
        "r613",
        "r614",
        "r615",
        "r616",
        "r617",
        "r618",
        "r619",
        "r620",
        "r621",
        "r622",
        "r623",
        "r624",
        "r625",
        "r626",
        "r627",
        "r628",
        "r629",
        "r630",
        "r631",
        "r632",
        "r633",
        "r634",
        "r635",
        "r636",
        "r637",
        "r638",
        "r639",
        "r640",
        "r641",
        "r642",
        "r643",
        "r644",
        "r645",
        "r646",
        "r647",
        "r648",
        "r649",
        "r650",
        "r651",
        "r652",
        "r653",
        "r654",
        "r655",
        "r656",
        "r657",
        "r658"
      ]
    ],
    [
      "rlbook-sarsa-trace-mountain-car-comparison",
      "compares",
      "sarsa-lambda",
      "observation",
      [
        "r600",
        "r601",
        "r602",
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
        "r613",
        "r614",
        "r615",
        "r616",
        "r617",
        "r618",
        "r619",
        "r620",
        "r621",
        "r622",
        "r623",
        "r624",
        "r625",
        "r626",
        "r627",
        "r628",
        "r629",
        "r630",
        "r631",
        "r632",
        "r633",
        "r634",
        "r635"
      ],
      {
        "metric": "Steps per episode over first 50 episodes and 100 runs.",
        "condition": "Replacing traces and eight tilings."
      }
    ],
    [
      "rlbook-sarsa-trace-mountain-car-comparison",
      "compares",
      "n-step-sarsa",
      "observation",
      [
        "r635"
      ]
    ],
    [
      "rlbook-sarsa-trace-mountain-car-comparison",
      "compares",
      "true-online-sarsa-lambda",
      "observation",
      [
        "r636",
        "r637",
        "r638",
        "r639",
        "r640",
        "r641",
        "r642",
        "r643",
        "r644",
        "r645",
        "r646",
        "r647",
        "r648",
        "r649",
        "r650",
        "r651",
        "r652",
        "r653",
        "r654",
        "r655",
        "r656",
        "r657"
      ],
      {
        "metric": "Reward per episode over first 20 episodes and 100 runs.",
        "result": "True online outperformed regular accumulating and replacing-trace variants at favorable step sizes."
      }
    ],
    [
      "rl-eligibility-trace",
      "supports",
      "rl-forward-backward-views",
      "description",
      [
        "r06",
        "r07",
        "r08",
        "r10",
        "r11"
      ],
      {
        "mechanism": "A fading short-term vector matches the weight dimensions and applies credit when an error arrives. One trace vector avoids storing the last n feature vectors and delayed updates."
      }
    ],
    [
      "rl-compound-backup",
      "uses",
      "rl-n-step-return",
      "definition",
      [
        "r14",
        "r15",
        "r16",
        "r17",
        "r18",
        "r19",
        "r21",
        "r23",
        "r30",
        "r52"
      ],
      {
        "example": "Equal mixture of two-step and four-step returns, first available at t+4. Positive weights sum to one; error-reduction results carry across convex mixtures."
      }
    ],
    [
      "rl-lambda-return",
      "implements",
      "rl-compound-backup",
      "description",
      [
        "r22",
        "r24",
        "r32",
        "r51",
        "r52",
        "r80"
      ],
      {
        "weights": "Weight the first backup by 1−λ, each subsequent term by an extra factor of λ, and put remaining terminal mass on the full return."
      }
    ],
    [
      "td-lambda",
      "uses",
      "rl-forward-backward-views",
      "description",
      [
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
      ],
      {
        "backward_view": "A current error acts through the fading eligibility of the preceding states or features."
      }
    ],
    [
      "td-lambda",
      "implements",
      "monte-carlo-rl",
      "description",
      [
        "r172",
        "r173",
        "r174",
        "r1086",
        "r1087",
        "r1088",
        "r1089"
      ],
      {
        "scope": "At λ=1 traces preserve the discount. The online algorithm can learn before episode end and apply to discounted continuing tasks. Intermediate λ can balance speed, compute cost and imperfect state representations."
      }
    ],
    [
      "rl-truncated-td-lambda",
      "compares",
      "rl-online-lambda-return",
      "description",
      [
        "r214",
        "r276",
        "r277",
        "r281",
        "r342",
        "r343",
        "r344"
      ],
      {
        "scope": "The ideal forward algorithm uses each latest truncated horizon and recomputes the past update sequence; fixed-n truncated TD instead uses one delayed update."
      }
    ],
    [
      "rl-forward-sarsa-lambda",
      "subtype_of",
      "sarsa-lambda",
      "reported",
      [
        "r672"
      ]
    ],
    [
      "rl-variable-discount",
      "has_value",
      {
        "value": "γₜ = γ(Sₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r674",
        "r675",
        "r676"
      ],
      {
        "scope": "Termination function changes the definition of return. The bootstrapping degree λ separately controls the algorithm."
      }
    ],
    [
      "rl-offpolicy-action-trace",
      "compares",
      "monte-carlo-rl",
      "description",
      [
        "r902",
        "r905"
      ],
      {
        "scope": "At λ=1 and even with episode-end updates, the correspondence for the discussed off-policy methods is in expected updates, rather than sample-by-sample."
      }
    ],
    [
      "rl-eligibility-trace",
      "has_value",
      {
        "value": "Klopf 1972; Sutton and Barto 1981",
        "datatype": "text"
      },
      "reported",
      [
        "r1149"
      ],
      {
        "history": "Klopf’s ideas influenced this development. The authors tentatively date their first use of the term to 1981."
      }
    ],
    [
      "rl-lambda-return",
      "has_value",
      {
        "value": "Watkins 1989; Jaakkola, Jordan and Singh 1994",
        "datatype": "text"
      },
      "reported",
      [
        "r1151",
        "r1152"
      ],
      {
        "history": "Early λ-return and error reduction, plus the later treatment with van Seijen."
      }
    ],
    [
      "td-lambda",
      "has_value",
      {
        "value": "Sutton 1984 and 1988; Tsitsiklis and Van Roy 1997",
        "datatype": "text"
      },
      "reported",
      [
        "r1153",
        "r1154"
      ],
      {
        "scope": "Accumulating trace method and linear asymptotic error bound, respectively. The history also names several early convergence analyses."
      }
    ],
    [
      "rl-truncated-td-lambda",
      "has_value",
      {
        "value": "Cichosz 1995; van Seijen 2016",
        "datatype": "text"
      },
      "reported",
      [
        "r1155"
      ]
    ],
    [
      "rl-online-lambda-return",
      "has_value",
      {
        "value": "Best-match learning",
        "datatype": "text"
      },
      "reported",
      [
        "r1156"
      ],
      {
        "history": "van Seijen's original name for the update-redoing approach."
      }
    ],
    [
      "rl-dutch-trace",
      "has_value",
      {
        "value": "van Seijen and Sutton 2014; van Hasselt, independently",
        "datatype": "text"
      },
      "reported",
      [
        "r1157"
      ],
      {
        "scope": "Dutch traces are named for the two researchers' contributions. Replacing traces are attributed to Singh and Sutton 1996."
      }
    ],
    [
      "rl-dutch-monte-carlo",
      "has_value",
      {
        "value": "van Hasselt and Sutton 2015",
        "datatype": "text"
      },
      "reported",
      [
        "r1158"
      ]
    ],
    [
      "sarsa-lambda",
      "has_value",
      {
        "value": "Rummery and Niranjan 1994; van Seijen and Sutton 2014",
        "datatype": "text"
      },
      "reported",
      [
        "r1159",
        "r1162"
      ],
      {
        "scope": "Accumulating-control and true-online variants respectively. Figure 12.11 adapts the 2014 evaluation."
      }
    ],
    [
      "rl-variable-bootstrap-depth",
      "has_value",
      {
        "value": "Watkins 1989; Sutton, Precup and Singh 1999; Maei and Sutton 2010; Yu 2012",
        "datatype": "text"
      },
      "reported",
      [
        "r1163",
        "r1164",
        "r1165",
        "r1166"
      ],
      {
        "scope": "Watkins noted a temporary zero λ implements cutting; option and GQ work developed variable γ; Yu developed a different variable λ."
      }
    ],
    [
      "rl-offpolicy-state-trace",
      "has_value",
      {
        "value": "Precup et al. 2000 and 2001",
        "datatype": "text"
      },
      "reported",
      [
        "r1167",
        "r1168"
      ],
      {
        "scope": "Historical account credits later general state-dependent formulations and calls the textbook's Expected Sarsa(λ) formulation apparently novel."
      }
    ],
    [
      "watkins-q-lambda",
      "has_value",
      {
        "value": "Watkins 1989; Munos et al. 2016",
        "datatype": "text"
      },
      "reported",
      [
        "r1169",
        "r1170"
      ],
      {
        "scope": "Origin and convergence proof for the tabular, episodic, offline version; Tree Backup attributed to Precup, Sutton and Singh 2000."
      }
    ],
    [
      "rl-n-step-return",
      "has_value",
      {
        "value": "Gₜ:ₜ₊ₙ=Σ_{j=1}ⁿγʲ⁻¹Rₜ₊ⱼ+γⁿv̂(Sₜ₊ₙ,wₜ₊ₙ₋₁)",
        "datatype": "math"
      },
      "definition",
      [
        "r13",
        "r14",
        "r15"
      ],
      {
        "equation": "12.1",
        "condition": "0 ≤ t ≤ T−n."
      }
    ],
    [
      "rl-lambda-return",
      "has_value",
      {
        "value": "Gₜ^λ=(1−λ)Σ_{n=1}^∞ λⁿ⁻¹Gₜ:ₜ₊ₙ",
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
        "r32"
      ],
      {
        "equation": "12.2",
        "condition": "0 ≤ λ < 1. The terminal tail combines as in 12.3."
      }
    ],
    [
      "rl-lambda-return",
      "has_part",
      "rl-compound-backup",
      "illustration",
      [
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
        "r80"
      ]
    ],
    [
      "rl-online-lambda-return",
      "has_value",
      {
        "value": "w_{t+1}^h=w_t^h+α[Gₜ:ₕ^λ−v̂(Sₜ,w_t^h)]∇v̂(Sₜ,w_t^h); wₜ=w_t^t",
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
        "r344"
      ],
      {
        "scope": "Replay from the inherited w₀^h on each horizon h, 0≤t<h≤T, and pass w_T^T to the next episode."
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Derive the one-step recursive expression for the λ-return.",
        "datatype": "text"
      },
      "description",
      [
        "r70",
        "r71"
      ],
      {
        "exercise": "12.1"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Relate the exponential weighting rate λ to its half-life.",
        "datatype": "text"
      },
      "description",
      [
        "r72"
      ],
      {
        "exercise": "12.2"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Express the fixed-weight offline λ-return error as a discounted sum of TD errors.",
        "datatype": "text"
      },
      "description",
      [
        "r209",
        "r210"
      ],
      {
        "exercise": "12.3"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Show equality of the summed offline and backward update increments with fixed weights.",
        "datatype": "text"
      },
      "description",
      [
        "r211",
        "r212"
      ],
      {
        "exercise": "12.4"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Prove the truncated-return identity as a sum of temporal differences.",
        "datatype": "text"
      },
      "description",
      [
        "r265",
        "r266"
      ],
      {
        "exercise": "12.5"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Substitute Dutch traces in binary-feature linear Sarsa(λ) without making it true-online.",
        "datatype": "text"
      },
      "description",
      [
        "r594",
        "r595"
      ],
      {
        "exercise": "12.6"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Generalize the three state- and action-based recursions to truncated horizons.",
        "datatype": "text"
      },
      "description",
      [
        "r726",
        "r727",
        "r728",
        "r729"
      ],
      {
        "exercise": "12.7"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Show the off-policy state-value error series is exact for fixed estimates.",
        "datatype": "text"
      },
      "description",
      [
        "r759"
      ],
      {
        "exercise": "12.8"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Infer a truncated version of the off-policy state-value λ-return.",
        "datatype": "text"
      },
      "description",
      [
        "r760",
        "r761"
      ],
      {
        "exercise": "12.9"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Show the off-policy action-value error series is exact for fixed estimates.",
        "datatype": "text"
      },
      "description",
      [
        "r893",
        "r894"
      ],
      {
        "exercise": "12.10"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Infer a truncated version of the off-policy action-value λ-return.",
        "datatype": "text"
      },
      "description",
      [
        "r895",
        "r896"
      ],
      {
        "exercise": "12.11"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Derive the off-policy action-value trace from the series definition.",
        "datatype": "text"
      },
      "description",
      [
        "r899",
        "r900",
        "r901",
        "r902"
      ],
      {
        "exercise": "12.12"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Derive Dutch and replacing off-policy state-value and action-value traces.",
        "datatype": "text"
      },
      "description",
      [
        "r908"
      ],
      {
        "exercise": "12.13"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "has_value",
      {
        "value": "Consider adding eligibility traces to Double Expected Sarsa.",
        "datatype": "text"
      },
      "description",
      [
        "r989"
      ],
      {
        "exercise": "12.14"
      }
    ],
    [
      "rlbook-eligibility-trace-exercises",
      "addresses",
      "rl-eligibility-trace",
      "description",
      [
        "r70",
        "r594",
        "r726",
        "r893",
        "r908",
        "r989"
      ]
    ]
  ],
  "dispositions": {
    "r02": [
      "navigation",
      "Chapter or section heading used for navigation."
    ],
    "r09": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r20": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r53": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r81": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r123": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r144": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r168": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r175": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r176": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r213": [
      "navigation",
      "Chapter or section heading used for navigation."
    ],
    "r216": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r246": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r278": [
      "metadata",
      "The rendered page has equation glyphs and a running rule. The equations are addressed by their text-block evidence."
    ],
    "r279": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r345": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r346": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r402": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r434": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r449": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r450": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r518": [
      "metadata",
      "Rendered page contains typography rules or equation strokes. Learning content is covered with the formula and text evidence."
    ],
    "r519": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r542": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r543": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r585": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r599": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r659": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r678": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r724": [
      "metadata",
      "The rendered page has equation glyphs and a running rule. The equations are addressed by their text-block evidence."
    ],
    "r725": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r779": [
      "metadata",
      "Rendered page contains typography rules or equation strokes. Learning content is covered with the formula and text evidence."
    ],
    "r780": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r859": [
      "metadata",
      "Rendered page contains typography rules or equation strokes. Learning content is covered with the formula and text evidence."
    ],
    "r860": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r903": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r904": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r912": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r913": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r968": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r1002": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r1064": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r1065": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r1083": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r1084": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r1085": [
      "navigation",
      "Chapter or section heading used for navigation."
    ],
    "r1090": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r1091": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r1147": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r1148": [
      "navigation",
      "Chapter or section heading used for navigation."
    ],
    "r1150": [
      "metadata",
      "Historical terminology crosswalk. The first edition called compound updates complex backups."
    ],
    "r1160": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r1161": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r1172": [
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
  "raw_sha256": "0b391ff9491b4d56e6fd6cf5cd5ec645b8bf0e28257869ee4beec8c5159a47df",
  "summary_sha256": "48bc488890ec35095b22fd7851e5680b257f57c6f2a54e576a98fc663c144967"
}
-->
