---
type: kg-entity
kg_id: pstack-watch-pr
entity_kind: implementation
aliases: ["Pstack watch-pr CLI"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Pstack watch-pr CLI

TypeScript tool observing GitHub pull request stacks for lifecycle playbooks.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-terminal-verdict|Pstack terminal verdict contract]] · description · exit contract = BLOCKER 2–7, TIMEOUT 5, READY/STATUS/COMPLETE 0. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-39a2462d0989|Pstack Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-github-reader|Pstack GitHub reader boundary]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d6718a2a73b1|Pstack Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-decision-core|Pstack pure PR decision core]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-35ce053cf2ce|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-ci-state|Pstack CI state union]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d140aa8fd97e|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-number-brand|Pstack parsed PR number]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-e233c23f7569|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ce625e051b9d|Pstack Architecture: A Bottom-Up Analysis]]
