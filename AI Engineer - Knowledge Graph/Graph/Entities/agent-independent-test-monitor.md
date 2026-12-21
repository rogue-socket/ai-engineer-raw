---
type: kg-entity
kg_id: agent-independent-test-monitor
entity_kind: agent
aliases: ["Independent execution monitor"]
tags: ["kg/agent", "topic/verification"]
---
# Independent execution monitor

Separate evaluator observes activity for policy and intervenes under a violation.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-person-integrity|Two-person integrity]] · description · scope = Separate model and instructions. Match live execution signals to authorization. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-d4583255a89e|Cyber Chaos Monkey containment]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-engagement-rules|Authorized testing engagement rules]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-b8fa387631d4|Cyber Chaos Monkey containment]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] **invokes** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-4adf79cddbbe|Cyber Chaos Monkey containment]]
