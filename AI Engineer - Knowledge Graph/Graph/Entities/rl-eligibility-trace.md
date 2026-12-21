---
type: kg-entity
kg_id: rl-eligibility-trace
entity_kind: concept
aliases: ["Eligibility trace"]
tags: ["kg/concept", "topic/reinforcement-learning", "topic/value-estimation"]
---
# Eligibility trace

A decaying record of how eligible earlier visits or features are for learning updates.

## Outgoing

- **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-temporal-credit-assignment|Temporal credit assignment]] · description · context = The chapter relates delayed learning to traces and value prediction. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-9cecd8f2744a|Sutton and Barto · Psychology (PDF 361–398)]]
- **has constraint** A serial implementation can usually keep only nonnegligible traces for recently visited tabular states. · description · scope = Truncating small traces gives an approximation; ratios and slow trace decay affect the cost. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-389d27cbef2d|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **has value** Klopf 1972; Sutton and Barto 1981 · reported · history = Klopf’s ideas influenced this development. The authors tentatively date their first use of the term to 1981. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-de92c119dcec|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/rl-forward-backward-views|Forward and backward views of learning updates]] · description · mechanism = A fading short-term vector matches the weight dimensions and applies credit when an error arrives. One trace vector avoids storing the last n feature vectors and delayed updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-2b1307afd041|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-control-variate|Per-decision n-step control variate]] · description · scope = Off-policy state- and action-value trace variants with importance sampling; variance limits remain. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-16223f18b4ef|Sutton and Barto · Eligibility Traces (PDF 309–342)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/hedonistic-neuron-hypothesis|Klopf's hedonistic neuron hypothesis]] **uses** this entity · hypothesis · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-19b720849bb6|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-actor-contingent-trace|Contingent actor eligibility trace]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-d3f377526e4b|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-critic-noncontingent-trace|Noncontingent critic eligibility trace]] **subtype of** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-c03ef4606575|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/neural-synaptic-tagging|Synaptic tagging]] **compares** this entity · reported · attribution = Frey and Morris 1997; a temporary local change can be consolidated through later activation. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch15#^a-3f1a07c7e166|Sutton and Barto · Neuroscience (PDF 399–442)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-accumulating-trace|Accumulating trace]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-805e512be6be|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-delayed-reinforcement|Delayed reinforcement]] **uses** this entity · description · history = Pavlov and Hull proposed lingering stimulus/action effects. Hull's estimate was roughly 30–40 seconds for effective decay, with conditioned reinforcement for longer gradients. Later work also considered interference, working memory and awareness. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-64562db06080|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dutch-trace|Dutch trace]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-1cceeb2f8765|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-replacing-trace|Replacing trace]] **subtype of** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-87946d7b34fe|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-trace-actor-critic|Actor–critic with eligibility traces]] **uses** this entity · definition · architecture = Separate actor and critic traces and step sizes, with shared TD error. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch13#^a-58c6dc234800|Sutton and Barto · Policy Gradient Methods (PDF 343–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-trace-exercises|Eligibility trace exercises]] **addresses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-0569db4c42f4|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/rlbook-eligibility-traces|Sutton and Barto Chapter 12 on eligibility traces]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-457b22932ab8|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/watkins-q-lambda|Watkins’s Q(λ)]] **uses** this entity · definition · termination = Trace ends when a nongreedy action is taken or when the episode ends. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-9c67e927932a|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
