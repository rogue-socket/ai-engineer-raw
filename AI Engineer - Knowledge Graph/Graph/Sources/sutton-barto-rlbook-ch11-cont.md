---
type: kg-source
kg_id: sutton-barto-rlbook-ch11-cont
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: f5d826a1bb327183e4782adda06137c0bbf959c75321b31bc03c96df7549764d
summary_sha256: 392d4803e1bd9a05faa6ec591695789b4374fd817c36b26fbbe0bec49a0a0c3f
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-function-approximation", "topic/value-estimation"]
source_url: null
published: "2018"
---
# Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF pages 301–308]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] · description · [[#Evidence r02|r02]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] ^a-c708ebd29e81
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] · definition · [[#Evidence r15|r15]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] ^a-18389ede5fb7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] · definition · [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r21|r21]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] ^a-407ac96a66e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **has constraint** O(d) work per step and O(d) storage · description · condition = Evaluate the inner product first. d is the number of value weights. · [[#Evidence r14|r14]] [[#Evidence r31|r31]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] ^a-aea846dfdb69
- [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] · definition · [[#Evidence r67|r67]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] ^a-1ac227b02127
- [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] · definition · [[#Evidence r15|r15]] [[#Evidence r125|r125]] [[#Evidence r127|r127]] [[#Evidence r169|r169]] ^a-b65bb82b71bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-two-time-scale-cascade|Two-time-scale Gradient-TD cascade]] · description · [[#Evidence r169|r169]] [[#Evidence r170|r170]] ^a-8aa4a28c9517
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-two-time-scale-cascade|Two-time-scale Gradient-TD cascade]] · description · [[#Evidence r169|r169]] [[#Evidence r170|r170]] ^a-03051f3b5753
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-two-time-scale-cascade|Two-time-scale Gradient-TD cascade]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] · description · condition = In a two-time-scale proof, the secondary weights learn faster, so the primary update treats them as approximately converged. · [[#Evidence r169|r169]] [[#Evidence r170|r170]] ^a-23216460a9d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tdc-baird-evaluation|TDC on Baird's counterexample]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] · observation · step sizes = α = 0.005, β = 0.05 · observation = PBE falls to zero well before value error; the sampled plot and expected updates use different horizontal units. · [[#Evidence r143|r143]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] ^a-c424cae0f013
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tdc-baird-evaluation|TDC on Baird's counterexample]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] · observation · [[#Evidence r164|r164]] ^a-ee90043063c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-distribution-mismatch|Off-policy update distribution mismatch]] · description · [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] ^a-7633953a1c9f
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-follow-on-emphasis|Follow-on emphasis]] · definition · [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] ^a-5d78a0655ed9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-follow-on-emphasis|Follow-on emphasis]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-interest-and-emphasis|Interest and emphasis in prediction]] · definition · condition = Initialize M₋₁=0 and allow arbitrary interest Iₜ. · [[#Evidence r185|r185]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] ^a-cbfdccef4f71
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-emphatic-baird-evaluation|Emphatic TD on Baird's counterexample]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] · observation · condition = Expected updates, constant interest of one, α = 0.03 · outcome = Expected value error converges to zero. Sampled runs were omitted because of very high variance in this counterexample. · [[#Evidence r190|r190]] [[#Evidence r205|r205]] ^a-df29210ead84
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-emphatic-baird-evaluation|Emphatic TD on Baird's counterexample]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/baird-counterexample|Baird's counterexample]] · observation · [[#Evidence r190|r190]] [[#Evidence r205|r205]] ^a-865dd28881d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-importance-weight-variance|Importance weight variance]] · description · scope = Products of ratios can have high variance even with unit expectation. Averaging, control variates and normalization are approaches discussed. · [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r210|r210]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] ^a-f31032bcd2d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-pbe-gradient|Projected Bellman error gradient]] **has value** ∇PBE(w) = 2 E[ρₜ(γxₜ₊₁−xₜ)xₜᵀ] E[xₜxₜᵀ]⁻¹ E[ρₜδₜxₜ] · definition · equation = 11.27 · condition = Sampled left and right factors share xₜ₊₁ and cannot naively be multiplied into an unbiased estimate. · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-04d2b7a1eb5d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] **has value** v ≈ E[xₜxₜᵀ]⁻¹ E[ρₜδₜxₜ] · definition · equation = 11.28 · [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-eeba6de42707
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-gradient-td-auxiliary-weights|Gradient-TD correction weights]] **has value** vₜ₊₁ = vₜ + βρₜ(δₜ−vₜᵀxₜ)xₜ · definition · constraint = β > 0 · [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] ^a-32dc5f8fe11e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **has value** wₜ₊₁ = wₜ + αρₜ(xₜ−γxₜ₊₁)(xₜᵀvₜ) · definition · derivation = Equation 11.29 followed by sampling · [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence r50|r50]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r56|r56]] [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r60|r60]] [[#Evidence r61|r61]] [[#Evidence r62|r62]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] ^a-3446f13b33c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/tdc|TD with gradient correction]] **has value** wₜ₊₁ = wₜ + αρₜ[δₜxₜ−γxₜ₊₁(xₜᵀvₜ)] · definition · complexity = O(d) with the inner product evaluated first · [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] [[#Evidence r88|r88]] [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r111|r111]] [[#Evidence r112|r112]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r129|r129]] [[#Evidence r130|r130]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] ^a-8ccac24f511c
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] **has value** δₜ = Rₜ₊₁ + γv̂(Sₜ₊₁,wₜ) − v̂(Sₜ,wₜ); wₜ₊₁ = wₜ + αMₜρₜδₜ∇v̂(Sₜ,wₜ) · definition · scope = One-step episodic state prediction · [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] ^a-28741cd20614
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-follow-on-emphasis|Follow-on emphasis]] **has value** Mₜ = γρₜ₋₁Mₜ₋₁ + Iₜ · definition · scope = One-step Emphatic TD · [[#Evidence r188|r188]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] ^a-e14dea4368d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-hybrid-gradient-td|Hybrid TD correction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] · description · scope = Gradient-TD-like when target and behavior differ; semi-gradient-like on agreement. · [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] ^a-8c3713eea6bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/gtd2|GTD2]] **has constraint** For the cited two-time-scale proof, the primary to secondary step-size ratio α/β tends to zero. · description · constraint = α/β tends to zero in the described asymptotic analysis. · [[#Evidence r169|r169]] [[#Evidence r170|r170]] ^a-d7871b6db255
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-emphatic-baird-evaluation|Emphatic TD on Baird's counterexample]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] · observation · metric = Expected root value error and expected parameter trajectory versus sweeps. · [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r211|r211]] ^a-b96bf69f74b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-update-matrix|Off-policy TD matrix footnote]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-distribution-mismatch|Off-policy update distribution mismatch]] · description · scope = The state input to the expectation is drawn from behavior, while the conditional next-state feature depends on a target-policy action. · [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] ^a-42174e7c1ac4
- [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-rl|Off-policy reinforcement learning]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-auxiliary-task|Auxiliary reinforcement-learning task]] · description · motivation = Use experience from a single behavior policy to learn many target policies or predictions while separating exploration from each target. · [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] ^a-b6b2ecc68792
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/off-policy-semi-gradient-td|Off-policy semi-gradient TD]] · description · contrast = Projected Bellman error can be optimized with auxiliary Gradient-TD weights. Emphasis instead reweights state updates. · [[#Evidence r222|r222]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] ^a-8a81ef32fe26
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-offpolicy|Sutton and Barto Chapter 11 on off-policy approximation]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-importance-weight-variance|Importance weight variance]] · description · status as of the text = Relative merits of competing methods and combinations with variance reduction remain open. · [[#Evidence r209|r209]] [[#Evidence r227|r227]] ^a-c24678175fbf
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] · reported · history = The first semi-gradient example was linear TD(λ), Sutton 1988; the book distinguishes subsequent action-value importance-sampling forms attributed to Precup, Sutton and Singh 2000. · [[#Evidence r229|r229]] [[#Evidence r230|r230]] ^a-33e35d116849
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-weight-expansion-counterexample|Single-weight off-policy divergence example]] **has value** Tsitsiklis and Van Roy, 1996 · reported · scope = The first w-to-2w example known to the authors; the Baird variant is separately traced to Baird 1995. · [[#Evidence r231|r231]] ^a-ba6d8ed2c3d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-deadly-triad|The deadly triad]] **has value** Sutton 1995b and 2015a; Tsitsiklis and Van Roy 1997 · reported · history = Initial identification, later naming, and linear analysis respectively. · [[#Evidence r232|r232]] ^a-0ba3f36fd096
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-lambda-operator|TD(λ) operator]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-bellman-operator|Bellman operator for a policy]] · reported · notation = The book's B_π is commonly T_π; its λ generalization is T^(λ). · [[#Evidence r233|r233]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] ^a-70492ca9743b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-bellman-error|Mean square Bellman error]] **has value** Bellman residual minimization · reported · history = Schweitzer and Seidmann proposed the objective for dynamic programming in 1985; Baird extended it with stochastic gradients. · [[#Evidence r239|r239]] ^a-6d6a7a079f8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-a-split|Sutton and Barto A-split counterexample]] **has value** Dayan 1992; Sutton et al. 2009a · reported · scope = Earliest example and the two textbook forms respectively. · [[#Evidence r240|r240]] ^a-c58358ae0b2f
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-td|Gradient-TD family]] **has value** Sutton, Szepesvári and Maei 2009b · reported · developments = The textbook highlights Sutton et al. 2009a and Mahmood et al. 2014 and notes proximal TD extensions by Mahadevan et al. 2014. · [[#Evidence r242|r242]] ^a-df624a452672
- [[AI Engineer - Knowledge Graph/Graph/Entities/emphatic-td|Emphatic TD]] **has value** Sutton, Mahmood and White 2016 · reported · convergence references = Yu (2015, 2016), Yu et al. (2017), Hallak et al. (2015, 2016). · [[#Evidence r243|r243]] ^a-ae305ff647e0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tdc-baird-evaluation|TDC on Baird's counterexample]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-mean-square-projected-bellman-error|Mean square projected Bellman error]] · observation · figure = 11.5 · axes = One sampled trajectory in steps and one expected trajectory in sweeps; both show √VE, √PBE and plotted weight components. · [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r150|r150]] [[#Evidence r151|r151]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] ^a-8c267d45b8e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-offpolicy-update-matrix|Off-policy TD matrix footnote]] **has value** A=E_{s∼b}[x(s) E[x(Sₜ₊₁)ᵀ ∣ Sₜ=s,Aₜ∼π]] · definition · scope = Expression as printed in footnote four. · [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] ^a-2b03b302fb94

## Coverage

- r01 · Raw 5–8 · PDF page 301 · book page 279 · b01 · navigation · Running heading or folio retained at its original page.
- r02 · Raw 12–15 · PDF page 301 · book page 279 · b02 · [[#Evidence r02|evidence]] for [[#^a-c708ebd29e81|a-c708ebd29e81]] [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r03 · Raw 19–21 · PDF page 301 · book page 279 · b03 · [[#Evidence r03|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r04 · Raw 25–27 · PDF page 301 · book page 279 · b04 · [[#Evidence r04|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r05 · Raw 31–33 · PDF page 301 · book page 279 · b05 · [[#Evidence r05|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r06 · Raw 37–39 · PDF page 301 · book page 279 · b06 · [[#Evidence r06|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r07 · Raw 43–45 · PDF page 301 · book page 279 · b07 · [[#Evidence r07|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r08 · Raw 49–51 · PDF page 301 · book page 279 · b08 · [[#Evidence r08|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r09 · Raw 55–57 · PDF page 301 · book page 279 · b09 · [[#Evidence r09|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r10 · Raw 61–63 · PDF page 301 · book page 279 · b10 · [[#Evidence r10|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r11 · Raw 67–69 · PDF page 301 · book page 279 · b11 · [[#Evidence r11|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r12 · Raw 73–76 · PDF page 301 · book page 279 · b12 · [[#Evidence r12|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r13 · Raw 80–86 · PDF page 301 · book page 279 · b13 · [[#Evidence r13|evidence]] for [[#^a-04d2b7a1eb5d|a-04d2b7a1eb5d]]
- r14 · Raw 90–100 · PDF page 301 · book page 279 · b14 · [[#Evidence r14|evidence]] for [[#^a-407ac96a66e3|a-407ac96a66e3]] [[#^a-aea846dfdb69|a-aea846dfdb69]]
- r15 · Raw 104–110 · PDF page 301 · book page 279 · b15 · [[#Evidence r15|evidence]] for [[#^a-18389ede5fb7|a-18389ede5fb7]] [[#^a-407ac96a66e3|a-407ac96a66e3]] [[#^a-b65bb82b71bb|a-b65bb82b71bb]] [[#^a-eeba6de42707|a-eeba6de42707]]
- r16 · Raw 114–116 · PDF page 301 · book page 279 · b16 · [[#Evidence r16|evidence]] for [[#^a-eeba6de42707|a-eeba6de42707]]
- r17 · Raw 120–122 · PDF page 301 · book page 279 · b17 · [[#Evidence r17|evidence]] for [[#^a-eeba6de42707|a-eeba6de42707]]
- r18 · Raw 126–128 · PDF page 301 · book page 279 · b18 · [[#Evidence r18|evidence]] for [[#^a-eeba6de42707|a-eeba6de42707]]
- r19 · Raw 132–134 · PDF page 301 · book page 279 · b19 · [[#Evidence r19|evidence]] for [[#^a-eeba6de42707|a-eeba6de42707]]
- r20 · Raw 138–141 · PDF page 301 · book page 279 · b20 · [[#Evidence r20|evidence]] for [[#^a-eeba6de42707|a-eeba6de42707]]
- r21 · Raw 145–150 · PDF page 301 · book page 279 · b21 · [[#Evidence r21|evidence]] for [[#^a-407ac96a66e3|a-407ac96a66e3]] [[#^a-eeba6de42707|a-eeba6de42707]] [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r22 · Raw 154–156 · PDF page 301 · book page 279 · b22 · [[#Evidence r22|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r23 · Raw 160–163 · PDF page 301 · book page 279 · b23 · [[#Evidence r23|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r24 · Raw 167–169 · PDF page 301 · book page 279 · b24 · [[#Evidence r24|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r25 · Raw 173–175 · PDF page 301 · book page 279 · b25 · [[#Evidence r25|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r26 · Raw 179–181 · PDF page 301 · book page 279 · b26 · [[#Evidence r26|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r27 · Raw 185–187 · PDF page 301 · book page 279 · b27 · [[#Evidence r27|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r28 · Raw 191–193 · PDF page 301 · book page 279 · b28 · [[#Evidence r28|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r29 · Raw 197–199 · PDF page 301 · book page 279 · b29 · [[#Evidence r29|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r30 · Raw 203–205 · PDF page 301 · book page 279 · b30 · [[#Evidence r30|evidence]] for [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r31 · Raw 209–212 · PDF page 301 · book page 279 · b31 · [[#Evidence r31|evidence]] for [[#^a-407ac96a66e3|a-407ac96a66e3]] [[#^a-aea846dfdb69|a-aea846dfdb69]] [[#^a-32dc5f8fe11e|a-32dc5f8fe11e]]
- r32 · Raw 216–219 · PDF page 301 · book page 279 · b32 · [[#Evidence r32|evidence]] for [[#^a-407ac96a66e3|a-407ac96a66e3]] [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r33 · Raw 223–226 · PDF page 301 · book page 279 · b33 · [[#Evidence r33|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r34 · Raw 230–232 · PDF page 301 · book page 279 · b34 · [[#Evidence r34|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r35 · Raw 236–238 · PDF page 301 · book page 279 · b35 · [[#Evidence r35|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r36 · Raw 242–244 · PDF page 301 · book page 279 · b36 · [[#Evidence r36|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r37 · Raw 248–250 · PDF page 301 · book page 279 · b37 · [[#Evidence r37|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r38 · Raw 254–256 · PDF page 301 · book page 279 · b38 · [[#Evidence r38|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r39 · Raw 260–262 · PDF page 301 · book page 279 · b39 · [[#Evidence r39|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r40 · Raw 266–268 · PDF page 301 · book page 279 · b40 · [[#Evidence r40|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r41 · Raw 272–275 · PDF page 301 · book page 279 · b41 · [[#Evidence r41|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r42 · Raw 279–281 · PDF page 301 · book page 279 · b42 · [[#Evidence r42|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r43 · Raw 285–287 · PDF page 301 · book page 279 · b43 · [[#Evidence r43|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r44 · Raw 291–294 · PDF page 301 · book page 279 · b44 · [[#Evidence r44|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r45 · Raw 298–300 · PDF page 301 · book page 279 · b45 · [[#Evidence r45|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r46 · Raw 304–306 · PDF page 301 · book page 279 · b46 · [[#Evidence r46|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r47 · Raw 310–312 · PDF page 301 · book page 279 · b47 · [[#Evidence r47|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r48 · Raw 316–318 · PDF page 301 · book page 279 · b48 · [[#Evidence r48|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r49 · Raw 322–324 · PDF page 301 · book page 279 · b49 · [[#Evidence r49|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r50 · Raw 328–330 · PDF page 301 · book page 279 · b50 · [[#Evidence r50|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r51 · Raw 334–337 · PDF page 301 · book page 279 · b51 · [[#Evidence r51|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r52 · Raw 341–343 · PDF page 301 · book page 279 · b52 · [[#Evidence r52|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r53 · Raw 347–349 · PDF page 301 · book page 279 · b53 · [[#Evidence r53|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r54 · Raw 353–355 · PDF page 301 · book page 279 · b54 · [[#Evidence r54|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r55 · Raw 359–361 · PDF page 301 · book page 279 · b55 · [[#Evidence r55|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r56 · Raw 365–368 · PDF page 301 · book page 279 · b56 · [[#Evidence r56|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r57 · Raw 372–374 · PDF page 301 · book page 279 · b57 · [[#Evidence r57|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r58 · Raw 378–380 · PDF page 301 · book page 279 · b58 · [[#Evidence r58|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r59 · Raw 384–386 · PDF page 301 · book page 279 · b59 · [[#Evidence r59|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r60 · Raw 390–392 · PDF page 301 · book page 279 · b60 · [[#Evidence r60|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r61 · Raw 396–399 · PDF page 301 · book page 279 · b61 · [[#Evidence r61|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r62 · Raw 403–405 · PDF page 301 · book page 279 · b62 · [[#Evidence r62|evidence]] for [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r63 · Raw 409–409 · PDF page 301 · book page 279 · visual evidence · metadata · Visually reviewed typographic rule and equation rendering are retained in the original page.
- r64 · Raw 413–416 · PDF page 302 · book page 280 · b01 · navigation · Running heading or folio retained at its original page.
- r65 · Raw 420–422 · PDF page 302 · book page 280 · b02 · [[#Evidence r65|evidence]] for [[#^a-c708ebd29e81|a-c708ebd29e81]] [[#^a-18389ede5fb7|a-18389ede5fb7]] [[#^a-aea846dfdb69|a-aea846dfdb69]] [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r66 · Raw 426–429 · PDF page 302 · book page 280 · b03 · [[#Evidence r66|evidence]] for [[#^a-c708ebd29e81|a-c708ebd29e81]] [[#^a-18389ede5fb7|a-18389ede5fb7]] [[#^a-aea846dfdb69|a-aea846dfdb69]] [[#^a-3446f13b33c6|a-3446f13b33c6]]
- r67 · Raw 433–436 · PDF page 302 · book page 280 · b04 · [[#Evidence r67|evidence]] for [[#^a-1ac227b02127|a-1ac227b02127]] [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r68 · Raw 440–442 · PDF page 302 · book page 280 · b05 · [[#Evidence r68|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r69 · Raw 446–448 · PDF page 302 · book page 280 · b06 · [[#Evidence r69|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r70 · Raw 452–454 · PDF page 302 · book page 280 · b07 · [[#Evidence r70|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r71 · Raw 458–460 · PDF page 302 · book page 280 · b08 · [[#Evidence r71|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r72 · Raw 464–466 · PDF page 302 · book page 280 · b09 · [[#Evidence r72|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r73 · Raw 470–472 · PDF page 302 · book page 280 · b10 · [[#Evidence r73|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r74 · Raw 476–478 · PDF page 302 · book page 280 · b11 · [[#Evidence r74|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r75 · Raw 482–484 · PDF page 302 · book page 280 · b12 · [[#Evidence r75|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r76 · Raw 488–490 · PDF page 302 · book page 280 · b13 · [[#Evidence r76|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r77 · Raw 494–496 · PDF page 302 · book page 280 · b14 · [[#Evidence r77|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r78 · Raw 500–502 · PDF page 302 · book page 280 · b15 · [[#Evidence r78|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r79 · Raw 506–508 · PDF page 302 · book page 280 · b16 · [[#Evidence r79|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r80 · Raw 512–514 · PDF page 302 · book page 280 · b17 · [[#Evidence r80|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r81 · Raw 518–520 · PDF page 302 · book page 280 · b18 · [[#Evidence r81|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r82 · Raw 524–526 · PDF page 302 · book page 280 · b19 · [[#Evidence r82|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r83 · Raw 530–532 · PDF page 302 · book page 280 · b20 · [[#Evidence r83|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r84 · Raw 536–538 · PDF page 302 · book page 280 · b21 · [[#Evidence r84|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r85 · Raw 542–544 · PDF page 302 · book page 280 · b22 · [[#Evidence r85|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r86 · Raw 548–550 · PDF page 302 · book page 280 · b23 · [[#Evidence r86|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r87 · Raw 554–556 · PDF page 302 · book page 280 · b24 · [[#Evidence r87|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r88 · Raw 560–562 · PDF page 302 · book page 280 · b25 · [[#Evidence r88|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r89 · Raw 566–568 · PDF page 302 · book page 280 · b26 · [[#Evidence r89|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r90 · Raw 572–574 · PDF page 302 · book page 280 · b27 · [[#Evidence r90|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r91 · Raw 578–580 · PDF page 302 · book page 280 · b28 · [[#Evidence r91|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r92 · Raw 584–586 · PDF page 302 · book page 280 · b29 · [[#Evidence r92|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r93 · Raw 590–592 · PDF page 302 · book page 280 · b30 · [[#Evidence r93|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r94 · Raw 596–598 · PDF page 302 · book page 280 · b31 · [[#Evidence r94|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r95 · Raw 602–604 · PDF page 302 · book page 280 · b32 · [[#Evidence r95|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r96 · Raw 608–610 · PDF page 302 · book page 280 · b33 · [[#Evidence r96|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r97 · Raw 614–616 · PDF page 302 · book page 280 · b34 · [[#Evidence r97|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r98 · Raw 620–622 · PDF page 302 · book page 280 · b35 · [[#Evidence r98|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r99 · Raw 626–628 · PDF page 302 · book page 280 · b36 · [[#Evidence r99|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r100 · Raw 632–634 · PDF page 302 · book page 280 · b37 · [[#Evidence r100|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r101 · Raw 638–640 · PDF page 302 · book page 280 · b38 · [[#Evidence r101|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r102 · Raw 644–646 · PDF page 302 · book page 280 · b39 · [[#Evidence r102|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r103 · Raw 650–652 · PDF page 302 · book page 280 · b40 · [[#Evidence r103|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r104 · Raw 656–658 · PDF page 302 · book page 280 · b41 · [[#Evidence r104|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r105 · Raw 662–664 · PDF page 302 · book page 280 · b42 · [[#Evidence r105|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r106 · Raw 668–670 · PDF page 302 · book page 280 · b43 · [[#Evidence r106|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r107 · Raw 674–676 · PDF page 302 · book page 280 · b44 · [[#Evidence r107|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r108 · Raw 680–682 · PDF page 302 · book page 280 · b45 · [[#Evidence r108|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r109 · Raw 686–688 · PDF page 302 · book page 280 · b46 · [[#Evidence r109|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r110 · Raw 692–694 · PDF page 302 · book page 280 · b47 · [[#Evidence r110|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r111 · Raw 698–700 · PDF page 302 · book page 280 · b48 · [[#Evidence r111|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r112 · Raw 704–706 · PDF page 302 · book page 280 · b49 · [[#Evidence r112|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r113 · Raw 710–712 · PDF page 302 · book page 280 · b50 · [[#Evidence r113|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r114 · Raw 716–718 · PDF page 302 · book page 280 · b51 · [[#Evidence r114|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r115 · Raw 722–724 · PDF page 302 · book page 280 · b52 · [[#Evidence r115|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r116 · Raw 728–730 · PDF page 302 · book page 280 · b53 · [[#Evidence r116|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r117 · Raw 734–736 · PDF page 302 · book page 280 · b54 · [[#Evidence r117|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r118 · Raw 740–742 · PDF page 302 · book page 280 · b55 · [[#Evidence r118|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r119 · Raw 746–748 · PDF page 302 · book page 280 · b56 · [[#Evidence r119|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r120 · Raw 752–754 · PDF page 302 · book page 280 · b57 · [[#Evidence r120|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r121 · Raw 758–760 · PDF page 302 · book page 280 · b58 · [[#Evidence r121|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r122 · Raw 764–766 · PDF page 302 · book page 280 · b59 · [[#Evidence r122|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r123 · Raw 770–772 · PDF page 302 · book page 280 · b60 · [[#Evidence r123|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r124 · Raw 776–778 · PDF page 302 · book page 280 · b61 · [[#Evidence r124|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r125 · Raw 782–784 · PDF page 302 · book page 280 · b62 · [[#Evidence r125|evidence]] for [[#^a-b65bb82b71bb|a-b65bb82b71bb]] [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r126 · Raw 788–790 · PDF page 302 · book page 280 · b63 · [[#Evidence r126|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r127 · Raw 794–796 · PDF page 302 · book page 280 · b64 · [[#Evidence r127|evidence]] for [[#^a-b65bb82b71bb|a-b65bb82b71bb]] [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r128 · Raw 800–802 · PDF page 302 · book page 280 · b65 · [[#Evidence r128|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r129 · Raw 806–808 · PDF page 302 · book page 280 · b66 · [[#Evidence r129|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r130 · Raw 812–814 · PDF page 302 · book page 280 · b67 · [[#Evidence r130|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r131 · Raw 818–821 · PDF page 302 · book page 280 · b68 · [[#Evidence r131|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r132 · Raw 825–827 · PDF page 302 · book page 280 · b69 · [[#Evidence r132|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r133 · Raw 831–833 · PDF page 302 · book page 280 · b70 · [[#Evidence r133|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r134 · Raw 837–839 · PDF page 302 · book page 280 · b71 · [[#Evidence r134|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r135 · Raw 843–845 · PDF page 302 · book page 280 · b72 · [[#Evidence r135|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r136 · Raw 849–851 · PDF page 302 · book page 280 · b73 · [[#Evidence r136|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r137 · Raw 855–857 · PDF page 302 · book page 280 · b74 · [[#Evidence r137|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r138 · Raw 861–863 · PDF page 302 · book page 280 · b75 · [[#Evidence r138|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r139 · Raw 867–869 · PDF page 302 · book page 280 · b76 · [[#Evidence r139|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r140 · Raw 873–875 · PDF page 302 · book page 280 · b77 · [[#Evidence r140|evidence]] for [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r141 · Raw 879–881 · PDF page 302 · book page 280 · b78 · [[#Evidence r141|evidence]] for [[#^a-1ac227b02127|a-1ac227b02127]] [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r142 · Raw 885–888 · PDF page 302 · book page 280 · b79 · [[#Evidence r142|evidence]] for [[#^a-1ac227b02127|a-1ac227b02127]] [[#^a-8ccac24f511c|a-8ccac24f511c]]
- r143 · Raw 892–896 · PDF page 302 · book page 280 · b80 · [[#Evidence r143|evidence]] for [[#^a-c424cae0f013|a-c424cae0f013]]
- r144 · Raw 900–902 · PDF page 302 · book page 280 · b81 · [[#Evidence r144|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r145 · Raw 906–909 · PDF page 302 · book page 280 · b82 · [[#Evidence r145|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r146 · Raw 913–915 · PDF page 302 · book page 280 · b83 · [[#Evidence r146|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r147 · Raw 919–921 · PDF page 302 · book page 280 · b84 · [[#Evidence r147|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r148 · Raw 925–927 · PDF page 302 · book page 280 · b85 · [[#Evidence r148|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r149 · Raw 931–933 · PDF page 302 · book page 280 · b86 · [[#Evidence r149|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r150 · Raw 937–939 · PDF page 302 · book page 280 · b87 · [[#Evidence r150|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r151 · Raw 943–945 · PDF page 302 · book page 280 · b88 · [[#Evidence r151|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r152 · Raw 949–951 · PDF page 302 · book page 280 · b89 · [[#Evidence r152|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r153 · Raw 955–957 · PDF page 302 · book page 280 · b90 · [[#Evidence r153|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r154 · Raw 961–964 · PDF page 302 · book page 280 · b91 · [[#Evidence r154|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r155 · Raw 968–970 · PDF page 302 · book page 280 · b92 · [[#Evidence r155|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r156 · Raw 974–976 · PDF page 302 · book page 280 · b93 · [[#Evidence r156|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r157 · Raw 980–982 · PDF page 302 · book page 280 · b94 · [[#Evidence r157|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r158 · Raw 986–988 · PDF page 302 · book page 280 · b95 · [[#Evidence r158|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r159 · Raw 992–994 · PDF page 302 · book page 280 · b96 · [[#Evidence r159|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r160 · Raw 998–1001 · PDF page 302 · book page 280 · b97 · [[#Evidence r160|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r161 · Raw 1005–1007 · PDF page 302 · book page 280 · b98 · [[#Evidence r161|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r162 · Raw 1011–1017 · PDF page 302 · book page 280 · b99 · [[#Evidence r162|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r163 · Raw 1021–1023 · PDF page 302 · book page 280 · b100 · [[#Evidence r163|evidence]] for [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r164 · Raw 1027–1032 · PDF page 302 · book page 280 · b101 · [[#Evidence r164|evidence]] for [[#^a-c424cae0f013|a-c424cae0f013]] [[#^a-ee90043063c5|a-ee90043063c5]] [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r165 · Raw 1036–1036 · PDF page 302 · book page 280 · visual evidence · [[#Evidence r165|evidence]] for [[#^a-c424cae0f013|a-c424cae0f013]] [[#^a-8c267d45b8e7|a-8c267d45b8e7]]
- r166 · Raw 1040–1043 · PDF page 303 · book page 281 · b01 · navigation · Running heading or folio retained at its original page.
- r167 · Raw 1047–1050 · PDF page 303 · book page 281 · b02 · [[#Evidence r167|evidence]] for [[#^a-c424cae0f013|a-c424cae0f013]]
- r168 · Raw 1054–1058 · PDF page 303 · book page 281 · b03 · [[#Evidence r168|evidence]] for [[#^a-c424cae0f013|a-c424cae0f013]]
- r169 · Raw 1062–1075 · PDF page 303 · book page 281 · b04 · [[#Evidence r169|evidence]] for [[#^a-b65bb82b71bb|a-b65bb82b71bb]] [[#^a-8aa4a28c9517|a-8aa4a28c9517]] [[#^a-03051f3b5753|a-03051f3b5753]] [[#^a-23216460a9d1|a-23216460a9d1]] [[#^a-8c3713eea6bb|a-8c3713eea6bb]] [[#^a-d7871b6db255|a-d7871b6db255]]
- r170 · Raw 1079–1087 · PDF page 303 · book page 281 · b05 · [[#Evidence r170|evidence]] for [[#^a-8aa4a28c9517|a-8aa4a28c9517]] [[#^a-03051f3b5753|a-03051f3b5753]] [[#^a-23216460a9d1|a-23216460a9d1]] [[#^a-8c3713eea6bb|a-8c3713eea6bb]] [[#^a-d7871b6db255|a-d7871b6db255]]
- r171 · Raw 1091–1096 · PDF page 303 · book page 281 · b06 · [[#Evidence r171|evidence]] for [[#^a-8c3713eea6bb|a-8c3713eea6bb]]
- r172 · Raw 1100–1103 · PDF page 303 · book page 281 · b07 · navigation · Section heading introducing Emphatic TD.
- r173 · Raw 1107–1109 · PDF page 303 · book page 281 · b08 · [[#Evidence r173|evidence]] for [[#^a-7633953a1c9f|a-7633953a1c9f]] [[#^a-42174e7c1ac4|a-42174e7c1ac4]]
- r174 · Raw 1113–1125 · PDF page 303 · book page 281 · b09 · [[#Evidence r174|evidence]] for [[#^a-7633953a1c9f|a-7633953a1c9f]] [[#^a-42174e7c1ac4|a-42174e7c1ac4]]
- r175 · Raw 1129–1131 · PDF page 303 · book page 281 · b10 · [[#Evidence r175|evidence]] for [[#^a-42174e7c1ac4|a-42174e7c1ac4]] [[#^a-2b03b302fb94|a-2b03b302fb94]]
- r176 · Raw 1135–1137 · PDF page 303 · book page 281 · b11 · [[#Evidence r176|evidence]] for [[#^a-42174e7c1ac4|a-42174e7c1ac4]] [[#^a-2b03b302fb94|a-2b03b302fb94]]
- r177 · Raw 1141–1144 · PDF page 303 · book page 281 · b12 · [[#Evidence r177|evidence]] for [[#^a-42174e7c1ac4|a-42174e7c1ac4]] [[#^a-2b03b302fb94|a-2b03b302fb94]]
- r178 · Raw 1148–1150 · PDF page 303 · book page 281 · b13 · [[#Evidence r178|evidence]] for [[#^a-42174e7c1ac4|a-42174e7c1ac4]] [[#^a-2b03b302fb94|a-2b03b302fb94]]
- r179 · Raw 1154–1156 · PDF page 303 · book page 281 · b14 · [[#Evidence r179|evidence]] for [[#^a-42174e7c1ac4|a-42174e7c1ac4]] [[#^a-2b03b302fb94|a-2b03b302fb94]]
- r180 · Raw 1160–1162 · PDF page 303 · book page 281 · b15 · [[#Evidence r180|evidence]] for [[#^a-42174e7c1ac4|a-42174e7c1ac4]] [[#^a-2b03b302fb94|a-2b03b302fb94]]
- r181 · Raw 1166–1166 · PDF page 303 · book page 281 · visual evidence · metadata · The rendered page graphics comprise page and footnote rules and mathematical strokes covered by the stated formula.
- r182 · Raw 1170–1173 · PDF page 304 · book page 282 · b01 · navigation · Running heading or folio retained at its original page.
- r183 · Raw 1177–1179 · PDF page 304 · book page 282 · b02 · [[#Evidence r183|evidence]] for [[#^a-7633953a1c9f|a-7633953a1c9f]]
- r184 · Raw 1183–1195 · PDF page 304 · book page 282 · b03 · [[#Evidence r184|evidence]] for [[#^a-7633953a1c9f|a-7633953a1c9f]]
- r185 · Raw 1199–1212 · PDF page 304 · book page 282 · b04 · [[#Evidence r185|evidence]] for [[#^a-7633953a1c9f|a-7633953a1c9f]] [[#^a-cbfdccef4f71|a-cbfdccef4f71]]
- r186 · Raw 1216–1218 · PDF page 304 · book page 282 · b05 · [[#Evidence r186|evidence]] for [[#^a-5d78a0655ed9|a-5d78a0655ed9]] [[#^a-28741cd20614|a-28741cd20614]]
- r187 · Raw 1222–1224 · PDF page 304 · book page 282 · b06 · [[#Evidence r187|evidence]] for [[#^a-5d78a0655ed9|a-5d78a0655ed9]] [[#^a-28741cd20614|a-28741cd20614]]
- r188 · Raw 1228–1230 · PDF page 304 · book page 282 · b07 · [[#Evidence r188|evidence]] for [[#^a-5d78a0655ed9|a-5d78a0655ed9]] [[#^a-28741cd20614|a-28741cd20614]] [[#^a-e14dea4368d3|a-e14dea4368d3]]
- r189 · Raw 1234–1236 · PDF page 304 · book page 282 · b08 · [[#Evidence r189|evidence]] for [[#^a-5d78a0655ed9|a-5d78a0655ed9]] [[#^a-cbfdccef4f71|a-cbfdccef4f71]] [[#^a-28741cd20614|a-28741cd20614]] [[#^a-e14dea4368d3|a-e14dea4368d3]]
- r190 · Raw 1240–1253 · PDF page 304 · book page 282 · b09 · [[#Evidence r190|evidence]] for [[#^a-5d78a0655ed9|a-5d78a0655ed9]] [[#^a-cbfdccef4f71|a-cbfdccef4f71]] [[#^a-df29210ead84|a-df29210ead84]] [[#^a-865dd28881d7|a-865dd28881d7]] [[#^a-28741cd20614|a-28741cd20614]] [[#^a-e14dea4368d3|a-e14dea4368d3]]
- r191 · Raw 1257–1257 · PDF page 304 · book page 282 · visual evidence · metadata · Visually reviewed typographic rule and equation rendering are retained in the original page.
- r192 · Raw 1261–1264 · PDF page 305 · book page 283 · b01 · navigation · Running heading or folio retained at its original page.
- r193 · Raw 1268–1270 · PDF page 305 · book page 283 · b02 · [[#Evidence r193|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r194 · Raw 1274–1276 · PDF page 305 · book page 283 · b03 · [[#Evidence r194|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r195 · Raw 1280–1282 · PDF page 305 · book page 283 · b04 · [[#Evidence r195|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r196 · Raw 1286–1288 · PDF page 305 · book page 283 · b05 · [[#Evidence r196|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r197 · Raw 1292–1294 · PDF page 305 · book page 283 · b06 · [[#Evidence r197|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r198 · Raw 1298–1300 · PDF page 305 · book page 283 · b07 · [[#Evidence r198|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r199 · Raw 1304–1306 · PDF page 305 · book page 283 · b08 · [[#Evidence r199|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r200 · Raw 1310–1312 · PDF page 305 · book page 283 · b09 · [[#Evidence r200|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r201 · Raw 1316–1318 · PDF page 305 · book page 283 · b10 · [[#Evidence r201|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r202 · Raw 1322–1324 · PDF page 305 · book page 283 · b11 · [[#Evidence r202|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r203 · Raw 1328–1331 · PDF page 305 · book page 283 · b12 · [[#Evidence r203|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r204 · Raw 1335–1337 · PDF page 305 · book page 283 · b13 · [[#Evidence r204|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r205 · Raw 1341–1344 · PDF page 305 · book page 283 · b14 · [[#Evidence r205|evidence]] for [[#^a-df29210ead84|a-df29210ead84]] [[#^a-865dd28881d7|a-865dd28881d7]] [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r206 · Raw 1348–1351 · PDF page 305 · book page 283 · b15 · navigation · Section heading introducing variance reduction.
- r207 · Raw 1355–1362 · PDF page 305 · book page 283 · b16 · [[#Evidence r207|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r208 · Raw 1366–1373 · PDF page 305 · book page 283 · b17 · [[#Evidence r208|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r209 · Raw 1377–1380 · PDF page 305 · book page 283 · b18 · [[#Evidence r209|evidence]] for [[#^a-c24678175fbf|a-c24678175fbf]]
- r210 · Raw 1384–1396 · PDF page 305 · book page 283 · b19 · [[#Evidence r210|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r211 · Raw 1400–1400 · PDF page 305 · book page 283 · visual evidence · [[#Evidence r211|evidence]] for [[#^a-b96bf69f74b6|a-b96bf69f74b6]]
- r212 · Raw 1404–1407 · PDF page 306 · book page 284 · b01 · navigation · Running heading or folio retained at its original page.
- r213 · Raw 1411–1414 · PDF page 306 · book page 284 · b02 · [[#Evidence r213|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r214 · Raw 1418–1423 · PDF page 306 · book page 284 · b03 · [[#Evidence r214|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r215 · Raw 1427–1432 · PDF page 306 · book page 284 · b04 · [[#Evidence r215|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r216 · Raw 1436–1441 · PDF page 306 · book page 284 · b05 · [[#Evidence r216|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r217 · Raw 1445–1450 · PDF page 306 · book page 284 · b06 · [[#Evidence r217|evidence]] for [[#^a-f31032bcd2d1|a-f31032bcd2d1]]
- r218 · Raw 1454–1457 · PDF page 306 · book page 284 · b07 · navigation · Chapter summary heading.
- r219 · Raw 1461–1468 · PDF page 306 · book page 284 · b08 · [[#Evidence r219|evidence]] for [[#^a-b6b2ecc68792|a-b6b2ecc68792]]
- r220 · Raw 1472–1480 · PDF page 306 · book page 284 · b09 · [[#Evidence r220|evidence]] for [[#^a-b6b2ecc68792|a-b6b2ecc68792]]
- r221 · Raw 1484–1490 · PDF page 306 · book page 284 · b10 · [[#Evidence r221|evidence]] for [[#^a-b6b2ecc68792|a-b6b2ecc68792]]
- r222 · Raw 1494–1498 · PDF page 306 · book page 284 · b11 · [[#Evidence r222|evidence]] for [[#^a-8a81ef32fe26|a-8a81ef32fe26]]
- r223 · Raw 1502–1502 · PDF page 306 · book page 284 · visual evidence · metadata · The PDF graphics layer contains only the top running-header rule.
- r224 · Raw 1506–1510 · PDF page 307 · book page 285 · b01 · navigation · Running heading or folio retained at its original page.
- r225 · Raw 1514–1519 · PDF page 307 · book page 285 · b02 · [[#Evidence r225|evidence]] for [[#^a-8a81ef32fe26|a-8a81ef32fe26]]
- r226 · Raw 1523–1533 · PDF page 307 · book page 285 · b03 · [[#Evidence r226|evidence]] for [[#^a-8a81ef32fe26|a-8a81ef32fe26]]
- r227 · Raw 1537–1543 · PDF page 307 · book page 285 · b04 · [[#Evidence r227|evidence]] for [[#^a-c24678175fbf|a-c24678175fbf]]
- r228 · Raw 1547–1549 · PDF page 307 · book page 285 · b05 · navigation · Heading introducing the historical notes and bibliography.
- r229 · Raw 1553–1557 · PDF page 307 · book page 285 · b06 · [[#Evidence r229|evidence]] for [[#^a-33e35d116849|a-33e35d116849]]
- r230 · Raw 1561–1567 · PDF page 307 · book page 285 · b07 · [[#Evidence r230|evidence]] for [[#^a-33e35d116849|a-33e35d116849]]
- r231 · Raw 1571–1582 · PDF page 307 · book page 285 · b08 · [[#Evidence r231|evidence]] for [[#^a-ba6d8ed2c3d0|a-ba6d8ed2c3d0]]
- r232 · Raw 1586–1591 · PDF page 307 · book page 285 · b09 · [[#Evidence r232|evidence]] for [[#^a-0ba3f36fd096|a-0ba3f36fd096]]
- r233 · Raw 1595–1599 · PDF page 307 · book page 285 · b10 · [[#Evidence r233|evidence]] for [[#^a-70492ca9743b|a-70492ca9743b]]
- r234 · Raw 1603–1603 · PDF page 307 · book page 285 · visual evidence · metadata · The rendered page graphics comprise the running rule and overbars on error notation.
- r235 · Raw 1607–1610 · PDF page 308 · book page 286 · b01 · navigation · Running heading or folio retained at its original page.
- r236 · Raw 1614–1616 · PDF page 308 · book page 286 · b02 · [[#Evidence r236|evidence]] for [[#^a-70492ca9743b|a-70492ca9743b]]
- r237 · Raw 1620–1622 · PDF page 308 · book page 286 · b03 · [[#Evidence r237|evidence]] for [[#^a-70492ca9743b|a-70492ca9743b]]
- r238 · Raw 1626–1630 · PDF page 308 · book page 286 · b04 · [[#Evidence r238|evidence]] for [[#^a-70492ca9743b|a-70492ca9743b]]
- r239 · Raw 1634–1640 · PDF page 308 · book page 286 · b05 · [[#Evidence r239|evidence]] for [[#^a-6d6a7a079f8d|a-6d6a7a079f8d]]
- r240 · Raw 1644–1647 · PDF page 308 · book page 286 · b06 · [[#Evidence r240|evidence]] for [[#^a-c58358ae0b2f|a-c58358ae0b2f]]
- r241 · Raw 1651–1654 · PDF page 308 · book page 286 · b07 · metadata · Publication note identifying section 11.6 as new to the second edition.
- r242 · Raw 1658–1671 · PDF page 308 · book page 286 · b08 · [[#Evidence r242|evidence]] for [[#^a-df624a452672|a-df624a452672]]
- r243 · Raw 1675–1681 · PDF page 308 · book page 286 · b09 · [[#Evidence r243|evidence]] for [[#^a-ae305ff647e0|a-ae305ff647e0]]
- r244 · Raw 1685–1685 · PDF page 308 · book page 286 · visual evidence · metadata · The rendered page graphics comprise the running rule and overbars on error notation.
- s01 · Structured 3–3 · Off-policy Methods with Approximation continued · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · Off-policy Methods with Approximation continued · navigation · Book index or original PDF link.

### Evidence r02

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b02 · lines 12–15 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> Substituting these expectations for the three factors in our expression for the gradient of
> the PBE, we get
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b03 · lines 19–21 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> xtx>
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b04 · lines 25–27 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> E
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b05 · lines 31–33 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b06 · lines 37–39 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r07

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b07 · lines 43–45 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> rPBE(w) = 2E
> ````

### Evidence r08

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b08 · lines 49–51 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇢t(γxt+1 −xt)x>
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b09 · lines 55–57 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇥
> ````

### Evidence r10

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b10 · lines 61–63 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b11 · lines 67–69 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇥
> ````

### Evidence r12

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b12 · lines 73–76 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤−1 E[⇢tδtxt] .
> (11.27)
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b13 · lines 80–86 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> It might not be obvious that we have made any progress by writing the gradient in this
> form. It is a product of three expressions and the ﬁrst and last are not independent.
> They both depend on the next feature vector xt+1; we cannot simply sample both of
> these expectations and then multiply the samples. This would give us a biased estimate
> of the gradient just as in the residual-gradient algorithm.
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b14 · lines 90–100 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> Another idea would be to estimate the three expectations separately and then combine
> them to produce an unbiased estimate of the gradient. This would work, but would
> require a lot of computational resources, particularly to store the ﬁrst two expectations,
> which are d ⇥d matrices, and to compute the inverse of the second. This idea can be
> improved. If two of the three expectations are estimated and stored, then the third could
> be sampled and used in conjunction with the two stored quantities. For example, you
> could store estimates of the second two quantities (using the increment inverse-updating
> techniques in Section 9.8) and then sample the ﬁrst expression. Unfortunately, the overall
> algorithm would still be of quadratic complexity (of order O(d2)).
> ````

### Evidence r15

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b15 · lines 104–110 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> The idea of storing some estimates separately and then combining them with samples
> is a good one and is also used in Gradient-TD methods. Gradient-TD methods estimate
> and store the product of the second two factors in (11.27). These factors are a d ⇥d
> matrix and a d-vector, so their product is just a d-vector, like w itself. We denote this
> second learned vector as v:
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b16 · lines 114–116 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> xtx>
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b17 · lines 120–122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b18 · lines 126–128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> v ⇡E
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b19 · lines 132–134 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇥
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b20 · lines 138–141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤−1 E[⇢tδtxt] .
> (11.28)
> ````

### Evidence r21

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b21 · lines 145–150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> This form is familiar to students of linear supervised learning. It is the solution to a linear
> least-squares problem that tries to approximate ⇢tδt from the features. The standard
> SGD method for incrementally ﬁnding the vector v that minimizes the expected squared
> error
> ````

### Evidence r22

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b22 · lines 154–156 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> v>xt −⇢tδt
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b23 · lines 160–163 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> $2 is known as the Least Mean Square (LMS) rule (here augmented
> with an importance sampling ratio):
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b24 · lines 167–169 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> #
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b25 · lines 173–175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> xt,
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b26 · lines 179–181 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> vt+1 .= vt + β⇢t
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b27 · lines 185–187 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t xt
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b28 · lines 191–193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> δt −v>
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b29 · lines 197–199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> #
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b30 · lines 203–205 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> $
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b31 · lines 209–212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> where β > 0 is another step-size parameter. We can use this method to e↵ectively achieve
> (11.28) with O(d) storage and per-step computation.
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b32 · lines 216–219 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> Given a stored estimate vt approximating (11.28), we can update our main parameter
> vector wt using SGD methods based on (11.27). The simplest such rule is
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b33 · lines 223–226 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> 2↵rPBE(wt)
> (the general SGD rule)
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b34 · lines 230–232 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> wt+1 = wt −1
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b35 · lines 236–238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> xtx>
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b36 · lines 242–244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> E
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b37 · lines 248–250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b38 · lines 254–256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b39 · lines 260–262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> = wt −1
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b40 · lines 266–268 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇢t(γxt+1 −xt)x>
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b41 · lines 272–275 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> 2↵2E
> ⇥
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b42 · lines 279–281 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b43 · lines 285–287 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇥
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b44 · lines 291–294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤−1 E[⇢tδtxt]
> (from (11.27))
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b45 · lines 298–300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> xtx>
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b46 · lines 304–306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> = wt + ↵E
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b47 · lines 310–312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> E
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b48 · lines 316–318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b49 · lines 322–324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r50

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b50 · lines 328–330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇢t(xt −γxt+1)x>
> ````

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b51 · lines 334–337 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> vt
> (based on (11.28))
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b52 · lines 341–343 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b53 · lines 347–349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇥
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b54 · lines 353–355 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b55 · lines 359–361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇥
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b56 · lines 365–368 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤−1 E[⇢tδtxt]
> (11.29)
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b57 · lines 372–374 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇡wt + ↵E
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b58 · lines 378–380 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇢t(xt −γxt+1)x>
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b59 · lines 384–386 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇥
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b60 · lines 390–392 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇤
> ````

### Evidence r61

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b61 · lines 396–399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> t vt.
> (sampling)
> ````

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 301 · book page 279 · b62 · lines 403–405 · [[AI Engineer - Attachments/RLbook2020.pdf#page=301|PDF page 301]]

> ````text
> ⇡wt + ↵⇢t (xt −γxt+1) x>
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b02 · lines 420–422 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> This algorithm is called GTD2. Note that if the ﬁnal inner product (x>
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b03 · lines 426–429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t vt) is done ﬁrst,
> then the entire algorithm is of O(d) complexity.
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b04 · lines 433–436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> A slightly better algorithm can be derived by doing a few more analytic steps before
> substituting in vt. Continuing from (11.29):
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b05 · lines 440–442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> xtx>
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b06 · lines 446–448 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> wt+1 = wt + ↵E
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b07 · lines 452–454 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b08 · lines 458–460 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b09 · lines 464–466 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b10 · lines 470–472 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇢t(xt −γxt+1)x>
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b11 · lines 476–478 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b12 · lines 482–484 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b13 · lines 488–490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b14 · lines 494–496 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤−1 E[⇢tδtxt]
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b15 · lines 500–502 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇢txtx>
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b16 · lines 506–508 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇢txt+1x>
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b17 · lines 512–514 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> xtx>
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b18 · lines 518–520 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> = wt + ↵
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b19 · lines 524–526 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b20 · lines 530–532 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b21 · lines 536–538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b22 · lines 542–544 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b23 · lines 548–550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b24 · lines 554–556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> −γE
> ````

### Evidence r88

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b25 · lines 560–562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> #
> ````

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b26 · lines 566–568 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b27 · lines 572–574 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b28 · lines 578–580 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b29 · lines 584–586 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤$
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b30 · lines 590–592 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b31 · lines 596–598 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤−1 E[⇢tδtxt]
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b32 · lines 602–604 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> xtx>
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b33 · lines 608–610 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇢txt+1x>
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b34 · lines 614–616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> xtx>
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b35 · lines 620–622 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> = wt + ↵
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b36 · lines 626–628 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b37 · lines 632–634 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b38 · lines 638–640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b39 · lines 644–646 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b40 · lines 650–652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b41 · lines 656–658 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> −γE
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b42 · lines 662–664 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> #
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b43 · lines 668–670 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b44 · lines 674–676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b45 · lines 680–682 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b46 · lines 686–688 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤$
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b47 · lines 692–694 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b48 · lines 698–700 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤−1 E[⇢tδtxt]
> ````

### Evidence r112

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b49 · lines 704–706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇢txt+1x>
> ````

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b50 · lines 710–712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> xtx>
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b51 · lines 716–718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> = wt + ↵
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b52 · lines 722–724 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b53 · lines 728–730 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b54 · lines 734–736 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b55 · lines 740–742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E[⇢tδtxt] −γE
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b56 · lines 746–748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇣
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b57 · lines 752–754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⌘
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b58 · lines 758–760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b59 · lines 764–766 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b60 · lines 770–772 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b61 · lines 776–778 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤−1 E[⇢tδtxt]
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b62 · lines 782–784 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> (based on (11.28))
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b63 · lines 788–790 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇢txt+1x>
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b64 · lines 794–796 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> vt
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b65 · lines 800–802 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b66 · lines 806–808 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇡wt + ↵
> ````

### Evidence r130

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b67 · lines 812–814 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> E[⇢tδtxt] −γE
> ````

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b68 · lines 818–821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ,
> (sampling)
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b69 · lines 825–827 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> #
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b70 · lines 831–833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇥
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b71 · lines 837–839 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇤
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b72 · lines 843–845 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> $
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b73 · lines 849–851 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t vt
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b74 · lines 855–857 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> ⇡wt + ↵⇢t
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b75 · lines 861–863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> δtxt −γxt+1x>
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b76 · lines 867–869 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> #
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b77 · lines 873–875 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> $
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b78 · lines 879–881 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> which again is O(d) if the ﬁnal product (x>
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b79 · lines 885–888 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> t vt) is done ﬁrst. This algorithm is known as
> either TD(0) with gradient correction (TDC) or, alternatively, as GTD(0).
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b80 · lines 892–896 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> Figure 11.5 shows a sample and the expected behavior of TDC on Baird’s counterex-
> ample. As intended, the PBE falls to zero, but note that the individual components
> of the parameter vector do not approach zero. In fact, these values are still far from
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b81 · lines 900–902 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> 10
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b82 · lines 906–909 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> TDC
> Expected TDC
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b83 · lines 913–915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> w7
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b84 · lines 919–921 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> w7
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b85 · lines 925–927 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> 5
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b86 · lines 931–933 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> VE
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b87 · lines 937–939 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> w1– w6
> ````

### Evidence r151

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b88 · lines 943–945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> w1– w6
> ````

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b89 · lines 949–951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> p
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b90 · lines 955–957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> 2
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b91 · lines 961–964 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> VE
> p
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b92 · lines 968–970 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> PBE
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b93 · lines 974–976 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> PBE
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b94 · lines 980–982 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> 0
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b95 · lines 986–988 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> p
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b96 · lines 992–994 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> p
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b97 · lines 998–1001 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> w8
> w8
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b98 · lines 1005–1007 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> -2.34
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b99 · lines 1011–1017 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> 0
> 1000
> 0
> 1000
> Steps
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b100 · lines 1021–1023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> Sweeps
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · b101 · lines 1027–1032 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> ````text
> Figure 11.5: The behavior of the TDC algorithm on Baird’s counterexample. On the left is
> shown a typical single run, and on the right is shown the expected behavior of this algorithm if
> the updates are done synchronously (analogous to (11.9), except for the two TDC parameter
> vectors). The step sizes were ↵= 0.005 and β = 0.05.
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 302 · book page 280 · visual evidence · lines 1036–1036 · [[AI Engineer - Attachments/RLbook2020.pdf#page=302|PDF page 302]]

> Page inventory records 2 embedded image placements and 18 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=302|View original page]]

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b02 · lines 1047–1050 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> an optimal solution, ˆv(s) = 0, for all s, for which w would have to be proportional to
> (1, 1, 1, 1, 1, 1, 4, −2)>. After 1000 iterations we are still far from an optimal solution, as
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b03 · lines 1054–1058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> we can see from the VE, which remains almost 2. The system is actually converging to
> an optimal solution, but progress is extremely slow because the PBE is already so close
> to zero.
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b04 · lines 1062–1075 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> GTD2 and TDC both involve two learning processes, a primary one for w and a
> secondary one for v. The logic of the primary learning process relies on the secondary
> learning process having ﬁnished, at least approximately, whereas the secondary learning
> process proceeds without being inﬂuenced by the ﬁrst. We call this sort of asymmetrical
> dependence a cascade. In cascades we often assume that the secondary learning process
> is proceeding faster and thus is always at its asymptotic value, ready and accurate to
> assist the primary learning process. The convergence proofs for these methods often make
> this assumption explicitly. These are called two-time-scale proofs. The fast time scale is
> that of the secondary learning process, and the slower time scale is that of the primary
> learning process. If ↵is the step size of the primary learning process, and β is the step
> size of the secondary learning process, then these convergence proofs will typically require
> that in the limit β ! 0 and ↵
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b05 · lines 1079–1087 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> β ! 0.
> Gradient-TD methods are currently the most well understood and widely used stable
> o↵-policy methods. There are extensions to action values and control (GQ, Maei et al.,
> 2010), to eligibility traces (GTD(λ) and GQ(λ), Maei, 2011; Maei and Sutton, 2010), and
> to nonlinear function approximation (Maei et al., 2009). There have also been proposed
> hybrid algorithms midway between semi-gradient TD and gradient TD (Hackman, 2012;
> White and White, 2016). Hybrid-TD algorithms behave like Gradient-TD algorithms in
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b06 · lines 1091–1096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> states where the target and behavior policies are very di↵erent, and behave like semi-
> gradient algorithms in states where the target and behavior policies are the same. Finally,
> the Gradient-TD idea has been combined with the ideas of proximal methods and control
> variates to produce more eﬃcient methods (Mahadevan et al., 2014; Du et al., 2017).
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b08 · lines 1107–1109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> We turn now to the second major strategy that has been extensively explored for obtaining
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b09 · lines 1113–1125 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> a cheap and eﬃcient o↵-policy learning method with function approximation. Recall
> that linear semi-gradient TD methods are eﬃcient and stable when trained under the
> on-policy distribution, and that we showed in Section 9.4 that this has to do with the
> positive deﬁniteness of the matrix A (9.11)4 and the match between the on-policy state
> distribution µ⇡and the state-transition probabilities p(s|s, a) under the target policy. In
> o↵-policy learning, we reweight the state transitions using importance sampling so that
> they become appropriate for learning about the target policy, but the state distribution
> is still that of the behavior policy. There is a mismatch. A natural idea is to somehow
> reweight the states, emphasizing some and de-emphasizing others, so as to return the
> distribution of updates to the on-policy distribution. There would then be a match,
> and stability and convergence would follow from existing results. This is the idea of
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b10 · lines 1129–1131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> .
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b11 · lines 1135–1137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> x(s)E
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b12 · lines 1141–1144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> 4In the o↵-policy case, the matrix A is generally deﬁned as Es⇠b
> ⇥
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b13 · lines 1148–1150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> ⇥
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b14 · lines 1154–1156 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> ⇤⇤
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 303 · book page 281 · b15 · lines 1160–1162 · [[AI Engineer - Attachments/RLbook2020.pdf#page=303|PDF page 303]]

> ````text
> x(St+1)>"" St =s, At ⇠⇡
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b02 · lines 1177–1179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> Emphatic-TD methods, ﬁrst introduced for on-policy training in Section 9.11.
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b03 · lines 1183–1195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> Actually, the notion of “the on-policy distribution” is not quite right, as there are many
> on-policy distributions, and any one of these is suﬃcient to guarantee stability. Consider
> an undiscounted episodic problem. The way episodes terminate is fully determined by the
> transition probabilities, but there may be several di↵erent ways the episodes might begin.
> However the episodes start, if all state transitions are due to the target policy, then the
> state distribution that results is an on-policy distribution. You might start close to the
> terminal state and visit only a few states with high probability before ending the episode.
> Or you might start far away and pass through many states before terminating. Both are
> on-policy distributions, and training on both with a linear semi-gradient method would
> be guaranteed to be stable. However the process starts, an on-policy distribution results
> as long as all states encountered are updated up until termination.
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b04 · lines 1199–1212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> If there is discounting, it can be treated as partial or probabilistic termination for these
> purposes. If γ = 0.9, then we can consider that with probability 0.1 the process terminates
> on every time step and then immediately restarts in the state that is transitioned to. A
> discounted problem is one that is continually terminating and restarting with probability
> 1 −γ on every step. This way of thinking about discounting is an example of a more
> general notion of pseudo termination—termination that does not a↵ect the sequence of
> state transitions, but does a↵ect the learning process and the quantities being learned.
> This kind of pseudo termination is important to o↵-policy learning because the restarting
> is optional—remember we can start any way we want to—and the termination relieves
> the need to keep including encountered states within the on-policy distribution. That is,
> if we don’t consider the new states as restarts, then discounting quickly gives us a limited
> on-policy distribution.
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b05 · lines 1216–1218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> The one-step Emphatic-TD algorithm for learning episodic state values is deﬁned by:
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b06 · lines 1222–1224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> δt = Rt+1 + γˆv(St+1,wt) −ˆv(St,wt),
> ````

### Evidence r188

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b07 · lines 1228–1230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> wt+1 = wt + ↵Mt⇢tδtrˆv(St,wt),
> ````

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b08 · lines 1234–1236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> Mt = γ⇢t−1Mt−1 + It,
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 304 · book page 282 · b09 · lines 1240–1253 · [[AI Engineer - Attachments/RLbook2020.pdf#page=304|PDF page 304]]

> ````text
> with It, the interest, being arbitrary and Mt, the emphasis, being initialized to M−1 = 0.
> How does this algorithm perform on Baird’s counterexample? Figure 11.6 shows the
> trajectory in expectation of the components of the parameter vector (for the case in
> which It =1, for all t). There are some oscillations but eventually everything converges
> and the VE goes to zero. These trajectories are obtained by iteratively computing the
> expectation of the parameter vector trajectory without any of the variance due to sampling
> of transitions and rewards. We do not show the results of applying the Emphatic-TD
> algorithm directly because its variance on Baird’s counterexample is so high that it is
> nigh impossible to get consistent results in computational experiments. The algorithm
> converges to the optimal solution in theory on this problem, but in practice it does
> not. We turn to the topic of reducing the variance of all these algorithms in the next
> section.
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b02 · lines 1268–1270 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> 10
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b03 · lines 1274–1276 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> w7
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b04 · lines 1280–1282 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> 5
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b05 · lines 1286–1288 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> VE
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b06 · lines 1292–1294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> w1– w6
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b07 · lines 1298–1300 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> 2
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b08 · lines 1304–1306 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> p
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b09 · lines 1310–1312 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> 0
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b10 · lines 1316–1318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> w8
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b11 · lines 1322–1324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> -5
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b12 · lines 1328–1331 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> 0
> 1000
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b13 · lines 1335–1337 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> Sweeps
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b14 · lines 1341–1344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> Figure 11.6: The behavior of the one-step Emphatic-TD algorithm in expectation on Baird’s
> counterexample. The step size was ↵= 0.03.
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b16 · lines 1355–1362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> O↵-policy learning is inherently of greater variance than on-policy learning. This is not
> surprising; if you receive data less closely related to a policy, you should expect to learn
> less about the policy’s values. In the extreme, one may be able to learn nothing. You
> can’t expect to learn how to drive by cooking dinner, for example. Only if the target and
> behavior policies are related, if they visit similar states and take similar actions, should
> one be able to make signiﬁcant progress in o↵-policy training.
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b17 · lines 1366–1373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> On the other hand, any policy has many neighbors, many similar policies with con-
> siderable overlap in states visited and actions chosen, and yet which are not identical.
> The raison d’ˆetre of o↵-policy learning is to enable generalization to this vast number
> of related-but-not-identical policies. The problem remains of how to make the best use
> of the experience. Now that we have some methods that are stable in expected value
> (if the step sizes are set right), attention naturally turns to reducing the variance of the
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b18 · lines 1377–1380 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> estimates. There are many possible ideas, and we can just touch on a few of them in this
> introductory text.
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · b19 · lines 1384–1396 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> ````text
> Why is controlling variance especially critical in o↵-policy methods based on importance
> sampling? As we have seen, importance sampling often involves products of policy ratios.
> The ratios are always one in expectation (5.13), but their actual values may be very high
> or as low as zero. Successive ratios are uncorrelated, so their products are also always one
> in expected value, but they can be of very high variance. Recall that these ratios multiply
> the step size in SGD methods, so high variance means taking steps that vary greatly in
> their sizes. This is problematic for SGD because of the occasional very large steps. They
> must not be so large as to take the parameter to a part of the space with a very di↵erent
> gradient. SGD methods rely on averaging over multiple steps to get a good sense of
> the gradient, and if they make large moves from single samples they become unreliable.
> If the step-size parameter is set small enough to prevent this, then the expected step
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 305 · book page 283 · visual evidence · lines 1400–1400 · [[AI Engineer - Attachments/RLbook2020.pdf#page=305|PDF page 305]]

> Page inventory records 1 embedded image placements and 15 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=305|View original page]]

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b02 · lines 1411–1414 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> can end up being very small, resulting in very slow learning. The notions of momentum
> (Derthick, 1984), of Polyak-Ruppert averaging (Polyak, 1990; Ruppert, 1988; Polyak and
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b03 · lines 1418–1423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> Juditsky, 1992), or further extensions of these ideas may signiﬁcantly help. Methods for
> adaptively setting separate step sizes for di↵erent components of the parameter vector
> are also pertinent (e.g., Jacobs, 1988; Sutton, 1992b, c), as are the “importance weight
> aware” updates of Karampatziakis and Langford (2010).
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b04 · lines 1427–1432 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> In Chapter 5 we saw how weighted importance sampling is signiﬁcantly better behaved,
> with lower variance updates, than ordinary importance sampling. However, adapting
> weighted importance sampling to function approximation is challenging and can probably
> only be done approximately with O(d) complexity (Mahmood and Sutton, 2015).
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b05 · lines 1436–1441 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> The Tree Backup algorithm (Section 7.5) shows that it is possible to perform some
> o↵-policy learning without using importance sampling. This idea has been extended to
> the o↵-policy case to produce stable and more eﬃcient methods by Munos, Stepleton,
> Harutyunyan, and Bellemare (2016) and by Mahmood, Yu and Sutton (2017).
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b06 · lines 1445–1450 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> Another, complementary strategy is to allow the target policy to be determined in
> part by the behavior policy, in such a way that it never can be so di↵erent from it to
> create large importance sampling ratios. For example, the target policy can be deﬁned by
> reference to the behavior policy, as in the “recognizers” proposed by Precup et al. (2006).
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b08 · lines 1461–1468 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> O↵-policy learning is a tempting challenge, testing our ingenuity in designing stable and
> eﬃcient learning algorithms. Tabular Q-learning makes o↵-policy learning seem easy,
> and it has natural generalizations to Expected Sarsa and to the Tree Backup algorithm.
> But as we have seen in this chapter, the extension of these ideas to signiﬁcant function
> approximation, even linear function approximation, involves new challenges and forces us
> to deepen our understanding of reinforcement learning algorithms.
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b09 · lines 1472–1480 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> Why go to such lengths? One reason to seek o↵-policy algorithms is to give ﬂexibility
> in dealing with the tradeo↵between exploration and exploitation. Another is to free
> behavior from learning, and avoid the tyranny of the target policy. TD learning appears
> to hold out the possibility of learning about multiple things in parallel, of using one
> stream of experience to solve many tasks simultaneously. We can certainly do this in
> special cases, just not in every case that we would like to or as eﬃciently as we would
> like to.
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b10 · lines 1484–1490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> In this chapter we divided the challenge of o↵-policy learning into two parts. The
> ﬁrst part, correcting the targets of learning for the behavior policy, is straightforwardly
> dealt with using the techniques devised earlier for the tabular case, albeit at the cost of
> increasing the variance of the updates and thereby slowing learning. High variance will
> probably always remains a challenge for o↵-policy learning.
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 306 · book page 284 · b11 · lines 1494–1498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=306|PDF page 306]]

> ````text
> The second part of the challenge of o↵-policy learning emerges as the instability
> of semi-gradient TD methods that involve bootstrapping. We seek powerful function
> approximation, o↵-policy learning, and the eﬃciency and ﬂexibility of bootstrapping
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b02 · lines 1514–1519 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> TD methods, but it is challenging to combine all three aspects of this deadly triad in
> one algorithm without introducing the potential for instability. There have been several
> attempts. The most popular has been to seek to perform true stochastic gradient descent
> (SGD) in the Bellman error (a.k.a. the Bellman residual). However, our analysis concludes
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b03 · lines 1523–1533 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> that this is not an appealing goal in many cases, and that anyway it is impossible to
> achieve with a learning algorithm—the gradient of the BE is not learnable from experience
> that reveals only feature vectors and not underlying states. Another approach, Gradient-
> TD methods, performs SGD in the projected Bellman error. The gradient of the PBE
> is learnable with O(d) complexity, but at the cost of a second parameter vector with a
> second step size. The newest family of methods, Emphatic-TD methods, reﬁne an old idea
> for reweighting updates, emphasizing some and de-emphasizing others. In this way they
> restore the special properties that make on-policy learning stable with computationally
> simple semi-gradient methods.
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b04 · lines 1537–1543 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> The whole area of o↵-policy learning is relatively new and unsettled. Which methods
> are best or even adequate is not yet clear. Are the complexities of the new methods
> introduced at the end of this chapter really necessary? Which of them can be combined
> e↵ectively with variance reduction methods? The potential for o↵-policy learning remains
> tantalizing, the best way to achieve it still a mystery.
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b06 · lines 1553–1557 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> 11.1
> The ﬁrst semi-gradient method was linear TD(λ) (Sutton, 1988). The name
> “semi-gradient” is more recent (Sutton, 2015a). Semi-gradient o↵-policy TD(0)
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b07 · lines 1561–1567 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> with general importance-sampling ratio may not have been explicitly stated until
> Sutton, Mahmood, and White (2016), but the action-value forms were introduced
> by Precup, Sutton, and Singh (2000), who also did eligibility trace forms of these
> algorithms (see Chapter 12). Their continuing, undiscounted forms have not
> been signiﬁcantly explored. The n-step forms given here are new.
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b08 · lines 1571–1582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> 11.2
> The earliest w-to-2w example was given by Tsitsiklis and Van Roy (1996), who
> also introduced the speciﬁc counterexample in the box on page 263. Baird’s
> counterexample is due to Baird (1995), though the version we present here is
> slightly modiﬁed. Averaging methods for function approximation were developed
> by Gordon (1995, 1996b). Other examples of instability with o↵-policy DP
> methods and more complex methods of function approximation are given by
> Boyan and Moore (1995). Bradtke (1993) gives an example in which Q-learning
> using linear function approximation in a linear quadratic regulation problem
> converges to a destabilizing policy.
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b09 · lines 1586–1591 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> 11.3
> The deadly triad was ﬁrst identiﬁed by Sutton (1995b) and thoroughly analyzed
> by Tsitsiklis and Van Roy (1997). The name “deadly triad” is due to Sutton
> (2015a).
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 307 · book page 285 · b10 · lines 1595–1599 · [[AI Engineer - Attachments/RLbook2020.pdf#page=307|PDF page 307]]

> ````text
> 11.4
> This kind of linear analysis was pioneered by Tsitsiklis and Van Roy (1996; 1997),
> including the dynamic programming operator. Diagrams like Figure 11.3 were
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 308 · book page 286 · b02 · lines 1614–1616 · [[AI Engineer - Attachments/RLbook2020.pdf#page=308|PDF page 308]]

> ````text
> introduced by Lagoudakis and Parr (2003).
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 308 · book page 286 · b03 · lines 1620–1622 · [[AI Engineer - Attachments/RLbook2020.pdf#page=308|PDF page 308]]

> ````text
> What we have called the Bellman operator, and denoted B⇡, is more commonly
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 308 · book page 286 · b04 · lines 1626–1630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=308|PDF page 308]]

> ````text
> denoted T ⇡and called a “dynamic programming operator,” while a generalized
> form, denoted T (λ), is called the “TD(λ) operator” (Tsitsiklis and Van Roy, 1996,
> 1997).
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 308 · book page 286 · b05 · lines 1634–1640 · [[AI Engineer - Attachments/RLbook2020.pdf#page=308|PDF page 308]]

> ````text
> 11.5
> The BE was ﬁrst proposed as an objective function for dynamic programming by
> Schweitzer and Seidmann (1985). Baird (1995, 1999) extended it to TD learning
> based on stochastic gradient descent. In the literature, BE minimization is often
> referred to as Bellman residual minimization.
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 308 · book page 286 · b06 · lines 1644–1647 · [[AI Engineer - Attachments/RLbook2020.pdf#page=308|PDF page 308]]

> ````text
> The earliest A-split example is due to Dayan (1992). The two forms given here
> were introduced by Sutton et al. (2009a).
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 308 · book page 286 · b08 · lines 1658–1671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=308|PDF page 308]]

> ````text
> 11.7
> Gradient-TD methods were introduced by Sutton, Szepesv´ari, and Maei (2009b).
> The methods highlighted in this section were introduced by Sutton et al. (2009a)
> and Mahmood et al. (2014).
> A major extension to proximal TD methods
> was developed by Mahadevan et al.
> (2014).
> The most sensitive empirical
> investigations to date of Gradient-TD and related methods are given by Geist
> and Scherrer (2014), Dann, Neumann, and Peters (2014), White (2015), and
> Ghiassian, Patterson, White, Sutton, and White (2018). Recent developments in
> the theory of Gradient-TD methods are presented by Yu (2017).
> ````

### Evidence r243

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued|Source note]] · PDF page 308 · book page 286 · b09 · lines 1675–1681 · [[AI Engineer - Attachments/RLbook2020.pdf#page=308|PDF page 308]]

> ````text
> 11.8
> Emphatic-TD methods were introduced by Sutton, Mahmood, and White (2016).
> Full convergence proofs and other theory were later established by Yu (2015;
> 2016; Yu, Mahmood, and Sutton, 2017), Hallak, Tamar, and Mannor (2015), and
> Hallak, Tamar, Munos, and Mannor (2016).
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch11-cont",
  "raw": "Sutton and Barto — RLbook — CH11-CONT Off-policy Methods with Approximation continued.md",
  "title": "Sutton and Barto · Off-policy Methods with Approximation continued (PDF 301–308)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 301,
    "last": 308
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rl-gradient-td-auxiliary-weights": [
      "Gradient-TD correction weights",
      "concept",
      "A second learned vector approximating the inverse feature second moment multiplied by the expected TD update."
    ],
    "gtd2": [
      "GTD2",
      "method",
      "A linear-complexity Gradient-TD method using a second weight vector to approximate the projected Bellman error gradient."
    ],
    "tdc": [
      "TD with gradient correction",
      "method",
      "TDC, also called GTD(0), updates the value weights with a semi-gradient TD term plus a secondary-weight correction."
    ],
    "rl-two-time-scale-cascade": [
      "Two-time-scale Gradient-TD cascade",
      "process",
      "Learn the correction weights on a faster time scale than the primary value weights."
    ],
    "emphatic-td": [
      "Emphatic TD",
      "method",
      "Reweights updates according to interest and the target policy's expected follow-on visits."
    ],
    "rl-follow-on-emphasis": [
      "Follow-on emphasis",
      "concept",
      "The sum of current interest and decayed emphasis inherited from earlier states through importance ratios."
    ],
    "rl-tdc-baird-evaluation": [
      "TDC on Baird's counterexample",
      "experiment",
      "A typical sampled run and the expected update iteration on Baird's counterexample."
    ],
    "rl-emphatic-baird-evaluation": [
      "Emphatic TD on Baird's counterexample",
      "experiment",
      "The expected weight trajectory and value error for one-step Emphatic TD on Baird's counterexample."
    ],
    "rl-hybrid-gradient-td": [
      "Hybrid TD correction",
      "method",
      "Uses stronger gradient corrections where behavior and target policies diverge."
    ],
    "rl-td-lambda-operator": [
      "TD(λ) operator",
      "concept",
      "A trace-weighted generalization of a fixed-policy dynamic programming operator."
    ],
    "rl-offpolicy-update-matrix": [
      "Off-policy TD matrix footnote",
      "artifact",
      "The expression printed in footnote four of the off-policy approximation chapter."
    ]
  },
  "claims": [
    [
      "rlbook-approximation-offpolicy",
      "contains",
      "gtd2",
      "description",
      [
        "r02",
        "r65",
        "r66"
      ]
    ],
    [
      "gtd2",
      "subtype_of",
      "gradient-td",
      "definition",
      [
        "r15",
        "r65",
        "r66"
      ]
    ],
    [
      "gtd2",
      "uses",
      "rl-gradient-td-auxiliary-weights",
      "definition",
      [
        "r14",
        "r15",
        "r21",
        "r31",
        "r32"
      ]
    ],
    [
      "gtd2",
      "has_constraint",
      {
        "value": "O(d) work per step and O(d) storage",
        "datatype": "text"
      },
      "description",
      [
        "r14",
        "r31",
        "r65",
        "r66"
      ],
      {
        "condition": "Evaluate the inner product first. d is the number of value weights."
      }
    ],
    [
      "tdc",
      "subtype_of",
      "gradient-td",
      "definition",
      [
        "r67",
        "r141",
        "r142"
      ]
    ],
    [
      "tdc",
      "uses",
      "rl-gradient-td-auxiliary-weights",
      "definition",
      [
        "r15",
        "r125",
        "r127",
        "r169"
      ]
    ],
    [
      "tdc",
      "uses",
      "rl-two-time-scale-cascade",
      "description",
      [
        "r169",
        "r170"
      ]
    ],
    [
      "gtd2",
      "uses",
      "rl-two-time-scale-cascade",
      "description",
      [
        "r169",
        "r170"
      ]
    ],
    [
      "rl-two-time-scale-cascade",
      "depends_on",
      "rl-gradient-td-auxiliary-weights",
      "description",
      [
        "r169",
        "r170"
      ],
      {
        "condition": "In a two-time-scale proof, the secondary weights learn faster, so the primary update treats them as approximately converged."
      }
    ],
    [
      "rl-tdc-baird-evaluation",
      "evaluates",
      "tdc",
      "observation",
      [
        "r143",
        "r164",
        "r165",
        "r167",
        "r168"
      ],
      {
        "step_sizes": "α = 0.005, β = 0.05",
        "observation": "PBE falls to zero well before value error; the sampled plot and expected updates use different horizontal units."
      }
    ],
    [
      "rl-tdc-baird-evaluation",
      "runs_in",
      "baird-counterexample",
      "observation",
      [
        "r164"
      ]
    ],
    [
      "emphatic-td",
      "addresses",
      "rl-offpolicy-distribution-mismatch",
      "description",
      [
        "r173",
        "r174",
        "r183",
        "r184",
        "r185"
      ]
    ],
    [
      "emphatic-td",
      "uses",
      "rl-follow-on-emphasis",
      "definition",
      [
        "r186",
        "r187",
        "r188",
        "r189",
        "r190"
      ]
    ],
    [
      "rl-follow-on-emphasis",
      "uses",
      "rl-interest-and-emphasis",
      "definition",
      [
        "r185",
        "r189",
        "r190"
      ],
      {
        "condition": "Initialize M₋₁=0 and allow arbitrary interest Iₜ."
      }
    ],
    [
      "rl-emphatic-baird-evaluation",
      "evaluates",
      "emphatic-td",
      "observation",
      [
        "r190",
        "r205"
      ],
      {
        "condition": "Expected updates, constant interest of one, α = 0.03",
        "outcome": "Expected value error converges to zero. Sampled runs were omitted because of very high variance in this counterexample."
      }
    ],
    [
      "rl-emphatic-baird-evaluation",
      "runs_in",
      "baird-counterexample",
      "observation",
      [
        "r190",
        "r205"
      ]
    ],
    [
      "off-policy-rl",
      "warns_about",
      "rl-importance-weight-variance",
      "description",
      [
        "r207",
        "r208",
        "r210",
        "r213",
        "r214",
        "r215",
        "r216",
        "r217"
      ],
      {
        "scope": "Products of ratios can have high variance even with unit expectation. Averaging, control variates and normalization are approaches discussed."
      }
    ],
    [
      "rl-pbe-gradient",
      "has_value",
      {
        "value": "∇PBE(w) = 2 E[ρₜ(γxₜ₊₁−xₜ)xₜᵀ] E[xₜxₜᵀ]⁻¹ E[ρₜδₜxₜ]",
        "datatype": "math"
      },
      "definition",
      [
        "r02",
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
        "r13"
      ],
      {
        "equation": "11.27",
        "condition": "Sampled left and right factors share xₜ₊₁ and cannot naively be multiplied into an unbiased estimate."
      }
    ],
    [
      "rl-gradient-td-auxiliary-weights",
      "has_value",
      {
        "value": "v ≈ E[xₜxₜᵀ]⁻¹ E[ρₜδₜxₜ]",
        "datatype": "math"
      },
      "definition",
      [
        "r15",
        "r16",
        "r17",
        "r18",
        "r19",
        "r20",
        "r21"
      ],
      {
        "equation": "11.28"
      }
    ],
    [
      "rl-gradient-td-auxiliary-weights",
      "has_value",
      {
        "value": "vₜ₊₁ = vₜ + βρₜ(δₜ−vₜᵀxₜ)xₜ",
        "datatype": "math"
      },
      "definition",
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
        "r31"
      ],
      {
        "constraint": "β > 0"
      }
    ],
    [
      "gtd2",
      "has_value",
      {
        "value": "wₜ₊₁ = wₜ + αρₜ(xₜ−γxₜ₊₁)(xₜᵀvₜ)",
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
        "r65",
        "r66"
      ],
      {
        "derivation": "Equation 11.29 followed by sampling"
      }
    ],
    [
      "tdc",
      "has_value",
      {
        "value": "wₜ₊₁ = wₜ + αρₜ[δₜxₜ−γxₜ₊₁(xₜᵀvₜ)]",
        "datatype": "math"
      },
      "definition",
      [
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
        "r142"
      ],
      {
        "complexity": "O(d) with the inner product evaluated first"
      }
    ],
    [
      "emphatic-td",
      "has_value",
      {
        "value": "δₜ = Rₜ₊₁ + γv̂(Sₜ₊₁,wₜ) − v̂(Sₜ,wₜ); wₜ₊₁ = wₜ + αMₜρₜδₜ∇v̂(Sₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r186",
        "r187",
        "r188",
        "r189",
        "r190"
      ],
      {
        "scope": "One-step episodic state prediction"
      }
    ],
    [
      "rl-follow-on-emphasis",
      "has_value",
      {
        "value": "Mₜ = γρₜ₋₁Mₜ₋₁ + Iₜ",
        "datatype": "math"
      },
      "definition",
      [
        "r188",
        "r189",
        "r190"
      ],
      {
        "scope": "One-step Emphatic TD"
      }
    ],
    [
      "rl-hybrid-gradient-td",
      "uses",
      "gradient-td",
      "description",
      [
        "r169",
        "r170",
        "r171"
      ],
      {
        "scope": "Gradient-TD-like when target and behavior differ; semi-gradient-like on agreement."
      }
    ],
    [
      "gtd2",
      "has_constraint",
      {
        "value": "For the cited two-time-scale proof, the primary to secondary step-size ratio α/β tends to zero.",
        "datatype": "text"
      },
      "description",
      [
        "r169",
        "r170"
      ],
      {
        "constraint": "α/β tends to zero in the described asymptotic analysis."
      }
    ],
    [
      "rl-emphatic-baird-evaluation",
      "evaluates",
      "emphatic-td",
      "observation",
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
        "r211"
      ],
      {
        "metric": "Expected root value error and expected parameter trajectory versus sweeps."
      }
    ],
    [
      "rl-offpolicy-update-matrix",
      "uses",
      "rl-offpolicy-distribution-mismatch",
      "description",
      [
        "r173",
        "r174",
        "r175",
        "r176",
        "r177",
        "r178",
        "r179",
        "r180"
      ],
      {
        "scope": "The state input to the expectation is drawn from behavior, while the conditional next-state feature depends on a target-policy action."
      }
    ],
    [
      "off-policy-rl",
      "supports",
      "rl-auxiliary-task",
      "description",
      [
        "r219",
        "r220",
        "r221"
      ],
      {
        "motivation": "Use experience from a single behavior policy to learn many target policies or predictions while separating exploration from each target."
      }
    ],
    [
      "rl-deadly-triad",
      "warns_about",
      "off-policy-semi-gradient-td",
      "description",
      [
        "r222",
        "r225",
        "r226"
      ],
      {
        "contrast": "Projected Bellman error can be optimized with auxiliary Gradient-TD weights. Emphasis instead reweights state updates."
      }
    ],
    [
      "rlbook-approximation-offpolicy",
      "warns_about",
      "rl-importance-weight-variance",
      "description",
      [
        "r209",
        "r227"
      ],
      {
        "status_as_of_the_text": "Relative merits of competing methods and combinations with variance reduction remain open."
      }
    ],
    [
      "td-lambda",
      "subtype_of",
      "semi-gradient-td",
      "reported",
      [
        "r229",
        "r230"
      ],
      {
        "history": "The first semi-gradient example was linear TD(λ), Sutton 1988; the book distinguishes subsequent action-value importance-sampling forms attributed to Precup, Sutton and Singh 2000."
      }
    ],
    [
      "rl-weight-expansion-counterexample",
      "has_value",
      {
        "value": "Tsitsiklis and Van Roy, 1996",
        "datatype": "text"
      },
      "reported",
      [
        "r231"
      ],
      {
        "scope": "The first w-to-2w example known to the authors; the Baird variant is separately traced to Baird 1995."
      }
    ],
    [
      "rl-deadly-triad",
      "has_value",
      {
        "value": "Sutton 1995b and 2015a; Tsitsiklis and Van Roy 1997",
        "datatype": "text"
      },
      "reported",
      [
        "r232"
      ],
      {
        "history": "Initial identification, later naming, and linear analysis respectively."
      }
    ],
    [
      "rl-td-lambda-operator",
      "uses",
      "rl-bellman-operator",
      "reported",
      [
        "r233",
        "r236",
        "r237",
        "r238"
      ],
      {
        "notation": "The book's B_π is commonly T_π; its λ generalization is T^(λ)."
      }
    ],
    [
      "rl-mean-square-bellman-error",
      "has_value",
      {
        "value": "Bellman residual minimization",
        "datatype": "text"
      },
      "reported",
      [
        "r239"
      ],
      {
        "history": "Schweitzer and Seidmann proposed the objective for dynamic programming in 1985; Baird extended it with stochastic gradients."
      }
    ],
    [
      "rlbook-a-split",
      "has_value",
      {
        "value": "Dayan 1992; Sutton et al. 2009a",
        "datatype": "text"
      },
      "reported",
      [
        "r240"
      ],
      {
        "scope": "Earliest example and the two textbook forms respectively."
      }
    ],
    [
      "gradient-td",
      "has_value",
      {
        "value": "Sutton, Szepesvári and Maei 2009b",
        "datatype": "text"
      },
      "reported",
      [
        "r242"
      ],
      {
        "developments": "The textbook highlights Sutton et al. 2009a and Mahmood et al. 2014 and notes proximal TD extensions by Mahadevan et al. 2014."
      }
    ],
    [
      "emphatic-td",
      "has_value",
      {
        "value": "Sutton, Mahmood and White 2016",
        "datatype": "text"
      },
      "reported",
      [
        "r243"
      ],
      {
        "convergence_references": "Yu (2015, 2016), Yu et al. (2017), Hallak et al. (2015, 2016)."
      }
    ],
    [
      "rl-tdc-baird-evaluation",
      "has_metric",
      "rl-mean-square-projected-bellman-error",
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
        "r165"
      ],
      {
        "figure": "11.5",
        "axes": "One sampled trajectory in steps and one expected trajectory in sweeps; both show √VE, √PBE and plotted weight components."
      }
    ],
    [
      "rl-offpolicy-update-matrix",
      "has_value",
      {
        "value": "A=E_{s∼b}[x(s) E[x(Sₜ₊₁)ᵀ ∣ Sₜ=s,Aₜ∼π]]",
        "datatype": "math"
      },
      "definition",
      [
        "r175",
        "r176",
        "r177",
        "r178",
        "r179",
        "r180"
      ],
      {
        "scope": "Expression as printed in footnote four."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r63": [
      "metadata",
      "Visually reviewed typographic rule and equation rendering are retained in the original page."
    ],
    "r64": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r166": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r172": [
      "navigation",
      "Section heading introducing Emphatic TD."
    ],
    "r181": [
      "metadata",
      "The rendered page graphics comprise page and footnote rules and mathematical strokes covered by the stated formula."
    ],
    "r182": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r191": [
      "metadata",
      "Visually reviewed typographic rule and equation rendering are retained in the original page."
    ],
    "r192": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r206": [
      "navigation",
      "Section heading introducing variance reduction."
    ],
    "r212": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r218": [
      "navigation",
      "Chapter summary heading."
    ],
    "r223": [
      "metadata",
      "The PDF graphics layer contains only the top running-header rule."
    ],
    "r224": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r228": [
      "navigation",
      "Heading introducing the historical notes and bibliography."
    ],
    "r234": [
      "metadata",
      "The rendered page graphics comprise the running rule and overbars on error notation."
    ],
    "r235": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r241": [
      "metadata",
      "Publication note identifying section 11.6 as new to the second edition."
    ],
    "r244": [
      "metadata",
      "The rendered page graphics comprise the running rule and overbars on error notation."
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
  "raw_sha256": "f5d826a1bb327183e4782adda06137c0bbf959c75321b31bc03c96df7549764d",
  "summary_sha256": "392d4803e1bd9a05faa6ec591695789b4374fd817c36b26fbbe0bec49a0a0c3f"
}
-->
