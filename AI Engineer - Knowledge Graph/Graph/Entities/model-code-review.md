---
type: kg-entity
kg_id: model-code-review
entity_kind: method
aliases: ["Model code review"]
tags: ["kg/method", "topic/code-review"]
---
# Model code review

Review a proposed code change with a model to surface probable issues.

## Outgoing

- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] · description · scope = Detect bugs and inform the decision. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-evidence#^a-743d2428df51|Agentic Code Review (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] **proposes** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-evidence#^a-81acf73a9c97|Agentic Code Review (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **invokes** this entity · recommendation · condition = For high stakes use two complementary tools and measure them on the repository. One reviewer plus tests may suffice for solo work. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-bfc495f3e35d|Agentic Code Review (Developer Guide)]]
