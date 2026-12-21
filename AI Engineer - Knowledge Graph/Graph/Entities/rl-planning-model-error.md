---
type: kg-entity
kg_id: rl-planning-model-error
entity_kind: problem
aliases: ["Planning model error"]
tags: ["kg/problem", "topic/reinforcement-learning"]
---
# Planning model error

The learned model can give misleading consequences and cause the planner to choose inferior or stale behavior.

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q-plus|Dyna-Q+]] **mitigates** this entity · description · mechanism = Admit untried actions to planning, initialized as zero-reward self-transitions before adding the exploration bonus. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-f929925c8964|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/dyna-q|Tabular Dyna-Q]] **warns about** this entity · description · conditions = An overly optimistic wrong model may be disproven during exploitation. A previously adequate model may never lead to a new shortcut. · [[AI Engineer - Knowledge Graph/Graph/Sources/sutton-barto-rlbook-ch08#^a-be161f18a129|Sutton and Barto · Planning and Learning with Tabular Methods (PDF 181–216)]]
