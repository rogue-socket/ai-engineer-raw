---
type: kg-entity
kg_id: factory-verification-oracle
entity_kind: rule
aliases: ["Factory verification oracle"]
tags: ["kg/rule", "topic/verification", "topic/software-factories"]
---
# Factory verification oracle

Fast, reliable rule or evaluator that decides whether a given work unit meets its acceptance conditions.

## Outgoing

- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · scope = Highly checkable signal can include type checking, property tests or a rubric. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-611b78078a08|Software Factories, Light and Dark]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dark-software-factory|Dark software factory]] **requires** this entity · recommendation · criterion = ['cheap', 'frequent', 'hard to fool', 'immediate', 'stable over time'] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-c9bfd1c18b4c|Software Factories, Light and Dark]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-nightly-antipattern-fix|Horthy's nightly anti-pattern cleanup]] **uses** this entity · illustration · scope = GitHub Actions cron fixes one small, checkable violation and opens a pull request. High-risk areas remain under human review. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-light-dark-factories#^a-9bb335995db4|Software Factories, Light and Dark]]
