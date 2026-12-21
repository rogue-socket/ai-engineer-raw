---
type: kg-entity
kg_id: minimally-privileged-sandbox
entity_kind: rule
aliases: ["Task-limited sandbox privileges"]
tags: ["kg/rule", "topic/agent-safety", "topic/infrastructure"]
---
# Task-limited sandbox privileges

An isolated work environment holds only secrets or privileges needed for the particular task.

## Outgoing

- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/untrusted-input-prompt-risk|Untrusted input reaches an agent prompt]] · description · effect = Limit the resources reachable if a run is compromised. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-fe664acd15f5|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] **enforces** this entity · illustration · organization = Vercel · scope = Only secrets needed by the specific task. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-systems#^a-842572d3e34b|Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)]]
