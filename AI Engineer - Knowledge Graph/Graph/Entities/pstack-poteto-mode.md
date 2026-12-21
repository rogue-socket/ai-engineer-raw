---
type: kg-entity
kg_id: pstack-poteto-mode
entity_kind: implementation
aliases: ["Pstack poteto-mode"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Pstack poteto-mode

Thin policy and playbook dispatcher with explicit reusable worker handoffs.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-a653e1f984a7|Pstack Architecture: A Bottom-Up Analysis]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-worker-contract|Pstack worker contract]] · description · boundaries = Use kickoff acceptance bar. Pause for irreversible or external actions. PRs follow a structured brief template. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-b8790506c077|Pstack Architecture: A Bottom-Up Analysis]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-agent|Pstack poteto-agent]] · description · scope = Load full matching version of orchestrator and principles; avoid a generic delegate. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d84fbf52b716|Pstack Architecture: A Bottom-Up Analysis]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-show-work-log|Pstack show-me-your-work decision log]] · description · format = Append-only TSV with escaping for spreadsheet-safe reading. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-8f18fce8e1d2|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-bugbot-pattern-catalog|Pstack BugBot dismissal pattern catalog]] · description · evidence = Dominion of each dismissal is confidence graded with skip/do-not-skip boundaries and a real PR. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-af6a16ac3e44|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-harness-adapter-map|Pstack host compatibility map]] · description · examples = Task to Agent; Cursor rules to project instruction files; explicit skip for unavailable host feature. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-5ecc2403bccf|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-model-policy|Pstack model routing policy]] · description · default = Opus 5.5 for code, prose, judgment. Mechanical edits use a lower tier. Diverse panels draw cross-vendor. · fable condition = Outside review, explicit request or after two failed Opus runs with same brief. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-1b56572ee23c|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-1730eb215d4f|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-3b1bd7a61834|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-routing-description-index|Pstack routing description index]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-0c7ad58c3c5f|Pstack Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-ce625e051b9d|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **has part** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-c812c71d26dd|Pstack Architecture: A Bottom-Up Analysis]]
