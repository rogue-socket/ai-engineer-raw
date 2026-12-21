---
type: kg-entity
kg_id: stripe-sandbox-pool
entity_kind: state
aliases: ["Partitioned Stripe sandbox pool"]
tags: ["kg/state", "topic/agent-safety", "topic/infrastructure"]
---
# Partitioned Stripe sandbox pool

Ready accounts divided by country, use and partner.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] **consumes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-16e42c77fd19|Claimable Sandboxes]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-stock-pool|Stock ready sandbox pool]] **produces** this entity · description · partition = Country, use case and platform with independent quotas. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-d679fbdc1fa9|Claimable Sandboxes]]
