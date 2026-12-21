---
type: kg-entity
kg_id: dopamine-rpe-hypothesis
entity_kind: concept
aliases: ["Dopamine reward prediction error hypothesis"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/reinforcement-neuroscience"]
---
# Dopamine reward prediction error hypothesis

The hypothesis that some phasic dopamine signals encode reward prediction errors resembling temporal differences.

## Outgoing

- **has value** Montague, Dayan and Sejnowski 1996; Schultz, Dayan and Montague 1997 · reported · caveats = The bibliography cites TD-like value learning in other species and systems and alternative RPE accounts that differ from simple TD under variable intervals or higher-order conditioning. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-3ac7ee6bf34d|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/phasic-dopamine|Phasic dopamine neuron activity]] · hypothesis · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-a2db323386d2|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-reinforcement-signal|Reinforcement signal]] · hypothesis · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-a14de89ee78c|Sutton and Barto · Neuroscience (PDF 399–442)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/td-error|Temporal-difference error]] · hypothesis · scope = The comparison is to deviations from baseline firing in the studied dopamine cells, rather than to absolute firing rate. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-c68a4f711bac|Sutton and Barto · Neuroscience (PDF 399–442)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-reward-cue-shift|Dopamine reward-cue transfer experiments]] **supports** this entity · observation · sample = 23–44 monitored neurons in Figure 15.2 · observation = Response first to unpredicted juice, then to the cue and then to an earlier predictor when one is added. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-1c6a09718bd0|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-reward-omission|Omitted reward dopamine experiment]] **supports** this entity · observation · observation = Activity dropped below baseline at the expected reward time on omission trials. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-5a10ab0b2861|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dopamine-td-simulation|Temporal-difference dopamine simulation]] **supports** this entity · hypothesis · comparison = Unexpected reward, learned predictors, transfer to still earlier reliable predictors, and a dip after omitted expected reward; accurate intermediate forecasts yield zero TD error during learned trials. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-1bd2fea860ee|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-model-based|Model-based reinforcement learning]] **compares** this entity · reported · caveat = Neural reward signals can reflect model-based information, including in regions associated with model-free learning. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-c95cfcb23a36|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/schultz-dayan-montague-1997|Schultz, Dayan and Montague 1997 reward prediction paper]] **contains** this entity · reported · publication = Science 275(5306), pages 1593–1598 · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-references#^a-308a5246745e|Sutton and Barto · References (PDF 503–540)]]
