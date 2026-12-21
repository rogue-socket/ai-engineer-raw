---
type: kg-entity
kg_id: temporal
entity_kind: technology
aliases: ["Temporal"]
tags: ["kg/technology", "topic/verification"]
---
# Temporal

Workflow system used for durable scheduling, retries, timeout handling and parallel child runs.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] **uses** this entity · reported · functions = Durability, schedule, bounded retries, timeout, idempotency, parallel child workflows. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-47ffb254f90e|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-expire-sandbox|Expire unclaimed sandbox]] **uses** this entity · description · purpose = Bound ongoing storage cost with independent deletion workflow. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-c53464f9a562|Claimable Sandboxes]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-stock-pool|Stock ready sandbox pool]] **uses** this entity · description · role = Scheduled pre-provisioning to avoid request-time latency. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-36c5affff341|Claimable Sandboxes]]
