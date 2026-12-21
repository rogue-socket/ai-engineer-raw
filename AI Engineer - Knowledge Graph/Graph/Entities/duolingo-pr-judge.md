---
type: kg-entity
kg_id: duolingo-pr-judge
entity_kind: implementation
aliases: ["Duolingo test-PR judge"]
tags: ["kg/implementation", "topic/evaluation", "topic/verification"]
---
# Duolingo test-PR judge

LLM reviewer filtering out unacceptable test PRs and returning specific reasons.

## Outgoing

- **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-iterate-loop|Iterate on the test workflow]] · reported · measurement = About 73 rejected out of roughly 1,200 reviewed; reasons revised prompts and skills. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-2e8aecc28358|225,000 Lines of Tests, Written and Merged by Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-resolve-results|Resolve failures and review]] **uses** this entity · reported · review sequence = Automated Claude/Codex review, P0 fixes, then human review; judge supplies reject reasons. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-6de72f657753|225,000 Lines of Tests, Written and Merged by Agents]]
