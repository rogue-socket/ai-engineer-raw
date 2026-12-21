---
type: kg-entity
kg_id: pstack-project-verification-generator
entity_kind: process
aliases: ["Pstack project verification skill generator"]
tags: ["kg/process", "topic/verification", "topic/agent-skills"]
---
# Pstack project verification skill generator

Discover how a repository runs, build reusable behavior checks, and verify the generator output on a scratch change.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-compose|Write project-specific verification skill]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-30e0a27975fc|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-discover|Discover the repository's executable surface]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-4e07dd351d58|Pstack Architecture: A Bottom-Up Analysis]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-prove|Execute generated skill on a scratch change]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-124a5f326381|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-create-verification|Pstack create-verification skill]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ceb834ff1464|Pstack Architecture: A Bottom-Up Analysis]]
