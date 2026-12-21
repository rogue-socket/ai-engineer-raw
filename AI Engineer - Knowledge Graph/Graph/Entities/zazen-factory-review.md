---
type: kg-entity
kg_id: zazen-factory-review
entity_kind: step
aliases: ["Perform specialist verification"]
tags: ["kg/step", "topic/verification", "topic/software-factories"]
---
# Perform specialist verification

Check security, UX, UI design, or code concerns with review agents.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · review specialties = ['security', 'UX', 'UI design', 'code'] · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-705060e4f057|Build Your Own AI Software Factory with Claude Code]]
- **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-approval|Assess release and merge eligibility]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Review has a result ready for approval handling. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-006c04c87fa4|Build Your Own AI Software Factory with Claude Code]]
- **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-build|Implement the specification]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · condition = Review requests changes and the rework cap has not been reached. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-f10a751e5b52|Build Your Own AI Software Factory with Claude Code]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-build|Implement the specification]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-e185e59649fd|Build Your Own AI Software Factory with Claude Code]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-feature-loop|ZazenCodes feature change workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-48a27ac2b3f7|Build Your Own AI Software Factory with Claude Code]]
