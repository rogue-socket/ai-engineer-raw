---
type: kg-entity
kg_id: review-intake-checklist
entity_kind: rule
aliases: ["Review intake checklist"]
tags: ["kg/rule", "topic/code-review"]
---
# Review intake checklist

Require intent, a reviewable diff, test output and evidence that the tests ran.

## Outgoing

- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/intent-reconstruction|Reconstruction of change intent]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-1f0fc8a9bb0c|Agentic Code Review (Developer Guide)]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/small-reviewable-pr|Small reviewable pull request]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-5a30e9352a0c|Agentic Code Review (Developer Guide)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-draft-pr|Open draft PR with evidence]] **has constraint** this entity · illustration · scope = Draft PR contains checks and remaining risks. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-9a5c5688711d|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **applies** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-8c5f944566f2|Agentic Code Review (Developer Guide)]]
