---
type: kg-entity
kg_id: dopamine-td-simulation
entity_kind: model
aliases: ["Temporal-difference dopamine simulation"]
tags: ["kg/model", "topic/reinforcement-learning", "topic/value-estimation", "topic/reinforcement-neuroscience"]
---
# Temporal-difference dopamine simulation

A value-learning model that compares TD errors with reward, cue and omission responses.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-microstimuli|Microstimulus representation]] · reported · scope = Alternative timing representations can improve the fit for early rewards; other discrepancies remain. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-f6b4e4075dad|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **has constraint** With the basic serial representation, an unexpectedly early reward can yield a later negative TD error at its usual time that is absent in the neural data. · reported · scope = A delayed reward yields a later positive error in both accounts. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-2c0c8814a828|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-prediction-error|Reward prediction error]] · illustration · assumptions = Precisely-timed discrete state features, deterministic trial and initially zero values; discount near one. · responses = Positive error to initial reward, then earliest predictor after learning, and negative error when the learned reward is omitted. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-afd40ebee3d4|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-rpe-hypothesis|Dopamine reward prediction error hypothesis]] · hypothesis · comparison = Unexpected reward, learned predictors, transfer to still earlier reliable predictors, and a dip after omitted expected reward; accurate intermediate forecasts yield zero TD error during learned trials. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-1bd2fea860ee|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/conditioning-serial-compound|Complete serial compound representation]] · description · assumption = Timing representation encodes elapsed time since a sensory cue. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-08bc349f3f52|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-policy-evaluation|Policy evaluation]] · description · simplification = Fixed already learned behavior, repeatedly experienced sequence, predictions confined to one trial. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-ec7f3cd6321d|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-zero|TD(0)]] · description · comparison = Positive initial reward errors shift toward earliest predictors with learning; omitted rewards can produce negative errors. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-e9e80fa2bee5|Sutton and Barto · Neuroscience (PDF 399–442)]]
