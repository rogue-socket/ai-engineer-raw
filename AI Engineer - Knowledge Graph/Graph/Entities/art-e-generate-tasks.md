---
type: kg-entity
kg_id: art-e-generate-tasks
entity_kind: step
aliases: ["Generate tasks from email evidence"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Generate tasks from email evidence

Generate questions and reference answers from emails and filter implausible items.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/enron-inboxes|Historical Enron inboxes]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-04d446c816ee|How to Train Your Agent]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-train|Train ART·E with GRPO]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-f0f2f9c63638|How to Train Your Agent]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/evidence-grounded-question|Evidence-grounded question]] · description · selection = Filter implausible generated questions. · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-2c11e0004c66|How to Train Your Agent]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/reference-answer|Reference answer]] · description · alongside = Supporting source email. · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-39574c32cb80|How to Train Your Agent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-cc7d020cd117|How to Train Your Agent]]
