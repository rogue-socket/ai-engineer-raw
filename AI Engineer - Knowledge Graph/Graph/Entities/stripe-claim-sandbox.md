---
type: kg-entity
kg_id: stripe-claim-sandbox
entity_kind: step
aliases: ["Claim sandbox"]
tags: ["kg/step", "topic/agent-safety", "topic/infrastructure"]
---
# Claim sandbox

Attach the test account to the chosen live account, grant access and mark ownership.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-tailored-onboarding|Tailored Stripe onboarding]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-2f5a098d9ee1|Claimable Sandboxes]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claim-link|Sandbox claim link]] · description · expires days = 7 · renewal = Generate a fresh link · provenance = Email shown during claim for CLI/API; docs use browser cookies. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-058a1bf062b6|Claimable Sandboxes]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-live-account|Stripe live account]] · description · changes = Set new parent, claim state and both account access grants; copy settings sync or async as needed. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-c7aa81192879|Claimable Sandboxes]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-assign-sandbox|Assign matched sandbox]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] · condition = User elects to claim after building and verifying integration. · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-0b364686fee6|Claimable Sandboxes]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-sandbox-provisioning|Stripe sandbox provisioning lifecycle]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/stripe-claimable-sandboxes-2026#^a-e92084d66ed2|Claimable Sandboxes]]
