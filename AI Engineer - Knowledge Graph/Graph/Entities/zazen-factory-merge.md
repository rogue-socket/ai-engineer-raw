---
type: kg-entity
kg_id: zazen-factory-merge
entity_kind: step
aliases: ["Merge an approved change"]
tags: ["kg/step", "topic/software-factories"]
---
# Merge an approved change

Merge the release-eligible outcome when the approval condition allows it.

## Outgoing

- **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-transient-state-policy|ZazenCodes transient factory artifact policy]] · reported · failure example = A dirty backlog.md or clean-working-tree precondition could block merge. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-cf60018a317c|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Approval rules allow an automatic merge for this reviewed change. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-df665ffc6fa2|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-46d030fd628c|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|Escalate a sensitive change]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = An authorized person approves and merge requirements still hold. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-9806b92c48b6|Build Your Own AI Software Factory with Claude Code]]
