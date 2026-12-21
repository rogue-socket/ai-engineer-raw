---
type: kg-entity
kg_id: pstack-benny-reproduce
entity_kind: step
aliases: ["Verify symptom through actual UI"]
tags: ["kg/step", "topic/verification", "topic/software-factories"]
---
# Verify symptom through actual UI

Use the project map and adapter to observe the reported behavior.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-draft-fix|Make bounded repair and open draft]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] · condition = The same observable symptom is confirmed twice in the actual UI. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ca3569d76bc6|Pstack Architecture: A Bottom-Up Analysis]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-feature-map|Benny user-facing feature map]] · description · failure = Stop if no approved feature path is known. Prefer stable ARIA or role selectors. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-04976d293912|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-control-adapter|Benny observable UI adapter]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-66890840e0b1|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-f8b24df60d04|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-read-ownership|Check existing ownership or patch]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] · condition = No one owns an existing fix and the mapped feature is available. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-c6134d9d6b0a|Pstack Architecture: A Bottom-Up Analysis]]
