---
type: kg-entity
kg_id: duolingo-test-loop
entity_kind: process
aliases: ["Duolingo test generation loop"]
tags: ["kg/process", "topic/verification"]
---
# Duolingo test generation loop

Identify targets, write tests, verify changes, resolve issues and feed lessons back into the workflow.

## Outgoing

- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-identify-target|Identify test target]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-1f43e4f034c2|225,000 Lines of Tests, Written and Merged by Agents]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-iterate-loop|Iterate on the test workflow]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-388336910eb5|225,000 Lines of Tests, Written and Merged by Agents]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-resolve-results|Resolve failures and review]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-f0347318fee1|225,000 Lines of Tests, Written and Merged by Agents]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-verify-tests|Verify the test change]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-7341034d31ac|225,000 Lines of Tests, Written and Merged by Agents]]
- **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-write-tests|Write and open test change]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-ddf7289cd4b6|225,000 Lines of Tests, Written and Merged by Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/datadog|Datadog]] · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-77314e1b53cb|225,000 Lines of Tests, Written and Merged by Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · reported · scope = Internal cloud abstraction over Claude Code and Codex, plus GitHub Actions, labels and PRs. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-f4b9a18f69fe|225,000 Lines of Tests, Written and Merged by Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/s3|Amazon S3]] · reported · scope = State and Xcode coverage reports. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-c5085af86d64|225,000 Lines of Tests, Written and Merged by Agents]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/temporal|Temporal]] · reported · functions = Durability, schedule, bounded retries, timeout, idempotency, parallel child workflows. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-47ffb254f90e|225,000 Lines of Tests, Written and Merged by Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo-test-campaign|Duolingo iOS test campaign]] **uses** this entity · reported · scope = iOS unit tests; reevaluate selection, review and policy before applying to production-code changes. · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-ac57b4c39613|225,000 Lines of Tests, Written and Merged by Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/duolingo|Duolingo]] **performs** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/kush-agrawal-duolingo-tests-2026#^a-761e3e019bf3|225,000 Lines of Tests, Written and Merged by Agents]]
