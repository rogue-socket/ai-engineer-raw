---
type: kg-entity
kg_id: duolingo-identify-target
entity_kind: step
aliases: ["Identify test target"]
tags: ["kg/step", "topic/verification"]
---
# Identify test target

Score code files and select high-confidence test targets.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-write-tests|Write and open test change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-e73b65d244a1|225,000 Lines of Tests, Written and Merged by Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/swift-test-target-selector|Swift test target selector]] · reported · weights = 2.5× for view models, repositories and data sources; penalize large files; skip UI code. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-c5d2412d79ce|225,000 Lines of Tests, Written and Merged by Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-iterate-loop|Iterate on the test workflow]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · condition = Apply updated rules to the next candidate batch. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-b7d6cd1a88ba|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-1f43e4f034c2|225,000 Lines of Tests, Written and Merged by Agents]]
