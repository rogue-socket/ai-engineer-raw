---
type: kg-entity
kg_id: stripe-expire-sandbox
entity_kind: step
aliases: ["Expire unclaimed sandbox"]
tags: ["kg/step", "topic/agent-safety", "topic/infrastructure"]
---
# Expire unclaimed sandbox

Sweep past-TTL sandbox resources and their test data.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal|Temporal]] · description · purpose = Bound ongoing storage cost with independent deletion workflow. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-c53464f9a562|Claimable Sandboxes]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · condition = Sandbox remains unclaimed after TTL. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-fdc810a0a361|Claimable Sandboxes]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-ee07402f7b1b|Claimable Sandboxes]]
