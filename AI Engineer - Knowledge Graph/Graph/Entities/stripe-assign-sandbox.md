---
type: kg-entity
kg_id: stripe-assign-sandbox
entity_kind: step
aliases: ["Assign matched sandbox"]
tags: ["kg/step", "topic/agent-safety", "topic/infrastructure"]
---
# Assign matched sandbox

Select a prepared test account from a matching partition.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-sandbox|Claim sandbox]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · condition = User elects to claim after building and verifying integration. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-0b364686fee6|Claimable Sandboxes]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-expire-sandbox|Expire unclaimed sandbox]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · condition = Sandbox remains unclaimed after TTL. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-fdc810a0a361|Claimable Sandboxes]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-pool|Partitioned Stripe sandbox pool]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-16e42c77fd19|Claimable Sandboxes]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-86ab62d960ba|Claimable Sandboxes]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-stock-pool|Stock ready sandbox pool]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-fce349655c77|Claimable Sandboxes]]
