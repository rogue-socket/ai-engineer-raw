---
type: kg-entity
kg_id: sales-spreadsheet-step
entity_kind: step
aliases: ["Prepare sales spreadsheet"]
tags: ["kg/step", "topic/software-design"]
---
# Prepare sales spreadsheet

Delegate spreadsheet creation to the Google Workspace specialist.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-results|Sales results]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-6338e777e28e|The Future Is Domain-Specific Agents]]
- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/workspace-specialist|Google Workspace specialist]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-87de825a5175|The Future Is Domain-Specific Agents]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet|Sales spreadsheet]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-718031c50644|The Future Is Domain-Specific Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-data-retrieval-step|Retrieve sales data]] **precedes** this entity · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-5515b8a48361|The Future Is Domain-Specific Agents]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-be8d45b0712b|The Future Is Domain-Specific Agents]]
