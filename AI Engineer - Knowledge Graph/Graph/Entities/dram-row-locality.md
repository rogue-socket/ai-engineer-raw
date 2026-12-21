---
type: kg-entity
kg_id: dram-row-locality
entity_kind: concept
aliases: ["DRAM row locality"]
tags: ["kg/concept", "topic/rl-case-studies"]
---
# DRAM row locality

Consecutive requests to an open memory row avoid additional precharge and activation.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/rl-dram-scheduler|RL DRAM scheduler]] **uses** this entity · description · components = DRAM stores bits in cells requiring refresh. Activate opens a row into the buffer; read/write can reuse the open row. The controller acts on a transaction queue under timing constraints. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch16#^a-1ea7b37f0b9b|Sutton and Barto · Applications and Case Studies (PDF 443–480)]]
