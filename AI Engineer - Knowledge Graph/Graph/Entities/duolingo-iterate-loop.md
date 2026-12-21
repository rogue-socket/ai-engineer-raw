---
type: kg-entity
kg_id: duolingo-iterate-loop
entity_kind: step
aliases: ["Iterate on the test workflow"]
tags: ["kg/step", "topic/verification"]
---
# Iterate on the test workflow

Use observed failures and reviewer outcomes to improve skills, tests and rules.

## Outgoing

- **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · reported · examples = Clarify XCTest versus SwiftTesting, address concurrency flakiness and audit noisy lint. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-127f2d223472|225,000 Lines of Tests, Written and Merged by Agents]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-identify-target|Identify test target]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · condition = Apply updated rules to the next candidate batch. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-b7d6cd1a88ba|225,000 Lines of Tests, Written and Merged by Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/testable-client-interface|Protocol-based testable client]] · reported · constraint = Lint enforces protocolized client in place of concrete singleton. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-18a71eedbbd1|225,000 Lines of Tests, Written and Merged by Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-pr-judge|Duolingo test-PR judge]] **has outcome** this entity · reported · measurement = About 73 rejected out of roughly 1,200 reviewed; reasons revised prompts and skills. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-2e8aecc28358|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-resolve-results|Resolve failures and review]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-82b573b817d4|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-loop|Duolingo test generation loop]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-388336910eb5|225,000 Lines of Tests, Written and Merged by Agents]]
