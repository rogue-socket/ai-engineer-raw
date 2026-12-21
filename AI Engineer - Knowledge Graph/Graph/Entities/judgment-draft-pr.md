---
type: kg-entity
kg_id: judgment-draft-pr
entity_kind: step
aliases: ["Open draft PR with evidence"]
tags: ["kg/step", "topic/software-factories"]
---
# Open draft PR with evidence

Display completed checks and remaining risks for a human.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/review-intake-checklist|Review intake checklist]] · illustration · scope = Draft PR contains checks and remaining risks. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-9a5c5688711d|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-human-merge|Human-controlled merge decision]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-100a30287183|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- **records** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-f0e7ab9cdab0|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-run-checks|Run lint, tests, and build]] **precedes** this entity · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-9776b8746d88|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-58168b68dde3|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
