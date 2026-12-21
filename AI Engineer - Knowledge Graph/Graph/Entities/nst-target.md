---
type: kg-entity
kg_id: nst-target
entity_kind: step
aliases: ["Construct n-step return"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Construct n-step return

Discount the observed rewards and add the later state-value estimate if the horizon precedes termination.

## Outgoing

- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-update|Update the delayed state estimate]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-b334df12a850|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-2d28fc26df4b|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/nst-collect|Collect reward and state sequence]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-57511d9c2eab|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
