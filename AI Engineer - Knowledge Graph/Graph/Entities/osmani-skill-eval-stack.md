---
type: kg-entity
kg_id: osmani-skill-eval-stack
entity_kind: method
aliases: ["Osmani three-tier skill evaluation system"]
tags: ["kg/method", "topic/evaluation", "topic/agent-skills"]
---
# Osmani three-tier skill evaluation system

Separate static validation, offline routing proxy, and optional behavioral runs.

## Outgoing

- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-behavioral-eval|Osmani Tier 3 behavioral runs]] · description · basis = Full JSON trace in disposable repo with skills and fixtures. Opt-in rather than CI. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-6021d7719791|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-routing-ranker|Osmani Tier 2 routing ranker]] · description · method = Stem and alias terms, double-weight names, cosine rank against all skill descriptions. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-7a275767666f|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-structure-validation|Osmani Tier 1 structural validation]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-2f795a734d02|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-58c4201b33f0|Agent Skills Architecture: A Bottom-Up Analysis]]
