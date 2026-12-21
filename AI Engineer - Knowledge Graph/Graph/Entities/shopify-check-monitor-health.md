---
type: kg-entity
kg_id: shopify-check-monitor-health
entity_kind: step
aliases: ["Check both participants are live"]
tags: ["kg/step", "topic/agent-safety"]
---
# Check both participants are live

Use health signals for the monitored worker and independent supervisor.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Both participants are responsive. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-37d3f1e7f4f6|Cyber Chaos Monkey containment]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Supervisor or worker fails, times out, or loses its health status. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-104dba2d6df6|Cyber Chaos Monkey containment]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] · condition = Authorized activity continues under supervision. · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-c36b5bc7f8af|Cyber Chaos Monkey containment]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-containment-check-loop|Shopify containment monitoring loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-e30727f346c3|Cyber Chaos Monkey containment]]
