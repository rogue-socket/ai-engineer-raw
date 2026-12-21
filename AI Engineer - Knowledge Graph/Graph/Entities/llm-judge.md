---
type: kg-entity
kg_id: llm-judge
entity_kind: role
aliases: ["LLM judge"]
tags: ["kg/role", "topic/llm-evaluation", "topic/evaluation"]
---
# LLM judge

An LLM assigned to evaluate an output or trajectory under supplied criteria.

## Outgoing

- **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/reference-answer|Reference answer]] · description · role = Score alternative wording of agent answers against the expected answer. · context = ART·E · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-5914ce7c66ae|How to Train Your Agent]]
- **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/text-defined-artifact|Text-defined artifact]] · proposal · target scope = Agent candidates in this workflow · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-8ccf7e5256bc|Beating RL With Reflection]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-journey-rubric|Pinterest supported journey evaluation rubric]] · reported · scope = Independent evaluation prioritizes whether the activity log supports the label. · [[AI Engineer - Knowledge Graph/Graph/Sources/pinterest-activity-to-intent#^a-495c780ff757|From Activity to Intent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-online-scoring|Factory online scoring]] **uses** this entity · illustration · example = Detect redundant tests. · [[AI Engineer - Knowledge Graph/Graph/Sources/lloyd-warp-software-factory-2026#^a-6c3d967bafa3|How to Build a Software Factory That Improves Itself]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/judge-prompt-optimization|Judge prompt optimization]] **modifies** this entity · proposal · artifact = Judge prompt · [[AI Engineer - Knowledge Graph/Graph/Sources/agrawal-gepa-2026#^a-cb44c6a2dfe4|Beating RL With Reflection]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-replay|AI Discover offline request replay]] **uses** this entity · description · other checks = ['automated evaluators', 'human assessment'] · [[AI Engineer - Knowledge Graph/Graph/Sources/netflix-engineering-ai-discover#^a-d0d9d3857131|Engineering AI Discover]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] **uses** this entity · recommendation · scope = Prefer a distinct model family or panel and hold the tool configuration appropriate to the question. · [[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation#^a-3e4c670d6fad|Your SKILL.md Is 70% Stuff the Model Already Knows]]
