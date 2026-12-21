---
type: kg-entity
kg_id: pstack-benny-fix
entity_kind: process
aliases: ["Pstack Benny reproduction and fix workflow"]
tags: ["kg/process", "topic/software-factories"]
---
# Pstack Benny reproduction and fix workflow

Accept a trusted verdict and verify a reported symptom before any code or draft PR work.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-child-isolation|Benny delegated-worker boundary]] · description · constraint = Coordinator performs edit when write delegation cannot be isolated. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-bd87616f3de9|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-accept-verdict|Check triage identity and thread]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-53afcb0e40fa|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-draft-fix|Make bounded repair and open draft]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ff634bdd70af|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-read-ownership|Check existing ownership or patch]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-384b36c07a6d|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-reproduce|Verify symptom through actual UI]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-f8b24df60d04|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-verify-existing|Check existing fix without writing]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-09e1494577cb|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny|Pstack Benny pack]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-735d5697346d|Pstack Architecture: A Bottom-Up Analysis]]
