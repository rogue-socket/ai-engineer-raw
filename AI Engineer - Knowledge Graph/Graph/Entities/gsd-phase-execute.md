---
type: kg-entity
kg_id: gsd-phase-execute
entity_kind: step
aliases: ["Execute plans in dependency waves"]
tags: ["kg/step", "topic/orchestration"]
---
# Execute plans in dependency waves

Dispatch worker roles and reconcile completed work per wave.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-host-artifact-reconciliation|GSD artifact-based worker completion]] · description · cases = Sequential inline execution for unreliable Copilot completion. On Codex check persisted results after turn_aborted. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-5c1adc4aa036|GSD Core Architecture: A Bottom-Up Analysis]]
- **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-plan-file|GSD PLAN.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-42e4fa330658|GSD Core Architecture: A Bottom-Up Analysis]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-verify|Verify workflow output]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-dbd60530f197|GSD Core Architecture: A Bottom-Up Analysis]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-summary-file|GSD SUMMARY.md]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-aef72e1b7ba4|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-dispatch-resolver|GSD runtime role dispatch resolver]] · description · hosts = Named roles on Claude Code and OpenCode; generic buckets on kimi-code; inline fallback where required. · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-ef086d9ab075|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-host-contract|GSD loop host declaration]] · description · points = ['execute:pre', 'execute:wave:pre', 'execute:wave:post', 'execute:post'] · roles = ['executor', 'verifier', 'code-reviewer'] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-7f59895a8f54|GSD Core Architecture: A Bottom-Up Analysis]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-b42429fc94a1|GSD Core Architecture: A Bottom-Up Analysis]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-d323cdfe9ed2|GSD Core Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-plan|Plan units of work]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/opengsd-core-architecture#^a-c8c1f5dc23f1|GSD Core Architecture: A Bottom-Up Analysis]]
