---
type: kg-entity
kg_id: judgment-implement
entity_kind: step
aliases: ["Implement the acceptance criteria"]
tags: ["kg/step", "topic/software-design"]
---
# Implement the acceptance criteria

Make only the allowed changes needed to satisfy the issue.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-bounded-change-rule|Factory bounded-change rule]] · illustration · protected = Auth, billing, migrations, and existing test assertions. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-028043ee998a|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-run-checks|Run lint, tests, and build]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-06ac3da7178d|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-issue-pickup|Pick up labeled issue]] **precedes** this entity · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-d7872f9a19ea|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-8cb6108fc353|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
