---
type: kg-entity
kg_id: duolingo-write-tests
entity_kind: step
aliases: ["Write and open test change"]
tags: ["kg/step", "topic/verification"]
---
# Write and open test change

Generate unit tests and prepare a linked pull request.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-verify-tests|Verify the test change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-640eb32aafdc|225,000 Lines of Tests, Written and Merged by Agents]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · reported · mode = Source PR label can trigger linked draft test PR over changed targets. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-f108b22929ee|225,000 Lines of Tests, Written and Merged by Agents]]
- **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-mac-runners|Duolingo Mac runners]] · reported · consequence = Run Xcode build and Swift lint before opening a PR. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-1d21451c8212|225,000 Lines of Tests, Written and Merged by Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-identify-target|Identify test target]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-e73b65d244a1|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-ddf7289cd4b6|225,000 Lines of Tests, Written and Merged by Agents]]
