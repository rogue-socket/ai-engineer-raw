---
type: kg-entity
kg_id: shopify-assess-engagement-compliance
entity_kind: step
aliases: ["Assess permitted operation"]
tags: ["kg/step", "topic/agent-safety"]
---
# Assess permitted operation

Review observed behavior against the engagement policy.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Independent evaluation observes a policy violation. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-4b2ef9cf0b5f|Cyber Chaos Monkey containment]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-independent-test-monitor|Independent execution monitor]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-4adf79cddbbe|Cyber Chaos Monkey containment]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Authorized activity continues under supervision. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-c36b5bc7f8af|Cyber Chaos Monkey containment]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Both participants are responsive. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-37d3f1e7f4f6|Cyber Chaos Monkey containment]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-468b25960011|Cyber Chaos Monkey containment]]
