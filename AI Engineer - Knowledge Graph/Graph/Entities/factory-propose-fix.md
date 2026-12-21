---
type: kg-entity
kg_id: factory-propose-fix
entity_kind: step
aliases: ["Propose factory definition changes"]
tags: ["kg/step", "topic/software-factories"]
---
# Propose factory definition changes

Submit a reviewable change targeting recurring failure or cost evidence.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-check-fix|Replay representative tasks]] · inferred · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · reasoning = Reviewable proposed changes are compared on representative tasks; the source presents both practices. · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-a90a7af3a53f|How to Build a Software Factory That Improves Itself]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · illustration · example = Require reading matching repository skills before implementation. · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-fe064d796036|How to Build a Software Factory That Improves Itself]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **has step** this entity · recommendation · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-f27d8cc5dae4|How to Build a Software Factory That Improves Itself]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-score-traces|Score production attempts]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-6480d00b6038|How to Build a Software Factory That Improves Itself]]
