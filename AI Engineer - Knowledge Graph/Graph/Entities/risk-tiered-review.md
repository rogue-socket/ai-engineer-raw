---
type: kg-entity
kg_id: risk-tiered-review
entity_kind: process
aliases: ["Risk-tiered review"]
tags: ["kg/process", "topic/agent-harnesses"]
---
# Risk-tiered review

Allocate verification and human review in proportion to change risk.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/review-intake-checklist|Review intake checklist]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-8c5f944566f2|Agentic Code Review (Developer Guide)]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] · description · condition = One or two reviewers in higher-risk changes according to speaker; automated-only for simple copy/docs. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-504b031ccaf7|Rethinking Claude Code Best Practices]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] · recommendation · condition = A team needs shared understanding or a high-risk change requires a human owner. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-4f8e4d059079|Agentic Code Review (Developer Guide)]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-code-review|Model code review]] · recommendation · condition = For high stakes use two complementary tools and measure them on the repository. One reviewer plus tests may suffice for solo work. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-bfc495f3e35d|Agentic Code Review (Developer Guide)]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/read-only-review|Read-only review]] · description · steps = Fresh-context verification followed by secondary findings validation. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-5b5216cfdaa4|Rethinking Claude Code Best Practices]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · condition = Lighter manual review for a solo project with no users still requires real verification. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-06aabe252cf7|Agentic Code Review (Developer Guide)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-audience|Change comprehension audience]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-3513e6c01d7a|Agentic Code Review (Developer Guide)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-blast-radius|Change blast radius]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-952a4613e330|Agentic Code Review (Developer Guide)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/code-lifespan|Code lifespan]] · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-171ddb2a1fcb|Agentic Code Review (Developer Guide)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] **proposes** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agentic-review-practice#^a-d37971f6532c|Agentic Code Review (Developer Guide)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/fable-5-2|Claude Fable 5.2]] **supports** this entity · reported · role = Planning or verification, per the speaker. · [[AI Engineer - Knowledge Graph/Graph/Sources/hallie-claude-code-practices-2026#^a-1f1c637da260|Rethinking Claude Code Best Practices]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-parallel-agent-work|Osmani's parallel agent sessions]] **applies** this entity · reported · scope = Client work with auth, payments and subscriptions warrants stronger checks than lower-risk personal work. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-practice#^a-ee32235a4742|Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **proposes** this entity · recommendation · scope = Delegate clearly bounded documentation or coverage checks, with closer oversight for auth, security and finance. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering#^a-8c46c84855ad|Practical Loop Engineering]]
