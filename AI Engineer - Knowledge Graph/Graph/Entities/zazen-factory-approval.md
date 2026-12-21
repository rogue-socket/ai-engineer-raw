---
type: kg-entity
kg_id: zazen-factory-approval
entity_kind: step
aliases: ["Assess release and merge eligibility"]
tags: ["kg/step", "topic/software-factories", "topic/agent-safety"]
---
# Assess release and merge eligibility

Classify whether the change can merge or needs human approval.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|Escalate a sensitive change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = The change is high-risk or a human judgment boundary is reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-48953ec6cdf3|Build Your Own AI Software Factory with Claude Code]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-merge|Merge an approved change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Approval rules allow an automatic merge for this reviewed change. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-df665ffc6fa2|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-653df1ecf338|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-review|Perform specialist verification]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Review has a result ready for approval handling. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-006c04c87fa4|Build Your Own AI Software Factory with Claude Code]]
