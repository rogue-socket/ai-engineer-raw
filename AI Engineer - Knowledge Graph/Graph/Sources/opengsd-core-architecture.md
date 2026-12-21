---
type: kg-source
kg_id: opengsd-core-architecture
document_key: "github.com/open-gsd/gsd-core"
raw_sha256: 00c0649d1ab651200e898efcf9caef847082946ebd3fd79f452fe5c09ace2a97
summary_sha256: 5096807a8877ef9cdfb621efd5369b6ca50cf0bbc5b1c05b0656a49bb6b84dea
source_kind: analysis
tags: ["kg/source", "source/analysis", "topic/orchestration", "topic/agent-harnesses", "topic/verification"]
source_url: "https://github.com/open-gsd/gsd-core"
published: null
---
# GSD Core Architecture: A Bottom-Up Analysis

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Raw note]] · [[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Structured note]]

[Published source](https://github.com/open-gsd/gsd-core)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/opengsd|OpenGSD]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] · reported · [[#Evidence r02|r02]] ^a-eacd3042edd4
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core-v123-snapshot|GSD Core 1.23.0 analysis snapshot]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] · observation · version = 1.23.0 · license = MIT · sampling = The vault analysis sampled large workflow and regression corpora and read architecture-critical files. · [[#Evidence r02|r02]] [[#Evidence s10|s10]] ^a-6ad3f67915c0
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-workflow-byte-ratchet|GSD workflow byte-budget ratchet]] · description · tiers = ['XL', 'LARGE', 'DEFAULT'] · source issues = ['597', '717'] · format = Markdown and YAML frontmatter. · verification detail = The note did not attribute enforcement to one exact linter rule. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r49|r49]] [[#Evidence r53|r53]] ^a-908e261ed483
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-workflow-byte-ratchet|GSD workflow byte-budget ratchet]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-conditional-workflow-read|GSD conditional workflow resource loading]] · description · example = Discuss phase keeps dispatcher, nine modes, and templates separate. · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r49|r49]] ^a-0c0dfd9aa7c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-conditional-workflow-read|GSD conditional workflow resource loading]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-eager-import-leak|Conditional eager-import context leak]] · description · exception = Always-MVP phase can eagerly import resources it always needs. · [[#Evidence r07|r07]] ^a-95d682e4a980
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-compact-agent-profile|GSD compact agent profile]] · description · scope = Most prompts have compact variants. The note reports an exception count and a split planner. · [[#Evidence r08|r08]] [[#Evidence r29|r29]] ^a-3ada66020745
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-fresh-agent-context|GSD fresh context per worker]] · description · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r16|r16]] [[#Evidence s01|s01]] [[#Evidence s04|s04]] ^a-a0cd57a57dfa
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-thin-orchestrator|GSD thin orchestrator]] · description · [[#Evidence r10|r10]] [[#Evidence r12|r12]] [[#Evidence r16|r16]] [[#Evidence s01|s01]] ^a-0254f612aee1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-file-based-handoff|GSD file-based handoff contract]] · description · [[#Evidence r10|r10]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s09|s09]] ^a-53d230b6f9b2
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-capability-default-policy|GSD capability default and consent]] · description · [[#Evidence r14|r14]] [[#Evidence r16|r16]] [[#Evidence r20|r20]] ^a-cb4482ecdebf
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-layered-defense|GSD defense-in-depth principle]] · description · [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence r51|r51]] [[#Evidence s08|s08]] ^a-24b05f1313e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-tools-cli|GSD tools CLI]] · description · reason = Consolidates repeated shell commands from workflows, agent files and hooks. · [[#Evidence r17|r17]] [[#Evidence r53|r53]] [[#Evidence s05|s05]] ^a-123011332378
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-tools-cli|GSD tools CLI]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-lazy-cli-load|GSD CLI first-use module loading]] · reported · [[#Evidence r18|r18]] ^a-c08bf90bdd82
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-tools-cli|GSD tools CLI]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-routing-hub|GSD CommandRoutingHub]] · description · errors = ['UnknownCommand', 'InvalidArgs', 'HandlerRefusal', 'HandlerFailure', 'VerificationStatusInvalid'] · [[#Evidence r19|r19]] ^a-1444373fd0dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-command-router-migration|GSD command dispatcher migration]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-routing-hub|GSD CommandRoutingHub]] · reported · status = Family registry shipped; leaf table transition still staged under ADR-2346. · [[#Evidence r19|r19]] [[#Evidence r50|r50]] [[#Evidence s10|s10]] ^a-53e09901933f
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-routing-hub|GSD CommandRoutingHub]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-capability-registries|GSD capability dispatch registries]] · description · [[#Evidence r20|r20]] [[#Evidence r37|r37]] ^a-5ea00c9abafd
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-capability-registries|GSD capability dispatch registries]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-third-party-trust-boundary|GSD third-party capability trust boundary]] · description · source = ADR-1244; first-party directly resolved and external dispatch is project-scoped. · [[#Evidence r20|r20]] [[#Evidence r37|r37]] ^a-1b5913b24fd7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-routing-hub|GSD CommandRoutingHub]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-gate-result-contract|GSD GateResult contract]] · description · behavior = Gates own pure verdicts; router translates into output. · [[#Evidence r21|r21]] [[#Evidence r51|r51]] ^a-d03151bacca5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-gate-evaluation-scope|GSD evaluation scope resolver]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-single-derivation-owner|One owner per state or validation derivation]] · description · prior failure = Call sites chose incompatible commit/file intervals. · [[#Evidence r22|r22]] [[#Evidence r46|r46]] [[#Evidence r48|r48]] ^a-4b64733e8abc
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-gate-evaluation-scope|GSD evaluation scope resolver]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-scope-resolution-report|GSD gate scope resolution report]] · description · scope = Reports degraded or unresolvable scope without blocking. Caller owns consequence. · [[#Evidence r22|r22]] ^a-f0c77eece8fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · description · [[#Evidence r23|r23]] [[#Evidence r53|r53]] [[#Evidence s03|s03]] ^a-af878c00f902
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-host-contract|GSD loop host declaration]] · description · points = ['execute:pre', 'execute:wave:pre', 'execute:wave:post', 'execute:post'] · roles = ['executor', 'verifier', 'code-reviewer'] · [[#Evidence r24|r24]] [[#Evidence s03|s03]] ^a-7f59895a8f54
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-plan-file|GSD PLAN.md]] · description · [[#Evidence r24|r24]] [[#Evidence r27|r27]] ^a-42e4fa330658
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-summary-file|GSD SUMMARY.md]] · description · [[#Evidence r24|r24]] [[#Evidence r26|r26]] ^a-aef72e1b7ba4
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-dispatch-resolver|GSD runtime role dispatch resolver]] · description · hosts = Named roles on Claude Code and OpenCode; generic buckets on kimi-code; inline fallback where required. · [[#Evidence r25|r25]] [[#Evidence s05|s05]] ^a-ef086d9ab075
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-host-artifact-reconciliation|GSD artifact-based worker completion]] · description · cases = Sequential inline execution for unreliable Copilot completion. On Codex check persisted results after turn_aborted. · [[#Evidence r26|r26]] ^a-5c1adc4aa036
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-host-artifact-reconciliation|GSD artifact-based worker completion]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-summary-file|GSD SUMMARY.md]] · description · [[#Evidence r26|r26]] ^a-82e391ed8be9
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] · description · [[#Evidence r27|r27]] [[#Evidence s04|s04]] [[#Evidence s07|s07]] ^a-b42429fc94a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-fresh-agent-context|GSD fresh context per worker]] · description · [[#Evidence r11|r11]] [[#Evidence r27|r27]] ^a-e86fd409dd3f
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] · description · coordination = Lock state updates. The orchestrator validates once per wave to avoid concurrent hook races. · [[#Evidence r27|r27]] ^a-ab4a14e74acb
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-adaptive-context-enrichment|GSD adaptive context enrichment]] · description · large context additions = ['prior summaries', 'phase research and context', 'broader requirements for verifiers'] · below threshold = Truncated, cache-friendly context. · [[#Evidence r28|r28]] [[#Evidence r49|r49]] [[#Evidence s04|s04]] ^a-643be0588d35
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-adaptive-context-enrichment|GSD adaptive context enrichment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-context-file|GSD CONTEXT.md]] · description · [[#Evidence r28|r28]] ^a-c3282b34d39e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-adaptive-context-enrichment|GSD adaptive context enrichment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-research-file|GSD RESEARCH.md]] · description · [[#Evidence r28|r28]] ^a-124d919a6e45
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-adaptive-context-enrichment|GSD adaptive context enrichment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-requirements-file|GSD REQUIREMENTS.md]] · description · [[#Evidence r28|r28]] ^a-556e07002e2a
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-thin-orchestrator|GSD thin orchestrator]] · description · [[#Evidence r29|r29]] ^a-1449598fe789
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-load|Load worker context]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-tools-cli|GSD tools CLI]] · description · [[#Evidence r29|r29]] ^a-dfe4aea4466e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-model|Resolve role and model]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · selection = opus, sonnet, haiku, or host inheritance by configured role profile. · [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence s05|s05]] ^a-ee9bb32a66a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-dispatch|Dispatch worker with scoped payload]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-agent-role-taxonomy|GSD worker role taxonomy]] · description · [[#Evidence r29|r29]] [[#Evidence r31|r31]] ^a-ee414bed0a64
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-host-artifact-reconciliation|GSD artifact-based worker completion]] · description · [[#Evidence r26|r26]] [[#Evidence r29|r29]] ^a-f7976a679ca0
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-persist|Persist updated workflow state]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-file|GSD STATE.md]] · description · [[#Evidence r29|r29]] ^a-65b4b593e295
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-fresh-agent-context|GSD fresh context per worker]] · description · parallelism = Four independent research roles feed one synthesizer. · [[#Evidence r32|r32]] ^a-c40092b533c2
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-synthesize|Synthesize research bundle]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-summary-file|GSD SUMMARY.md]] · description · [[#Evidence r32|r32]] ^a-0b60ce5feb67
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-requirements|Extract requirements]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-requirements-file|GSD REQUIREMENTS.md]] · description · [[#Evidence r32|r32]] ^a-fa01938659fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-roadmap|Write roadmap]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-roadmap-file|GSD ROADMAP.md]] · description · [[#Evidence r32|r32]] ^a-89d6e4ef1b39
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-initialize|Initialize project state]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-file|GSD STATE.md]] · description · [[#Evidence r32|r32]] ^a-a9cf17c05852
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-plan|Plan units of work]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-package-legitimacy-gate|GSD Package Legitimacy Gate]] · description · policy = Unverified proposals removed. Suspect or assumed packages flagged and kept. Retain an audit table. · [[#Evidence r32|r32]] [[#Evidence r33|r33]] ^a-8315b3686912
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-package-legitimacy-gate|GSD Package Legitimacy Gate]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-research-file|GSD RESEARCH.md]] · description · [[#Evidence r33|r33]] ^a-24b7422e93b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-host-contract|GSD loop host declaration]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-capability-fragment|GSD capability fragment]] · description · example = Multiple independent capability fragments attach to plan-pre without modifying workflow spine. · [[#Evidence r24|r24]] [[#Evidence r34|r34]] [[#Evidence r35|r35]] ^a-05abd8563a2c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-layered-defense|GSD defense-in-depth principle]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-hook-crash-contract|GSD hook crash-policy contract]] · description · exceptions = Two host adapters communicate block using JSON despite exit zero; policy handling is documented. · [[#Evidence r36|r36]] [[#Evidence r51|r51]] [[#Evidence s08|s08]] ^a-4ccdebac0374
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-review-consolidator|GSD code-review consolidator]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-review-evidence|Factory review evidence]] · description · scope = External Codex or agy findings are rechecked against actual source before REVIEW.md. · [[#Evidence r38|r38]] [[#Evidence r51|r51]] ^a-af62137498b2
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-file|GSD STATE.md]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] · definition · [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r45|r45]] [[#Evidence s06|s06]] ^a-2226795fc942
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] · description · [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r53|r53]] [[#Evidence s06|s06]] [[#Evidence s07|s07]] ^a-03239f856f52
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-single-derivation-owner|One owner per state or validation derivation]] · description · history = ADR-3180 read ownership, ADR-3408 write-side counterpart, ADR-3473 invariant layer. · [[#Evidence r46|r46]] [[#Evidence r48|r48]] ^a-c15bb1c57426
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-open|Open typed state transaction]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-transaction|GSD StateTransaction]] · description · exceptions = State sync or explicitly rebuilding after health repair discards prior state instead. · [[#Evidence r42|r42]] ^a-c7d2e1d51e6b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-derive|Derive metadata from state body]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-file|GSD STATE.md]] · description · authoritative part = body · derived part = frontmatter · [[#Evidence r40|r40]] ^a-98a02ae96f1f
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-preserve|Apply policy per state field]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-field-preservation|GSD field preservation policies]] · description · previous policy = clear was removed, no policy row or executor. · [[#Evidence r41|r41]] [[#Evidence r50|r50]] ^a-487dee3055e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-report|Report persisted state changes]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-updated-results|GSD persisted updated-field report]] · description · exclusion = Automatic last_updated cannot prove a real patch. state_head reports a truly changed head. · [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-2a2d1b1afd59
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-contract|GSD state write contract]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-architecture-decisions|GSD architecture decision chain]] · description · requirement = Implementation divergence from the normative contract is a code defect. · [[#Evidence r45|r45]] [[#Evidence r46|r46]] [[#Evidence r48|r48]] [[#Evidence r50|r50]] ^a-f84041d16b68
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core|GSD Core]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-pi-adapter|GSD Pi runtime adapter]] · description · [[#Evidence r47|r47]] ^a-297b51c27ac1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-pi-adapter|GSD Pi runtime adapter]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/pi-coding-agent|Pi coding agent]] · description · distribution = Parallel archive of agents and skills to Pi beside other hosts. · [[#Evidence r47|r47]] ^a-8e7f28c2bef7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-discuss|Discuss workflow context]] · description · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-6a5f828daebe
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-plan|Plan units of work]] · description · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-3cba712fe3b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] · description · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-d323cdfe9ed2
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-verify|Verify workflow output]] · description · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-ed10751ec47e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-ship|Ship verified work]] · description · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-70ac3500c843
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-discuss|Discuss workflow context]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-plan|Plan units of work]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-dbc58c4bbab7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-plan|Plan units of work]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-c8c1f5dc23f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-execute|Execute plans in dependency waves]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-verify|Verify workflow output]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-dbd60530f197
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-verify|Verify workflow output]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-ship|Ship verified work]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-phase-delivery|GSD five-phase delivery workflow]] · condition = Verification and release gates permit shipping. · [[#Evidence r23|r23]] [[#Evidence s03|s03]] ^a-c520696aecee
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-load|Load worker context]] · description · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-3615b1e6c714
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-model|Resolve role and model]] · description · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-ca2bcee1a6b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-dispatch|Dispatch worker with scoped payload]] · description · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-9f347dd0dc03
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] · description · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-389ba640a203
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-persist|Persist updated workflow state]] · description · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-e3f5623b44b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-load|Load worker context]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-model|Resolve role and model]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-ee13b09d2974
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-model|Resolve role and model]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-dispatch|Dispatch worker with scoped payload]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-20c12a5b3ae1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-dispatch|Dispatch worker with scoped payload]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-6d7c8dff14bf
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-collect|Collect and reconcile worker output]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-worker-persist|Persist updated workflow state]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-orchestrator-worker-cycle|GSD orchestrator–worker cycle]] · [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-399d747a8558
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-research|Run independent project researches]] · description · [[#Evidence r32|r32]] ^a-effdaa38e359
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-synthesize|Synthesize research bundle]] · description · [[#Evidence r32|r32]] ^a-0e247e7950df
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-requirements|Extract requirements]] · description · [[#Evidence r32|r32]] ^a-3d4aa73cdfa4
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-roadmap|Write roadmap]] · description · [[#Evidence r32|r32]] ^a-a4f54946a7e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-approval|Request human approval]] · description · [[#Evidence r32|r32]] ^a-9afa16d23767
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-initialize|Initialize project state]] · description · [[#Evidence r32|r32]] ^a-e591cbd83d8e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-research|Run independent project researches]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-synthesize|Synthesize research bundle]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[#Evidence r32|r32]] ^a-2e0fc584e516
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-synthesize|Synthesize research bundle]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-requirements|Extract requirements]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[#Evidence r32|r32]] ^a-bce4dd07cbae
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-requirements|Extract requirements]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-roadmap|Write roadmap]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[#Evidence r32|r32]] ^a-cc73f8b75438
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-roadmap|Write roadmap]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-approval|Request human approval]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · [[#Evidence r32|r32]] ^a-df6485370d5d
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-approval|Request human approval]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-project-initialize|Initialize project state]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-new-project-workflow|GSD new-project workflow]] · condition = A human approves the roadmap. · [[#Evidence r32|r32]] ^a-7151b0535a31
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-open|Open typed state transaction]] · description · [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-08344b473ae5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-derive|Derive metadata from state body]] · description · [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-e659386b587e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-preserve|Apply policy per state field]] · description · [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-9f2c8e127d73
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-persist|Persist state under serialization]] · description · [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-cb4619cd0bc7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-report|Report persisted state changes]] · description · [[#Evidence r40|r40]] [[#Evidence r41|r41]] [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-4860cca4f7cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-open|Open typed state transaction]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-derive|Derive metadata from state body]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[#Evidence r40|r40]] [[#Evidence r42|r42]] ^a-1b645ba38c0a
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-derive|Derive metadata from state body]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-preserve|Apply policy per state field]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[#Evidence r41|r41]] ^a-7b2ac718edf3
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-preserve|Apply policy per state field]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-persist|Persist state under serialization]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[#Evidence r41|r41]] [[#Evidence r43|r43]] ^a-880c3a0d7b4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-persist|Persist state under serialization]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-report|Report persisted state changes]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-state-write-flow|GSD STATE.md write flow]] · [[#Evidence r43|r43]] [[#Evidence r44|r44]] ^a-b90827f1f348
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core-v123-snapshot|GSD Core 1.23.0 analysis snapshot]] **has value** 4669 files · reported · metric = repository inventory · scope = Snapshot counts in the vault analysis. · [[#Evidence r02|r02]] ^a-3b46e4460a63
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core-v123-snapshot|GSD Core 1.23.0 analysis snapshot]] **has value** 72 workflow spines · reported · metric = workflow files · scope = Snapshot counts in the vault analysis. · [[#Evidence r02|r02]] ^a-7391201ed436
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core-v123-snapshot|GSD Core 1.23.0 analysis snapshot]] **has value** 65 definitions · reported · metric = agents · scope = Snapshot counts in the vault analysis. · [[#Evidence r02|r02]] ^a-5243336a3204
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core-v123-snapshot|GSD Core 1.23.0 analysis snapshot]] **has value** 61 packages · reported · metric = capabilities · scope = Snapshot counts in the vault analysis. · [[#Evidence r02|r02]] ^a-de1c562e086c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-core-v123-snapshot|GSD Core 1.23.0 analysis snapshot]] **has value** 46 files · reported · metric = hooks · scope = Snapshot counts in the vault analysis. · [[#Evidence r02|r02]] ^a-a44f476839db
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-compact-agent-profile|GSD compact agent profile]] **has value** 50000 characters · reported · metric = planner limit imposed by some host runtimes · [[#Evidence r08|r08]] ^a-bfd68d70ce81
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-lazy-cli-load|GSD CLI first-use module loading]] **has value** 220 modules · reported · metric = startup imports · phase = before · approximate = True · [[#Evidence r18|r18]] ^a-39afb7ccd165
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-lazy-cli-load|GSD CLI first-use module loading]] **has value** 32 modules · reported · metric = startup imports · phase = after · [[#Evidence r18|r18]] ^a-73078b1e7ac1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-adaptive-context-enrichment|GSD adaptive context enrichment]] **has value** 500000 tokens · reported · metric = minimum configured context window for enrichment · scope = Threshold cited in the analyzed version. · [[#Evidence r28|r28]] ^a-d44760884602
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-wave-coordinator|GSD dependency-wave coordinator]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-resource-serialization|Shared resource serialization]] · description · [[#Evidence r27|r27]] ^a-93498515e7bb

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category and repository link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-eacd3042edd4|a-eacd3042edd4]] [[#^a-6ad3f67915c0|a-6ad3f67915c0]] [[#^a-3b46e4460a63|a-3b46e4460a63]] [[#^a-7391201ed436|a-7391201ed436]] [[#^a-5243336a3204|a-5243336a3204]] [[#^a-de1c562e086c|a-de1c562e086c]] [[#^a-a44f476839db|a-a44f476839db]]
- r03 · Raw 7–7 · How to read this note · navigation · Reading order and topic navigation.
- r04 · Raw 13–13 · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · [[#Evidence r04|evidence]] for [[#^a-908e261ed483|a-908e261ed483]]
- r05 · Raw 15–15 · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · [[#Evidence r05|evidence]] for [[#^a-908e261ed483|a-908e261ed483]]
- r06 · Raw 16–16 · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · [[#Evidence r06|evidence]] for [[#^a-908e261ed483|a-908e261ed483]] [[#^a-0c0dfd9aa7c5|a-0c0dfd9aa7c5]]
- r07 · Raw 17–17 · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · [[#Evidence r07|evidence]] for [[#^a-0c0dfd9aa7c5|a-0c0dfd9aa7c5]] [[#^a-95d682e4a980|a-95d682e4a980]]
- r08 · Raw 18–18 · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · [[#Evidence r08|evidence]] for [[#^a-3ada66020745|a-3ada66020745]] [[#^a-bfd68d70ce81|a-bfd68d70ce81]]
- r09 · Raw 20–20 · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · [[#Evidence r09|evidence]] for [[#^a-0c0dfd9aa7c5|a-0c0dfd9aa7c5]]
- r10 · Raw 26–26 · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · [[#Evidence r10|evidence]] for [[#^a-a0cd57a57dfa|a-a0cd57a57dfa]] [[#^a-0254f612aee1|a-0254f612aee1]] [[#^a-53d230b6f9b2|a-53d230b6f9b2]]
- r11 · Raw 28–28 · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · [[#Evidence r11|evidence]] for [[#^a-a0cd57a57dfa|a-a0cd57a57dfa]] [[#^a-e86fd409dd3f|a-e86fd409dd3f]]
- r12 · Raw 29–29 · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · [[#Evidence r12|evidence]] for [[#^a-0254f612aee1|a-0254f612aee1]]
- r13 · Raw 30–30 · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · [[#Evidence r13|evidence]] for [[#^a-53d230b6f9b2|a-53d230b6f9b2]]
- r14 · Raw 31–31 · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · [[#Evidence r14|evidence]] for [[#^a-cb4482ecdebf|a-cb4482ecdebf]]
- r15 · Raw 32–32 · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · [[#Evidence r15|evidence]] for [[#^a-24b05f1313e8|a-24b05f1313e8]]
- r16 · Raw 34–34 · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · [[#Evidence r16|evidence]] for [[#^a-a0cd57a57dfa|a-a0cd57a57dfa]] [[#^a-0254f612aee1|a-0254f612aee1]] [[#^a-53d230b6f9b2|a-53d230b6f9b2]] [[#^a-cb4482ecdebf|a-cb4482ecdebf]] [[#^a-24b05f1313e8|a-24b05f1313e8]]
- r17 · Raw 40–40 · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · [[#Evidence r17|evidence]] for [[#^a-123011332378|a-123011332378]]
- r18 · Raw 42–42 · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · [[#Evidence r18|evidence]] for [[#^a-c08bf90bdd82|a-c08bf90bdd82]] [[#^a-39afb7ccd165|a-39afb7ccd165]] [[#^a-73078b1e7ac1|a-73078b1e7ac1]]
- r19 · Raw 43–43 · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · [[#Evidence r19|evidence]] for [[#^a-1444373fd0dc|a-1444373fd0dc]] [[#^a-53e09901933f|a-53e09901933f]]
- r20 · Raw 44–44 · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · [[#Evidence r20|evidence]] for [[#^a-cb4482ecdebf|a-cb4482ecdebf]] [[#^a-5ea00c9abafd|a-5ea00c9abafd]] [[#^a-1b5913b24fd7|a-1b5913b24fd7]]
- r21 · Raw 45–45 · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · [[#Evidence r21|evidence]] for [[#^a-d03151bacca5|a-d03151bacca5]]
- r22 · Raw 46–46 · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · [[#Evidence r22|evidence]] for [[#^a-4b64733e8abc|a-4b64733e8abc]] [[#^a-f0c77eece8fc|a-f0c77eece8fc]]
- r23 · Raw 52–52 · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · [[#Evidence r23|evidence]] for [[#^a-af878c00f902|a-af878c00f902]] [[#^a-6a5f828daebe|a-6a5f828daebe]] [[#^a-3cba712fe3b1|a-3cba712fe3b1]] [[#^a-d323cdfe9ed2|a-d323cdfe9ed2]] [[#^a-ed10751ec47e|a-ed10751ec47e]] [[#^a-70ac3500c843|a-70ac3500c843]] [[#^a-dbc58c4bbab7|a-dbc58c4bbab7]] [[#^a-c8c1f5dc23f1|a-c8c1f5dc23f1]] [[#^a-dbd60530f197|a-dbd60530f197]] [[#^a-c520696aecee|a-c520696aecee]]
- r24 · Raw 54–54 · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · [[#Evidence r24|evidence]] for [[#^a-7f59895a8f54|a-7f59895a8f54]] [[#^a-42e4fa330658|a-42e4fa330658]] [[#^a-aef72e1b7ba4|a-aef72e1b7ba4]] [[#^a-05abd8563a2c|a-05abd8563a2c]]
- r25 · Raw 55–55 · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · [[#Evidence r25|evidence]] for [[#^a-ef086d9ab075|a-ef086d9ab075]]
- r26 · Raw 56–56 · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · [[#Evidence r26|evidence]] for [[#^a-aef72e1b7ba4|a-aef72e1b7ba4]] [[#^a-5c1adc4aa036|a-5c1adc4aa036]] [[#^a-82e391ed8be9|a-82e391ed8be9]] [[#^a-f7976a679ca0|a-f7976a679ca0]]
- r27 · Raw 57–57 · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · [[#Evidence r27|evidence]] for [[#^a-42e4fa330658|a-42e4fa330658]] [[#^a-b42429fc94a1|a-b42429fc94a1]] [[#^a-e86fd409dd3f|a-e86fd409dd3f]] [[#^a-ab4a14e74acb|a-ab4a14e74acb]] [[#^a-93498515e7bb|a-93498515e7bb]]
- r28 · Raw 58–58 · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · [[#Evidence r28|evidence]] for [[#^a-643be0588d35|a-643be0588d35]] [[#^a-c3282b34d39e|a-c3282b34d39e]] [[#^a-124d919a6e45|a-124d919a6e45]] [[#^a-556e07002e2a|a-556e07002e2a]] [[#^a-d44760884602|a-d44760884602]]
- r29 · Raw 64–64 · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · [[#Evidence r29|evidence]] for [[#^a-3ada66020745|a-3ada66020745]] [[#^a-1449598fe789|a-1449598fe789]] [[#^a-dfe4aea4466e|a-dfe4aea4466e]] [[#^a-ee9bb32a66a2|a-ee9bb32a66a2]] [[#^a-ee414bed0a64|a-ee414bed0a64]] [[#^a-f7976a679ca0|a-f7976a679ca0]] [[#^a-65b4b593e295|a-65b4b593e295]] [[#^a-3615b1e6c714|a-3615b1e6c714]] [[#^a-ca2bcee1a6b3|a-ca2bcee1a6b3]] [[#^a-9f347dd0dc03|a-9f347dd0dc03]] [[#^a-389ba640a203|a-389ba640a203]] [[#^a-e3f5623b44b5|a-e3f5623b44b5]] [[#^a-ee13b09d2974|a-ee13b09d2974]] [[#^a-20c12a5b3ae1|a-20c12a5b3ae1]] [[#^a-6d7c8dff14bf|a-6d7c8dff14bf]] [[#^a-399d747a8558|a-399d747a8558]]
- r30 · Raw 66–66 · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · [[#Evidence r30|evidence]] for [[#^a-ee9bb32a66a2|a-ee9bb32a66a2]] [[#^a-3615b1e6c714|a-3615b1e6c714]] [[#^a-ca2bcee1a6b3|a-ca2bcee1a6b3]] [[#^a-9f347dd0dc03|a-9f347dd0dc03]] [[#^a-389ba640a203|a-389ba640a203]] [[#^a-e3f5623b44b5|a-e3f5623b44b5]] [[#^a-ee13b09d2974|a-ee13b09d2974]] [[#^a-20c12a5b3ae1|a-20c12a5b3ae1]] [[#^a-6d7c8dff14bf|a-6d7c8dff14bf]] [[#^a-399d747a8558|a-399d747a8558]]
- r31 · Raw 67–67 · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · [[#Evidence r31|evidence]] for [[#^a-ee414bed0a64|a-ee414bed0a64]]
- r32 · Raw 68–68 · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · [[#Evidence r32|evidence]] for [[#^a-c40092b533c2|a-c40092b533c2]] [[#^a-0b60ce5feb67|a-0b60ce5feb67]] [[#^a-fa01938659fe|a-fa01938659fe]] [[#^a-89d6e4ef1b39|a-89d6e4ef1b39]] [[#^a-a9cf17c05852|a-a9cf17c05852]] [[#^a-8315b3686912|a-8315b3686912]] [[#^a-effdaa38e359|a-effdaa38e359]] [[#^a-0e247e7950df|a-0e247e7950df]] [[#^a-3d4aa73cdfa4|a-3d4aa73cdfa4]] [[#^a-a4f54946a7e5|a-a4f54946a7e5]] [[#^a-9afa16d23767|a-9afa16d23767]] [[#^a-e591cbd83d8e|a-e591cbd83d8e]] [[#^a-2e0fc584e516|a-2e0fc584e516]] [[#^a-bce4dd07cbae|a-bce4dd07cbae]] [[#^a-cc73f8b75438|a-cc73f8b75438]] [[#^a-df6485370d5d|a-df6485370d5d]] [[#^a-7151b0535a31|a-7151b0535a31]]
- r33 · Raw 69–69 · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · [[#Evidence r33|evidence]] for [[#^a-8315b3686912|a-8315b3686912]] [[#^a-24b7422e93b3|a-24b7422e93b3]]
- r34 · Raw 75–75 · Layer 5: The Cross-Cutting Injection System — Capabilities, Fragments, and Hooks · [[#Evidence r34|evidence]] for [[#^a-05abd8563a2c|a-05abd8563a2c]]
- r35 · Raw 78–78 · 5a. Capability fragments as named pipeline injection points · [[#Evidence r35|evidence]] for [[#^a-05abd8563a2c|a-05abd8563a2c]]
- r36 · Raw 81–81 · 5b. Hooks and a declared, non-defaultable crash policy · [[#Evidence r36|evidence]] for [[#^a-4ccdebac0374|a-4ccdebac0374]]
- r37 · Raw 82–82 · 5b. Hooks and a declared, non-defaultable crash policy · [[#Evidence r37|evidence]] for [[#^a-5ea00c9abafd|a-5ea00c9abafd]] [[#^a-1b5913b24fd7|a-1b5913b24fd7]]
- r38 · Raw 83–83 · 5b. Hooks and a declared, non-defaultable crash policy · [[#Evidence r38|evidence]] for [[#^a-af62137498b2|a-af62137498b2]]
- r39 · Raw 89–89 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r39|evidence]] for [[#^a-2226795fc942|a-2226795fc942]]
- r40 · Raw 91–91 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r40|evidence]] for [[#^a-2226795fc942|a-2226795fc942]] [[#^a-03239f856f52|a-03239f856f52]] [[#^a-98a02ae96f1f|a-98a02ae96f1f]] [[#^a-08344b473ae5|a-08344b473ae5]] [[#^a-e659386b587e|a-e659386b587e]] [[#^a-9f2c8e127d73|a-9f2c8e127d73]] [[#^a-cb4619cd0bc7|a-cb4619cd0bc7]] [[#^a-4860cca4f7cb|a-4860cca4f7cb]] [[#^a-1b645ba38c0a|a-1b645ba38c0a]]
- r41 · Raw 93–93 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r41|evidence]] for [[#^a-03239f856f52|a-03239f856f52]] [[#^a-487dee3055e7|a-487dee3055e7]] [[#^a-08344b473ae5|a-08344b473ae5]] [[#^a-e659386b587e|a-e659386b587e]] [[#^a-9f2c8e127d73|a-9f2c8e127d73]] [[#^a-cb4619cd0bc7|a-cb4619cd0bc7]] [[#^a-4860cca4f7cb|a-4860cca4f7cb]] [[#^a-7b2ac718edf3|a-7b2ac718edf3]] [[#^a-880c3a0d7b4e|a-880c3a0d7b4e]]
- r42 · Raw 94–94 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r42|evidence]] for [[#^a-c7d2e1d51e6b|a-c7d2e1d51e6b]] [[#^a-08344b473ae5|a-08344b473ae5]] [[#^a-e659386b587e|a-e659386b587e]] [[#^a-9f2c8e127d73|a-9f2c8e127d73]] [[#^a-cb4619cd0bc7|a-cb4619cd0bc7]] [[#^a-4860cca4f7cb|a-4860cca4f7cb]] [[#^a-1b645ba38c0a|a-1b645ba38c0a]]
- r43 · Raw 95–95 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r43|evidence]] for [[#^a-2a2d1b1afd59|a-2a2d1b1afd59]] [[#^a-08344b473ae5|a-08344b473ae5]] [[#^a-e659386b587e|a-e659386b587e]] [[#^a-9f2c8e127d73|a-9f2c8e127d73]] [[#^a-cb4619cd0bc7|a-cb4619cd0bc7]] [[#^a-4860cca4f7cb|a-4860cca4f7cb]] [[#^a-880c3a0d7b4e|a-880c3a0d7b4e]] [[#^a-b90827f1f348|a-b90827f1f348]]
- r44 · Raw 96–96 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r44|evidence]] for [[#^a-2a2d1b1afd59|a-2a2d1b1afd59]] [[#^a-08344b473ae5|a-08344b473ae5]] [[#^a-e659386b587e|a-e659386b587e]] [[#^a-9f2c8e127d73|a-9f2c8e127d73]] [[#^a-cb4619cd0bc7|a-cb4619cd0bc7]] [[#^a-4860cca4f7cb|a-4860cca4f7cb]] [[#^a-b90827f1f348|a-b90827f1f348]]
- r45 · Raw 97–97 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r45|evidence]] for [[#^a-2226795fc942|a-2226795fc942]] [[#^a-f84041d16b68|a-f84041d16b68]]
- r46 · Raw 98–98 · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · [[#Evidence r46|evidence]] for [[#^a-4b64733e8abc|a-4b64733e8abc]] [[#^a-c15bb1c57426|a-c15bb1c57426]] [[#^a-f84041d16b68|a-f84041d16b68]]
- r47 · Raw 104–104 · Layer 7: Multi-Runtime Portability — the `pi/` Package as a Second Front Door · [[#Evidence r47|evidence]] for [[#^a-297b51c27ac1|a-297b51c27ac1]] [[#^a-8e7f28c2bef7|a-8e7f28c2bef7]]
- r48 · Raw 110–110 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r48|evidence]] for [[#^a-4b64733e8abc|a-4b64733e8abc]] [[#^a-c15bb1c57426|a-c15bb1c57426]] [[#^a-f84041d16b68|a-f84041d16b68]]
- r49 · Raw 111–111 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r49|evidence]] for [[#^a-908e261ed483|a-908e261ed483]] [[#^a-0c0dfd9aa7c5|a-0c0dfd9aa7c5]] [[#^a-643be0588d35|a-643be0588d35]]
- r50 · Raw 112–112 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r50|evidence]] for [[#^a-53e09901933f|a-53e09901933f]] [[#^a-487dee3055e7|a-487dee3055e7]] [[#^a-f84041d16b68|a-f84041d16b68]]
- r51 · Raw 113–113 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r51|evidence]] for [[#^a-24b05f1313e8|a-24b05f1313e8]] [[#^a-d03151bacca5|a-d03151bacca5]] [[#^a-4ccdebac0374|a-4ccdebac0374]] [[#^a-af62137498b2|a-af62137498b2]]
- r52 · Raw 115–115 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · metadata · Vault category and repository link.
- r53 · Raw 117–117 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r53|evidence]] for [[#^a-908e261ed483|a-908e261ed483]] [[#^a-123011332378|a-123011332378]] [[#^a-af878c00f902|a-af878c00f902]] [[#^a-03239f856f52|a-03239f856f52]]
- s01 · Structured 16–16 · Overview · [[#Evidence s01|evidence]] for [[#^a-a0cd57a57dfa|a-a0cd57a57dfa]] [[#^a-0254f612aee1|a-0254f612aee1]] [[#^a-53d230b6f9b2|a-53d230b6f9b2]]
- s02 · Structured 20–20 · Central claim · [[#Evidence s02|evidence]] for [[#^a-53d230b6f9b2|a-53d230b6f9b2]]
- s03 · Structured 24–24 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-af878c00f902|a-af878c00f902]] [[#^a-7f59895a8f54|a-7f59895a8f54]] [[#^a-6a5f828daebe|a-6a5f828daebe]] [[#^a-3cba712fe3b1|a-3cba712fe3b1]] [[#^a-d323cdfe9ed2|a-d323cdfe9ed2]] [[#^a-ed10751ec47e|a-ed10751ec47e]] [[#^a-70ac3500c843|a-70ac3500c843]] [[#^a-dbc58c4bbab7|a-dbc58c4bbab7]] [[#^a-c8c1f5dc23f1|a-c8c1f5dc23f1]] [[#^a-dbd60530f197|a-dbd60530f197]] [[#^a-c520696aecee|a-c520696aecee]]
- s04 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-a0cd57a57dfa|a-a0cd57a57dfa]] [[#^a-b42429fc94a1|a-b42429fc94a1]] [[#^a-643be0588d35|a-643be0588d35]]
- s05 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-123011332378|a-123011332378]] [[#^a-ef086d9ab075|a-ef086d9ab075]] [[#^a-ee9bb32a66a2|a-ee9bb32a66a2]]
- s06 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-2226795fc942|a-2226795fc942]] [[#^a-03239f856f52|a-03239f856f52]]
- s07 · Structured 31–31 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-b42429fc94a1|a-b42429fc94a1]] [[#^a-03239f856f52|a-03239f856f52]]
- s08 · Structured 32–32 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-24b05f1313e8|a-24b05f1313e8]] [[#^a-4ccdebac0374|a-4ccdebac0374]]
- s09 · Structured 36–36 · Practical implications · [[#Evidence s09|evidence]] for [[#^a-53d230b6f9b2|a-53d230b6f9b2]]
- s10 · Structured 40–40 · Limitations and open questions · [[#Evidence s10|evidence]] for [[#^a-6ad3f67915c0|a-6ad3f67915c0]] [[#^a-53e09901933f|a-53e09901933f]]
- s11 · Structured 44–44 · Knowledge graph · navigation · Reading order and topic navigation.
- s12 · Structured 45–45 · Knowledge graph · navigation · Reading order and topic navigation.
- s13 · Structured 46–46 · Knowledge graph · navigation · Reading order and topic navigation.

### Evidence r02

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Opening · lines 3–3

> Here is a ground-up architecture analysis of **GSD Core** (`[https://github.com/open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)`), the open-source, "meta-prompting, context engineering, and spec-driven development system for AI coding agents" published under the **OpenGSD** org (MIT-licensed, npm package `@opengsd/gsd-core`, version 1.23.0 at the time of reading). This is a direct reading of the source rather than a summary of the README's marketing language: the top-level architecture document, the design-principles doc, the full `gsd-tools.cjs` CLI surface, a sample of the 72 workflow spines and their `detail/`/`modes/`/`steps/` satellite files, the 65 agent definitions and their `.compact.md` pairing, the 61 capability packages and their pipeline-injection fragments, the 46 hooks and their crash-policy contract, a sample of the ~300 gate/state/config modules under `src/`, and the alternate-runtime `pi/` package that re-exports the same agents and skills for a non-Claude host. The repository is large (4,669 files across `agents/`, `commands/`, `skills/`, `capabilities/`, `gsd-core/` (workflows, templates, references, bin), `src/`, `pi/`, `hooks/`, `eslint-rules/`, `scripts/`, `tests/`, and a long dated `.changeset/` changelog) — the near-duplicate bulk directories (`tests/`, `.changeset/`, the ~300-file TLA+-style regression corpora this scale implies) were sampled rather than exhausted, while every architecturally load-bearing file — `docs/ARCHITECTURE.md` in full, the design-principle definitions, the gate/state-machine modules, the hook contract, a matched agent/`.compact.md` pair, a matched command/skill pair, and a representative capability's fragment set — was read directly. Citations below are repo-relative file paths.

### Evidence r04

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · lines 13–13

> The system's basic currency is a Markdown file with YAML frontmatter, but what distinguishes GSD Core from a loose prompt library is that *file size itself* is a governed, versioned quantity, not an incidental property of how much someone felt like writing.

### Evidence r05

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · lines 15–15

> - **Workflows are byte-budgeted, not line-budgeted**, and the budget is tiered (XL/LARGE/DEFAULT) with specific issues (`#597`, `#717`) establishing the ceilings, because bytes — not lines — are what a context window actually spends (`docs/ARCHITECTURE.md`, Workflows subsection).

### Evidence r06

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · lines 16–16

> - **The ratchet only tightens.** A workflow that grows beyond its tier doesn't get a bigger tier — it gets decomposed: its per-mode bodies move into `workflows/<workflow>/modes/<mode>.md`, its templates into `workflows/<workflow>/templates/`, and shared knowledge into `gsd-core/references/`, leaving the parent file as a thin dispatcher that only `Read`s the mode/template files the current invocation actually needs (`docs/ARCHITECTURE.md`). `workflows/discuss-phase/` is named as the canonical instance: a dispatcher plus nine `modes/*.md` files (`power.md`, `all.md`, `auto.md`, `chain.md`, `text.md`, `batch.md`, `analyze.md`, `default.md`, `advisor.md`) and a `templates/` directory holding `CONTEXT.md`/`DISCUSSION-LOG.md`/`checkpoint.json` schemas read only when that specific output file is actually being written.

### Evidence r07

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · lines 17–17

> - **A known leak this pattern must guard against is named explicitly**: an `@`-import behind a conditional *still loads eagerly* in some runtimes (`#720`), so the planner/executor's MVP-only reference bodies (`planner-mvp-mode.md`, `user-story-template.md`, `skeleton-template.md`, `execute-mvp-tdd.md`) are `Read` conditionally rather than `@`-imported, so a non-MVP run never pays their context cost — except the dedicated `mvp-phase` workflow, which keeps eager imports because it is *always* MVP, so the conditional buys it nothing.

### Evidence r08

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · lines 18–18

> - **Agents split the same way, but two-dimensionally**: every `agents/*.md` has a paired `.compact.md`, and a large agent (the planner) was further decomposed from one monolithic file into a core agent plus three reference modules (`planner-gap-closure.md`, `planner-reviews.md`, `planner-revision.md`) specifically because it exceeded "the 50K character limit imposed by some runtimes" (`docs/ARCHITECTURE.md`, References subsection) — a hard, host-imposed ceiling, not a stylistic choice.

### Evidence r09

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 0: The Physical Unit — Files, Byte Budgets, and the Ratchet · lines 20–20

> The repeated shape across all of these: **the file-size budget is treated as a hard, externally-verifiable invariant** (checked, presumably, by something in the 45-file `eslint-rules/` set, sampled but not individually attributed here) rather than a style guideline — exactly the kind of "encode the lesson in structure, not more prose" move Pstack's `encode-lessons-in-structure` principle names, arrived at independently here from the opposite direction (bytes-in, not mistakes-observed).

### Evidence r10

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · lines 26–26

> `docs/ARCHITECTURE.md`'s own System Overview names five Design Principles before describing a single component, and reading the rest of the repository confirms they are not aspirational — each is traceable to a specific enforced mechanism elsewhere in this note:

### Evidence r11

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · lines 28–28

> 1. **Fresh Context Per Agent** — every spawned subagent gets a new context window; this is why the Wave Execution Model (Layer 3) exists at all, and why Adaptive Context Enrichment (Layer 3) is phrased as "when it would NOT otherwise fit."

### Evidence r12

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · lines 29–29

> 2. **Thin Orchestrators** — the orchestrator's job is coordinate, not execute; `execute-phase.md`'s own `<core_principle>` block states this almost verbatim: "Orchestrator coordinates, not executes. Each subagent loads the full execute-plan context."

### Evidence r13

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · lines 30–30

> 3. **File-Based State** — `STATE.md`, `PLAN.md`, `SUMMARY.md`, `CONTEXT.md`, `RESEARCH.md`, `ROADMAP.md`, `REQUIREMENTS.md` are the actual inter-agent communication channel, not conversation history; this is why the STATE.md write-path contract (Layer 6) is one of the most heavily ADR'd subsystems in the whole repo — the file *is* the API surface between agents that never share a context window.

### Evidence r14

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · lines 31–31

> 4. **Absent = Enabled** — a capability that isn't explicitly disabled is active by default; this shows up concretely in the capability dispatch registry (Layer 5), where a third-party capability needs a *consent gate* to be reachable, but a first-party one needs no flag at all to dispatch.

### Evidence r15

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · lines 32–32

> 5. **Defense in Depth** — no single gate is trusted alone; this is the thesis the entire `gate-*.cts` layer (Layer 6) and the hook crash-policy contract (Layer 5) both independently embody: a gate that returns `unreadable` is never silently treated as "clean," and a hook that crashes mid-check must have *declared in advance* whether that crash fails open or closed.

### Evidence r16

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 1: The Five Design Principles — the Axioms Everything Above Derives From · lines 34–34

> Everything from here up is these five principles, instantiated as actual code.

### Evidence r17

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · lines 40–40

> `gsd-core/bin/gsd-tools.cjs` is the single CLI entry point every workflow, agent, and hook goes through — this repo's direct analog to Pstack's `watch-pr`, except load-bearing for *every* operation rather than one playbook family. Its own header comment states its reason for existing plainly: it "replaces repetitive inline bash patterns across ~50 GSD command/workflow/agent files," centralizing config parsing, model resolution, phase lookup, git commits, and summary verification — i.e., it exists specifically so that workflow `.md` files can stay thin dispatchers (Design Principle 2) instead of each reimplementing the same bash.

### Evidence r18

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · lines 42–42

> - **Lazy, declared module loading, with the regression it fixes named in-line**: `gsd-tools.cjs` only `require()`s a module on first use (`#5865`) — a command loads what its own `main()` needs first (`cli-exit`, `io`, `project-root`, `project-context`, `cli-skew-check`, `active-workstream-store`, `cli-surface`) plus the capability-dispatch stack, and `runtime-identity` alone used to force roughly 220 `lib/` modules to load for *every* command; it now loads 32. This single number — 220 down to 32 — is the clearest quantified evidence in the whole repo that "thin orchestrator" is a runtime cost discipline, not just an architectural slogan.

### Evidence r19

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · lines 43–43

> - **Command routing went through a documented architectural reversal.** `CommandRoutingHub` (`gsd-core/bin/lib/command-routing-hub.cjs`) owns a no-throw pure-result contract (`hub.dispatch()` catches internally, returns `{ok: false, kind, ...typedPayload}`) over a closed error taxonomy (`UnknownCommand`, `InvalidArgs`, `HandlerRefusal`, `HandlerFailure`, `VerificationStatusInvalid`). But `docs/ARCHITECTURE.md` is explicit that the previous `runCommand` 73-case switch is *mid-dissolution* (ADR-2346, epic #2345) into a two-layer dispatch — families via a `commandFamilies` registry (already completed, ADR-959) and single-purpose leaf verbs via a table filling a prepared `_dispatchNonFamily` seam — and states the current-state description holds only "until each phase lands." The documentation discloses its own incompleteness rather than describing an idealized end-state as already true.

### Evidence r20

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · lines 44–44

> - **Capability-driven command dispatch is itself layered for trust** (`gsd-core/bin/gsd-tools.cjs`, ADR-1244 D7): a command family a capability declares is resolved in a strict order — first-party families (`graphify`, `intel`, `audit`) dispatch straight from the frozen, in-tree `capability-registry.cjs`; third-party/installed capabilities go through a second path (`dispatchOverlayCapabilityCommand`) that only lists a command root for a capability with a **committed ledger entry** (the consent gate) and `require()`s that capability's router **from that capability's own install root**, confined by basename validation plus `realpath` containment explicitly rejecting `..` traversal and symlink escape. This is called out as "the one point where third-party capability code executes" (`docs/ARCHITECTURE.md`) — third-party code execution is not a general capability of the system, it is one specific, narrowly-confined doorway.

### Evidence r21

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · lines 45–45

> - **Gates were pulled out of the router entirely and made pure.** Every `gsd-tools check <gate>` verb (`#5139`, epic #5056) is now a module that *returns a value*; the router's only job is turning that value into CLI output. Each gate (`gate-decision-coverage-plan`, `gate-ui-safety`, `gate-tdd-red-evidence`, `gate-schema-drift`, `gate-prohibition-enforcement`, and others) returns a `GateResult` — either a `GateVerdict` (outcome, block, a *frozen, ordered* payload) or a `GateUsageFailure` — from a shared `gate-verdict` module, and `GATE_FAILURE_CODE` is a closed enum of failure codes. This is `model-the-domain` in Pstack's vocabulary, arrived at independently: replace a scattered "does this gate pass" conditional sprinkled through a 73-case switch with one typed return value every caller handles identically.

### Evidence r22

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 2: The CLI Tool Layer — `gsd-tools.cjs` as the Shared Nervous System · lines 46–46

> - **"Which commits and files does a gate evaluate" has exactly one owner.** Before the Evaluation Scope Resolver (`src/gate-evaluation-scope.cts`, ADR-5057 §4) existed, `code-review`, `quick`, `execute-plan`, `execute-phase`, the code-reviewer agents, `ui-safety-gate`, `tdd-review-checkpoint`, `decision-coverage-verify`, and `verify schema-drift` *each derived their own answer* (`HEAD~1..HEAD` vs. `DIFF_BASE..HEAD` vs. `git log --all`) — and the answers disagreed with each other and with the work they meant to scope. The resolver is explicitly a resolver, not a policy: it always reports `block: false`; the caller alone decides what a `degraded` or `unresolvable` scope means. This is the single clearest documented instance in the repo of a bug class (N call sites independently reinventing the same derivation, silently diverging) being closed by declaring one owner — the same move ADR-3180 (cited again in Layer 6) generalizes.

### Evidence r23

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · lines 52–52

> `gsd-core/workflows/*.md` (72 files, one per `/gsd:<name>` command) are where the product's own README-level pitch — Discuss → Plan → Execute → Verify → Ship — actually lives as code, and reading `execute-phase.md` end to end (1,437 lines) shows the loop is considerably more load-bearing than the five-word phase list suggests.

### Evidence r24

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · lines 54–54

> - **A workflow declares its own hook-injection contract in its own header.** `execute-phase.md` opens with a structured comment block (`<!-- gsd:loop-host ... -->`) naming its injection points (`execute:pre`, `execute:wave:pre`, `execute:wave:post`, `execute:post`), the agent roles it dispatches (`executor`, `verifier`, `code-reviewer`), and its produced/consumed artifacts (`SUMMARY.md` / `PLAN.md`) — this is a workflow *declaring its own extension surface* as machine-parsable metadata at the very top of the file it governs, which is exactly what makes the capability-fragment injection system (Layer 5) possible without every capability needing to know the workflow's internals.

### Evidence r25

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · lines 55–55

> - **Runtime-aware dispatch is a resolved indirection, not a branch tree.** Rather than every workflow hand-coding "if Claude Code do X, if Copilot do Y," a workflow resolves the agent role it wants through `gsd_run query resolve-dispatch-type --requested <role>`: on a built-ins-only runtime (`kimi-code`, named as having exactly three built-in agent types) the role maps down to `coder`/`explore`/`plan` by suffix; on named-dispatch runtimes (Claude Code, OpenCode) the role passes through unchanged; the agent's actual persona still rides a separate per-role environment variable (`${AGENT_SKILLS_<ROLE>}`) regardless of which path resolved. Three structurally different host capabilities (full subagent types, three generic buckets, one process with no isolation at all) are unified behind one resolver call.

### Evidence r26

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · lines 56–56

> - **Each runtime's actual failure mode is named and handled differently, not papered over with one fallback.** `execute-phase.md`'s `<runtime_compatibility>` block states, concretely: Copilot's subagent spawning "does not reliably return completion signals," so the documented default is sequential inline execution rather than attempted parallelism; Codex's native subagent sessions "can end abnormally (`turn_aborted`) after the plan work is already committed," so completion there is decided by *artifact reconciliation* — SUMMARY.md existing plus matching recent commits — rather than trusting the session's own terminal state (`#4217`); and the general fallback rule is to treat a spawned agent as successful "based on spot-checks" (commits visible, SUMMARY.md exists) rather than block indefinitely on a completion signal that a given host may simply never send. This is `prove-it-works` applied at the level of *the orchestrator trusting its own subagents* — a signal from the host is not proof of completion; filesystem/git state is.

### Evidence r27

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · lines 57–57

> - **Wave-based parallel execution with explicit concurrency-safety carve-outs.** Plans within a phase are grouped into dependency waves (no-dependency plans run in parallel in Wave 1; a dependent plan waits for its wave); each executor gets a genuinely fresh context window containing only its own `PLAN.md` plus project/phase context (Design Principle 1, directly). Two specific concurrency hazards are handled, not just mentioned: parallel executors in one wave *skip pre-commit hooks* (the orchestrator validates once per wave, not once per executor, since the executors are concurrent and a hook race would otherwise either double-run or corrupt shared state) and `STATE.md` writes from parallel executors are *serialized behind a lockfile* rather than accepted concurrently.

### Evidence r28

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 3: The Workflow Layer — the Five-Phase Loop as Executable State Machines · lines 58–58

> - **Adaptive Context Enrichment is a measured threshold, not a vague "give it more if available."** The orchestrator reads `context_window` from config and conditionally enriches subagent prompts only when it is `>= 500,000` — at that point, executor agents additionally receive prior-wave `SUMMARY.md` files plus the phase's `CONTEXT.md`/`RESEARCH.md` (cross-plan awareness within a phase), and verifier agents additionally receive every `PLAN.md`/`SUMMARY.md`/`CONTEXT.md` plus `REQUIREMENTS.md` (history-aware verification). Below that threshold, prompts use truncated versions "with cache-friendly ordering to maximize context efficiency" — i.e., the same workflow file encodes two genuinely different prompt-construction strategies gated on a single numeric config read, rather than always sending the richer context and hoping it fits.

### Evidence r29

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · lines 64–64

> `docs/ARCHITECTURE.md`'s Orchestrator → Agent Pattern diagram names six concrete steps (load context via `gsd-tools.cjs init`, resolve model via `resolve-model`, spawn the agent with its prompt/context payload/model/tool permissions, collect the result, update state) — and the 65 files under `agents/*.md` (paired 1:1, mostly, with `.compact.md` variants; roughly 9 agents were observed to lack a compact pairing) are the prompt half of step 3.

### Evidence r30

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · lines 66–66

> - **Model assignment is resolved, not hardcoded per agent**, exactly mirroring Pstack's `pstack-models.mdc` policy-as-data pattern but reached independently: `gsd-tools.cjs resolve-model <agent-type>` returns `opus | sonnet | haiku | inherit` based on a profile, meaning a model-tier change across the whole system is a config edit, not a find-and-replace across 65 agent files.

### Evidence r31

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · lines 67–67

> - **Spawn categories are themselves a taxonomy, not a flat list of 65 interchangeable workers**: researchers, synthesizers, planners, checkers, executors, verifiers, and mappers are named as distinct spawn-pattern categories, each with its own parallelism rules (`explanation/multi-agent-orchestration.md`, referenced from `docs/ARCHITECTURE.md`) — the same "cluster workers by what kind of decision they make, not just what tool they use" move Pstack's principle/verb layering makes, here applied to agent roles instead of skill primitives.

### Evidence r32

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · lines 68–68

> - **The New Project Flow is a concrete instance of the fresh-context principle fanning out and back in**: four Project Researcher agents run in parallel, each producing one artifact (`STACK.md`, `FEATURES.md`, `ARCHITECTURE.md`, `PITFALLS.md`), funneling into one Research Synthesizer (`SUMMARY.md`) → requirements extraction (`REQUIREMENTS.md`) → a Roadmapper (`ROADMAP.md`) → human approval → `STATE.md` initialization. Four independent, parallel, narrowly-scoped reads collapse into one synthesis step before a human is asked to approve anything — the fan-out/fan-in shape repeats at the Phase Execution Flow level too (parallel Phase Researchers feeding one Package Legitimacy Gate-audited `RESEARCH.md`, consumed by one Planner).

### Evidence r33

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 4: The Agent Model — Orchestrator/Agent as an Explicit Six-Step Loop · lines 69–69

> - **The Package Legitimacy Gate is a specific, concrete defense against a specific LLM failure mode**: every package a Phase Researcher's `RESEARCH.md` recommends is checked against a registry-API verdict, with unverified packages marked `[SLOP]` and removed outright, `[SUS]`/`[ASSUMED]` packages flagged but kept, and an audit table written into `RESEARCH.md` itself — i.e., hallucinated or non-existent dependencies are caught *before* a plan is ever written against them, not after a build fails.

### Evidence r34

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 5: The Cross-Cutting Injection System — Capabilities, Fragments, and Hooks · lines 75–75

> This is the layer that makes "a workflow stays thin, and a feature extends it without editing it" (Design Principles 1+4 combined) actually mechanical, and it is implemented in two cooperating halves.

### Evidence r35

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · 5a. Capability fragments as named pipeline injection points · lines 78–78

> 61 `capabilities/*/` packages exist; roughly 19 are runtime-identity entries carrying only a `capability.json` (declaring which host/runtime they apply to, no behavior of their own), and roughly 11 ship actual `fragments/*.md` files keyed to specific pipeline injection points observed directly in the file tree: `research/fragments/plan-pre.md`, `assumption-delta/fragments/plan-pre.md`, `schema-gate/fragments/plan-pre.md`, `pattern-mapper/fragments/plan-pre.md` (all four hooking the *same* named point, `plan-pre`, each contributing an independent concern); `deep-verify/fragments/verify-pre.md`; `claude-orchestration/fragments/plan-post.md` and `external-job/fragments/plan-post.md`; `live-dom-uat/fragments/execute-wave-post.md` and `external-job/fragments/execute-wave-post.md`; `mempalace/fragments/capture-problems.md` and `mempalace/fragments/recall-discuss.md`; `ai-integration/fragments/api-coverage-plan-pre.md`; `advisor-prefilter/fragments/advisor-prefilter.md`. The named injection points this sample actually exercises — `plan-pre`, `plan-post`, `verify-pre`, `execute-wave-post` — line up exactly with the injection points `execute-phase.md`'s own header comment declares (`execute:pre`, `execute:wave:pre`, `execute:wave:post`, `execute:post`), confirming the workflow-header contract (Layer 3) is the actual mechanism, not incidental documentation. A capability is therefore a bundle of "when pipeline point X fires, inject this prose" rules — multiple unrelated capabilities (research, assumption-delta, schema-gate, pattern-mapper) can all hook `plan-pre` independently, each owning one concern, without any of them editing `plan-phase.md` itself.

### Evidence r36

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · 5b. Hooks and a declared, non-defaultable crash policy · lines 81–81

> `hooks/` (46 files) are the runtime-level enforcement layer — security hooks, specified separately in `reference/security-hooks.md` per the architecture doc — and the most structurally interesting single file in this half is `hooks/lib/hook-exit.js`, whose own module-header comment states the exact defect it was built to close (ADR-3889 Phase 7, `#3911`): an audit of every enforcement hook found each one ending its outer `try/catch` in one of two ways — some `process.exit(0)` (fail-open: a hook's own bug must never block a legitimate tool call), others `process.exit(2)` (fail-closed: a hook whose entire job is a security denial must not let its own bug wave the denial through) — and *both are legitimate policies for different hooks*, but a shared helper that silently defaulted to either would let a future hook inherit the wrong one by omission. The fix: `crash(onCrash, payload, stderrPayload?)` takes `onCrash` as a **required argument with no default**, drawn from a frozen two-value enum (`HOOK_ON_CRASH.ALLOW` / `.DENY`); an unrecognized value doesn't throw (which would unwind into the *caller's* own outer catch — the exact fail-open-by-accident hazard being removed) but terminates deterministically via `terminateNow('INTERNAL', ...)` naming the offending value, so a typo'd policy is debuggable on stderr instead of silently reinterpreted. Two hooks are named as deliberate exceptions to the whole scheme — `gsd-read-injection-scanner.js` and `gsd-cursor-subagent-start.js` — because their specific harnesses read the block decision from a JSON response body at exit 0, never from the exit code, so calling `deny()` on them would be meaningless; the exception is documented rather than silently tolerated.

### Evidence r37

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · 5b. Hooks and a declared, non-defaultable crash policy · lines 82–82

> - **Third-party capability trust is a three-part boundary, named as such**: consent (the committed ledger entry) + confinement (basename validation, `realpath` containment) + project-scope (`explanation/capability-trust-model.md`, cited directly from the dispatch code in Layer 2) — the same third-party-code-execution doorway described there is the single point where this trust model is actually exercised.

### Evidence r38

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · 5b. Hooks and a declared, non-defaultable crash policy · lines 83–83

> - **External reviewer lanes are corroborating input, never a second source of truth**: `/gsd-code-review`'s optional `--codex`/`--agy` reviewer lanes are dispatched through one interpreter (`dispatchReviewerLanes`, `src/reviewer-step-dispatch.cts`) with a fail-closed contract, but `gsd-code-reviewer` is named as "the sole consolidator" — it independently re-verifies every external claim against the actual source before writing anything to `REVIEW.md`. An external tool's claim is evidence to re-check, never a claim to pass through.

### Evidence r39

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 89–89

> If Pstack's deepest subsystem is a compiler (statechart), GSD Core's is a **conflict-resolution contract for a file two different processes can write without ever sharing a context window** — and `docs/ARCHITECTURE.md`'s own treatment of it is unusually long and careful relative to everything else in the doc, which is itself a signal of how much this one file's correctness matters to the rest of the system.

### Evidence r40

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 91–91

> The problem statement, stated directly: `STATE.md` carries the same fact in two places — YAML frontmatter and the document body — and **the body is authoritative**. Every write must therefore re-derive frontmatter from the body. This raises the actual question the subsystem exists to answer: when a re-derived value disagrees with the value already sitting in frontmatter, which one wins?

### Evidence r41

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 93–93

> - **`FIELD_CLASSIFICATION` (`src/state-transition.cts`) answers it per field**, not globally, via a declared `preservation` policy per field: `preserve-when-unchanged`, `preserve-always`, `preserve-if-placeholder`, or `derive`. `applyStatePreservation` executes this *after* `syncStateFrontmatter` has already re-derived the candidate value — so the preservation decision is made on a diff, not pre-emptively. A fifth policy, `clear`, is named specifically as **having been removed**: it is listed in the architecture doc's own history "until ADR-3408 §8.6's amendment removed it: no row used it and no executor existed for it" — the documentation discloses a reversal of its own prior design rather than silently updating the policy list, which is itself evidence this doc is kept in sync with the actual code rather than written once and left stale.

### Evidence r42

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 94–94

> - **The precondition a policy compares against is a type, not a convention** (ADR-3473 §8.6): every write opens a `StateTransaction` (`openStateTransaction()`), with one closed exception list — `state sync` and `/gsd-health --repair`'s factory reset use `rebuildStateTransaction()` instead, because those two operations' entire point is to discard the prior state as untrustworthy, so comparing against it would be self-defeating.

### Evidence r43

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 95–95

> - **A command's own `updated` array is computed from what was actually persisted, not from what the caller intended to write**, at dotted-leaf granularity (`progress.total_plans`, never the coarser `progress`; ADR-3473 §8.7) — this closes a specific, named defect: these arrays used to under-report, so a caller diffing them exactly should now expect *more* entries, and the newly-present ones are "the ones that really changed."

### Evidence r44

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 96–96

> - **One field is excluded from the `updated` contract for its provenance, not its policy** — `last_updated`, stamped on every single save regardless of what changed, is excluded because admitting it would make "is `updated` non-empty" (the system's definition of write success) *permanently true*, silently masking a patch where every real field failed to persist. `state_head`, by contrast, is deliberately **not** excluded, even though it too is recomputed on every save, because it only *changes* when the commit it records actually moved — so including it tells you something true, while including `last_updated` would not. This single paired example (one field excluded, a structurally similar field deliberately not excluded, each for a stated reason) is the clearest evidence in the whole repository that the write-path's rules were reasoned about field-by-field rather than applied as a blanket heuristic.

### Evidence r45

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 97–97

> - **The contract has a stated failure mode, named without hedging**: "Where the contract and the code disagree, the code is the defect" (ADR-3408). The normative document is explicitly privileged over whatever the implementation currently does, which only makes sense in a system that treats its ADRs as load-bearing rather than historical color.

### Evidence r46

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 6: The Deepest Subsystem — the `STATE.md` Write Path as a Typed Contract · lines 98–98

> - **This is the second of three applications of one reusable mechanism**: ADR-3408 (the write path) is named as "the write-side counterpart of ADR-3180" (the read-side single-owner-per-derivation mechanism — the same shape as the Evaluation Scope Resolver in Layer 2), and ADR-3473 (the invariant/precondition/enumeration layer sitting *outside* both) is named as "the third application of ADR-3180's mechanism, and the first whose success metric requires the guard surface to shrink as each seam lands." Three independently-numbered ADRs, each citing the prior one's mechanism by name rather than re-deriving it, is the architectural equivalent of Pstack's principle-skill cross-referencing (Layer 1 there) — except here the "principle" is a numbered design-record mechanism applied to progressively more of the same subsystem, and its own success metric is that the amount of ad hoc guarding code should measurably *decrease* over time, not just that new guards get added correctly.

### Evidence r47

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Layer 7: Multi-Runtime Portability — the `pi/` Package as a Second Front Door · lines 104–104

> Buried in the repository root, `pi/gsd.cjs` (1,481 lines) plus `pi/package-agents/*.md` (34 files, mirroring the `gsd-*` agent roster) and `pi/package-skills/*` is a second, parallel distribution channel: `package.json`'s own `pi.extensions` field registers `./pi/gsd.cjs` as a plugin for a distinct host runtime (the `pi-package` keyword, alongside `claude`, `claude-code`, `codex`, `codex-cli` in `package.json`'s keyword list, names it as its own integration target separate from Claude Code and Codex). Concretely, this package re-ships the same agent personas (`gsd-planner.md`, `gsd-executor.md`, `gsd-verifier.md`, `gsd-codebase-mapper.md`, and 30 others) and the same skill roster (`gsd-add-tests`, `gsd-execute-phase`, `gsd-discuss-phase`, and dozens more) as installable units for a host that isn't Claude Code at all — the same content the Claude-facing `agents/`/`skills/` directories serve, packaged a second time for a different install mechanism. Combined with the runtime-aware dispatch resolver (Layer 3) and the Copilot/Codex/kimi-code-specific fallback rules named in `execute-phase.md`, this confirms that "runtime portability" in GSD Core is not a documentation afterthought ("this should also work elsewhere") but a maintained, multi-surface distribution target: the same prompts, the same gates, and the same state-file contract are meant to run identically whether the host is Claude Code, Codex, Copilot, kimi-code, or the `pi` runtime, with every known divergence between those hosts named and handled at the specific call site where it actually bites, rather than assumed away.

### Evidence r48

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 110–110

> 1. **The ADR numbering itself is a legible audit trail of the architecture's own history, not just a filing convention.** Reading forward through the ADR citations in dependency order — ADR-959 (command families) → ADR-1244 (capability dispatch) → ADR-1671 (dynamic context management, spanning the context-predicate store, workflow fragmentization, and section manifest) → ADR-2346/epic #2345 (the in-progress `runCommand` dissolution) → ADR-2782 (reviewer lanes) → ADR-3180 (read-side single ownership) → ADR-3408 (write-side preservation) → ADR-3473 (invariants, the third application of ADR-3180's mechanism) → ADR-3889 (hook crash policy) → ADR-5057 (gate modules, with its own §4 producing both the evaluation-scope resolver *and* four of the 2025-generation gates) — shows a system that keeps *generalizing the same fix* ("one owner for this class of derivation/invariant/precondition") across progressively more of the codebase, each time citing the prior instance by number rather than re-justifying the idea from scratch. This is the closest structural analog to Pstack's principle-skill cross-referencing (Layer 1 there), except the unit being reused isn't a short prose rule a human reads, it's a numbered design decision a *linter or module* can be checked against.

### Evidence r49

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 111–111

> 2. **Every size/budget constraint traces to a named, external, often host-imposed limit, never an aesthetic preference.** The byte-budget ratchet (Layer 0) cites specific issues; the planner's 50K-character split cites "the limit imposed by some runtimes"; the `runtime_window >= 500,000` enrichment threshold (Layer 3) is a literal config read, not a vibe. The system treats context-window economics as a hard engineering constraint with measurable thresholds, the same register it treats correctness invariants in — "context rot" is operationalized as a budget to be verified against, not merely asserted as a problem in prose.

### Evidence r50

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 112–112

> 3. **Disclosure of incompleteness is itself a design habit, not an embarrassment to be hidden.** The `runCommand` dissolution is described as "Behavior-preserving; tracked phase-by-phase... The current-state description above holds until each phase lands" (Layer 2); the removed `clear` preservation policy is named as removed, with the reason it was removed (Layer 6); ADR-3473 states its own success metric requires the *guard surface to shrink*, i.e., the documentation commits to a measurable claim about its own future state rather than only describing the present. A reader auditing this system for drift between doc and code has, in multiple places, been handed the exact edge where drift is most likely and told what "correct" will look like once it resolves.

### Evidence r51

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 113–113

> 4. **The defense-in-depth principle is implemented as multiple independently-owned layers that each refuse to trust the layer below them, not as one big gate.** A gate module can report `unreadable`/`degraded` rather than silently defaulting to pass (Layer 2); a hook must declare its own crash policy rather than inherit a shared default (Layer 5); `STATE.md` writes compare against a typed transaction snapshot rather than trusting caller intent (Layer 6); an external reviewer lane's claim is re-verified from source rather than trusted (Layer 5). Each of these is a different subsystem, built by (presumably) different contributions over different ADR cycles, and they all independently arrive at the same shape: **a failure or uncertainty in one layer must be visible to the layer above it, never silently absorbed.**

### Evidence r53

[[AI Engineer - Raw/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 117–117

> This note directly covers a ground-up architecture reading of OpenGSD's GSD Core: the byte-budgeted file ratchet and the five Design Principles everything else derives from, the `gsd-tools.cjs` CLI's lazy-loading and command-routing history (220 modules down to 32), the five-phase workflow loop's runtime-aware dispatch and wave execution model, the orchestrator/agent spawn taxonomy and Package Legitimacy Gate, the capability-fragment pipeline-injection system paired with the hooks layer's non-defaultable crash-policy contract, the `STATE.md` write path's field-by-field preservation policy as a three-ADR-deep typed contract, the parallel `pi/` distribution channel for non-Claude-Code hosts, and the cross-cutting pattern of generalizing one "single owner" fix across progressively more of the codebase while explicitly disclosing where the documentation and the code have not yet caught up to each other.

### Evidence s01

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Overview · lines 16–16

> A source-level study of GSD Core as a stateful workflow system. Its five phases run on a combination of thin coordinators, fresh worker contexts, file-backed handoffs, and explicit hook and state contracts.

### Evidence s02

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Central claim · lines 20–20

> The architecture makes agent work auditable by defining what a workflow consumes, what it produces, and how state changes across separate sessions.

### Evidence s03

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Key concepts and mechanisms · lines 24–24

> - Discuss, plan, execute, verify, and ship are encoded as phase workflows. An execution phase declares its agents, artifacts, and hook points.

### Evidence s04

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Key concepts and mechanisms · lines 25–25

> - Independent plans can execute in waves. Workers start in fresh contexts, use file-backed artifacts to hand off work, and get additional context only under the configured policy.

### Evidence s05

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Key concepts and mechanisms · lines 26–26

> - A shared CLI resolves model roles and dispatches tools. Runtime capabilities affect the available execution strategy, including whether a host can coordinate parallel workers reliably.

### Evidence s06

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Key concepts and mechanisms · lines 27–27

> - `STATE.md` transactions derive frontmatter from the authoritative body and apply field-specific preservation policies. The reported changed fields come from the state actually persisted.

### Evidence s07

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Evidence and examples · lines 31–31

> - The note follows dependency waves through `execute-phase.md` and traces the state write path through named architecture decisions and transaction code.

### Evidence s08

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Evidence and examples · lines 32–32

> - Runtime hook crash policy and explicit unreadable or degraded outcomes illustrate defense in depth at the harness boundary.

### Evidence s09

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Practical implications · lines 36–36

> For work that spans sessions, define observable transitions and give workers the smallest context needed for their phase. Preserve important handoffs in artifacts a fresh session can inspect.

### Evidence s10

[[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|Source note]] · Limitations and open questions · lines 40–40

> The note describes a large project and includes transition work in progress. Features and guarantees depend on the runtime and project version.

<!-- kg-data
{
  "id": "opengsd-core-architecture",
  "raw": "GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core.md",
  "title": "GSD Core Architecture: A Bottom-Up Analysis",
  "source_kind": "analysis",
  "url": "https://github.com/open-gsd/gsd-core",
  "published": null,
  "entities": {
    "opengsd": [
      "OpenGSD",
      "organization",
      "Maintaining organization of GSD Core."
    ],
    "gsd-core": [
      "GSD Core",
      "implementation",
      "MIT-licensed meta-prompt and spec-driven workflow system described at npm version 1.23.0."
    ],
    "gsd-core-v123-snapshot": [
      "GSD Core 1.23.0 analysis snapshot",
      "artifact",
      "Vault source-level study of the repository, with some large directory sets sampled."
    ],
    "gsd-workflow-byte-ratchet": [
      "GSD workflow byte-budget ratchet",
      "rule",
      "Versioned workflow size ceilings require splitting oversized bodies into conditional resources."
    ],
    "gsd-conditional-workflow-read": [
      "GSD conditional workflow resource loading",
      "method",
      "Load a mode, template, or reference only when execution requires it."
    ],
    "gsd-eager-import-leak": [
      "Conditional eager-import context leak",
      "problem",
      "Some hosts load an import even within a conditional branch."
    ],
    "gsd-compact-agent-profile": [
      "GSD compact agent profile",
      "artifact",
      "Short variant of an agent prompt and separate supplementary references where necessary."
    ],
    "gsd-fresh-agent-context": [
      "GSD fresh context per worker",
      "rule",
      "Each spawned isolated worker starts in a fresh context and receives scoped artifacts."
    ],
    "gsd-thin-orchestrator": [
      "GSD thin orchestrator",
      "rule",
      "The orchestrator coordinates and delegates execution via shared utilities."
    ],
    "gsd-file-based-handoff": [
      "GSD file-based handoff contract",
      "rule",
      "Workflow artifacts and project files supply the durable communication surface."
    ],
    "gsd-capability-default-policy": [
      "GSD capability default and consent",
      "rule",
      "First-party capabilities default active unless disabled, and third-party dispatch requires recorded consent."
    ],
    "gsd-layered-defense": [
      "GSD defense-in-depth principle",
      "rule",
      "Independent gates, hooks, transaction contracts and review stages surface lower-layer failure."
    ],
    "gsd-tools-cli": [
      "GSD tools CLI",
      "implementation",
      "gsd-tools.cjs centralizes configuration, role resolution, Git operations, phases and verification."
    ],
    "gsd-lazy-cli-load": [
      "GSD CLI first-use module loading",
      "method",
      "Defer implementation dependencies to commands that use them."
    ],
    "gsd-routing-hub": [
      "GSD CommandRoutingHub",
      "implementation",
      "Returns a typed dispatch result under a closed error taxonomy."
    ],
    "gsd-command-router-migration": [
      "GSD command dispatcher migration",
      "process",
      "Incremental replacement of the long command switch with family and leaf dispatch tables."
    ],
    "gsd-capability-registries": [
      "GSD capability dispatch registries",
      "implementation",
      "Direct in-tree dispatch for first-party command families and restricted overlay path for installed capabilities."
    ],
    "gsd-gate-result-contract": [
      "GSD GateResult contract",
      "artifact",
      "A gate returns an ordered verdict or typed usage failure through shared code."
    ],
    "gsd-gate-evaluation-scope": [
      "GSD evaluation scope resolver",
      "implementation",
      "Single owner for identifying commits and files to evaluate, leaving policy to the consumer."
    ],
    "gsd-single-derivation-owner": [
      "One owner per state or validation derivation",
      "rule",
      "Centralize decisions about scope and state so independent consumers cannot silently diverge."
    ],
    "gsd-phase-delivery": [
      "GSD five-phase delivery workflow",
      "process",
      "Discuss, plan, execute, verify, then ship."
    ],
    "gsd-phase-discuss": [
      "Discuss workflow context",
      "step",
      "Develop project understanding and phase choices."
    ],
    "gsd-phase-plan": [
      "Plan units of work",
      "step",
      "Prepare independent or dependent plan artifacts."
    ],
    "gsd-phase-execute": [
      "Execute plans in dependency waves",
      "step",
      "Dispatch worker roles and reconcile completed work per wave."
    ],
    "gsd-phase-verify": [
      "Verify workflow output",
      "step",
      "Evaluate behavior and evidence against declared criteria."
    ],
    "gsd-phase-ship": [
      "Ship verified work",
      "step",
      "Advance work after verification under the relevant delivery policy."
    ],
    "gsd-phase-host-contract": [
      "GSD loop host declaration",
      "artifact",
      "Machine-readable phases declare extension points, role dispatch, and inputs and outputs."
    ],
    "gsd-plan-file": [
      "GSD PLAN.md",
      "artifact",
      "Executable plan scoped to an agent's work."
    ],
    "gsd-summary-file": [
      "GSD SUMMARY.md",
      "artifact",
      "Evidence of what a completed worker attempted and produced."
    ],
    "gsd-context-file": [
      "GSD CONTEXT.md",
      "artifact",
      "Project or phase context available to the relevant workers."
    ],
    "gsd-research-file": [
      "GSD RESEARCH.md",
      "artifact",
      "Research findings, including evaluated dependency recommendations."
    ],
    "gsd-roadmap-file": [
      "GSD ROADMAP.md",
      "artifact",
      "Planned sequence of phases derived from project requirements."
    ],
    "gsd-requirements-file": [
      "GSD REQUIREMENTS.md",
      "artifact",
      "Requirements extracted and carried to planning and verification."
    ],
    "gsd-dispatch-resolver": [
      "GSD runtime role dispatch resolver",
      "implementation",
      "Resolve agent roles to named, generic or inline execution per host."
    ],
    "gsd-host-artifact-reconciliation": [
      "GSD artifact-based worker completion",
      "method",
      "Confirm summary and matching recent commits when host terminal signals are ambiguous."
    ],
    "gsd-wave-coordinator": [
      "GSD dependency-wave coordinator",
      "implementation",
      "Fan out independent plans, serialize dependent plans and reconcile shared state."
    ],
    "gsd-adaptive-context-enrichment": [
      "GSD adaptive context enrichment",
      "rule",
      "Add broader project evidence when configured context window is large enough."
    ],
    "gsd-orchestrator-worker-cycle": [
      "GSD orchestrator–worker cycle",
      "process",
      "Load a scoped bundle, resolve role and model, dispatch, collect output, and update state."
    ],
    "gsd-worker-load": [
      "Load worker context",
      "step",
      "Use shared CLI to load project and phase context."
    ],
    "gsd-worker-model": [
      "Resolve role and model",
      "step",
      "Choose a worker role and model tier according to profile and host."
    ],
    "gsd-worker-dispatch": [
      "Dispatch worker with scoped payload",
      "step",
      "Start the selected role with permissions, model and artifact context."
    ],
    "gsd-worker-collect": [
      "Collect and reconcile worker output",
      "step",
      "Read results or visible artifacts to determine what completed."
    ],
    "gsd-worker-persist": [
      "Persist updated workflow state",
      "step",
      "Record the resulting state and evidence."
    ],
    "gsd-agent-role-taxonomy": [
      "GSD worker role taxonomy",
      "artifact",
      "Researcher, synthesizer, planner, checker, executor, verifier, mapper with differing spawn patterns."
    ],
    "gsd-new-project-workflow": [
      "GSD new-project workflow",
      "process",
      "Parallel research funnels into synthesis, requirements, roadmap, approval, and initial state."
    ],
    "gsd-project-research": [
      "Run independent project researches",
      "step",
      "Parallel researchers produce stack, features, architecture and pitfalls files."
    ],
    "gsd-project-synthesize": [
      "Synthesize research bundle",
      "step",
      "Merge research files into one decision-ready summary."
    ],
    "gsd-project-requirements": [
      "Extract requirements",
      "step",
      "Derive requirements from shared project understanding."
    ],
    "gsd-project-roadmap": [
      "Write roadmap",
      "step",
      "Produce planned phase roadmap from requirements."
    ],
    "gsd-project-approval": [
      "Request human approval",
      "step",
      "Obtain approval for the resulting project plan."
    ],
    "gsd-project-initialize": [
      "Initialize project state",
      "step",
      "Write the starting state following approval."
    ],
    "gsd-package-legitimacy-gate": [
      "GSD Package Legitimacy Gate",
      "implementation",
      "Check packages proposed in research against registry evidence before planning."
    ],
    "gsd-capability-fragment": [
      "GSD capability fragment",
      "artifact",
      "Capability-specific Markdown injected at a declared pipeline point."
    ],
    "gsd-hook-crash-contract": [
      "GSD hook crash-policy contract",
      "rule",
      "Hooks declare ALLOW or DENY at crash boundaries and invalid values fail visibly."
    ],
    "gsd-third-party-trust-boundary": [
      "GSD third-party capability trust boundary",
      "rule",
      "Dispatch external capabilities only with recorded consent, root confinement and project scope."
    ],
    "gsd-review-consolidator": [
      "GSD code-review consolidator",
      "agent",
      "Checks optional external review findings against source before producing the final review."
    ],
    "gsd-state-file": [
      "GSD STATE.md",
      "artifact",
      "File-backed workflow state whose document body is authoritative over redundant frontmatter."
    ],
    "gsd-state-write-contract": [
      "GSD state write contract",
      "rule",
      "Use a typed baseline, derive from the authoritative body, apply per-field preservation, and report actual persisted changes."
    ],
    "gsd-state-field-preservation": [
      "GSD field preservation policies",
      "rule",
      "Per-field policy of preserving always, preserving when unchanged or placeholder, or deriving fresh."
    ],
    "gsd-state-transaction": [
      "GSD StateTransaction",
      "artifact",
      "Typed prior-state snapshot for comparing normal changes, with separate rebuild procedure for discarded prior state."
    ],
    "gsd-state-updated-results": [
      "GSD persisted updated-field report",
      "artifact",
      "Reports real dotted-leaf changes, excluding automatic last_updated stamps but including actual head changes."
    ],
    "gsd-state-write-flow": [
      "GSD STATE.md write flow",
      "process",
      "Open baseline, derive candidate metadata, preserve applicable fields, persist, and return a truthful diff."
    ],
    "gsd-state-open": [
      "Open typed state transaction",
      "step",
      "Obtain precondition normally or rebuild it under explicit recovery."
    ],
    "gsd-state-derive": [
      "Derive metadata from state body",
      "step",
      "Construct candidate frontmatter from authoritative state text."
    ],
    "gsd-state-preserve": [
      "Apply policy per state field",
      "step",
      "Compare previous values and derived candidates according to each field's policy."
    ],
    "gsd-state-persist": [
      "Persist state under serialization",
      "step",
      "Write resolved state without letting parallel updates collide."
    ],
    "gsd-state-report": [
      "Report persisted state changes",
      "step",
      "Compute the real changed-field set after writing."
    ],
    "gsd-pi-adapter": [
      "GSD Pi runtime adapter",
      "implementation",
      "Second distribution surface re-exporting skills and personas under a Pi extension."
    ],
    "gsd-architecture-decisions": [
      "GSD architecture decision chain",
      "artifact",
      "Numbered decisions documenting changes, constraints, removed policies and reusable derivation ownership."
    ],
    "gsd-scope-resolution-report": [
      "GSD gate scope resolution report",
      "artifact",
      "Scope selection or degraded or unresolvable result. It lets the caller apply policy independently."
    ]
  },
  "claims": [
    [
      "opengsd",
      "publishes",
      "gsd-core",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "gsd-core-v123-snapshot",
      "evaluates",
      "gsd-core",
      "observation",
      [
        "r02",
        "s10"
      ],
      {
        "version": "1.23.0",
        "license": "MIT",
        "sampling": "The vault analysis sampled large workflow and regression corpora and read architecture-critical files."
      }
    ],
    [
      "gsd-core",
      "applies",
      "gsd-workflow-byte-ratchet",
      "description",
      [
        "r04",
        "r05",
        "r06",
        "r49",
        "r53"
      ],
      {
        "tiers": [
          "XL",
          "LARGE",
          "DEFAULT"
        ],
        "source_issues": [
          "597",
          "717"
        ],
        "format": "Markdown and YAML frontmatter.",
        "verification_detail": "The note did not attribute enforcement to one exact linter rule."
      }
    ],
    [
      "gsd-workflow-byte-ratchet",
      "uses",
      "gsd-conditional-workflow-read",
      "description",
      [
        "r06",
        "r07",
        "r09",
        "r49"
      ],
      {
        "example": "Discuss phase keeps dispatcher, nine modes, and templates separate."
      }
    ],
    [
      "gsd-conditional-workflow-read",
      "mitigates",
      "gsd-eager-import-leak",
      "description",
      [
        "r07"
      ],
      {
        "exception": "Always-MVP phase can eagerly import resources it always needs."
      }
    ],
    [
      "gsd-core",
      "contains",
      "gsd-compact-agent-profile",
      "description",
      [
        "r08",
        "r29"
      ],
      {
        "scope": "Most prompts have compact variants. The note reports an exception count and a split planner."
      }
    ],
    [
      "gsd-core",
      "applies",
      "gsd-fresh-agent-context",
      "description",
      [
        "r10",
        "r11",
        "r16",
        "s01",
        "s04"
      ]
    ],
    [
      "gsd-core",
      "applies",
      "gsd-thin-orchestrator",
      "description",
      [
        "r10",
        "r12",
        "r16",
        "s01"
      ]
    ],
    [
      "gsd-core",
      "applies",
      "gsd-file-based-handoff",
      "description",
      [
        "r10",
        "r13",
        "r16",
        "s01",
        "s02",
        "s09"
      ]
    ],
    [
      "gsd-core",
      "enforces",
      "gsd-capability-default-policy",
      "description",
      [
        "r14",
        "r16",
        "r20"
      ]
    ],
    [
      "gsd-core",
      "applies",
      "gsd-layered-defense",
      "description",
      [
        "r15",
        "r16",
        "r51",
        "s08"
      ]
    ],
    [
      "gsd-core",
      "has_part",
      "gsd-tools-cli",
      "description",
      [
        "r17",
        "r53",
        "s05"
      ],
      {
        "reason": "Consolidates repeated shell commands from workflows, agent files and hooks."
      }
    ],
    [
      "gsd-tools-cli",
      "applies",
      "gsd-lazy-cli-load",
      "reported",
      [
        "r18"
      ]
    ],
    [
      "gsd-tools-cli",
      "has_part",
      "gsd-routing-hub",
      "description",
      [
        "r19"
      ],
      {
        "errors": [
          "UnknownCommand",
          "InvalidArgs",
          "HandlerRefusal",
          "HandlerFailure",
          "VerificationStatusInvalid"
        ]
      }
    ],
    [
      "gsd-command-router-migration",
      "modifies",
      "gsd-routing-hub",
      "reported",
      [
        "r19",
        "r50",
        "s10"
      ],
      {
        "status": "Family registry shipped; leaf table transition still staged under ADR-2346."
      }
    ],
    [
      "gsd-routing-hub",
      "uses",
      "gsd-capability-registries",
      "description",
      [
        "r20",
        "r37"
      ]
    ],
    [
      "gsd-capability-registries",
      "enforces",
      "gsd-third-party-trust-boundary",
      "description",
      [
        "r20",
        "r37"
      ],
      {
        "source": "ADR-1244; first-party directly resolved and external dispatch is project-scoped."
      }
    ],
    [
      "gsd-routing-hub",
      "consumes",
      "gsd-gate-result-contract",
      "description",
      [
        "r21",
        "r51"
      ],
      {
        "behavior": "Gates own pure verdicts; router translates into output."
      }
    ],
    [
      "gsd-gate-evaluation-scope",
      "applies",
      "gsd-single-derivation-owner",
      "description",
      [
        "r22",
        "r46",
        "r48"
      ],
      {
        "prior_failure": "Call sites chose incompatible commit/file intervals."
      }
    ],
    [
      "gsd-gate-evaluation-scope",
      "produces",
      "gsd-scope-resolution-report",
      "description",
      [
        "r22"
      ],
      {
        "scope": "Reports degraded or unresolvable scope without blocking. Caller owns consequence."
      }
    ],
    [
      "gsd-core",
      "implements",
      "gsd-phase-delivery",
      "description",
      [
        "r23",
        "r53",
        "s03"
      ]
    ],
    [
      "gsd-phase-execute",
      "uses",
      "gsd-phase-host-contract",
      "description",
      [
        "r24",
        "s03"
      ],
      {
        "points": [
          "execute:pre",
          "execute:wave:pre",
          "execute:wave:post",
          "execute:post"
        ],
        "roles": [
          "executor",
          "verifier",
          "code-reviewer"
        ]
      }
    ],
    [
      "gsd-phase-execute",
      "consumes",
      "gsd-plan-file",
      "description",
      [
        "r24",
        "r27"
      ]
    ],
    [
      "gsd-phase-execute",
      "produces",
      "gsd-summary-file",
      "description",
      [
        "r24",
        "r26"
      ]
    ],
    [
      "gsd-phase-execute",
      "uses",
      "gsd-dispatch-resolver",
      "description",
      [
        "r25",
        "s05"
      ],
      {
        "hosts": "Named roles on Claude Code and OpenCode; generic buckets on kimi-code; inline fallback where required."
      }
    ],
    [
      "gsd-phase-execute",
      "applies",
      "gsd-host-artifact-reconciliation",
      "description",
      [
        "r26"
      ],
      {
        "cases": "Sequential inline execution for unreliable Copilot completion. On Codex check persisted results after turn_aborted."
      }
    ],
    [
      "gsd-host-artifact-reconciliation",
      "uses",
      "gsd-summary-file",
      "description",
      [
        "r26"
      ]
    ],
    [
      "gsd-phase-execute",
      "uses",
      "gsd-wave-coordinator",
      "description",
      [
        "r27",
        "s04",
        "s07"
      ]
    ],
    [
      "gsd-wave-coordinator",
      "enforces",
      "gsd-fresh-agent-context",
      "description",
      [
        "r11",
        "r27"
      ]
    ],
    [
      "gsd-wave-coordinator",
      "enforces",
      "gsd-state-write-contract",
      "description",
      [
        "r27"
      ],
      {
        "coordination": "Lock state updates. The orchestrator validates once per wave to avoid concurrent hook races."
      }
    ],
    [
      "gsd-wave-coordinator",
      "applies",
      "gsd-adaptive-context-enrichment",
      "description",
      [
        "r28",
        "r49",
        "s04"
      ],
      {
        "large_context_additions": [
          "prior summaries",
          "phase research and context",
          "broader requirements for verifiers"
        ],
        "below_threshold": "Truncated, cache-friendly context."
      }
    ],
    [
      "gsd-adaptive-context-enrichment",
      "uses",
      "gsd-context-file",
      "description",
      [
        "r28"
      ]
    ],
    [
      "gsd-adaptive-context-enrichment",
      "uses",
      "gsd-research-file",
      "description",
      [
        "r28"
      ]
    ],
    [
      "gsd-adaptive-context-enrichment",
      "uses",
      "gsd-requirements-file",
      "description",
      [
        "r28"
      ]
    ],
    [
      "gsd-orchestrator-worker-cycle",
      "applies",
      "gsd-thin-orchestrator",
      "description",
      [
        "r29"
      ]
    ],
    [
      "gsd-worker-load",
      "invokes",
      "gsd-tools-cli",
      "description",
      [
        "r29"
      ]
    ],
    [
      "gsd-worker-model",
      "applies",
      "model-capability-routing",
      "description",
      [
        "r29",
        "r30",
        "s05"
      ],
      {
        "selection": "opus, sonnet, haiku, or host inheritance by configured role profile."
      }
    ],
    [
      "gsd-worker-dispatch",
      "uses",
      "gsd-agent-role-taxonomy",
      "description",
      [
        "r29",
        "r31"
      ]
    ],
    [
      "gsd-worker-collect",
      "applies",
      "gsd-host-artifact-reconciliation",
      "description",
      [
        "r26",
        "r29"
      ]
    ],
    [
      "gsd-worker-persist",
      "modifies",
      "gsd-state-file",
      "description",
      [
        "r29"
      ]
    ],
    [
      "gsd-new-project-workflow",
      "applies",
      "gsd-fresh-agent-context",
      "description",
      [
        "r32"
      ],
      {
        "parallelism": "Four independent research roles feed one synthesizer."
      }
    ],
    [
      "gsd-project-synthesize",
      "produces",
      "gsd-summary-file",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-project-requirements",
      "produces",
      "gsd-requirements-file",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-project-roadmap",
      "produces",
      "gsd-roadmap-file",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-project-initialize",
      "produces",
      "gsd-state-file",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-phase-plan",
      "uses",
      "gsd-package-legitimacy-gate",
      "description",
      [
        "r32",
        "r33"
      ],
      {
        "policy": "Unverified proposals removed. Suspect or assumed packages flagged and kept. Retain an audit table."
      }
    ],
    [
      "gsd-package-legitimacy-gate",
      "records",
      "gsd-research-file",
      "description",
      [
        "r33"
      ]
    ],
    [
      "gsd-phase-host-contract",
      "supports",
      "gsd-capability-fragment",
      "description",
      [
        "r24",
        "r34",
        "r35"
      ],
      {
        "example": "Multiple independent capability fragments attach to plan-pre without modifying workflow spine."
      }
    ],
    [
      "gsd-layered-defense",
      "enforces",
      "gsd-hook-crash-contract",
      "description",
      [
        "r36",
        "r51",
        "s08"
      ],
      {
        "exceptions": "Two host adapters communicate block using JSON despite exit zero; policy handling is documented."
      }
    ],
    [
      "gsd-review-consolidator",
      "validates",
      "factory-review-evidence",
      "description",
      [
        "r38",
        "r51"
      ],
      {
        "scope": "External Codex or agy findings are rechecked against actual source before REVIEW.md."
      }
    ],
    [
      "gsd-state-file",
      "has_constraint",
      "gsd-state-write-contract",
      "definition",
      [
        "r39",
        "r40",
        "r45",
        "s06"
      ]
    ],
    [
      "gsd-state-write-flow",
      "applies",
      "gsd-state-write-contract",
      "description",
      [
        "r40",
        "r41",
        "r53",
        "s06",
        "s07"
      ]
    ],
    [
      "gsd-state-write-contract",
      "applies",
      "gsd-single-derivation-owner",
      "description",
      [
        "r46",
        "r48"
      ],
      {
        "history": "ADR-3180 read ownership, ADR-3408 write-side counterpart, ADR-3473 invariant layer."
      }
    ],
    [
      "gsd-state-open",
      "produces",
      "gsd-state-transaction",
      "description",
      [
        "r42"
      ],
      {
        "exceptions": "State sync or explicitly rebuilding after health repair discards prior state instead."
      }
    ],
    [
      "gsd-state-derive",
      "consumes",
      "gsd-state-file",
      "description",
      [
        "r40"
      ],
      {
        "authoritative_part": "body",
        "derived_part": "frontmatter"
      }
    ],
    [
      "gsd-state-preserve",
      "applies",
      "gsd-state-field-preservation",
      "description",
      [
        "r41",
        "r50"
      ],
      {
        "previous_policy": "clear was removed, no policy row or executor."
      }
    ],
    [
      "gsd-state-report",
      "produces",
      "gsd-state-updated-results",
      "description",
      [
        "r43",
        "r44"
      ],
      {
        "exclusion": "Automatic last_updated cannot prove a real patch. state_head reports a truly changed head."
      }
    ],
    [
      "gsd-state-write-contract",
      "uses",
      "gsd-architecture-decisions",
      "description",
      [
        "r45",
        "r46",
        "r48",
        "r50"
      ],
      {
        "requirement": "Implementation divergence from the normative contract is a code defect."
      }
    ],
    [
      "gsd-core",
      "uses",
      "gsd-pi-adapter",
      "description",
      [
        "r47"
      ]
    ],
    [
      "gsd-pi-adapter",
      "supports",
      "pi-coding-agent",
      "description",
      [
        "r47"
      ],
      {
        "distribution": "Parallel archive of agents and skills to Pi beside other hosts."
      }
    ],
    [
      "gsd-phase-delivery",
      "has_step",
      "gsd-phase-discuss",
      "description",
      [
        "r23",
        "s03"
      ]
    ],
    [
      "gsd-phase-delivery",
      "has_step",
      "gsd-phase-plan",
      "description",
      [
        "r23",
        "s03"
      ]
    ],
    [
      "gsd-phase-delivery",
      "has_step",
      "gsd-phase-execute",
      "description",
      [
        "r23",
        "s03"
      ]
    ],
    [
      "gsd-phase-delivery",
      "has_step",
      "gsd-phase-verify",
      "description",
      [
        "r23",
        "s03"
      ]
    ],
    [
      "gsd-phase-delivery",
      "has_step",
      "gsd-phase-ship",
      "description",
      [
        "r23",
        "s03"
      ]
    ],
    [
      "gsd-phase-discuss",
      "precedes",
      "gsd-phase-plan",
      "description",
      [
        "r23",
        "s03"
      ],
      {
        "workflow": "gsd-phase-delivery"
      }
    ],
    [
      "gsd-phase-plan",
      "precedes",
      "gsd-phase-execute",
      "description",
      [
        "r23",
        "s03"
      ],
      {
        "workflow": "gsd-phase-delivery"
      }
    ],
    [
      "gsd-phase-execute",
      "precedes",
      "gsd-phase-verify",
      "description",
      [
        "r23",
        "s03"
      ],
      {
        "workflow": "gsd-phase-delivery"
      }
    ],
    [
      "gsd-phase-verify",
      "branches_to",
      "gsd-phase-ship",
      "description",
      [
        "r23",
        "s03"
      ],
      {
        "workflow": "gsd-phase-delivery",
        "condition": "Verification and release gates permit shipping."
      }
    ],
    [
      "gsd-orchestrator-worker-cycle",
      "has_step",
      "gsd-worker-load",
      "description",
      [
        "r29",
        "r30"
      ]
    ],
    [
      "gsd-orchestrator-worker-cycle",
      "has_step",
      "gsd-worker-model",
      "description",
      [
        "r29",
        "r30"
      ]
    ],
    [
      "gsd-orchestrator-worker-cycle",
      "has_step",
      "gsd-worker-dispatch",
      "description",
      [
        "r29",
        "r30"
      ]
    ],
    [
      "gsd-orchestrator-worker-cycle",
      "has_step",
      "gsd-worker-collect",
      "description",
      [
        "r29",
        "r30"
      ]
    ],
    [
      "gsd-orchestrator-worker-cycle",
      "has_step",
      "gsd-worker-persist",
      "description",
      [
        "r29",
        "r30"
      ]
    ],
    [
      "gsd-worker-load",
      "precedes",
      "gsd-worker-model",
      "description",
      [
        "r29",
        "r30"
      ],
      {
        "workflow": "gsd-orchestrator-worker-cycle"
      }
    ],
    [
      "gsd-worker-model",
      "precedes",
      "gsd-worker-dispatch",
      "description",
      [
        "r29",
        "r30"
      ],
      {
        "workflow": "gsd-orchestrator-worker-cycle"
      }
    ],
    [
      "gsd-worker-dispatch",
      "precedes",
      "gsd-worker-collect",
      "description",
      [
        "r29",
        "r30"
      ],
      {
        "workflow": "gsd-orchestrator-worker-cycle"
      }
    ],
    [
      "gsd-worker-collect",
      "precedes",
      "gsd-worker-persist",
      "description",
      [
        "r29",
        "r30"
      ],
      {
        "workflow": "gsd-orchestrator-worker-cycle"
      }
    ],
    [
      "gsd-new-project-workflow",
      "has_step",
      "gsd-project-research",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-new-project-workflow",
      "has_step",
      "gsd-project-synthesize",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-new-project-workflow",
      "has_step",
      "gsd-project-requirements",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-new-project-workflow",
      "has_step",
      "gsd-project-roadmap",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-new-project-workflow",
      "has_step",
      "gsd-project-approval",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-new-project-workflow",
      "has_step",
      "gsd-project-initialize",
      "description",
      [
        "r32"
      ]
    ],
    [
      "gsd-project-research",
      "precedes",
      "gsd-project-synthesize",
      "description",
      [
        "r32"
      ],
      {
        "workflow": "gsd-new-project-workflow"
      }
    ],
    [
      "gsd-project-synthesize",
      "precedes",
      "gsd-project-requirements",
      "description",
      [
        "r32"
      ],
      {
        "workflow": "gsd-new-project-workflow"
      }
    ],
    [
      "gsd-project-requirements",
      "precedes",
      "gsd-project-roadmap",
      "description",
      [
        "r32"
      ],
      {
        "workflow": "gsd-new-project-workflow"
      }
    ],
    [
      "gsd-project-roadmap",
      "precedes",
      "gsd-project-approval",
      "description",
      [
        "r32"
      ],
      {
        "workflow": "gsd-new-project-workflow"
      }
    ],
    [
      "gsd-project-approval",
      "branches_to",
      "gsd-project-initialize",
      "description",
      [
        "r32"
      ],
      {
        "workflow": "gsd-new-project-workflow",
        "condition": "A human approves the roadmap."
      }
    ],
    [
      "gsd-state-write-flow",
      "has_step",
      "gsd-state-open",
      "description",
      [
        "r40",
        "r41",
        "r42",
        "r43",
        "r44"
      ]
    ],
    [
      "gsd-state-write-flow",
      "has_step",
      "gsd-state-derive",
      "description",
      [
        "r40",
        "r41",
        "r42",
        "r43",
        "r44"
      ]
    ],
    [
      "gsd-state-write-flow",
      "has_step",
      "gsd-state-preserve",
      "description",
      [
        "r40",
        "r41",
        "r42",
        "r43",
        "r44"
      ]
    ],
    [
      "gsd-state-write-flow",
      "has_step",
      "gsd-state-persist",
      "description",
      [
        "r40",
        "r41",
        "r42",
        "r43",
        "r44"
      ]
    ],
    [
      "gsd-state-write-flow",
      "has_step",
      "gsd-state-report",
      "description",
      [
        "r40",
        "r41",
        "r42",
        "r43",
        "r44"
      ]
    ],
    [
      "gsd-state-open",
      "precedes",
      "gsd-state-derive",
      "description",
      [
        "r40",
        "r42"
      ],
      {
        "workflow": "gsd-state-write-flow"
      }
    ],
    [
      "gsd-state-derive",
      "precedes",
      "gsd-state-preserve",
      "description",
      [
        "r41"
      ],
      {
        "workflow": "gsd-state-write-flow"
      }
    ],
    [
      "gsd-state-preserve",
      "precedes",
      "gsd-state-persist",
      "description",
      [
        "r41",
        "r43"
      ],
      {
        "workflow": "gsd-state-write-flow"
      }
    ],
    [
      "gsd-state-persist",
      "precedes",
      "gsd-state-report",
      "description",
      [
        "r43",
        "r44"
      ],
      {
        "workflow": "gsd-state-write-flow"
      }
    ],
    [
      "gsd-core-v123-snapshot",
      "has_value",
      {
        "value": 4669,
        "unit": "files",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "metric": "repository inventory",
        "scope": "Snapshot counts in the vault analysis."
      }
    ],
    [
      "gsd-core-v123-snapshot",
      "has_value",
      {
        "value": 72,
        "unit": "workflow spines",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "metric": "workflow files",
        "scope": "Snapshot counts in the vault analysis."
      }
    ],
    [
      "gsd-core-v123-snapshot",
      "has_value",
      {
        "value": 65,
        "unit": "definitions",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "metric": "agents",
        "scope": "Snapshot counts in the vault analysis."
      }
    ],
    [
      "gsd-core-v123-snapshot",
      "has_value",
      {
        "value": 61,
        "unit": "packages",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "metric": "capabilities",
        "scope": "Snapshot counts in the vault analysis."
      }
    ],
    [
      "gsd-core-v123-snapshot",
      "has_value",
      {
        "value": 46,
        "unit": "files",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "metric": "hooks",
        "scope": "Snapshot counts in the vault analysis."
      }
    ],
    [
      "gsd-compact-agent-profile",
      "has_value",
      {
        "value": 50000,
        "unit": "characters",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "planner limit imposed by some host runtimes"
      }
    ],
    [
      "gsd-lazy-cli-load",
      "has_value",
      {
        "value": 220,
        "unit": "modules",
        "datatype": "integer"
      },
      "reported",
      [
        "r18"
      ],
      {
        "metric": "startup imports",
        "phase": "before",
        "approximate": true
      }
    ],
    [
      "gsd-lazy-cli-load",
      "has_value",
      {
        "value": 32,
        "unit": "modules",
        "datatype": "integer"
      },
      "reported",
      [
        "r18"
      ],
      {
        "metric": "startup imports",
        "phase": "after"
      }
    ],
    [
      "gsd-adaptive-context-enrichment",
      "has_value",
      {
        "value": 500000,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r28"
      ],
      {
        "metric": "minimum configured context window for enrichment",
        "scope": "Threshold cited in the analyzed version."
      }
    ],
    [
      "gsd-wave-coordinator",
      "applies",
      "shared-resource-serialization",
      "description",
      [
        "r27"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category and repository link."
    ],
    "r52": [
      "metadata",
      "Vault category and repository link."
    ],
    "r03": [
      "navigation",
      "Reading order and topic navigation."
    ],
    "s11": [
      "navigation",
      "Reading order and topic navigation."
    ],
    "s12": [
      "navigation",
      "Reading order and topic navigation."
    ],
    "s13": [
      "navigation",
      "Reading order and topic navigation."
    ]
  },
  "raw_sha256": "00c0649d1ab651200e898efcf9caef847082946ebd3fd79f452fe5c09ace2a97",
  "summary_sha256": "5096807a8877ef9cdfb621efd5369b6ca50cf0bbc5b1c05b0656a49bb6b84dea"
}
-->
