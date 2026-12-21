---
type: kg-entity
kg_id: pstack-create-verification
entity_kind: implementation
aliases: ["Pstack create-verification skill"]
tags: ["kg/implementation", "topic/verification", "topic/agent-skills"]
---
# Pstack create-verification skill

Construct end-to-end checks that exercise real user behavior and capture evidence.

## Outgoing

- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-e2e-verification|Pstack end-to-end verification workflow]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-c1443b7a753f|Pstack: How a Cursor Engineer Ships Code With AI]]
- **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ceb834ff1464|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-maintain-verification|Pstack verification skill maintenance]] **modifies** this entity · description · prerequisites = Parallel read-only audits and one mandatory live run. Outcome clean, changed or blocked. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-6b66ec032687|Pstack Architecture: A Bottom-Up Analysis]]
