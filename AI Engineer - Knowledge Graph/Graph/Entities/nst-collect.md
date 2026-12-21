---
type: kg-entity
kg_id: nst-collect
entity_kind: step
aliases: ["Collect reward and state sequence"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Collect reward and state sequence

Sample policy actions and retain rewards and states through the required horizon or termination.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-target|Construct n-step return]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-57511d9c2eab|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-d98febaa08a4|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/nst-update|Update the delayed state estimate]] **repeats** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · condition = Continue simulation or drain outstanding episode updates after termination. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-48c62f179150|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
