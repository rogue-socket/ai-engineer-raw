---
type: kg-entity
kg_id: agent-test-fail-closed
entity_kind: rule
aliases: ["Fail-closed oversight enforcement"]
tags: ["kg/rule", "topic/verification", "topic/agent-safety"]
---
# Fail-closed oversight enforcement

Terminate activity if either the executor or monitor cannot be reliably supervised.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-production-availability|Production availability and merchant-data constraint]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-97199add0c1b|Cyber Chaos Monkey containment]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-ccm|Shopify Cyber Chaos Monkey]] **enforces** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-ee0432dc1516|Cyber Chaos Monkey containment]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shopify-stop-agent-execution|Stop isolated execution]] **applies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/shopify-ccm-containment#^a-cc5bc6305e6d|Cyber Chaos Monkey containment]]
