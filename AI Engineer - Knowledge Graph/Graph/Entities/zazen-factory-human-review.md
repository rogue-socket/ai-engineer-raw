---
type: kg-entity
kg_id: zazen-factory-human-review
entity_kind: step
aliases: ["Escalate a sensitive change"]
tags: ["kg/step", "topic/software-factories", "topic/human-judgment"]
---
# Escalate a sensitive change

Wait for an authorized person to review and approve the change.

## Outgoing

- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-merge|Merge an approved change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = An authorized person approves and merge requirements still hold. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-9806b92c48b6|Build Your Own AI Software Factory with Claude Code]]
- **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · description · risky examples = ['billing', 'course access', 'blog-cache invalidation'] · prompt = A person approves through the project /factory skill. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-d669a86324b7|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] **branches to** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = The change is high-risk or a human judgment boundary is reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-48953ec6cdf3|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-2aa951b405f6|Build Your Own AI Software Factory with Claude Code]]
