---
type: kg-entity
kg_id: rl-forward-backward-views
entity_kind: concept
aliases: ["Forward and backward views of learning updates"]
tags: ["kg/concept", "topic/reinforcement-learning"]
---
# Forward and backward views of learning updates

An update may be expressed as a target constructed from future events, or as current errors assigned to past events through traces.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-eligibility-trace|Eligibility trace]] **supports** this entity · description · mechanism = A fading short-term vector matches the weight dimensions and applies credit when an error arrives. One trace vector avoids storing the last n feature vectors and delayed updates. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-2b1307afd041|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-conditioning-model|TD model of classical conditioning]] **supports** this entity · description · scope = The proposed normative account targets long-run predictions subject to representation limits. Additional detail may require model-based elements or adaptive stimulus representations. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch14#^a-4a812de37a06|Sutton and Barto · Psychology (PDF 361–398)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/td-lambda|TD(λ)]] **uses** this entity · description · backward view = A current error acts through the fading eligibility of the preceding states or features. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch12#^a-c4e05cc0f8fd|Sutton and Barto · Eligibility Traces (PDF 309–342)]]
