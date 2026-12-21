---
type: kg-entity
kg_id: dispatch-read-request
entity_kind: step
aliases: ["Read structured action request"]
tags: ["kg/step", "topic/orchestration"]
---
# Read structured action request

Parse the model's structured request and identify the requested tool.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-tool-request|Model tool request]] · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-ffffcd3b33f1|My Last Video About AI Harnesses]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/dispatch-run-tool|Execute the requested tool]] · definition · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-1e4b8ad0a436|My Last Video About AI Harnesses]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-dispatch|Agent tool dispatch]] **has step** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/browne-ai-harnesses-2026#^a-8a88d7787c47|My Last Video About AI Harnesses]]
