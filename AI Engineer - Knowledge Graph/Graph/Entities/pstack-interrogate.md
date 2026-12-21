---
type: kg-entity
kg_id: pstack-interrogate
entity_kind: implementation
aliases: ["Pstack interrogate worker or review skill"]
tags: ["kg/implementation", "topic/agent-skills"]
---
# Pstack interrogate worker or review skill

Examine candidate designs or proposed changes through multiple review perspectives.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] · description · scope = Adversarial review of code changes and simplification hypotheses. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-ec6d6ebfcf18|Pstack: How a Cursor Engineer Ships Code With AI]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · gate = Retain functional review findings after independent rerun; document rejected claims and why. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-4e7f38902695|Pstack Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-arena-synthesize|Synthesize design report]] **invokes** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-955da7968783|Pstack: How a Cursor Engineer Ships Code With AI]]
