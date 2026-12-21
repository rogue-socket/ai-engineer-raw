---
type: kg-entity
kg_id: calibration-compare-judgments
entity_kind: step
aliases: ["Compare automated and expert judgments"]
tags: ["kg/step", "topic/rl-environments"]
---
# Compare automated and expert judgments

Examine discrepancies across legitimate solutions and common errors.

## Outgoing

- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/expert-judgment|Domain-expert judgment]] · description · also consumes = Automated rubric scores from the same attempts. · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-a2181e11dafa|RL Environments Explained]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-expert-review|Obtain expert assessment]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-0f2257ed9d16|RL Environments Explained]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/calibration-score-sample|Score sampled attempts]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-7fb739fa312b|RL Environments Explained]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifier-calibration|Verifier calibration]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/foody-rl-environments-2026#^a-4580574abf68|RL Environments Explained]]
