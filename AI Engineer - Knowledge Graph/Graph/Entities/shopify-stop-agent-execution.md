---
type: kg-entity
kg_id: shopify-stop-agent-execution
entity_kind: step
aliases: ["Stop isolated execution"]
tags: ["kg/step", "topic/agent-safety"]
---
# Stop isolated execution

Terminate the worker or its shared lifecycle on a policy breach or loss of supervision.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-fail-closed|Fail-closed oversight enforcement]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-cc5bc6305e6d|Cyber Chaos Monkey containment]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Independent evaluation observes a policy violation. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-4b2ef9cf0b5f|Cyber Chaos Monkey containment]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Supervisor or worker fails, times out, or loses its health status. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-104dba2d6df6|Cyber Chaos Monkey containment]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-deedb2c340f3|Cyber Chaos Monkey containment]]
