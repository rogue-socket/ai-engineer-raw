---
type: kg-entity
kg_id: pstack-verification-compose
entity_kind: step
aliases: ["Write project-specific verification skill"]
tags: ["kg/step", "topic/verification", "topic/agent-skills"]
---
# Write project-specific verification skill

Generate launch, diagnosis, drive, evidence and cleanup guidance with a feature map.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-prove|Execute generated skill on a scratch change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ff02302e87b2|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-30e0a27975fc|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-discover|Discover the repository's executable surface]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-236ad8913edf|Pstack Architecture: A Bottom-Up Analysis]]
