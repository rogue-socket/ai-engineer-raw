---
type: kg-source
kg_id: sutton-barto-rlbook-ch09
document_key: "pdf:2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6"
raw_sha256: e78a9d1cac8c63bf95e3b9ed87d6db7ae0d9bc905329487d06d30f8fd002dbad
summary_sha256: 568988f337c9620c4cc7cc7148848b65e1f0267e049bbf18a27197f0edc45b83
source_kind: book
tags: ["kg/source", "source/book", "topic/reinforcement-learning", "topic/rl-function-approximation", "topic/value-estimation"]
source_url: null
published: "2018"
---
# Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Raw note]] · [[AI Engineer - Structured/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Structured note]]

[[AI Engineer - Attachments/RLbook2020.pdf#page=217|PDF pages 217–264]]

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/sutton-barto-rlbook|Reinforcement Learning: An Introduction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-prediction|Sutton and Barto Chapter 9 on approximate prediction]] · description · [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-8094fcc71212
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-prediction|Sutton and Barto Chapter 9 on approximate prediction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · definition · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r16|r16]] [[#Evidence r17|r17]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r748|r748]] [[#Evidence r749|r749]] ^a-7102e6653529
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] · description · [[#Evidence r23|r23]] [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r34|r34]] [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r54|r54]] ^a-b52f076d7608
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] · definition · [[#Evidence r25|r25]] [[#Evidence r51|r51]] [[#Evidence r147|r147]] ^a-3f7840cfa769
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] **has value** VE(w) = Σ_s μ(s)[vπ(s) − v̂(s,w)]² · definition · scope = Prediction objective for chosen μ; the authors discuss when it is useful for policy improvement. · [[#Evidence r25|r25]] [[#Evidence r34|r34]] ^a-b7cf419fc0b0
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-monte-carlo|Gradient Monte Carlo prediction]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/monte-carlo-rl|Monte Carlo reinforcement learning]] · description · [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r74|r74]] [[#Evidence r89|r89]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] ^a-03e6cc3e399c
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal-difference-learning|Temporal-difference learning]] · definition · [[#Evidence r56|r56]] [[#Evidence r113|r113]] [[#Evidence r115|r115]] [[#Evidence r751|r751]] ^a-6ca7a0024a31
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **has value** w ← w + α[U − v̂(s,w)]∇_w v̂(s,w) · definition · condition = Semi-gradient when U uses an estimated value based on the same weights. · [[#Evidence r74|r74]] [[#Evidence r89|r89]] [[#Evidence r113|r113]] [[#Evidence r115|r115]] ^a-06c117d4d138
- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · [[#Evidence r148|r148]] [[#Evidence r149|r149]] [[#Evidence r158|r158]] ^a-8f41f9ff9408
- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **has value** v̂(s,w) = wᵀx(s) · definition · [[#Evidence r149|r149]] [[#Evidence r158|r158]] ^a-b97546327b9f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-aggregation|State aggregation]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] · definition · [[#Evidence r125|r125]] [[#Evidence r126|r126]] [[#Evidence r128|r128]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r260|r260]] ^a-e3996118e71f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-aggregation|State aggregation]] · illustration · [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r260|r260]] [[#Evidence r288|r288]] ^a-8e2c3b5d70ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · scope = Linear on-policy TD(0) with its regularity conditions. The required state-update distribution matters. · [[#Evidence r167|r167]] [[#Evidence r168|r168]] [[#Evidence r200|r200]] [[#Evidence r205|r205]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r250|r250]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] ^a-bd96d1452a2a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] **has value** w_TD = A⁻¹b when A is invertible · definition · [[#Evidence r200|r200]] [[#Evidence r205|r205]] ^a-adb9430327c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · description · [[#Evidence r291|r291]] [[#Evidence r292|r292]] [[#Evidence r294|r294]] ^a-858585d18de0
- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] · description · [[#Evidence r306|r306]] [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r310|r310]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r322|r322]] ^a-d44b89d3f1cf
- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] · description · [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r383|r383]] [[#Evidence r395|r395]] [[#Evidence r398|r398]] [[#Evidence r435|r435]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] ^a-0c4257930596
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] · reported · [[#Evidence r445|r445]] [[#Evidence r455|r455]] ^a-cede436b566a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] · reported · [[#Evidence r445|r445]] [[#Evidence r455|r455]] ^a-c7acacb6fb15
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · [[#Evidence r461|r461]] [[#Evidence r463|r463]] [[#Evidence r465|r465]] [[#Evidence r468|r468]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] [[#Evidence r473|r473]] [[#Evidence r490|r490]] ^a-2b8805d3b30d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] · definition · [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r505|r505]] [[#Evidence r522|r522]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r534|r534]] [[#Evidence r538|r538]] [[#Evidence r540|r540]] [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] [[#Evidence r550|r550]] [[#Evidence r551|r551]] [[#Evidence r553|r553]] ^a-31af38cbdb44
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-radial-basis-functions|Radial basis function features]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · [[#Evidence r568|r568]] [[#Evidence r571|r571]] [[#Evidence r572|r572]] ^a-e673a4697e8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-step-size|Feature-dependent step size]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] · description · [[#Evidence r573|r573]] [[#Evidence r574|r574]] [[#Evidence r580|r580]] [[#Evidence r587|r587]] ^a-049dd256fff6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · description · [[#Evidence r598|r598]] [[#Evidence r603|r603]] [[#Evidence r605|r605]] [[#Evidence r606|r606]] [[#Evidence r607|r607]] [[#Evidence r610|r610]] [[#Evidence r611|r611]] [[#Evidence r612|r612]] [[#Evidence r617|r617]] [[#Evidence r618|r618]] [[#Evidence r619|r619]] [[#Evidence r625|r625]] [[#Evidence r626|r626]] [[#Evidence r627|r627]] [[#Evidence r628|r628]] [[#Evidence r629|r629]] [[#Evidence r632|r632]] [[#Evidence r633|r633]] [[#Evidence r634|r634]] ^a-a3b44db3ec02
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-least-squares-td|Least-squares TD]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · tradeoff = More data-efficient use of samples with higher per-step calculation cost. · [[#Evidence r635|r635]] [[#Evidence r655|r655]] [[#Evidence r658|r658]] [[#Evidence r659|r659]] ^a-0e7a31cb66d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-memory-based-approximation|Memory-based function approximation]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] · description · [[#Evidence r691|r691]] [[#Evidence r692|r692]] [[#Evidence r693|r693]] [[#Evidence r694|r694]] [[#Evidence r697|r697]] [[#Evidence r698|r698]] [[#Evidence r699|r699]] [[#Evidence r704|r704]] [[#Evidence r705|r705]] ^a-0a01713742e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-kernel-approximation|Kernel-based function approximation]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-memory-based-approximation|Memory-based function approximation]] · description · [[#Evidence r706|r706]] [[#Evidence r707|r707]] [[#Evidence r716|r716]] [[#Evidence r717|r717]] [[#Evidence r718|r718]] ^a-cf178a732226
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-interest-and-emphasis|Interest and emphasis in prediction]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] · description · effect = Change how experience contributes to prediction, not the actual trajectories generated by the behavior. · [[#Evidence r725|r725]] [[#Evidence r726|r726]] [[#Evidence r727|r727]] [[#Evidence r728|r728]] [[#Evidence r735|r735]] [[#Evidence r736|r736]] [[#Evidence r742|r742]] [[#Evidence r743|r743]] [[#Evidence r744|r744]] ^a-ceee9ef5dcc3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-prediction|Sutton and Barto Chapter 9 on approximate prediction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-coarse-coding-experiment|Coarse coding receptive-field comparison]] · illustration · [[#Evidence r473|r473]] ^a-e8a76b07dd1a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-coarse-coding-experiment|Coarse coding receptive-field comparison]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] · observation · dependent variable = Learned fit to a one-dimensional square wave · independent variable = Receptive-field size · [[#Evidence r473|r473]] ^a-ee38b4b2f116
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-episode-occupancy|Episodic state occupancy]] · definition · source = Initial state distribution plus incoming transition flows · discounting = Treat γ as survival probability when shaping the discounted occupancy. · [[#Evidence r37|r37]] [[#Evidence r45|r45]] [[#Evidence r48|r48]] ^a-6694656d7c3e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-monte-carlo|Gradient Monte Carlo prediction]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-return|Return]] · definition · target = An unbiased noisy sample of vπ, with updates taking small steps toward fitting the overall distribution rather than fully fitting one sample. · [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r100|r100]] ^a-e400d4f29666
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-bootstrap|Bootstrapping in reinforcement learning]] · description · limitation = The target depends on current weights, but the update omits its derivative. Linear on-policy convergence is a separate result from true SGD. · [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r169|r169]] ^a-2a5f1c14aeb8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-td|n-step semi-gradient TD]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-n-step-return|n-step return]] · definition · [[#Evidence r296|r296]] ^a-acc56a4cca5d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-td|n-step semi-gradient TD]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] · definition · [[#Evidence r296|r296]] ^a-b181431786c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · illustration · example = (1, s₁, s₂, s₁s₂) includes an intercept and a pairwise interaction · cost = The number of features grows exponentially in state dimension for the full fixed per-dimension degree family. · [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r323|r323]] ^a-f8efe8783bcc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · definition · domain = Normalize state coordinates to [0,1]. A multivariate cosine feature is associated with an integer coefficient vector. · [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r385|r385]] [[#Evidence r436|r436]] ^a-9df5c58d9212
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-coarse-coding-experiment|Coarse coding receptive-field comparison]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · observation · finding = Wide receptive fields produced wider generalization early in learning; same feature density across the three interval sizes. · [[#Evidence r466|r466]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] ^a-4ce47a57f5f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-generalization|Generalization across states]] · description · mechanism = Each offset tiling contributes one active feature. Generalization depends on tiles shared and can vary with offsets. · [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r526|r526]] ^a-a0c8a1605044
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-radial-basis-functions|Radial basis function features]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] · description · generalization = Continuous activation in [0,1], often Gaussian in distance to a feature center. · [[#Evidence r557|r557]] [[#Evidence r564|r564]] ^a-32cebe99cbdf
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-step-size|Feature-dependent step size]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] · illustration · example = 56 independent stripe tilings and 42 pairwise tilings give 98 active features. A target time constant of about 10 examples motivates α approximately 1/(10×98). · [[#Evidence r575|r575]] [[#Evidence r576|r576]] [[#Evidence r577|r577]] [[#Evidence r589|r589]] [[#Evidence r592|r592]] ^a-3f4529482a00
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-gammon|TD-Gammon]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] · reported · implementation = Multilayer neural network and TD(λ). · [[#Evidence r784|r784]] [[#Evidence r785|r785]] [[#Evidence r786|r786]] [[#Evidence r787|r787]] ^a-3d07afa505ff
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] **has value** Large state spaces require the learned estimate to generalize from visited states. A shared parameter vector can approximate a value function and couple estimates across states, introducing an approximation and stability problem even when the task dynamics remain unchanged. · description · section = Part II introduction and 9.1 · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] ^a-8bc5a6c1265a
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-approximation-objective|Mean square value error]] **has value** VE(w) = Σₛ μ(s)[vπ(s)−v̂(s,w)]², μ(s)≥0, Σₛμ(s)=1 · definition · equation = 9.1 · meaning = Weights encode state importance. Root VE is in units of the value estimate. · [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence r33|r33]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] ^a-d7c81fa9890a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-episode-occupancy|Episodic state occupancy]] **has value** η(s)=h(s)+Σₛ̄η(s̄)Σₐπ(a∣s̄)p(s∣s̄,a); μ(s)=η(s)/Σₛ′η(s′) · definition · equations = 9.2–9.3 · definitions = h is the start distribution and η is expected visits per episode. · discount = Multiply the inflow term by γ to treat discount as termination. · [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r47|r47]] [[#Evidence r48|r48]] [[#Evidence r49|r49]] ^a-a99c93b2dcd7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-on-policy-state-distribution|On-policy state distribution]] **has value** Use stationary occupancy in continuing tasks and normalized expected visits in episodic tasks. Discounting can recast occupancy with stochastic termination. Mean squared value error specifies the ideal global minimum, though many methods guarantee only a local optimum or a bounded error. · description · section = 9.2 · [[#Evidence r51|r51]] [[#Evidence r52|r52]] [[#Evidence r53|r53]] [[#Evidence r54|r54]] [[#Evidence r55|r55]] [[#Evidence r60|r60]] ^a-f2b38964d5c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/value-function-approximation|Value function approximation]] **has value** wₜ₊₁=wₜ−(α/2)∇[vπ(Sₜ)−v̂(Sₜ,wₜ)]²=wₜ+α[vπ(Sₜ)−v̂(Sₜ,wₜ)]∇v̂(Sₜ,wₜ) · definition · equations = 9.4–9.6 · notation = The gradient is the column vector of partial derivatives by parameter. · [[#Evidence r57|r57]] [[#Evidence r58|r58]] [[#Evidence r59|r59]] [[#Evidence r62|r62]] [[#Evidence r63|r63]] [[#Evidence r64|r64]] [[#Evidence r65|r65]] [[#Evidence r66|r66]] [[#Evidence r67|r67]] [[#Evidence r68|r68]] [[#Evidence r69|r69]] [[#Evidence r70|r70]] [[#Evidence r71|r71]] [[#Evidence r72|r72]] [[#Evidence r73|r73]] [[#Evidence r74|r74]] [[#Evidence r75|r75]] [[#Evidence r76|r76]] [[#Evidence r77|r77]] [[#Evidence r78|r78]] [[#Evidence r79|r79]] [[#Evidence r80|r80]] [[#Evidence r81|r81]] [[#Evidence r82|r82]] [[#Evidence r83|r83]] [[#Evidence r84|r84]] [[#Evidence r85|r85]] [[#Evidence r86|r86]] [[#Evidence r87|r87]] ^a-bc4d70e3c5c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-monte-carlo|Gradient Monte Carlo prediction]] **has value** w ← w+α[Gₜ−v̂(Sₜ,w)]∇v̂(Sₜ,w) · definition · equation = 9.7 · listing = Gradient Monte Carlo · condition = Episode return is unbiased for the value and supports the SGD convergence argument. · [[#Evidence r89|r89]] [[#Evidence r90|r90]] [[#Evidence r91|r91]] [[#Evidence r92|r92]] [[#Evidence r93|r93]] [[#Evidence r94|r94]] [[#Evidence r95|r95]] [[#Evidence r96|r96]] [[#Evidence r97|r97]] [[#Evidence r98|r98]] [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] [[#Evidence r102|r102]] [[#Evidence r103|r103]] [[#Evidence r104|r104]] [[#Evidence r105|r105]] [[#Evidence r106|r106]] [[#Evidence r107|r107]] [[#Evidence r111|r111]] ^a-e551be0a6b8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/semi-gradient-td|Semi-gradient TD]] **has value** A bootstrapped target also depends on weights. Differentiate only the current estimate and treat the target as fixed. The tabular-style TD loop uses the sampled reward and successor, with terminal estimate zero, for continual online learning. · description · listing = Semi-gradient TD(0) · [[#Evidence r108|r108]] [[#Evidence r109|r109]] [[#Evidence r110|r110]] [[#Evidence r113|r113]] [[#Evidence r114|r114]] [[#Evidence r115|r115]] [[#Evidence r116|r116]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] [[#Evidence r120|r120]] [[#Evidence r121|r121]] [[#Evidence r122|r122]] [[#Evidence r123|r123]] [[#Evidence r124|r124]] [[#Evidence r125|r125]] [[#Evidence r129|r129]] ^a-7e33b11723d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] **has value** The 1,000-state walk starts at 500 and samples uniformly from offsets −100 through −1 and +1 through +100. Offsets crossing an edge terminate with reward −1 on the left and +1 on the right. Other rewards are zero. Gradient Monte Carlo with ten groups of 100 states learns a constant within each group after 100,000 episodes at α=.00002. The start receives 1.37% of visits and either extreme roughly .0147%, so occupancy pulls edge-group estimates toward their more frequently visited members. · illustration · example = 9.1 · figure = 9.1 · [[#Evidence r126|r126]] [[#Evidence r127|r127]] [[#Evidence r128|r128]] [[#Evidence r131|r131]] [[#Evidence r132|r132]] [[#Evidence r133|r133]] [[#Evidence r134|r134]] [[#Evidence r135|r135]] [[#Evidence r136|r136]] [[#Evidence r137|r137]] [[#Evidence r138|r138]] [[#Evidence r139|r139]] [[#Evidence r140|r140]] [[#Evidence r141|r141]] [[#Evidence r142|r142]] [[#Evidence r143|r143]] [[#Evidence r144|r144]] [[#Evidence r145|r145]] [[#Evidence r146|r146]] [[#Evidence r147|r147]] [[#Evidence r150|r150]] ^a-5bf2aa9c6601
- [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] **has value** v̂(s,w)=wᵀx(s)=Σᵢwᵢxᵢ(s); ∇v̂(s,w)=x(s); wₜ₊₁=wₜ+α[Uₜ−v̂(Sₜ,wₜ)]x(Sₜ) · definition · equation = 9.8 and linear SGD · property = A linear model has a quadratic prediction loss, and any local minimum is global. · [[#Evidence r149|r149]] [[#Evidence r152|r152]] [[#Evidence r153|r153]] [[#Evidence r154|r154]] [[#Evidence r155|r155]] [[#Evidence r156|r156]] [[#Evidence r157|r157]] [[#Evidence r158|r158]] [[#Evidence r159|r159]] [[#Evidence r160|r160]] [[#Evidence r161|r161]] [[#Evidence r162|r162]] [[#Evidence r163|r163]] [[#Evidence r164|r164]] [[#Evidence r165|r165]] [[#Evidence r166|r166]] [[#Evidence r167|r167]] [[#Evidence r168|r168]] ^a-bb0e5f7cff18
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] **has value** wₜ₊₁=wₜ+α[Rₜ₊₁+γwₜᵀxₜ₊₁−wₜᵀxₜ]xₜ; E[wₜ₊₁∣wₜ]=wₜ+α(b−Awₜ); b=E[Rₜ₊₁xₜ], A=E[xₜ(xₜ−γxₜ₊₁)ᵀ], w_TD=A⁻¹b · definition · equations = 9.9–9.12 · [[#Evidence r169|r169]] [[#Evidence r170|r170]] [[#Evidence r171|r171]] [[#Evidence r172|r172]] [[#Evidence r173|r173]] [[#Evidence r174|r174]] [[#Evidence r175|r175]] [[#Evidence r176|r176]] [[#Evidence r177|r177]] [[#Evidence r178|r178]] [[#Evidence r179|r179]] [[#Evidence r180|r180]] [[#Evidence r181|r181]] [[#Evidence r182|r182]] [[#Evidence r183|r183]] [[#Evidence r184|r184]] [[#Evidence r185|r185]] [[#Evidence r186|r186]] [[#Evidence r187|r187]] [[#Evidence r189|r189]] [[#Evidence r190|r190]] [[#Evidence r191|r191]] [[#Evidence r192|r192]] [[#Evidence r193|r193]] [[#Evidence r194|r194]] [[#Evidence r195|r195]] [[#Evidence r196|r196]] [[#Evidence r197|r197]] [[#Evidence r198|r198]] [[#Evidence r199|r199]] [[#Evidence r200|r200]] ^a-de93c355dccd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] **has value** E[wₜ₊₁∣wₜ]=(I−αA)wₜ+αb; A=XᵀD(I−γP)X; 1ᵀD(I−γP)=(1−γ)μᵀ · definition · equation = 9.13 and convergence proof · condition = Continuing on-policy discounted case with full-column-rank features and strictly positive stationary weights. · reason = Positive column and row sums with nonpositive off-diagonals give positive definiteness. Probability-one convergence also requires step-size and technical conditions. · [[#Evidence r201|r201]] [[#Evidence r202|r202]] [[#Evidence r203|r203]] [[#Evidence r204|r204]] [[#Evidence r205|r205]] [[#Evidence r206|r206]] [[#Evidence r207|r207]] [[#Evidence r208|r208]] [[#Evidence r209|r209]] [[#Evidence r210|r210]] [[#Evidence r211|r211]] [[#Evidence r212|r212]] [[#Evidence r213|r213]] [[#Evidence r214|r214]] [[#Evidence r215|r215]] [[#Evidence r216|r216]] [[#Evidence r217|r217]] [[#Evidence r218|r218]] [[#Evidence r219|r219]] [[#Evidence r220|r220]] [[#Evidence r221|r221]] [[#Evidence r222|r222]] [[#Evidence r223|r223]] [[#Evidence r224|r224]] [[#Evidence r225|r225]] [[#Evidence r226|r226]] [[#Evidence r227|r227]] [[#Evidence r228|r228]] [[#Evidence r229|r229]] [[#Evidence r230|r230]] [[#Evidence r231|r231]] [[#Evidence r232|r232]] [[#Evidence r233|r233]] [[#Evidence r234|r234]] [[#Evidence r235|r235]] [[#Evidence r236|r236]] [[#Evidence r237|r237]] [[#Evidence r238|r238]] [[#Evidence r239|r239]] [[#Evidence r240|r240]] [[#Evidence r241|r241]] [[#Evidence r242|r242]] [[#Evidence r244|r244]] [[#Evidence r245|r245]] [[#Evidence r246|r246]] [[#Evidence r247|r247]] [[#Evidence r248|r248]] [[#Evidence r249|r249]] [[#Evidence r250|r250]] [[#Evidence r254|r254]] ^a-1c0e3e77e45a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] **has value** VE(w_TD) ≤ min_w VE(w)/(1−γ) · definition · equation = 9.14 · condition = Continuing on-policy linear TD. Other standard settings use related bounds. · tradeoff = Bootstrapping reduces variance but the error factor can be large as γ approaches 1. · [[#Evidence r251|r251]] [[#Evidence r252|r252]] [[#Evidence r253|r253]] [[#Evidence r256|r256]] [[#Evidence r257|r257]] [[#Evidence r258|r258]] [[#Evidence r259|r259]] ^a-0b868c8040eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] **has value** Figure 9.2 shows the limiting one-step TD values are farther from the truth than the gradient Monte Carlo approximation with the same aggregate features. A separate comparison uses 20 groups of 50, 100 runs and the first ten episodes. Intermediate return lengths give the best early RMS error. · illustration · example = 9.2 · figure = 9.2 · [[#Evidence r260|r260]] [[#Evidence r261|r261]] [[#Evidence r262|r262]] [[#Evidence r263|r263]] [[#Evidence r264|r264]] [[#Evidence r265|r265]] [[#Evidence r266|r266]] [[#Evidence r267|r267]] [[#Evidence r268|r268]] [[#Evidence r269|r269]] [[#Evidence r270|r270]] [[#Evidence r271|r271]] [[#Evidence r272|r272]] [[#Evidence r273|r273]] [[#Evidence r274|r274]] [[#Evidence r275|r275]] [[#Evidence r276|r276]] [[#Evidence r277|r277]] [[#Evidence r278|r278]] [[#Evidence r279|r279]] [[#Evidence r280|r280]] [[#Evidence r281|r281]] [[#Evidence r282|r282]] [[#Evidence r283|r283]] [[#Evidence r284|r284]] [[#Evidence r285|r285]] [[#Evidence r286|r286]] [[#Evidence r287|r287]] [[#Evidence r288|r288]] [[#Evidence r289|r289]] [[#Evidence r291|r291]] ^a-e5d8b95d8927
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-td|n-step semi-gradient TD]] **has value** wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁); Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿγ^{i−1}Rₜ₊ᵢ+γⁿv̂(Sₜ₊ₙ,wₜ₊ₙ₋₁) · definition · equations = 9.15–9.16 · listing = n-step semi-gradient TD · terminal = When the episode ends within n steps, use the complete return. · [[#Evidence r292|r292]] [[#Evidence r293|r293]] [[#Evidence r294|r294]] [[#Evidence r295|r295]] [[#Evidence r296|r296]] [[#Evidence r297|r297]] [[#Evidence r298|r298]] [[#Evidence r299|r299]] [[#Evidence r300|r300]] [[#Evidence r301|r301]] [[#Evidence r304|r304]] ^a-ec0e0530ece7
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-exercises|Function approximation prediction exercises]] **has value** Show that tabular methods are a linear special case with one feature per state. Explain the polynomial basis size and derive the coefficient vectors for the second-order two-dimensional basis. · description · exercises = 9.1–9.3 · [[#Evidence r302|r302]] [[#Evidence r303|r303]] [[#Evidence r324|r324]] [[#Evidence r325|r325]] [[#Evidence r326|r326]] [[#Evidence r327|r327]] ^a-0d9ab40b5009
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] **has value** xᵢ(s)=∏ⱼ₌₁ᵏsⱼ^{cᵢⱼ}, cᵢⱼ∈{0,…,n}, with (n+1)ᵏ combinations · definition · equation = 9.17 · examples = Constant, single-variable powers, and cross terms model different interactions. · [[#Evidence r307|r307]] [[#Evidence r308|r308]] [[#Evidence r310|r310]] [[#Evidence r311|r311]] [[#Evidence r312|r312]] [[#Evidence r313|r313]] [[#Evidence r314|r314]] [[#Evidence r317|r317]] [[#Evidence r318|r318]] [[#Evidence r319|r319]] [[#Evidence r320|r320]] [[#Evidence r321|r321]] [[#Evidence r322|r322]] [[#Evidence r323|r323]] [[#Evidence r331|r331]] ^a-30a61ef6d841
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] **has value** xᵢ(s)=cos(iπs) in one dimension; xᵢ(s)=cos(πsᵀcᵢ) for s∈[0,1]ᵏ, cᵢⱼ∈{0,…,n} · definition · equation = 9.18 · figures = 9.3–9.4 · meaning = Coefficient vectors set the frequencies and interactions. A cosine expansion uses an even extension. · [[#Evidence r329|r329]] [[#Evidence r330|r330]] [[#Evidence r333|r333]] [[#Evidence r334|r334]] [[#Evidence r335|r335]] [[#Evidence r336|r336]] [[#Evidence r337|r337]] [[#Evidence r338|r338]] [[#Evidence r339|r339]] [[#Evidence r340|r340]] [[#Evidence r341|r341]] [[#Evidence r342|r342]] [[#Evidence r343|r343]] [[#Evidence r344|r344]] [[#Evidence r345|r345]] [[#Evidence r346|r346]] [[#Evidence r347|r347]] [[#Evidence r348|r348]] [[#Evidence r349|r349]] [[#Evidence r350|r350]] [[#Evidence r351|r351]] [[#Evidence r352|r352]] [[#Evidence r353|r353]] [[#Evidence r354|r354]] [[#Evidence r355|r355]] [[#Evidence r356|r356]] [[#Evidence r357|r357]] [[#Evidence r358|r358]] [[#Evidence r359|r359]] [[#Evidence r360|r360]] [[#Evidence r361|r361]] [[#Evidence r362|r362]] [[#Evidence r363|r363]] [[#Evidence r364|r364]] [[#Evidence r365|r365]] [[#Evidence r366|r366]] [[#Evidence r367|r367]] [[#Evidence r368|r368]] [[#Evidence r369|r369]] [[#Evidence r370|r370]] [[#Evidence r371|r371]] [[#Evidence r372|r372]] [[#Evidence r373|r373]] [[#Evidence r374|r374]] [[#Evidence r375|r375]] [[#Evidence r376|r376]] [[#Evidence r377|r377]] [[#Evidence r378|r378]] [[#Evidence r379|r379]] [[#Evidence r380|r380]] [[#Evidence r381|r381]] [[#Evidence r382|r382]] [[#Evidence r383|r383]] [[#Evidence r384|r384]] [[#Evidence r385|r385]] [[#Evidence r386|r386]] [[#Evidence r387|r387]] [[#Evidence r388|r388]] [[#Evidence r389|r389]] [[#Evidence r390|r390]] [[#Evidence r391|r391]] [[#Evidence r392|r392]] [[#Evidence r393|r393]] [[#Evidence r395|r395]] [[#Evidence r396|r396]] [[#Evidence r397|r397]] [[#Evidence r398|r398]] [[#Evidence r399|r399]] [[#Evidence r400|r400]] [[#Evidence r401|r401]] [[#Evidence r402|r402]] [[#Evidence r403|r403]] [[#Evidence r404|r404]] [[#Evidence r405|r405]] [[#Evidence r406|r406]] [[#Evidence r407|r407]] [[#Evidence r408|r408]] [[#Evidence r409|r409]] [[#Evidence r410|r410]] [[#Evidence r411|r411]] [[#Evidence r412|r412]] [[#Evidence r413|r413]] [[#Evidence r414|r414]] [[#Evidence r415|r415]] [[#Evidence r416|r416]] [[#Evidence r417|r417]] [[#Evidence r418|r418]] [[#Evidence r419|r419]] [[#Evidence r420|r420]] [[#Evidence r421|r421]] [[#Evidence r422|r422]] [[#Evidence r423|r423]] [[#Evidence r424|r424]] [[#Evidence r425|r425]] [[#Evidence r426|r426]] [[#Evidence r427|r427]] [[#Evidence r428|r428]] [[#Evidence r429|r429]] [[#Evidence r430|r430]] [[#Evidence r431|r431]] [[#Evidence r432|r432]] [[#Evidence r433|r433]] [[#Evidence r434|r434]] [[#Evidence r435|r435]] [[#Evidence r441|r441]] ^a-a2fbcd4e5dbb
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] **has value** αᵢ=α/‖cᵢ‖₂ for nonzero cᵢ, and αᵢ=α for cᵢ=0 · definition · condition = Per-feature step-size scaling · limitations = Global support, ringing around discontinuities, and exponential growth in feature count. · [[#Evidence r436|r436]] [[#Evidence r437|r437]] [[#Evidence r438|r438]] [[#Evidence r439|r439]] [[#Evidence r440|r440]] [[#Evidence r443|r443]] [[#Evidence r444|r444]] ^a-5abf1f378330
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-fourier-polynomial-comparison|Fourier and polynomial random-walk comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-fourier-basis|Fourier basis features]] · illustration · figure = 9.5 · [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] ^a-86148f80861c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-fourier-polynomial-comparison|Fourier and polynomial random-walk comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-polynomial-basis|Polynomial features for linear approximation]] · illustration · figure = 9.5 · [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] ^a-a56dd9515ff9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-fourier-polynomial-comparison|Fourier and polynomial random-walk comparison]] **has value** Gradient Monte Carlo compares orders 5, 10 and 20 across 30 runs on the 1,000-state walk. Step sizes are .0001 for polynomial and .00005 for Fourier features. The plotted Fourier curves attain smaller root VE. · illustration · figure = 9.5 · [[#Evidence r445|r445]] [[#Evidence r446|r446]] [[#Evidence r447|r447]] [[#Evidence r448|r448]] [[#Evidence r449|r449]] [[#Evidence r450|r450]] [[#Evidence r451|r451]] [[#Evidence r452|r452]] [[#Evidence r453|r453]] [[#Evidence r454|r454]] [[#Evidence r455|r455]] [[#Evidence r456|r456]] [[#Evidence r457|r457]] ^a-f42921970321
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-coarse-coding|Coarse coding]] **has value** A binary feature indicates membership in a receptive field. Shared active features determine which nearby values move together after a gradient update. The size and shape control initial generalization, and feature density determines available resolution. · description · figures = 9.6–9.7 · [[#Evidence r460|r460]] [[#Evidence r461|r461]] [[#Evidence r462|r462]] [[#Evidence r463|r463]] [[#Evidence r464|r464]] [[#Evidence r465|r465]] [[#Evidence r466|r466]] [[#Evidence r467|r467]] [[#Evidence r468|r468]] [[#Evidence r469|r469]] [[#Evidence r471|r471]] [[#Evidence r472|r472]] ^a-28482dec6bfc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-coarse-coding-experiment|Coarse coding receptive-field comparison]] **has value** Approximate a square wave with narrow, medium and broad interval features at equal densities of about 50. Sampling x uniformly and taking α=.2/n for n active features produces noticeably different curves at 10 examples and much more similar fits after 10,240. · illustration · example = 9.3 · figure = 9.8 · [[#Evidence r473|r473]] [[#Evidence r474|r474]] [[#Evidence r475|r475]] [[#Evidence r476|r476]] [[#Evidence r477|r477]] [[#Evidence r478|r478]] [[#Evidence r479|r479]] [[#Evidence r480|r480]] [[#Evidence r481|r481]] [[#Evidence r482|r482]] [[#Evidence r483|r483]] [[#Evidence r484|r484]] [[#Evidence r485|r485]] [[#Evidence r486|r486]] [[#Evidence r487|r487]] [[#Evidence r488|r488]] [[#Evidence r489|r489]] [[#Evidence r490|r490]] [[#Evidence r491|r491]] ^a-86fd6e2f0be6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] **has value** Each tiling partitions the state space and contributes exactly one active tile. Figure 9.9 shows a two-dimensional point represented by four active features from four tilings. Only active weights need to be stored or summed during evaluation and update. · description · figure = 9.9 · step size = Scale by the reciprocal of the number of active tiles. · [[#Evidence r494|r494]] [[#Evidence r495|r495]] [[#Evidence r496|r496]] [[#Evidence r497|r497]] [[#Evidence r498|r498]] [[#Evidence r499|r499]] [[#Evidence r500|r500]] [[#Evidence r501|r501]] [[#Evidence r502|r502]] [[#Evidence r503|r503]] [[#Evidence r504|r504]] [[#Evidence r505|r505]] [[#Evidence r506|r506]] [[#Evidence r507|r507]] [[#Evidence r508|r508]] [[#Evidence r523|r523]] [[#Evidence r524|r524]] [[#Evidence r525|r525]] [[#Evidence r526|r526]] ^a-6c97b5c8d00d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] **has value** In Figure 9.10, 50 offset tilings reduce root VE faster than a single tiling on the random walk. In Figure 9.11 uniform offsets produce directional artifacts, whereas asymmetric offsets yield more homogeneous generalization. For n tilings of width w, the offset unit is w/n. · illustration · figures = 9.10–9.11 · [[#Evidence r510|r510]] [[#Evidence r511|r511]] [[#Evidence r512|r512]] [[#Evidence r513|r513]] [[#Evidence r514|r514]] [[#Evidence r515|r515]] [[#Evidence r516|r516]] [[#Evidence r517|r517]] [[#Evidence r518|r518]] [[#Evidence r519|r519]] [[#Evidence r520|r520]] [[#Evidence r521|r521]] [[#Evidence r522|r522]] [[#Evidence r527|r527]] [[#Evidence r529|r529]] [[#Evidence r530|r530]] [[#Evidence r531|r531]] [[#Evidence r532|r532]] [[#Evidence r533|r533]] [[#Evidence r534|r534]] [[#Evidence r535|r535]] [[#Evidence r536|r536]] [[#Evidence r537|r537]] [[#Evidence r538|r538]] [[#Evidence r539|r539]] [[#Evidence r540|r540]] [[#Evidence r541|r541]] ^a-59a0d66ea36e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-tile-coding|Tile coding]] **has value** Use irregular tiles or stripes when prior information suggests anisotropy or varying resolution. Include separate low-dimensional tilings to limit feature growth. Hash tile indices to share finite memory, trading capacity against unintended collisions. · description · figure = 9.12 · implementation = Tile geometry, subsets of dimensions, and hashing · [[#Evidence r543|r543]] [[#Evidence r544|r544]] [[#Evidence r545|r545]] [[#Evidence r546|r546]] [[#Evidence r547|r547]] [[#Evidence r548|r548]] [[#Evidence r550|r550]] [[#Evidence r551|r551]] [[#Evidence r552|r552]] [[#Evidence r553|r553]] ^a-84fea9bb30d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-exercises|Function approximation prediction exercises]] **has value** Choose feature shapes when it is unknown which dimension matters and interactions are expected to be weak. · description · exercise = 9.4 · [[#Evidence r554|r554]] [[#Evidence r555|r555]] ^a-1d7fa59d4e72
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-radial-basis-functions|Radial basis function features]] **has value** xᵢ(s)=exp(−‖s−cᵢ‖²/(2σᵢ²)) · definition · figure = 9.13 · meaning = Centers cᵢ and widths σᵢ set graded receptive fields. Fixing them gives a model linear in the output weights. · [[#Evidence r557|r557]] [[#Evidence r558|r558]] [[#Evidence r559|r559]] [[#Evidence r560|r560]] [[#Evidence r561|r561]] [[#Evidence r562|r562]] [[#Evidence r563|r563]] [[#Evidence r564|r564]] [[#Evidence r565|r565]] [[#Evidence r566|r566]] [[#Evidence r567|r567]] [[#Evidence r568|r568]] [[#Evidence r569|r569]] [[#Evidence r571|r571]] [[#Evidence r572|r572]] ^a-07740c21f3bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-feature-step-size|Feature-dependent step size]] **has value** α≈[τ E(xᵀx)]⁻¹ · definition · equation = 9.19 · meaning = τ is the intended number of comparable examples for substantial learning. · condition = Features have similar lengths. · [[#Evidence r574|r574]] [[#Evidence r575|r575]] [[#Evidence r576|r576]] [[#Evidence r577|r577]] [[#Evidence r578|r578]] [[#Evidence r580|r580]] [[#Evidence r581|r581]] [[#Evidence r582|r582]] [[#Evidence r583|r583]] [[#Evidence r584|r584]] [[#Evidence r585|r585]] [[#Evidence r586|r586]] [[#Evidence r587|r587]] ^a-8a97a6e79a98
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-exercises|Function approximation prediction exercises]] **has value** Choose α for 98 active tiles and roughly ten presentations per comparable feature vector. Prove the τ=1 rule removes the instantaneous linear prediction error in one update when the feature norm equals its expectation. · description · exercises = 9.5–9.6 · [[#Evidence r588|r588]] [[#Evidence r589|r589]] [[#Evidence r590|r590]] [[#Evidence r591|r591]] [[#Evidence r592|r592]] [[#Evidence r593|r593]] [[#Evidence r594|r594]] [[#Evidence r595|r595]] [[#Evidence r596|r596]] [[#Evidence r597|r597]] ^a-a0977cbc71a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] **has value** The feedforward diagram has four inputs, two hidden layers, and two outputs. Units apply nonlinear activation to a weighted input sum. The text gives logistic, rectifier, and threshold examples, and distinguishes universal approximation with a sufficiently wide hidden layer from hierarchical representations learned with depth. · description · figure = 9.14 · [[#Evidence r599|r599]] [[#Evidence r600|r600]] [[#Evidence r603|r603]] [[#Evidence r604|r604]] [[#Evidence r605|r605]] [[#Evidence r606|r606]] [[#Evidence r607|r607]] [[#Evidence r608|r608]] [[#Evidence r610|r610]] ^a-3397ca39812d
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] **has value** Backpropagation propagates derivatives from outputs to earlier layers. Depth can make optimization harder even as it increases representational capacity. The chapter discusses validation and overfitting, dropout’s random training masks and retention-probability inference scaling, unsupervised layerwise pretraining, and batch normalization of activations. · description · section = 9.7 neural-network training · [[#Evidence r611|r611]] [[#Evidence r612|r612]] [[#Evidence r613|r613]] [[#Evidence r616|r616]] [[#Evidence r617|r617]] [[#Evidence r618|r618]] [[#Evidence r619|r619]] [[#Evidence r620|r620]] [[#Evidence r621|r621]] [[#Evidence r622|r622]] ^a-41fae8fb9ffd
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-neural-function-approximation|Neural value function approximation]] **has value** Residual connections add a block’s input to its learned output. The pictured convolutional character recognizer alternates convolution and subsampling, then uses fully connected layers. Feature maps have spatially shifted receptive fields with shared weights. Subsampling reduces spatial resolution and sensitivity to small translations. · description · figure = 9.15 · [[#Evidence r625|r625]] [[#Evidence r626|r626]] [[#Evidence r627|r627]] [[#Evidence r628|r628]] [[#Evidence r629|r629]] [[#Evidence r630|r630]] [[#Evidence r632|r632]] [[#Evidence r633|r633]] [[#Evidence r634|r634]] ^a-a3300515777c
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-least-squares-td|Least-squares TD]] **has value** Âₜ=εI+Σₖ₌₀^{t−1}xₖ(xₖ−γxₖ₊₁)ᵀ; b̂ₜ=Σₖ₌₀^{t−1}Rₖ₊₁xₖ; wₜ=Âₜ⁻¹b̂ₜ · definition · equations = 9.20–9.21 · meaning = Estimate the TD fixed point directly from the empirical transition sums. · [[#Evidence r636|r636]] [[#Evidence r637|r637]] [[#Evidence r638|r638]] [[#Evidence r639|r639]] [[#Evidence r640|r640]] [[#Evidence r641|r641]] [[#Evidence r642|r642]] [[#Evidence r643|r643]] [[#Evidence r644|r644]] [[#Evidence r645|r645]] [[#Evidence r646|r646]] [[#Evidence r647|r647]] [[#Evidence r648|r648]] [[#Evidence r649|r649]] [[#Evidence r650|r650]] [[#Evidence r651|r651]] [[#Evidence r652|r652]] [[#Evidence r655|r655]] [[#Evidence r656|r656]] [[#Evidence r657|r657]] [[#Evidence r658|r658]] [[#Evidence r659|r659]] ^a-def94b5d7db5
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-least-squares-td|Least-squares TD]] **has value** Given H=Âₜ₋₁⁻¹, x=xₜ₋₁ and y=xₜ₋₁−γxₜ, update H←H−(Hx yᵀH)/(1+yᵀHx). · definition · equation = 9.22 · listing = LSTD · cost = O(d²) incrementally vs O(d³) for a fresh inverse and O(d) for linear semi-gradient TD. · [[#Evidence r660|r660]] [[#Evidence r661|r661]] [[#Evidence r662|r662]] [[#Evidence r663|r663]] [[#Evidence r664|r664]] [[#Evidence r665|r665]] [[#Evidence r666|r666]] [[#Evidence r667|r667]] [[#Evidence r668|r668]] [[#Evidence r669|r669]] [[#Evidence r670|r670]] [[#Evidence r671|r671]] [[#Evidence r672|r672]] [[#Evidence r673|r673]] [[#Evidence r674|r674]] [[#Evidence r675|r675]] [[#Evidence r677|r677]] [[#Evidence r678|r678]] [[#Evidence r679|r679]] [[#Evidence r680|r680]] [[#Evidence r681|r681]] [[#Evidence r682|r682]] [[#Evidence r683|r683]] [[#Evidence r684|r684]] [[#Evidence r685|r685]] [[#Evidence r686|r686]] [[#Evidence r687|r687]] [[#Evidence r688|r688]] [[#Evidence r689|r689]] [[#Evidence r690|r690]] [[#Evidence r695|r695]] ^a-efaac3397cd9
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-memory-based-approximation|Memory-based function approximation]] **has value** Store examples and retrieve relevant neighbors at query time. Nearest-neighbor prediction, locally weighted averaging, and locally weighted regression use increasing local structure. The memory cost follows the number and dimensions of remembered examples, while query costs depend on neighborhood search and the local fit. · description · section = 9.9 · [[#Evidence r692|r692]] [[#Evidence r693|r693]] [[#Evidence r694|r694]] [[#Evidence r697|r697]] [[#Evidence r698|r698]] [[#Evidence r699|r699]] [[#Evidence r700|r700]] [[#Evidence r701|r701]] [[#Evidence r704|r704]] [[#Evidence r705|r705]] ^a-ea148d5b6bd8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-kernel-approximation|Kernel-based function approximation]] **has value** v̂(s,D)=Σₛ′∈D k(s,s′)g(s′); k(s,s′)=x(s)ᵀx(s′) for an inner-product kernel · definition · equations = 9.23–9.24 · notes = The kernel measures relevance, with normalized weights for a local average. Kernel evaluation may avoid explicitly computing a high-dimensional feature vector. · [[#Evidence r707|r707]] [[#Evidence r708|r708]] [[#Evidence r709|r709]] [[#Evidence r710|r710]] [[#Evidence r711|r711]] [[#Evidence r712|r712]] [[#Evidence r713|r713]] [[#Evidence r716|r716]] [[#Evidence r717|r717]] [[#Evidence r718|r718]] [[#Evidence r719|r719]] [[#Evidence r720|r720]] [[#Evidence r721|r721]] [[#Evidence r722|r722]] ^a-f18a74557597
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-interest-and-emphasis|Interest and emphasis in prediction]] **has value** wₜ₊ₙ=wₜ₊ₙ₋₁+αMₜ[Gₜ:ₜ₊ₙ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁); Mₜ=Iₜ+γⁿMₜ₋ₙ · definition · equations = 9.25–9.26 · initialization = Mₜ=0 for t<0. For Monte Carlo the emphasis reduces to immediate interest Iₜ. · [[#Evidence r726|r726]] [[#Evidence r727|r727]] [[#Evidence r728|r728]] [[#Evidence r729|r729]] [[#Evidence r730|r730]] [[#Evidence r731|r731]] [[#Evidence r732|r732]] [[#Evidence r733|r733]] ^a-3d573600105f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-emphasis-chain|Interest and emphasis on a four-state chain]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-interest-and-emphasis|Interest and emphasis in prediction]] · illustration · example = 9.4 · [[#Evidence r735|r735]] [[#Evidence r736|r736]] [[#Evidence r737|r737]] [[#Evidence r738|r738]] [[#Evidence r739|r739]] [[#Evidence r740|r740]] [[#Evidence r741|r741]] [[#Evidence r742|r742]] [[#Evidence r743|r743]] [[#Evidence r744|r744]] [[#Evidence r745|r745]] ^a-7b13d7e1298f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-emphasis-chain|Interest and emphasis on a four-state chain]] **has value** Four states of values 4,3,2,1 share weights in consecutive pairs. Ordinary gradient MC and two-step TD yield (3.5,1.5). Emphasized MC fits the first state at 4 and leaves the second weight untouched. Emphasized two-step TD yields (4,2) by emphasizing the first state and its bootstrap successor. · illustration · example = 9.4 · interest vector = [1,0,0,0] · [[#Evidence r735|r735]] [[#Evidence r736|r736]] [[#Evidence r737|r737]] [[#Evidence r738|r738]] [[#Evidence r739|r739]] [[#Evidence r740|r740]] [[#Evidence r741|r741]] [[#Evidence r742|r742]] [[#Evidence r743|r743]] [[#Evidence r744|r744]] [[#Evidence r745|r745]] ^a-c10e02adc7e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-prediction|Sutton and Barto Chapter 9 on approximate prediction]] **has value** The summary links generalization to supervised learning targets and explains the distinction between the SGD loss and semi-gradient bootstrapping. On-policy linear n-step methods converge under standard conditions. Larger n tightens the asymptotic approximation bound but can worsen early learning speed. · description · section = 9.12 summary · [[#Evidence r748|r748]] [[#Evidence r749|r749]] [[#Evidence r750|r750]] [[#Evidence r751|r751]] [[#Evidence r752|r752]] [[#Evidence r753|r753]] [[#Evidence r754|r754]] [[#Evidence r755|r755]] ^a-6c5ca504d08f
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-exercises|Function approximation prediction exercises]] **has value** Expand the logistic value unit's gradient update in coordinates and derive the analogous cross-entropy update, as for win probabilities in terminal games. · description · exercises = 9.7–9.8 · [[#Evidence r757|r757]] [[#Evidence r758|r758]] [[#Evidence r759|r759]] [[#Evidence r760|r760]] [[#Evidence r769|r769]] ^a-f0700a348a22
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-history|Approximate prediction historical notes]] **has value** The notes cite Widrow–Hoff for LMS, Michie–Chambers for early aggregation, and Sutton and subsequent authors for linear TD convergence. They also attribute the random-walk examples, Fourier features, coarse coding, CMAC/tile coding, RBFs, and step-size adaptation methods. · reported · record = Sections 9.3–9.6 bibliography · [[#Evidence r762|r762]] [[#Evidence r763|r763]] [[#Evidence r764|r764]] [[#Evidence r765|r765]] [[#Evidence r766|r766]] [[#Evidence r767|r767]] [[#Evidence r768|r768]] [[#Evidence r771|r771]] [[#Evidence r772|r772]] [[#Evidence r773|r773]] [[#Evidence r774|r774]] [[#Evidence r775|r775]] [[#Evidence r776|r776]] [[#Evidence r777|r777]] [[#Evidence r778|r778]] [[#Evidence r779|r779]] ^a-1f4a6586fc26
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-history|Approximate prediction historical notes]] **has value** The neural-network notes trace threshold units, Perceptron, ADALINE, backpropagation, and deep representation learning, including connections to Samuel’s checkers, TD-Gammon and later convolutional RL systems. · reported · record = Section 9.7 bibliography · [[#Evidence r780|r780]] [[#Evidence r783|r783]] [[#Evidence r784|r784]] [[#Evidence r785|r785]] [[#Evidence r786|r786]] [[#Evidence r787|r787]] [[#Evidence r790|r790]] ^a-6520a7bd21e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-history|Approximate prediction historical notes]] **has value** The bibliography credits Bradtke and Barto with LSTD and Sherman–Morrison with the rank-one inverse formula. It discusses locally weighted regression, nearest-neighbor k-d trees, potential functions, Shepard interpolation, and emphatic TD. · reported · record = Sections 9.8–9.11 bibliography · [[#Evidence r791|r791]] [[#Evidence r792|r792]] [[#Evidence r793|r793]] [[#Evidence r794|r794]] [[#Evidence r795|r795]] [[#Evidence r798|r798]] [[#Evidence r799|r799]] ^a-8bc97f8da8e2
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-history|Approximate prediction historical notes]] **has value** Samuel’s checkers player and Bellman and Dreyfus’s approximate dynamic programming are early uses of approximate value functions. Later work explored linear regression, tree induction and explanation-based learning. · reported · record = Early value-approximation systems · [[#Evidence r800|r800]] [[#Evidence r801|r801]] [[#Evidence r804|r804]] [[#Evidence r805|r805]] ^a-2f1ea2fe1233
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-approximation-prediction|Sutton and Barto Chapter 9 on approximate prediction]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-prediction-exercises|Function approximation prediction exercises]] · description · [[#Evidence r302|r302]] [[#Evidence r757|r757]] ^a-47f961eac87b
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-fourier-polynomial-comparison|Fourier and polynomial random-walk comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-large-random-walk|Sutton and Barto 1,000-state random walk]] · description · [[#Evidence r445|r445]] [[#Evidence r455|r455]] ^a-00ea377c9a9a
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-emphasis-chain|Interest and emphasis on a four-state chain]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/gradient-monte-carlo|Gradient Monte Carlo prediction]] · description · [[#Evidence r743|r743]] ^a-35812d1736f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-emphasis-chain|Interest and emphasis on a four-state chain]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-semi-gradient-nstep-td|n-step semi-gradient TD]] · description · [[#Evidence r744|r744]] ^a-3514d8c45cc6
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-least-squares-td|Least-squares TD]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-td-fixed-point|Linear TD fixed point]] · description · [[#Evidence r637|r637]] [[#Evidence r645|r645]] ^a-eec97472f97f

## Coverage

- r01 · Raw 5–8 · PDF page 217 · book page 195 · b01 · [[#Evidence r01|evidence]] for [[#^a-7102e6653529|a-7102e6653529]]
- r02 · Raw 12–21 · PDF page 217 · book page 195 · b02 · [[#Evidence r02|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r03 · Raw 25–32 · PDF page 217 · book page 195 · b03 · [[#Evidence r03|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r04 · Raw 36–38 · PDF page 217 · book page 195 · b04 · [[#Evidence r04|evidence]] for [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r05 · Raw 42–54 · PDF page 217 · book page 195 · b05 · [[#Evidence r05|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r06 · Raw 58–67 · PDF page 217 · book page 195 · b06 · [[#Evidence r06|evidence]] for [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r07 · Raw 71–71 · PDF page 217 · book page 195 · visual evidence · navigation · The black rule is part of the Part II title-page layout.
- r08 · Raw 75–78 · PDF page 218 · book page 196 · b01 · navigation · Running heading or folio retained at its original page.
- r09 · Raw 82–91 · PDF page 218 · book page 196 · b02 · [[#Evidence r09|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r10 · Raw 95–95 · PDF page 218 · book page 196 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r11 · Raw 99–101 · PDF page 219 · book page 197 · b01 · [[#Evidence r11|evidence]] for [[#^a-8094fcc71212|a-8094fcc71212]]
- r12 · Raw 105–108 · PDF page 219 · book page 197 · b02 · navigation · Part, chapter, or section heading.
- r13 · Raw 112–130 · PDF page 219 · book page 197 · b03 · [[#Evidence r13|evidence]] for [[#^a-8094fcc71212|a-8094fcc71212]] [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r14 · Raw 134–144 · PDF page 219 · book page 197 · b04 · [[#Evidence r14|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r15 · Raw 148–151 · PDF page 220 · book page 198 · b01 · navigation · Running heading or folio retained at its original page.
- r16 · Raw 155–158 · PDF page 220 · book page 198 · b02 · [[#Evidence r16|evidence]] for [[#^a-7102e6653529|a-7102e6653529]]
- r17 · Raw 162–170 · PDF page 220 · book page 198 · b03 · [[#Evidence r17|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r18 · Raw 174–177 · PDF page 220 · book page 198 · b04 · [[#Evidence r18|evidence]] for [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r19 · Raw 181–196 · PDF page 220 · book page 198 · b05 · [[#Evidence r19|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r20 · Raw 200–218 · PDF page 220 · book page 198 · b06 · [[#Evidence r20|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-8bc5a6c1265a|a-8bc5a6c1265a]]
- r21 · Raw 222–222 · PDF page 220 · book page 198 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r22 · Raw 226–229 · PDF page 221 · book page 199 · b01 · navigation · Running heading or folio retained at its original page.
- r23 · Raw 233–236 · PDF page 221 · book page 199 · b02 · [[#Evidence r23|evidence]] for [[#^a-b52f076d7608|a-b52f076d7608]]
- r24 · Raw 240–250 · PDF page 221 · book page 199 · b03 · [[#Evidence r24|evidence]] for [[#^a-b52f076d7608|a-b52f076d7608]] [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r25 · Raw 254–260 · PDF page 221 · book page 199 · b04 · [[#Evidence r25|evidence]] for [[#^a-b52f076d7608|a-b52f076d7608]] [[#^a-3f7840cfa769|a-3f7840cfa769]] [[#^a-b7cf419fc0b0|a-b7cf419fc0b0]] [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r26 · Raw 264–266 · PDF page 221 · book page 199 · b05 · [[#Evidence r26|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r27 · Raw 270–272 · PDF page 221 · book page 199 · b06 · [[#Evidence r27|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r28 · Raw 276–279 · PDF page 221 · book page 199 · b07 · [[#Evidence r28|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r29 · Raw 283–285 · PDF page 221 · book page 199 · b08 · [[#Evidence r29|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r30 · Raw 289–291 · PDF page 221 · book page 199 · b09 · [[#Evidence r30|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r31 · Raw 295–297 · PDF page 221 · book page 199 · b10 · [[#Evidence r31|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r32 · Raw 301–303 · PDF page 221 · book page 199 · b11 · [[#Evidence r32|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r33 · Raw 307–309 · PDF page 221 · book page 199 · b12 · [[#Evidence r33|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r34 · Raw 313–318 · PDF page 221 · book page 199 · b13 · [[#Evidence r34|evidence]] for [[#^a-b52f076d7608|a-b52f076d7608]] [[#^a-b7cf419fc0b0|a-b7cf419fc0b0]] [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r35 · Raw 322–324 · PDF page 221 · book page 199 · b14 · [[#Evidence r35|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r36 · Raw 328–330 · PDF page 221 · book page 199 · b15 · [[#Evidence r36|evidence]] for [[#^a-d7c81fa9890a|a-d7c81fa9890a]]
- r37 · Raw 334–341 · PDF page 221 · book page 199 · b16 · [[#Evidence r37|evidence]] for [[#^a-6694656d7c3e|a-6694656d7c3e]] [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r38 · Raw 345–347 · PDF page 221 · book page 199 · b17 · [[#Evidence r38|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r39 · Raw 351–353 · PDF page 221 · book page 199 · b18 · [[#Evidence r39|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r40 · Raw 357–361 · PDF page 221 · book page 199 · b19 · [[#Evidence r40|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r41 · Raw 365–367 · PDF page 221 · book page 199 · b20 · [[#Evidence r41|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r42 · Raw 371–373 · PDF page 221 · book page 199 · b21 · [[#Evidence r42|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r43 · Raw 377–379 · PDF page 221 · book page 199 · b22 · [[#Evidence r43|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r44 · Raw 383–385 · PDF page 221 · book page 199 · b23 · [[#Evidence r44|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r45 · Raw 389–393 · PDF page 221 · book page 199 · b24 · [[#Evidence r45|evidence]] for [[#^a-6694656d7c3e|a-6694656d7c3e]] [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r46 · Raw 397–401 · PDF page 221 · book page 199 · b25 · [[#Evidence r46|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r47 · Raw 405–409 · PDF page 221 · book page 199 · b26 · [[#Evidence r47|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r48 · Raw 413–417 · PDF page 221 · book page 199 · b27 · [[#Evidence r48|evidence]] for [[#^a-6694656d7c3e|a-6694656d7c3e]] [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r49 · Raw 421–421 · PDF page 221 · book page 199 · visual evidence · [[#Evidence r49|evidence]] for [[#^a-a99c93b2dcd7|a-a99c93b2dcd7]]
- r50 · Raw 425–428 · PDF page 222 · book page 200 · b01 · navigation · Running heading or folio retained at its original page.
- r51 · Raw 432–436 · PDF page 222 · book page 200 · b02 · [[#Evidence r51|evidence]] for [[#^a-b52f076d7608|a-b52f076d7608]] [[#^a-3f7840cfa769|a-3f7840cfa769]] [[#^a-f2b38964d5c5|a-f2b38964d5c5]]
- r52 · Raw 440–446 · PDF page 222 · book page 200 · b03 · [[#Evidence r52|evidence]] for [[#^a-b52f076d7608|a-b52f076d7608]] [[#^a-f2b38964d5c5|a-f2b38964d5c5]]
- r53 · Raw 450–452 · PDF page 222 · book page 200 · b04 · [[#Evidence r53|evidence]] for [[#^a-f2b38964d5c5|a-f2b38964d5c5]]
- r54 · Raw 456–467 · PDF page 222 · book page 200 · b05 · [[#Evidence r54|evidence]] for [[#^a-b52f076d7608|a-b52f076d7608]] [[#^a-f2b38964d5c5|a-f2b38964d5c5]]
- r55 · Raw 471–483 · PDF page 222 · book page 200 · b06 · [[#Evidence r55|evidence]] for [[#^a-f2b38964d5c5|a-f2b38964d5c5]]
- r56 · Raw 487–490 · PDF page 222 · book page 200 · b07 · [[#Evidence r56|evidence]] for [[#^a-6ca7a0024a31|a-6ca7a0024a31]]
- r57 · Raw 494–499 · PDF page 222 · book page 200 · b08 · [[#Evidence r57|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r58 · Raw 503–508 · PDF page 222 · book page 200 · b09 · [[#Evidence r58|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r59 · Raw 512–516 · PDF page 222 · book page 200 · b10 · [[#Evidence r59|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r60 · Raw 520–520 · PDF page 222 · book page 200 · visual evidence · [[#Evidence r60|evidence]] for [[#^a-f2b38964d5c5|a-f2b38964d5c5]]
- r61 · Raw 524–527 · PDF page 223 · book page 201 · b01 · navigation · Running heading or folio retained at its original page.
- r62 · Raw 531–540 · PDF page 223 · book page 201 · b02 · [[#Evidence r62|evidence]] for [[#^a-03e6cc3e399c|a-03e6cc3e399c]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r63 · Raw 544–550 · PDF page 223 · book page 201 · b03 · [[#Evidence r63|evidence]] for [[#^a-03e6cc3e399c|a-03e6cc3e399c]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r64 · Raw 554–556 · PDF page 223 · book page 201 · b04 · [[#Evidence r64|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r65 · Raw 560–562 · PDF page 223 · book page 201 · b05 · [[#Evidence r65|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r66 · Raw 566–568 · PDF page 223 · book page 201 · b06 · [[#Evidence r66|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r67 · Raw 572–575 · PDF page 223 · book page 201 · b07 · [[#Evidence r67|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r68 · Raw 579–581 · PDF page 223 · book page 201 · b08 · [[#Evidence r68|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r69 · Raw 585–587 · PDF page 223 · book page 201 · b09 · [[#Evidence r69|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r70 · Raw 591–593 · PDF page 223 · book page 201 · b10 · [[#Evidence r70|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r71 · Raw 597–600 · PDF page 223 · book page 201 · b11 · [[#Evidence r71|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r72 · Raw 604–606 · PDF page 223 · book page 201 · b12 · [[#Evidence r72|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r73 · Raw 610–612 · PDF page 223 · book page 201 · b13 · [[#Evidence r73|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r74 · Raw 616–620 · PDF page 223 · book page 201 · b14 · [[#Evidence r74|evidence]] for [[#^a-03e6cc3e399c|a-03e6cc3e399c]] [[#^a-06c117d4d138|a-06c117d4d138]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r75 · Raw 624–626 · PDF page 223 · book page 201 · b15 · [[#Evidence r75|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r76 · Raw 630–632 · PDF page 223 · book page 201 · b16 · [[#Evidence r76|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r77 · Raw 636–639 · PDF page 223 · book page 201 · b17 · [[#Evidence r77|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r78 · Raw 643–645 · PDF page 223 · book page 201 · b18 · [[#Evidence r78|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r79 · Raw 649–651 · PDF page 223 · book page 201 · b19 · [[#Evidence r79|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r80 · Raw 655–657 · PDF page 223 · book page 201 · b20 · [[#Evidence r80|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r81 · Raw 661–663 · PDF page 223 · book page 201 · b21 · [[#Evidence r81|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r82 · Raw 667–669 · PDF page 223 · book page 201 · b22 · [[#Evidence r82|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r83 · Raw 673–675 · PDF page 223 · book page 201 · b23 · [[#Evidence r83|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r84 · Raw 679–687 · PDF page 223 · book page 201 · b24 · [[#Evidence r84|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r85 · Raw 691–701 · PDF page 223 · book page 201 · b25 · [[#Evidence r85|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r86 · Raw 705–710 · PDF page 223 · book page 201 · b26 · [[#Evidence r86|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r87 · Raw 714–714 · PDF page 223 · book page 201 · visual evidence · [[#Evidence r87|evidence]] for [[#^a-bc4d70e3c5c6|a-bc4d70e3c5c6]]
- r88 · Raw 718–721 · PDF page 224 · book page 202 · b01 · navigation · Running heading or folio retained at its original page.
- r89 · Raw 725–729 · PDF page 224 · book page 202 · b02 · [[#Evidence r89|evidence]] for [[#^a-03e6cc3e399c|a-03e6cc3e399c]] [[#^a-06c117d4d138|a-06c117d4d138]] [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r90 · Raw 733–735 · PDF page 224 · book page 202 · b03 · [[#Evidence r90|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r91 · Raw 739–742 · PDF page 224 · book page 202 · b04 · [[#Evidence r91|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r92 · Raw 746–748 · PDF page 224 · book page 202 · b05 · [[#Evidence r92|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r93 · Raw 752–754 · PDF page 224 · book page 202 · b06 · [[#Evidence r93|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r94 · Raw 758–760 · PDF page 224 · book page 202 · b07 · [[#Evidence r94|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r95 · Raw 764–768 · PDF page 224 · book page 202 · b08 · [[#Evidence r95|evidence]] for [[#^a-03e6cc3e399c|a-03e6cc3e399c]] [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r96 · Raw 772–775 · PDF page 224 · book page 202 · b09 · [[#Evidence r96|evidence]] for [[#^a-03e6cc3e399c|a-03e6cc3e399c]] [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r97 · Raw 779–783 · PDF page 224 · book page 202 · b10 · [[#Evidence r97|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r98 · Raw 787–790 · PDF page 224 · book page 202 · b11 · [[#Evidence r98|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r99 · Raw 794–796 · PDF page 224 · book page 202 · b12 · [[#Evidence r99|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r100 · Raw 800–805 · PDF page 224 · book page 202 · b13 · [[#Evidence r100|evidence]] for [[#^a-e400d4f29666|a-e400d4f29666]] [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r101 · Raw 809–811 · PDF page 224 · book page 202 · b14 · [[#Evidence r101|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r102 · Raw 815–818 · PDF page 224 · book page 202 · b15 · [[#Evidence r102|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r103 · Raw 822–824 · PDF page 224 · book page 202 · b16 · [[#Evidence r103|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r104 · Raw 828–830 · PDF page 224 · book page 202 · b17 · [[#Evidence r104|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r105 · Raw 834–836 · PDF page 224 · book page 202 · b18 · [[#Evidence r105|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r106 · Raw 840–842 · PDF page 224 · book page 202 · b19 · [[#Evidence r106|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r107 · Raw 846–848 · PDF page 224 · book page 202 · b20 · [[#Evidence r107|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r108 · Raw 852–856 · PDF page 224 · book page 202 · b21 · [[#Evidence r108|evidence]] for [[#^a-2a5f1c14aeb8|a-2a5f1c14aeb8]] [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r109 · Raw 860–870 · PDF page 224 · book page 202 · b22 · [[#Evidence r109|evidence]] for [[#^a-2a5f1c14aeb8|a-2a5f1c14aeb8]] [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r110 · Raw 874–880 · PDF page 224 · book page 202 · b23 · [[#Evidence r110|evidence]] for [[#^a-2a5f1c14aeb8|a-2a5f1c14aeb8]] [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r111 · Raw 884–884 · PDF page 224 · book page 202 · visual evidence · [[#Evidence r111|evidence]] for [[#^a-e551be0a6b8d|a-e551be0a6b8d]]
- r112 · Raw 888–891 · PDF page 225 · book page 203 · b01 · navigation · Running heading or folio retained at its original page.
- r113 · Raw 895–900 · PDF page 225 · book page 203 · b02 · [[#Evidence r113|evidence]] for [[#^a-6ca7a0024a31|a-6ca7a0024a31]] [[#^a-06c117d4d138|a-06c117d4d138]] [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r114 · Raw 904–906 · PDF page 225 · book page 203 · b03 · [[#Evidence r114|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r115 · Raw 910–915 · PDF page 225 · book page 203 · b04 · [[#Evidence r115|evidence]] for [[#^a-6ca7a0024a31|a-6ca7a0024a31]] [[#^a-06c117d4d138|a-06c117d4d138]] [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r116 · Raw 919–921 · PDF page 225 · book page 203 · b05 · [[#Evidence r116|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r117 · Raw 925–928 · PDF page 225 · book page 203 · b06 · [[#Evidence r117|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r118 · Raw 932–935 · PDF page 225 · book page 203 · b07 · [[#Evidence r118|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r119 · Raw 939–941 · PDF page 225 · book page 203 · b08 · [[#Evidence r119|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r120 · Raw 945–947 · PDF page 225 · book page 203 · b09 · [[#Evidence r120|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r121 · Raw 951–953 · PDF page 225 · book page 203 · b10 · [[#Evidence r121|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r122 · Raw 957–959 · PDF page 225 · book page 203 · b11 · [[#Evidence r122|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r123 · Raw 963–966 · PDF page 225 · book page 203 · b12 · [[#Evidence r123|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r124 · Raw 970–972 · PDF page 225 · book page 203 · b13 · [[#Evidence r124|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r125 · Raw 976–983 · PDF page 225 · book page 203 · b14 · [[#Evidence r125|evidence]] for [[#^a-e3996118e71f|a-e3996118e71f]] [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r126 · Raw 987–997 · PDF page 225 · book page 203 · b15 · [[#Evidence r126|evidence]] for [[#^a-e3996118e71f|a-e3996118e71f]] [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r127 · Raw 1001–1005 · PDF page 225 · book page 203 · b16 · [[#Evidence r127|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r128 · Raw 1009–1016 · PDF page 225 · book page 203 · b17 · [[#Evidence r128|evidence]] for [[#^a-e3996118e71f|a-e3996118e71f]] [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r129 · Raw 1020–1020 · PDF page 225 · book page 203 · visual evidence · [[#Evidence r129|evidence]] for [[#^a-7e33b11723d0|a-7e33b11723d0]]
- r130 · Raw 1024–1027 · PDF page 226 · book page 204 · b01 · navigation · Running heading or folio retained at its original page.
- r131 · Raw 1031–1033 · PDF page 226 · book page 204 · b02 · [[#Evidence r131|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r132 · Raw 1037–1039 · PDF page 226 · book page 204 · b03 · [[#Evidence r132|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r133 · Raw 1043–1046 · PDF page 226 · book page 204 · b04 · [[#Evidence r133|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r134 · Raw 1050–1052 · PDF page 226 · book page 204 · b05 · [[#Evidence r134|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r135 · Raw 1056–1058 · PDF page 226 · book page 204 · b06 · [[#Evidence r135|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r136 · Raw 1062–1064 · PDF page 226 · book page 204 · b07 · [[#Evidence r136|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r137 · Raw 1068–1070 · PDF page 226 · book page 204 · b08 · [[#Evidence r137|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r138 · Raw 1074–1077 · PDF page 226 · book page 204 · b09 · [[#Evidence r138|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r139 · Raw 1081–1083 · PDF page 226 · book page 204 · b10 · [[#Evidence r139|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r140 · Raw 1087–1089 · PDF page 226 · book page 204 · b11 · [[#Evidence r140|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r141 · Raw 1093–1096 · PDF page 226 · book page 204 · b12 · [[#Evidence r141|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r142 · Raw 1100–1102 · PDF page 226 · book page 204 · b13 · [[#Evidence r142|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r143 · Raw 1106–1109 · PDF page 226 · book page 204 · b14 · [[#Evidence r143|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r144 · Raw 1113–1116 · PDF page 226 · book page 204 · b15 · [[#Evidence r144|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r145 · Raw 1120–1123 · PDF page 226 · book page 204 · b16 · [[#Evidence r145|evidence]] for [[#^a-e3996118e71f|a-e3996118e71f]] [[#^a-8e2c3b5d70ae|a-8e2c3b5d70ae]] [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r146 · Raw 1127–1131 · PDF page 226 · book page 204 · b17 · [[#Evidence r146|evidence]] for [[#^a-e3996118e71f|a-e3996118e71f]] [[#^a-8e2c3b5d70ae|a-8e2c3b5d70ae]] [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r147 · Raw 1135–1150 · PDF page 226 · book page 204 · b18 · [[#Evidence r147|evidence]] for [[#^a-3f7840cfa769|a-3f7840cfa769]] [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r148 · Raw 1154–1157 · PDF page 226 · book page 204 · b19 · [[#Evidence r148|evidence]] for [[#^a-8f41f9ff9408|a-8f41f9ff9408]]
- r149 · Raw 1161–1166 · PDF page 226 · book page 204 · b20 · [[#Evidence r149|evidence]] for [[#^a-8f41f9ff9408|a-8f41f9ff9408]] [[#^a-b97546327b9f|a-b97546327b9f]] [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r150 · Raw 1170–1170 · PDF page 226 · book page 204 · visual evidence · [[#Evidence r150|evidence]] for [[#^a-5bf2aa9c6601|a-5bf2aa9c6601]]
- r151 · Raw 1174–1177 · PDF page 227 · book page 205 · b01 · navigation · Running heading or folio retained at its original page.
- r152 · Raw 1181–1183 · PDF page 227 · book page 205 · b02 · [[#Evidence r152|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r153 · Raw 1187–1189 · PDF page 227 · book page 205 · b03 · [[#Evidence r153|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r154 · Raw 1193–1196 · PDF page 227 · book page 205 · b04 · [[#Evidence r154|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r155 · Raw 1200–1202 · PDF page 227 · book page 205 · b05 · [[#Evidence r155|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r156 · Raw 1206–1209 · PDF page 227 · book page 205 · b06 · [[#Evidence r156|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r157 · Raw 1213–1216 · PDF page 227 · book page 205 · b07 · [[#Evidence r157|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r158 · Raw 1220–1228 · PDF page 227 · book page 205 · b08 · [[#Evidence r158|evidence]] for [[#^a-8f41f9ff9408|a-8f41f9ff9408]] [[#^a-b97546327b9f|a-b97546327b9f]] [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r159 · Raw 1232–1235 · PDF page 227 · book page 205 · b09 · [[#Evidence r159|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r160 · Raw 1239–1241 · PDF page 227 · book page 205 · b10 · [[#Evidence r160|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r161 · Raw 1245–1248 · PDF page 227 · book page 205 · b11 · [[#Evidence r161|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r162 · Raw 1252–1254 · PDF page 227 · book page 205 · b12 · [[#Evidence r162|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r163 · Raw 1258–1260 · PDF page 227 · book page 205 · b13 · [[#Evidence r163|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r164 · Raw 1264–1266 · PDF page 227 · book page 205 · b14 · [[#Evidence r164|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r165 · Raw 1270–1272 · PDF page 227 · book page 205 · b15 · [[#Evidence r165|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r166 · Raw 1276–1278 · PDF page 227 · book page 205 · b16 · [[#Evidence r166|evidence]] for [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r167 · Raw 1282–1286 · PDF page 227 · book page 205 · b17 · [[#Evidence r167|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r168 · Raw 1290–1297 · PDF page 227 · book page 205 · b18 · [[#Evidence r168|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-bb0e5f7cff18|a-bb0e5f7cff18]]
- r169 · Raw 1301–1308 · PDF page 227 · book page 205 · b19 · [[#Evidence r169|evidence]] for [[#^a-2a5f1c14aeb8|a-2a5f1c14aeb8]] [[#^a-de93c355dccd|a-de93c355dccd]]
- r170 · Raw 1312–1315 · PDF page 227 · book page 205 · b20 · [[#Evidence r170|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r171 · Raw 1319–1321 · PDF page 227 · book page 205 · b21 · [[#Evidence r171|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r172 · Raw 1325–1327 · PDF page 227 · book page 205 · b22 · [[#Evidence r172|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r173 · Raw 1331–1333 · PDF page 227 · book page 205 · b23 · [[#Evidence r173|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r174 · Raw 1337–1339 · PDF page 227 · book page 205 · b24 · [[#Evidence r174|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r175 · Raw 1343–1345 · PDF page 227 · book page 205 · b25 · [[#Evidence r175|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r176 · Raw 1349–1351 · PDF page 227 · book page 205 · b26 · [[#Evidence r176|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r177 · Raw 1355–1357 · PDF page 227 · book page 205 · b27 · [[#Evidence r177|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r178 · Raw 1361–1363 · PDF page 227 · book page 205 · b28 · [[#Evidence r178|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r179 · Raw 1367–1369 · PDF page 227 · book page 205 · b29 · [[#Evidence r179|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r180 · Raw 1373–1375 · PDF page 227 · book page 205 · b30 · [[#Evidence r180|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r181 · Raw 1379–1381 · PDF page 227 · book page 205 · b31 · [[#Evidence r181|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r182 · Raw 1385–1387 · PDF page 227 · book page 205 · b32 · [[#Evidence r182|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r183 · Raw 1391–1393 · PDF page 227 · book page 205 · b33 · [[#Evidence r183|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r184 · Raw 1397–1399 · PDF page 227 · book page 205 · b34 · [[#Evidence r184|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r185 · Raw 1403–1406 · PDF page 227 · book page 205 · b35 · [[#Evidence r185|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r186 · Raw 1410–1413 · PDF page 227 · book page 205 · b36 · [[#Evidence r186|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r187 · Raw 1417–1417 · PDF page 227 · book page 205 · visual evidence · [[#Evidence r187|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r188 · Raw 1421–1424 · PDF page 228 · book page 206 · b01 · navigation · Running heading or folio retained at its original page.
- r189 · Raw 1428–1430 · PDF page 228 · book page 206 · b02 · [[#Evidence r189|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r190 · Raw 1434–1436 · PDF page 228 · book page 206 · b03 · [[#Evidence r190|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r191 · Raw 1440–1444 · PDF page 228 · book page 206 · b04 · [[#Evidence r191|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r192 · Raw 1448–1451 · PDF page 228 · book page 206 · b05 · [[#Evidence r192|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r193 · Raw 1455–1457 · PDF page 228 · book page 206 · b06 · [[#Evidence r193|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r194 · Raw 1461–1463 · PDF page 228 · book page 206 · b07 · [[#Evidence r194|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r195 · Raw 1467–1469 · PDF page 228 · book page 206 · b08 · [[#Evidence r195|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r196 · Raw 1473–1475 · PDF page 228 · book page 206 · b09 · [[#Evidence r196|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r197 · Raw 1479–1482 · PDF page 228 · book page 206 · b10 · [[#Evidence r197|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r198 · Raw 1486–1488 · PDF page 228 · book page 206 · b11 · [[#Evidence r198|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r199 · Raw 1492–1498 · PDF page 228 · book page 206 · b12 · [[#Evidence r199|evidence]] for [[#^a-de93c355dccd|a-de93c355dccd]]
- r200 · Raw 1502–1506 · PDF page 228 · book page 206 · b13 · [[#Evidence r200|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-adb9430327c5|a-adb9430327c5]] [[#^a-de93c355dccd|a-de93c355dccd]]
- r201 · Raw 1510–1512 · PDF page 228 · book page 206 · b14 · [[#Evidence r201|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r202 · Raw 1516–1518 · PDF page 228 · book page 206 · b15 · [[#Evidence r202|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r203 · Raw 1522–1524 · PDF page 228 · book page 206 · b16 · [[#Evidence r203|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r204 · Raw 1528–1531 · PDF page 228 · book page 206 · b17 · [[#Evidence r204|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r205 · Raw 1535–1547 · PDF page 228 · book page 206 · b18 · [[#Evidence r205|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-adb9430327c5|a-adb9430327c5]] [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r206 · Raw 1551–1554 · PDF page 228 · book page 206 · b19 · [[#Evidence r206|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r207 · Raw 1558–1560 · PDF page 228 · book page 206 · b20 · [[#Evidence r207|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r208 · Raw 1564–1566 · PDF page 228 · book page 206 · b21 · [[#Evidence r208|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r209 · Raw 1570–1572 · PDF page 228 · book page 206 · b22 · [[#Evidence r209|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r210 · Raw 1576–1578 · PDF page 228 · book page 206 · b23 · [[#Evidence r210|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r211 · Raw 1582–1584 · PDF page 228 · book page 206 · b24 · [[#Evidence r211|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r212 · Raw 1588–1590 · PDF page 228 · book page 206 · b25 · [[#Evidence r212|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r213 · Raw 1594–1596 · PDF page 228 · book page 206 · b26 · [[#Evidence r213|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r214 · Raw 1600–1602 · PDF page 228 · book page 206 · b27 · [[#Evidence r214|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r215 · Raw 1606–1608 · PDF page 228 · book page 206 · b28 · [[#Evidence r215|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r216 · Raw 1612–1614 · PDF page 228 · book page 206 · b29 · [[#Evidence r216|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r217 · Raw 1618–1620 · PDF page 228 · book page 206 · b30 · [[#Evidence r217|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r218 · Raw 1624–1626 · PDF page 228 · book page 206 · b31 · [[#Evidence r218|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r219 · Raw 1630–1632 · PDF page 228 · book page 206 · b32 · [[#Evidence r219|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r220 · Raw 1636–1638 · PDF page 228 · book page 206 · b33 · [[#Evidence r220|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r221 · Raw 1642–1644 · PDF page 228 · book page 206 · b34 · [[#Evidence r221|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r222 · Raw 1648–1650 · PDF page 228 · book page 206 · b35 · [[#Evidence r222|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r223 · Raw 1654–1656 · PDF page 228 · book page 206 · b36 · [[#Evidence r223|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r224 · Raw 1660–1662 · PDF page 228 · book page 206 · b37 · [[#Evidence r224|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r225 · Raw 1666–1668 · PDF page 228 · book page 206 · b38 · [[#Evidence r225|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r226 · Raw 1672–1674 · PDF page 228 · book page 206 · b39 · [[#Evidence r226|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r227 · Raw 1678–1680 · PDF page 228 · book page 206 · b40 · [[#Evidence r227|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r228 · Raw 1684–1686 · PDF page 228 · book page 206 · b41 · [[#Evidence r228|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r229 · Raw 1690–1692 · PDF page 228 · book page 206 · b42 · [[#Evidence r229|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r230 · Raw 1696–1698 · PDF page 228 · book page 206 · b43 · [[#Evidence r230|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r231 · Raw 1702–1704 · PDF page 228 · book page 206 · b44 · [[#Evidence r231|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r232 · Raw 1708–1710 · PDF page 228 · book page 206 · b45 · [[#Evidence r232|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r233 · Raw 1714–1716 · PDF page 228 · book page 206 · b46 · [[#Evidence r233|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r234 · Raw 1720–1722 · PDF page 228 · book page 206 · b47 · [[#Evidence r234|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r235 · Raw 1726–1728 · PDF page 228 · book page 206 · b48 · [[#Evidence r235|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r236 · Raw 1732–1734 · PDF page 228 · book page 206 · b49 · [[#Evidence r236|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r237 · Raw 1738–1740 · PDF page 228 · book page 206 · b50 · [[#Evidence r237|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r238 · Raw 1744–1746 · PDF page 228 · book page 206 · b51 · [[#Evidence r238|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r239 · Raw 1750–1752 · PDF page 228 · book page 206 · b52 · [[#Evidence r239|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r240 · Raw 1756–1758 · PDF page 228 · book page 206 · b53 · [[#Evidence r240|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r241 · Raw 1762–1765 · PDF page 228 · book page 206 · b54 · [[#Evidence r241|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r242 · Raw 1769–1769 · PDF page 228 · book page 206 · visual evidence · [[#Evidence r242|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r243 · Raw 1773–1776 · PDF page 229 · book page 207 · b01 · navigation · Running heading or folio retained at its original page.
- r244 · Raw 1780–1784 · PDF page 229 · book page 207 · b02 · [[#Evidence r244|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r245 · Raw 1788–1805 · PDF page 229 · book page 207 · b03 · [[#Evidence r245|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r246 · Raw 1809–1811 · PDF page 229 · book page 207 · b04 · [[#Evidence r246|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r247 · Raw 1815–1817 · PDF page 229 · book page 207 · b05 · [[#Evidence r247|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r248 · Raw 1821–1824 · PDF page 229 · book page 207 · b06 · [[#Evidence r248|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r249 · Raw 1828–1830 · PDF page 229 · book page 207 · b07 · [[#Evidence r249|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r250 · Raw 1834–1839 · PDF page 229 · book page 207 · b08 · [[#Evidence r250|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r251 · Raw 1843–1846 · PDF page 229 · book page 207 · b09 · [[#Evidence r251|evidence]] for [[#^a-0b868c8040eb|a-0b868c8040eb]]
- r252 · Raw 1850–1856 · PDF page 229 · book page 207 · b10 · [[#Evidence r252|evidence]] for [[#^a-0b868c8040eb|a-0b868c8040eb]]
- r253 · Raw 1860–1870 · PDF page 229 · book page 207 · b11 · [[#Evidence r253|evidence]] for [[#^a-0b868c8040eb|a-0b868c8040eb]]
- r254 · Raw 1874–1874 · PDF page 229 · book page 207 · visual evidence · [[#Evidence r254|evidence]] for [[#^a-1c0e3e77e45a|a-1c0e3e77e45a]]
- r255 · Raw 1878–1881 · PDF page 230 · book page 208 · b01 · navigation · Running heading or folio retained at its original page.
- r256 · Raw 1885–1888 · PDF page 230 · book page 208 · b02 · [[#Evidence r256|evidence]] for [[#^a-0b868c8040eb|a-0b868c8040eb]]
- r257 · Raw 1892–1894 · PDF page 230 · book page 208 · b03 · [[#Evidence r257|evidence]] for [[#^a-0b868c8040eb|a-0b868c8040eb]]
- r258 · Raw 1898–1907 · PDF page 230 · book page 208 · b04 · [[#Evidence r258|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-0b868c8040eb|a-0b868c8040eb]]
- r259 · Raw 1911–1916 · PDF page 230 · book page 208 · b05 · [[#Evidence r259|evidence]] for [[#^a-bd96d1452a2a|a-bd96d1452a2a]] [[#^a-0b868c8040eb|a-0b868c8040eb]]
- r260 · Raw 1920–1926 · PDF page 230 · book page 208 · b06 · [[#Evidence r260|evidence]] for [[#^a-e3996118e71f|a-e3996118e71f]] [[#^a-8e2c3b5d70ae|a-8e2c3b5d70ae]] [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r261 · Raw 1930–1933 · PDF page 230 · book page 208 · b07 · [[#Evidence r261|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r262 · Raw 1937–1945 · PDF page 230 · book page 208 · b08 · [[#Evidence r262|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r263 · Raw 1949–1951 · PDF page 230 · book page 208 · b09 · [[#Evidence r263|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r264 · Raw 1955–1957 · PDF page 230 · book page 208 · b10 · [[#Evidence r264|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r265 · Raw 1961–1963 · PDF page 230 · book page 208 · b11 · [[#Evidence r265|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r266 · Raw 1967–1973 · PDF page 230 · book page 208 · b12 · [[#Evidence r266|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r267 · Raw 1977–1980 · PDF page 230 · book page 208 · b13 · [[#Evidence r267|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r268 · Raw 1984–1986 · PDF page 230 · book page 208 · b14 · [[#Evidence r268|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r269 · Raw 1990–1992 · PDF page 230 · book page 208 · b15 · [[#Evidence r269|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r270 · Raw 1996–1998 · PDF page 230 · book page 208 · b16 · [[#Evidence r270|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r271 · Raw 2002–2006 · PDF page 230 · book page 208 · b17 · [[#Evidence r271|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r272 · Raw 2010–2012 · PDF page 230 · book page 208 · b18 · [[#Evidence r272|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r273 · Raw 2016–2018 · PDF page 230 · book page 208 · b19 · [[#Evidence r273|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r274 · Raw 2022–2024 · PDF page 230 · book page 208 · b20 · [[#Evidence r274|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r275 · Raw 2028–2030 · PDF page 230 · book page 208 · b21 · [[#Evidence r275|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r276 · Raw 2034–2036 · PDF page 230 · book page 208 · b22 · [[#Evidence r276|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r277 · Raw 2040–2042 · PDF page 230 · book page 208 · b23 · [[#Evidence r277|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r278 · Raw 2046–2048 · PDF page 230 · book page 208 · b24 · [[#Evidence r278|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r279 · Raw 2052–2054 · PDF page 230 · book page 208 · b25 · [[#Evidence r279|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r280 · Raw 2058–2060 · PDF page 230 · book page 208 · b26 · [[#Evidence r280|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r281 · Raw 2064–2068 · PDF page 230 · book page 208 · b27 · [[#Evidence r281|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r282 · Raw 2072–2074 · PDF page 230 · book page 208 · b28 · [[#Evidence r282|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r283 · Raw 2078–2080 · PDF page 230 · book page 208 · b29 · [[#Evidence r283|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r284 · Raw 2084–2086 · PDF page 230 · book page 208 · b30 · [[#Evidence r284|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r285 · Raw 2090–2092 · PDF page 230 · book page 208 · b31 · [[#Evidence r285|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r286 · Raw 2096–2098 · PDF page 230 · book page 208 · b32 · [[#Evidence r286|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r287 · Raw 2102–2110 · PDF page 230 · book page 208 · b33 · [[#Evidence r287|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r288 · Raw 2114–2119 · PDF page 230 · book page 208 · b34 · [[#Evidence r288|evidence]] for [[#^a-8e2c3b5d70ae|a-8e2c3b5d70ae]] [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r289 · Raw 2123–2123 · PDF page 230 · book page 208 · visual evidence · [[#Evidence r289|evidence]] for [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r290 · Raw 2127–2130 · PDF page 231 · book page 209 · b01 · navigation · Running heading or folio retained at its original page.
- r291 · Raw 2134–2142 · PDF page 231 · book page 209 · b02 · [[#Evidence r291|evidence]] for [[#^a-858585d18de0|a-858585d18de0]] [[#^a-e5d8b95d8927|a-e5d8b95d8927]]
- r292 · Raw 2146–2150 · PDF page 231 · book page 209 · b03 · [[#Evidence r292|evidence]] for [[#^a-858585d18de0|a-858585d18de0]] [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r293 · Raw 2154–2156 · PDF page 231 · book page 209 · b04 · [[#Evidence r293|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r294 · Raw 2160–2166 · PDF page 231 · book page 209 · b05 · [[#Evidence r294|evidence]] for [[#^a-858585d18de0|a-858585d18de0]] [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r295 · Raw 2170–2172 · PDF page 231 · book page 209 · b06 · [[#Evidence r295|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r296 · Raw 2176–2195 · PDF page 231 · book page 209 · b07 · [[#Evidence r296|evidence]] for [[#^a-acc56a4cca5d|a-acc56a4cca5d]] [[#^a-b181431786c1|a-b181431786c1]] [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r297 · Raw 2199–2208 · PDF page 231 · book page 209 · b08 · [[#Evidence r297|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r298 · Raw 2212–2214 · PDF page 231 · book page 209 · b09 · [[#Evidence r298|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r299 · Raw 2218–2221 · PDF page 231 · book page 209 · b10 · [[#Evidence r299|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r300 · Raw 2225–2227 · PDF page 231 · book page 209 · b11 · [[#Evidence r300|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r301 · Raw 2231–2233 · PDF page 231 · book page 209 · b12 · [[#Evidence r301|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r302 · Raw 2237–2239 · PDF page 231 · book page 209 · b13 · [[#Evidence r302|evidence]] for [[#^a-0d9ab40b5009|a-0d9ab40b5009]] [[#^a-47f961eac87b|a-47f961eac87b]]
- r303 · Raw 2243–2246 · PDF page 231 · book page 209 · b14 · [[#Evidence r303|evidence]] for [[#^a-0d9ab40b5009|a-0d9ab40b5009]]
- r304 · Raw 2250–2250 · PDF page 231 · book page 209 · visual evidence · [[#Evidence r304|evidence]] for [[#^a-ec0e0530ece7|a-ec0e0530ece7]]
- r305 · Raw 2254–2257 · PDF page 232 · book page 210 · b01 · navigation · Running heading or folio retained at its original page.
- r306 · Raw 2261–2264 · PDF page 232 · book page 210 · b02 · [[#Evidence r306|evidence]] for [[#^a-d44b89d3f1cf|a-d44b89d3f1cf]]
- r307 · Raw 2268–2279 · PDF page 232 · book page 210 · b03 · [[#Evidence r307|evidence]] for [[#^a-d44b89d3f1cf|a-d44b89d3f1cf]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r308 · Raw 2283–2294 · PDF page 232 · book page 210 · b04 · [[#Evidence r308|evidence]] for [[#^a-d44b89d3f1cf|a-d44b89d3f1cf]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r309 · Raw 2298–2301 · PDF page 232 · book page 210 · b05 · navigation · Part, chapter, or section heading.
- r310 · Raw 2305–2310 · PDF page 232 · book page 210 · b06 · [[#Evidence r310|evidence]] for [[#^a-d44b89d3f1cf|a-d44b89d3f1cf]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r311 · Raw 2314–2321 · PDF page 232 · book page 210 · b07 · [[#Evidence r311|evidence]] for [[#^a-f8efe8783bcc|a-f8efe8783bcc]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r312 · Raw 2325–2330 · PDF page 232 · book page 210 · b08 · [[#Evidence r312|evidence]] for [[#^a-f8efe8783bcc|a-f8efe8783bcc]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r313 · Raw 2334–2341 · PDF page 232 · book page 210 · b09 · [[#Evidence r313|evidence]] for [[#^a-f8efe8783bcc|a-f8efe8783bcc]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r314 · Raw 2345–2352 · PDF page 232 · book page 210 · b10 · [[#Evidence r314|evidence]] for [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r315 · Raw 2356–2356 · PDF page 232 · book page 210 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r316 · Raw 2360–2363 · PDF page 233 · book page 211 · b01 · navigation · Running heading or folio retained at its original page.
- r317 · Raw 2367–2373 · PDF page 233 · book page 211 · b02 · [[#Evidence r317|evidence]] for [[#^a-d44b89d3f1cf|a-d44b89d3f1cf]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r318 · Raw 2377–2381 · PDF page 233 · book page 211 · b03 · [[#Evidence r318|evidence]] for [[#^a-d44b89d3f1cf|a-d44b89d3f1cf]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r319 · Raw 2385–2387 · PDF page 233 · book page 211 · b04 · [[#Evidence r319|evidence]] for [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r320 · Raw 2391–2393 · PDF page 233 · book page 211 · b05 · [[#Evidence r320|evidence]] for [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r321 · Raw 2397–2401 · PDF page 233 · book page 211 · b06 · [[#Evidence r321|evidence]] for [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r322 · Raw 2405–2409 · PDF page 233 · book page 211 · b07 · [[#Evidence r322|evidence]] for [[#^a-d44b89d3f1cf|a-d44b89d3f1cf]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r323 · Raw 2413–2421 · PDF page 233 · book page 211 · b08 · [[#Evidence r323|evidence]] for [[#^a-f8efe8783bcc|a-f8efe8783bcc]] [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r324 · Raw 2425–2428 · PDF page 233 · book page 211 · b09 · [[#Evidence r324|evidence]] for [[#^a-0d9ab40b5009|a-0d9ab40b5009]]
- r325 · Raw 2432–2434 · PDF page 233 · book page 211 · b10 · [[#Evidence r325|evidence]] for [[#^a-0d9ab40b5009|a-0d9ab40b5009]]
- r326 · Raw 2438–2442 · PDF page 233 · book page 211 · b11 · [[#Evidence r326|evidence]] for [[#^a-0d9ab40b5009|a-0d9ab40b5009]]
- r327 · Raw 2446–2452 · PDF page 233 · book page 211 · b12 · [[#Evidence r327|evidence]] for [[#^a-0d9ab40b5009|a-0d9ab40b5009]]
- r328 · Raw 2456–2459 · PDF page 233 · book page 211 · b13 · navigation · Part, chapter, or section heading.
- r329 · Raw 2463–2474 · PDF page 233 · book page 211 · b14 · [[#Evidence r329|evidence]] for [[#^a-9df5c58d9212|a-9df5c58d9212]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r330 · Raw 2478–2484 · PDF page 233 · book page 211 · b15 · [[#Evidence r330|evidence]] for [[#^a-9df5c58d9212|a-9df5c58d9212]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r331 · Raw 2488–2488 · PDF page 233 · book page 211 · visual evidence · [[#Evidence r331|evidence]] for [[#^a-30a61ef6d841|a-30a61ef6d841]]
- r332 · Raw 2492–2495 · PDF page 234 · book page 212 · b01 · navigation · Running heading or folio retained at its original page.
- r333 · Raw 2499–2503 · PDF page 234 · book page 212 · b02 · [[#Evidence r333|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r334 · Raw 2507–2521 · PDF page 234 · book page 212 · b03 · [[#Evidence r334|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r335 · Raw 2525–2529 · PDF page 234 · book page 212 · b04 · [[#Evidence r335|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r336 · Raw 2533–2535 · PDF page 234 · book page 212 · b05 · [[#Evidence r336|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r337 · Raw 2539–2542 · PDF page 234 · book page 212 · b06 · [[#Evidence r337|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r338 · Raw 2546–2549 · PDF page 234 · book page 212 · b07 · [[#Evidence r338|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r339 · Raw 2553–2556 · PDF page 234 · book page 212 · b08 · [[#Evidence r339|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r340 · Raw 2560–2563 · PDF page 234 · book page 212 · b09 · [[#Evidence r340|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r341 · Raw 2567–2570 · PDF page 234 · book page 212 · b10 · [[#Evidence r341|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r342 · Raw 2574–2576 · PDF page 234 · book page 212 · b11 · [[#Evidence r342|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r343 · Raw 2580–2582 · PDF page 234 · book page 212 · b12 · [[#Evidence r343|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r344 · Raw 2586–2588 · PDF page 234 · book page 212 · b13 · [[#Evidence r344|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r345 · Raw 2592–2594 · PDF page 234 · book page 212 · b14 · [[#Evidence r345|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r346 · Raw 2598–2600 · PDF page 234 · book page 212 · b15 · [[#Evidence r346|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r347 · Raw 2604–2606 · PDF page 234 · book page 212 · b16 · [[#Evidence r347|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r348 · Raw 2610–2612 · PDF page 234 · book page 212 · b17 · [[#Evidence r348|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r349 · Raw 2616–2618 · PDF page 234 · book page 212 · b18 · [[#Evidence r349|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r350 · Raw 2622–2624 · PDF page 234 · book page 212 · b19 · [[#Evidence r350|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r351 · Raw 2628–2630 · PDF page 234 · book page 212 · b20 · [[#Evidence r351|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r352 · Raw 2634–2636 · PDF page 234 · book page 212 · b21 · [[#Evidence r352|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r353 · Raw 2640–2642 · PDF page 234 · book page 212 · b22 · [[#Evidence r353|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r354 · Raw 2646–2648 · PDF page 234 · book page 212 · b23 · [[#Evidence r354|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r355 · Raw 2652–2654 · PDF page 234 · book page 212 · b24 · [[#Evidence r355|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r356 · Raw 2658–2660 · PDF page 234 · book page 212 · b25 · [[#Evidence r356|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r357 · Raw 2664–2666 · PDF page 234 · book page 212 · b26 · [[#Evidence r357|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r358 · Raw 2670–2672 · PDF page 234 · book page 212 · b27 · [[#Evidence r358|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r359 · Raw 2676–2678 · PDF page 234 · book page 212 · b28 · [[#Evidence r359|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r360 · Raw 2682–2684 · PDF page 234 · book page 212 · b29 · [[#Evidence r360|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r361 · Raw 2688–2690 · PDF page 234 · book page 212 · b30 · [[#Evidence r361|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r362 · Raw 2694–2696 · PDF page 234 · book page 212 · b31 · [[#Evidence r362|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r363 · Raw 2700–2702 · PDF page 234 · book page 212 · b32 · [[#Evidence r363|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r364 · Raw 2706–2708 · PDF page 234 · book page 212 · b33 · [[#Evidence r364|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r365 · Raw 2712–2714 · PDF page 234 · book page 212 · b34 · [[#Evidence r365|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r366 · Raw 2718–2720 · PDF page 234 · book page 212 · b35 · [[#Evidence r366|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r367 · Raw 2724–2726 · PDF page 234 · book page 212 · b36 · [[#Evidence r367|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r368 · Raw 2730–2732 · PDF page 234 · book page 212 · b37 · [[#Evidence r368|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r369 · Raw 2736–2738 · PDF page 234 · book page 212 · b38 · [[#Evidence r369|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r370 · Raw 2742–2744 · PDF page 234 · book page 212 · b39 · [[#Evidence r370|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r371 · Raw 2748–2750 · PDF page 234 · book page 212 · b40 · [[#Evidence r371|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r372 · Raw 2754–2756 · PDF page 234 · book page 212 · b41 · [[#Evidence r372|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r373 · Raw 2760–2762 · PDF page 234 · book page 212 · b42 · [[#Evidence r373|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r374 · Raw 2766–2768 · PDF page 234 · book page 212 · b43 · [[#Evidence r374|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r375 · Raw 2772–2774 · PDF page 234 · book page 212 · b44 · [[#Evidence r375|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r376 · Raw 2778–2780 · PDF page 234 · book page 212 · b45 · [[#Evidence r376|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r377 · Raw 2784–2786 · PDF page 234 · book page 212 · b46 · [[#Evidence r377|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r378 · Raw 2790–2803 · PDF page 234 · book page 212 · b47 · [[#Evidence r378|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r379 · Raw 2807–2811 · PDF page 234 · book page 212 · b48 · [[#Evidence r379|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r380 · Raw 2815–2831 · PDF page 234 · book page 212 · b49 · [[#Evidence r380|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r381 · Raw 2835–2851 · PDF page 234 · book page 212 · b50 · [[#Evidence r381|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r382 · Raw 2855–2871 · PDF page 234 · book page 212 · b51 · [[#Evidence r382|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r383 · Raw 2875–2878 · PDF page 234 · book page 212 · b52 · [[#Evidence r383|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r384 · Raw 2882–2885 · PDF page 234 · book page 212 · b53 · [[#Evidence r384|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r385 · Raw 2889–2893 · PDF page 234 · book page 212 · b54 · [[#Evidence r385|evidence]] for [[#^a-9df5c58d9212|a-9df5c58d9212]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r386 · Raw 2897–2900 · PDF page 234 · book page 212 · b55 · [[#Evidence r386|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r387 · Raw 2904–2906 · PDF page 234 · book page 212 · b56 · [[#Evidence r387|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r388 · Raw 2910–2912 · PDF page 234 · book page 212 · b57 · [[#Evidence r388|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r389 · Raw 2916–2918 · PDF page 234 · book page 212 · b58 · [[#Evidence r389|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r390 · Raw 2922–2924 · PDF page 234 · book page 212 · b59 · [[#Evidence r390|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r391 · Raw 2928–2931 · PDF page 234 · book page 212 · b60 · [[#Evidence r391|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r392 · Raw 2935–2938 · PDF page 234 · book page 212 · b61 · [[#Evidence r392|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r393 · Raw 2942–2942 · PDF page 234 · book page 212 · visual evidence · [[#Evidence r393|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r394 · Raw 2946–2949 · PDF page 235 · book page 213 · b01 · navigation · Running heading or folio retained at its original page.
- r395 · Raw 2953–2958 · PDF page 235 · book page 213 · b02 · [[#Evidence r395|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r396 · Raw 2962–2964 · PDF page 235 · book page 213 · b03 · [[#Evidence r396|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r397 · Raw 2968–2972 · PDF page 235 · book page 213 · b04 · [[#Evidence r397|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r398 · Raw 2976–2985 · PDF page 235 · book page 213 · b05 · [[#Evidence r398|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r399 · Raw 2989–2991 · PDF page 235 · book page 213 · b06 · [[#Evidence r399|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r400 · Raw 2995–2998 · PDF page 235 · book page 213 · b07 · [[#Evidence r400|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r401 · Raw 3002–3005 · PDF page 235 · book page 213 · b08 · [[#Evidence r401|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r402 · Raw 3009–3011 · PDF page 235 · book page 213 · b09 · [[#Evidence r402|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r403 · Raw 3015–3017 · PDF page 235 · book page 213 · b10 · [[#Evidence r403|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r404 · Raw 3021–3023 · PDF page 235 · book page 213 · b11 · [[#Evidence r404|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r405 · Raw 3027–3029 · PDF page 235 · book page 213 · b12 · [[#Evidence r405|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r406 · Raw 3033–3035 · PDF page 235 · book page 213 · b13 · [[#Evidence r406|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r407 · Raw 3039–3041 · PDF page 235 · book page 213 · b14 · [[#Evidence r407|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r408 · Raw 3045–3047 · PDF page 235 · book page 213 · b15 · [[#Evidence r408|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r409 · Raw 3051–3054 · PDF page 235 · book page 213 · b16 · [[#Evidence r409|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r410 · Raw 3058–3061 · PDF page 235 · book page 213 · b17 · [[#Evidence r410|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r411 · Raw 3065–3068 · PDF page 235 · book page 213 · b18 · [[#Evidence r411|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r412 · Raw 3072–3076 · PDF page 235 · book page 213 · b19 · [[#Evidence r412|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r413 · Raw 3080–3082 · PDF page 235 · book page 213 · b20 · [[#Evidence r413|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r414 · Raw 3086–3090 · PDF page 235 · book page 213 · b21 · [[#Evidence r414|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r415 · Raw 3094–3096 · PDF page 235 · book page 213 · b22 · [[#Evidence r415|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r416 · Raw 3100–3104 · PDF page 235 · book page 213 · b23 · [[#Evidence r416|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r417 · Raw 3108–3110 · PDF page 235 · book page 213 · b24 · [[#Evidence r417|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r418 · Raw 3114–3116 · PDF page 235 · book page 213 · b25 · [[#Evidence r418|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r419 · Raw 3120–3122 · PDF page 235 · book page 213 · b26 · [[#Evidence r419|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r420 · Raw 3126–3128 · PDF page 235 · book page 213 · b27 · [[#Evidence r420|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r421 · Raw 3132–3135 · PDF page 235 · book page 213 · b28 · [[#Evidence r421|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r422 · Raw 3139–3141 · PDF page 235 · book page 213 · b29 · [[#Evidence r422|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r423 · Raw 3145–3147 · PDF page 235 · book page 213 · b30 · [[#Evidence r423|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r424 · Raw 3151–3153 · PDF page 235 · book page 213 · b31 · [[#Evidence r424|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r425 · Raw 3157–3159 · PDF page 235 · book page 213 · b32 · [[#Evidence r425|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r426 · Raw 3163–3165 · PDF page 235 · book page 213 · b33 · [[#Evidence r426|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r427 · Raw 3169–3172 · PDF page 235 · book page 213 · b34 · [[#Evidence r427|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r428 · Raw 3176–3179 · PDF page 235 · book page 213 · b35 · [[#Evidence r428|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r429 · Raw 3183–3186 · PDF page 235 · book page 213 · b36 · [[#Evidence r429|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r430 · Raw 3190–3192 · PDF page 235 · book page 213 · b37 · [[#Evidence r430|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r431 · Raw 3196–3200 · PDF page 235 · book page 213 · b38 · [[#Evidence r431|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r432 · Raw 3204–3206 · PDF page 235 · book page 213 · b39 · [[#Evidence r432|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r433 · Raw 3210–3214 · PDF page 235 · book page 213 · b40 · [[#Evidence r433|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r434 · Raw 3218–3220 · PDF page 235 · book page 213 · b41 · [[#Evidence r434|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r435 · Raw 3224–3228 · PDF page 235 · book page 213 · b42 · [[#Evidence r435|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r436 · Raw 3232–3238 · PDF page 235 · book page 213 · b43 · [[#Evidence r436|evidence]] for [[#^a-9df5c58d9212|a-9df5c58d9212]] [[#^a-5abf1f378330|a-5abf1f378330]]
- r437 · Raw 3242–3244 · PDF page 235 · book page 213 · b44 · [[#Evidence r437|evidence]] for [[#^a-5abf1f378330|a-5abf1f378330]]
- r438 · Raw 3248–3250 · PDF page 235 · book page 213 · b45 · [[#Evidence r438|evidence]] for [[#^a-5abf1f378330|a-5abf1f378330]]
- r439 · Raw 3254–3257 · PDF page 235 · book page 213 · b46 · [[#Evidence r439|evidence]] for [[#^a-5abf1f378330|a-5abf1f378330]]
- r440 · Raw 3261–3263 · PDF page 235 · book page 213 · b47 · [[#Evidence r440|evidence]] for [[#^a-5abf1f378330|a-5abf1f378330]]
- r441 · Raw 3267–3267 · PDF page 235 · book page 213 · visual evidence · [[#Evidence r441|evidence]] for [[#^a-a2fbcd4e5dbb|a-a2fbcd4e5dbb]]
- r442 · Raw 3271–3274 · PDF page 236 · book page 214 · b01 · navigation · Running heading or folio retained at its original page.
- r443 · Raw 3278–3284 · PDF page 236 · book page 214 · b02 · [[#Evidence r443|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-5abf1f378330|a-5abf1f378330]]
- r444 · Raw 3288–3303 · PDF page 236 · book page 214 · b03 · [[#Evidence r444|evidence]] for [[#^a-0c4257930596|a-0c4257930596]] [[#^a-5abf1f378330|a-5abf1f378330]]
- r445 · Raw 3307–3311 · PDF page 236 · book page 214 · b04 · [[#Evidence r445|evidence]] for [[#^a-cede436b566a|a-cede436b566a]] [[#^a-c7acacb6fb15|a-c7acacb6fb15]] [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]] [[#^a-00ea377c9a9a|a-00ea377c9a9a]]
- r446 · Raw 3315–3317 · PDF page 236 · book page 214 · b05 · [[#Evidence r446|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r447 · Raw 3321–3323 · PDF page 236 · book page 214 · b06 · [[#Evidence r447|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r448 · Raw 3327–3329 · PDF page 236 · book page 214 · b07 · [[#Evidence r448|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r449 · Raw 3333–3335 · PDF page 236 · book page 214 · b08 · [[#Evidence r449|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r450 · Raw 3339–3344 · PDF page 236 · book page 214 · b09 · [[#Evidence r450|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r451 · Raw 3348–3350 · PDF page 236 · book page 214 · b10 · [[#Evidence r451|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r452 · Raw 3354–3356 · PDF page 236 · book page 214 · b11 · [[#Evidence r452|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r453 · Raw 3360–3362 · PDF page 236 · book page 214 · b12 · [[#Evidence r453|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r454 · Raw 3366–3371 · PDF page 236 · book page 214 · b13 · [[#Evidence r454|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r455 · Raw 3375–3381 · PDF page 236 · book page 214 · b14 · [[#Evidence r455|evidence]] for [[#^a-cede436b566a|a-cede436b566a]] [[#^a-c7acacb6fb15|a-c7acacb6fb15]] [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]] [[#^a-00ea377c9a9a|a-00ea377c9a9a]]
- r456 · Raw 3385–3389 · PDF page 236 · book page 214 · b15 · [[#Evidence r456|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r457 · Raw 3393–3393 · PDF page 236 · book page 214 · visual evidence · [[#Evidence r457|evidence]] for [[#^a-86148f80861c|a-86148f80861c]] [[#^a-a56dd9515ff9|a-a56dd9515ff9]] [[#^a-f42921970321|a-f42921970321]]
- r458 · Raw 3397–3400 · PDF page 237 · book page 215 · b01 · navigation · Running heading or folio retained at its original page.
- r459 · Raw 3404–3407 · PDF page 237 · book page 215 · b02 · navigation · Part, chapter, or section heading.
- r460 · Raw 3411–3413 · PDF page 237 · book page 215 · b03 · [[#Evidence r460|evidence]] for [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r461 · Raw 3417–3423 · PDF page 237 · book page 215 · b04 · [[#Evidence r461|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r462 · Raw 3427–3429 · PDF page 237 · book page 215 · b05 · [[#Evidence r462|evidence]] for [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r463 · Raw 3433–3443 · PDF page 237 · book page 215 · b06 · [[#Evidence r463|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r464 · Raw 3447–3449 · PDF page 237 · book page 215 · b07 · [[#Evidence r464|evidence]] for [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r465 · Raw 3453–3461 · PDF page 237 · book page 215 · b08 · [[#Evidence r465|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r466 · Raw 3465–3477 · PDF page 237 · book page 215 · b09 · [[#Evidence r466|evidence]] for [[#^a-4ce47a57f5f9|a-4ce47a57f5f9]] [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r467 · Raw 3481–3485 · PDF page 237 · book page 215 · b10 · [[#Evidence r467|evidence]] for [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r468 · Raw 3489–3493 · PDF page 237 · book page 215 · b11 · [[#Evidence r468|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r469 · Raw 3497–3497 · PDF page 237 · book page 215 · visual evidence · [[#Evidence r469|evidence]] for [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r470 · Raw 3501–3504 · PDF page 238 · book page 216 · b01 · navigation · Running heading or folio retained at its original page.
- r471 · Raw 3508–3512 · PDF page 238 · book page 216 · b02 · [[#Evidence r471|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r472 · Raw 3516–3523 · PDF page 238 · book page 216 · b03 · [[#Evidence r472|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-28482dec6bfc|a-28482dec6bfc]]
- r473 · Raw 3527–3533 · PDF page 238 · book page 216 · b04 · [[#Evidence r473|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-e8a76b07dd1a|a-e8a76b07dd1a]] [[#^a-ee38b4b2f116|a-ee38b4b2f116]] [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r474 · Raw 3537–3543 · PDF page 238 · book page 216 · b05 · [[#Evidence r474|evidence]] for [[#^a-4ce47a57f5f9|a-4ce47a57f5f9]] [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r475 · Raw 3547–3556 · PDF page 238 · book page 216 · b06 · [[#Evidence r475|evidence]] for [[#^a-4ce47a57f5f9|a-4ce47a57f5f9]] [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r476 · Raw 3560–3563 · PDF page 238 · book page 216 · b07 · [[#Evidence r476|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r477 · Raw 3567–3570 · PDF page 238 · book page 216 · b08 · [[#Evidence r477|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r478 · Raw 3574–3576 · PDF page 238 · book page 216 · b09 · [[#Evidence r478|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r479 · Raw 3580–3582 · PDF page 238 · book page 216 · b10 · [[#Evidence r479|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r480 · Raw 3586–3588 · PDF page 238 · book page 216 · b11 · [[#Evidence r480|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r481 · Raw 3592–3594 · PDF page 238 · book page 216 · b12 · [[#Evidence r481|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r482 · Raw 3598–3600 · PDF page 238 · book page 216 · b13 · [[#Evidence r482|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r483 · Raw 3604–3606 · PDF page 238 · book page 216 · b14 · [[#Evidence r483|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r484 · Raw 3610–3612 · PDF page 238 · book page 216 · b15 · [[#Evidence r484|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r485 · Raw 3616–3618 · PDF page 238 · book page 216 · b16 · [[#Evidence r485|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r486 · Raw 3622–3624 · PDF page 238 · book page 216 · b17 · [[#Evidence r486|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r487 · Raw 3628–3631 · PDF page 238 · book page 216 · b18 · [[#Evidence r487|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r488 · Raw 3635–3638 · PDF page 238 · book page 216 · b19 · [[#Evidence r488|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r489 · Raw 3642–3645 · PDF page 238 · book page 216 · b20 · [[#Evidence r489|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r490 · Raw 3649–3652 · PDF page 238 · book page 216 · b21 · [[#Evidence r490|evidence]] for [[#^a-2b8805d3b30d|a-2b8805d3b30d]] [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r491 · Raw 3656–3656 · PDF page 238 · book page 216 · visual evidence · [[#Evidence r491|evidence]] for [[#^a-86fd6e2f0be6|a-86fd6e2f0be6]]
- r492 · Raw 3660–3663 · PDF page 239 · book page 217 · b01 · navigation · Running heading or folio retained at its original page.
- r493 · Raw 3667–3670 · PDF page 239 · book page 217 · b02 · navigation · Part, chapter, or section heading.
- r494 · Raw 3674–3678 · PDF page 239 · book page 217 · b03 · [[#Evidence r494|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r495 · Raw 3682–3686 · PDF page 239 · book page 217 · b04 · [[#Evidence r495|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r496 · Raw 3690–3697 · PDF page 239 · book page 217 · b05 · [[#Evidence r496|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r497 · Raw 3701–3703 · PDF page 239 · book page 217 · b06 · [[#Evidence r497|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r498 · Raw 3707–3712 · PDF page 239 · book page 217 · b07 · [[#Evidence r498|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r499 · Raw 3716–3720 · PDF page 239 · book page 217 · b08 · [[#Evidence r499|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r500 · Raw 3724–3726 · PDF page 239 · book page 217 · b09 · [[#Evidence r500|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r501 · Raw 3730–3733 · PDF page 239 · book page 217 · b10 · [[#Evidence r501|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r502 · Raw 3737–3739 · PDF page 239 · book page 217 · b11 · [[#Evidence r502|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r503 · Raw 3743–3746 · PDF page 239 · book page 217 · b12 · [[#Evidence r503|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r504 · Raw 3750–3753 · PDF page 239 · book page 217 · b13 · [[#Evidence r504|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r505 · Raw 3757–3760 · PDF page 239 · book page 217 · b14 · [[#Evidence r505|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r506 · Raw 3764–3775 · PDF page 239 · book page 217 · b15 · [[#Evidence r506|evidence]] for [[#^a-a0c8a1605044|a-a0c8a1605044]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r507 · Raw 3779–3784 · PDF page 239 · book page 217 · b16 · [[#Evidence r507|evidence]] for [[#^a-a0c8a1605044|a-a0c8a1605044]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r508 · Raw 3788–3788 · PDF page 239 · book page 217 · visual evidence · [[#Evidence r508|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r509 · Raw 3792–3795 · PDF page 240 · book page 218 · b01 · navigation · Running heading or folio retained at its original page.
- r510 · Raw 3799–3801 · PDF page 240 · book page 218 · b02 · [[#Evidence r510|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r511 · Raw 3805–3807 · PDF page 240 · book page 218 · b03 · [[#Evidence r511|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r512 · Raw 3811–3813 · PDF page 240 · book page 218 · b04 · [[#Evidence r512|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r513 · Raw 3817–3819 · PDF page 240 · book page 218 · b05 · [[#Evidence r513|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r514 · Raw 3823–3825 · PDF page 240 · book page 218 · b06 · [[#Evidence r514|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r515 · Raw 3829–3833 · PDF page 240 · book page 218 · b07 · [[#Evidence r515|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r516 · Raw 3837–3839 · PDF page 240 · book page 218 · b08 · [[#Evidence r516|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r517 · Raw 3843–3845 · PDF page 240 · book page 218 · b09 · [[#Evidence r517|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r518 · Raw 3849–3851 · PDF page 240 · book page 218 · b10 · [[#Evidence r518|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r519 · Raw 3855–3857 · PDF page 240 · book page 218 · b11 · [[#Evidence r519|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r520 · Raw 3861–3863 · PDF page 240 · book page 218 · b12 · [[#Evidence r520|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r521 · Raw 3867–3871 · PDF page 240 · book page 218 · b13 · [[#Evidence r521|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r522 · Raw 3875–3882 · PDF page 240 · book page 218 · b14 · [[#Evidence r522|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r523 · Raw 3886–3888 · PDF page 240 · book page 218 · b15 · [[#Evidence r523|evidence]] for [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r524 · Raw 3892–3903 · PDF page 240 · book page 218 · b16 · [[#Evidence r524|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r525 · Raw 3907–3913 · PDF page 240 · book page 218 · b17 · [[#Evidence r525|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r526 · Raw 3917–3930 · PDF page 240 · book page 218 · b18 · [[#Evidence r526|evidence]] for [[#^a-a0c8a1605044|a-a0c8a1605044]] [[#^a-6c97b5c8d00d|a-6c97b5c8d00d]]
- r527 · Raw 3934–3934 · PDF page 240 · book page 218 · visual evidence · [[#Evidence r527|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r528 · Raw 3938–3941 · PDF page 241 · book page 219 · b01 · navigation · Running heading or folio retained at its original page.
- r529 · Raw 3945–3948 · PDF page 241 · book page 219 · b02 · [[#Evidence r529|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r530 · Raw 3952–3954 · PDF page 241 · book page 219 · b03 · [[#Evidence r530|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r531 · Raw 3958–3960 · PDF page 241 · book page 219 · b04 · [[#Evidence r531|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r532 · Raw 3964–3968 · PDF page 241 · book page 219 · b05 · [[#Evidence r532|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r533 · Raw 3972–3974 · PDF page 241 · book page 219 · b06 · [[#Evidence r533|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r534 · Raw 3978–3984 · PDF page 241 · book page 219 · b07 · [[#Evidence r534|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r535 · Raw 3988–3991 · PDF page 241 · book page 219 · b08 · [[#Evidence r535|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r536 · Raw 3995–3998 · PDF page 241 · book page 219 · b09 · [[#Evidence r536|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r537 · Raw 4002–4005 · PDF page 241 · book page 219 · b10 · [[#Evidence r537|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r538 · Raw 4009–4015 · PDF page 241 · book page 219 · b11 · [[#Evidence r538|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r539 · Raw 4019–4023 · PDF page 241 · book page 219 · b12 · [[#Evidence r539|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r540 · Raw 4027–4030 · PDF page 241 · book page 219 · b13 · [[#Evidence r540|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r541 · Raw 4034–4034 · PDF page 241 · book page 219 · visual evidence · [[#Evidence r541|evidence]] for [[#^a-59a0d66ea36e|a-59a0d66ea36e]]
- r542 · Raw 4038–4041 · PDF page 242 · book page 220 · b01 · navigation · Running heading or folio retained at its original page.
- r543 · Raw 4045–4056 · PDF page 242 · book page 220 · b02 · [[#Evidence r543|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r544 · Raw 4060–4074 · PDF page 242 · book page 220 · b03 · [[#Evidence r544|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r545 · Raw 4078–4082 · PDF page 242 · book page 220 · b04 · [[#Evidence r545|evidence]] for [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r546 · Raw 4086–4089 · PDF page 242 · book page 220 · b05 · [[#Evidence r546|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r547 · Raw 4093–4103 · PDF page 242 · book page 220 · b06 · [[#Evidence r547|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r548 · Raw 4107–4107 · PDF page 242 · book page 220 · visual evidence · [[#Evidence r548|evidence]] for [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r549 · Raw 4111–4114 · PDF page 243 · book page 221 · b01 · navigation · Running heading or folio retained at its original page.
- r550 · Raw 4118–4122 · PDF page 243 · book page 221 · b02 · [[#Evidence r550|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r551 · Raw 4126–4130 · PDF page 243 · book page 221 · b03 · [[#Evidence r551|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r552 · Raw 4134–4137 · PDF page 243 · book page 221 · b04 · [[#Evidence r552|evidence]] for [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r553 · Raw 4141–4152 · PDF page 243 · book page 221 · b05 · [[#Evidence r553|evidence]] for [[#^a-31af38cbdb44|a-31af38cbdb44]] [[#^a-84fea9bb30d1|a-84fea9bb30d1]]
- r554 · Raw 4156–4158 · PDF page 243 · book page 221 · b06 · [[#Evidence r554|evidence]] for [[#^a-1d7fa59d4e72|a-1d7fa59d4e72]]
- r555 · Raw 4162–4167 · PDF page 243 · book page 221 · b07 · [[#Evidence r555|evidence]] for [[#^a-1d7fa59d4e72|a-1d7fa59d4e72]]
- r556 · Raw 4171–4174 · PDF page 243 · book page 221 · b08 · navigation · Part, chapter, or section heading.
- r557 · Raw 4178–4185 · PDF page 243 · book page 221 · b09 · [[#Evidence r557|evidence]] for [[#^a-32cebe99cbdf|a-32cebe99cbdf]] [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r558 · Raw 4189–4191 · PDF page 243 · book page 221 · b10 · [[#Evidence r558|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r559 · Raw 4195–4197 · PDF page 243 · book page 221 · b11 · [[#Evidence r559|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r560 · Raw 4201–4203 · PDF page 243 · book page 221 · b12 · [[#Evidence r560|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r561 · Raw 4207–4210 · PDF page 243 · book page 221 · b13 · [[#Evidence r561|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r562 · Raw 4214–4216 · PDF page 243 · book page 221 · b14 · [[#Evidence r562|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r563 · Raw 4220–4222 · PDF page 243 · book page 221 · b15 · [[#Evidence r563|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r564 · Raw 4226–4230 · PDF page 243 · book page 221 · b16 · [[#Evidence r564|evidence]] for [[#^a-32cebe99cbdf|a-32cebe99cbdf]] [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r565 · Raw 4234–4236 · PDF page 243 · book page 221 · b17 · [[#Evidence r565|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r566 · Raw 4240–4243 · PDF page 243 · book page 221 · b18 · [[#Evidence r566|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r567 · Raw 4247–4249 · PDF page 243 · book page 221 · b19 · [[#Evidence r567|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r568 · Raw 4253–4255 · PDF page 243 · book page 221 · b20 · [[#Evidence r568|evidence]] for [[#^a-e673a4697e8c|a-e673a4697e8c]] [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r569 · Raw 4259–4259 · PDF page 243 · book page 221 · visual evidence · [[#Evidence r569|evidence]] for [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r570 · Raw 4263–4266 · PDF page 244 · book page 222 · b01 · navigation · Running heading or folio retained at its original page.
- r571 · Raw 4270–4280 · PDF page 244 · book page 222 · b02 · [[#Evidence r571|evidence]] for [[#^a-e673a4697e8c|a-e673a4697e8c]] [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r572 · Raw 4284–4292 · PDF page 244 · book page 222 · b03 · [[#Evidence r572|evidence]] for [[#^a-e673a4697e8c|a-e673a4697e8c]] [[#^a-07740c21f3bc|a-07740c21f3bc]]
- r573 · Raw 4296–4299 · PDF page 244 · book page 222 · b04 · [[#Evidence r573|evidence]] for [[#^a-049dd256fff6|a-049dd256fff6]]
- r574 · Raw 4303–4309 · PDF page 244 · book page 222 · b05 · [[#Evidence r574|evidence]] for [[#^a-049dd256fff6|a-049dd256fff6]] [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r575 · Raw 4313–4325 · PDF page 244 · book page 222 · b06 · [[#Evidence r575|evidence]] for [[#^a-3f4529482a00|a-3f4529482a00]] [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r576 · Raw 4329–4334 · PDF page 244 · book page 222 · b07 · [[#Evidence r576|evidence]] for [[#^a-3f4529482a00|a-3f4529482a00]] [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r577 · Raw 4338–4349 · PDF page 244 · book page 222 · b08 · [[#Evidence r577|evidence]] for [[#^a-3f4529482a00|a-3f4529482a00]] [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r578 · Raw 4353–4353 · PDF page 244 · book page 222 · visual evidence · [[#Evidence r578|evidence]] for [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r579 · Raw 4357–4360 · PDF page 245 · book page 223 · b01 · navigation · Running heading or folio retained at its original page.
- r580 · Raw 4364–4371 · PDF page 245 · book page 223 · b02 · [[#Evidence r580|evidence]] for [[#^a-049dd256fff6|a-049dd256fff6]] [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r581 · Raw 4375–4377 · PDF page 245 · book page 223 · b03 · [[#Evidence r581|evidence]] for [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r582 · Raw 4381–4383 · PDF page 245 · book page 223 · b04 · [[#Evidence r582|evidence]] for [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r583 · Raw 4387–4389 · PDF page 245 · book page 223 · b05 · [[#Evidence r583|evidence]] for [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r584 · Raw 4393–4395 · PDF page 245 · book page 223 · b06 · [[#Evidence r584|evidence]] for [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r585 · Raw 4399–4401 · PDF page 245 · book page 223 · b07 · [[#Evidence r585|evidence]] for [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r586 · Raw 4405–4408 · PDF page 245 · book page 223 · b08 · [[#Evidence r586|evidence]] for [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r587 · Raw 4412–4416 · PDF page 245 · book page 223 · b09 · [[#Evidence r587|evidence]] for [[#^a-049dd256fff6|a-049dd256fff6]] [[#^a-8a97a6e79a98|a-8a97a6e79a98]]
- r588 · Raw 4420–4422 · PDF page 245 · book page 223 · b10 · [[#Evidence r588|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r589 · Raw 4426–4431 · PDF page 245 · book page 223 · b11 · [[#Evidence r589|evidence]] for [[#^a-3f4529482a00|a-3f4529482a00]] [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r590 · Raw 4435–4437 · PDF page 245 · book page 223 · b12 · [[#Evidence r590|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r591 · Raw 4441–4444 · PDF page 245 · book page 223 · b13 · [[#Evidence r591|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r592 · Raw 4448–4457 · PDF page 245 · book page 223 · b14 · [[#Evidence r592|evidence]] for [[#^a-3f4529482a00|a-3f4529482a00]] [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r593 · Raw 4461–4463 · PDF page 245 · book page 223 · b15 · [[#Evidence r593|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r594 · Raw 4467–4469 · PDF page 245 · book page 223 · b16 · [[#Evidence r594|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r595 · Raw 4473–4476 · PDF page 245 · book page 223 · b17 · [[#Evidence r595|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r596 · Raw 4480–4482 · PDF page 245 · book page 223 · b18 · [[#Evidence r596|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r597 · Raw 4486–4488 · PDF page 245 · book page 223 · b19 · [[#Evidence r597|evidence]] for [[#^a-a0977cbc71a3|a-a0977cbc71a3]]
- r598 · Raw 4492–4496 · PDF page 245 · book page 223 · b20 · [[#Evidence r598|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]]
- r599 · Raw 4500–4508 · PDF page 245 · book page 223 · b21 · [[#Evidence r599|evidence]] for [[#^a-3397ca39812d|a-3397ca39812d]]
- r600 · Raw 4512–4520 · PDF page 245 · book page 223 · b22 · [[#Evidence r600|evidence]] for [[#^a-3397ca39812d|a-3397ca39812d]]
- r601 · Raw 4524–4524 · PDF page 245 · book page 223 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r602 · Raw 4528–4531 · PDF page 246 · book page 224 · b01 · navigation · Running heading or folio retained at its original page.
- r603 · Raw 4535–4538 · PDF page 246 · book page 224 · b02 · [[#Evidence r603|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-3397ca39812d|a-3397ca39812d]]
- r604 · Raw 4542–4545 · PDF page 246 · book page 224 · b03 · [[#Evidence r604|evidence]] for [[#^a-3397ca39812d|a-3397ca39812d]]
- r605 · Raw 4549–4559 · PDF page 246 · book page 224 · b04 · [[#Evidence r605|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-3397ca39812d|a-3397ca39812d]]
- r606 · Raw 4563–4575 · PDF page 246 · book page 224 · b05 · [[#Evidence r606|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-3397ca39812d|a-3397ca39812d]]
- r607 · Raw 4579–4584 · PDF page 246 · book page 224 · b06 · [[#Evidence r607|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-3397ca39812d|a-3397ca39812d]]
- r608 · Raw 4588–4588 · PDF page 246 · book page 224 · visual evidence · [[#Evidence r608|evidence]] for [[#^a-3397ca39812d|a-3397ca39812d]]
- r609 · Raw 4592–4595 · PDF page 247 · book page 225 · b01 · navigation · Running heading or folio retained at its original page.
- r610 · Raw 4599–4605 · PDF page 247 · book page 225 · b02 · [[#Evidence r610|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-3397ca39812d|a-3397ca39812d]]
- r611 · Raw 4609–4626 · PDF page 247 · book page 225 · b03 · [[#Evidence r611|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r612 · Raw 4630–4641 · PDF page 247 · book page 225 · b04 · [[#Evidence r612|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r613 · Raw 4645–4659 · PDF page 247 · book page 225 · b05 · [[#Evidence r613|evidence]] for [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r614 · Raw 4663–4663 · PDF page 247 · book page 225 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r615 · Raw 4667–4670 · PDF page 248 · book page 226 · b01 · navigation · Running heading or folio retained at its original page.
- r616 · Raw 4674–4676 · PDF page 248 · book page 226 · b02 · [[#Evidence r616|evidence]] for [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r617 · Raw 4680–4691 · PDF page 248 · book page 226 · b03 · [[#Evidence r617|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r618 · Raw 4695–4699 · PDF page 248 · book page 226 · b04 · [[#Evidence r618|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r619 · Raw 4703–4706 · PDF page 248 · book page 226 · b05 · [[#Evidence r619|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r620 · Raw 4710–4718 · PDF page 248 · book page 226 · b06 · [[#Evidence r620|evidence]] for [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r621 · Raw 4722–4737 · PDF page 248 · book page 226 · b07 · [[#Evidence r621|evidence]] for [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r622 · Raw 4741–4749 · PDF page 248 · book page 226 · b08 · [[#Evidence r622|evidence]] for [[#^a-41fae8fb9ffd|a-41fae8fb9ffd]]
- r623 · Raw 4753–4753 · PDF page 248 · book page 226 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r624 · Raw 4757–4760 · PDF page 249 · book page 227 · b01 · navigation · Running heading or folio retained at its original page.
- r625 · Raw 4764–4776 · PDF page 249 · book page 227 · b02 · [[#Evidence r625|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r626 · Raw 4780–4784 · PDF page 249 · book page 227 · b03 · [[#Evidence r626|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r627 · Raw 4788–4793 · PDF page 249 · book page 227 · b04 · [[#Evidence r627|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r628 · Raw 4797–4809 · PDF page 249 · book page 227 · b05 · [[#Evidence r628|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r629 · Raw 4813–4817 · PDF page 249 · book page 227 · b06 · [[#Evidence r629|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r630 · Raw 4821–4821 · PDF page 249 · book page 227 · visual evidence · [[#Evidence r630|evidence]] for [[#^a-a3300515777c|a-a3300515777c]]
- r631 · Raw 4825–4828 · PDF page 250 · book page 228 · b01 · navigation · Running heading or folio retained at its original page.
- r632 · Raw 4832–4838 · PDF page 250 · book page 228 · b02 · [[#Evidence r632|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r633 · Raw 4842–4853 · PDF page 250 · book page 228 · b03 · [[#Evidence r633|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r634 · Raw 4857–4864 · PDF page 250 · book page 228 · b04 · [[#Evidence r634|evidence]] for [[#^a-a3b44db3ec02|a-a3b44db3ec02]] [[#^a-a3300515777c|a-a3300515777c]]
- r635 · Raw 4868–4871 · PDF page 250 · book page 228 · b05 · [[#Evidence r635|evidence]] for [[#^a-0e7a31cb66d4|a-0e7a31cb66d4]]
- r636 · Raw 4875–4880 · PDF page 250 · book page 228 · b06 · [[#Evidence r636|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r637 · Raw 4884–4887 · PDF page 250 · book page 228 · b07 · [[#Evidence r637|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]] [[#^a-eec97472f97f|a-eec97472f97f]]
- r638 · Raw 4891–4893 · PDF page 250 · book page 228 · b08 · [[#Evidence r638|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r639 · Raw 4897–4899 · PDF page 250 · book page 228 · b09 · [[#Evidence r639|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r640 · Raw 4903–4905 · PDF page 250 · book page 228 · b10 · [[#Evidence r640|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r641 · Raw 4909–4912 · PDF page 250 · book page 228 · b11 · [[#Evidence r641|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r642 · Raw 4916–4918 · PDF page 250 · book page 228 · b12 · [[#Evidence r642|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r643 · Raw 4922–4924 · PDF page 250 · book page 228 · b13 · [[#Evidence r643|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r644 · Raw 4928–4930 · PDF page 250 · book page 228 · b14 · [[#Evidence r644|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r645 · Raw 4934–4938 · PDF page 250 · book page 228 · b15 · [[#Evidence r645|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]] [[#^a-eec97472f97f|a-eec97472f97f]]
- r646 · Raw 4942–4945 · PDF page 250 · book page 228 · b16 · [[#Evidence r646|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r647 · Raw 4949–4951 · PDF page 250 · book page 228 · b17 · [[#Evidence r647|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r648 · Raw 4955–4957 · PDF page 250 · book page 228 · b18 · [[#Evidence r648|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r649 · Raw 4961–4964 · PDF page 250 · book page 228 · b19 · [[#Evidence r649|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r650 · Raw 4968–4971 · PDF page 250 · book page 228 · b20 · [[#Evidence r650|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r651 · Raw 4975–4979 · PDF page 250 · book page 228 · b21 · [[#Evidence r651|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r652 · Raw 4983–4985 · PDF page 250 · book page 228 · b22 · [[#Evidence r652|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r653 · Raw 4989–4989 · PDF page 250 · book page 228 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r654 · Raw 4993–4996 · PDF page 251 · book page 229 · b01 · navigation · Running heading or folio retained at its original page.
- r655 · Raw 5000–5006 · PDF page 251 · book page 229 · b02 · [[#Evidence r655|evidence]] for [[#^a-0e7a31cb66d4|a-0e7a31cb66d4]] [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r656 · Raw 5010–5014 · PDF page 251 · book page 229 · b03 · [[#Evidence r656|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r657 · Raw 5018–5020 · PDF page 251 · book page 229 · b04 · [[#Evidence r657|evidence]] for [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r658 · Raw 5024–5028 · PDF page 251 · book page 229 · b05 · [[#Evidence r658|evidence]] for [[#^a-0e7a31cb66d4|a-0e7a31cb66d4]] [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r659 · Raw 5032–5040 · PDF page 251 · book page 229 · b06 · [[#Evidence r659|evidence]] for [[#^a-0e7a31cb66d4|a-0e7a31cb66d4]] [[#^a-def94b5d7db5|a-def94b5d7db5]]
- r660 · Raw 5044–5049 · PDF page 251 · book page 229 · b07 · [[#Evidence r660|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r661 · Raw 5053–5055 · PDF page 251 · book page 229 · b08 · [[#Evidence r661|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r662 · Raw 5059–5062 · PDF page 251 · book page 229 · b09 · [[#Evidence r662|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r663 · Raw 5066–5068 · PDF page 251 · book page 229 · b10 · [[#Evidence r663|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r664 · Raw 5072–5074 · PDF page 251 · book page 229 · b11 · [[#Evidence r664|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r665 · Raw 5078–5080 · PDF page 251 · book page 229 · b12 · [[#Evidence r665|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r666 · Raw 5084–5087 · PDF page 251 · book page 229 · b13 · [[#Evidence r666|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r667 · Raw 5091–5093 · PDF page 251 · book page 229 · b14 · [[#Evidence r667|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r668 · Raw 5097–5099 · PDF page 251 · book page 229 · b15 · [[#Evidence r668|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r669 · Raw 5103–5105 · PDF page 251 · book page 229 · b16 · [[#Evidence r669|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r670 · Raw 5109–5111 · PDF page 251 · book page 229 · b17 · [[#Evidence r670|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r671 · Raw 5115–5119 · PDF page 251 · book page 229 · b18 · [[#Evidence r671|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r672 · Raw 5123–5127 · PDF page 251 · book page 229 · b19 · [[#Evidence r672|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r673 · Raw 5131–5135 · PDF page 251 · book page 229 · b20 · [[#Evidence r673|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r674 · Raw 5139–5151 · PDF page 251 · book page 229 · b21 · [[#Evidence r674|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r675 · Raw 5155–5155 · PDF page 251 · book page 229 · visual evidence · [[#Evidence r675|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r676 · Raw 5159–5162 · PDF page 252 · book page 230 · b01 · navigation · Running heading or folio retained at its original page.
- r677 · Raw 5166–5168 · PDF page 252 · book page 230 · b02 · [[#Evidence r677|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r678 · Raw 5172–5175 · PDF page 252 · book page 230 · b03 · [[#Evidence r678|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r679 · Raw 5179–5186 · PDF page 252 · book page 230 · b04 · [[#Evidence r679|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r680 · Raw 5190–5193 · PDF page 252 · book page 230 · b05 · [[#Evidence r680|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r681 · Raw 5197–5199 · PDF page 252 · book page 230 · b06 · [[#Evidence r681|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r682 · Raw 5203–5205 · PDF page 252 · book page 230 · b07 · [[#Evidence r682|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r683 · Raw 5209–5212 · PDF page 252 · book page 230 · b08 · [[#Evidence r683|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r684 · Raw 5216–5218 · PDF page 252 · book page 230 · b09 · [[#Evidence r684|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r685 · Raw 5222–5224 · PDF page 252 · book page 230 · b10 · [[#Evidence r685|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r686 · Raw 5228–5231 · PDF page 252 · book page 230 · b11 · [[#Evidence r686|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r687 · Raw 5235–5240 · PDF page 252 · book page 230 · b12 · [[#Evidence r687|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r688 · Raw 5244–5247 · PDF page 252 · book page 230 · b13 · [[#Evidence r688|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r689 · Raw 5251–5256 · PDF page 252 · book page 230 · b14 · [[#Evidence r689|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r690 · Raw 5260–5262 · PDF page 252 · book page 230 · b15 · [[#Evidence r690|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r691 · Raw 5266–5269 · PDF page 252 · book page 230 · b16 · [[#Evidence r691|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]]
- r692 · Raw 5273–5282 · PDF page 252 · book page 230 · b17 · [[#Evidence r692|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r693 · Raw 5286–5293 · PDF page 252 · book page 230 · b18 · [[#Evidence r693|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r694 · Raw 5297–5305 · PDF page 252 · book page 230 · b19 · [[#Evidence r694|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r695 · Raw 5309–5309 · PDF page 252 · book page 230 · visual evidence · [[#Evidence r695|evidence]] for [[#^a-efaac3397cd9|a-efaac3397cd9]]
- r696 · Raw 5313–5316 · PDF page 253 · book page 231 · b01 · navigation · Running heading or folio retained at its original page.
- r697 · Raw 5320–5324 · PDF page 253 · book page 231 · b02 · [[#Evidence r697|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r698 · Raw 5328–5335 · PDF page 253 · book page 231 · b03 · [[#Evidence r698|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r699 · Raw 5339–5353 · PDF page 253 · book page 231 · b04 · [[#Evidence r699|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r700 · Raw 5357–5370 · PDF page 253 · book page 231 · b05 · [[#Evidence r700|evidence]] for [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r701 · Raw 5374–5384 · PDF page 253 · book page 231 · b06 · [[#Evidence r701|evidence]] for [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r702 · Raw 5388–5388 · PDF page 253 · book page 231 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r703 · Raw 5392–5395 · PDF page 254 · book page 232 · b01 · navigation · Running heading or folio retained at its original page.
- r704 · Raw 5399–5409 · PDF page 254 · book page 232 · b02 · [[#Evidence r704|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r705 · Raw 5413–5421 · PDF page 254 · book page 232 · b03 · [[#Evidence r705|evidence]] for [[#^a-0a01713742e3|a-0a01713742e3]] [[#^a-ea148d5b6bd8|a-ea148d5b6bd8]]
- r706 · Raw 5425–5428 · PDF page 254 · book page 232 · b04 · [[#Evidence r706|evidence]] for [[#^a-cf178a732226|a-cf178a732226]]
- r707 · Raw 5432–5442 · PDF page 254 · book page 232 · b05 · [[#Evidence r707|evidence]] for [[#^a-cf178a732226|a-cf178a732226]] [[#^a-f18a74557597|a-f18a74557597]]
- r708 · Raw 5446–5455 · PDF page 254 · book page 232 · b06 · [[#Evidence r708|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r709 · Raw 5459–5465 · PDF page 254 · book page 232 · b07 · [[#Evidence r709|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r710 · Raw 5469–5471 · PDF page 254 · book page 232 · b08 · [[#Evidence r710|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r711 · Raw 5475–5478 · PDF page 254 · book page 232 · b09 · [[#Evidence r711|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r712 · Raw 5482–5484 · PDF page 254 · book page 232 · b10 · [[#Evidence r712|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r713 · Raw 5488–5490 · PDF page 254 · book page 232 · b11 · [[#Evidence r713|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r714 · Raw 5494–5494 · PDF page 254 · book page 232 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r715 · Raw 5498–5501 · PDF page 255 · book page 233 · b01 · navigation · Running heading or folio retained at its original page.
- r716 · Raw 5505–5509 · PDF page 255 · book page 233 · b02 · [[#Evidence r716|evidence]] for [[#^a-cf178a732226|a-cf178a732226]] [[#^a-f18a74557597|a-f18a74557597]]
- r717 · Raw 5513–5525 · PDF page 255 · book page 233 · b03 · [[#Evidence r717|evidence]] for [[#^a-cf178a732226|a-cf178a732226]] [[#^a-f18a74557597|a-f18a74557597]]
- r718 · Raw 5529–5536 · PDF page 255 · book page 233 · b04 · [[#Evidence r718|evidence]] for [[#^a-cf178a732226|a-cf178a732226]] [[#^a-f18a74557597|a-f18a74557597]]
- r719 · Raw 5540–5543 · PDF page 255 · book page 233 · b05 · [[#Evidence r719|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r720 · Raw 5547–5551 · PDF page 255 · book page 233 · b06 · [[#Evidence r720|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r721 · Raw 5555–5564 · PDF page 255 · book page 233 · b07 · [[#Evidence r721|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r722 · Raw 5568–5575 · PDF page 255 · book page 233 · b08 · [[#Evidence r722|evidence]] for [[#^a-f18a74557597|a-f18a74557597]]
- r723 · Raw 5579–5579 · PDF page 255 · book page 233 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r724 · Raw 5583–5586 · PDF page 256 · book page 234 · b01 · navigation · Running heading or folio retained at its original page.
- r725 · Raw 5590–5594 · PDF page 256 · book page 234 · b02 · [[#Evidence r725|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]]
- r726 · Raw 5598–5608 · PDF page 256 · book page 234 · b03 · [[#Evidence r726|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-3d573600105f|a-3d573600105f]]
- r727 · Raw 5612–5621 · PDF page 256 · book page 234 · b04 · [[#Evidence r727|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-3d573600105f|a-3d573600105f]]
- r728 · Raw 5625–5637 · PDF page 256 · book page 234 · b05 · [[#Evidence r728|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-3d573600105f|a-3d573600105f]]
- r729 · Raw 5641–5644 · PDF page 256 · book page 234 · b06 · [[#Evidence r729|evidence]] for [[#^a-3d573600105f|a-3d573600105f]]
- r730 · Raw 5648–5651 · PDF page 256 · book page 234 · b07 · [[#Evidence r730|evidence]] for [[#^a-3d573600105f|a-3d573600105f]]
- r731 · Raw 5655–5659 · PDF page 256 · book page 234 · b08 · [[#Evidence r731|evidence]] for [[#^a-3d573600105f|a-3d573600105f]]
- r732 · Raw 5663–5667 · PDF page 256 · book page 234 · b09 · [[#Evidence r732|evidence]] for [[#^a-3d573600105f|a-3d573600105f]]
- r733 · Raw 5671–5671 · PDF page 256 · book page 234 · visual evidence · [[#Evidence r733|evidence]] for [[#^a-3d573600105f|a-3d573600105f]]
- r734 · Raw 5675–5678 · PDF page 257 · book page 235 · b01 · navigation · Running heading or folio retained at its original page.
- r735 · Raw 5682–5685 · PDF page 257 · book page 235 · b02 · [[#Evidence r735|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r736 · Raw 5689–5691 · PDF page 257 · book page 235 · b03 · [[#Evidence r736|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r737 · Raw 5695–5698 · PDF page 257 · book page 235 · b04 · [[#Evidence r737|evidence]] for [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r738 · Raw 5702–5707 · PDF page 257 · book page 235 · b05 · [[#Evidence r738|evidence]] for [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r739 · Raw 5711–5716 · PDF page 257 · book page 235 · b06 · [[#Evidence r739|evidence]] for [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r740 · Raw 5720–5725 · PDF page 257 · book page 235 · b07 · [[#Evidence r740|evidence]] for [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r741 · Raw 5729–5734 · PDF page 257 · book page 235 · b08 · [[#Evidence r741|evidence]] for [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r742 · Raw 5738–5751 · PDF page 257 · book page 235 · b09 · [[#Evidence r742|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r743 · Raw 5755–5765 · PDF page 257 · book page 235 · b10 · [[#Evidence r743|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]] [[#^a-35812d1736f3|a-35812d1736f3]]
- r744 · Raw 5769–5777 · PDF page 257 · book page 235 · b11 · [[#Evidence r744|evidence]] for [[#^a-ceee9ef5dcc3|a-ceee9ef5dcc3]] [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]] [[#^a-3514d8c45cc6|a-3514d8c45cc6]]
- r745 · Raw 5781–5781 · PDF page 257 · book page 235 · visual evidence · [[#Evidence r745|evidence]] for [[#^a-7b13d7e1298f|a-7b13d7e1298f]] [[#^a-c10e02adc7e8|a-c10e02adc7e8]]
- r746 · Raw 5785–5788 · PDF page 258 · book page 236 · b01 · navigation · Running heading or folio retained at its original page.
- r747 · Raw 5792–5795 · PDF page 258 · book page 236 · b02 · navigation · Part, chapter, or section heading.
- r748 · Raw 5799–5804 · PDF page 258 · book page 236 · b03 · [[#Evidence r748|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r749 · Raw 5808–5815 · PDF page 258 · book page 236 · b04 · [[#Evidence r749|evidence]] for [[#^a-7102e6653529|a-7102e6653529]] [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r750 · Raw 5819–5821 · PDF page 258 · book page 236 · b05 · [[#Evidence r750|evidence]] for [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r751 · Raw 5825–5828 · PDF page 258 · book page 236 · b06 · [[#Evidence r751|evidence]] for [[#^a-6ca7a0024a31|a-6ca7a0024a31]] [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r752 · Raw 5832–5840 · PDF page 258 · book page 236 · b07 · [[#Evidence r752|evidence]] for [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r753 · Raw 5844–5861 · PDF page 258 · book page 236 · b08 · [[#Evidence r753|evidence]] for [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r754 · Raw 5865–5873 · PDF page 258 · book page 236 · b09 · [[#Evidence r754|evidence]] for [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r755 · Raw 5877–5877 · PDF page 258 · book page 236 · visual evidence · [[#Evidence r755|evidence]] for [[#^a-6c5ca504d08f|a-6c5ca504d08f]]
- r756 · Raw 5881–5884 · PDF page 259 · book page 237 · b01 · navigation · Running heading or folio retained at its original page.
- r757 · Raw 5888–5890 · PDF page 259 · book page 237 · b02 · [[#Evidence r757|evidence]] for [[#^a-f0700a348a22|a-f0700a348a22]] [[#^a-47f961eac87b|a-47f961eac87b]]
- r758 · Raw 5894–5899 · PDF page 259 · book page 237 · b03 · [[#Evidence r758|evidence]] for [[#^a-f0700a348a22|a-f0700a348a22]]
- r759 · Raw 5903–5907 · PDF page 259 · book page 237 · b04 · [[#Evidence r759|evidence]] for [[#^a-f0700a348a22|a-f0700a348a22]]
- r760 · Raw 5911–5915 · PDF page 259 · book page 237 · b05 · [[#Evidence r760|evidence]] for [[#^a-f0700a348a22|a-f0700a348a22]]
- r761 · Raw 5919–5921 · PDF page 259 · book page 237 · b06 · navigation · Part, chapter, or section heading.
- r762 · Raw 5925–5931 · PDF page 259 · book page 237 · b07 · [[#Evidence r762|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r763 · Raw 5935–5942 · PDF page 259 · book page 237 · b08 · [[#Evidence r763|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r764 · Raw 5946–5951 · PDF page 259 · book page 237 · b09 · [[#Evidence r764|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r765 · Raw 5955–5960 · PDF page 259 · book page 237 · b10 · [[#Evidence r765|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r766 · Raw 5964–5966 · PDF page 259 · book page 237 · b11 · [[#Evidence r766|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r767 · Raw 5970–5978 · PDF page 259 · book page 237 · b12 · [[#Evidence r767|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r768 · Raw 5982–5986 · PDF page 259 · book page 237 · b13 · [[#Evidence r768|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r769 · Raw 5990–5990 · PDF page 259 · book page 237 · visual evidence · [[#Evidence r769|evidence]] for [[#^a-f0700a348a22|a-f0700a348a22]]
- r770 · Raw 5994–5997 · PDF page 260 · book page 238 · b01 · navigation · Running heading or folio retained at its original page.
- r771 · Raw 6001–6005 · PDF page 260 · book page 238 · b02 · [[#Evidence r771|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r772 · Raw 6009–6013 · PDF page 260 · book page 238 · b03 · [[#Evidence r772|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r773 · Raw 6017–6022 · PDF page 260 · book page 238 · b04 · [[#Evidence r773|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r774 · Raw 6026–6031 · PDF page 260 · book page 238 · b05 · [[#Evidence r774|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r775 · Raw 6035–6045 · PDF page 260 · book page 238 · b06 · [[#Evidence r775|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r776 · Raw 6049–6053 · PDF page 260 · book page 238 · b07 · [[#Evidence r776|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r777 · Raw 6057–6063 · PDF page 260 · book page 238 · b08 · [[#Evidence r777|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r778 · Raw 6067–6074 · PDF page 260 · book page 238 · b09 · [[#Evidence r778|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r779 · Raw 6078–6082 · PDF page 260 · book page 238 · b10 · [[#Evidence r779|evidence]] for [[#^a-1f4a6586fc26|a-1f4a6586fc26]]
- r780 · Raw 6086–6093 · PDF page 260 · book page 238 · b11 · [[#Evidence r780|evidence]] for [[#^a-6520a7bd21e1|a-6520a7bd21e1]]
- r781 · Raw 6097–6097 · PDF page 260 · book page 238 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r782 · Raw 6101–6104 · PDF page 261 · book page 239 · b01 · navigation · Running heading or folio retained at its original page.
- r783 · Raw 6108–6114 · PDF page 261 · book page 239 · b02 · [[#Evidence r783|evidence]] for [[#^a-6520a7bd21e1|a-6520a7bd21e1]]
- r784 · Raw 6118–6131 · PDF page 261 · book page 239 · b03 · [[#Evidence r784|evidence]] for [[#^a-3d07afa505ff|a-3d07afa505ff]] [[#^a-6520a7bd21e1|a-6520a7bd21e1]]
- r785 · Raw 6135–6158 · PDF page 261 · book page 239 · b04 · [[#Evidence r785|evidence]] for [[#^a-3d07afa505ff|a-3d07afa505ff]] [[#^a-6520a7bd21e1|a-6520a7bd21e1]]
- r786 · Raw 6162–6165 · PDF page 261 · book page 239 · b05 · [[#Evidence r786|evidence]] for [[#^a-3d07afa505ff|a-3d07afa505ff]] [[#^a-6520a7bd21e1|a-6520a7bd21e1]]
- r787 · Raw 6169–6173 · PDF page 261 · book page 239 · b06 · [[#Evidence r787|evidence]] for [[#^a-3d07afa505ff|a-3d07afa505ff]] [[#^a-6520a7bd21e1|a-6520a7bd21e1]]
- r788 · Raw 6177–6177 · PDF page 261 · book page 239 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r789 · Raw 6181–6184 · PDF page 262 · book page 240 · b01 · navigation · Running heading or folio retained at its original page.
- r790 · Raw 6188–6192 · PDF page 262 · book page 240 · b02 · [[#Evidence r790|evidence]] for [[#^a-6520a7bd21e1|a-6520a7bd21e1]]
- r791 · Raw 6196–6201 · PDF page 262 · book page 240 · b03 · [[#Evidence r791|evidence]] for [[#^a-8bc97f8da8e2|a-8bc97f8da8e2]]
- r792 · Raw 6205–6210 · PDF page 262 · book page 240 · b04 · [[#Evidence r792|evidence]] for [[#^a-8bc97f8da8e2|a-8bc97f8da8e2]]
- r793 · Raw 6214–6234 · PDF page 262 · book page 240 · b05 · [[#Evidence r793|evidence]] for [[#^a-8bc97f8da8e2|a-8bc97f8da8e2]]
- r794 · Raw 6238–6245 · PDF page 262 · book page 240 · b06 · [[#Evidence r794|evidence]] for [[#^a-8bc97f8da8e2|a-8bc97f8da8e2]]
- r795 · Raw 6249–6259 · PDF page 262 · book page 240 · b07 · [[#Evidence r795|evidence]] for [[#^a-8bc97f8da8e2|a-8bc97f8da8e2]]
- r796 · Raw 6263–6263 · PDF page 262 · book page 240 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r797 · Raw 6267–6270 · PDF page 263 · book page 241 · b01 · navigation · Running heading or folio retained at its original page.
- r798 · Raw 6274–6282 · PDF page 263 · book page 241 · b02 · [[#Evidence r798|evidence]] for [[#^a-8bc97f8da8e2|a-8bc97f8da8e2]]
- r799 · Raw 6286–6289 · PDF page 263 · book page 241 · b03 · [[#Evidence r799|evidence]] for [[#^a-8bc97f8da8e2|a-8bc97f8da8e2]]
- r800 · Raw 6293–6301 · PDF page 263 · book page 241 · b04 · [[#Evidence r800|evidence]] for [[#^a-2f1ea2fe1233|a-2f1ea2fe1233]]
- r801 · Raw 6305–6334 · PDF page 263 · book page 241 · b05 · [[#Evidence r801|evidence]] for [[#^a-2f1ea2fe1233|a-2f1ea2fe1233]]
- r802 · Raw 6338–6338 · PDF page 263 · book page 241 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- r803 · Raw 6342–6345 · PDF page 264 · book page 242 · b01 · navigation · Running heading or folio retained at its original page.
- r804 · Raw 6349–6352 · PDF page 264 · book page 242 · b02 · [[#Evidence r804|evidence]] for [[#^a-2f1ea2fe1233|a-2f1ea2fe1233]]
- r805 · Raw 6356–6363 · PDF page 264 · book page 242 · b03 · [[#Evidence r805|evidence]] for [[#^a-2f1ea2fe1233|a-2f1ea2fe1233]]
- r806 · Raw 6367–6367 · PDF page 264 · book page 242 · visual evidence · metadata · The PDF vector graphics contain only the running-header rule.
- s01 · Structured 3–3 · On-policy Prediction with Approximation · navigation · Book index or original PDF link.
- s02 · Structured 5–5 · On-policy Prediction with Approximation · navigation · Book index or original PDF link.

### Evidence r01

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 217 · book page 195 · b01 · lines 5–8 · [[AI Engineer - Attachments/RLbook2020.pdf#page=217|PDF page 217]]

> ````text
> Part II:
> Approximate Solution Methods
> ````

### Evidence r02

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 217 · book page 195 · b02 · lines 12–21 · [[AI Engineer - Attachments/RLbook2020.pdf#page=217|PDF page 217]]

> ````text
> In the second part of the book we extend the tabular methods presented in the ﬁrst part
> to apply to problems with arbitrarily large state spaces. In many of the tasks to which we
> would like to apply reinforcement learning the state space is combinatorial and enormous;
> the number of possible camera images, for example, is much larger than the number of
> atoms in the universe. In such cases we cannot expect to ﬁnd an optimal policy or the
> optimal value function even in the limit of inﬁnite time and data; our goal instead is to
> ﬁnd a good approximate solution using limited computational resources. In this part of
> the book we explore such approximate solution methods.
> ````

### Evidence r03

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 217 · book page 195 · b03 · lines 25–32 · [[AI Engineer - Attachments/RLbook2020.pdf#page=217|PDF page 217]]

> ````text
> The problem with large state spaces is not just the memory needed for large tables,
> but the time and data needed to ﬁll them accurately. In many of our target tasks, almost
> every state encountered will never have been seen before. To make sensible decisions in
> such states it is necessary to generalize from previous encounters with di↵erent states
> that are in some sense similar to the current one. In other words, the key issue is that of
> generalization. How can experience with a limited subset of the state space be usefully
> ````

### Evidence r04

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 217 · book page 195 · b04 · lines 36–38 · [[AI Engineer - Attachments/RLbook2020.pdf#page=217|PDF page 217]]

> ````text
> generalized to produce a good approximation over a much larger subset?
> ````

### Evidence r05

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 217 · book page 195 · b05 · lines 42–54 · [[AI Engineer - Attachments/RLbook2020.pdf#page=217|PDF page 217]]

> ````text
> Fortunately, generalization from examples has already been extensively studied, and
> we do not need to invent totally new methods for use in reinforcement learning. To some
> extent we need only combine reinforcement learning methods with existing generalization
> methods. The kind of generalization we require is often called function approximation
> because it takes examples from a desired function (e.g., a value function) and attempts
> to generalize from them to construct an approximation of the entire function. Function
> approximation is an instance of supervised learning, the primary topic studied in machine
> learning, artiﬁcial neural networks, pattern recognition, and statistical curve ﬁtting. In
> theory, any of the methods studied in these ﬁelds can be used in the role of function
> approximator within reinforcement learning algorithms, although in practice some ﬁt
> more easily into this role than others.
> ````

### Evidence r06

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 217 · book page 195 · b06 · lines 58–67 · [[AI Engineer - Attachments/RLbook2020.pdf#page=217|PDF page 217]]

> ````text
> Reinforcement learning with function approximation involves a number of new issues
> that do not normally arise in conventional supervised learning, such as nonstationarity,
> bootstrapping, and delayed targets. We introduce these and other issues successively over
> the ﬁve chapters of this part. Initially we restrict attention to on-policy training, treating
> in Chapter 9 the prediction case, in which the policy is given and only its value function
> is approximated, and then in Chapter 10 the control case, in which an approximation to
> the optimal policy is found. The challenging problem of o↵-policy learning with function
> approximation is treated in Chapter 11. In each of these three chapters we will have
> ````

### Evidence r09

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 218 · book page 196 · b02 · lines 82–91 · [[AI Engineer - Attachments/RLbook2020.pdf#page=218|PDF page 218]]

> ````text
> to return to ﬁrst principles and re-examine the objectives of the learning to take into
> account function approximation. Chapter 12 introduces and analyzes the algorithmic
> mechanism of eligibility traces, which dramatically improves the computational properties
> of multi-step reinforcement learning methods in many cases. The ﬁnal chapter of this
> part explores a di↵erent approach to control, policy-gradient methods, which approximate
> the optimal policy directly and need never form an approximate value function (although
> they may be much more eﬃcient if they do approximate a value function as well the
> policy).
> ````

### Evidence r11

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 219 · book page 197 · b01 · lines 99–101 · [[AI Engineer - Attachments/RLbook2020.pdf#page=219|PDF page 219]]

> ````text
> Chapter 9
> ````

### Evidence r13

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 219 · book page 197 · b03 · lines 112–130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=219|PDF page 219]]

> ````text
> In this chapter, we begin our study of function approximation in reinforcement learning
> by considering its use in estimating the state-value function from on-policy data, that is,
> in approximating v⇡from experience generated using a known policy ⇡. The novelty in
> this chapter is that the approximate value function is represented not as a table but as a
> parameterized functional form with weight vector w 2 Rd. We will write ˆv(s,w) ⇡v⇡(s)
> for the approximate value of state s given weight vector w. For example, ˆv might be
> a linear function in features of the state, with w the vector of feature weights. More
> generally, ˆv might be the function computed by a multi-layer artiﬁcial neural network,
> with w the vector of connection weights in all the layers. By adjusting the weights, any
> of a wide range of di↵erent functions can be implemented by the network. Or ˆv might be
> the function computed by a decision tree, where w is all the numbers deﬁning the split
> points and leaf values of the tree. Typically, the number of weights (the dimensionality of
> w) is much less than the number of states (d ⌧|S|), and changing one weight changes the
> estimated value of many states. Consequently, when a single state is updated, the change
> generalizes from that state to a↵ect the values of many other states. Such generalization
> makes the learning potentially more powerful but also potentially more diﬃcult to manage
> and understand.
> ````

### Evidence r14

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 219 · book page 197 · b04 · lines 134–144 · [[AI Engineer - Attachments/RLbook2020.pdf#page=219|PDF page 219]]

> ````text
> Perhaps surprisingly, extending reinforcement learning to function approximation also
> makes it applicable to partially observable problems, in which the full state is not available
> to the agent. If the parameterized function form for ˆv does not allow the estimated
> value to depend on certain aspects of the state, then it is just as if those aspects are
> unobservable. In fact, all the theoretical results for methods using function approximation
> presented in this part of the book apply equally well to cases of partial observability.
> What function approximation can’t do, however, is augment the state representation
> with memories of past observations. Some such possible further extensions are discussed
> brieﬂy in Section 17.3.
> ````

### Evidence r16

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 220 · book page 198 · b02 · lines 155–158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=220|PDF page 220]]

> ````text
> 9.1
> Value-function Approximation
> ````

### Evidence r17

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 220 · book page 198 · b03 · lines 162–170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=220|PDF page 220]]

> ````text
> All of the prediction methods covered in this book have been described as updates to an
> estimated value function that shift its value at particular states toward a “backed-up value,”
> or update target, for that state. Let us refer to an individual update by the notation s 7! u,
> where s is the state updated and u is the update target that s’s estimated value is shifted
> toward. For example, the Monte Carlo update for value prediction is St 7! Gt, the TD(0)
> update is St 7! Rt+1 +γˆv(St+1,wt), and the n-step TD update is St 7! Gt:t+n. In the DP
> (dynamic programming) policy-evaluation update, s 7! E⇡[Rt+1 + γˆv(St+1,wt) | St =s],
> ````

### Evidence r18

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 220 · book page 198 · b04 · lines 174–177 · [[AI Engineer - Attachments/RLbook2020.pdf#page=220|PDF page 220]]

> ````text
> an arbitrary state s is updated, whereas in the other cases the state encountered in actual
> experience, St, is updated.
> ````

### Evidence r19

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 220 · book page 198 · b05 · lines 181–196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=220|PDF page 220]]

> ````text
> It is natural to interpret each update as specifying an example of the desired input–
> output behavior of the value function. In a sense, the update s 7! u means that the
> estimated value for state s should be more like the update target u. Up to now, the
> actual update has been trivial: the table entry for s’s estimated value has simply been
> shifted a fraction of the way toward u, and the estimated values of all other states
> were left unchanged. Now we permit arbitrarily complex and sophisticated methods to
> implement the update, and updating at s generalizes so that the estimated values of
> many other states are changed as well. Machine learning methods that learn to mimic
> input–output examples in this way are called supervised learning methods, and when the
> outputs are numbers, like u, the process is often called function approximation. Function
> approximation methods expect to receive examples of the desired input–output behavior
> of the function they are trying to approximate. We use these methods for value prediction
> simply by passing to them the s 7! u of each update as a training example. We then
> interpret the approximate function they produce as an estimated value function.
> ````

### Evidence r20

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 220 · book page 198 · b06 · lines 200–218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=220|PDF page 220]]

> ````text
> Viewing each update as a conventional training example in this way enables us to use
> any of a wide range of existing function approximation methods for value prediction. In
> principle, we can use any method for supervised learning from examples, including artiﬁcial
> neural networks, decision trees, and various kinds of multivariate regression. However,
> not all function approximation methods are equally well suited for use in reinforcement
> learning. The most sophisticated artiﬁcial neural network and statistical methods all
> assume a static training set over which multiple passes are made. In reinforcement
> learning, however, it is important that learning be able to occur online, while the agent
> interacts with its environment or with a model of its environment. To do this requires
> methods that are able to learn eﬃciently from incrementally acquired data. In addition,
> reinforcement learning generally requires function approximation methods able to handle
> nonstationary target functions (target functions that change over time). For example,
> in control methods based on GPI (generalized policy iteration) we often seek to learn
> q⇡while ⇡changes. Even if the policy remains the same, the target values of training
> examples are nonstationary if they are generated by bootstrapping methods (DP and TD
> learning). Methods that cannot easily handle such nonstationarity are less suitable for
> reinforcement learning.
> ````

### Evidence r23

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b02 · lines 233–236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> 9.2
> The Prediction Objective (VE)
> ````

### Evidence r24

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b03 · lines 240–250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> Up to now we have not speciﬁed an explicit objective for prediction. In the tabular case
> a continuous measure of prediction quality was not necessary because the learned value
> function could come to equal the true value function exactly. Moreover, the learned
> values at each state were decoupled—an update at one state a↵ected no other. But with
> genuine approximation, an update at one state a↵ects many others, and it is not possible
> to get the values of all states exactly correct. By assumption we have far more states
> than weights, so making one state’s estimate more accurate invariably means making
> others’ less accurate. We are obligated then to say which states we care most about. We
> must specify a state distribution µ(s) ≥0, P
> ````

### Evidence r25

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b04 · lines 254–260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> s µ(s) = 1, representing how much we care
> about the error in each state s. By the error in a state s we mean the square of the
> di↵erence between the approximate value ˆv(s,w) and the true value v⇡(s). Weighting
> this over the state space by µ, we obtain a natural objective function, the mean square
> value error, denoted VE:
> ````

### Evidence r26

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b05 · lines 264–266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> VE(w) .=
> ````

### Evidence r27

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b06 · lines 270–272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> µ(s)
> ````

### Evidence r28

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b07 · lines 276–279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> .
> (9.1)
> ````

### Evidence r29

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b08 · lines 283–285 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> v⇡(s) −ˆv(s,w)
> ````

### Evidence r30

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b09 · lines 289–291 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> h
> ````

### Evidence r31

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b10 · lines 295–297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> i2
> ````

### Evidence r32

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b11 · lines 301–303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> s2S
> ````

### Evidence r33

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b12 · lines 307–309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> X
> ````

### Evidence r34

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b13 · lines 313–318 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> The square root of this measure, the root VE, gives a rough measure of how much the
> approximate values di↵er from the true values and is often used in plots. Often µ(s) is
> chosen to be the fraction of time spent in s. Under on-policy training this is called the
> on-policy distribution; we focus entirely on this case in this chapter. In continuing tasks,
> ````

### Evidence r35

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b14 · lines 322–324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> the on-policy distribution is the stationary distribution under ⇡.
> ````

### Evidence r36

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b15 · lines 328–330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> The on-policy distribution in episodic tasks
> ````

### Evidence r37

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b16 · lines 334–341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> In an episodic task, the on-policy distribution is a little di↵erent in that it depends
> on how the initial states of episodes are chosen. Let h(s) denote the probability
> that an episode begins in each state s, and let ⌘(s) denote the number of time
> steps spent, on average, in state s in a single episode. Time is spent in a state s
> if episodes start in s, or if transitions are made into s from a preceding state ¯s in
> which time is spent:
> ````

### Evidence r38

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b17 · lines 345–347 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> ⌘(s) = h(s) +
> ````

### Evidence r39

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b18 · lines 351–353 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> ⌘(¯s)
> ````

### Evidence r40

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b19 · lines 357–361 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> ⇡(a|¯s)p(s|¯s, a),
> for all s 2 S.
> (9.2)
> ````

### Evidence r41

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b20 · lines 365–367 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> ¯s
> ````

### Evidence r42

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b21 · lines 371–373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> a
> ````

### Evidence r43

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b22 · lines 377–379 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> X
> ````

### Evidence r44

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b23 · lines 383–385 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> X
> ````

### Evidence r45

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b24 · lines 389–393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> This system of equations can be solved for the expected number of visits ⌘(s). The
> on-policy distribution is then the fraction of time spent in each state normalized to
> sum to one:
> ````

### Evidence r46

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b25 · lines 397–401 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> s0 ⌘(s0),
> for all s 2 S.
> (9.3)
> ````

### Evidence r47

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b26 · lines 405–409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> µ(s) =
> ⌘(s)
> P
> ````

### Evidence r48

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · b27 · lines 413–417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> ````text
> This is the natural choice without discounting. If there is discounting (γ < 1) it
> should be treated as a form of termination, which can be done simply by including
> a factor of γ in the second term of (9.2).
> ````

### Evidence r49

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 221 · book page 199 · visual evidence · lines 421–421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=221|PDF page 221]]

> Page inventory records 0 embedded image placements and 10 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=221|View original page]]

### Evidence r51

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b02 · lines 432–436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> The two cases, continuing and episodic, behave similarly, but with approximation they
> must be treated separately in formal analyses, as we will see repeatedly in this part of
> the book. This completes the speciﬁcation of the learning objective.
> ````

### Evidence r52

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b03 · lines 440–446 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> It is not completely clear that the VE is the right performance objective for rein-
> forcement learning. Remember that our ultimate purpose—the reason we are learning
> a value function—is to ﬁnd a better policy. The best value function for this purpose is
> not necessarily the best for minimizing VE. Nevertheless, it is not yet clear what a more
> useful alternative goal for value prediction might be. For now, we will focus on VE.
> ````

### Evidence r53

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b04 · lines 450–452 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> An ideal goal in terms of VE would be to ﬁnd a global optimum, a weight vector w⇤
> ````

### Evidence r54

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b05 · lines 456–467 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> for which VE(w⇤) VE(w) for all possible w. Reaching this goal is sometimes possible
> for simple function approximators such as linear ones, but is rarely possible for complex
> function approximators such as artiﬁcial neural networks and decision trees. Short of
> this, complex function approximators may seek to converge instead to a local optimum,
> a weight vector w⇤for which VE(w⇤) VE(w) for all w in some neighborhood of w⇤.
> Although this guarantee is only slightly reassuring, it is typically the best that can be
> said for nonlinear function approximators, and often it is enough. Still, for many cases of
> interest in reinforcement learning there is no guarantee of convergence to an optimum, or
> even to within a bounded distance of an optimum. Some methods may in fact diverge,
> with their VE approaching inﬁnity in the limit.
> ````

### Evidence r55

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b06 · lines 471–483 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> In the last two sections we outlined a framework for combining a wide range of
> reinforcement learning methods for value prediction with a wide range of function
> approximation methods, using the updates of the former to generate training examples
> for the latter. We also described a VE performance measure which these methods may
> aspire to minimize. The range of possible function approximation methods is far too
> large to cover all, and anyway too little is known about most of them to make a reliable
> evaluation or recommendation. Of necessity, we consider only a few possibilities. In
> the rest of this chapter we focus on function approximation methods based on gradient
> principles, and on linear gradient-descent methods in particular. We focus on these
> methods in part because we consider them to be particularly promising and because they
> reveal key theoretical issues, but also because they are simple and our space is limited.
> ````

### Evidence r56

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b07 · lines 487–490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> 9.3
> Stochastic-gradient and Semi-gradient Methods
> ````

### Evidence r57

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b08 · lines 494–499 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> We now develop in detail one class of learning methods for function approximation in
> value prediction, those based on stochastic gradient descent (SGD). SGD methods are
> among the most widely used of all function approximation methods and are particularly
> well suited to online reinforcement learning.
> ````

### Evidence r58

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b09 · lines 503–508 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> In gradient-descent methods, the weight vector is a column vector with a ﬁxed number
> of real valued components, w .= (w1, w2, . . . , wd)>,1 and the approximate value function
> ˆv(s,w) is a di↵erentiable function of w for all s 2 S. We will be updating w at each of
> a series of discrete time steps, t = 0, 1, 2, 3, . . ., so we will need a notation wt for the
> ````

### Evidence r59

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · b10 · lines 512–516 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> ````text
> 1The > denotes transpose, needed here to turn the horizontal row vector in the text into a vertical
> column vector; in this book vectors are generally taken to be column vectors unless explicitly written out
> horizontally or transposed.
> ````

### Evidence r60

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 222 · book page 200 · visual evidence · lines 520–520 · [[AI Engineer - Attachments/RLbook2020.pdf#page=222|PDF page 222]]

> Page inventory records 0 embedded image placements and 12 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=222|View original page]]

### Evidence r62

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b02 · lines 531–540 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> weight vector at each step. For now, let us assume that, on each step, we observe a new
> example St 7! v⇡(St) consisting of a (possibly randomly selected) state St and its true
> value under the policy. These states might be successive states from an interaction with
> the environment, but for now we do not assume so. Even though we are given the exact,
> correct values, v⇡(St) for each St, there is still a diﬃcult problem because our function
> approximator has limited resources and thus limited resolution. In particular, there is
> generally no w that gets all the states, or even all the examples, exactly correct. In
> addition, we must generalize to all the other states that have not appeared in examples.
> ````

### Evidence r63

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b03 · lines 544–550 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> We assume that states appear in examples with the same distribution, µ, over which
> we are trying to minimize the VE as given by (9.1). A good strategy in this case is
> to try to minimize error on the observed examples. Stochastic gradient-descent (SGD)
> methods do this by adjusting the weight vector after each example by a small amount in
> the direction that would most reduce the error on that example:
> ````

### Evidence r64

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b04 · lines 554–556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> (9.4)
> ````

### Evidence r65

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b05 · lines 560–562 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> v⇡(St) −ˆv(St,wt)
> ````

### Evidence r66

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b06 · lines 566–568 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> wt+1 .= wt −1
> ````

### Evidence r67

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b07 · lines 572–575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> 2↵r
> h
> ````

### Evidence r68

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b08 · lines 579–581 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> i2
> ````

### Evidence r69

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b09 · lines 585–587 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> = wt + ↵
> ````

### Evidence r70

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b10 · lines 591–593 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> v⇡(St) −ˆv(St,wt)
> ````

### Evidence r71

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b11 · lines 597–600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> rˆv(St,wt),
> (9.5)
> ````

### Evidence r72

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b12 · lines 604–606 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> h
> ````

### Evidence r73

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b13 · lines 610–612 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> i
> ````

### Evidence r74

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b14 · lines 616–620 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> where ↵is a positive step-size parameter, and rf(w), for any scalar expression f(w)
> that is a function of a vector (here w), denotes the column vector of partial derivatives
> of the expression with respect to the components of the vector:
> ````

### Evidence r75

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b15 · lines 624–626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> , @f(w)
> ````

### Evidence r76

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b16 · lines 630–632 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> , . . . , @f(w)
> ````

### Evidence r77

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b17 · lines 636–639 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> .
> (9.6)
> ````

### Evidence r78

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b18 · lines 643–645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> rf(w) .=
> ````

### Evidence r79

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b19 · lines 649–651 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> @w1
> ````

### Evidence r80

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b20 · lines 655–657 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> @w2
> ````

### Evidence r81

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b21 · lines 661–663 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> @wd
> ````

### Evidence r82

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b22 · lines 667–669 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> ✓@f(w)
> ````

### Evidence r83

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b23 · lines 673–675 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> ◆>
> ````

### Evidence r84

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b24 · lines 679–687 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> This derivative vector is the gradient of f with respect to w. SGD methods are “gradient
> descent” methods because the overall step in wt is proportional to the negative gradient
> of the example’s squared error (9.4). This is the direction in which the error falls most
> rapidly. Gradient descent methods are called “stochastic” when the update is done, as
> here, on only a single example, which might have been selected stochastically. Over many
> examples, making small steps, the overall e↵ect is to minimize an average performance
> measure such as the VE.
> ````

### Evidence r85

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b25 · lines 691–701 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> It may not be immediately apparent why SGD takes only a small step in the direction
> of the gradient. Could we not move all the way in this direction and completely eliminate
> the error on the example? In many cases this could be done, but usually it is not desirable.
> Remember that we do not seek or expect to ﬁnd a value function that has zero error for
> all states, but only an approximation that balances the errors in di↵erent states. If we
> completely corrected each example in one step, then we would not ﬁnd such a balance.
> In fact, the convergence results for SGD methods assume that ↵decreases over time. If
> it decreases in such a way as to satisfy the standard stochastic approximation conditions
> (2.7), then the SGD method (9.5) is guaranteed to converge to a local optimum.
> ````

### Evidence r86

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · b26 · lines 705–710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> ````text
> We turn now to the case in which the target output, here denoted Ut 2 R, of the tth
> training example, St 7! Ut, is not the true value, v⇡(St), but some, possibly random,
> approximation to it. For example, Ut might be a noise-corrupted version of v⇡(St), or it
> might be one of the bootstrapping targets using ˆv mentioned in the previous section. In
> ````

### Evidence r87

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 223 · book page 201 · visual evidence · lines 714–714 · [[AI Engineer - Attachments/RLbook2020.pdf#page=223|PDF page 223]]

> Page inventory records 0 embedded image placements and 7 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=223|View original page]]

### Evidence r89

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b02 · lines 725–729 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> these cases we cannot perform the exact update (9.5) because v⇡(St) is unknown, but
> we can approximate it by substituting Ut in place of v⇡(St). This yields the following
> general SGD method for state-value prediction:
> ````

### Evidence r90

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b03 · lines 733–735 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r91

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b04 · lines 739–742 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> rˆv(St,wt).
> (9.7)
> ````

### Evidence r92

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b05 · lines 746–748 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> Ut −ˆv(St,wt)
> ````

### Evidence r93

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b06 · lines 752–754 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> h
> ````

### Evidence r94

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b07 · lines 758–760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> i
> ````

### Evidence r95

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b08 · lines 764–768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> If Ut is an unbiased estimate, that is, if E[Ut|St =s] = v⇡(s), for each t, then wt is
> guaranteed to converge to a local optimum under the usual stochastic approximation
> conditions (2.7) for decreasing ↵.
> ````

### Evidence r96

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b09 · lines 772–775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> For example, suppose the states in the examples are the states generated by interaction
> (or simulated interaction) with the environment using policy ⇡. Because the true value of
> ````

### Evidence r97

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b10 · lines 779–783 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> a state is the expected value of the return following it, the Monte Carlo target Ut .= Gt is
> by deﬁnition an unbiased estimate of v⇡(St). With this choice, the general SGD method
> (9.7) converges to a locally optimal approximation to v⇡(St). Thus, the gradient-descent
> ````

### Evidence r98

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b11 · lines 787–790 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> version of Monte Carlo state-value prediction is guaranteed to ﬁnd a locally optimal
> solution. Pseudocode for a complete algorithm is shown in the box below.
> ````

### Evidence r99

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b12 · lines 794–796 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> Gradient Monte Carlo Algorithm for Estimating ˆv ⇡v⇡
> ````

### Evidence r100

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b13 · lines 800–805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> Input: the policy ⇡to be evaluated
> Input: a di↵erentiable function ˆv : S ⇥Rd ! R
> Algorithm parameter: step size ↵> 0
> Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
> ````

### Evidence r101

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b14 · lines 809–811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> Loop forever (for each episode):
> ````

### Evidence r102

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b15 · lines 815–818 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> Generate an episode S0, A0, R1, S1, A1, . . . , RT , ST using ⇡
> Loop for each step of episode, t = 0, 1, . . . , T −1:
> ````

### Evidence r103

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b16 · lines 822–824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> w w + ↵
> ````

### Evidence r104

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b17 · lines 828–830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> rˆv(St,w)
> ````

### Evidence r105

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b18 · lines 834–836 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> Gt −ˆv(St,w)
> ````

### Evidence r106

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b19 · lines 840–842 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> ⇥
> ````

### Evidence r107

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b20 · lines 846–848 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> ⇤
> ````

### Evidence r108

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b21 · lines 852–856 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> One does not obtain the same guarantees if a bootstrapping estimate of v⇡(St) is used
> as the target Ut in (9.7). Bootstrapping targets such as n-step returns Gt:t+n or the DP
> target P
> ````

### Evidence r109

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b22 · lines 860–870 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> a,s0,r ⇡(a|St)p(s0, r|St, a)[r + γˆv(s0,wt)] all depend on the current value of the
> weight vector wt, which implies that they will be biased and that they will not produce a
> true gradient-descent method. One way to look at this is that the key step from (9.4)
> to (9.5) relies on the target being independent of wt. This step would not be valid if
> a bootstrapping estimate were used in place of v⇡(St). Bootstrapping methods are not
> in fact instances of true gradient descent (Barnard, 1993). They take into account the
> e↵ect of changing the weight vector wt on the estimate, but ignore its e↵ect on the target.
> They include only a part of the gradient and, accordingly, we call them semi-gradient
> methods.
> ````

### Evidence r110

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · b23 · lines 874–880 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> ````text
> Although semi-gradient (bootstrapping) methods do not converge as robustly as
> gradient methods, they do converge reliably in important cases such as the linear case
> discussed in the next section. Moreover, they o↵er important advantages that make them
> often clearly preferred. One reason for this is that they typically enable signiﬁcantly faster
> learning, as we have seen in Chapters 6 and 7. Another is that they enable learning to
> ````

### Evidence r111

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 224 · book page 202 · visual evidence · lines 884–884 · [[AI Engineer - Attachments/RLbook2020.pdf#page=224|PDF page 224]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=224|View original page]]

### Evidence r113

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b02 · lines 895–900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> be continual and online, without waiting for the end of an episode. This enables them to
> be used on continuing problems and provides computational advantages. A prototypical
> semi-gradient method is semi-gradient TD(0), which uses Ut .= Rt+1 + γˆv(St+1,w) as its
> target. Complete pseudocode for this method is given in the box below.
> ````

### Evidence r114

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b03 · lines 904–906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> Semi-gradient TD(0) for estimating ˆv ⇡v⇡
> ````

### Evidence r115

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b04 · lines 910–915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> Input: the policy ⇡to be evaluated
> Input: a di↵erentiable function ˆv : S+ ⇥Rd ! R such that ˆv(terminal,·) = 0
> Algorithm parameter: step size ↵> 0
> Initialize value-function weights w 2 Rd arbitrarily (e.g., w = 0)
> ````

### Evidence r116

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b05 · lines 919–921 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> Loop for each episode:
> ````

### Evidence r117

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b06 · lines 925–928 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> Initialize S
> Loop for each step of episode:
> ````

### Evidence r118

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b07 · lines 932–935 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> Choose A ⇠⇡(·|S)
> Take action A, observe R, S0
> ````

### Evidence r119

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b08 · lines 939–941 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> w w + ↵
> ````

### Evidence r120

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b09 · lines 945–947 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> R + γˆv(S0,w) −ˆv(S,w)
> ````

### Evidence r121

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b10 · lines 951–953 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> ⇥
> ````

### Evidence r122

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b11 · lines 957–959 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> ⇤
> ````

### Evidence r123

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b12 · lines 963–966 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> rˆv(S,w)
> S S0
> ````

### Evidence r124

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b13 · lines 970–972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> until S is terminal
> ````

### Evidence r125

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b14 · lines 976–983 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> State aggregation is a simple form of generalizing function approximation in which
> states are grouped together, with one estimated value (one component of the weight
> vector w) for each group. The value of a state is estimated as its group’s component,
> and when the state is updated, that component alone is updated. State aggregation
> is a special case of SGD (9.7) in which the gradient, rˆv(St,wt), is 1 for St’s group’s
> component and 0 for the other components.
> ````

### Evidence r126

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b15 · lines 987–997 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> Example 9.1: State Aggregation on the 1000-state Random Walk Consider a
> 1000-state version of the random walk task (Examples 6.2 and 7.1 on pages 125 and
> 144). The states are numbered from 1 to 1000, left to right, and all episodes begin near
> the center, in state 500. State transitions are from the current state to one of the 100
> neighboring states to its left, or to one of the 100 neighboring states to its right, all with
> equal probability. Of course, if the current state is near an edge, then there may be fewer
> than 100 neighbors on that side of it. In this case, all the probability that would have
> gone into those missing neighbors goes into the probability of terminating on that side
> (thus, state 1 has a 0.5 chance of terminating on the left, and state 950 has a 0.25 chance
> ````

### Evidence r127

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b16 · lines 1001–1005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> of terminating on the right). As usual, termination on the left produces a reward of
> −1, and termination on the right produces a reward of +1. All other transitions have a
> reward of zero. We use this task as a running example throughout this section.
> ````

### Evidence r128

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · b17 · lines 1009–1016 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> ````text
> Figure 9.1 shows the true value function v⇡for this task. It is nearly a straight line,
> curving very slightly toward the horizontal for the last 100 states at each end. Also shown
> is the ﬁnal approximate value function learned by the gradient Monte-Carlo algorithm
> with state aggregation after 100,000 episodes with a step size of ↵= 2 ⇥10−5. For the
> state aggregation, the 1000 states were partitioned into 10 groups of 100 states each (i.e.,
> states 1–100 were one group, states 101–200 were another, and so on). The staircase e↵ect
> ````

### Evidence r129

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 225 · book page 203 · visual evidence · lines 1020–1020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=225|PDF page 225]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=225|View original page]]

### Evidence r131

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b02 · lines 1031–1033 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> 0.0137
> ````

### Evidence r132

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b03 · lines 1037–1039 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> 1
> ````

### Evidence r133

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b04 · lines 1043–1046 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
>     True 
> value v⇡
> ````

### Evidence r134

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b05 · lines 1050–1052 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
>     Approximate 
> ````

### Evidence r135

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b06 · lines 1056–1058 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> Distribution
> ````

### Evidence r136

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b07 · lines 1062–1064 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> 0
> ````

### Evidence r137

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b08 · lines 1068–1070 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> MC value ˆv
> ````

### Evidence r138

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b09 · lines 1074–1077 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> Value
> scale
> ````

### Evidence r139

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b10 · lines 1081–1083 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> scale
> ````

### Evidence r140

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b11 · lines 1087–1089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> µ
> ````

### Evidence r141

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b12 · lines 1093–1096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
>     State distribution  
> 0.0017
> ````

### Evidence r142

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b13 · lines 1100–1102 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> -1
> ````

### Evidence r143

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b14 · lines 1106–1109 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> 1000
> 1
> ````

### Evidence r144

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b15 · lines 1113–1116 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> 0
> State
> ````

### Evidence r145

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b16 · lines 1120–1123 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> Figure 9.1: Function approximation by state aggregation on the 1000-state random walk task,
> using the gradient Monte Carlo algorithm (page 202).
> ````

### Evidence r146

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b17 · lines 1127–1131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> shown in the ﬁgure is typical of state aggregation; within each group, the approximate
> value is constant, and it changes abruptly from one group to the next. These approximate
> values are close to the global minimum of the VE (9.1).
> ````

### Evidence r147

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b18 · lines 1135–1150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> Some of the details of the approximate values are best appreciated by reference to
> the state distribution µ for this task, shown in the lower portion of the ﬁgure with a
> right-side scale. State 500, in the center, is the ﬁrst state of every episode, but is rarely
> visited again. On average, about 1.37% of the time steps are spent in the start state.
> The states reachable in one step from the start state are the second most visited, with
> about 0.17% of the time steps being spent in each of them. From there µ falls o↵almost
> linearly, reaching about 0.0147% at the extreme states 1 and 1000. The most visible
> e↵ect of the distribution is on the leftmost groups, whose values are clearly shifted higher
> than the unweighted average of the true values of states within the group, and on the
> rightmost groups, whose values are clearly shifted lower. This is due to the states in
> these areas having the greatest asymmetry in their weightings by µ. For example, in the
> leftmost group, state 100 is weighted more than 3 times more strongly than state 1. Thus
> the estimate for the group is biased toward the true value of state 100, which is higher
> than the true value of state 1.
> ````

### Evidence r148

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b19 · lines 1154–1157 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> 9.4
> Linear Methods
> ````

### Evidence r149

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · b20 · lines 1161–1166 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> ````text
> One of the most important special cases of function approximation is that in which the
> approximate function, ˆv(·,w), is a linear function of the weight vector, w. Corresponding
> to every state s, there is a real-valued vector x(s) .= (x1(s), x2(s), . . . , xd(s))>, with the
> same number of components as w. Linear methods approximate the state-value function
> ````

### Evidence r150

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 226 · book page 204 · visual evidence · lines 1170–1170 · [[AI Engineer - Attachments/RLbook2020.pdf#page=226|PDF page 226]]

> Page inventory records 1 embedded image placements and 26 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=226|View original page]]

### Evidence r152

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b02 · lines 1181–1183 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> by the inner product between w and x(s):
> ````

### Evidence r153

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b03 · lines 1187–1189 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> ˆv(s,w) .= w>x(s) .=
> ````

### Evidence r154

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b04 · lines 1193–1196 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> wixi(s).
> (9.8)
> ````

### Evidence r155

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b05 · lines 1200–1202 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> i=1
> ````

### Evidence r156

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b06 · lines 1206–1209 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> d
> X
> ````

### Evidence r157

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b07 · lines 1213–1216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> In this case the approximate value function is said to be linear in the weights, or simply
> linear.
> ````

### Evidence r158

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b08 · lines 1220–1228 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> The vector x(s) is called a feature vector representing state s. Each component xi(s)
> of x(s) is the value of a function xi : S ! R. We think of a feature as the entirety of one
> of these functions, and we call its value for a state s a feature of s. For linear methods,
> features are basis functions because they form a linear basis for the set of approximate
> functions. Constructing d-dimensional feature vectors to represent states is the same as
> selecting a set of d basis functions. Features may be deﬁned in many di↵erent ways; we
> cover a few possibilities in the next sections.
> ````

### Evidence r159

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b09 · lines 1232–1235 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> It is natural to use SGD updates with linear function approximation. The gradient of
> the approximate value function with respect to w in this case is
> ````

### Evidence r160

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b10 · lines 1239–1241 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> rˆv(s,w) = x(s).
> ````

### Evidence r161

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b11 · lines 1245–1248 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> Thus, in the linear case the general SGD update (9.7) reduces to a particularly simple
> form:
> ````

### Evidence r162

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b12 · lines 1252–1254 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> x(St).
> ````

### Evidence r163

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b13 · lines 1258–1260 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r164

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b14 · lines 1264–1266 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> Ut −ˆv(St,wt)
> ````

### Evidence r165

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b15 · lines 1270–1272 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> h
> ````

### Evidence r166

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b16 · lines 1276–1278 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> i
> ````

### Evidence r167

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b17 · lines 1282–1286 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> Because it is so simple, the linear SGD case is one of the most favorable for mathematical
> analysis. Almost all useful convergence results for learning systems of all kinds are for
> linear (or simpler) function approximation methods.
> ````

### Evidence r168

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b18 · lines 1290–1297 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> In particular, in the linear case there is only one optimum (or, in degenerate cases,
> one set of equally good optima), and thus any method that is guaranteed to converge to
> or near a local optimum is automatically guaranteed to converge to or near the global
> optimum. For example, the gradient Monte Carlo algorithm presented in the previous
> section converges to the global optimum of the VE under linear function approximation
> if ↵is reduced over time according to the usual conditions.
> ````

### Evidence r169

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b19 · lines 1301–1308 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> The semi-gradient TD(0) algorithm presented in the previous section also converges
> under linear function approximation, but this does not follow from general results on
> SGD; a separate theorem is necessary. The weight vector converged to is also not the
> global optimum, but rather a point near the local optimum. It is useful to consider this
> important case in more detail, speciﬁcally for the continuing case. The update at each
> time t is
> ````

### Evidence r170

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b20 · lines 1312–1315 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> xt
> (9.9)
> ````

### Evidence r171

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b21 · lines 1319–1321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> wt+1 .= wt + ↵
> ````

### Evidence r172

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b22 · lines 1325–1327 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> Rt+1 + γw>
> ````

### Evidence r173

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b23 · lines 1331–1333 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> t xt
> ````

### Evidence r174

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b24 · lines 1337–1339 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> t xt+1 −w>
> ````

### Evidence r175

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b25 · lines 1343–1345 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> ⇣
> ````

### Evidence r176

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b26 · lines 1349–1351 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> ⌘
> ````

### Evidence r177

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b27 · lines 1355–1357 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> ,
> ````

### Evidence r178

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b28 · lines 1361–1363 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> = wt + ↵
> ````

### Evidence r179

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b29 · lines 1367–1369 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> Rt+1xt −xt
> ````

### Evidence r180

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b30 · lines 1373–1375 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> xt −γxt+1
> ````

### Evidence r181

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b31 · lines 1379–1381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> ⇣
> ````

### Evidence r182

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b32 · lines 1385–1387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> ⌘
> ````

### Evidence r183

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b33 · lines 1391–1393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> #
> ````

### Evidence r184

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b34 · lines 1397–1399 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> $>wt
> ````

### Evidence r185

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b35 · lines 1403–1406 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> where here we have used the notational shorthand xt = x(St). Once the system has
> reached steady state, for any given wt, the expected next weight vector can be written
> ````

### Evidence r186

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · b36 · lines 1410–1413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> ````text
> E[wt+1|wt] = wt + ↵(b −Awt),
> (9.10)
> ````

### Evidence r187

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 227 · book page 205 · visual evidence · lines 1417–1417 · [[AI Engineer - Attachments/RLbook2020.pdf#page=227|PDF page 227]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=227|View original page]]

### Evidence r189

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b02 · lines 1428–1430 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> where
> ````

### Evidence r190

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b03 · lines 1434–1436 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> xt
> ````

### Evidence r191

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b04 · lines 1440–1444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> b .= E[Rt+1xt] 2 Rd
> and
> A .= E
> ````

### Evidence r192

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b05 · lines 1448–1451 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> 2 Rd⇥d
> (9.11)
> ````

### Evidence r193

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b06 · lines 1455–1457 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> xt −γxt+1
> ````

### Evidence r194

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b07 · lines 1461–1463 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> h
> ````

### Evidence r195

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b08 · lines 1467–1469 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> #
> ````

### Evidence r196

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b09 · lines 1473–1475 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> $>i
> ````

### Evidence r197

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b10 · lines 1479–1482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> From (9.10) it is clear that, if the system converges, it must converge to the weight vector
> wTD at which
> ````

### Evidence r198

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b11 · lines 1486–1488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> b −AwTD = 0
> ````

### Evidence r199

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b12 · lines 1492–1498 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> )
> b = AwTD
> )
> wTD .= A−1b.
> (9.12)
> ````

### Evidence r200

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b13 · lines 1502–1506 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> This quantity is called the TD ﬁxed point. In fact linear semi-gradient TD(0) converges
> to this point. Some of the theory proving its convergence, and the existence of the inverse
> above, is given in the box.
> ````

### Evidence r201

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b14 · lines 1510–1512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> Proof of Convergence of Linear TD(0)
> ````

### Evidence r202

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b15 · lines 1516–1518 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> What properties assure convergence of the linear TD(0) algorithm (9.9)? Some
> ````

### Evidence r203

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b16 · lines 1522–1524 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> insight can be gained by rewriting (9.10) as
> ````

### Evidence r204

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b17 · lines 1528–1531 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> E[wt+1|wt] = (I −↵A)wt + ↵b.
> (9.13)
> ````

### Evidence r205

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b18 · lines 1535–1547 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> Note that the matrix A multiplies the weight vector wt and not b; only A is
> important to convergence. To develop intuition, consider the special case in which
> A is a diagonal matrix. If any of the diagonal elements are negative, then the
> corresponding diagonal element of I −↵A will be greater than one, and the
> corresponding component of wt will be ampliﬁed, which will lead to divergence if
> continued. On the other hand, if the diagonal elements of A are all positive, then
> ↵can be chosen smaller than one over the largest of them, such that I −↵A is
> diagonal with all diagonal elements between 0 and 1. In this case the ﬁrst term
> of the update tends to shrink wt, and stability is assured. In general, wt will be
> reduced toward zero whenever A is positive deﬁnite, meaning y>Ay > 0 for any
> real vector y 6= 0. Positive deﬁniteness also ensures that the inverse A−1 exists.
> ````

### Evidence r206

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b19 · lines 1551–1554 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> For linear TD(0), in the continuing case with γ < 1, the A matrix (9.11) can be
> written
> ````

### Evidence r207

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b20 · lines 1558–1560 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> A =
> ````

### Evidence r208

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b21 · lines 1564–1566 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> µ(s)
> ````

### Evidence r209

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b22 · lines 1570–1572 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> ⇡(a|s)
> ````

### Evidence r210

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b23 · lines 1576–1578 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> p(r, s0|s, a)x(s)
> ````

### Evidence r211

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b24 · lines 1582–1584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> x(s) −γx(s0)
> ````

### Evidence r212

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b25 · lines 1588–1590 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> s
> ````

### Evidence r213

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b26 · lines 1594–1596 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> a
> ````

### Evidence r214

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b27 · lines 1600–1602 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> r,s0
> ````

### Evidence r215

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b28 · lines 1606–1608 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> X
> ````

### Evidence r216

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b29 · lines 1612–1614 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> X
> ````

### Evidence r217

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b30 · lines 1618–1620 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> X
> ````

### Evidence r218

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b31 · lines 1624–1626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> #
> ````

### Evidence r219

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b32 · lines 1630–1632 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> $>
> ````

### Evidence r220

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b33 · lines 1636–1638 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> =
> ````

### Evidence r221

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b34 · lines 1642–1644 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> µ(s)
> ````

### Evidence r222

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b35 · lines 1648–1650 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> p(s0|s)x(s)
> ````

### Evidence r223

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b36 · lines 1654–1656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> x(s) −γx(s0)
> ````

### Evidence r224

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b37 · lines 1660–1662 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> s
> ````

### Evidence r225

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b38 · lines 1666–1668 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> s0
> ````

### Evidence r226

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b39 · lines 1672–1674 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> X
> ````

### Evidence r227

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b40 · lines 1678–1680 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> X
> ````

### Evidence r228

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b41 · lines 1684–1686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> #
> ````

### Evidence r229

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b42 · lines 1690–1692 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> $>
> ````

### Evidence r230

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b43 · lines 1696–1698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> =
> ````

### Evidence r231

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b44 · lines 1702–1704 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> µ(s)x(s)
> ````

### Evidence r232

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b45 · lines 1708–1710 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> x(s) −γ
> ````

### Evidence r233

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b46 · lines 1714–1716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> p(s0|s)x(s0)
> ````

### Evidence r234

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b47 · lines 1720–1722 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> s
> ````

### Evidence r235

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b48 · lines 1726–1728 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> s0
> ````

### Evidence r236

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b49 · lines 1732–1734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> ✓
> ````

### Evidence r237

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b50 · lines 1738–1740 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> ◆>
> ````

### Evidence r238

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b51 · lines 1744–1746 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> X
> ````

### Evidence r239

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b52 · lines 1750–1752 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> X
> ````

### Evidence r240

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b53 · lines 1756–1758 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> = X>D(I −γP)X,
> ````

### Evidence r241

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · b54 · lines 1762–1765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> ````text
> where µ(s) is the stationary distribution under ⇡, p(s0|s) is the probability of
> transition from s to s0 under policy ⇡, P is the |S|⇥|S| matrix of these probabilities,
> ````

### Evidence r242

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 228 · book page 206 · visual evidence · lines 1769–1769 · [[AI Engineer - Attachments/RLbook2020.pdf#page=228|PDF page 228]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=228|View original page]]

### Evidence r244

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b02 · lines 1780–1784 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> D is the |S| ⇥|S| diagonal matrix with the µ(s) on its diagonal, and X is the |S| ⇥d
> matrix with x(s) as its rows. From here it is clear that the inner matrix D(I −γP)
> is key to determining the positive deﬁniteness of A.
> ````

### Evidence r245

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b03 · lines 1788–1805 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> For a key matrix of this form, positive deﬁniteness is assured if all of its columns
> sum to a nonnegative number. This was shown by Sutton (1988, p. 27) based
> on two previously established theorems. One theorem says that any matrix M
> is positive deﬁnite if and only if the symmetric matrix S = M + M> is positive
> deﬁnite (Sutton 1988, appendix). The second theorem says that any symmetric
> real matrix S is positive deﬁnite if all of its diagonal entries are positive and greater
> than the sum of the absolute values of the corresponding o↵-diagonal entries (Varga
> 1962, p. 23). For our key matrix, D(I −γP), the diagonal entries are positive
> and the o↵-diagonal entries are negative, so all we have to show is that each row
> sum plus the corresponding column sum is positive. The row sums are all positive
> because P is a stochastic matrix and γ < 1. Thus it only remains to show that
> the column sums are nonnegative. Note that the row vector of the column sums
> of any matrix M can be written as 1>M, where 1 is the column vector with all
> components equal to 1. Let µ denote the |S|-vector of the µ(s), where µ = P>µ by
> virtue of µ being the stationary distribution. The column sums of our key matrix,
> then, are:
> ````

### Evidence r246

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b04 · lines 1809–1811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> 1>D(I −γP) = µ>(I −γP)
> ````

### Evidence r247

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b05 · lines 1815–1817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> = µ> −γµ>P
> ````

### Evidence r248

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b06 · lines 1821–1824 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> = µ> −γµ>
> (because µ is the stationary distribution)
> ````

### Evidence r249

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b07 · lines 1828–1830 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> = (1 −γ)µ>,
> ````

### Evidence r250

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b08 · lines 1834–1839 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> all components of which are positive. Thus, the key matrix and its A matrix
> are positive deﬁnite, and on-policy TD(0) is stable. (Additional conditions and a
> schedule for reducing ↵over time are needed to prove convergence with probability
> one.)
> ````

### Evidence r251

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b09 · lines 1843–1846 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> At the TD ﬁxed point, it has also been proven (in the continuing case) that the VE is
> within a bounded expansion of the lowest possible error:
> ````

### Evidence r252

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b10 · lines 1850–1856 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> VE(wTD) 
> 1
> 1 −γ min
> w VE(w).
> (9.14)
> ````

### Evidence r253

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · b11 · lines 1860–1870 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> ````text
> That is, the asymptotic error of the TD method is no more than
> 1
> 1−γ times the smallest
> possible error, that attained in the limit by the Monte Carlo method. Because γ is often
> near one, this expansion factor can be quite large, so there is substantial potential loss in
> asymptotic performance with the TD method. On the other hand, recall that the TD
> methods are often of vastly reduced variance compared to Monte Carlo methods, and
> thus faster, as we saw in Chapters 6 and 7. Which method will be best depends on the
> nature of the approximation and problem, and on how long learning continues.
> ````

### Evidence r254

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 229 · book page 207 · visual evidence · lines 1874–1874 · [[AI Engineer - Attachments/RLbook2020.pdf#page=229|PDF page 229]]

> Page inventory records 0 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=229|View original page]]

### Evidence r256

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b02 · lines 1885–1888 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> A bound analogous to (9.14) applies to other on-policy bootstrapping methods as well.
> For example, linear semi-gradient DP (Eq. 9.7 with Ut .= P
> ````

### Evidence r257

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b03 · lines 1892–1894 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> a ⇡(a|St) P
> ````

### Evidence r258

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b04 · lines 1898–1907 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> s0,r p(s0, r|St, a)[r+
> γˆv(s0,wt)]) with updates according to the on-policy distribution will also converge to
> the TD ﬁxed point. One-step semi-gradient action-value methods, such as semi-gradient
> Sarsa(0) covered in the next chapter converge to an analogous ﬁxed point and an analogous
> bound. For episodic tasks, there is a slightly di↵erent but related bound (see Bertsekas
> and Tsitsiklis, 1996). There are also a few technical conditions on the rewards, features,
> and decrease in the step-size parameter, which we have omitted here. The full details
> can be found in the original paper (Tsitsiklis and Van Roy, 1997).
> ````

### Evidence r259

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b05 · lines 1911–1916 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> Critical to these convergence results is that states are updated according to the on-
> policy distribution. For other update distributions, bootstrapping methods using function
> approximation may actually diverge to inﬁnity. Examples of this and a discussion of
> possible solution methods are given in Chapter 11.
> ````

### Evidence r260

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b06 · lines 1920–1926 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> Example 9.2: Bootstrapping on the 1000-state Random Walk State aggregation
> is a special case of linear function approximation, so let’s return to the 1000-state random
> walk to illustrate some of the observations made in this chapter. The left panel of
> Figure 9.2 shows the ﬁnal value function learned by the semi-gradient TD(0) algorithm
> (page 203) using the same state aggregation as in Example 9.1. We see that the near-
> ````

### Evidence r261

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b07 · lines 1930–1933 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> asymptotic TD approximation is indeed farther from the true values than the Monte
> Carlo approximation shown in Figure 9.1.
> ````

### Evidence r262

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b08 · lines 1937–1945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> Nevertheless, TD methods retain large potential advantages in learning rate, and
> generalize Monte Carlo methods, as we investigated fully with n-step TD methods in
> Chapter 7. The right panel of Figure 9.2 shows results with an n-step semi-gradient
> TD method using state aggregation on the 1000-state random walk that are strikingly
> similar to those we obtained earlier with tabular methods and the 19-state random
> walk (Figure 7.2). To obtain such quantitatively similar results we switched the state
> aggregation to 20 groups of 50 states each. The 20 groups were then quantitatively close
> ````

### Evidence r263

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b09 · lines 1949–1951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.55
> ````

### Evidence r264

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b10 · lines 1955–1957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 1
> ````

### Evidence r265

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b11 · lines 1961–1963 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.5
> ````

### Evidence r266

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b12 · lines 1967–1973 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> n=32
> n=64
> 128
> 512
> 256
> ````

### Evidence r267

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b13 · lines 1977–1980 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
>     True 
> value v⇡
> ````

### Evidence r268

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b14 · lines 1984–1986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.45
> ````

### Evidence r269

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b15 · lines 1990–1992 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
>     Approximate 
> ````

### Evidence r270

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b16 · lines 1996–1998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.4
> ````

### Evidence r271

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b17 · lines 2002–2006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> Average
> RMS error
> over 1000 states
> ````

### Evidence r272

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b18 · lines 2010–2012 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> TD value
> ````

### Evidence r273

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b19 · lines 2016–2018 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> ˆv
> ````

### Evidence r274

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b20 · lines 2022–2024 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0
> ````

### Evidence r275

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b21 · lines 2028–2030 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> n=1
> ````

### Evidence r276

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b22 · lines 2034–2036 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> and ﬁrst 10 
> ````

### Evidence r277

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b23 · lines 2040–2042 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.35
> ````

### Evidence r278

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b24 · lines 2046–2048 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> episodes
> ````

### Evidence r279

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b25 · lines 2052–2054 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> n=16
> ````

### Evidence r280

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b26 · lines 2058–2060 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.3
> ````

### Evidence r281

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b27 · lines 2064–2068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> n=2
> n=4
> n=8
> ````

### Evidence r282

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b28 · lines 2072–2074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.25
> ````

### Evidence r283

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b29 · lines 2078–2080 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> -1
> ````

### Evidence r284

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b30 · lines 2084–2086 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 1
> ````

### Evidence r285

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b31 · lines 2090–2092 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 1000
> ````

### Evidence r286

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b32 · lines 2096–2098 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> State
> ````

### Evidence r287

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b33 · lines 2102–2110 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> 0.4
> 0.2
> 0
> 0.8
> 0.6
> 1
> ↵
> ````

### Evidence r288

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · b34 · lines 2114–2119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> ````text
> Figure 9.2: Bootstrapping with state aggregation on the 1000-state random walk task. Left:
> Asymptotic values of semi-gradient TD are worse than the asymptotic Monte Carlo values in
> Figure 9.1. Right: Performance of n-step methods with state-aggregation are strikingly similar
> to those with tabular representations (cf. Figure 7.2). These data are averages over 100 runs.
> ````

### Evidence r289

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 230 · book page 208 · visual evidence · lines 2123–2123 · [[AI Engineer - Attachments/RLbook2020.pdf#page=230|PDF page 230]]

> Page inventory records 2 embedded image placements and 20 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=230|View original page]]

### Evidence r291

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b02 · lines 2134–2142 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> to the 19 states of the tabular problem. In particular, recall that state transitions were
> up to 100 states to the left or right. A typical transition would then be of 50 states to
> the right or left, which is quantitatively analogous to the single-state state transitions of
> the 19-state tabular system. To complete the match, we use here the same performance
> measure—an unweighted average of the RMS error over all states and over the ﬁrst
> 10 episodes—rather than a VE objective as is otherwise more appropriate when using
> function approximation.
> ````

### Evidence r292

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b03 · lines 2146–2150 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> The semi-gradient n-step TD algorithm used in the example above is the natural
> extension of the tabular n-step TD algorithm presented in Chapter 7 to semi-gradient
> function approximation. Pseudocode is given in the box below.
> ````

### Evidence r293

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b04 · lines 2154–2156 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> n-step semi-gradient TD for estimating ˆv ⇡v⇡
> ````

### Evidence r294

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b05 · lines 2160–2166 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> Input: the policy ⇡to be evaluated
> Input: a di↵erentiable function ˆv : S+ ⇥Rd ! R such that ˆv(terminal,·) = 0
> Algorithm parameters: step size ↵> 0, a positive integer n
> Initialize value-function weights w arbitrarily (e.g., w = 0)
> All store and access operations (St and Rt) can take their index mod n + 1
> ````

### Evidence r295

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b06 · lines 2170–2172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> Loop for each episode:
> ````

### Evidence r296

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b07 · lines 2176–2195 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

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

### Evidence r297

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b08 · lines 2199–2208 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> i=⌧+1
> γi−⌧−1Ri
> |
> If ⌧+ n < T, then: G G + γnˆv(S⌧+n,w)
> (G⌧:⌧+n)
> |
> w w + ↵[G −ˆv(S⌧,w)] rˆv(S⌧,w)
> Until ⌧= T −1
> ````

### Evidence r298

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b09 · lines 2212–2214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> The key equation of this algorithm, analogous to (7.2), is
> ````

### Evidence r299

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b10 · lines 2218–2221 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> wt+n .= wt+n−1 + ↵[Gt:t+n −ˆv(St,wt+n−1)] rˆv(St,wt+n−1),
> 0 t < T, (9.15)
> ````

### Evidence r300

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b11 · lines 2225–2227 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> where the n-step return is generalized from (7.1) to
> ````

### Evidence r301

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b12 · lines 2231–2233 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> Gt:t+n .= Rt+1 +γRt+2 +· · ·+γn−1Rt+n +γnˆv(St+n,wt+n−1), 0 t T −n. (9.16)
> ````

### Evidence r302

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b13 · lines 2237–2239 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> Exercise 9.1 Show that tabular methods such as presented in Part I of this book are a
> ````

### Evidence r303

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · b14 · lines 2243–2246 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> ````text
> special case of linear function approximation. What would the feature vectors be?
> ⇤
> ````

### Evidence r304

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 231 · book page 209 · visual evidence · lines 2250–2250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=231|PDF page 231]]

> Page inventory records 0 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=231|View original page]]

### Evidence r306

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b02 · lines 2261–2264 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> 9.5
> Feature Construction for Linear Methods
> ````

### Evidence r307

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b03 · lines 2268–2279 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> Linear methods are interesting because of their convergence guarantees, but also because
> in practice they can be very eﬃcient in terms of both data and computation. Whether or
> not this is so depends critically on how the states are represented in terms of features,
> which we investigate in this large section. Choosing features appropriate to the task is
> an important way of adding prior domain knowledge to reinforcement learning systems.
> Intuitively, the features should correspond to the aspects of the state space along which
> generalization may be appropriate. If we are valuing geometric objects, for example,
> we might want to have features for each possible shape, color, size, or function. If we
> are valuing states of a mobile robot, then we might want to have features for locations,
> degrees of remaining battery power, recent sonar readings, and so on.
> ````

### Evidence r308

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b04 · lines 2283–2294 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> A limitation of the linear form is that it cannot take into account any interactions
> between features, such as the presence of feature i being good only in the absence of
> feature j. For example, in the pole-balancing task (Example 3.4), high angular velocity
> can be either good or bad depending on the angle. If the angle is high, then high angular
> velocity means an imminent danger of falling—a bad state—whereas if the angle is low,
> then high angular velocity means the pole is righting itself—a good state. A linear value
> function could not represent this if its features coded separately for the angle and the
> angular velocity. It needs instead, or in addition, features for combinations of these two
> underlying state dimensions. In the following subsections we consider a variety of general
> ways of doing this.
> ````

### Evidence r310

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b06 · lines 2305–2310 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> The states of many problems are initially expressed as numbers, such as positions and
> velocities in the pole-balancing task (Example 3.4), the number of cars in each lot in the
> Jack’s car rental problem (Example 4.2), or the gambler’s capital in the gambler problem
> (Example 4.3). In these types of problems, function approximation for reinforcement
> ````

### Evidence r311

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b07 · lines 2314–2321 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> learning has much in common with the familiar tasks of interpolation and regression.
> Various families of features commonly used for interpolation and regression can also be
> used in reinforcement learning. Polynomials make up one of the simplest families of
> features used for interpolation and regression. While the basic polynomial features we
> discuss here do not work as well as other types of features in reinforcement learning, they
> serve as a good introduction because they are simple and familiar.
> ````

### Evidence r312

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b08 · lines 2325–2330 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> As an example, suppose a reinforcement learning problem has states with two numerical
> dimensions. For a single representative state s, let its two numbers be s1 2 R and s2 2 R.
> You might choose to represent s simply by its two state dimensions, so that x(s) =
> (s1, s2)>, but then you would not be able to take into account any interactions between
> ````

### Evidence r313

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b09 · lines 2334–2341 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> these dimensions. In addition, if both s1 and s2 were zero, then the approximate value
> would have to also be zero. Both limitations can be overcome by instead representing s by
> the four-dimensional feature vector x(s) = (1, s1, s2, s1s2)>. The initial 1 feature allows
> the representation of aﬃne functions in the original state numbers, and the ﬁnal product
> feature, s1s2, enables interactions to be taken into account. Or you might choose to use
> higher-dimensional feature vectors like x(s) = (1, s1, s2, s1s2, s2
> ````

### Evidence r314

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 232 · book page 210 · b10 · lines 2345–2352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=232|PDF page 232]]

> ````text
> 1, s2
> 2, s1s2
> 2, s2
> 1s2, s2
> 1s2
> 2)> to
> ````

### Evidence r317

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b02 · lines 2367–2373 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> take more complex interactions into account. Such feature vectors enable approximations
> as arbitrary quadratic functions of the state numbers—even though the approximation is
> still linear in the weights that have to be learned. Generalizing this example from two
> to k numbers, we can represent highly-complex interactions among a problem’s state
> dimensions:
> ````

### Evidence r318

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b03 · lines 2377–2381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> Suppose each state s corresponds to k numbers, s1, s2, ..., sk, with each si 2 R.
> For this k-dimensional state space, each order-n polynomial-basis feature xi can be
> written as
> ````

### Evidence r319

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b04 · lines 2385–2387 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> xi(s) = ⇧k
> ````

### Evidence r320

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b05 · lines 2391–2393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> j=1sci,j
> ````

### Evidence r321

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b06 · lines 2397–2401 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> j
> ,
> (9.17)
> ````

### Evidence r322

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b07 · lines 2405–2409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> where each ci,j is an integer in the set {0, 1, . . . , n} for an integer n ≥0. These
> features make up the order-n polynomial basis for dimension k, which contains
> (n + 1)k di↵erent features.
> ````

### Evidence r323

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b08 · lines 2413–2421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> Higher-order polynomial bases allow for more accurate approximations of more compli-
> cated functions. But because the number of features in an order-n polynomial basis grows
> exponentially with the dimension k of the natural state space (if n>0), it is generally
> necessary to select a subset of them for function approximation. This can be done using
> prior beliefs about the nature of the function to be approximated, and some automated
> selection methods developed for polynomial regression can be adapted to deal with the
> incremental and nonstationary nature of reinforcement learning.
> ````

### Evidence r324

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b09 · lines 2425–2428 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> Exercise 9.2 Why does (9.17) deﬁne (n + 1)k distinct features for dimension k?
> ⇤
> ````

### Evidence r325

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b10 · lines 2432–2434 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> Exercise 9.3 What n and ci,j produce the feature vectors x(s) = (1, s1, s2, s1s2, s2
> ````

### Evidence r326

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b11 · lines 2438–2442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> 1, s2
> 2,
> s1s2
> ````

### Evidence r327

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b12 · lines 2446–2452 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> 2, s2
> 1s2, s2
> 1s2
> 2)>?
> ⇤
> ````

### Evidence r329

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b14 · lines 2463–2474 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> Another linear function approximation method is based on the time-honored Fourier
> series, which expresses periodic functions as weighted sums of sine and cosine basis
> functions (features) of di↵erent frequencies. (A function f is periodic if f(x) = f(x + ⌧)
> for all x and some period ⌧.) The Fourier series and the more general Fourier transform
> are widely used in applied sciences in part because if a function to be approximated is
> known, then the basis function weights are given by simple formulae and, further, with
> enough basis functions essentially any function can be approximated as accurately as
> desired. In reinforcement learning, where the functions to be approximated are unknown,
> Fourier basis functions are of interest because they are easy to use and can perform well
> in a range of reinforcement learning problems.
> ````

### Evidence r330

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · b15 · lines 2478–2484 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> ````text
> First consider the one-dimensional case. The usual Fourier series representation of a
> function of one dimension having period ⌧represents the function as a linear combination
> of sine and cosine functions that are each periodic with periods that evenly divide ⌧(in
> other words, whose frequencies are integer multiples of a fundamental frequency 1/⌧).
> But if you are interested in approximating an aperiodic function deﬁned over a bounded
> ````

### Evidence r331

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 233 · book page 211 · visual evidence · lines 2488–2488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=233|PDF page 233]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=233|View original page]]

### Evidence r333

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b02 · lines 2499–2503 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> interval, then you can use these Fourier basis features with ⌧set to the length of the
> interval. The function of interest is then just one period of the periodic linear combination
> of the sine and cosine features.
> ````

### Evidence r334

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b03 · lines 2507–2521 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> Furthermore, if you set ⌧to twice the length of the interval of interest and restrict
> attention to the approximation over the half interval [0, ⌧/2], then you can use just the
> cosine features. This is possible because you can represent any even function, that is,
> any function that is symmetric about the origin, with just the cosine basis. So any
> function over the half-period [0, ⌧/2] can be approximated as closely as desired with
> enough cosine features. (Saying “any function” is not exactly correct because the function
> has to be mathematically well-behaved, but we skip this technicality here.) Alternatively,
> it is possible to use just sine features, linear combinations of which are always odd
> functions, that is functions that are anti-symmetric about the origin. But it is generally
> better to keep just the cosine features because “half-even” functions tend to be easier to
> approximate than “half-odd” functions because the latter are often discontinuous at the
> origin. Of course, this does not rule out using both sine and cosine features to approximate
> over the interval [0, ⌧/2], which might be advantageous in some circumstances.
> ````

### Evidence r335

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b04 · lines 2525–2529 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> Following this logic and letting ⌧= 2 so that the features are deﬁned over the half-⌧
> interval [0, 1], the one-dimensional order-n Fourier cosine basis consists of the n + 1
> features
> ````

### Evidence r336

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b05 · lines 2533–2535 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> xi(s) = cos(i⇡s), s 2 [0, 1],
> ````

### Evidence r337

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b06 · lines 2539–2542 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> for i = 0, . . . , n. Figure 9.3 shows one-dimensional Fourier cosine features xi, for i =
> 1, 2, 3, 4; x0 is a constant function.
> ````

### Evidence r338

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b07 · lines 2546–2549 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 1
> 1
> ````

### Evidence r339

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b08 · lines 2553–2556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 1
> 1
> ````

### Evidence r340

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b09 · lines 2560–2563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 1
> 1
> ````

### Evidence r341

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b10 · lines 2567–2570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 1
> 1
> ````

### Evidence r342

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b11 · lines 2574–2576 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.8
> ````

### Evidence r343

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b12 · lines 2580–2582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.8
> ````

### Evidence r344

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b13 · lines 2586–2588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.8
> ````

### Evidence r345

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b14 · lines 2592–2594 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.8
> ````

### Evidence r346

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b15 · lines 2598–2600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.6
> ````

### Evidence r347

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b16 · lines 2604–2606 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.6
> ````

### Evidence r348

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b17 · lines 2610–2612 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.6
> ````

### Evidence r349

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b18 · lines 2616–2618 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.6
> ````

### Evidence r350

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b19 · lines 2622–2624 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.4
> ````

### Evidence r351

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b20 · lines 2628–2630 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.4
> ````

### Evidence r352

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b21 · lines 2634–2636 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.4
> ````

### Evidence r353

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b22 · lines 2640–2642 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.4
> ````

### Evidence r354

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b23 · lines 2646–2648 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.2
> ````

### Evidence r355

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b24 · lines 2652–2654 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.2
> ````

### Evidence r356

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b25 · lines 2658–2660 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.2
> ````

### Evidence r357

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b26 · lines 2664–2666 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0.2
> ````

### Evidence r358

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b27 · lines 2670–2672 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0
> ````

### Evidence r359

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b28 · lines 2676–2678 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0
> ````

### Evidence r360

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b29 · lines 2682–2684 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0
> ````

### Evidence r361

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b30 · lines 2688–2690 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0
> ````

### Evidence r362

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b31 · lines 2694–2696 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.2
> ````

### Evidence r363

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b32 · lines 2700–2702 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.2
> ````

### Evidence r364

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b33 · lines 2706–2708 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.2
> ````

### Evidence r365

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b34 · lines 2712–2714 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.2
> ````

### Evidence r366

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b35 · lines 2718–2720 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.4
> ````

### Evidence r367

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b36 · lines 2724–2726 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.4
> ````

### Evidence r368

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b37 · lines 2730–2732 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.4
> ````

### Evidence r369

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b38 · lines 2736–2738 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.4
> ````

### Evidence r370

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b39 · lines 2742–2744 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.6
> ````

### Evidence r371

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b40 · lines 2748–2750 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.6
> ````

### Evidence r372

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b41 · lines 2754–2756 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.6
> ````

### Evidence r373

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b42 · lines 2760–2762 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.6
> ````

### Evidence r374

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b43 · lines 2766–2768 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.8
> ````

### Evidence r375

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b44 · lines 2772–2774 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.8
> ````

### Evidence r376

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b45 · lines 2778–2780 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.8
> ````

### Evidence r377

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b46 · lines 2784–2786 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> −0.8
> ````

### Evidence r378

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b47 · lines 2790–2803 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 0
> 0.1
> 0.2
> 0.3
> 0.4
> 0.5
> 0.6
> 0.7
> 0.8
> 0.9
> 1
> −1
> ````

### Evidence r379

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b48 · lines 2807–2811 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> -1
> 1
> 0
> ````

### Evidence r380

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b49 · lines 2815–2831 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> -1
> 1
> 0
> 0
> 0.1
> 0.2
> 0.3
> 0.4
> 0.5
> 0.6
> 0.7
> 0.8
> 0.9
> 1
> −1
> ````

### Evidence r381

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b50 · lines 2835–2851 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> -1
> 1
> 0
> 0
> 0.1
> 0.2
> 0.3
> 0.4
> 0.5
> 0.6
> 0.7
> 0.8
> 0.9
> 1
> −1
> ````

### Evidence r382

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b51 · lines 2855–2871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> -1
> 1
> 0
> 0
> 0.1
> 0.2
> 0.3
> 0.4
> 0.5
> 0.6
> 0.7
> 0.8
> 0.9
> 1
> −1
> ````

### Evidence r383

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b52 · lines 2875–2878 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> Figure 9.3: One-dimensional Fourier cosine-basis features xi, i = 1, 2, 3, 4, for approximating
> functions over the interval [0, 1]. After Konidaris et al. (2011).
> ````

### Evidence r384

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b53 · lines 2882–2885 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> This same reasoning applies to the Fourier cosine series approximation in the multi-
> dimensional case as described in the box below.
> ````

### Evidence r385

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b54 · lines 2889–2893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> Suppose each state s corresponds to a vector of k numbers, s = (s1, s2, ..., sk)>,
> with each si 2 [0, 1]. The ith feature in the order-n Fourier cosine basis can then
> be written
> ````

### Evidence r386

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b55 · lines 2897–2900 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> ,
> (9.18)
> ````

### Evidence r387

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b56 · lines 2904–2906 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> xi(s) = cos
> ````

### Evidence r388

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b57 · lines 2910–2912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> where ci = (ci
> ````

### Evidence r389

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b58 · lines 2916–2918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> #
> ````

### Evidence r390

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b59 · lines 2922–2924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> ⇡s>ci$
> ````

### Evidence r391

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b60 · lines 2928–2931 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> 1, . . . , ci
> k)>, with ci
> ````

### Evidence r392

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · b61 · lines 2935–2938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> ````text
> j 2 {0, . . . , n} for j = 1, . . . , k and i = 1, . . . , (n+1)k.
> This deﬁnes a feature for each of the (n + 1)k possible integer vectors ci. The inner
> ````

### Evidence r393

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 234 · book page 212 · visual evidence · lines 2942–2942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=234|PDF page 234]]

> Page inventory records 0 embedded image placements and 283 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=234|View original page]]

### Evidence r395

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b02 · lines 2953–2958 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> product s>ci has the e↵ect of assigning an integer in {0, . . . , n} to each dimension
> of s. As in the one-dimensional case, this integer determines the feature’s frequency
> along that dimension. The features can of course be shifted and scaled to suit the
> bounded state space of a particular application.
> ````

### Evidence r396

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b03 · lines 2962–2964 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> As an example, consider the k = 2 case in which s = (s1, s2)>, where each ci = (ci
> ````

### Evidence r397

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b04 · lines 2968–2972 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1, ci
> 2)>.
> Figure 9.4 shows a selection of six Fourier cosine features, each labeled by the vector ci
> ````

### Evidence r398

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b05 · lines 2976–2985 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> that deﬁnes it (s1 is the horizontal axis and ci is shown as a row vector with the index i
> omitted). Any zero in c means the feature is constant along that state dimension. So if
> c = (0, 0)>, the feature is constant over both dimensions; if c = (c1, 0)> the feature is
> constant over the second dimension and varies over the ﬁrst with frequency depending
> on c1; and similarly, for c = (0, c2)>. When c = (c1, c2)> with neither cj = 0, the
> feature varies along both dimensions and represents an interaction between the two state
> variables. The values of c1 and c2 determine the frequency along each dimension, and
> their ratio gives the direction of the interaction.
> ````

### Evidence r399

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b06 · lines 2989–2991 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (0, 1)
> ````

### Evidence r400

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b07 · lines 2995–2998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (0, 1)>
> c = (1, 0)
> ````

### Evidence r401

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b08 · lines 3002–3005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (1, 0)>
> c = (1, 1)
> ````

### Evidence r402

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b09 · lines 3009–3011 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (1, 1)>
> ````

### Evidence r403

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b10 · lines 3015–3017 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r404

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b11 · lines 3021–3023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r405

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b12 · lines 3027–3029 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r406

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b13 · lines 3033–3035 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r407

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b14 · lines 3039–3041 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r408

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b15 · lines 3045–3047 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r409

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b16 · lines 3051–3054 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> ````

### Evidence r410

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b17 · lines 3058–3061 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> ````

### Evidence r411

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b18 · lines 3065–3068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> ````

### Evidence r412

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b19 · lines 3072–3076 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> 1
> ````

### Evidence r413

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b20 · lines 3080–3082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r414

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b21 · lines 3086–3090 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> 1
> ````

### Evidence r415

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b22 · lines 3094–3096 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r416

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b23 · lines 3100–3104 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> 1
> ````

### Evidence r417

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b24 · lines 3108–3110 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r418

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b25 · lines 3114–3116 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (5, 2)>
> ````

### Evidence r419

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b26 · lines 3120–3122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (2, 5)>
> ````

### Evidence r420

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b27 · lines 3126–3128 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (1, 5)
> ````

### Evidence r421

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b28 · lines 3132–3135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> c = (0, 5)>
> c = (2, 5)
> ````

### Evidence r422

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b29 · lines 3139–3141 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r423

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b30 · lines 3145–3147 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r424

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b31 · lines 3151–3153 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r425

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b32 · lines 3157–3159 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r426

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b33 · lines 3163–3165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r427

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b34 · lines 3169–3172 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> ````

### Evidence r428

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b35 · lines 3176–3179 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> ````

### Evidence r429

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b36 · lines 3183–3186 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> ````

### Evidence r430

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b37 · lines 3190–3192 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r431

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b38 · lines 3196–3200 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> 1
> ````

### Evidence r432

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b39 · lines 3204–3206 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r433

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b40 · lines 3210–3214 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 0
> 0
> 1
> ````

### Evidence r434

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b41 · lines 3218–3220 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1
> ````

### Evidence r435

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b42 · lines 3224–3228 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> Figure 9.4: A selection of six two-dimensional Fourier cosine features, each labeled by the
> vector ci that deﬁnes it (s1 is the horizontal axis, and ci is shown with the index i omitted).
> After Konidaris et al. (2011).
> ````

### Evidence r436

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b43 · lines 3232–3238 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> When using Fourier cosine features with a learning algorithm such as (9.7), semi-
> gradient TD(0), or semi-gradient Sarsa, it may be helpful to use a di↵erent step-size
> parameter for each feature. If ↵is the basic step-size parameter, then Konidaris, Osentoski,
> and Thomas (2011) suggest setting the step-size parameter for feature xi to ↵i =
> ↵/
> ````

### Evidence r437

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b44 · lines 3242–3244 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> (ci
> ````

### Evidence r438

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b45 · lines 3248–3250 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> j = 0, in which case ↵i = ↵).
> ````

### Evidence r439

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b46 · lines 3254–3257 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> 1)2 + · · · + (ci
> k)2 (except when each ci
> ````

### Evidence r440

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · b47 · lines 3261–3263 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> ````text
> p
> ````

### Evidence r441

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 235 · book page 213 · visual evidence · lines 3267–3267 · [[AI Engineer - Attachments/RLbook2020.pdf#page=235|PDF page 235]]

> Page inventory records 12 embedded image placements and 43 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=235|View original page]]

### Evidence r443

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b02 · lines 3278–3284 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> Fourier cosine features with Sarsa can produce good performance compared to several
> other collections of basis functions, including polynomial and radial basis functions. Not
> surprisingly, however, Fourier features have trouble with discontinuities because it is
> diﬃcult to avoid “ringing” around points of discontinuity unless very high frequency basis
> functions are included.
> ````

### Evidence r444

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b03 · lines 3288–3303 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> The number of features in the order-n Fourier basis grows exponentially with the
> dimension of the state space, but if that dimension is small enough (e.g., k 5), then
> one can select n so that all of the order-n Fourier features can be used. This makes the
> selection of features more-or-less automatic. For high dimension state spaces, however, it
> is necessary to select a subset of these features. This can be done using prior beliefs about
> the nature of the function to be approximated, and some automated selection methods
> can be adapted to deal with the incremental and nonstationary nature of reinforcement
> learning. An advantage of Fourier basis features in this regard is that it is easy to select
> features by setting the ci vectors to account for suspected interactions among the state
> variables and by limiting the values in the cj vectors so that the approximation can
> ﬁlter out high frequency components considered to be noise. On the other hand, because
> Fourier features are non-zero over the entire state space (with the few zeros excepted),
> they represent global properties of states, which can make it diﬃcult to ﬁnd good ways
> to represent local properties.
> ````

### Evidence r445

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b04 · lines 3307–3311 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> Figure 9.5 shows learning curves comparing the Fourier and polynomial bases on the
> 1000-state random walk example. In general, we do not recommend using polynomials
> for online learning.2
> ````

### Evidence r446

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b05 · lines 3315–3317 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> .4
> ````

### Evidence r447

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b06 · lines 3321–3323 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> .3
> ````

### Evidence r448

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b07 · lines 3327–3329 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> .2
> ````

### Evidence r449

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b08 · lines 3333–3335 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> Polynomial basis
> ````

### Evidence r450

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b09 · lines 3339–3344 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> VE
>  
> averaged
> over 30 runs
> ````

### Evidence r451

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b10 · lines 3348–3350 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> p
> ````

### Evidence r452

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b11 · lines 3354–3356 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> .1
> ````

### Evidence r453

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b12 · lines 3360–3362 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> Fourier basis
> ````

### Evidence r454

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b13 · lines 3366–3371 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> 0
> 0
> 5000
> Episodes
> ````

### Evidence r455

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b14 · lines 3375–3381 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> Figure 9.5: Fourier basis vs polynomials on the 1000-state random walk. Shown are learning
> curves for the gradient Monte Carlo method with Fourier and polynomial bases of order 5, 10,
> and 20. The step-size parameters were roughly optimized for each case: ↵= 0.0001 for the
> polynomial basis and ↵= 0.00005 for the Fourier basis. The performance measure (y-axis) is
> the root mean square value error (9.1).
> ````

### Evidence r456

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · b15 · lines 3385–3389 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> ````text
> 2There are families of polynomials more complicated than those we have discussed, for example,
> di↵erent families of orthogonal polynomials, and these might work better, but at present there is little
> experience with them in reinforcement learning.
> ````

### Evidence r457

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 236 · book page 214 · visual evidence · lines 3393–3393 · [[AI Engineer - Attachments/RLbook2020.pdf#page=236|PDF page 236]]

> Page inventory records 1 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=236|View original page]]

### Evidence r460

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b03 · lines 3411–3413 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> s0
> ````

### Evidence r461

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b04 · lines 3417–3423 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> Consider a task in which the natural repre-
> sentation of the state set is a continuous two-
> dimensional space. One kind of representation for
> this case is made up of features corresponding to
> circles in state space, as shown to the right. If
> ````

### Evidence r462

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b05 · lines 3427–3429 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> s
> ````

### Evidence r463

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b06 · lines 3433–3443 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> the state is inside a circle, then the corresponding
> feature has the value 1 and is said to be present;
> otherwise the feature is 0 and is said to be absent.
> This kind of 1–0-valued feature is called a binary
> feature. Given a state, which binary features are
> present indicate within which circles the state lies,
> and thus coarsely code for its location. Represent-
> ing a state with features that overlap in this way
> (although they need not be circles or binary) is
> ````

### Evidence r464

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b07 · lines 3447–3449 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> known as coarse coding.
> ````

### Evidence r465

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b08 · lines 3453–3461 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> Figure 9.6: Coarse coding. Generaliza-
> tion from state s to state s0 depends on
> the number of their features whose recep-
> tive ﬁelds (in this case, circles) overlap.
> These states have one feature in common,
> so there will be slight generalization be-
> tween them.
> ````

### Evidence r466

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b09 · lines 3465–3477 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> Assuming linear gradient-descent function ap-
> proximation, consider the e↵ect of the size and
> density of the circles. Corresponding to each cir-
> cle is a single weight (a component of w) that is
> a↵ected by learning. If we train at one state, a
> point in the space, then the weights of all circles
> intersecting that state will be a↵ected. Thus, by (9.8), the approximate value function
> will be a↵ected at all states within the union of the circles, with a greater e↵ect the more
> circles a point has “in common” with the state, as shown in Figure 9.6. If the circles are
> small, then the generalization will be over a short distance, as in Figure 9.7 (left), whereas
> if they are large, it will be over a large distance, as in Figure 9.7 (middle). Moreover,
> ````

### Evidence r467

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b10 · lines 3481–3485 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> a) Narrow generalization
> b) Broad generalization
> c) Asymmetric generalization
> ````

### Evidence r468

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · b11 · lines 3489–3493 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> ````text
> Figure 9.7: Generalization in linear function approximation methods is determined by the
> sizes and shapes of the features’ receptive ﬁelds. All three of these cases have roughly the same
> number and density of features.
> ````

### Evidence r469

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 237 · book page 215 · visual evidence · lines 3497–3497 · [[AI Engineer - Attachments/RLbook2020.pdf#page=237|PDF page 237]]

> Page inventory records 0 embedded image placements and 81 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=237|View original page]]

### Evidence r471

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b02 · lines 3508–3512 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> the shape of the features will determine the nature of the generalization. For example, if
> they are not strictly circular, but are elongated in one direction, then generalization will
> be similarly a↵ected, as in Figure 9.7 (right).
> ````

### Evidence r472

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b03 · lines 3516–3523 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> Features with large receptive ﬁelds give broad generalization, but might also seem to
> limit the learned function to a coarse approximation, unable to make discriminations
> much ﬁner than the width of the receptive ﬁelds. Happily, this is not the case. Initial
> generalization from one point to another is indeed controlled by the size and shape of
> the receptive ﬁelds, but acuity, the ﬁnest discrimination ultimately possible, is controlled
> more by the total number of features.
> ````

### Evidence r473

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b04 · lines 3527–3533 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> Example 9.3: Coarseness of Coarse Coding
> This example illustrates the e↵ect on
> learning of the size of the receptive ﬁelds in coarse coding. Linear function approximation
> based on coarse coding and (9.7) was used to learn a one-dimensional square-wave function
> (shown at the top of Figure 9.8). The values of this function were used as the targets, Ut.
> ````

### Evidence r474

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b05 · lines 3537–3543 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> With just one dimension, the receptive ﬁelds were intervals rather than circles. Learning
> was repeated with three di↵erent sizes of the intervals: narrow, medium, and broad, as
> shown at the bottom of the ﬁgure. All three cases had the same density of features,
> about 50 over the extent of the function being learned. Training examples were generated
> uniformly at random over this extent. The step-size parameter was ↵= 0.2
> ````

### Evidence r475

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b06 · lines 3547–3556 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> n , where n is
> the number of features that were present at one time. Figure 9.8 shows the functions
> learned in all three cases over the course of learning. Note that the width of the features
> had a strong e↵ect early in learning. With broad features, the generalization tended to be
> broad; with narrow features, only the close neighbors of each trained point were changed,
> causing the function learned to be more bumpy. However, the ﬁnal function learned was
> a↵ected only slightly by the width of the features. Receptive ﬁeld shape tends to have a
> strong e↵ect on generalization but little e↵ect on asymptotic solution quality.
> ````

### Evidence r476

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b07 · lines 3560–3563 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> #Examples
> approx-
> ````

### Evidence r477

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b08 · lines 3567–3570 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> desired
> function
> ````

### Evidence r478

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b09 · lines 3574–3576 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> imation
> ````

### Evidence r479

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b10 · lines 3580–3582 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> 10
> ````

### Evidence r480

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b11 · lines 3586–3588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> 40
> ````

### Evidence r481

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b12 · lines 3592–3594 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> 160
> ````

### Evidence r482

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b13 · lines 3598–3600 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> 640
> ````

### Evidence r483

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b14 · lines 3604–3606 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> 2560
> ````

### Evidence r484

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b15 · lines 3610–3612 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> 10240
> ````

### Evidence r485

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b16 · lines 3616–3618 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> feature
> ````

### Evidence r486

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b17 · lines 3622–3624 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> width
> ````

### Evidence r487

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b18 · lines 3628–3631 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> Narrow
> features
> ````

### Evidence r488

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b19 · lines 3635–3638 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> Medium
> features
> ````

### Evidence r489

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b20 · lines 3642–3645 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> Broad
> features
> ````

### Evidence r490

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · b21 · lines 3649–3652 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> ````text
> Figure 9.8: Example of feature width’s strong e↵ect on initial generalization (ﬁrst row) and
> weak e↵ect on asymptotic accuracy (last row).
> ````

### Evidence r491

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 238 · book page 216 · visual evidence · lines 3656–3656 · [[AI Engineer - Attachments/RLbook2020.pdf#page=238|PDF page 238]]

> Page inventory records 0 embedded image placements and 28 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=238|View original page]]

### Evidence r494

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b03 · lines 3674–3678 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> Tile coding is a form of coarse coding for multi-dimensional continuous spaces that is
> ﬂexible and computationally eﬃcient. It may be the most practical feature representation
> for modern sequential digital computers.
> ````

### Evidence r495

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b04 · lines 3682–3686 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> In tile coding the receptive ﬁelds of the features are grouped into partitions of the state
> space. Each such partition is called a tiling, and each element of the partition is called a
> tile. For example, the simplest tiling of a two-dimensional state space is a uniform grid
> ````

### Evidence r496

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b05 · lines 3690–3697 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> such as that shown on the left side of Figure 9.9. The tiles or receptive ﬁeld here are
> squares rather than the circles in Figure 9.6. If just this single tiling were used, then the
> state indicated by the white spot would be represented by the single feature whose tile
> it falls within; generalization would be complete to all states within the same tile and
> nonexistent to states outside it. With just one tiling, we would not have coarse coding
> but just a case of state aggregation.
> ````

### Evidence r497

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b06 · lines 3701–3703 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> Tiling 1
> ````

### Evidence r498

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b07 · lines 3707–3712 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> Tiling 2
> Tiling 3
> Tiling 4
> Continuous 
> ````

### Evidence r499

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b08 · lines 3716–3720 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> Four active
> tiles/features 
> overlap the point
> ````

### Evidence r500

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b09 · lines 3724–3726 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> and are used to 
> ````

### Evidence r501

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b10 · lines 3730–3733 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> 2D state 
> space
> ````

### Evidence r502

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b11 · lines 3737–3739 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> represent it
> ````

### Evidence r503

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b12 · lines 3743–3746 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> Point in 
> state space
> ````

### Evidence r504

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b13 · lines 3750–3753 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> to be
> represented
> ````

### Evidence r505

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b14 · lines 3757–3760 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> Figure 9.9: Multiple, overlapping grid-tilings on a limited two-dimensional space. These tilings
> are o↵set from one another by a uniform amount in each dimension.
> ````

### Evidence r506

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b15 · lines 3764–3775 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> To get the strengths of coarse coding requires overlapping receptive ﬁelds, and by
> deﬁnition the tiles of a partition do not overlap. To get true coarse coding with tile coding,
> multiple tilings are used, each o↵set by a fraction of a tile width. A simple case with
> four tilings is shown on the right side of Figure 9.9. Every state, such as that indicated
> by the white spot, falls in exactly one tile in each of the four tilings. These four tiles
> correspond to four features that become active when the state occurs. Speciﬁcally, the
> feature vector x(s) has one component for each tile in each tiling. In this example there
> are 4 ⇥4 ⇥4 = 64 components, all of which will be 0 except for the four corresponding to
> the tiles that s falls within. Figure 9.10 shows the advantage of multiple o↵set tilings
> (coarse coding) over a single tiling on the 1000-state random walk example.
> ````

### Evidence r507

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · b16 · lines 3779–3784 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> ````text
> An immediate practical advantage of tile coding is that, because it works with partitions,
> the overall number of features that are active at one time is the same for any state.
> Exactly one feature is present in each tiling, so the total number of features present is
> always the same as the number of tilings. This allows the step-size parameter, ↵, to
> ````

### Evidence r508

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 239 · book page 217 · visual evidence · lines 3788–3788 · [[AI Engineer - Attachments/RLbook2020.pdf#page=239|PDF page 239]]

> Page inventory records 0 embedded image placements and 114 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=239|View original page]]

### Evidence r510

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b02 · lines 3799–3801 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> .4
> ````

### Evidence r511

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b03 · lines 3805–3807 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> .3
> ````

### Evidence r512

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b04 · lines 3811–3813 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> VE
> ````

### Evidence r513

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b05 · lines 3817–3819 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> .2
> ````

### Evidence r514

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b06 · lines 3823–3825 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> State aggregation
> ````

### Evidence r515

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b07 · lines 3829–3833 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
>  
> averaged
> over 30 runs
> ````

### Evidence r516

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b08 · lines 3837–3839 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> p
> ````

### Evidence r517

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b09 · lines 3843–3845 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> (one tiling)
> ````

### Evidence r518

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b10 · lines 3849–3851 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> .1
> ````

### Evidence r519

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b11 · lines 3855–3857 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> Tile coding (50 tilings)
> ````

### Evidence r520

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b12 · lines 3861–3863 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> 0
> ````

### Evidence r521

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b13 · lines 3867–3871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> 0
> 5000
> Episodes
> ````

### Evidence r522

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b14 · lines 3875–3882 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> Figure 9.10: Why we use coarse coding. Shown are learning curves on the 1000-state random
> walk example for the gradient Monte Carlo algorithm with a single tiling and with multiple
> tilings. The space of 1000 states was treated as a single continuous dimension, covered with tiles
> each 200 states wide. The multiple tilings were o↵set from each other by 4 states. The step-size
> parameter was set so that the initial learning rate in the two cases was the same, ↵= 0.0001 for
> the single tiling and ↵= 0.0001/50 for the 50 tilings.
> ````

### Evidence r523

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b15 · lines 3886–3888 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> be set in an easy, intuitive way. For example, choosing ↵= 1
> ````

### Evidence r524

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b16 · lines 3892–3903 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> n, where n is the number
> of tilings, results in exact one-trial learning. If the example s 7! v is trained on, then
> whatever the prior estimate, ˆv(s,wt), the new estimate will be ˆv(s,wt+1) = v. Usually
> one wishes to change more slowly than this, to allow for generalization and stochastic
> variation in target outputs. For example, one might choose ↵=
> 1
> 10n, in which case the
> estimate for the trained state would move one-tenth of the way to the target in one
> update, and neighboring states will be moved less, proportional to the number of tiles
> they have in common.
> ````

### Evidence r525

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b17 · lines 3907–3913 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> Tile coding also gains computational advantages from its use of binary feature vectors.
> Because each component is either 0 or 1, the weighted sum making up the approximate
> value function (9.8) is almost trivial to compute. Rather than performing d multiplications
> and additions, one simply computes the indices of the n ⌧d active features and then
> adds up the n corresponding components of the weight vector.
> ````

### Evidence r526

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · b18 · lines 3917–3930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> ````text
> Generalization occurs to states other than the one trained if those states fall within
> any of the same tiles, proportional to the number of tiles in common. Even the choice of
> how to o↵set the tilings from each other a↵ects generalization. If they are o↵set uniformly
> in each dimension, as they were in Figure 9.9, then di↵erent states can generalize in
> qualitatively di↵erent ways, as shown in the upper half of Figure 9.11. Each of the eight
> subﬁgures show the pattern of generalization from a trained state to nearby points. In this
> example there are eight tilings, thus 64 subregions within a tile that generalize distinctly,
> but all according to one of these eight patterns. Note how uniform o↵sets result in a
> strong e↵ect along the diagonal in many patterns. These artifacts can be avoided if the
> tilings are o↵set asymmetrically, as shown in the lower half of the ﬁgure. These lower
> generalization patterns are better because they are all well centered on the trained state
> with no obvious asymmetries.
> ````

### Evidence r527

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 240 · book page 218 · visual evidence · lines 3934–3934 · [[AI Engineer - Attachments/RLbook2020.pdf#page=240|PDF page 240]]

> Page inventory records 1 embedded image placements and 5 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=240|View original page]]

### Evidence r529

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b02 · lines 3945–3948 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> Possible 
> generalizations 
> ````

### Evidence r530

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b03 · lines 3952–3954 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> for uniformly 
> ````

### Evidence r531

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b04 · lines 3958–3960 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> oﬀset tilings
> ````

### Evidence r532

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b05 · lines 3964–3968 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> Possible 
> generalizations
> for asymmetrically 
> ````

### Evidence r533

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b06 · lines 3972–3974 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> oﬀset tilings
> ````

### Evidence r534

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b07 · lines 3978–3984 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> Figure 9.11: Why tile asymmetrical o↵sets are preferred in tile coding. Shown is the strength
> of generalization from a trained state, indicated by the small black plus, to nearby states, for the
> case of eight tilings. If the tilings are uniformly o↵set (above), then there are diagonal artifacts
> and substantial variations in the generalization, whereas with asymmetrically o↵set tilings the
> generalization is more spherical and homogeneous.
> ````

### Evidence r535

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b08 · lines 3988–3991 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> Tilings in all cases are o↵set from each other by a fraction of a tile width in each
> dimension. If w denotes the tile width and n the number of tilings, then w
> ````

### Evidence r536

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b09 · lines 3995–3998 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> n is a fundamental
> unit. Within small squares w
> ````

### Evidence r537

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b10 · lines 4002–4005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> n on a side, all states activate the same tiles, have the same
> feature representation, and the same approximated value. If a state is moved by w
> ````

### Evidence r538

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b11 · lines 4009–4015 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> n
> in any cartesian direction, the feature representation changes by one component/tile.
> Uniformly o↵set tilings are o↵set from each other by exactly this unit distance. For a
> two-dimensional space, we say that each tiling is o↵set by the displacement vector (1, 1),
> meaning that it is o↵set from the previous tiling by w
> ````

### Evidence r539

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b12 · lines 4019–4023 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> n times this vector. In these terms,
> the asymmetrically o↵set tilings shown in the lower part of Figure 9.11 are o↵set by a
> displacement vector of (1, 3).
> ````

### Evidence r540

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · b13 · lines 4027–4030 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> ````text
> Extensive studies have been made of the e↵ect of di↵erent displacement vectors on the
> generalization of tile coding (Parks and Militzer, 1991; An, 1991; An, Miller and Parks,
> ````

### Evidence r541

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 241 · book page 219 · visual evidence · lines 4034–4034 · [[AI Engineer - Attachments/RLbook2020.pdf#page=241|PDF page 241]]

> Page inventory records 0 embedded image placements and 191 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=241|View original page]]

### Evidence r543

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 242 · book page 220 · b02 · lines 4045–4056 · [[AI Engineer - Attachments/RLbook2020.pdf#page=242|PDF page 242]]

> ````text
> 1991; Miller, An, Glanz and Carter, 1990), assessing their homegeneity and tendency
> toward diagonal artifacts like those seen for the (1, 1) displacement vectors. Based on this
> work, Miller and Glanz (1996) recommend using displacement vectors consisting of the
> ﬁrst odd integers. In particular, for a continuous space of dimension k, a good choice is
> to use the ﬁrst odd integers (1, 3, 5, 7, . . . , 2k −1), with n (the number of tilings) set to an
> integer power of 2 greater than or equal to 4k. This is what we have done to produce the
> tilings in the lower half of Figure 9.11, in which k = 2, n = 23 ≥4k, and the displacement
> vector is (1, 3). In a three-dimensional case, the ﬁrst four tilings would be o↵set in total
> from a base position by (0, 0, 0), (1, 3, 5), (2, 6, 10), and (3, 9, 15). Open-source software
> that can eﬃciently make tilings like this for any k is readily available.
> ````

### Evidence r544

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 242 · book page 220 · b03 · lines 4060–4074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=242|PDF page 242]]

> ````text
> In choosing a tiling strategy, one has to pick the number of the tilings and the shape of
> the tiles. The number of tilings, along with the size of the tiles, determines the resolution
> or ﬁneness of the asymptotic approximation, as in general coarse coding and illustrated
> in Figure 9.8. The shape of the tiles will determine the nature of generalization as in
> Figure 9.7. Square tiles will generalize roughly equally in each dimension as indicated in
> Figure 9.11 (lower). Tiles that are elongated along one dimension, such as the stripe tilings
> in Figure 9.12 (middle), will promote generalization along that dimension. The tilings in
> Figure 9.12 (middle) are also denser and thinner on the left, promoting discrimination
> along the horizontal dimension at lower values along that dimension. The diagonal stripe
> tiling in Figure 9.12 (right) will promote generalization along one diagonal. In higher
> dimensions, axis-aligned stripes correspond to ignoring some of the dimensions in some
> of the tilings, that is, to hyperplanar slices. Irregular tilings such as shown in Figure 9.12
> (left) are also possible, though rare in practice and beyond the standard software.
> ````

### Evidence r545

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 242 · book page 220 · b04 · lines 4078–4082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=242|PDF page 242]]

> ````text
> a) Irregular
> b) Log stripes
> c) Diagonal stripes
> ````

### Evidence r546

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 242 · book page 220 · b05 · lines 4086–4089 · [[AI Engineer - Attachments/RLbook2020.pdf#page=242|PDF page 242]]

> ````text
> Figure 9.12: Tilings need not be grids. They can be arbitrarily shaped and non-uniform, while
> still in many cases being computationally eﬃcient to compute.
> ````

### Evidence r547

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 242 · book page 220 · b06 · lines 4093–4103 · [[AI Engineer - Attachments/RLbook2020.pdf#page=242|PDF page 242]]

> ````text
> In practice, it is often desirable to use di↵erent shaped tiles in di↵erent tilings. For
> example, one might use some vertical stripe tilings and some horizontal stripe tilings.
> This would encourage generalization along either dimension. However, with stripe tilings
> alone it is not possible to learn that a particular conjunction of horizontal and vertical
> coordinates has a distinctive value (whatever is learned for it will bleed into states with the
> same horizontal and vertical coordinates). For this one needs the conjunctive rectangular
> tiles such as originally shown in Figure 9.9. With multiple tilings—some horizontal, some
> vertical, and some conjunctive—one can get everything: a preference for generalizing
> along each dimension, yet the ability to learn speciﬁc values for conjunctions (see Sutton,
> ````

### Evidence r548

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 242 · book page 220 · visual evidence · lines 4107–4107 · [[AI Engineer - Attachments/RLbook2020.pdf#page=242|PDF page 242]]

> Page inventory records 0 embedded image placements and 8 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=242|View original page]]

### Evidence r550

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b02 · lines 4118–4122 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> 1996 for examples). The choice of tilings determines generalization, and until this choice
> can be e↵ectively automated, it is important that tile coding enables the choice to be
> made ﬂexibly and in a way that makes sense to people.
> ````

### Evidence r551

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b03 · lines 4126–4130 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> Another useful trick for reducing memory requirements is hashing—a consistent pseudo-
> random collapsing of a large tiling into a much smaller set of tiles. Hashing produces
> tiles consisting of noncontiguous, disjoint regions randomly spread throughout the state
> ````

### Evidence r552

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b04 · lines 4134–4137 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> one
> tile
> ````

### Evidence r553

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b05 · lines 4141–4152 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> space, but that still form an exhaustive partition. For example,
> one tile might consist of the four subtiles shown to the right.
> Through hashing, memory requirements are often reduced by
> large factors with little loss of performance. This is possible
> because high resolution is needed in only a small fraction of the
> state space. Hashing frees us from the curse of dimensionality
> in the sense that memory requirements need not be exponential
> in the number of dimensions, but need merely match the real
> demands of the task. Open-source implementations of tile coding
> commonly include eﬃcient hashing.
> ````

### Evidence r554

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b06 · lines 4156–4158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> Exercise 9.4 Suppose we believe that one of two state dimensions is more likely to have
> ````

### Evidence r555

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b07 · lines 4162–4167 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> an e↵ect on the value function than is the other, that generalization should be primarily
> across this dimension rather than along it. What kind of tilings could be used to take
> advantage of this prior knowledge?
> ⇤
> ````

### Evidence r557

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b09 · lines 4178–4185 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> Radial basis functions (RBFs) are the natural generalization of coarse coding to continuous-
> valued features. Rather than each feature being either 0 or 1, it can be anything in the
> interval [0, 1], reﬂecting various degrees to which the feature is present. A typical RBF
> feature, xi, has a Gaussian (bell-shaped) response xi(s) dependent only on the distance
> between the state, s, and the feature’s prototypical or center state, ci, and relative to the
> feature’s width, σi:
> ````

### Evidence r558

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b10 · lines 4189–4191 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> .
> ````

### Evidence r559

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b11 · lines 4195–4197 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> xi(s) .= exp
> ````

### Evidence r560

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b12 · lines 4201–4203 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> −||s −ci||2
> ````

### Evidence r561

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b13 · lines 4207–4210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> 2σ2
> i
> ````

### Evidence r562

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b14 · lines 4214–4216 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> ✓
> ````

### Evidence r563

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b15 · lines 4220–4222 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> ◆
> ````

### Evidence r564

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b16 · lines 4226–4230 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> The norm or distance metric of course can be chosen in whatever way seems most
> appropriate to the states and task at hand. The ﬁgure below shows a one-dimensional
> example with a Euclidean distance metric.
> ````

### Evidence r565

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b17 · lines 4234–4236 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> !i
> ````

### Evidence r566

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b18 · lines 4240–4243 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> ci+1
> ci-1
> ````

### Evidence r567

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b19 · lines 4247–4249 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> ci
> ````

### Evidence r568

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · b20 · lines 4253–4255 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> ````text
> Figure 9.13: One-dimensional radial basis functions.
> ````

### Evidence r569

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 243 · book page 221 · visual evidence · lines 4259–4259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=243|PDF page 243]]

> Page inventory records 0 embedded image placements and 25 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=243|View original page]]

### Evidence r571

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · b02 · lines 4270–4280 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> ````text
> The primary advantage of RBFs over binary features is that they produce approximate
> functions that vary smoothly and are di↵erentiable. Although this is appealing, in most
> cases it has no practical signiﬁcance. Nevertheless, extensive studies have been made of
> graded response functions such as RBFs in the context of tile coding (An, 1991; Miller et
> al., 1991; An et al., 1991; Lane, Handelman and Gelfand, 1992). All of these methods
> require substantial additional computational complexity (over tile coding) and often
> reduce performance when there are more than two state dimensions. In high dimensions
> the edges of tiles are much more important, and it has proven diﬃcult to obtain well
> controlled graded tile activations near the edges.
> ````

### Evidence r572

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · b03 · lines 4284–4292 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> ````text
> An RBF network is a linear function approximator using RBFs for its features. Learning
> is deﬁned by equations (9.7) and (9.8), exactly as in other linear function approximators.
> In addition, some learning methods for RBF networks change the centers and widths of
> the features as well, bringing them into the realm of nonlinear function approximators.
> Nonlinear methods may be able to ﬁt target functions much more precisely. The downside
> to RBF networks, and to nonlinear RBF networks especially, is greater computational
> complexity and, often, more manual tuning before learning is robust and eﬃcient.
> ````

### Evidence r573

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · b04 · lines 4296–4299 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> ````text
> 9.6
> Selecting Step-Size Parameters Manually
> ````

### Evidence r574

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · b05 · lines 4303–4309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> ````text
> Most SGD methods require the designer to select an appropriate step-size parameter ↵.
> Ideally this selection would be automated, and in some cases it has been, but for most
> cases it is still common practice to set it manually. To do this, and to better understand
> the algorithms, it is useful to develop some intuitive sense of the role of the step-size
> parameter. Can we say in general how it should be set?
> ````

### Evidence r575

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · b06 · lines 4313–4325 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> ````text
> Theoretical considerations are unfortunately of little help. The theory of stochastic
> approximation gives us conditions (2.7) on a slowly decreasing step-size sequence that are
> suﬃcient to guarantee convergence, but these tend to result in learning that is too slow.
> The classical choice ↵t = 1/t, which produces sample averages in tabular MC methods, is
> not appropriate for TD methods, for nonstationary problems, or for any method using
> function approximation. For linear methods, there are recursive least-squares methods
> that set an optimal matrix step size, and these methods can be extended to temporal-
> di↵erence learning as in the LSTD method described in Section 9.8, but these require
> O(d2) step-size parameters, or d times more parameters than we are learning. For this
> reason we rule them out for use on large problems where function approximation is most
> needed.
> ````

### Evidence r576

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · b07 · lines 4329–4334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> ````text
> To get some intuitive feel for how to set the step-size parameter manually, it is best
> to go back momentarily to the tabular case. There we can understand that a step size
> of ↵= 1 will result in a complete elimination of the sample error after one target (see
> (2.4) with a step size of one). As discussed on page 201, we usually want to learn slower
> ````

### Evidence r577

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · b08 · lines 4338–4349 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> ````text
> than this. In the tabular case, a step size of ↵=
> 1
> 10 would take about 10 experiences to
> converge approximately to their mean target, and if we wanted to learn in 100 experiences
> we would use ↵=
> 1
> 100. In general, if ↵= 1
> ⌧, then the tabular estimate for a state will
> approach the mean of its targets, with the most recent targets having the greatest e↵ect,
> after about ⌧experiences with the state.
> ````

### Evidence r578

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 244 · book page 222 · visual evidence · lines 4353–4353 · [[AI Engineer - Attachments/RLbook2020.pdf#page=244|PDF page 244]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=244|View original page]]

### Evidence r580

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b02 · lines 4364–4371 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> With general function approximation there is not such a clear notion of number of
> experiences with a state, as each state may be similar to and dissimilar from all the others
> to various degrees. However, there is a similar rule that gives similar behavior in the case
> of linear function approximation. Suppose you wanted to learn in about ⌧experiences
> with substantially the same feature vector. A good rule of thumb for setting the step-size
> parameter of linear SGD methods is then
> ````

### Evidence r581

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b03 · lines 4375–4377 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> ↵.=
> ````

### Evidence r582

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b04 · lines 4381–4383 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> x>x
> ````

### Evidence r583

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b05 · lines 4387–4389 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> ⌧E
> ````

### Evidence r584

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b06 · lines 4393–4395 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> #
> ````

### Evidence r585

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b07 · lines 4399–4401 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> ⇥
> ````

### Evidence r586

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b08 · lines 4405–4408 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> ⇤$−1 ,
> (9.19)
> ````

### Evidence r587

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b09 · lines 4412–4416 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> where x is a random feature vector chosen from the same distribution as input vectors
> will be in the SGD. This method works best if the feature vectors do not vary greatly in
> length; ideally x>x is a constant.
> ````

### Evidence r588

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b10 · lines 4420–4422 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> Exercise 9.5 Suppose you are using tile coding to transform a seven-dimensional continuous
> ````

### Evidence r589

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b11 · lines 4426–4431 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> state space into binary feature vectors to estimate a state value function ˆv(s,w) ⇡v⇡(s).
> You believe that the dimensions do not interact strongly, so you decide to use eight tilings
> of each dimension separately (stripe tilings), for 7 ⇥8 = 56 tilings. In addition, in case
> there are some pairwise interactions between the dimensions, you also take all
> ````

### Evidence r590

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b12 · lines 4435–4437 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> #7
> ````

### Evidence r591

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b13 · lines 4441–4444 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> 2
> $
> ````

### Evidence r592

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b14 · lines 4448–4457 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> = 21
> pairs of dimensions and tile each pair conjunctively with rectangular tiles. You make
> two tilings for each pair of dimensions, making a grand total of 21 ⇥2 + 56 = 98 tilings.
> Given these feature vectors, you suspect that you still have to average out some noise,
> so you decide that you want learning to be gradual, taking about 10 presentations with
> the same feature vector before learning nears its asymptote. What step-size parameter ↵
> should you use? Why?
> ⇤
> ````

### Evidence r593

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b15 · lines 4461–4463 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> x>x
> ````

### Evidence r594

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b16 · lines 4467–4469 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> Exercise 9.6 If ⌧= 1 and x(St)>x(St) = E
> ````

### Evidence r595

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b17 · lines 4473–4476 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> , prove that (9.19) together with (9.7)
> and linear function approximation results in the error being reduced to zero in one update.
> ````

### Evidence r596

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b18 · lines 4480–4482 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> ⇥
> ````

### Evidence r597

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b19 · lines 4486–4488 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> ⇤
> ````

### Evidence r598

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b20 · lines 4492–4496 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> 9.7
> Nonlinear Function Approximation:
> Artiﬁcial Neural Networks
> ````

### Evidence r599

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b21 · lines 4500–4508 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> Artiﬁcial neural networks (ANNs) are widely used for nonlinear function approximation.
> An ANN is a network of interconnected units that have some of the properties of neurons,
> the main components of nervous systems. ANNs have a long history, with the latest
> advances in training deeply-layered ANNs (deep learning) being responsible for some
> of the most impressive abilities of machine learning systems, including reinforcement
> learning systems. In Chapter 16 we describe several impressive examples of reinforcement
> learning systems that use ANN function approximation.
> ````

### Evidence r600

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 245 · book page 223 · b22 · lines 4512–4520 · [[AI Engineer - Attachments/RLbook2020.pdf#page=245|PDF page 245]]

> ````text
> Figure 9.14 shows a generic feedforward ANN, meaning that there are no loops in the
> network, that is, there are no paths within the network by which a unit’s output can
> inﬂuence its input. The network in the ﬁgure has an output layer consisting of two output
> units, an input layer with four input units, and two “hidden layers”: layers that are neither
> input nor output layers. A real-valued weight is associated with each link. A weight
> roughly corresponds to the eﬃcacy of a synaptic connection in a real neural network (see
> Section 15.1). If an ANN has at least one loop in its connections, it is a recurrent rather
> ````

### Evidence r603

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 246 · book page 224 · b02 · lines 4535–4538 · [[AI Engineer - Attachments/RLbook2020.pdf#page=246|PDF page 246]]

> ````text
> Figure 9.14: A generic feedforward ANN with four input units, two output units, and two
> hidden layers.
> ````

### Evidence r604

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 246 · book page 224 · b03 · lines 4542–4545 · [[AI Engineer - Attachments/RLbook2020.pdf#page=246|PDF page 246]]

> ````text
> than a feedforward ANN. Although both feedforward and recurrent ANNs have been
> used in reinforcement learning, here we look only at the simpler feedforward case.
> ````

### Evidence r605

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 246 · book page 224 · b04 · lines 4549–4559 · [[AI Engineer - Attachments/RLbook2020.pdf#page=246|PDF page 246]]

> ````text
> The units (the circles in Figure 9.14) are typically semi-linear units, meaning that they
> compute a weighted sum of their input signals and then apply to the result a nonlinear
> function, called the activation function, to produce the unit’s output, or activation.
> Di↵erent activation functions are used, but they are typically S-shaped, or sigmoid,
> functions such as the logistic function f(x) = 1/(1 + e−x), though sometimes the rectiﬁer
> nonlinearity f(x) = max(0, x) is used. A step function like f(x) = 1 if x ≥✓, and 0
> otherwise, results in a binary unit with threshold ✓. The units in a network’s input layer
> are somewhat di↵erent in having their activations set to externally-supplied values that
> are the inputs to the function the network is approximating.
> ````

### Evidence r606

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 246 · book page 224 · b05 · lines 4563–4575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=246|PDF page 246]]

> ````text
> The activation of each output unit of a feedforward ANN is a nonlinear function of the
> activation patterns over the network’s input units. The functions are parameterized by
> the network’s connection weights. An ANN with no hidden layers can represent only a
> very small fraction of the possible input-output functions. However an ANN with a single
> hidden layer containing a large enough ﬁnite number of sigmoid units can approximate
> any continuous function on a compact region of the network’s input space to any degree
> of accuracy (Cybenko, 1989). This is also true for other nonlinear activation functions
> that satisfy mild conditions, but nonlinearity is essential: if all the units in a multi-layer
> feedforward ANN have linear activation functions, the entire network is equivalent to a
> network with no hidden layers (because linear functions of linear functions are themselves
> linear).
> ````

### Evidence r607

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 246 · book page 224 · b06 · lines 4579–4584 · [[AI Engineer - Attachments/RLbook2020.pdf#page=246|PDF page 246]]

> ````text
> Despite this “universal approximation” property of one-hidden-layer ANNs, both
> experience and theory show that approximating the complex functions needed for many
> artiﬁcial intelligence tasks is made easier—indeed may require—abstractions that are
> hierarchical compositions of many layers of lower-level abstractions, that is, abstractions
> ````

### Evidence r608

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 246 · book page 224 · visual evidence · lines 4588–4588 · [[AI Engineer - Attachments/RLbook2020.pdf#page=246|PDF page 246]]

> Page inventory records 0 embedded image placements and 169 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=246|View original page]]

### Evidence r610

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 247 · book page 225 · b02 · lines 4599–4605 · [[AI Engineer - Attachments/RLbook2020.pdf#page=247|PDF page 247]]

> ````text
> produced by deep architectures such as ANNs with many hidden layers. (See Bengio,
> 2009, for a thorough review.) The successive layers of a deep ANN compute increasingly
> abstract representations of the network’s “raw” input, with each unit providing a feature
> contributing to a hierarchical representation of the overall input-output function of the
> network.
> ````

### Evidence r611

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 247 · book page 225 · b03 · lines 4609–4626 · [[AI Engineer - Attachments/RLbook2020.pdf#page=247|PDF page 247]]

> ````text
> Training the hidden layers of an ANN is therefore a way to automatically create
> features appropriate for a given problem so that hierarchical representations can be
> produced without relying exclusively on hand-crafted features. This has been an enduring
> challenge for artiﬁcial intelligence and explains why learning algorithms for ANNs with
> hidden layers have received so much attention over the years. ANNs typically learn by a
> stochastic gradient method (Section 9.3). Each weight is adjusted in a direction aimed at
> improving the network’s overall performance as measured by an objective function to
> be either minimized or maximized. In the most common supervised learning case, the
> objective function is the expected error, or loss, over a set of labeled training examples. In
> reinforcement learning, ANNs can use TD errors to learn value functions, or they can aim
> to maximize expected reward as in a gradient bandit (Section 2.8) or a policy-gradient
> algorithm (Chapter 13). In all of these cases it is necessary to estimate how a change
> in each connection weight would inﬂuence the network’s overall performance, in other
> words, to estimate the partial derivative of an objective function with respect to each
> weight, given the current values of all the network’s weights. The gradient is the vector
> of these partial derivatives.
> ````

### Evidence r612

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 247 · book page 225 · b04 · lines 4630–4641 · [[AI Engineer - Attachments/RLbook2020.pdf#page=247|PDF page 247]]

> ````text
> The most successful way to do this for ANNs with hidden layers (provided the units
> have di↵erentiable activation functions) is the backpropagation algorithm, which consists
> of alternating forward and backward passes through the network. Each forward pass
> computes the activation of each unit given the current activations of the network’s input
> units. After each forward pass, a backward pass eﬃciently computes a partial derivative
> for each weight. (As in other stochastic gradient learning algorithms, the vector of these
> partial derivatives is an estimate of the true gradient.) In Section 15.10 we discuss
> methods for training ANNs with hidden layers that use reinforcement learning principles
> instead of backpropagation. These methods are less eﬃcient than the backpropagation
> algorithm, but they may be closer to how real neural networks learn.
> ````

### Evidence r613

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 247 · book page 225 · b05 · lines 4645–4659 · [[AI Engineer - Attachments/RLbook2020.pdf#page=247|PDF page 247]]

> ````text
> The backpropagation algorithm can produce good results for shallow networks having
> 1 or 2 hidden layers, but it may not work well for deeper ANNs. In fact, training a
> network with k + 1 hidden layers can actually result in poorer performance than training
> a network with k hidden layers, even though the deeper network can represent all the
> functions that the shallower network can (Bengio, 2009). Explaining results like these
> is not easy, but several factors are important. First, the large number of weights in
> a typical deep ANN makes it diﬃcult to avoid the problem of overﬁtting, that is, the
> problem of failing to generalize correctly to cases on which the network has not been
> trained. Second, backpropagation does not work well for deep ANNs because the partial
> derivatives computed by its backward passes either decay rapidly toward the input side
> of the network, making learning by deep layers extremely slow, or the partial derivatives
> grow rapidly toward the input side of the network, making learning unstable. Methods
> for dealing with these problems are largely responsible for many impressive recent results
> ````

### Evidence r616

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 248 · book page 226 · b02 · lines 4674–4676 · [[AI Engineer - Attachments/RLbook2020.pdf#page=248|PDF page 248]]

> ````text
> achieved by systems that use deep ANNs.
> ````

### Evidence r617

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 248 · book page 226 · b03 · lines 4680–4691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=248|PDF page 248]]

> ````text
> Overﬁtting is a problem for any function approximation method that adjusts functions
> with many degrees of freedom on the basis of limited training data. It is less of a
> problem for online reinforcement learning that does not rely on limited training sets, but
> generalizing e↵ectively is still an important issue. Overﬁtting is a problem for ANNs in
> general, but especially so for deep ANNs because they tend to have very large numbers
> of weights. Many methods have been developed for reducing overﬁtting. These include
> stopping training when performance begins to decrease on validation data di↵erent
> from the training data (cross validation), modifying the objective function to discourage
> complexity of the approximation (regularization), and introducing dependencies among
> the weights to reduce the number of degrees of freedom (e.g., weight sharing).
> ````

### Evidence r618

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 248 · book page 226 · b04 · lines 4695–4699 · [[AI Engineer - Attachments/RLbook2020.pdf#page=248|PDF page 248]]

> ````text
> A particularly e↵ective method for reducing overﬁtting by deep ANNs is the dropout
> method introduced by Srivastava, Hinton, Krizhevsky, Sutskever, and Salakhutdinov
> (2014). During training, units are randomly removed from the network (dropped out)
> ````

### Evidence r619

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 248 · book page 226 · b05 · lines 4703–4706 · [[AI Engineer - Attachments/RLbook2020.pdf#page=248|PDF page 248]]

> ````text
> along with their connections. This can be thought of as training a large number of
> “thinned” networks. Combining the results of these thinned networks at test time is a way
> ````

### Evidence r620

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 248 · book page 226 · b06 · lines 4710–4718 · [[AI Engineer - Attachments/RLbook2020.pdf#page=248|PDF page 248]]

> ````text
> to improve generalization performance. The dropout method eﬃciently approximates this
> combination by multiplying each outgoing weight of a unit by the probability that that
> unit was retained during training. Srivastava et al. found that this method signiﬁcantly
> improves generalization performance. It encourages individual hidden units to learn
> features that work well with random collections of other features. This increases the
> versatility of the features formed by the hidden units so that the network does not overly
> specialize to rarely-occurring cases.
> ````

### Evidence r621

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 248 · book page 226 · b07 · lines 4722–4737 · [[AI Engineer - Attachments/RLbook2020.pdf#page=248|PDF page 248]]

> ````text
> Hinton, Osindero, and Teh (2006) took a major step toward solving the problem of
> training the deep layers of a deep ANN in their work with deep belief networks, layered
> networks closely related to the deep ANNs discussed here. In their method, the deepest
> layers are trained one at a time using an unsupervised learning algorithm. Without
> relying on the overall objective function, unsupervised learning can extract features that
> capture statistical regularities of the input stream. The deepest layer is trained ﬁrst, then
> with input provided by this trained layer, the next deepest layer is trained, and so on,
> until the weights in all, or many, of the network’s layers are set to values that now act as
> initial values for supervised learning. The network is then ﬁne-tuned by backpropagation
> with respect to the overall objective function. Studies show that this approach generally
> works much better than backpropagation with weights initialized with random values.
> The better performance of networks trained with weights initialized this way could be
> due to many factors, but one idea is that this method places the network in a region of
> weight space from which a gradient-based algorithm can make good progress.
> ````

### Evidence r622

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 248 · book page 226 · b08 · lines 4741–4749 · [[AI Engineer - Attachments/RLbook2020.pdf#page=248|PDF page 248]]

> ````text
> Batch normalization (Io↵e and Szegedy, 2015) is another technique that makes it easier
> to train deep ANNs. It has long been known that ANN learning is easier if the network
> input is normalized, for example, by adjusting each input variable to have zero mean and
> unit variance. Batch normalization for training deep ANNs normalizes the output of deep
> layers before they feed into the following layer. Io↵e and Szegedy (2015) used statistics
> from subsets, or “mini-batches,” of training examples to normalize these between-layer
> signals to improve the learning rate of deep ANNs.
> ````

### Evidence r625

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 249 · book page 227 · b02 · lines 4764–4776 · [[AI Engineer - Attachments/RLbook2020.pdf#page=249|PDF page 249]]

> ````text
> Another technique useful for training deep ANNs is deep residual learning (He, Zhang,
> Ren, and Sun, 2016). Sometimes it is easier to learn how a function di↵ers from the
> identity function than to learn the function itself. Then adding this di↵erence, or residual
> function, to the input produces the desired function. In deep ANNs, a block of layers
> can be made to learn a residual function simply by adding shortcut, or skip, connections
> around the block. These connections add the input to the block to its output, and
> no additional weights are needed. He et al. (2016) evaluated this method using deep
> convolutional networks with skip connections around every pair of adjacent layers, ﬁnding
> substantial improvement over networks without the skip connections on benchmark image
> classiﬁcation tasks. Both batch normalization and deep residual learning were used in
> the reinforcement learning application to the game of Go that we describe in Chapter 16.
> ````

### Evidence r626

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 249 · book page 227 · b03 · lines 4780–4784 · [[AI Engineer - Attachments/RLbook2020.pdf#page=249|PDF page 249]]

> ````text
> A type of deep ANN that has proven to be very successful in applications, including
> impressive reinforcement learning applications (Chapter 16), is the deep convolutional
> network. This type of network is specialized for processing high-dimensional data arranged
> ````

### Evidence r627

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 249 · book page 227 · b04 · lines 4788–4793 · [[AI Engineer - Attachments/RLbook2020.pdf#page=249|PDF page 249]]

> ````text
> in spatial arrays, such as images. It was inspired by how early visual processing works in
> the brain (LeCun, Bottou, Bengio and Ha↵ner, 1998). Because of its special architecture,
> a deep convolutional network can be trained by backpropagation without resorting to
> methods like those described above to train the deep layers.
> ````

### Evidence r628

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 249 · book page 227 · b05 · lines 4797–4809 · [[AI Engineer - Attachments/RLbook2020.pdf#page=249|PDF page 249]]

> ````text
> Figure 9.15 illustrates the architecture of a deep convolutional network. This instance,
> from LeCun et al. (1998), was designed to recognize hand-written characters. It consists
> of alternating convolutional and subsampling layers, followed by several fully connected
> ﬁnal layers. Each convolutional layer produces a number of feature maps. A feature
> map is a pattern of activity over an array of units, where each unit performs the same
> operation on data in its receptive ﬁeld, which is the part of the data it “sees” from the
> preceding layer (or from the external input in the case of the ﬁrst convolutional layer).
> The units of a feature map are identical to one another except that their receptive ﬁelds,
> which are all the same size and shape, are shifted to di↵erent locations on the arrays
> of incoming data. Units in the same feature map share the same weights. This means
> that a feature map detects the same feature no matter where it is located in the input
> ````

### Evidence r629

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 249 · book page 227 · b06 · lines 4813–4817 · [[AI Engineer - Attachments/RLbook2020.pdf#page=249|PDF page 249]]

> ````text
> Figure 9.15: Deep Convolutional Network. Republished with permission of Proceedings of the
> IEEE, from Gradient-based learning applied to document recognition, LeCun, Bottou, Bengio,
> and Ha↵ner, volume 86, 1998; permission conveyed through Copyright Clearance Center, Inc.
> ````

### Evidence r630

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 249 · book page 227 · visual evidence · lines 4821–4821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=249|PDF page 249]]

> Page inventory records 1 embedded image placements and 1 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=249|View original page]]

### Evidence r632

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b02 · lines 4832–4838 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> array. In the network in Figure 9.15, for example, the ﬁrst convolutional layer produces
> 6 feature maps, each consisting of 28 ⇥28 units. Each unit in each feature map has a
> 5 ⇥5 receptive ﬁeld, and these receptive ﬁelds overlap (in this case by four columns and
> four rows). Consequently, each of the 6 feature maps is speciﬁed by just 25 adjustable
> weights.
> ````

### Evidence r633

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b03 · lines 4842–4853 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> The subsampling layers of a deep convolutional network reduce the spatial resolution of
> the feature maps. Each feature map in a subsampling layer consists of units that average
> over a receptive ﬁeld of units in the feature maps of the preceding convolutional layer.
> For example, each unit in each of the 6 feature maps in the ﬁrst subsampling layer of the
> network of Figure 9.15 averages over a 2 ⇥2 non-overlapping receptive ﬁeld over one of
> the feature maps produced by the ﬁrst convolutional layer, resulting in six 14 ⇥14 feature
> maps. Subsampling layers reduce the network’s sensitivity to the spatial locations of the
> features detected, that is, they help make the network’s responses spatially invariant.
> This is useful because a feature detected at one place in an image is likely to be useful at
> other places as well.
> ````

### Evidence r634

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b04 · lines 4857–4864 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> Advances in the design and training of ANNs—of which we have only mentioned a
> few—all contribute to reinforcement learning. Although current reinforcement learning
> theory is mostly limited to methods using tabular or linear function approximation
> methods, the impressive performances of notable reinforcement learning applications owe
> much of their success to nonlinear function approximation by multi-layer ANNs. We
> discuss several of these applications in Chapter 16.
> ````

### Evidence r635

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b05 · lines 4868–4871 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> 9.8
> Least-Squares TD
> ````

### Evidence r636

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b06 · lines 4875–4880 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> All the methods we have discussed so far in this chapter have required computation per
> time step proportional to the number of parameters. With more computation, however,
> one can do better. In this section we present a method for linear function approximation
> that is arguably the best that can be done for this case.
> ````

### Evidence r637

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b07 · lines 4884–4887 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> As we established in Section 9.4 TD(0) with linear function approximation converges
> asymptotically (for appropriately decreasing step sizes) to the TD ﬁxed point:
> ````

### Evidence r638

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b08 · lines 4891–4893 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> wTD = A−1b,
> ````

### Evidence r639

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b09 · lines 4897–4899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> where
> ````

### Evidence r640

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b10 · lines 4903–4905 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> A .= E
> ````

### Evidence r641

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b11 · lines 4909–4912 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> and
> b .= E[Rt+1xt] .
> ````

### Evidence r642

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b12 · lines 4916–4918 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> ⇥
> ````

### Evidence r643

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b13 · lines 4922–4924 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> xt(xt −γxt+1)>⇤
> ````

### Evidence r644

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b14 · lines 4928–4930 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> Why, one might ask, must we compute this solution iteratively? This is wasteful of data!
> ````

### Evidence r645

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b15 · lines 4934–4938 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> Could one not do better by computing estimates of A and b, and then directly computing
> the TD ﬁxed point? The Least-Squares TD algorithm, commonly known as LSTD, does
> exactly this. It forms the natural estimates
> ````

### Evidence r646

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b16 · lines 4942–4945 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> Rk+1xk,
> (9.20)
> ````

### Evidence r647

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b17 · lines 4949–4951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> k=0
> ````

### Evidence r648

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b18 · lines 4955–4957 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> k=0
> ````

### Evidence r649

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b19 · lines 4961–4964 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> t−1
> X
> ````

### Evidence r650

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b20 · lines 4968–4971 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> t−1
> X
> ````

### Evidence r651

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b21 · lines 4975–4979 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> xk(xk −γxk+1)> + "I
> and
> bbt .=
> ````

### Evidence r652

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 250 · book page 228 · b22 · lines 4983–4985 · [[AI Engineer - Attachments/RLbook2020.pdf#page=250|PDF page 250]]

> ````text
> bAt .=
> ````

### Evidence r655

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b02 · lines 5000–5006 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> where I is the identity matrix, and "I, for some small " > 0, ensures that bAt is always
> invertible. It might seem that these estimates should both be divided by t, and indeed
> they should; as deﬁned here, these are really estimates of t times A and t times b.
> However, the extra t factors cancel out when LSTD uses these estimates to estimate the
> TD ﬁxed point as
> ````

### Evidence r656

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b03 · lines 5010–5014 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> t
> bbt.
> (9.21)
> ````

### Evidence r657

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b04 · lines 5018–5020 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> wt .= bA−1
> ````

### Evidence r658

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b05 · lines 5024–5028 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> This algorithm is the most data eﬃcient form of linear TD(0), but it is also more
> expensive computationally. Recall that semi-gradient TD(0) requires memory and per-
> step computation that is only O(d).
> ````

### Evidence r659

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b06 · lines 5032–5040 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> How complex is LSTD? As it is written above the complexity seems to increase with
> t, but the two approximations in (9.20) could be implemented incrementally using the
> techniques we have covered earlier (e.g., in Chapter 2) so that they can be done in
> constant time per step. Even so, the update for bAt would involve an outer product (a
> column vector times a row vector) and thus would be a matrix update; its computational
> complexity would be O(d2), and of course the memory required to hold the bAt matrix
> would be O(d2).
> ````

### Evidence r660

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b07 · lines 5044–5049 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> A potentially greater problem is that our ﬁnal computation (9.21) uses the inverse
> of bAt, and the computational complexity of a general inverse computation is O(d3).
> Fortunately, an inverse of a matrix of our special form—a sum of outer products—can
> also be updated incrementally with only O(d2) computations, as
> ````

### Evidence r661

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b08 · lines 5053–5055 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> (from (9.20))
> ````

### Evidence r662

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b09 · lines 5059–5062 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> t
> =
> ````

### Evidence r663

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b10 · lines 5066–5068 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> ⇣
> ````

### Evidence r664

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b11 · lines 5072–5074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> bA−1
> ````

### Evidence r665

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b12 · lines 5078–5080 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> bAt−1 + xt−1(xt−1 −γxt)>⌘−1
> ````

### Evidence r666

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b13 · lines 5084–5087 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> ,
> (9.22)
> ````

### Evidence r667

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b14 · lines 5091–5093 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> t−1 −
> ````

### Evidence r668

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b15 · lines 5097–5099 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> bA−1
> ````

### Evidence r669

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b16 · lines 5103–5105 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> t−1xt−1(xt−1 −γxt)> bA−1
> ````

### Evidence r670

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b17 · lines 5109–5111 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> = bA−1
> ````

### Evidence r671

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b18 · lines 5115–5119 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> t−1
> 1 + (xt−1 −γxt)> bA−1
> t−1xt−1
> ````

### Evidence r672

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b19 · lines 5123–5127 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> t ,
> maintain it with (9.22), and then use it in (9.21), all with only O(d2) memory and
> per-step computation. The complete algorithm is given in the box on the next page.
> ````

### Evidence r673

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b20 · lines 5131–5135 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> for t > 0, with bA0 .= "I. Although the identity (9.22), known as the Sherman-Morrison
> formula, is superﬁcially complicated, it involves only vector-matrix and vector-vector
> multiplications and thus is only O(d2). Thus we can store the inverse matrix bA−1
> ````

### Evidence r674

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · b21 · lines 5139–5151 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> ````text
> Of course, O(d2) is still signiﬁcantly more expensive than the O(d) of semi-gradient
> TD. Whether the greater data eﬃciency of LSTD is worth this computational expense
> depends on how large d is, how important it is to learn quickly, and the expense of other
> parts of the system. The fact that LSTD requires no step-size parameter is sometimes
> also touted, but the advantage of this is probably overstated. LSTD does not require a
> step size, but it does requires "; if " is chosen too small the sequence of inverses can vary
> wildly, and if " is chosen too large then learning is slowed. In addition, LSTD’s lack of a
> step-size parameter means that it never forgets. This is sometimes desirable, but it is
> problematic if the target policy ⇡changes as it does in reinforcement learning and GPI.
> In control applications, LSTD typically has to be combined with some other mechanism
> to induce forgetting, mooting any initial advantage of not requiring a step-size parameter.
> ````

### Evidence r675

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 251 · book page 229 · visual evidence · lines 5155–5155 · [[AI Engineer - Attachments/RLbook2020.pdf#page=251|PDF page 251]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=251|View original page]]

### Evidence r677

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b02 · lines 5166–5168 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> LSTD for estimating ˆv = w>x(·) ⇡v⇡(O(d2) version)
> ````

### Evidence r678

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b03 · lines 5172–5175 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> Input: feature representation x : S+ ! Rd such that x(terminal) = 0
> Algorithm parameter: small " > 0
> ````

### Evidence r679

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b04 · lines 5179–5186 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> d
> A−1 "−1I
> A d ⇥d matrix
> bb 0
> A d-dimensional vector
> Loop for each episode:
> ````

### Evidence r680

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b05 · lines 5190–5193 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> Initialize S; x x(S)
> Loop for each step of episode:
> ````

### Evidence r681

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b06 · lines 5197–5199 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> Choose and take action A ⇠⇡(·|S), observe R, S0; x0 x(S0)
> ````

### Evidence r682

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b07 · lines 5203–5205 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> v>/
> ````

### Evidence r683

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b08 · lines 5209–5212 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> v d
> A−1>
> ````

### Evidence r684

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b09 · lines 5216–5218 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> $
> ````

### Evidence r685

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b10 · lines 5222–5224 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> #
> ````

### Evidence r686

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b11 · lines 5228–5231 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> 1 + v>x
> $
> ````

### Evidence r687

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b12 · lines 5235–5240 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> (x −γx0)
> d
> A−1 d
> A−1 −
> ````

### Evidence r688

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b13 · lines 5244–5247 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> # d
> A−1x
> ````

### Evidence r689

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b14 · lines 5251–5256 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> bb bb + Rx
> w d
> A−1bb
> S S0; x x0
> ````

### Evidence r690

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b15 · lines 5260–5262 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> until S0 is terminal
> ````

### Evidence r691

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b16 · lines 5266–5269 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> 9.9
> Memory-based Function Approximation
> ````

### Evidence r692

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b17 · lines 5273–5282 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> So far we have discussed the parametric approach to approximating value functions. In
> this approach, a learning algorithm adjusts the parameters of a functional form intended
> to approximate the value function over a problem’s entire state space. Each update,
> s 7! g, is a training example used by the learning algorithm to change the parameters
> with the aim of reducing the approximation error. After the update, the training example
> can be discarded (although it might be saved to be used again). When an approximate
> value of a state (which we will call the query state) is needed, the function is simply
> evaluated at that state using the latest parameters produced by the learning algorithm.
> ````

### Evidence r693

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b18 · lines 5286–5293 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> Memory-based function approximation methods are very di↵erent. They simply save
> training examples in memory as they arrive (or at least save a subset of the examples)
> without updating any parameters. Then, whenever a query state’s value estimate is
> needed, a set of examples is retrieved from memory and used to compute a value estimate
> for the query state. This approach is sometimes called lazy learning because processing
> training examples is postponed until the system is queried to provide an output.
> ````

### Evidence r694

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · b19 · lines 5297–5305 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> ````text
> Memory-based function approximation methods are prime examples of nonparametric
> methods. Unlike parametric methods, the approximating function’s form is not limited
> to a ﬁxed parameterized class of functions, such as linear functions or polynomials, but is
> instead determined by the training examples themselves, together with some means for
> combining them to output estimated values for query states. As more training examples
> accumulate in memory, one expects nonparametric methods to produce increasingly
> accurate approximations of any target function.
> ````

### Evidence r695

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 252 · book page 230 · visual evidence · lines 5309–5309 · [[AI Engineer - Attachments/RLbook2020.pdf#page=252|PDF page 252]]

> Page inventory records 0 embedded image placements and 3 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=252|View original page]]

### Evidence r697

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 253 · book page 231 · b02 · lines 5320–5324 · [[AI Engineer - Attachments/RLbook2020.pdf#page=253|PDF page 253]]

> ````text
> There are many di↵erent memory-based methods depending on how the stored training
> examples are selected and how they are used to respond to a query. Here, we focus on
> local-learning methods that approximate a value function only locally in the neighborhood
> ````

### Evidence r698

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 253 · book page 231 · b03 · lines 5328–5335 · [[AI Engineer - Attachments/RLbook2020.pdf#page=253|PDF page 253]]

> ````text
> of the current query state. These methods retrieve a set of training examples from memory
> whose states are judged to be the most relevant to the query state, where relevance
> usually depends on the distance between states: the closer a training example’s state is
> to the query state, the more relevant it is considered to be, where distance can be deﬁned
> in many di↵erent ways. After the query state is given a value, the local approximation is
> discarded.
> ````

### Evidence r699

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 253 · book page 231 · b04 · lines 5339–5353 · [[AI Engineer - Attachments/RLbook2020.pdf#page=253|PDF page 253]]

> ````text
> The simplest example of the memory-based approach is the nearest neighbor method,
> which simply ﬁnds the example in memory whose state is closest to the query state and
> returns that example’s value as the approximate value of the query state. In other words,
> if the query state is s, and s0 7! g is the example in memory in which s0 is the closest
> state to s, then g is returned as the approximate value of s. Slightly more complicated
> are weighted average methods that retrieve a set of nearest neighbor examples and return
> a weighted average of their target values, where the weights generally decrease with
> increasing distance between their states and the query state. Locally weighted regression is
> similar, but it ﬁts a surface to the values of a set of nearest states by means of a parametric
> approximation method that minimizes a weighted error measure like (9.1), where the
> weights depend on distances from the query state. The value returned is the evaluation of
> the locally-ﬁtted surface at the query state, after which the local approximation surface
> is discarded.
> ````

### Evidence r700

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 253 · book page 231 · b05 · lines 5357–5370 · [[AI Engineer - Attachments/RLbook2020.pdf#page=253|PDF page 253]]

> ````text
> Being nonparametric, memory-based methods have the advantage over parametric
> methods of not limiting approximations to pre-speciﬁed functional forms. This allows
> accuracy to improve as more data accumulates. Memory-based local approximation
> methods have other properties that make them well suited for reinforcement learning.
> Because trajectory sampling is of such importance in reinforcement learning, as discussed
> in Section 8.6, memory-based local methods can focus function approximation on local
> neighborhoods of states (or state–action pairs) visited in real or simulated trajectories.
> There may be no need for global approximation because many areas of the state space will
> never (or almost never) be reached. In addition, memory-based methods allow an agent’s
> experience to have a relatively immediate a↵ect on value estimates in the neighborhood
> of the current state, in contrast with a parametric method’s need to incrementally adjust
> parameters of a global approximation.
> ````

### Evidence r701

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 253 · book page 231 · b06 · lines 5374–5384 · [[AI Engineer - Attachments/RLbook2020.pdf#page=253|PDF page 253]]

> ````text
> Avoiding global approximation is also a way to address the curse of dimensionality.
> For example, for a state space with k dimensions, a tabular method storing a global
> approximation requires memory exponential in k. On the other hand, in storing examples
> for a memory-based method, each example requires memory proportional to k, and the
> memory required to store, say, n examples is linear in n. Nothing is exponential in k or
> n. Of course, the critical remaining issue is whether a memory-based method can answer
> queries quickly enough to be useful to an agent. A related concern is how speed degrades
> as the size of the memory grows. Finding nearest neighbors in a large database can take
> too long to be practical in many applications.
> ````

### Evidence r704

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b02 · lines 5399–5409 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> Proponents of memory-based methods have developed ways to accelerate the nearest
> neighbor search. Using parallel computers or special purpose hardware is one approach;
> another is the use of special multi-dimensional data structures to store the training data.
> One data structure studied for this application is the k-d tree (short for k-dimensional
> tree), which recursively splits a k-dimensional space into regions arranged as nodes of a
> binary tree. Depending on the amount of data and how it is distributed over the state
> space, nearest-neighbor search using k-d trees can quickly eliminate large regions of the
> space in the search for neighbors, making the searches feasible in some problems where
> naive searches would take too long.
> ````

### Evidence r705

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b03 · lines 5413–5421 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> Locally weighted regression additionally requires fast ways to do the local regression
> computations which have to be repeated to answer each query. Researchers have developed
> many ways to address these problems, including methods for forgetting entries in order to
> keep the size of the database within bounds. The Bibliographic and Historical Comments
> section at the end of this chapter points to some of the relevant literature, including a
> selection of papers describing applications of memory-based learning to reinforcement
> learning.
> ````

### Evidence r706

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b04 · lines 5425–5428 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> 9.10
> Kernel-based Function Approximation
> ````

### Evidence r707

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b05 · lines 5432–5442 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> Memory-based methods such as the weighted average and locally weighted regression
> methods described above depend on assigning weights to examples s0 7! g in the database
> depending on the distance between s0 and a query states s. The function that assigns
> these weights is called a kernel function, or simply a kernel. In the weighted average and
> locally weighted regressions methods, for example, a kernel function k : R ! R assigns
> weights to distances between states. More generally, weights do not have to depend on
> distances; they can depend on some other measure of similarity between states. In this
> case, k : S ⇥S ! R, so that k(s, s0) is the weight given to data about s0 in its inﬂuence
> on answering queries about s.
> ````

### Evidence r708

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b06 · lines 5446–5455 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> Viewed slightly di↵erently, k(s, s0) is a measure of the strength of generalization from
> s0 to s. Kernel functions numerically express how relevant knowledge about any state
> is to any other state. As an example, the strengths of generalization for tile coding
> shown in Figure 9.11 correspond to di↵erent kernel functions resulting from uniform and
> asymmetrical tile o↵sets. Although tile coding does not explicitly use a kernel function
> in its operation, it generalizes according to one. In fact, as we discuss more below, the
> strength of generalization resulting from linear parametric function approximation can
> always be described by a kernel function.
> ````

### Evidence r709

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b07 · lines 5459–5465 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> Kernel regression is the memory-based method that computes a kernel weighted average
> of the targets of all examples stored in memory, assigning the result to the query state.
> If D is the set of stored examples, and g(s0) denotes the target for state s0 in a stored
> example, then kernel regression approximates the target function, in this case a value
> function depending on D, as
> ````

### Evidence r710

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b08 · lines 5469–5471 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> ˆv(s,D) =
> ````

### Evidence r711

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b09 · lines 5475–5478 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> k(s, s0)g(s0).
> (9.23)
> ````

### Evidence r712

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b10 · lines 5482–5484 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> s02D
> ````

### Evidence r713

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 254 · book page 232 · b11 · lines 5488–5490 · [[AI Engineer - Attachments/RLbook2020.pdf#page=254|PDF page 254]]

> ````text
> X
> ````

### Evidence r716

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 255 · book page 233 · b02 · lines 5505–5509 · [[AI Engineer - Attachments/RLbook2020.pdf#page=255|PDF page 255]]

> ````text
> The weighted average method described above is a special case in which k(s, s0) is non-zero
> only when s and s0 are close to one another so that the sum need not be computed over
> all of D.
> ````

### Evidence r717

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 255 · book page 233 · b03 · lines 5513–5525 · [[AI Engineer - Attachments/RLbook2020.pdf#page=255|PDF page 255]]

> ````text
> A common kernel is the Gaussian radial basis function (RBF) used in RBF function
> approximation as described in Section 9.5.5. In the method described there, RBFs are
> features whose centers and widths are either ﬁxed from the start, with centers presumably
> concentrated in areas where many examples are expected to fall, or are adjusted in some
> way during learning. Barring methods that adjust centers and widths, this is a linear
> parametric method whose parameters are the weights of each RBF, which are typically
> learned by stochastic gradient, or semi-gradient, descent. The form of the approximation
> is a linear combination of the pre-determined RBFs. Kernel regression with an RBF
> kernel di↵ers from this in two ways. First, it is memory-based: the RBFs are centered on
> the states of the stored examples. Second, it is nonparametric: there are no parameters
> to learn; the response to a query is given by (9.23).
> ````

### Evidence r718

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 255 · book page 233 · b04 · lines 5529–5536 · [[AI Engineer - Attachments/RLbook2020.pdf#page=255|PDF page 255]]

> ````text
> Of course, many issues have to be addressed for practical implementation of kernel
> regression, issues that are beyond the scope of our brief discussion. However, it turns out
> that any linear parametric regression method like those we described in Section 9.4, with
> states represented by feature vectors x(s) = (x1(s), x2(s), . . . , xd(s))>, can be recast as
> kernel regression where k(s, s0) is the inner product of the feature vector representations
> of s and s0; that is
> ````

### Evidence r719

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 255 · book page 233 · b05 · lines 5540–5543 · [[AI Engineer - Attachments/RLbook2020.pdf#page=255|PDF page 255]]

> ````text
> k(s, s0) = x(s)>x(s0).
> (9.24)
> ````

### Evidence r720

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 255 · book page 233 · b06 · lines 5547–5551 · [[AI Engineer - Attachments/RLbook2020.pdf#page=255|PDF page 255]]

> ````text
> Kernel regression with this kernel function produces the same approximation that a linear
> parametric method would if it used these feature vectors and learned with the same
> training data.
> ````

### Evidence r721

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 255 · book page 233 · b07 · lines 5555–5564 · [[AI Engineer - Attachments/RLbook2020.pdf#page=255|PDF page 255]]

> ````text
> We skip the mathematical justiﬁcation for this, which can be found in any modern
> machine learning text, such as Bishop (2006), and simply point out an important
> implication. Instead of constructing features for linear parametric function approximators,
> one can instead construct kernel functions directly without referring at all to feature
> vectors. Not all kernel functions can be expressed as inner products of feature vectors
> as in (9.24), but a kernel function that can be expressed like this can o↵er signiﬁcant
> advantages over the equivalent parametric method. For many sets of feature vectors,
> (9.24) has a compact functional form that can be evaluated without any computation
> ````

### Evidence r722

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 255 · book page 233 · b08 · lines 5568–5575 · [[AI Engineer - Attachments/RLbook2020.pdf#page=255|PDF page 255]]

> ````text
> taking place in the d-dimensional feature space. In these cases, kernel regression is much
> less complex than directly using a linear parametric method with states represented by
> these feature vectors. This is the so-called “kernel trick” that allows e↵ectively working
> in the high-dimension of an expansive feature space while actually working only with the
> set of stored training examples. The kernel trick is the basis of many machine learning
> methods, and researchers have shown how it can sometimes beneﬁt reinforcement learning.
> ````

### Evidence r725

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b02 · lines 5590–5594 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> 9.11
> Looking Deeper at On-policy Learning:
> Interest and Emphasis
> ````

### Evidence r726

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b03 · lines 5598–5608 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> The algorithms we have considered so far in this chapter have treated all the states
> encountered equally, as if they were all equally important. In some cases, however, we
> are more interested in some states than others. In discounted episodic problems, for
> example, we may be more interested in accurately valuing early states in the episode
> than in later states where discounting may have made the rewards much less important
> to the value of the start state. Or, if an action-value function is being learned, it may be
> less important to accurately value poor actions whose value is much less than the greedy
> action. Function approximation resources are always limited, and if they were used in a
> more targeted way, then performance could be improved.
> ````

### Evidence r727

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b04 · lines 5612–5621 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> One reason we have treated all states encountered equally is that then we are updating
> according to the on-policy distribution, for which stronger theoretical results are available
> for semi-gradient methods. Recall that the on-policy distribution was deﬁned as the
> distribution of states encountered in an MDP while following the target policy. Now we
> will generalize this concept signiﬁcantly. Rather than having one on-policy distribution
> for the MDP, we will have many. All of them will have in common that they are a
> distribution of states encountered in trajectories while following the target policy, but
> they will vary in how the trajectories are, in a sense, initiated.
> ````

### Evidence r728

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b05 · lines 5625–5637 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> We now introduce some new concepts. First we introduce a non-negative scalar measure,
> a random variable It called interest, indicating the degree to which we are interested in
> accurately valuing the state (or state–action pair) at time t. If we don’t care at all about
> the state, then the interest should be zero; if we fully care, it might be one, though it is
> formally allowed to take any non-negative value. The interest can be set in any causal
> way; for example, it may depend on the trajectory up to time t or the learned parameters
> at time t. The distribution µ in the VE (9.1) is then deﬁned as the distribution of
> states encountered while following the target policy, weighted by the interest. Second, we
> introduce another non-negative scalar random variable, the emphasis Mt. This scalar
> multiplies the learning update and thus emphasizes or de-emphasizes the learning done
> at time t. The general n-step learning rule, replacing (9.15), is
> ````

### Evidence r729

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b06 · lines 5641–5644 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> wt+n .= wt+n−1 +↵Mt [Gt:t+n −ˆv(St,wt+n−1)] rˆv(St,wt+n−1),
> 0 t < T, (9.25)
> ````

### Evidence r730

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b07 · lines 5648–5651 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> with the n-step return given by (9.16) and the emphasis determined recursively from the
> interest by:
> ````

### Evidence r731

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b08 · lines 5655–5659 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> Mt = It + γnMt−n,
> 0 t < T,
> (9.26)
> ````

### Evidence r732

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · b09 · lines 5663–5667 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> ````text
> with Mt .= 0, for all t < 0. These equations are taken to include the Monte Carlo case,
> for which Gt:t+n = Gt, all the updates are made at end of the episode, n = T −t, and
> Mt = It.
> ````

### Evidence r733

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 256 · book page 234 · visual evidence · lines 5671–5671 · [[AI Engineer - Attachments/RLbook2020.pdf#page=256|PDF page 256]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=256|View original page]]

### Evidence r735

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b02 · lines 5682–5685 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> Example 9.4 illustrates how interest and emphasis can result in more accurate value
> estimates.
> ````

### Evidence r736

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b03 · lines 5689–5691 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> Example 9.4: Interest and Emphasis
> ````

### Evidence r737

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b04 · lines 5695–5698 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> To see the potential beneﬁts of using interest and emphasis, consider the four-state
> Markov reward process shown below:
> ````

### Evidence r738

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b05 · lines 5702–5707 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> i = 1
> i = 0
> i = 0
> i = 0
> ````

### Evidence r739

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b06 · lines 5711–5716 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> +1
> +1
> +1
> +1
> ````

### Evidence r740

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b07 · lines 5720–5725 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> w1
> w1
> w2
> w2
> ````

### Evidence r741

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b08 · lines 5729–5734 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> v⇡= 4
> v⇡= 3
> v⇡= 2
> v⇡= 1
> ````

### Evidence r742

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b09 · lines 5738–5751 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> Episodes start in the leftmost state, then transition one state to the right, with a
> reward of +1, on each step until the terminal state is reached. The true value of
> the ﬁrst state is thus 4, of the second state 3, and so on as shown below each state.
> These are the true values; the estimated values can only approximate these because
> they are constrained by the parameterization. There are two components to the
> parameter vector w = (w1, w2)>, and the parameterization is as written inside
> each state. The estimated values of the ﬁrst two states are given by w1 alone and
> thus must be the same even though their true values are di↵erent. Similarly, the
> estimated values of the third and fourth states are given by w2 alone and must be
> the same even though their true values are di↵erent. Suppose that we are interested
> in accurately valuing only the leftmost state; we assign it an interest of 1 while all
> the other states are assigned an interest of 0, as indicated above the states.
> ````

### Evidence r743

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b10 · lines 5755–5765 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> First consider applying gradient Monte Carlo algorithms to this problem. The
> algorithms presented earlier in this chapter that do not take into account interest
> and emphasis (in (9.7) and the box on page 202) will converge (for decreasing step
> sizes) to the parameter vector w1 = (3.5, 1.5), which gives the ﬁrst state—the only
> one we are interested in—a value of 3.5 (i.e., intermediate between the true values
> of the ﬁrst and second states). The methods presented in this section that do use
> interest and emphasis, on the other hand, will learn the value of the ﬁrst state
> exactly correctly; w1 will converge to 4 while w2 will never be updated because the
> emphasis is zero in all states save the leftmost.
> ````

### Evidence r744

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · b11 · lines 5769–5777 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> ````text
> Now consider applying two-step semi-gradient TD methods. The methods from
> earlier in this chapter without interest and emphasis (in (9.15) and (9.16) and
> the box on page 209) will again converge to w1 = (3.5, 1.5), while the methods
> with interest and emphasis converge to w1 = (4, 2). The latter produces the
> exactly correct values for the ﬁrst state and for the third state (which the ﬁrst state
> bootstraps from) while never making any updates corresponding to the second or
> fourth states.
> ````

### Evidence r745

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 257 · book page 235 · visual evidence · lines 5781–5781 · [[AI Engineer - Attachments/RLbook2020.pdf#page=257|PDF page 257]]

> Page inventory records 0 embedded image placements and 25 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=257|View original page]]

### Evidence r748

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · b03 · lines 5799–5804 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> ````text
> Reinforcement learning systems must be capable of generalization if they are to be
> applicable to artiﬁcial intelligence or to large engineering applications. To achieve this,
> any of a broad range of existing methods for supervised-learning function approximation
> can be used simply by treating each update as a training example.
> ````

### Evidence r749

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · b04 · lines 5808–5815 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> ````text
> Perhaps the most suitable supervised learning methods are those using parameterized
> function approximation, in which the policy is parameterized by a weight vector w.
> Although the weight vector has many components, the state space is much larger still,
> and we must settle for an approximate solution. We deﬁned the mean square value error,
> VE(w), as a measure of the error in the values v⇡w(s) for a weight vector w under the
> on-policy distribution, µ. The VE gives us a clear way to rank di↵erent value-function
> ````

### Evidence r750

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · b05 · lines 5819–5821 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> ````text
> approximations in the on-policy case.
> ````

### Evidence r751

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · b06 · lines 5825–5828 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> ````text
> To ﬁnd a good weight vector, the most popular methods are variations of stochastic
> gradient descent (SGD). In this chapter we have focused on the on-policy case with a ﬁxed
> ````

### Evidence r752

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · b07 · lines 5832–5840 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> ````text
> policy, also known as policy evaluation or prediction; a natural learning algorithm for this
> case is n-step semi-gradient TD, which includes gradient Monte Carlo and semi-gradient
> TD(0) algorithms as the special cases when n=1 and n=1 respectively. Semi-gradient
> TD methods are not true gradient methods. In such bootstrapping methods (including
> DP), the weight vector appears in the update target, yet this is not taken into account in
> computing the gradient—thus they are semi-gradient methods. As such, they cannot
> rely on classical SGD results.
> ````

### Evidence r753

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · b08 · lines 5844–5861 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> ````text
> Nevertheless, good results can be obtained for semi-gradient methods in the special case
> of linear function approximation, in which the value estimates are sums of features times
> corresponding weights. The linear case is the most well understood theoretically and
> works well in practice when provided with appropriate features. Choosing the features
> is one of the most important ways of adding prior domain knowledge to reinforcement
> learning systems. They can be chosen as polynomials, but this case generalizes poorly in
> the online learning setting typically considered in reinforcement learning. Better is to
> choose features according the Fourier basis, or according to some form of coarse coding
> with sparse overlapping receptive ﬁelds. Tile coding is a form of coarse coding that
> is particularly computationally eﬃcient and ﬂexible. Radial basis functions are useful
> for one- or two-dimensional tasks in which a smoothly varying response is important.
> LSTD is the most data-eﬃcient linear TD prediction method, but requires computation
> proportional to the square of the number of weights, whereas all the other methods are of
> complexity linear in the number of weights. Nonlinear methods include artiﬁcial neural
> networks trained by backpropagation and variations of SGD; these methods have become
> very popular in recent years under the name deep reinforcement learning.
> ````

### Evidence r754

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · b09 · lines 5865–5873 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> ````text
> Linear semi-gradient n-step TD is guaranteed to converge under standard conditions,
> for all n, to a VE that is within a bound of the optimal error (achieved asymptotically
> by Monte Carlo methods). This bound is always tighter for higher n and approaches
> zero as n ! 1. However, in practice very high n results in very slow learning, and some
> degree of bootstrapping (n < 1) is usually preferable, just as we saw in comparisons of
> tabular n-step methods in Chapter 7 and in comparisons of tabular TD and Monte Carlo
> methods in Chapter 6.
> ````

### Evidence r755

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 258 · book page 236 · visual evidence · lines 5877–5877 · [[AI Engineer - Attachments/RLbook2020.pdf#page=258|PDF page 258]]

> Page inventory records 0 embedded image placements and 4 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=258|View original page]]

### Evidence r757

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b02 · lines 5888–5890 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> Exercise 9.7 One of the simplest artiﬁcial neural networks consists of a single semi-linear
> ````

### Evidence r758

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b03 · lines 5894–5899 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> unit with a logistic nonlinearity. The need to handle approximate value functions of this
> form is common in games that end with either a win or a loss, in which case the value of
> a state can be interpreted as the probability of winning. Derive the learning algorithm
> for this case, from (9.7), such that no gradient notation appears.
> ````

### Evidence r759

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b04 · lines 5903–5907 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> ⇤Exercise 9.8 Arguably, the squared error used to derive (9.7) is inappropriate for the
> case treated in the preceding exercise, and the right error measure is the cross-entropy
> loss (which you can ﬁnd on Wikipedia). Repeat the derivation in Section 9.3, using the
> ````

### Evidence r760

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b05 · lines 5911–5915 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> cross-entropy loss instead of the squared error in (9.4), all the way to an explicit form
> with no gradient or logarithm notation in it. Is your ﬁnal form more complex, or simpler,
> than that you obtained in the preceding exercise?
> ````

### Evidence r762

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b07 · lines 5925–5931 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> Generalization and function approximation have always been an integral part of rein-
> forcement learning. Bertsekas and Tsitsiklis (1996), Bertsekas (2012), and Sugiyama et
> al. (2013) present the state of the art in function approximation in reinforcement learning.
> Some of the early work with function approximation in reinforcement learning is discussed
> at the end of this section.
> ````

### Evidence r763

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b08 · lines 5935–5942 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> 9.3
> Gradient-descent methods for minimizing mean square error in supervised learning
> are well known. Widrow and Ho↵(1960) introduced the least-mean-square (LMS)
> algorithm, which is the prototypical incremental gradient-descent algorithm.
> Details of this and related algorithms are provided in many texts (e.g., Widrow
> and Stearns, 1985; Bishop, 1995; Duda and Hart, 1973).
> ````

### Evidence r764

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b09 · lines 5946–5951 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> Semi-gradient TD(0) was ﬁrst explored by Sutton (1984, 1988), as part of the
> linear TD(λ) algorithm that we will treat in Chapter 12. The term “semi-gradient”
> to describe these bootstrapping methods is new to the second edition of this
> book.
> ````

### Evidence r765

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b10 · lines 5955–5960 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> The earliest use of state aggregation in reinforcement learning may have been
> Michie and Chambers’s BOXES system (1968). The theory of state aggregation
> in reinforcement learning has been developed by Singh, Jaakkola, and Jordan
> (1995) and Tsitsiklis and Van Roy (1996). State aggregation has been used in
> ````

### Evidence r766

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b11 · lines 5964–5966 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> dynamic programming from its earliest days (e.g., Bellman, 1957a).
> ````

### Evidence r767

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b12 · lines 5970–5978 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> 9.4
> Sutton (1988) proved convergence of linear TD(0) in the mean to the minimal
> VE solution for the case in which the feature vectors, {x(s) : s 2 S}, are linearly
> independent. Convergence with probability 1 was proved by several researchers
> at about the same time (Peng, 1993; Dayan and Sejnowski, 1994; Tsitsiklis,
> 1994; Gurvits, Lin, and Hanson, 1994). In addition, Jaakkola, Jordan, and Singh
> (1994) proved convergence under online updating. All of these results assumed
> ````

### Evidence r768

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · b13 · lines 5982–5986 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> ````text
> linearly independent feature vectors, which implies at least as many components
> to wt as there are states. Convergence for the more important case of general
> (dependent) feature vectors was ﬁrst shown by Dayan (1992). A signiﬁcant
> ````

### Evidence r769

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 259 · book page 237 · visual evidence · lines 5990–5990 · [[AI Engineer - Attachments/RLbook2020.pdf#page=259|PDF page 259]]

> Page inventory records 0 embedded image placements and 2 vector paths. [​[AI Engineer - Attachments/RLbook2020.pdf#page=259|View original page]]

### Evidence r771

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b02 · lines 6001–6005 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> generalization and strengthening of Dayan’s result was proved by Tsitsiklis and
> Van Roy (1997). They proved the main result presented in this section, the
> bound on the asymptotic error of linear bootstrapping methods.
> ````

### Evidence r772

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b03 · lines 6009–6013 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> 9.5
> Our presentation of the range of possibilities for linear function approximation is
> based on that by Barto (1990).
> ````

### Evidence r773

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b04 · lines 6017–6022 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> 9.5.2
> Konidaris, Osentoski, and Thomas (2011) introduced the Fourier basis in a
> simple form suitable for reinforcement learning problems with multi-dimensional
> continuous state spaces and functions that do not have to be periodic.
> ````

### Evidence r774

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b05 · lines 6026–6031 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> 9.5.3
> The term coarse coding is due to Hinton (1984), and our Figure 9.6 is based on
> one of his ﬁgures. Waltz and Fu (1965) provide an early example of this type of
> function approximation in a reinforcement learning system.
> ````

### Evidence r775

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b06 · lines 6035–6045 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> 9.5.4
> Tile coding, including hashing, was introduced by Albus (1971, 1981). He de-
> scribed it in terms of his “cerebellar model articulator controller,” or CMAC, as
> tile coding is sometimes known in the literature. The term “tile coding” was new
> to the ﬁrst edition of this book, though the idea of describing CMAC in these
> terms is taken from Watkins (1989). Tile coding has been used in many rein-
> forcement learning systems (e.g., Shewchuk and Dean, 1990; Lin and Kim, 1991;
> Miller, Scalera, and Kim, 1994; Sofge and White, 1992; Tham, 1994; Sutton, 1996;
> Watkins, 1989) as well as in other types of learning control systems (e.g., Kraft and
> ````

### Evidence r776

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b07 · lines 6049–6053 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> Campagna, 1990; Kraft, Miller, and Dietz, 1992). This section draws heavily on
> the work of Miller and Glanz (1996). General software for tile coding is available in
> several languages (e.g., see http://incompleteideas.net/tiles/tiles3.html).
> ````

### Evidence r777

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b08 · lines 6057–6063 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> 9.5.5
> Function approximation using radial basis functions has received wide attention
> ever since being related to ANNs by Broomhead and Lowe (1988). Powell (1987)
> reviewed earlier uses of RBFs, and Poggio and Girosi (1989, 1990) extensively
> developed and applied this approach.
> ````

### Evidence r778

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b09 · lines 6067–6074 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> 9.6
> Automatic methods for adapting the step-size parameter include RMSprop (Tiele-
> man and Hinton, 2012), Adam (Kingma and Ba, 2015), stochastic meta-descent
> methods such as Delta-Bar-Delta (Jacobs, 1988), its incremental generaliza-
> tion (Sutton, 1992b, c; Mahmood et al., 2012), and nonlinear generalizations
> (Schraudolph, 1999, 2002). Methods explicitly designed for reinforcement learn-
> ````

### Evidence r779

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b10 · lines 6078–6082 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> ing include AlphaBound (Dabney and Barto, 2012), SID and NOSID (Dabney,
> 2014), TIDBD (Kearney et al., in preparation) and the application of stochastic
> meta-descent to policy gradient learning (Schraudolph, Yu, and Aberdeen, 2006).
> ````

### Evidence r780

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 260 · book page 238 · b11 · lines 6086–6093 · [[AI Engineer - Attachments/RLbook2020.pdf#page=260|PDF page 260]]

> ````text
> 9.7
> The introduction of the threshold logic unit as an abstract model neuron by
> McCulloch and Pitts (1943) was the beginning of ANNs. The history of ANNs as
> learning methods for classiﬁcation or regression has passed through several stages:
> roughly, the Perceptron (Rosenblatt, 1962) and ADALINE (ADAptive LINear
> Element) (Widrow and Ho↵, 1960) stage of learning by single-layer ANNs, the
> ````

### Evidence r783

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 261 · book page 239 · b02 · lines 6108–6114 · [[AI Engineer - Attachments/RLbook2020.pdf#page=261|PDF page 261]]

> ````text
> error-backpropagation stage (LeCun, 1985; Rumelhart, Hinton, and Williams,
> 1986) of learning by multi-layer ANNs, and the current deep-learning stage with
> its emphasis on representation learning (e.g., Bengio, Courville, and Vincent,
> 2012; Goodfellow, Bengio, and Courville, 2016). Examples of the many books on
> ANNs are Haykin (1994), Bishop (1995), and Ripley (2007).
> ````

### Evidence r784

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 261 · book page 239 · b03 · lines 6118–6131 · [[AI Engineer - Attachments/RLbook2020.pdf#page=261|PDF page 261]]

> ````text
> ANNs as function approximation for reinforcement learning goes back to the early
> work of Farley and Clark (1954), who used reinforcement-like learning to modify
> the weights of linear threshold functions representing policies. Widrow, Gupta,
> and Maitra (1973) presented a neuron-like linear threshold unit implementing a
> learning process they called learning with a critic or selective bootstrap adaptation,
> a reinforcement-learning variant of the ADALINE algorithm. Werbos (1987,
> 1994) developed an approach to prediction and control that uses ANNs trained by
> error backpropation to learn policies and value functions using TD-like algorithms.
> Barto, Sutton, and Brouwer (1981) and Barto and Sutton (1981b) extended the
> idea of an associative memory network (e.g., Kohonen, 1977; Anderson, Silverstein,
> Ritz, and Jones, 1977) to reinforcement learning. Barto, Anderson, and Sutton
> (1982) used a two-layer ANN to learn a nonlinear control policy, and emphasized
> ````

### Evidence r785

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 261 · book page 239 · b04 · lines 6135–6158 · [[AI Engineer - Attachments/RLbook2020.pdf#page=261|PDF page 261]]

> ````text
> the ﬁrst layer’s role of learning a suitable representation. Hampson (1983, 1989)
> was an early proponent of multilayer ANNs for learning value functions. Barto,
> Sutton, and Anderson (1983) presented an actor–critic algorithm in the form of an
> ANN learning to balance a simulated pole (see Sections 15.7 and 15.8). Barto and
> Anandan (1985) introduced a stochastic version of Widrow et al.’s (1973) selective
> bootstrap algorithm called the associative reward-penalty (AR−P ) algorithm.
> Barto (1985, 1986) and Barto and Jordan (1987) described multi-layer ANNs
> consisting of AR−P units trained with a globally-broadcast reinforcement signal
> to learn classiﬁcation rules that are not linearly separable. Barto (1985) discussed
> this approach to ANNs and how this type of learning rule is related to others in
> the literature at that time. (See Section 15.10 for additional discussion of this
> approach to training multi-layer ANNs.) Anderson (1986, 1987, 1989) evaluated
> numerous methods for training multilayer ANNs and showed that an actor–critic
> algorithm in which both the actor and critic were implemented by two-layer
> ANNs trained by error backpropagation outperformed single-layer ANNs in the
> pole-balancing and tower of Hanoi tasks. Williams (1988) described several ways
> that backpropagation and reinforcement learning can be combined for training
> ANNs. Gullapalli (1990) and Williams (1992) devised reinforcement learning
> algorithms for neuron-like units having continuous, rather than binary, outputs.
> Barto, Sutton, and Watkins (1990) argued that ANNs can play signiﬁcant roles
> for approximating functions required for solving sequential decision problems.
> Williams (1992) related REINFORCE learning rules (Section 13.3) to the error
> ````

### Evidence r786

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 261 · book page 239 · b05 · lines 6162–6165 · [[AI Engineer - Attachments/RLbook2020.pdf#page=261|PDF page 261]]

> ````text
> backpropagation method for training multi-layer ANNs. Tesauro’s TD-Gammon
> (Tesauro 1992, 1994; Section 16.1) inﬂuentially demonstrated the learning abilities
> ````

### Evidence r787

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 261 · book page 239 · b06 · lines 6169–6173 · [[AI Engineer - Attachments/RLbook2020.pdf#page=261|PDF page 261]]

> ````text
> of TD(λ) algorithm with function approximation by multi-layer ANNs in learning
> to play backgammon. The AlphaGo, AlphaGo Zero, and AlphaZero programs
> of Silver et al. (2016, 2017a, b; Section 16.6) used reinforcement learning with
> ````

### Evidence r790

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 262 · book page 240 · b02 · lines 6188–6192 · [[AI Engineer - Attachments/RLbook2020.pdf#page=262|PDF page 262]]

> ````text
> deep convolutional ANNs in achieving impressive results with the game of Go.
> Schmidhuber (2015) reviews applications of ANNs in reinforcement learning,
> including applications of recurrent ANNs.
> ````

### Evidence r791

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 262 · book page 240 · b03 · lines 6196–6201 · [[AI Engineer - Attachments/RLbook2020.pdf#page=262|PDF page 262]]

> ````text
> 9.8
> LSTD is due to Bradtke and Barto (see Bradtke, 1993, 1994; Bradtke and Barto,
> 1996; Bradtke, Ydstie, and Barto, 1994), and was further developed by Boyan
> (1999, 2002), Nedi´c and Bertsekas (2003), and Yu (2010). The incremental update
> ````

### Evidence r792

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 262 · book page 240 · b04 · lines 6205–6210 · [[AI Engineer - Attachments/RLbook2020.pdf#page=262|PDF page 262]]

> ````text
> of the inverse matrix has been known at least since 1949 (Sherman and Morrison,
> 1949). An extension of least-squares methods to control was introduced by
> Lagoudakis and Parr (2003; Bu¸soniu, Lazaric, Ghavamzadeh, Munos, Babu˘ska,
> and De Schutter, 2012).
> ````

### Evidence r793

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 262 · book page 240 · b05 · lines 6214–6234 · [[AI Engineer - Attachments/RLbook2020.pdf#page=262|PDF page 262]]

> ````text
> 9.9
> Our discussion of memory-based function approximation is largely based on
> the review of locally weighted learning by Atkeson, Moore, and Schaal (1997).
> Atkeson (1992) discussed the use of locally weighted regression in memory-based
> robot learning and supplied an extensive bibliography covering the history of
> the idea. Stanﬁll and Waltz (1986) inﬂuentially argued for the importance of
> memory based methods in artiﬁcial intelligence, especially in light of parallel
> architectures then becoming available, such as the Connection Machine. Baird
> and Klopf (1993) introduced a novel memory-based approach and used it as the
> function approximation method for Q-learning applied to the pole-balancing task.
> Schaal and Atkeson (1994) applied locally weighted regression to a robot juggling
> control problem, where it was used to learn a system model. Peng (1995) used
> the pole-balancing task to experiment with several nearest-neighbor methods
> for approximating value functions, policies, and environment models. Tadepalli
> and Ok (1996) obtained promising results with locally-weighted linear regression
> to learn a value function for a simulated automatic guided vehicle task. Bottou
> and Vapnik (1992) demonstrated surprising eﬃciency of several local learning
> algorithms compared to non-local algorithms in some pattern recognition tasks,
> discussing the impact of local learning on generalization.
> ````

### Evidence r794

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 262 · book page 240 · b06 · lines 6238–6245 · [[AI Engineer - Attachments/RLbook2020.pdf#page=262|PDF page 262]]

> ````text
> Bentley (1975) introduced k-d trees and reported observing average running
> time of O(log n) for nearest neighbor search over n records. Friedman, Bentley,
> and Finkel (1977) clariﬁed the algorithm for nearest neighbor search with k-d
> trees. Omohundro (1987) discussed eﬃciency gains possible with hierarchical
> data structures such as k-d-trees. Moore, Schneider, and Deng (1997) introduced
> the use of k-d trees for eﬃcient locally weighted regression.
> ````

### Evidence r795

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 262 · book page 240 · b07 · lines 6249–6259 · [[AI Engineer - Attachments/RLbook2020.pdf#page=262|PDF page 262]]

> ````text
> 9.10
> The origin of kernel regression is the method of potential functions of Aizerman,
> Braverman, and Rozonoer (1964). They likened the data to point electric charges
> of various signs and magnitudes distributed over space. The resulting electric
> potential over space produced by summing the potentials of the point charges
> corresponded to the interpolated surface. In this analogy, the kernel function is
> the potential of a point charge, which falls o↵as the reciprocal of the distance
> from the charge. Connell and Utgo↵(1987) applied an actor–critic method
> to the pole-balancing task in which the critic approximated the value function
> ````

### Evidence r798

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 263 · book page 241 · b02 · lines 6274–6282 · [[AI Engineer - Attachments/RLbook2020.pdf#page=263|PDF page 263]]

> ````text
> using kernel regression with an inverse-distance weighting. Predating widespread
> interest in kernel regression in machine learning, these authors did not use the
> term kernel, but referred to “Shepard’s method” (Shepard, 1968). Other kernel-
> based approaches to reinforcement learning include those of Ormoneit and Sen
> (2002), Dietterich and Wang (2002), Xu, Xie, Hu, and Lu (2005), Taylor and Parr
> (2009), Barreto, Precup, and Pineau (2011), and Bhat, Farias, and Moallemi
> (2012).
> ````

### Evidence r799

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 263 · book page 241 · b03 · lines 6286–6289 · [[AI Engineer - Attachments/RLbook2020.pdf#page=263|PDF page 263]]

> ````text
> 9.11
> For Emphatic-TD methods, see the bibliographical notes to Section 11.8.
> ````

### Evidence r800

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 263 · book page 241 · b04 · lines 6293–6301 · [[AI Engineer - Attachments/RLbook2020.pdf#page=263|PDF page 263]]

> ````text
> The earliest example we know of in which function approximation methods were
> used for learning value functions was Samuel’s checkers player (1959, 1967). Samuel
> followed Shannon’s (1950) suggestion that a value function did not have to be exact to
> be a useful guide to selecting moves in a game and that it might be approximated by
> a linear combination of features. In addition to linear function approximation, Samuel
> experimented with lookup tables and hierarchical lookup tables called signature tables
> (Griﬃth, 1966, 1974; Page, 1977; Biermann, Fairﬁeld, and Beres, 1982).
> ````

### Evidence r801

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 263 · book page 241 · b05 · lines 6305–6334 · [[AI Engineer - Attachments/RLbook2020.pdf#page=263|PDF page 263]]

> ````text
> At about the same time as Samuel’s work, Bellman and Dreyfus (1959) proposed using
> function approximation methods with DP. (It is tempting to think that Bellman and
> Samuel had some inﬂuence on one another, but we know of no reference to the other in
> the work of either.) There is now a fairly extensive literature on function approximation
> methods and DP, such as multigrid methods and methods using splines and orthogonal
> polynomials (e.g., Bellman and Dreyfus, 1959; Bellman, Kalaba, and Kotkin, 1963; Daniel,
> 1976; Whitt, 1978; Reetz, 1977; Schweitzer and Seidmann, 1985; Chow and Tsitsiklis,
> 1991; Kushner and Dupuis, 1992; Rust, 1996).
> Holland’s (1986) classiﬁer system used a selective feature-match technique to generalize
> evaluation information across state–action pairs. Each classiﬁer matched a subset of states
> having speciﬁed values for a subset of features, with the remaining features having arbitrary
> values (“wild cards”). These subsets were then used in a conventional state-aggregation
> approach to function approximation. Holland’s idea was to use a genetic algorithm
> to evolve a set of classiﬁers that collectively would implement a useful action-value
> function. Holland’s ideas inﬂuenced the early research of the authors on reinforcement
> learning, but we focused on di↵erent approaches to function approximation. As function
> approximators, classiﬁers are limited in several ways. First, they are state-aggregation
> methods, with concomitant limitations in scaling and in representing smooth functions
> eﬃciently. In addition, the matching rules of classiﬁers can implement only aggregation
> boundaries that are parallel to the feature axes. Perhaps the most important limitation of
> conventional classiﬁer systems is that the classiﬁers are learned via the genetic algorithm,
> an evolutionary method. As we discussed in Chapter 1, there is available during learning
> much more detailed information about how to learn than can be used by evolutionary
> methods. This perspective led us to instead adapt supervised learning methods for
> use in reinforcement learning, speciﬁcally gradient-descent and ANN methods. These
> di↵erences between Holland’s approach and ours are not surprising because Holland’s
> ideas were developed during a period when ANNs were generally regarded as being too
> weak in computational power to be useful, whereas our work was at the beginning of
> ````

### Evidence r804

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 264 · book page 242 · b02 · lines 6349–6352 · [[AI Engineer - Attachments/RLbook2020.pdf#page=264|PDF page 264]]

> ````text
> the period that saw widespread questioning of that conventional wisdom. There remain
> many opportunities for combining aspects of these di↵erent approaches.
> ````

### Evidence r805

[[AI Engineer - Raw/Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation|Source note]] · PDF page 264 · book page 242 · b03 · lines 6356–6363 · [[AI Engineer - Attachments/RLbook2020.pdf#page=264|PDF page 264]]

> ````text
> Christensen and Korf (1986) experimented with regression methods for modifying
> coeﬃcients of linear value function approximations in the game of chess. Chapman
> and Kaelbling (1991) and Tan (1991) adapted decision-tree methods for learning value
> functions. Explanation-based learning methods have also been adapted for learning
> value functions, yielding compact representations (Yee, Saxena, Utgo↵, and Barto, 1990;
> Dietterich and Flann, 1995).
> ````

<!-- kg-data
{
  "id": "sutton-barto-rlbook-ch09",
  "raw": "Sutton and Barto — RLbook — CH09 On-policy Prediction with Approximation.md",
  "title": "Sutton and Barto · On-policy Prediction with Approximation (PDF 217–264)",
  "pdf": {
    "path": "AI Engineer - Attachments/RLbook2020.pdf",
    "sha256": "2dd0d71d9ee883fbeb99f9b888c65ac3255fae2512203d11b18e838befffe9a6",
    "first": 217,
    "last": 264
  },
  "source_kind": "book",
  "published": "2018",
  "entities": {
    "rlbook-approximation-prediction": [
      "Sutton and Barto Chapter 9 on approximate prediction",
      "artifact",
      "State-value prediction with supervised-style function approximation and online updates."
    ],
    "value-function-approximation": [
      "Value function approximation",
      "method",
      "Use parameterized or nonparametric generalization to estimate values across states and actions."
    ],
    "value-approximation-objective": [
      "Mean square value error",
      "metric",
      "Mean squared difference between the approximated and true value functions weighted by a state distribution."
    ],
    "rl-on-policy-state-distribution": [
      "On-policy state distribution",
      "concept",
      "Long-run state occupancy in continuing settings or normalized expected state visitation in episodic tasks."
    ],
    "gradient-monte-carlo": [
      "Gradient Monte Carlo prediction",
      "method",
      "Use a sampled return as the target of a gradient update to prediction parameters."
    ],
    "semi-gradient-td": [
      "Semi-gradient TD",
      "method",
      "Obtain the bootstrap target from current weights and differentiate the prediction term only."
    ],
    "linear-rl-value-approximation": [
      "Linear value function approximation",
      "method",
      "Represent the value as a linear combination of features."
    ],
    "rl-state-feature-vector": [
      "RL state feature vector",
      "artifact",
      "Numerical representation of a state consumed by an approximate value function."
    ],
    "rl-state-aggregation": [
      "State aggregation",
      "method",
      "Share one parameter among a group of states with common feature representation."
    ],
    "rl-td-fixed-point": [
      "Linear TD fixed point",
      "concept",
      "Weight vector solving the expected linear semi-gradient TD update equation A w = b."
    ],
    "rl-polynomial-basis": [
      "Polynomial features for linear approximation",
      "method",
      "Use products of state variables raised to selected powers."
    ],
    "rl-fourier-basis": [
      "Fourier basis features",
      "method",
      "Represent states by cosine terms at configured frequencies."
    ],
    "rl-coarse-coding": [
      "Coarse coding",
      "method",
      "Assign overlapping receptive fields so states with shared active features generalize together."
    ],
    "rl-tile-coding": [
      "Tile coding",
      "method",
      "Use multiple overlapping partitions, with one binary active feature per tiling."
    ],
    "rl-radial-basis-functions": [
      "Radial basis function features",
      "method",
      "Use smooth features that decrease with distance from a center."
    ],
    "rl-feature-step-size": [
      "Feature-dependent step size",
      "method",
      "Scale learning rate by feature representation and an estimate of input magnitude or active features."
    ],
    "rl-neural-function-approximation": [
      "Neural value function approximation",
      "method",
      "Use neural networks with learned nonlinear feature representations and gradient-based training."
    ],
    "rl-least-squares-td": [
      "Least-squares TD",
      "method",
      "Estimate the linear TD equation from data and solve for its fixed point rather than incrementing weights by a scalar step size."
    ],
    "rl-memory-based-approximation": [
      "Memory-based function approximation",
      "method",
      "Store training observations and make query-time predictions from nearby cases."
    ],
    "rl-kernel-approximation": [
      "Kernel-based function approximation",
      "method",
      "Use a similarity function to weight how stored examples affect predictions."
    ],
    "rl-interest-and-emphasis": [
      "Interest and emphasis in prediction",
      "concept",
      "Weight updates according to interest and how updates are distributed along trajectories."
    ],
    "rlbook-large-random-walk": [
      "Sutton and Barto 1,000-state random walk",
      "experiment",
      "Illustrates state aggregation, bootstrap horizons and alternative feature bases in approximate prediction."
    ],
    "rlbook-coarse-coding-experiment": [
      "Coarse coding receptive-field comparison",
      "experiment",
      "Fits a one-dimensional square wave using different receptive-field sizes."
    ],
    "rl-semi-gradient-nstep-td": [
      "n-step semi-gradient TD",
      "method",
      "Fits value weights using an n-step prediction target while differentiating only the estimate at the updated state."
    ],
    "rl-on-policy-episode-occupancy": [
      "Episodic state occupancy",
      "metric",
      "Expected visits in one episode, normalized over states to form an on-policy distribution."
    ],
    "rlbook-prediction-exercises": [
      "Function approximation prediction exercises",
      "task",
      "Exercises on linear features, step sizes, and logistic output."
    ],
    "rlbook-prediction-history": [
      "Approximate prediction historical notes",
      "artifact",
      "Attributions for approximate value prediction, features, neural networks, and regression."
    ],
    "rlbook-fourier-polynomial-comparison": [
      "Fourier and polynomial random-walk comparison",
      "experiment",
      "Gradient Monte Carlo comparison of bases on the 1,000-state random walk."
    ],
    "rlbook-emphasis-chain": [
      "Interest and emphasis on a four-state chain",
      "experiment",
      "An example where the prediction objective prioritizes a start state and follows its bootstrap dependencies."
    ]
  },
  "claims": [
    [
      "sutton-barto-rlbook",
      "contains",
      "rlbook-approximation-prediction",
      "description",
      [
        "r11",
        "r13"
      ]
    ],
    [
      "rlbook-approximation-prediction",
      "uses",
      "value-function-approximation",
      "definition",
      [
        "r01",
        "r02",
        "r03",
        "r05",
        "r09",
        "r13",
        "r14",
        "r16",
        "r17",
        "r19",
        "r20",
        "r748",
        "r749"
      ]
    ],
    [
      "value-function-approximation",
      "optimizes",
      "value-approximation-objective",
      "description",
      [
        "r23",
        "r24",
        "r25",
        "r34",
        "r51",
        "r52",
        "r54"
      ]
    ],
    [
      "value-approximation-objective",
      "uses",
      "rl-on-policy-state-distribution",
      "definition",
      [
        "r25",
        "r51",
        "r147"
      ]
    ],
    [
      "value-approximation-objective",
      "has_value",
      {
        "value": "VE(w) = Σ_s μ(s)[vπ(s) − v̂(s,w)]²",
        "datatype": "math"
      },
      "definition",
      [
        "r25",
        "r34"
      ],
      {
        "scope": "Prediction objective for chosen μ; the authors discuss when it is useful for policy improvement."
      }
    ],
    [
      "gradient-monte-carlo",
      "applies",
      "monte-carlo-rl",
      "description",
      [
        "r62",
        "r63",
        "r74",
        "r89",
        "r95",
        "r96"
      ]
    ],
    [
      "semi-gradient-td",
      "subtype_of",
      "temporal-difference-learning",
      "definition",
      [
        "r56",
        "r113",
        "r115",
        "r751"
      ]
    ],
    [
      "semi-gradient-td",
      "has_value",
      {
        "value": "w ← w + α[U − v̂(s,w)]∇_w v̂(s,w)",
        "datatype": "math"
      },
      "definition",
      [
        "r74",
        "r89",
        "r113",
        "r115"
      ],
      {
        "condition": "Semi-gradient when U uses an estimated value based on the same weights."
      }
    ],
    [
      "linear-rl-value-approximation",
      "uses",
      "rl-state-feature-vector",
      "definition",
      [
        "r148",
        "r149",
        "r158"
      ]
    ],
    [
      "linear-rl-value-approximation",
      "has_value",
      {
        "value": "v̂(s,w) = wᵀx(s)",
        "datatype": "math"
      },
      "definition",
      [
        "r149",
        "r158"
      ]
    ],
    [
      "rl-state-aggregation",
      "subtype_of",
      "linear-rl-value-approximation",
      "definition",
      [
        "r125",
        "r126",
        "r128",
        "r145",
        "r146",
        "r260"
      ]
    ],
    [
      "rlbook-large-random-walk",
      "evaluates",
      "rl-state-aggregation",
      "illustration",
      [
        "r145",
        "r146",
        "r260",
        "r288"
      ]
    ],
    [
      "semi-gradient-td",
      "has_outcome",
      "rl-td-fixed-point",
      "description",
      [
        "r167",
        "r168",
        "r200",
        "r205",
        "r244",
        "r245",
        "r250",
        "r258",
        "r259"
      ],
      {
        "scope": "Linear on-policy TD(0) with its regularity conditions. The required state-update distribution matters."
      }
    ],
    [
      "rl-td-fixed-point",
      "has_value",
      {
        "value": "w_TD = A⁻¹b when A is invertible",
        "datatype": "math"
      },
      "definition",
      [
        "r200",
        "r205"
      ]
    ],
    [
      "semi-gradient-td",
      "uses",
      "rl-n-step-return",
      "description",
      [
        "r291",
        "r292",
        "r294"
      ]
    ],
    [
      "linear-rl-value-approximation",
      "uses",
      "rl-polynomial-basis",
      "description",
      [
        "r306",
        "r307",
        "r308",
        "r310",
        "r317",
        "r318",
        "r322"
      ]
    ],
    [
      "linear-rl-value-approximation",
      "uses",
      "rl-fourier-basis",
      "description",
      [
        "r333",
        "r334",
        "r335",
        "r383",
        "r395",
        "r398",
        "r435",
        "r443",
        "r444"
      ]
    ],
    [
      "rlbook-large-random-walk",
      "compares",
      "rl-fourier-basis",
      "reported",
      [
        "r445",
        "r455"
      ]
    ],
    [
      "rlbook-large-random-walk",
      "compares",
      "rl-polynomial-basis",
      "reported",
      [
        "r445",
        "r455"
      ]
    ],
    [
      "rl-coarse-coding",
      "uses",
      "rl-state-feature-vector",
      "definition",
      [
        "r461",
        "r463",
        "r465",
        "r468",
        "r471",
        "r472",
        "r473",
        "r490"
      ]
    ],
    [
      "rl-tile-coding",
      "subtype_of",
      "rl-coarse-coding",
      "definition",
      [
        "r494",
        "r495",
        "r496",
        "r505",
        "r522",
        "r524",
        "r525",
        "r534",
        "r538",
        "r540",
        "r543",
        "r544",
        "r546",
        "r547",
        "r550",
        "r551",
        "r553"
      ]
    ],
    [
      "rl-radial-basis-functions",
      "uses",
      "rl-state-feature-vector",
      "definition",
      [
        "r568",
        "r571",
        "r572"
      ]
    ],
    [
      "rl-feature-step-size",
      "applies",
      "linear-rl-value-approximation",
      "description",
      [
        "r573",
        "r574",
        "r580",
        "r587"
      ]
    ],
    [
      "rl-neural-function-approximation",
      "subtype_of",
      "value-function-approximation",
      "description",
      [
        "r598",
        "r603",
        "r605",
        "r606",
        "r607",
        "r610",
        "r611",
        "r612",
        "r617",
        "r618",
        "r619",
        "r625",
        "r626",
        "r627",
        "r628",
        "r629",
        "r632",
        "r633",
        "r634"
      ]
    ],
    [
      "rl-least-squares-td",
      "optimizes",
      "rl-td-fixed-point",
      "description",
      [
        "r635",
        "r655",
        "r658",
        "r659"
      ],
      {
        "tradeoff": "More data-efficient use of samples with higher per-step calculation cost."
      }
    ],
    [
      "rl-memory-based-approximation",
      "subtype_of",
      "value-function-approximation",
      "description",
      [
        "r691",
        "r692",
        "r693",
        "r694",
        "r697",
        "r698",
        "r699",
        "r704",
        "r705"
      ]
    ],
    [
      "rl-kernel-approximation",
      "subtype_of",
      "rl-memory-based-approximation",
      "description",
      [
        "r706",
        "r707",
        "r716",
        "r717",
        "r718"
      ]
    ],
    [
      "rl-interest-and-emphasis",
      "modifies",
      "value-approximation-objective",
      "description",
      [
        "r725",
        "r726",
        "r727",
        "r728",
        "r735",
        "r736",
        "r742",
        "r743",
        "r744"
      ],
      {
        "effect": "Change how experience contributes to prediction, not the actual trajectories generated by the behavior."
      }
    ],
    [
      "rlbook-approximation-prediction",
      "contains",
      "rlbook-coarse-coding-experiment",
      "illustration",
      [
        "r473"
      ]
    ],
    [
      "rlbook-coarse-coding-experiment",
      "evaluates",
      "rl-coarse-coding",
      "observation",
      [
        "r473"
      ],
      {
        "dependent_variable": "Learned fit to a one-dimensional square wave",
        "independent_variable": "Receptive-field size"
      }
    ],
    [
      "rl-on-policy-state-distribution",
      "uses",
      "rl-on-policy-episode-occupancy",
      "definition",
      [
        "r37",
        "r45",
        "r48"
      ],
      {
        "source": "Initial state distribution plus incoming transition flows",
        "discounting": "Treat γ as survival probability when shaping the discounted occupancy."
      }
    ],
    [
      "gradient-monte-carlo",
      "uses",
      "rl-return",
      "definition",
      [
        "r57",
        "r58",
        "r84",
        "r85",
        "r86",
        "r97",
        "r98",
        "r100"
      ],
      {
        "target": "An unbiased noisy sample of vπ, with updates taking small steps toward fitting the overall distribution rather than fully fitting one sample."
      }
    ],
    [
      "semi-gradient-td",
      "uses",
      "td-bootstrap",
      "description",
      [
        "r108",
        "r109",
        "r110",
        "r169"
      ],
      {
        "limitation": "The target depends on current weights, but the update omits its derivative. Linear on-policy convergence is a separate result from true SGD."
      }
    ],
    [
      "rl-semi-gradient-nstep-td",
      "uses",
      "rl-n-step-return",
      "definition",
      [
        "r296"
      ]
    ],
    [
      "rl-semi-gradient-nstep-td",
      "subtype_of",
      "semi-gradient-td",
      "definition",
      [
        "r296"
      ]
    ],
    [
      "rl-polynomial-basis",
      "uses",
      "rl-state-feature-vector",
      "illustration",
      [
        "r311",
        "r312",
        "r313",
        "r323"
      ],
      {
        "example": "(1, s₁, s₂, s₁s₂) includes an intercept and a pairwise interaction",
        "cost": "The number of features grows exponentially in state dimension for the full fixed per-dimension degree family."
      }
    ],
    [
      "rl-fourier-basis",
      "uses",
      "rl-state-feature-vector",
      "definition",
      [
        "r329",
        "r330",
        "r385",
        "r436"
      ],
      {
        "domain": "Normalize state coordinates to [0,1]. A multivariate cosine feature is associated with an integer coefficient vector."
      }
    ],
    [
      "rlbook-coarse-coding-experiment",
      "has_outcome",
      "rl-state-generalization",
      "observation",
      [
        "r466",
        "r474",
        "r475"
      ],
      {
        "finding": "Wide receptive fields produced wider generalization early in learning; same feature density across the three interval sizes."
      }
    ],
    [
      "rl-tile-coding",
      "supports",
      "rl-state-generalization",
      "description",
      [
        "r506",
        "r507",
        "r526"
      ],
      {
        "mechanism": "Each offset tiling contributes one active feature. Generalization depends on tiles shared and can vary with offsets."
      }
    ],
    [
      "rl-radial-basis-functions",
      "subtype_of",
      "rl-coarse-coding",
      "description",
      [
        "r557",
        "r564"
      ],
      {
        "generalization": "Continuous activation in [0,1], often Gaussian in distance to a feature center."
      }
    ],
    [
      "rl-feature-step-size",
      "uses",
      "rl-tile-coding",
      "illustration",
      [
        "r575",
        "r576",
        "r577",
        "r589",
        "r592"
      ],
      {
        "example": "56 independent stripe tilings and 42 pairwise tilings give 98 active features. A target time constant of about 10 examples motivates α approximately 1/(10×98)."
      }
    ],
    [
      "td-gammon",
      "uses",
      "rl-neural-function-approximation",
      "reported",
      [
        "r784",
        "r785",
        "r786",
        "r787"
      ],
      {
        "implementation": "Multilayer neural network and TD(λ)."
      }
    ],
    [
      "value-function-approximation",
      "has_value",
      {
        "value": "Large state spaces require the learned estimate to generalize from visited states. A shared parameter vector can approximate a value function and couple estimates across states, introducing an approximation and stability problem even when the task dynamics remain unchanged.",
        "datatype": "text"
      },
      "description",
      [
        "r02",
        "r03",
        "r04",
        "r05",
        "r06",
        "r09",
        "r13",
        "r14",
        "r17",
        "r18",
        "r19",
        "r20"
      ],
      {
        "section": "Part II introduction and 9.1"
      }
    ],
    [
      "value-approximation-objective",
      "has_value",
      {
        "value": "VE(w) = Σₛ μ(s)[vπ(s)−v̂(s,w)]², μ(s)≥0, Σₛμ(s)=1",
        "datatype": "math"
      },
      "definition",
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
        "r36"
      ],
      {
        "equation": "9.1",
        "meaning": "Weights encode state importance. Root VE is in units of the value estimate."
      }
    ],
    [
      "rl-on-policy-episode-occupancy",
      "has_value",
      {
        "value": "η(s)=h(s)+Σₛ̄η(s̄)Σₐπ(a∣s̄)p(s∣s̄,a); μ(s)=η(s)/Σₛ′η(s′)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r49"
      ],
      {
        "equations": "9.2–9.3",
        "definitions": "h is the start distribution and η is expected visits per episode.",
        "discount": "Multiply the inflow term by γ to treat discount as termination."
      }
    ],
    [
      "rl-on-policy-state-distribution",
      "has_value",
      {
        "value": "Use stationary occupancy in continuing tasks and normalized expected visits in episodic tasks. Discounting can recast occupancy with stochastic termination. Mean squared value error specifies the ideal global minimum, though many methods guarantee only a local optimum or a bounded error.",
        "datatype": "text"
      },
      "description",
      [
        "r51",
        "r52",
        "r53",
        "r54",
        "r55",
        "r60"
      ],
      {
        "section": "9.2"
      }
    ],
    [
      "value-function-approximation",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ−(α/2)∇[vπ(Sₜ)−v̂(Sₜ,wₜ)]²=wₜ+α[vπ(Sₜ)−v̂(Sₜ,wₜ)]∇v̂(Sₜ,wₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r57",
        "r58",
        "r59",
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
        "r87"
      ],
      {
        "equations": "9.4–9.6",
        "notation": "The gradient is the column vector of partial derivatives by parameter."
      }
    ],
    [
      "gradient-monte-carlo",
      "has_value",
      {
        "value": "w ← w+α[Gₜ−v̂(Sₜ,w)]∇v̂(Sₜ,w)",
        "datatype": "math"
      },
      "definition",
      [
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
        "r111"
      ],
      {
        "equation": "9.7",
        "listing": "Gradient Monte Carlo",
        "condition": "Episode return is unbiased for the value and supports the SGD convergence argument."
      }
    ],
    [
      "semi-gradient-td",
      "has_value",
      {
        "value": "A bootstrapped target also depends on weights. Differentiate only the current estimate and treat the target as fixed. The tabular-style TD loop uses the sampled reward and successor, with terminal estimate zero, for continual online learning.",
        "datatype": "text"
      },
      "description",
      [
        "r108",
        "r109",
        "r110",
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
        "r129"
      ],
      {
        "listing": "Semi-gradient TD(0)"
      }
    ],
    [
      "rlbook-large-random-walk",
      "has_value",
      {
        "value": "The 1,000-state walk starts at 500 and samples uniformly from offsets −100 through −1 and +1 through +100. Offsets crossing an edge terminate with reward −1 on the left and +1 on the right. Other rewards are zero. Gradient Monte Carlo with ten groups of 100 states learns a constant within each group after 100,000 episodes at α=.00002. The start receives 1.37% of visits and either extreme roughly .0147%, so occupancy pulls edge-group estimates toward their more frequently visited members.",
        "datatype": "text"
      },
      "illustration",
      [
        "r126",
        "r127",
        "r128",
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
        "r150"
      ],
      {
        "example": "9.1",
        "figure": "9.1"
      }
    ],
    [
      "linear-rl-value-approximation",
      "has_value",
      {
        "value": "v̂(s,w)=wᵀx(s)=Σᵢwᵢxᵢ(s); ∇v̂(s,w)=x(s); wₜ₊₁=wₜ+α[Uₜ−v̂(Sₜ,wₜ)]x(Sₜ)",
        "datatype": "math"
      },
      "definition",
      [
        "r149",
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
        "r168"
      ],
      {
        "equation": "9.8 and linear SGD",
        "property": "A linear model has a quadratic prediction loss, and any local minimum is global."
      }
    ],
    [
      "rl-td-fixed-point",
      "has_value",
      {
        "value": "wₜ₊₁=wₜ+α[Rₜ₊₁+γwₜᵀxₜ₊₁−wₜᵀxₜ]xₜ; E[wₜ₊₁∣wₜ]=wₜ+α(b−Awₜ); b=E[Rₜ₊₁xₜ], A=E[xₜ(xₜ−γxₜ₊₁)ᵀ], w_TD=A⁻¹b",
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
        "equations": "9.9–9.12"
      }
    ],
    [
      "rl-td-fixed-point",
      "has_value",
      {
        "value": "E[wₜ₊₁∣wₜ]=(I−αA)wₜ+αb; A=XᵀD(I−γP)X; 1ᵀD(I−γP)=(1−γ)μᵀ",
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
        "r239",
        "r240",
        "r241",
        "r242",
        "r244",
        "r245",
        "r246",
        "r247",
        "r248",
        "r249",
        "r250",
        "r254"
      ],
      {
        "equation": "9.13 and convergence proof",
        "condition": "Continuing on-policy discounted case with full-column-rank features and strictly positive stationary weights.",
        "reason": "Positive column and row sums with nonpositive off-diagonals give positive definiteness. Probability-one convergence also requires step-size and technical conditions."
      }
    ],
    [
      "rl-td-fixed-point",
      "has_value",
      {
        "value": "VE(w_TD) ≤ min_w VE(w)/(1−γ)",
        "datatype": "math"
      },
      "definition",
      [
        "r251",
        "r252",
        "r253",
        "r256",
        "r257",
        "r258",
        "r259"
      ],
      {
        "equation": "9.14",
        "condition": "Continuing on-policy linear TD. Other standard settings use related bounds.",
        "tradeoff": "Bootstrapping reduces variance but the error factor can be large as γ approaches 1."
      }
    ],
    [
      "rlbook-large-random-walk",
      "has_value",
      {
        "value": "Figure 9.2 shows the limiting one-step TD values are farther from the truth than the gradient Monte Carlo approximation with the same aggregate features. A separate comparison uses 20 groups of 50, 100 runs and the first ten episodes. Intermediate return lengths give the best early RMS error.",
        "datatype": "text"
      },
      "illustration",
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
        "r291"
      ],
      {
        "example": "9.2",
        "figure": "9.2"
      }
    ],
    [
      "rl-semi-gradient-nstep-td",
      "has_value",
      {
        "value": "wₜ₊ₙ=wₜ₊ₙ₋₁+α[Gₜ:ₜ₊ₙ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁); Gₜ:ₜ₊ₙ=Σᵢ₌₁ⁿγ^{i−1}Rₜ₊ᵢ+γⁿv̂(Sₜ₊ₙ,wₜ₊ₙ₋₁)",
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
        "r304"
      ],
      {
        "equations": "9.15–9.16",
        "listing": "n-step semi-gradient TD",
        "terminal": "When the episode ends within n steps, use the complete return."
      }
    ],
    [
      "rlbook-prediction-exercises",
      "has_value",
      {
        "value": "Show that tabular methods are a linear special case with one feature per state. Explain the polynomial basis size and derive the coefficient vectors for the second-order two-dimensional basis.",
        "datatype": "text"
      },
      "description",
      [
        "r302",
        "r303",
        "r324",
        "r325",
        "r326",
        "r327"
      ],
      {
        "exercises": "9.1–9.3"
      }
    ],
    [
      "rl-polynomial-basis",
      "has_value",
      {
        "value": "xᵢ(s)=∏ⱼ₌₁ᵏsⱼ^{cᵢⱼ}, cᵢⱼ∈{0,…,n}, with (n+1)ᵏ combinations",
        "datatype": "math"
      },
      "definition",
      [
        "r307",
        "r308",
        "r310",
        "r311",
        "r312",
        "r313",
        "r314",
        "r317",
        "r318",
        "r319",
        "r320",
        "r321",
        "r322",
        "r323",
        "r331"
      ],
      {
        "equation": "9.17",
        "examples": "Constant, single-variable powers, and cross terms model different interactions."
      }
    ],
    [
      "rl-fourier-basis",
      "has_value",
      {
        "value": "xᵢ(s)=cos(iπs) in one dimension; xᵢ(s)=cos(πsᵀcᵢ) for s∈[0,1]ᵏ, cᵢⱼ∈{0,…,n}",
        "datatype": "math"
      },
      "definition",
      [
        "r329",
        "r330",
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
        "r427",
        "r428",
        "r429",
        "r430",
        "r431",
        "r432",
        "r433",
        "r434",
        "r435",
        "r441"
      ],
      {
        "equation": "9.18",
        "figures": "9.3–9.4",
        "meaning": "Coefficient vectors set the frequencies and interactions. A cosine expansion uses an even extension."
      }
    ],
    [
      "rl-fourier-basis",
      "has_value",
      {
        "value": "αᵢ=α/‖cᵢ‖₂ for nonzero cᵢ, and αᵢ=α for cᵢ=0",
        "datatype": "math"
      },
      "definition",
      [
        "r436",
        "r437",
        "r438",
        "r439",
        "r440",
        "r443",
        "r444"
      ],
      {
        "condition": "Per-feature step-size scaling",
        "limitations": "Global support, ringing around discontinuities, and exponential growth in feature count."
      }
    ],
    [
      "rlbook-fourier-polynomial-comparison",
      "compares",
      "rl-fourier-basis",
      "illustration",
      [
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
        "r457"
      ],
      {
        "figure": "9.5"
      }
    ],
    [
      "rlbook-fourier-polynomial-comparison",
      "compares",
      "rl-polynomial-basis",
      "illustration",
      [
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
        "r457"
      ],
      {
        "figure": "9.5"
      }
    ],
    [
      "rlbook-fourier-polynomial-comparison",
      "has_value",
      {
        "value": "Gradient Monte Carlo compares orders 5, 10 and 20 across 30 runs on the 1,000-state walk. Step sizes are .0001 for polynomial and .00005 for Fourier features. The plotted Fourier curves attain smaller root VE.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r457"
      ],
      {
        "figure": "9.5"
      }
    ],
    [
      "rl-coarse-coding",
      "has_value",
      {
        "value": "A binary feature indicates membership in a receptive field. Shared active features determine which nearby values move together after a gradient update. The size and shape control initial generalization, and feature density determines available resolution.",
        "datatype": "text"
      },
      "description",
      [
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
        "r471",
        "r472"
      ],
      {
        "figures": "9.6–9.7"
      }
    ],
    [
      "rlbook-coarse-coding-experiment",
      "has_value",
      {
        "value": "Approximate a square wave with narrow, medium and broad interval features at equal densities of about 50. Sampling x uniformly and taking α=.2/n for n active features produces noticeably different curves at 10 examples and much more similar fits after 10,240.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r491"
      ],
      {
        "example": "9.3",
        "figure": "9.8"
      }
    ],
    [
      "rl-tile-coding",
      "has_value",
      {
        "value": "Each tiling partitions the state space and contributes exactly one active tile. Figure 9.9 shows a two-dimensional point represented by four active features from four tilings. Only active weights need to be stored or summed during evaluation and update.",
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
        "r505",
        "r506",
        "r507",
        "r508",
        "r523",
        "r524",
        "r525",
        "r526"
      ],
      {
        "figure": "9.9",
        "step_size": "Scale by the reciprocal of the number of active tiles."
      }
    ],
    [
      "rl-tile-coding",
      "has_value",
      {
        "value": "In Figure 9.10, 50 offset tilings reduce root VE faster than a single tiling on the random walk. In Figure 9.11 uniform offsets produce directional artifacts, whereas asymmetric offsets yield more homogeneous generalization. For n tilings of width w, the offset unit is w/n.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r527",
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
        "figures": "9.10–9.11"
      }
    ],
    [
      "rl-tile-coding",
      "has_value",
      {
        "value": "Use irregular tiles or stripes when prior information suggests anisotropy or varying resolution. Include separate low-dimensional tilings to limit feature growth. Hash tile indices to share finite memory, trading capacity against unintended collisions.",
        "datatype": "text"
      },
      "description",
      [
        "r543",
        "r544",
        "r545",
        "r546",
        "r547",
        "r548",
        "r550",
        "r551",
        "r552",
        "r553"
      ],
      {
        "figure": "9.12",
        "implementation": "Tile geometry, subsets of dimensions, and hashing"
      }
    ],
    [
      "rlbook-prediction-exercises",
      "has_value",
      {
        "value": "Choose feature shapes when it is unknown which dimension matters and interactions are expected to be weak.",
        "datatype": "text"
      },
      "description",
      [
        "r554",
        "r555"
      ],
      {
        "exercise": "9.4"
      }
    ],
    [
      "rl-radial-basis-functions",
      "has_value",
      {
        "value": "xᵢ(s)=exp(−‖s−cᵢ‖²/(2σᵢ²))",
        "datatype": "math"
      },
      "definition",
      [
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
        "r571",
        "r572"
      ],
      {
        "figure": "9.13",
        "meaning": "Centers cᵢ and widths σᵢ set graded receptive fields. Fixing them gives a model linear in the output weights."
      }
    ],
    [
      "rl-feature-step-size",
      "has_value",
      {
        "value": "α≈[τ E(xᵀx)]⁻¹",
        "datatype": "math"
      },
      "definition",
      [
        "r574",
        "r575",
        "r576",
        "r577",
        "r578",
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
        "equation": "9.19",
        "meaning": "τ is the intended number of comparable examples for substantial learning.",
        "condition": "Features have similar lengths."
      }
    ],
    [
      "rlbook-prediction-exercises",
      "has_value",
      {
        "value": "Choose α for 98 active tiles and roughly ten presentations per comparable feature vector. Prove the τ=1 rule removes the instantaneous linear prediction error in one update when the feature norm equals its expectation.",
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
        "r597"
      ],
      {
        "exercises": "9.5–9.6"
      }
    ],
    [
      "rl-neural-function-approximation",
      "has_value",
      {
        "value": "The feedforward diagram has four inputs, two hidden layers, and two outputs. Units apply nonlinear activation to a weighted input sum. The text gives logistic, rectifier, and threshold examples, and distinguishes universal approximation with a sufficiently wide hidden layer from hierarchical representations learned with depth.",
        "datatype": "text"
      },
      "description",
      [
        "r599",
        "r600",
        "r603",
        "r604",
        "r605",
        "r606",
        "r607",
        "r608",
        "r610"
      ],
      {
        "figure": "9.14"
      }
    ],
    [
      "rl-neural-function-approximation",
      "has_value",
      {
        "value": "Backpropagation propagates derivatives from outputs to earlier layers. Depth can make optimization harder even as it increases representational capacity. The chapter discusses validation and overfitting, dropout’s random training masks and retention-probability inference scaling, unsupervised layerwise pretraining, and batch normalization of activations.",
        "datatype": "text"
      },
      "description",
      [
        "r611",
        "r612",
        "r613",
        "r616",
        "r617",
        "r618",
        "r619",
        "r620",
        "r621",
        "r622"
      ],
      {
        "section": "9.7 neural-network training"
      }
    ],
    [
      "rl-neural-function-approximation",
      "has_value",
      {
        "value": "Residual connections add a block’s input to its learned output. The pictured convolutional character recognizer alternates convolution and subsampling, then uses fully connected layers. Feature maps have spatially shifted receptive fields with shared weights. Subsampling reduces spatial resolution and sensitivity to small translations.",
        "datatype": "text"
      },
      "description",
      [
        "r625",
        "r626",
        "r627",
        "r628",
        "r629",
        "r630",
        "r632",
        "r633",
        "r634"
      ],
      {
        "figure": "9.15"
      }
    ],
    [
      "rl-least-squares-td",
      "has_value",
      {
        "value": "Âₜ=εI+Σₖ₌₀^{t−1}xₖ(xₖ−γxₖ₊₁)ᵀ; b̂ₜ=Σₖ₌₀^{t−1}Rₖ₊₁xₖ; wₜ=Âₜ⁻¹b̂ₜ",
        "datatype": "math"
      },
      "definition",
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
        "r655",
        "r656",
        "r657",
        "r658",
        "r659"
      ],
      {
        "equations": "9.20–9.21",
        "meaning": "Estimate the TD fixed point directly from the empirical transition sums."
      }
    ],
    [
      "rl-least-squares-td",
      "has_value",
      {
        "value": "Given H=Âₜ₋₁⁻¹, x=xₜ₋₁ and y=xₜ₋₁−γxₜ, update H←H−(Hx yᵀH)/(1+yᵀHx).",
        "datatype": "math"
      },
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
        "r672",
        "r673",
        "r674",
        "r675",
        "r677",
        "r678",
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
        "r695"
      ],
      {
        "equation": "9.22",
        "listing": "LSTD",
        "cost": "O(d²) incrementally vs O(d³) for a fresh inverse and O(d) for linear semi-gradient TD."
      }
    ],
    [
      "rl-memory-based-approximation",
      "has_value",
      {
        "value": "Store examples and retrieve relevant neighbors at query time. Nearest-neighbor prediction, locally weighted averaging, and locally weighted regression use increasing local structure. The memory cost follows the number and dimensions of remembered examples, while query costs depend on neighborhood search and the local fit.",
        "datatype": "text"
      },
      "description",
      [
        "r692",
        "r693",
        "r694",
        "r697",
        "r698",
        "r699",
        "r700",
        "r701",
        "r704",
        "r705"
      ],
      {
        "section": "9.9"
      }
    ],
    [
      "rl-kernel-approximation",
      "has_value",
      {
        "value": "v̂(s,D)=Σₛ′∈D k(s,s′)g(s′); k(s,s′)=x(s)ᵀx(s′) for an inner-product kernel",
        "datatype": "math"
      },
      "definition",
      [
        "r707",
        "r708",
        "r709",
        "r710",
        "r711",
        "r712",
        "r713",
        "r716",
        "r717",
        "r718",
        "r719",
        "r720",
        "r721",
        "r722"
      ],
      {
        "equations": "9.23–9.24",
        "notes": "The kernel measures relevance, with normalized weights for a local average. Kernel evaluation may avoid explicitly computing a high-dimensional feature vector."
      }
    ],
    [
      "rl-interest-and-emphasis",
      "has_value",
      {
        "value": "wₜ₊ₙ=wₜ₊ₙ₋₁+αMₜ[Gₜ:ₜ₊ₙ−v̂(Sₜ,wₜ₊ₙ₋₁)]∇v̂(Sₜ,wₜ₊ₙ₋₁); Mₜ=Iₜ+γⁿMₜ₋ₙ",
        "datatype": "math"
      },
      "definition",
      [
        "r726",
        "r727",
        "r728",
        "r729",
        "r730",
        "r731",
        "r732",
        "r733"
      ],
      {
        "equations": "9.25–9.26",
        "initialization": "Mₜ=0 for t<0. For Monte Carlo the emphasis reduces to immediate interest Iₜ."
      }
    ],
    [
      "rlbook-emphasis-chain",
      "uses",
      "rl-interest-and-emphasis",
      "illustration",
      [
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
        "r745"
      ],
      {
        "example": "9.4"
      }
    ],
    [
      "rlbook-emphasis-chain",
      "has_value",
      {
        "value": "Four states of values 4,3,2,1 share weights in consecutive pairs. Ordinary gradient MC and two-step TD yield (3.5,1.5). Emphasized MC fits the first state at 4 and leaves the second weight untouched. Emphasized two-step TD yields (4,2) by emphasizing the first state and its bootstrap successor.",
        "datatype": "text"
      },
      "illustration",
      [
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
        "r745"
      ],
      {
        "example": "9.4",
        "interest_vector": "[1,0,0,0]"
      }
    ],
    [
      "rlbook-approximation-prediction",
      "has_value",
      {
        "value": "The summary links generalization to supervised learning targets and explains the distinction between the SGD loss and semi-gradient bootstrapping. On-policy linear n-step methods converge under standard conditions. Larger n tightens the asymptotic approximation bound but can worsen early learning speed.",
        "datatype": "text"
      },
      "description",
      [
        "r748",
        "r749",
        "r750",
        "r751",
        "r752",
        "r753",
        "r754",
        "r755"
      ],
      {
        "section": "9.12 summary"
      }
    ],
    [
      "rlbook-prediction-exercises",
      "has_value",
      {
        "value": "Expand the logistic value unit's gradient update in coordinates and derive the analogous cross-entropy update, as for win probabilities in terminal games.",
        "datatype": "text"
      },
      "description",
      [
        "r757",
        "r758",
        "r759",
        "r760",
        "r769"
      ],
      {
        "exercises": "9.7–9.8"
      }
    ],
    [
      "rlbook-prediction-history",
      "has_value",
      {
        "value": "The notes cite Widrow–Hoff for LMS, Michie–Chambers for early aggregation, and Sutton and subsequent authors for linear TD convergence. They also attribute the random-walk examples, Fourier features, coarse coding, CMAC/tile coding, RBFs, and step-size adaptation methods.",
        "datatype": "text"
      },
      "reported",
      [
        "r762",
        "r763",
        "r764",
        "r765",
        "r766",
        "r767",
        "r768",
        "r771",
        "r772",
        "r773",
        "r774",
        "r775",
        "r776",
        "r777",
        "r778",
        "r779"
      ],
      {
        "record": "Sections 9.3–9.6 bibliography"
      }
    ],
    [
      "rlbook-prediction-history",
      "has_value",
      {
        "value": "The neural-network notes trace threshold units, Perceptron, ADALINE, backpropagation, and deep representation learning, including connections to Samuel’s checkers, TD-Gammon and later convolutional RL systems.",
        "datatype": "text"
      },
      "reported",
      [
        "r780",
        "r783",
        "r784",
        "r785",
        "r786",
        "r787",
        "r790"
      ],
      {
        "record": "Section 9.7 bibliography"
      }
    ],
    [
      "rlbook-prediction-history",
      "has_value",
      {
        "value": "The bibliography credits Bradtke and Barto with LSTD and Sherman–Morrison with the rank-one inverse formula. It discusses locally weighted regression, nearest-neighbor k-d trees, potential functions, Shepard interpolation, and emphatic TD.",
        "datatype": "text"
      },
      "reported",
      [
        "r791",
        "r792",
        "r793",
        "r794",
        "r795",
        "r798",
        "r799"
      ],
      {
        "record": "Sections 9.8–9.11 bibliography"
      }
    ],
    [
      "rlbook-prediction-history",
      "has_value",
      {
        "value": "Samuel’s checkers player and Bellman and Dreyfus’s approximate dynamic programming are early uses of approximate value functions. Later work explored linear regression, tree induction and explanation-based learning.",
        "datatype": "text"
      },
      "reported",
      [
        "r800",
        "r801",
        "r804",
        "r805"
      ],
      {
        "record": "Early value-approximation systems"
      }
    ],
    [
      "rlbook-approximation-prediction",
      "contains",
      "rlbook-prediction-exercises",
      "description",
      [
        "r302",
        "r757"
      ],
      {}
    ],
    [
      "rlbook-fourier-polynomial-comparison",
      "uses",
      "rlbook-large-random-walk",
      "description",
      [
        "r445",
        "r455"
      ],
      {}
    ],
    [
      "rlbook-emphasis-chain",
      "compares",
      "gradient-monte-carlo",
      "description",
      [
        "r743"
      ],
      {}
    ],
    [
      "rlbook-emphasis-chain",
      "compares",
      "rl-semi-gradient-nstep-td",
      "description",
      [
        "r744"
      ],
      {}
    ],
    [
      "rl-least-squares-td",
      "produces",
      "rl-td-fixed-point",
      "description",
      [
        "r637",
        "r645"
      ],
      {}
    ]
  ],
  "dispositions": {
    "r07": [
      "navigation",
      "The black rule is part of the Part II title-page layout."
    ],
    "r08": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r10": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r12": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r15": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r21": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r22": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r50": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r61": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r88": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r112": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r130": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r151": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r188": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r243": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r255": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r290": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r305": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r309": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r315": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r316": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r328": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r332": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r394": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r442": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r458": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r459": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r470": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r492": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r493": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r509": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r528": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r542": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r549": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r556": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r570": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r579": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r601": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r602": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r609": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r614": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r615": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r623": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r624": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r631": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r653": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r654": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r676": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r696": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r702": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r703": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r714": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r715": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r723": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r724": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r734": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r746": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r747": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r756": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r761": [
      "navigation",
      "Part, chapter, or section heading."
    ],
    "r770": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r781": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r782": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r788": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r789": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r796": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r797": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r802": [
      "metadata",
      "The PDF vector graphics contain only the running-header rule."
    ],
    "r803": [
      "navigation",
      "Running heading or folio retained at its original page."
    ],
    "r806": [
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
  "raw_sha256": "e78a9d1cac8c63bf95e3b9ed87d6db7ae0d9bc905329487d06d30f8fd002dbad",
  "summary_sha256": "568988f337c9620c4cc7cc7148848b65e1f0267e049bbf18a27197f0edc45b83"
}
-->
