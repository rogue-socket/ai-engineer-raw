---
type: kg-entity
kg_id: shopify-containment-check-loop
entity_kind: process
aliases: ["Shopify containment monitoring loop"]
tags: ["kg/process", "topic/agent-safety"]
---
# Shopify containment monitoring loop

Check that oversight remains available, compare actions with policy, and stop if either check fails.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-assess-engagement-compliance|Assess permitted operation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-468b25960011|Cyber Chaos Monkey containment]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-check-monitor-health|Check both participants are live]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-e30727f346c3|Cyber Chaos Monkey containment]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-deedb2c340f3|Cyber Chaos Monkey containment]]
