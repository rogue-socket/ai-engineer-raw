---
type: kg-entity
kg_id: duolingo-verify-tests
entity_kind: step
aliases: ["Verify the test change"]
tags: ["kg/step", "topic/verification"]
---
# Verify the test change

Run build, lint, CI and scope validation before review.

## Outgoing

- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-only-gate|Duolingo test-only change gate]] · reported · risks = Safeguards against changing production code or manipulating existing tests and waits to get green CI. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-5bceb541cdb1|225,000 Lines of Tests, Written and Merged by Agents]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-resolve-results|Resolve failures and review]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-fac4b48b8a24|225,000 Lines of Tests, Written and Merged by Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-7341034d31ac|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-write-tests|Write and open test change]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-640eb32aafdc|225,000 Lines of Tests, Written and Merged by Agents]]
