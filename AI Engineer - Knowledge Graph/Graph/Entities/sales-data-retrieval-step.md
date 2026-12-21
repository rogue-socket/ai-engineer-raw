---
type: kg-entity
kg_id: sales-data-retrieval-step
entity_kind: step
aliases: ["Retrieve sales data"]
tags: ["kg/step", "topic/search-recommendations"]
---
# Retrieve sales data

Ask the Salesforce specialist to retrieve sales results.

## Outgoing

- **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/salesforce-specialist|Salesforce specialist]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-d4271b8591bc|The Future Is Domain-Specific Agents]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-spreadsheet-step|Prepare sales spreadsheet]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-5515b8a48361|The Future Is Domain-Specific Agents]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/sales-results|Sales results]] · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-d459af0de7b3|The Future Is Domain-Specific Agents]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sales-to-spreadsheet-workflow|Sales-to-spreadsheet workflow]] **has step** this entity · illustration · [[AI Engineer - Knowledge Graph/Graph/Sources/schroeder-domain-specific-agents-2026#^a-43705e404f42|The Future Is Domain-Specific Agents]]
