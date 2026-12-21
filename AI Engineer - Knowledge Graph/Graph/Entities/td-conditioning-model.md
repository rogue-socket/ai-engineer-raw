---
type: kg-entity
kg_id: td-conditioning-model
entity_kind: model
aliases: ["TD model of classical conditioning"]
tags: ["kg/model", "topic/learning-psychology"]
---
# TD model of classical conditioning

A within-trial model using TD prediction, eligibility traces and a representation of stimulus timing.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/higher-order-conditioning|Higher-order conditioning]] · description · mechanism = A predicted future value can act as a target for an earlier stimulus through bootstrapping. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-21f443f8148a|Sutton and Barto · Psychology (PDF 361–398)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/rescorla-wagner-model|Rescorla–Wagner model]] · description · difference = Within-trial order can reverse blocking when the added stimulus becomes an earlier predictor. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-134a7bda338b|Sutton and Barto · Psychology (PDF 361–398)]]
- **has value** Sutton and Barto 1981, 1987 and 1990 · reported · scope = Early temporal primacy and LMS connections, revisions after the TD algorithm, neural modeling and later comparisons of microstimuli and other representations. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-03e3a716c03a|Sutton and Barto · Psychology (PDF 361–398)]]
- **has value** δₜ=Rₜ₊₁+γv̂(Sₜ₊₁,wₜ)−v̂(Sₜ,wₜ); zₜ=γλzₜ₋₁+x(Sₜ); wₜ₊₁=wₜ+αδₜzₜ · definition · equations = 14.4–14.6 · time = One step within a conditioning trial · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-4317b8274bd5|Sutton and Barto · Psychology (PDF 361–398)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-forward-backward-views|Forward and backward views of learning updates]] · description · scope = The proposed normative account targets long-run predictions subject to representation limits. Additional detail may require model-based elements or adaptive stimulus representations. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-4a812de37a06|Sutton and Barto · Psychology (PDF 361–398)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-interstimulus-interval|Interstimulus interval in conditioning]] · description · finding = Associations typically peak at a positive onset interval and weaken for very long intervals; the modeled curve depends on parameters and representation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-61690e969975|Sutton and Barto · Psychology (PDF 361–398)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-accumulating-trace|Accumulating trace]] · definition · scope = Within-trial linear prediction. The target may describe an unconditioned stimulus without serving as reward for improvement of a policy. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-f41a382086e8|Sutton and Barto · Psychology (PDF 361–398)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-state-feature-vector|RL state feature vector]] · description · scope = Features can include history-dependent neural or hypothetical timing representations, rather than raw sensory inputs alone. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-ac98d8a144bf|Sutton and Barto · Psychology (PDF 361–398)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-737390878309|Sutton and Barto · Psychology (PDF 361–398)]]
- **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-conditioned-response-mapping|Mapping predictions to conditioned responses]] · description · scope = The simplest mapping copies the predicted US trajectory. Its biological accuracy depends on time representation, model parameters and actual response dynamics. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-ba2f5633905d|Sutton and Barto · Psychology (PDF 361–398)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-egger-miller-effect|Egger–Miller cue competition]] **evaluates** this entity · illustration · condition = Earlier overlapping A is present versus absent. With A present conditioning to B falls despite B's proximity to the outcome. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-ed0905497c93|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-remote-association-facilitation|Facilitation of remote cue associations]] **evaluates** this entity · illustration · condition = Cue B fills the delay after cue A before the outcome. The presence-model predicts faster and higher acquisition of A, matching the qualitative result cited to Kehoe 1982. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-6fdba16f7daf|Sutton and Barto · Psychology (PDF 361–398)]]
