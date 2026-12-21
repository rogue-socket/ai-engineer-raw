---
type: kg-entity
kg_id: nst-update
entity_kind: step
aliases: ["Update the delayed state estimate"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Update the delayed state estimate

Move the value toward that target for the state n steps back.

## Outgoing

- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/nst-collect|Collect reward and state sequence]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · condition = Continue simulation or drain outstanding episode updates after termination. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-48c62f179150|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-19bd62cfa333|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/nst-target|Construct n-step return]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/n-step-td|n-step TD prediction]] · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch07#^a-b334df12a850|Sutton and Barto · n-step Bootstrapping (PDF 163–180)]]
