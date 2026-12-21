---
type: kg-entity
kg_id: osmani-routing-ranker
entity_kind: implementation
aliases: ["Osmani Tier 2 routing ranker"]
tags: ["kg/implementation", "topic/search-recommendations"]
---
# Osmani Tier 2 routing ranker

Deterministic custom TF-IDF proxy over skill names and descriptions.

## Outgoing

- **has value** 50 percent · reported · metric = description collision warning threshold · scope = Offline lexical routing proxy gate. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-4670c0a99d8d|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has value** 75 percent · reported · metric = description collision failure threshold · scope = Offline lexical routing proxy gate. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-154d3754373a|Agent Skills Architecture: A Bottom-Up Analysis]]
- **has value** 95 percent · reported · metric = minimum rank-one rate · scope = Offline lexical routing proxy gate. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-8cf6008e14c3|Agent Skills Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-eval-stack|Osmani three-tier skill evaluation system]] **has part** this entity · description · method = Stem and alias terms, double-weight names, cosine rank against all skill descriptions. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-agent-skills-architecture#^a-7a275767666f|Agent Skills Architecture: A Bottom-Up Analysis]]
