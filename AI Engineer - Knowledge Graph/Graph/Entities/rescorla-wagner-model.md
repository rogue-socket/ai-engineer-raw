---
type: kg-entity
kg_id: rescorla-wagner-model
entity_kind: model
aliases: ["Rescorla–Wagner model"]
tags: ["kg/model", "topic/learning-psychology"]
---
# Rescorla–Wagner model

Adjusts associative strengths after each trial in proportion to a shared prediction error for the cue compound.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-blocking|Blocking in conditioning]] · description · mechanism = Already-predicted outcomes leave little error for learning about newly added cues. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-bb8f774f5b71|Sutton and Barto · Psychology (PDF 361–398)]]
- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/least-mean-squares-rule|Least mean squares update]] · description · scope = Trial-level additive conditioning with binary cue features; generic LMS also allows arbitrary real inputs and the simplest LMS has fixed step size. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-79e5be98a286|Sutton and Barto · Psychology (PDF 361–398)]]
- **has value** Kamin 1969 · reported · scope = Source of the surprise-based account. Historical notes distinguish alternate models and reviews. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-ec41da14cfd9|Sutton and Barto · Psychology (PDF 361–398)]]
- **has value** V_AX=V_A+V_X; ΔV_A=α_A β_Y(R_Y−V_AX); ΔV_X=α_X β_Y(R_Y−V_AX) · definition · scope = On a trial with compound AX and unconditioned stimulus Y, before the book's common-step-size vector simplification. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-62f78038ab90|Sutton and Barto · Psychology (PDF 361–398)]]
- **has value** v̂(s,w)=wᵀx(s); δₜ=Rₜ−v̂(Sₜ,wₜ); wₜ₊₁=wₜ+αδₜx(Sₜ) · definition · equations = 14.1–14.3 · time = Complete conditioning trial · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-ee59ef3f6761|Sutton and Barto · Psychology (PDF 361–398)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/linear-rl-value-approximation|Linear value function approximation]] · description · condition = Use binary cue-component features and additive associative strength. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-9359fdd4dcf0|Sutton and Barto · Psychology (PDF 361–398)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-prediction-error|Reward prediction error]] · description · scope = There is one shared compound prediction error. The outcome is a prediction target and need not be reward in the behavioral sense. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-c15508005a30|Sutton and Barto · Psychology (PDF 361–398)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rescorla-wagner-1972|Rescorla and Wagner 1972 conditioning model]] **contains** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-fc23a07a8c20|Sutton and Barto · References (PDF 503–540)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-conditioning-model|TD model of classical conditioning]] **compares** this entity · description · difference = Within-trial order can reverse blocking when the added stimulus becomes an earlier predictor. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-134a7bda338b|Sutton and Barto · Psychology (PDF 361–398)]]
