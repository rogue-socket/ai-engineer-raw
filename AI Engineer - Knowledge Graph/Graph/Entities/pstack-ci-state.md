---
type: kg-entity
kg_id: pstack-ci-state
entity_kind: artifact
aliases: ["Pstack CI state union"]
tags: ["kg/artifact", "topic/agent-skills"]
---
# Pstack CI state union

Typed result for clean, waiting, failing or GitHub-rejected CI.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-model-the-domain|Model the domain]] · description · variants = ['ci-failing', 'ci-github-rejected', 'ci-pending', 'ci-clean'] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-db152d882207|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d140aa8fd97e|Pstack Architecture: A Bottom-Up Analysis]]
