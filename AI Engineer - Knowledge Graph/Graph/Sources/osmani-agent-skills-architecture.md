---
type: kg-source
kg_id: osmani-agent-skills-architecture
document_key: "github.com/addyosmani/agent-skills"
raw_sha256: fa991c2ab89db096a6697b12f14c1ae570940ff3557070b3ca74a1f2a5229938
summary_sha256: 669b099f7c67675a30dc826c3b59608f70baf84fdae369c040e4f53ddaa19428
source_kind: analysis
tags: ["kg/source", "source/analysis", "topic/agent-skills", "topic/evaluation", "topic/verification"]
source_url: "https://github.com/addyosmani/agent-skills"
published: null
---
# Agent Skills Architecture: A Bottom-Up Analysis

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Raw note]] · [[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Structured note]]

[Published source](https://github.com/addyosmani/agent-skills)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] · reported · [[#Evidence r02|r02]] ^a-27436d622566
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-snapshot|Osmani agent-skills November 2026 snapshot]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] · observation · checked out = 2026-11-28 · basis = Repository files rather than the comparison video. · [[#Evidence r02|r02]] [[#Evidence s10|s10]] ^a-f4424c5415e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-anatomy-contract|Osmani skill file contract]] · description · required = ['name', 'description'] · optional = ['license', 'compatibility', 'metadata', 'allowed-tools'] · recommended body = ['Overview', 'When to Use', 'Process', 'Common Rationalizations', 'Red Flags', 'Verification'] · scope = Host-specific controls go in metadata or adapters. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-b5229dbebfa1
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-anatomy-contract|Osmani skill file contract]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skills-format|Open Agent Skills format]] · description · [[#Evidence r04|r04]] [[#Evidence r05|r05]] ^a-eb1187e35ecf
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-anatomy-contract|Osmani skill file contract]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · description · scope = Description explains what and when. Put activation indicators where routing can see them. · [[#Evidence r06|r06]] ^a-c3d08c4f3034
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shared-reference-sync|Osmani generated shared reference sync]] · description · scope = CI checks byte-identical generated copies for isolated installs. Root files remain canonical. · [[#Evidence r08|r08]] [[#Evidence r40|r40]] ^a-75d69d6b6d65
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shared-reference-sync|Osmani generated shared reference sync]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shared-checklists|Osmani shared skill checklists]] · description · [[#Evidence r08|r08]] ^a-22f7ccbcc24b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] · description · granularity = Whole workflows with shared reference checklists; Pstack additionally exposes short invocable principles. · [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r36|r36]] [[#Evidence s01|s01]] [[#Evidence s03|s03]] ^a-b331bb23e19a
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-using-agent-skills|Osmani using-agent-skills meta-skill]] **selects** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] · description · route = Task → phase → skill. · behaviors = ['surface assumptions', 'actively resolve confusion', 'push back', 'simplicity', 'scope discipline', 'verify'] · [[#Evidence r12|r12]] ^a-92a7b7312e3a
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-session-start-adapter|Osmani reference SessionStart adapter]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-using-agent-skills|Osmani using-agent-skills meta-skill]] · description · configuration = Reference hook not wired in default plugin; only for hosts without native skill discovery. · [[#Evidence r13|r13]] ^a-1e64479cf771
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] · description · scope = Complete system prompts with their own rubrics, severity semantics and outputs. · [[#Evidence r14|r14]] [[#Evidence s03|s03]] ^a-2ccf2f0f3953
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shared-checklists|Osmani shared skill checklists]] · description · member references = ['definition of done', 'testing', 'security', 'performance', 'accessibility', 'observability', 'orchestration'] · [[#Evidence r15|r15]] [[#Evidence s03|s03]] ^a-dd99e6cde54c
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shared-checklists|Osmani shared skill checklists]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/acceptance-criteria|Change acceptance criteria]] · definition · [[#Evidence r15|r15]] ^a-260ab4237049
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shared-checklists|Osmani shared skill checklists]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/definition-of-done|Standing definition of done]] · definition · [[#Evidence r15|r15]] ^a-e8dccdee9370
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-persona-no-delegation|Osmani persona orchestration boundary]] · description · platform = Claude Code subagents cannot spawn subagents. Anti-patterns include router persona, nested calls, paraphrasing and deep trees. · [[#Evidence r16|r16]] [[#Evidence r38|r38]] [[#Evidence s04|s04]] ^a-88d32df22c0a
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-command-adapter-parity|Osmani command surface parity]] · description · adapters = ['.claude Markdown', 'Gemini CLI TOML', 'legacy Antigravity TOML'] · enforcement = CI validation prevents differences without merging host-specific entry arrangements. · [[#Evidence r17|r17]] [[#Evidence r40|r40]] [[#Evidence s02|s02]] [[#Evidence s08|s08]] ^a-a4010f8931a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-persona-no-delegation|Osmani persona orchestration boundary]] · description · [[#Evidence r18|r18]] [[#Evidence r38|r38]] [[#Evidence s04|s04]] ^a-454549a05235
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-code-reviewer|Osmani code-reviewer]] · description · [[#Evidence r18|r18]] ^a-3e60d18208f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-security-auditor|Osmani security-auditor]] · description · [[#Evidence r18|r18]] ^a-24d934ffabdc
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-test-engineer|Osmani test-engineer]] · description · [[#Evidence r18|r18]] ^a-85a3e2d10fa2
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-consolidate|Consolidate readiness and rollback]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/definition-of-done|Standing definition of done]] · description · [[#Evidence r18|r18]] ^a-bcde931f7886
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-build-auto|Osmani /build auto workflow]] · description · checks = Each task keeps RED, GREEN, regression, build and commit. Stop on ambiguity, irreversible operations or actions a revert cannot undo. · [[#Evidence r18|r18]] ^a-9ccb0a5feeb8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-build-agent-teams|Osmani experimental Agent Teams mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] · description · example = Competing hypotheses exchange counterevidence. Teammates inherit session tools unlike isolated subagents. · [[#Evidence r19|r19]] ^a-d9eddcc5a778
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore|Osmani simplify-ignore hook]] · description · [[#Evidence r20|r20]] [[#Evidence r37|r37]] [[#Evidence s07|s07]] ^a-88b97ce1fa93
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore|Osmani simplify-ignore hook]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] · description · [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] ^a-1b33ea894051
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-active-file-contract|Osmani filtered-file authority contract]] · description · [[#Evidence r25|r25]] ^a-3fac9f83f51d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-resource-serialization|Shared resource serialization]] · description · [[#Evidence r22|r22]] ^a-2842ed8a2b45
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-recover-blocks|Restore edited regions with preserved blocks]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-active-file-contract|Osmani filtered-file authority contract]] · description · fallback = Exact line, reindented line, or matching hash token. Missing placeholder is a hard stop. · [[#Evidence r23|r23]] ^a-16921f46be91
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-stop-reconcile|Reconcile active file on stop]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-active-file-contract|Osmani filtered-file authority contract]] · description · cases = A matching whole file written elsewhere is kept; a missing block preserves edited bytes and recovers the last good copy. · [[#Evidence r24|r24]] ^a-062a07968985
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-fetch-validator-cache|Osmani validator-based WebFetch cache]] · description · reuse = ETag or Last-Modified on final response, revalidate conditionally, reuse on 304, keep original extraction prompt with result. · [[#Evidence r26|r26]] ^a-5dd1c280dba1
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hook-regression-suite|Osmani shell hook regression suite]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore|Osmani simplify-ignore hook]] · description · [[#Evidence r27|r27]] ^a-cadebb5ced34
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hook-regression-suite|Osmani shell hook regression suite]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-fetch-validator-cache|Osmani validator-based WebFetch cache]] · description · [[#Evidence r27|r27]] ^a-aa90515f58df
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hook-regression-suite|Osmani shell hook regression suite]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-session-start-adapter|Osmani reference SessionStart adapter]] · description · [[#Evidence r27|r27]] ^a-148562fd806b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-eval-stack|Osmani three-tier skill evaluation system]] · description · [[#Evidence r28|r28]] [[#Evidence r37|r37]] [[#Evidence s02|s02]] [[#Evidence s05|s05]] [[#Evidence s09|s09]] ^a-58c4201b33f0
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-eval-stack|Osmani three-tier skill evaluation system]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-structure-validation|Osmani Tier 1 structural validation]] · description · [[#Evidence r29|r29]] ^a-2f795a734d02
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-eval-stack|Osmani three-tier skill evaluation system]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-routing-ranker|Osmani Tier 2 routing ranker]] · description · method = Stem and alias terms, double-weight names, cosine rank against all skill descriptions. · [[#Evidence r30|r30]] ^a-7a275767666f
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-eval-stack|Osmani three-tier skill evaluation system]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-behavioral-eval|Osmani Tier 3 behavioral runs]] · description · basis = Full JSON trace in disposable repo with skills and fixtures. Opt-in rather than CI. · [[#Evidence r31|r31]] ^a-6021d7719791
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-td-description-routing-study|Osmani TDD description routing study]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-skill-anatomy-contract|Osmani skill file contract]] · observation · condition = Host point releases and phrase wording changed actual activation; offline proxy and live behavior have distinct evidence. · [[#Evidence r32|r32]] [[#Evidence r39|r39]] [[#Evidence s08|s08]] [[#Evidence s10|s10]] ^a-0ddb1b71be4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-plugin-live-eval|Osmani plugin live evaluation]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · description · scope = Whole plugin enabled versus absent on live Claude Code, with delta in judged answer properties. · [[#Evidence r33|r33]] ^a-3ce4231c99ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-constraint-driven-development|Osmani constraint-driven development skill]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-constraints-artifact|Osmani CONSTRAINTS.md]] · description · method = Four questions with defaults. A floor applies in all projects and commands suit the environment. · [[#Evidence r34|r34]] [[#Evidence s06|s06]] ^a-b5e65b425b40
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-constraint-driven-development|Osmani constraint-driven development skill]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-constraint-check-classes|Osmani check independence taxonomy]] · description · criterion = At least one External check; Project checks have human-owned linter configuration; Suite can be circular. · [[#Evidence r35|r35]] [[#Evidence s06|s06]] [[#Evidence s09|s09]] ^a-7dff3945238d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-constraint-fail-floor|Osmani anti-gaming floor guard]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-constraints-artifact|Osmani CONSTRAINTS.md]] · description · checks = Tracked and untracked changes, weakened assertions, suppressed tools, stubs and threshold direction. · [[#Evidence r35|r35]] ^a-e17972965ea1
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-quality-gate|Osmani scan-completeness gate]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] · description · mechanism = Reject incomplete scanner output before using a successful status or severity count. · [[#Evidence r35|r35]] ^a-a8a0fa33c513
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-code-reviewer|Osmani code-reviewer]] · definition · [[#Evidence r14|r14]] ^a-7f63673ba00b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-security-auditor|Osmani security-auditor]] · definition · [[#Evidence r14|r14]] ^a-c743479bd022
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-test-engineer|Osmani test-engineer]] · definition · [[#Evidence r14|r14]] ^a-821148695870
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-web-performance-auditor|Osmani web-performance-auditor]] · definition · [[#Evidence r14|r14]] ^a-cc92e74e6713
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-review-personas|Osmani specialist reviewer personas]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-accessibility-auditor|Osmani accessibility-auditor]] · definition · [[#Evidence r14|r14]] ^a-4248c873d886
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-interview-me|Osmani interview-me skill]] · definition · phase = define · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-d5d25470544f
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-idea-refine|Osmani idea-refine skill]] · definition · phase = define · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-c5c0d5134e9f
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-spec-driven-development|Osmani spec-driven-development skill]] · definition · phase = define · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-e1e199727d34
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-constraint-driven-development|Osmani constraint-driven development skill]] · definition · phase = define · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-474a7b1893b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-planning-and-task-breakdown|Osmani planning-and-task-breakdown skill]] · definition · phase = plan · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-84351a5b7e2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-incremental-implementation|Osmani incremental-implementation skill]] · definition · phase = build · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-543336ccb7d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-test-driven-development|Osmani test-driven-development skill]] · definition · phase = build · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-ec2a61aef756
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-context-engineering|Osmani context-engineering skill]] · definition · phase = build · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-50781af93bad
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-source-driven-development|Osmani source-driven-development skill]] · definition · phase = build · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-4f771e89380d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-doubt-driven-development|Osmani doubt-driven development]] · definition · phase = build · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-89de69df3aa8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-frontend-ui-engineering|Osmani frontend-ui-engineering skill]] · definition · phase = build · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-25d9f86bd6c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-api-and-interface-design|Osmani api-and-interface-design skill]] · definition · phase = build · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-2b70a95116d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-browser-testing-with-devtools|Osmani browser-testing-with-devtools skill]] · definition · phase = verify · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-58b640e47698
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-debugging-and-error-recovery|Osmani debugging-and-error-recovery skill]] · definition · phase = verify · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-bd660b2a6dc8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-code-review-and-quality|Osmani code-review-and-quality skill]] · definition · phase = review · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-5fae1e609262
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-code-simplification|Osmani code-simplification skill]] · definition · phase = review · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-357b6df7fdb3
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-security-and-hardening|Osmani security-and-hardening skill]] · definition · phase = review · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-6e2e1335b890
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-performance-optimization|Osmani performance-optimization skill]] · definition · phase = review · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-8c672d03319c
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-accessibility-engineering|Osmani accessibility-engineering skill]] · definition · phase = review · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-c57cbedcca03
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-git-workflow-and-versioning|Osmani git-workflow-and-versioning skill]] · definition · phase = ship · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-d18c66a2d699
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ci-cd-and-automation|Osmani ci-cd-and-automation skill]] · definition · phase = ship · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-477274f1d2d0
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-deprecation-and-migration|Osmani deprecation-and-migration skill]] · definition · phase = ship · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-cad5be33e336
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-documentation-and-adrs|Osmani documentation-and-adrs skill]] · definition · phase = ship · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-07592281f3c8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-observability-and-instrumentation|Osmani observability-and-instrumentation skill]] · definition · phase = ship · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-c5438151682e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-shipping-and-launch|Osmani shipping-and-launch skill]] · definition · phase = ship · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-97b0784ba0cd
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-test-driven-development|Osmani test-driven-development skill]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/test-driven-development|Test-driven development]] · description · requirements = Discover the project's real test command. Use RED, GREEN, refactor, and a test resource budget. · [[#Evidence r11|r11]] ^a-c8b6d873e472
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-classify|Classify shipping change]] · description · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-af3a11a81844
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] · description · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-dc6845f3c50c
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-streamlined|Use streamlined review]] · description · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-b39274224a90
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-consolidate|Consolidate readiness and rollback]] · description · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-5025321e1082
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-consolidate|Consolidate readiness and rollback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-d556e56c0411
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-streamlined|Use streamlined review]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-consolidate|Consolidate readiness and rollback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-8a9ea8684b2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-classify|Classify shipping change]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-fanout|Fan out independent reviews]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · condition = At least one streamlined condition fails, so fan out review. · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-5a680d3d6326
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-classify|Classify shipping change]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-streamlined|Use streamlined review]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-ship-orchestration|Osmani /ship orchestration]] · condition = At most two files and under 50 diff lines, with no auth, payments, data-access or config changes. · [[#Evidence r18|r18]] [[#Evidence r38|r38]] ^a-03f638753732
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] · description · [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] ^a-c1062f10f214
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-recover-blocks|Restore edited regions with preserved blocks]] · description · [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] ^a-28fa6eda46a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-stop-reconcile|Reconcile active file on stop]] · description · [[#Evidence r21|r21]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] ^a-211a1ed21770
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-recover-blocks|Restore edited regions with preserved blocks]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-248bc5318d76
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-stop-reconcile|Reconcile active file on stop]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] · [[#Evidence r22|r22]] [[#Evidence r24|r24]] ^a-ce3b9cdfc40b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-recover-blocks|Restore edited regions with preserved blocks]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-ignore-workflow|Osmani simplify-ignore workflow]] · condition = A subsequent relevant read requires the protected regions to be hidden again. · [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-54a5752a36ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-snapshot|Osmani agent-skills November 2026 snapshot]] **has value** 280 files · reported · metric = repository snapshot inventory · [[#Evidence r02|r02]] ^a-e2e27f3df3a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **has value** 26 skills · reported · metric = catalog including meta-skill · scope = 2026-11-28 vault snapshot. October video reports a differently scoped count. · [[#Evidence r09|r09]] [[#Evidence r36|r36]] ^a-2585e1a692d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **has value** 25 skills · reported · metric = lifecycle workflows · scope = 2026-11-28 vault snapshot. October video reports a differently scoped count. · [[#Evidence r09|r09]] [[#Evidence r36|r36]] ^a-1d9f1bf255d8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani six-phase skills catalog]] **has value** 6 phases · reported · metric = lifecycle coverage · scope = 2026-11-28 vault snapshot. October video reports a differently scoped count. · [[#Evidence r09|r09]] [[#Evidence r36|r36]] ^a-2e2d10b3d06d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-routing-ranker|Osmani Tier 2 routing ranker]] **has value** 95 percent · reported · metric = minimum rank-one rate · scope = Offline lexical routing proxy gate. · [[#Evidence r30|r30]] ^a-8cf6008e14c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-routing-ranker|Osmani Tier 2 routing ranker]] **has value** 50 percent · reported · metric = description collision warning threshold · scope = Offline lexical routing proxy gate. · [[#Evidence r30|r30]] ^a-4670c0a99d8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-routing-ranker|Osmani Tier 2 routing ranker]] **has value** 75 percent · reported · metric = description collision failure threshold · scope = Offline lexical routing proxy gate. · [[#Evidence r30|r30]] ^a-154d3754373a
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-td-description-routing-study|Osmani TDD description routing study]] **has value** 0 fires · reported · metric = earlier wording matches · attempts = 6 · [[#Evidence r32|r32]] ^a-c467b7441ac9
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-td-description-routing-study|Osmani TDD description routing study]] **has value** 6 fires · reported · metric = updated wording on original host · attempts = 6 · [[#Evidence r32|r32]] ^a-89aa10472b50
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-td-description-routing-study|Osmani TDD description routing study]] **has value** 1 fires · reported · metric = same wording on CLI 2.1.312 · attempts = 12 · [[#Evidence r32|r32]] ^a-ce1dd0899b1f
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-simplify-lock-filter|Back up and hide protected regions under a lock]] **has value** 60 seconds · reported · metric = stale-lock reclamation threshold · [[#Evidence r22|r22]] ^a-061a7e25102b

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and repository-relative citation convention.
- r02 · Raw 5–5 · How to read this note · [[#Evidence r02|evidence]] for [[#^a-27436d622566|a-27436d622566]] [[#^a-f4424c5415e1|a-f4424c5415e1]] [[#^a-e2e27f3df3a6|a-e2e27f3df3a6]]
- r03 · Raw 7–7 · How to read this note · metadata · Vault classification and repository-relative citation convention.
- r04 · Raw 11–11 · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · [[#Evidence r04|evidence]] for [[#^a-b5229dbebfa1|a-b5229dbebfa1]] [[#^a-eb1187e35ecf|a-eb1187e35ecf]]
- r05 · Raw 13–13 · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · [[#Evidence r05|evidence]] for [[#^a-b5229dbebfa1|a-b5229dbebfa1]] [[#^a-eb1187e35ecf|a-eb1187e35ecf]]
- r06 · Raw 14–14 · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · [[#Evidence r06|evidence]] for [[#^a-b5229dbebfa1|a-b5229dbebfa1]] [[#^a-c3d08c4f3034|a-c3d08c4f3034]]
- r07 · Raw 15–15 · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · [[#Evidence r07|evidence]] for [[#^a-b5229dbebfa1|a-b5229dbebfa1]]
- r08 · Raw 17–17 · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · [[#Evidence r08|evidence]] for [[#^a-75d69d6b6d65|a-75d69d6b6d65]] [[#^a-22f7ccbcc24b|a-22f7ccbcc24b]]
- r09 · Raw 21–21 · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · [[#Evidence r09|evidence]] for [[#^a-b331bb23e19a|a-b331bb23e19a]] [[#^a-d5d25470544f|a-d5d25470544f]] [[#^a-c5c0d5134e9f|a-c5c0d5134e9f]] [[#^a-e1e199727d34|a-e1e199727d34]] [[#^a-474a7b1893b5|a-474a7b1893b5]] [[#^a-84351a5b7e2d|a-84351a5b7e2d]] [[#^a-543336ccb7d2|a-543336ccb7d2]] [[#^a-ec2a61aef756|a-ec2a61aef756]] [[#^a-50781af93bad|a-50781af93bad]] [[#^a-4f771e89380d|a-4f771e89380d]] [[#^a-89de69df3aa8|a-89de69df3aa8]] [[#^a-25d9f86bd6c5|a-25d9f86bd6c5]] [[#^a-2b70a95116d9|a-2b70a95116d9]] [[#^a-58b640e47698|a-58b640e47698]] [[#^a-bd660b2a6dc8|a-bd660b2a6dc8]] [[#^a-5fae1e609262|a-5fae1e609262]] [[#^a-357b6df7fdb3|a-357b6df7fdb3]] [[#^a-6e2e1335b890|a-6e2e1335b890]] [[#^a-8c672d03319c|a-8c672d03319c]] [[#^a-c57cbedcca03|a-c57cbedcca03]] [[#^a-d18c66a2d699|a-d18c66a2d699]] [[#^a-477274f1d2d0|a-477274f1d2d0]] [[#^a-cad5be33e336|a-cad5be33e336]] [[#^a-07592281f3c8|a-07592281f3c8]] [[#^a-c5438151682e|a-c5438151682e]] [[#^a-97b0784ba0cd|a-97b0784ba0cd]] [[#^a-2585e1a692d9|a-2585e1a692d9]] [[#^a-1d9f1bf255d8|a-1d9f1bf255d8]] [[#^a-2e2d10b3d06d|a-2e2d10b3d06d]]
- r10 · Raw 23–34 · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · [[#Evidence r10|evidence]] for [[#^a-b331bb23e19a|a-b331bb23e19a]] [[#^a-d5d25470544f|a-d5d25470544f]] [[#^a-c5c0d5134e9f|a-c5c0d5134e9f]] [[#^a-e1e199727d34|a-e1e199727d34]] [[#^a-474a7b1893b5|a-474a7b1893b5]] [[#^a-84351a5b7e2d|a-84351a5b7e2d]] [[#^a-543336ccb7d2|a-543336ccb7d2]] [[#^a-ec2a61aef756|a-ec2a61aef756]] [[#^a-50781af93bad|a-50781af93bad]] [[#^a-4f771e89380d|a-4f771e89380d]] [[#^a-89de69df3aa8|a-89de69df3aa8]] [[#^a-25d9f86bd6c5|a-25d9f86bd6c5]] [[#^a-2b70a95116d9|a-2b70a95116d9]] [[#^a-58b640e47698|a-58b640e47698]] [[#^a-bd660b2a6dc8|a-bd660b2a6dc8]] [[#^a-5fae1e609262|a-5fae1e609262]] [[#^a-357b6df7fdb3|a-357b6df7fdb3]] [[#^a-6e2e1335b890|a-6e2e1335b890]] [[#^a-8c672d03319c|a-8c672d03319c]] [[#^a-c57cbedcca03|a-c57cbedcca03]] [[#^a-d18c66a2d699|a-d18c66a2d699]] [[#^a-477274f1d2d0|a-477274f1d2d0]] [[#^a-cad5be33e336|a-cad5be33e336]] [[#^a-07592281f3c8|a-07592281f3c8]] [[#^a-c5438151682e|a-c5438151682e]] [[#^a-97b0784ba0cd|a-97b0784ba0cd]]
- r11 · Raw 36–36 · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · [[#Evidence r11|evidence]] for [[#^a-b331bb23e19a|a-b331bb23e19a]] [[#^a-c8b6d873e472|a-c8b6d873e472]]
- r12 · Raw 38–38 · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · [[#Evidence r12|evidence]] for [[#^a-92a7b7312e3a|a-92a7b7312e3a]]
- r13 · Raw 40–40 · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · [[#Evidence r13|evidence]] for [[#^a-1e64479cf771|a-1e64479cf771]]
- r14 · Raw 44–44 · Layer 2: The Review Layer — Personas, Not Principles, Plus Seven Shared Checklists · [[#Evidence r14|evidence]] for [[#^a-2ccf2f0f3953|a-2ccf2f0f3953]] [[#^a-7f63673ba00b|a-7f63673ba00b]] [[#^a-c743479bd022|a-c743479bd022]] [[#^a-821148695870|a-821148695870]] [[#^a-cc92e74e6713|a-cc92e74e6713]] [[#^a-4248c873d886|a-4248c873d886]]
- r15 · Raw 46–46 · Layer 2: The Review Layer — Personas, Not Principles, Plus Seven Shared Checklists · [[#Evidence r15|evidence]] for [[#^a-dd99e6cde54c|a-dd99e6cde54c]] [[#^a-260ab4237049|a-260ab4237049]] [[#^a-e8dccdee9370|a-e8dccdee9370]]
- r16 · Raw 48–48 · Layer 2: The Review Layer — Personas, Not Principles, Plus Seven Shared Checklists · [[#Evidence r16|evidence]] for [[#^a-88d32df22c0a|a-88d32df22c0a]]
- r17 · Raw 52–52 · Layer 3: The Orchestration Layer — Three Parallel Command Surfaces and One Fan-Out · [[#Evidence r17|evidence]] for [[#^a-a4010f8931a6|a-a4010f8931a6]]
- r18 · Raw 54–54 · Layer 3: The Orchestration Layer — Three Parallel Command Surfaces and One Fan-Out · [[#Evidence r18|evidence]] for [[#^a-454549a05235|a-454549a05235]] [[#^a-3e60d18208f3|a-3e60d18208f3]] [[#^a-24d934ffabdc|a-24d934ffabdc]] [[#^a-85a3e2d10fa2|a-85a3e2d10fa2]] [[#^a-bcde931f7886|a-bcde931f7886]] [[#^a-9ccb0a5feeb8|a-9ccb0a5feeb8]] [[#^a-af3a11a81844|a-af3a11a81844]] [[#^a-dc6845f3c50c|a-dc6845f3c50c]] [[#^a-b39274224a90|a-b39274224a90]] [[#^a-5025321e1082|a-5025321e1082]] [[#^a-d556e56c0411|a-d556e56c0411]] [[#^a-8a9ea8684b2e|a-8a9ea8684b2e]] [[#^a-5a680d3d6326|a-5a680d3d6326]] [[#^a-03f638753732|a-03f638753732]]
- r19 · Raw 56–56 · Layer 3: The Orchestration Layer — Three Parallel Command Surfaces and One Fan-Out · [[#Evidence r19|evidence]] for [[#^a-d9eddcc5a778|a-d9eddcc5a778]]
- r20 · Raw 60–60 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r20|evidence]] for [[#^a-88b97ce1fa93|a-88b97ce1fa93]]
- r21 · Raw 62–62 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r21|evidence]] for [[#^a-1b33ea894051|a-1b33ea894051]] [[#^a-c1062f10f214|a-c1062f10f214]] [[#^a-28fa6eda46a2|a-28fa6eda46a2]] [[#^a-211a1ed21770|a-211a1ed21770]]
- r22 · Raw 64–64 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r22|evidence]] for [[#^a-1b33ea894051|a-1b33ea894051]] [[#^a-2842ed8a2b45|a-2842ed8a2b45]] [[#^a-c1062f10f214|a-c1062f10f214]] [[#^a-28fa6eda46a2|a-28fa6eda46a2]] [[#^a-211a1ed21770|a-211a1ed21770]] [[#^a-248bc5318d76|a-248bc5318d76]] [[#^a-ce3b9cdfc40b|a-ce3b9cdfc40b]] [[#^a-54a5752a36ad|a-54a5752a36ad]] [[#^a-061a7e25102b|a-061a7e25102b]]
- r23 · Raw 65–65 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r23|evidence]] for [[#^a-1b33ea894051|a-1b33ea894051]] [[#^a-16921f46be91|a-16921f46be91]] [[#^a-c1062f10f214|a-c1062f10f214]] [[#^a-28fa6eda46a2|a-28fa6eda46a2]] [[#^a-211a1ed21770|a-211a1ed21770]] [[#^a-248bc5318d76|a-248bc5318d76]] [[#^a-54a5752a36ad|a-54a5752a36ad]]
- r24 · Raw 66–66 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r24|evidence]] for [[#^a-1b33ea894051|a-1b33ea894051]] [[#^a-062a07968985|a-062a07968985]] [[#^a-c1062f10f214|a-c1062f10f214]] [[#^a-28fa6eda46a2|a-28fa6eda46a2]] [[#^a-211a1ed21770|a-211a1ed21770]] [[#^a-ce3b9cdfc40b|a-ce3b9cdfc40b]]
- r25 · Raw 68–68 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r25|evidence]] for [[#^a-3fac9f83f51d|a-3fac9f83f51d]]
- r26 · Raw 70–70 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r26|evidence]] for [[#^a-5dd1c280dba1|a-5dd1c280dba1]]
- r27 · Raw 72–72 · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · [[#Evidence r27|evidence]] for [[#^a-cadebb5ced34|a-cadebb5ced34]] [[#^a-aa90515f58df|a-aa90515f58df]] [[#^a-148562fd806b|a-148562fd806b]]
- r28 · Raw 76–76 · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · [[#Evidence r28|evidence]] for [[#^a-58c4201b33f0|a-58c4201b33f0]]
- r29 · Raw 78–78 · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · [[#Evidence r29|evidence]] for [[#^a-2f795a734d02|a-2f795a734d02]]
- r30 · Raw 79–79 · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · [[#Evidence r30|evidence]] for [[#^a-7a275767666f|a-7a275767666f]] [[#^a-8cf6008e14c3|a-8cf6008e14c3]] [[#^a-4670c0a99d8d|a-4670c0a99d8d]] [[#^a-154d3754373a|a-154d3754373a]]
- r31 · Raw 80–80 · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · [[#Evidence r31|evidence]] for [[#^a-6021d7719791|a-6021d7719791]]
- r32 · Raw 82–82 · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · [[#Evidence r32|evidence]] for [[#^a-0ddb1b71be4b|a-0ddb1b71be4b]] [[#^a-c467b7441ac9|a-c467b7441ac9]] [[#^a-89aa10472b50|a-89aa10472b50]] [[#^a-ce1dd0899b1f|a-ce1dd0899b1f]]
- r33 · Raw 84–84 · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · [[#Evidence r33|evidence]] for [[#^a-3ce4231c99ec|a-3ce4231c99ec]]
- r34 · Raw 88–88 · Layer 6: `constraint-driven-development` — a Skill That Writes a Machine-Checkable Contract · [[#Evidence r34|evidence]] for [[#^a-b5e65b425b40|a-b5e65b425b40]]
- r35 · Raw 90–90 · Layer 6: `constraint-driven-development` — a Skill That Writes a Machine-Checkable Contract · [[#Evidence r35|evidence]] for [[#^a-7dff3945238d|a-7dff3945238d]] [[#^a-e17972965ea1|a-e17972965ea1]] [[#^a-a8a0fa33c513|a-a8a0fa33c513]]
- r36 · Raw 94–94 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r36|evidence]] for [[#^a-b331bb23e19a|a-b331bb23e19a]] [[#^a-2585e1a692d9|a-2585e1a692d9]] [[#^a-1d9f1bf255d8|a-1d9f1bf255d8]] [[#^a-2e2d10b3d06d|a-2e2d10b3d06d]]
- r37 · Raw 96–96 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r37|evidence]] for [[#^a-88b97ce1fa93|a-88b97ce1fa93]] [[#^a-58c4201b33f0|a-58c4201b33f0]]
- r38 · Raw 98–98 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r38|evidence]] for [[#^a-88d32df22c0a|a-88d32df22c0a]] [[#^a-454549a05235|a-454549a05235]] [[#^a-af3a11a81844|a-af3a11a81844]] [[#^a-dc6845f3c50c|a-dc6845f3c50c]] [[#^a-b39274224a90|a-b39274224a90]] [[#^a-5025321e1082|a-5025321e1082]] [[#^a-d556e56c0411|a-d556e56c0411]] [[#^a-8a9ea8684b2e|a-8a9ea8684b2e]] [[#^a-5a680d3d6326|a-5a680d3d6326]] [[#^a-03f638753732|a-03f638753732]]
- r39 · Raw 100–100 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r39|evidence]] for [[#^a-0ddb1b71be4b|a-0ddb1b71be4b]]
- r40 · Raw 102–102 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r40|evidence]] for [[#^a-75d69d6b6d65|a-75d69d6b6d65]] [[#^a-a4010f8931a6|a-a4010f8931a6]]
- s01 · Structured 16–16 · Overview · [[#Evidence s01|evidence]] for [[#^a-b331bb23e19a|a-b331bb23e19a]]
- s02 · Structured 20–20 · Central claim · [[#Evidence s02|evidence]] for [[#^a-a4010f8931a6|a-a4010f8931a6]] [[#^a-58c4201b33f0|a-58c4201b33f0]]
- s03 · Structured 24–24 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-b331bb23e19a|a-b331bb23e19a]] [[#^a-2ccf2f0f3953|a-2ccf2f0f3953]] [[#^a-dd99e6cde54c|a-dd99e6cde54c]]
- s04 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-88d32df22c0a|a-88d32df22c0a]] [[#^a-454549a05235|a-454549a05235]]
- s05 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-58c4201b33f0|a-58c4201b33f0]]
- s06 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-b5e65b425b40|a-b5e65b425b40]] [[#^a-7dff3945238d|a-7dff3945238d]]
- s07 · Structured 31–31 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-88b97ce1fa93|a-88b97ce1fa93]]
- s08 · Structured 32–32 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-a4010f8931a6|a-a4010f8931a6]] [[#^a-0ddb1b71be4b|a-0ddb1b71be4b]]
- s09 · Structured 36–36 · Practical implications · [[#Evidence s09|evidence]] for [[#^a-58c4201b33f0|a-58c4201b33f0]] [[#^a-7dff3945238d|a-7dff3945238d]]
- s10 · Structured 40–40 · Limitations and open questions · [[#Evidence s10|evidence]] for [[#^a-f4424c5415e1|a-f4424c5415e1]] [[#^a-0ddb1b71be4b|a-0ddb1b71be4b]]
- s11 · Structured 44–44 · Knowledge graph · navigation · Related topic links.
- s12 · Structured 45–45 · Knowledge graph · navigation · Related topic links.
- s13 · Structured 46–46 · Knowledge graph · navigation · Related topic links.

### Evidence r02

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · How to read this note · lines 5–5

> This is a bottom-up trace of [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (280 files, cloned shallow at the commit current as of 2026-11-28), read file-by-file rather than summarized from its README. It exists alongside [Pstack Architecture: A Bottom-Up Analysis](Pstack%20Architecture-%20A%20Bottom-Up%20Analysis%20%E2%80%94%20Lauren%20Tan%2C%20cursor-plugins.md), which did the same thing for Lauren Tan's pstack plugin, and it borrows that note's layering convention on purpose, because the two systems make almost opposite bets at every layer: pstack is one engineer's narrow, compiler-grade stack built around a statechart DSL and a fleet of worker personas; agent-skills is a community-governed, whole-SDLC catalog whose most interesting engineering lives in its *measurement* of itself (a three-tier eval harness) and in two small, genuinely clever shell hooks that patch gaps in the host harness. This note is also explicitly not a rewrite of [Pocock vs Pstack vs Osmani Which Skill Pack Wins?](Pocock%20vs%20Pstack%20vs%20Osmani%20Which%20Skill%20Pack%20Wins%3F.md), which is a third-party video summary of the high-level positioning; everything below comes from reading the source files, scripts, and hooks directly, and goes well past what that video covers.

### Evidence r04

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · lines 11–11

> A skill is one directory under `skills/<kebab-case-name>/` with one required file, `SKILL.md`, and two optional subdirectories (`scripts/`, `references/`). The entire format is specified in `docs/skill-anatomy.md` and is enforced by a linter (Layer 5 below), not by convention alone:

### Evidence r05

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · lines 13–13

> - Frontmatter has exactly two required keys, `name` and `description`, plus four permitted optional ones (`license`, `compatibility`, `metadata`, `allowed-tools`) drawn from the external [Agent Skills spec](https://agentskills.io); the validator rejects any other top-level key (`docs/skill-anatomy.md:34`). Vendor-specific controls (`model`, `tools`, `max_turns`) are explicitly pushed into `metadata` or a per-agent adapter file rather than polluting the portable frontmatter.

### Evidence r06

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · lines 14–14

> - `description` must contain both *what* and *when* ("Guides agents through X. Use when Y") because it is the only text injected into the system prompt before the skill fires — the body loads lazily (`docs/skill-anatomy.md:42`, `:128-136`). This is the same "progressive disclosure" idea pstack's principles use, but here it is load-bearing for an entirely different reason: Layer 5's Tier 2 eval literally scores the description's token overlap against real user prompts, so a vague description is a measurable defect, not just a style complaint.

### Evidence r07

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · lines 15–15

> - The recommended section flow — Overview, When to Use, Process, Common Rationalizations, Red Flags, Verification — is a *recommended pattern*, not a rigid template (`docs/skill-anatomy.md:46`), but every one of the 26 skills I read follows it, because `scripts/lib/skill-lint.js` checks for it.

### Evidence r08

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 0: The Physical Unit — SKILL.md as a Markdown Contract · lines 17–17

> The single most important design rule in this layer is where shared material is allowed to live, and it is the opposite of what most "self-contained skill" specs assume. The Agent Skills spec treats a skill directory as fully self-contained, but `docs/skill-anatomy.md:118-126` explains why this repo deliberately breaks that: seven checklists (`references/*.md`) are used by multiple skills, so they live once at the repo root, and `node scripts/sync-shared-references.js` (110 lines) generates byte-identical copies into each consuming skill's own `skills/<name>/references/shared/` directory, marked `linguist-generated` in `.gitattributes` so they collapse in diffs. The generated copies exist *only* so that a `npx skills add --skill <name>` single-skill install (which copies only `skills/<name>/`) still finds its checklists locally; a whole-repo install never needs them. CI runs the sync script with `--check` and fails if a copy drifts (`docs/developer-onboarding.md:88`, `AGENTS.md:60`). This is a genuinely different solution to the "shared primitives" problem than pstack's, which puts its 24 principles in one place and has every skill *point* at them; agent-skills instead write-amplifies the source of truth into N physical copies specifically to survive a packaging boundary (the per-skill `npx` install) that pstack doesn't have to deal with.

### Evidence r09

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · lines 21–21

> This is the biggest structural divergence from pstack. Pstack's Layer 1 is 24 small, composable *principles* (verbs like "read-before-write") that higher skills assemble. agent-skills has no equivalent principle layer at all — its 26 skills (25 lifecycle skills + the `using-agent-skills` meta-skill, per `README.md:227`) are themselves the atomic unit, each one a complete, directly-invokable workflow mapped onto one of six phases:

### Evidence r10

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · lines 23–34

> ```
> DEFINE   interview-me, idea-refine, spec-driven-development, constraint-driven-development
> PLAN     planning-and-task-breakdown
> BUILD    incremental-implementation, test-driven-development, context-engineering,
>          source-driven-development, doubt-driven-development, frontend-ui-engineering,
>          api-and-interface-design
> VERIFY   browser-testing-with-devtools, debugging-and-error-recovery
> REVIEW   code-review-and-quality, code-simplification, security-and-hardening,
>          performance-optimization, accessibility-engineering
> SHIP     git-workflow-and-versioning, ci-cd-and-automation, deprecation-and-migration,
>          documentation-and-adrs, observability-and-instrumentation, shipping-and-launch
> ```

### Evidence r11

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · lines 36–36

> (`README.md:225-289`, `AGENTS.md:19-26`). There is no decomposition below the skill level; `test-driven-development/SKILL.md` is 400 lines of RED-GREEN-REFACTOR workflow, the Beyonce Rule, test-pyramid ratios (80/15/5), a test-size resource model (Small/Medium/Large), and a "Discover the Stack First" step that explicitly forbids assuming `npm test` — it says to read `package.json`/`pom.xml`/`go.mod`/`Cargo.toml` and use *this* repo's own test command, every time. That single instruction recurs almost verbatim in `constraint-driven-development/SKILL.md` Step 1 ("Detect before you ask") and is the closest thing to a cross-cutting principle this layer has: skills here encode *process discipline*, not reusable mechanical primitives.

### Evidence r12

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · lines 38–38

> Routing between these 26 is handled by one meta-skill, `skills/using-agent-skills/SKILL.md`, which is both a discovery flowchart (`task → phase → skill`) and a list of six "Core Operating Behaviors" injected at all times: Surface Assumptions, Manage Confusion Actively, Push Back When Warranted, Enforce Simplicity, Maintain Scope Discipline, Verify Don't Assume (`skills/using-agent-skills/SKILL.md:50-115`). These read almost line-for-line like the user's own CLAUDE.md house style (surface assumptions, stop on confusion, push back, simplicity-first, surgical scope) — a convergent discipline, not a copy, since this repo predates that comparison by design rather than reference.

### Evidence r13

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 1: The Atomic Layer — 26 Skills Organized by SDLC Phase, Not by Primitive · lines 40–40

> A second, more surprising divergence: `skills/using-agent-skills/SKILL.md` is **not statically loaded everywhere**. `docs/getting-started.md:43-47` and `hooks/session-start.sh` both say explicitly that if the host already discovers skills from their descriptions (Claude Code, Codex CLI), injecting the meta-skill as a second always-on router is an anti-pattern — "two routers for the same task." `hooks/session-start.sh` is a `SessionStart` hook that `cat`s the meta-skill into `additionalContext`, but a comment at its own top (lines 5-8) says it is *not wired into the plugin's hooks* and exists only for hosts without native skill routing. This is a hook shipped deliberately disconnected, documented as a reference implementation for other harnesses rather than this one — the opposite of pstack's posture, where every mechanism in the repo is live.

### Evidence r14

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 2: The Review Layer — Personas, Not Principles, Plus Seven Shared Checklists · lines 44–44

> Where pstack's reviewers are generated by composing principles, agent-skills' review layer is five standalone Markdown "personas" in `agents/` (`code-reviewer`, `security-auditor`, `test-engineer`, `web-performance-auditor`, `accessibility-auditor`), each one a complete system prompt with its own rubric, severity scale, and output template. `agents/code-reviewer.md` defines a five-axis rubric (Correctness, Readability, Architecture, Security, Performance) and a four-tier severity scale (Critical/Required/Optional/Nit); `agents/security-auditor.md` defines a parallel five-tier scale (Critical/High/Medium/Low/Info) and six review scopes including a dedicated "AI/LLM Features" section that maps findings to the OWASP Top 10 for LLM Applications and explicitly calls out prompt injection, excessive agency, and unbounded consumption as first-class categories (`agents/security-auditor.md:48-55`) — a sign this catalog is written with the assumption that the code under review may itself be agentic.

### Evidence r15

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 2: The Review Layer — Personas, Not Principles, Plus Seven Shared Checklists · lines 46–46

> The seven `references/*.md` checklists (`definition-of-done.md`, `testing-patterns.md`, `security-checklist.md`, `performance-checklist.md`, `accessibility-checklist.md`, `observability-checklist.md`, `orchestration-patterns.md`) are the closest thing to pstack's principle layer, but they are *reference material skills pull in*, not independently invocable units — `docs/skill-anatomy.md:118` is explicit that this is a deliberate pack-level choice, not an oversight. `references/definition-of-done.md` draws a sharp, reusable distinction worth noting on its own: Acceptance Criteria answer "did we build *this*?" per task, while Definition of Done is a fixed, standing bar answering "is it *ready*?" — "a Definition of Done that is renegotiated every sprint is not a Definition of Done" (`references/definition-of-done.md:59`).

### Evidence r16

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 2: The Review Layer — Personas, Not Principles, Plus Seven Shared Checklists · lines 48–48

> The single hard architectural rule governing this entire layer is stated identically in three places (`AGENTS.md:79`, `docs/agents.md:23`, `references/orchestration-patterns.md:5`): **"the user (or a slash command) is the orchestrator. Personas do not invoke other personas."** This is not just a style guideline — on Claude Code it is a platform-enforced constraint ("subagents cannot spawn other subagents," quoted verbatim in `docs/agents.md:105`), and `references/orchestration-patterns.md` catalogs it defensively: Pattern A ("router persona"), Pattern B (persona calling persona), Pattern C (sequential orchestrator that paraphrases), and Pattern D (deep persona trees) are all written up as named anti-patterns with worked "why this fails" arguments (`references/orchestration-patterns.md:282-342`), alongside five *endorsed* patterns, the most important being Pattern 3, parallel fan-out with merge — exactly one example of which exists in the whole repo: `/ship`.

### Evidence r17

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 3: The Orchestration Layer — Three Parallel Command Surfaces and One Fan-Out · lines 52–52

> Commands live in three structurally duplicated directories — `.claude/commands/*.md` (10 files, Claude Code), `.gemini/commands/*.toml` (10 files, Gemini CLI), and root `commands/*.toml` (10 files, the legacy Antigravity CLI adapter) — and CI enforces parity across all three (`docs/developer-onboarding.md:28`, checked by `scripts/validate-commands.js`, 212 lines). This triplication is the multi-harness tax: rather than one canonical command translated at install time, the repo keeps three hand-maintained, CI-synchronized copies, one per adapter directory (`README.md:359-371`'s "Project Structure" table makes this explicit as a design choice, not an accident — "renaming or merging them would break the tools that scan those exact locations").

### Evidence r18

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 3: The Orchestration Layer — Three Parallel Command Surfaces and One Fan-Out · lines 54–54

> `.claude/commands/ship.md` is the layer's most interesting artifact: it is the one command in the repo that is an actual multi-agent orchestrator rather than a single-skill wrapper. It fans out three Agent tool calls — `code-reviewer`, `security-auditor`, `test-engineer` — in a single assistant turn ("Issue all three Agent tool calls in a single assistant turn so they execute in parallel — sequential calls defeat the purpose," `.claude/commands/ship.md:12`), explicitly forbids persona-to-persona delegation ("Subagents cannot spawn other subagents — do not let one persona delegate to another," line 23), and then merges all three reports in the *main* context into a GO/NO-GO verdict with a mandatory rollback plan (lines 40-65). Rule 5 at the bottom is a concrete, numeric escape hatch: skip the fan-out only if the change touches ≤2 files, the diff is <50 lines, *and* it doesn't touch auth/payments/data-access/config — "otherwise, default to fan-out" (line 73). `/build auto` (`.claude/commands/build.md`) is the other command worth noting structurally: it collapses plan+build into one approved pass but is explicit that it removes "the human stepping *between* tasks, not the verification" — every task still gets its own RED/GREEN/regression/build/commit cycle, and step 6 names concrete stop conditions (irreversible operations, ambiguous spec, anything not revertible with `git revert`) that hand control back to `doubt-driven-development` or the user mid-run.

### Evidence r19

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 3: The Orchestration Layer — Three Parallel Command Surfaces and One Fan-Out · lines 56–56

> `docs/agents.md` adds one more wrinkle that doesn't appear in pstack at all: the same five persona files are designed to work *both* as Claude Code subagents (report-only, auto-discovered from the plugin's `agents/` directory) *and* as experimental "Agent Teams" teammates (bidirectional messaging, `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`) — with a worked example of using Agent Teams for "competing-hypothesis debugging," where three teammates built from the same persona files argue with each other over which of four root causes explains an intermittent checkout hang, and converge only when two of them can disprove the others (`references/orchestration-patterns.md:174-278`). The same persona Markdown file produces a report-only subagent in one mode and an argumentative teammate in the other; the frontmatter says which `skills`/`mcpServers` apply in which mode (teammates ignore persona-level `skills`/`mcpServers` and inherit the session's instead, line 139).

### Evidence r20

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 60–60

> This is the one piece of the repo that is genuinely surprising shell engineering rather than prompt engineering, and it has no pstack analog at all. `hooks/simplify-ignore.sh` (464 lines) solves a real, narrow problem: a user wants to mark code blocks `simplify-ignore-start`/`simplify-ignore-end` so an agent literally never sees them (not "please don't touch this" — the bytes are hidden), while still letting normal edits to the rest of the file go through cleanly.

### Evidence r21

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 62–62

> The mechanism, traced through its four hook entry points:

### Evidence r22

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 64–64

> - **PreToolUse on `Read`** (lines 376-424): on the first read of a file containing a `simplify-ignore-start` marker, it backs up the real file to `.claude/.simplify-ignore-cache/<file-id>.bak` (`file_id` = truncated `shasum`/`sha1sum` of the path), then rewrites the file *in place on disk* — `filter_file` (lines 71-154) replaces each marked block with a single-line placeholder `BLOCK_<8-hex-hash>[: reason]`, content-addressed by the hash of the block's own text, and caches the real block bytes under that hash. An `mkdir`-based lock (lines 396-407) guards against two concurrent sessions racing the same file, with stale-lock reclamation after 60 seconds.

### Evidence r23

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 65–65

> - **PostToolUse on `Edit`/`Write`** (lines 427-464): `expand_file` (lines 159-251) walks the edited file and substitutes each surviving `BLOCK_<hash>` placeholder back with its cached real content, with a three-tier fuzzy-match fallback (exact match → line-reindented match → hash-token-only match, lines 186-224) for the case where the model paraphrased or re-indented the placeholder it was never supposed to touch. If the model deleted a placeholder outright, the hook refuses to silently lose the block: it returns exit code 2 with the missing blocks listed verbatim in stderr, telling the model to restore them, and the file is *not* expanded or re-backed-up until it does (lines 437-443).

### Evidence r24

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 66–66

> - **Stop** (lines 316-370): at session end, for every file still tracked, it checks `file_is_whole` (lines 290-303) — a genuinely clever self-consistency check: re-run `filter_file` on the file currently on disk and compare the resulting block hashes against what's cached. If they match exactly, the *real* file was put back by something the hook never saw (a `git checkout`, a stash, an editor undo) and is therefore newer and authoritative than the cached backup, so the hook steps aside and keeps the superseded backup as a numbered `.superseded.$$` file rather than clobbering the user's revert (`set_aside_backup`, lines 306-313). Otherwise it expands whatever placeholders remain in place; if a placeholder went missing with no trace, it preserves the model's rewrite as a `.recovered` file *before* restoring the pristine backup over it, so nothing is silently lost on either side.

### Evidence r25

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 68–68

> A code comment at the top explains the one correctness property the whole design hangs on: *"The file on disk ALWAYS has placeholders while the session is active. The real content is that file with its placeholders expanded; the backup holds the last state the hook itself saw"* (lines 10-13) — i.e. the backup is explicitly demoted to a recovery fallback, never the primary source of truth, which is why `file_is_whole` has to exist at all.

### Evidence r26

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 70–70

> `hooks/sdd-cache-pre.sh` / `hooks/sdd-cache-post.sh` are a smaller, related pair worth a shorter trace: they wrap `WebFetch` with an HTTP-validator-based cache (ETag/Last-Modified only — explicitly "no TTL: if validators don't catch a change, nothing will," `hooks/sdd-cache-pre.sh:9`). The post-hook issues a `HEAD` after every fetch to capture validators (falling back to parsing only the *last* paragraph of a redirect chain's headers so it doesn't cache a 301 hop's stale validators, `hooks/sdd-cache-post.sh:84-90`); the pre-hook revalidates with a conditional `HEAD` on the next fetch and, on a genuine `304`, blocks the real `WebFetch` call (exit code 2) and hands back the cached body *plus the original caller's prompt*, so the new caller can judge for itself whether yesterday's extraction angle still answers today's question (`hooks/sdd-cache-pre.sh:95-101`). Entries with no validator at all are never cached, because there is no way to safely revalidate them.

### Evidence r27

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 4: The Distinctive Engineered Subsystem — `simplify-ignore.sh`, a Content-Addressed Block-Hiding Filter · lines 72–72

> Both hooks are tested by their own matching regression-test scripts (`hooks/simplify-ignore-test.sh`, 652 lines; `hooks/sdd-cache-test.sh`, 268 lines; `hooks/session-start-test.sh`, 47 lines), and `docs/developer-onboarding.md:81-85` makes these three scripts a mandatory part of CI whenever `hooks/` or the meta-skill changes — the repo's only hand-written shell is also its only shell with its own hand-written test suite.

### Evidence r28

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · lines 76–76

> This is the layer with no pstack equivalent at all, and the repo's own `docs/comparison.md` names it as the explicit point of differentiation from both Superpowers and Matt Pocock's skills ("Neither of the other two ships that kind of in-repo, catalog-wide measurement today," `docs/comparison.md:56`). Three tiers, in `evals/README.md`:

### Evidence r29

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · lines 78–78

> - **Tier 1, structural** — free, CI, deterministic: `scripts/validate-skills.js` (92 lines) is a thin CLI wrapper over the real logic in `scripts/lib/skill-lint.js` (639 lines, with its own 762-line test file), which checks frontmatter shape, required sections, line budgets, and (separately, via `lintPersona`) the three persona-specific rules from `docs/agents.md`. `scripts/validate-reference-links.js` (196 lines) checks that every link from a skill into `references/` resolves, including `#anchor` fragments. `scripts/validate-commands.js` and `scripts/validate-artifact-paths.js` check parity across the three command surfaces and that `SPEC.md`/`tasks/plan.md`/`tasks/todo.md` paths agree everywhere they're mentioned.

### Evidence r30

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · lines 79–79

> - **Tier 2, trigger & routing** — also free and deterministic, and this repo's genuine addition over prior art (`evals/README.md:12`, citing Anthropic's skill-creator and Superpowers as the two existing approaches it borrows from and extends). `scripts/run-evals.js` (814 lines) implements a from-scratch, zero-dependency TF-IDF ranker: a custom light stemmer (`stem()`, handling `-ing`/`-ations`/`-ification`/doubled-consonant/trailing-y folding, lines 73-100) plus a hand-maintained token-alias map for register mismatches a stemmer can't fix (`doc`→`document`, `auth`→`authenticate`, `repo`→`repository`, lines 108-121), builds a per-skill TF-IDF document weighting the skill's own name 2× against its description (`buildCorpus`, lines 138-153), and ranks a user prompt against every skill's vector by cosine similarity (`rankSkills`, lines 175-183). CI enforces `--min-rank1 95` (positive prompts must rank their own skill first ≥95% of the time) and a pairwise description-collision check that errors above 75% similarity and warns above 50% (`evals/README.md:178`).

### Evidence r31

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · lines 80–80

> - **Tier 3, behavioral** — opt-in, spends tokens, never in CI: `run-evals.js --behavioral <skill>` runs a real headless `claude` invocation per case in a throwaway git repo seeded from `evals/fixtures/<skill>/`, grading the full `--output-format stream-json` trace (tool calls included) against per-case `expectations[]`, adopting Anthropic skill-creator's `evals.json` schema verbatim rather than inventing a new one.

### Evidence r32

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · lines 82–82

> `evals/README.md`'s own changelog of description-tuning experiments (lines 116-131) is itself unusual primary-source material: it documents, with exact before/after fire-rates across specific Claude Code CLI point releases, which exact clauses in a skill's *description* moved its real routing rate. The `test-driven-development` description's current wording — "even when the code is pasted inline, the request does not mention tests and the answer looks obvious from reading it" (`skills/test-driven-development/SKILL.md:3`) — exists because an earlier version fired 0/6 on "Fix this bug … here is the function," and only naming that exact failure mode in the description moved it to 6/6 (`evals/README.md:122`). The same document also records that this number is *not stable across CLI versions* — a re-run on CLI 2.1.312 dropped the same clause's fire-rate back to 1/12 because the underlying router changed, which the repo treats as a finding about the host, not a regression in the skill (`evals/README.md:126`). Two live rule-driven artifacts (`scripts/validate-skills.js` structural checks, `run-evals.js` routing checks) sit next to one genuinely empirical, continuously-revised log of how a frontier-model router actually behaves on real phrasings — a rare thing to find checked into a prompt-pack's own repository.

### Evidence r33

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 5: The Eval Framework — Three Tiers, One Written by This Repo · lines 84–84

> A fourth, separate mechanism — `claude plugin eval` (Claude Code ≥2.1.269), documented in `evals/README.md:103-116` — loads the whole plugin and scores natural-language cases under `evals/plugin/` with-and-without the plugin installed, reporting a `Δ` column for what the skill actually adds to the reply, not just whether it fired. This is distinct from Tier 2 (lexical/offline) in that it exercises the live host router.

### Evidence r34

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 6: `constraint-driven-development` — a Skill That Writes a Machine-Checkable Contract · lines 88–88

> Worth tracing as a second distinctive subsystem because it is structurally unlike every other skill in the catalog: most skills are pure process prose, but this one's job is to *produce an artifact other tooling then enforces*. Its four-question interview (each with a stated default, so "I don't know" still produces a working config, `skills/constraint-driven-development/SKILL.md:58-89`) writes `CONSTRAINTS.md` — a floor (suppression comments, stubs, skipped tests — always enforced, no setup) plus a table of numbered dimensions, each naming the exact command that checks it (coverage via `vitest run --coverage` + a `git diff` intersection so the suite never runs twice just to get a number, line 167; axe/Lighthouse explicitly gated on having a real URL to hit, since a CLI or library has nothing to audit, line 165).

### Evidence r35

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Layer 6: `constraint-driven-development` — a Skill That Writes a Machine-Checkable Contract · lines 90–90

> The skill explicitly reasons about its own circularity: Step 6 ranks checks by "can the agent make this pass by writing code that doesn't work?" into External (axe-core, `osv-scanner`, Lighthouse — the agent can't argue with a vulnerability database), Project (your own lint rules — a human owns the file), and Suite (your own tests — "the only genuinely circular one"), and requires at least one External check before calling the bar real (`skills/constraint-driven-development/SKILL.md:225-231`). `references/floor-guard.md`'s shipped Node reference implementation (187 lines) is a diff-scoped regex scanner for the five "cheapest road to green" moves (silenced checker, test made easier, unfinished stub, threshold loosened, new undiscussed exception) that specifically reads both tracked and *untracked* diffs (`git diff` alone misses new files, line 47-56) and parses `CONSTRAINTS.md`'s own prose for min/max direction words around each number so it can tell "threshold tightened" from "threshold loosened" without being told which table row means which (`thresholds()`, lines 139-150). `scripts/quality-gate.mjs` (45 lines) is the enforcement half for `semgrep`/`axe` specifically, and is written defensively against the one way those two scanners can lie: both can exit 0 on a truncated or error-only scan, so the gate throws on an incomplete scan shape (missing `paths.scanned`, non-empty `errors[]`) before it ever looks at severity counts, rather than trusting the tool's own exit code.

### Evidence r36

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 94–94

> **The catalog depth is real but the "atomic layer" claim doesn't survive a literal reading.** `docs/comparison.md`'s own framing — "SDLC phases behind a meta-skill router" — undersells how little decomposition exists below the skill. Pstack has a visible, separately-citable atomic layer (24 principles) that composite skills assemble; agent-skills' 26 skills are each monolithic, well-structured, 300-500-line workflows with no shared primitive layer beneath them except the seven `references/` checklists, which are explicitly reference material, not invocable units. The "whole lifecycle" breadth claim, by contrast, holds up completely once read skill-by-skill: six phases, 26 skills, genuinely no overlap I could find between e.g. `code-simplification`'s Chesterton's-Fence framing and `code-review-and-quality`'s five-axis rubric.

### Evidence r37

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 96–96

> **The two most interesting engineering artifacts in the repo are a shell hook and an eval harness, not a skill.** `simplify-ignore.sh`'s content-addressed placeholder/fuzzy-match/crash-recovery design (Layer 4) and `run-evals.js`'s from-scratch TF-IDF router with its own stemmer and token-alias table (Layer 5) are both doing real, testable systems work that happens to live inside what markets itself as a prompt pack. Neither is mentioned in the top-level README's feature table; both are load-bearing for claims the README does make ("the only one of the three with catalog-wide evals," `docs/comparison.md:56`).

### Evidence r38

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 98–98

> **Orchestration discipline is enforced by elimination, not by trust.** Where pstack builds a worker/playbook/subagent hierarchy and documents how deep it's allowed to go, agent-skills instead names every tempting anti-pattern it refuses to build (router persona, persona-calling-persona, paraphrasing orchestrator, deep persona trees — `references/orchestration-patterns.md:282-342`) and leans on a platform guarantee ("subagents cannot spawn subagents") to make three of the four structurally impossible to violate by accident. The one pattern it does endorse, parallel fan-out (`/ship`), exists exactly once, with an explicit numeric threshold (`≤2 files AND <50 lines AND` no sensitive surface) for when it's allowed to skip the fan-out — orchestration-as-exception rather than orchestration-as-default.

### Evidence r39

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 100–100

> **Self-measurement is the load-bearing idea, and it's partly honest about its own limits.** `evals/README.md`'s changelog of description-wording experiments across CLI versions is the most unusual document in the repo: it's an empirical log that openly reports when its own prior findings stopped replicating because the host model router changed between point releases (lines 122, 126), rather than a static claim of "this works." That is a different relationship to evidence than most skill documentation in this space, pstack's included — closer to a lab notebook than a feature list.

### Evidence r40

[[AI Engineer - Raw/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 102–102

> **The multi-harness surface is wide, costly, and explicitly acknowledged as a maintenance tax.** Three command directories kept in CI-enforced lockstep (Layer 3), generated reference copies that exist purely to survive one packaging path (`npx skills add --skill`, Layer 0), and a README section (`README.md:355-371`) that names each adapter directory's "why it can't be merged" reason up front — this repo pays a real structural cost for ten-plus-host portability that a single-harness system like pstack never has to budget for, and documents that cost rather than hiding it.

### Evidence s01

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Overview · lines 16–16

> A source-level reading of Addy Osmani’s agent-skills repository. The pack organizes complete workflows by software delivery phase and backs them with shared review checklists, command adapters, and a layered evaluation harness.

### Evidence s02

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Central claim · lines 20–20

> The distinguishing infrastructure is how the pack measures skill discovery and behavior, translates constraints into checks, and maintains equivalent command surfaces across supported clients.

### Evidence s03

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Key concepts and mechanisms · lines 24–24

> - The snapshot contains 26 skills grouped by delivery phase. Most are complete workflows. Shared reference checklists let reviewer personas apply a consistent bar.

### Evidence s04

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Key concepts and mechanisms · lines 25–25

> - The `ship` command dispatches specialist reviewers through the orchestrator. The architecture limits nested persona calls and keeps reviewers focused on their own evidence.

### Evidence s05

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Key concepts and mechanisms · lines 26–26

> - Evaluation separates linting, deterministic routing tests, and optional behavioral runs in disposable repositories. The routing ranker is a proxy for discovery, while the behavioral tier examines actual agent traces.

### Evidence s06

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Key concepts and mechanisms · lines 27–27

> - `constraint-driven-development` produces a structured requirements artifact for downstream checks and distinguishes externally verifiable constraints from checks the agent can satisfy without delivering working behavior.

### Evidence s07

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Evidence and examples · lines 31–31

> - `simplify-ignore.sh` temporarily hides marked regions of a working file behind content-addressed placeholders and restores them using a cached copy. The hook’s recovery paths and live-file mutations are part of its operating trade-off.

### Evidence s08

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Evidence and examples · lines 32–32

> - The source records changes in routing behavior between host versions and uses CI to align its parallel command surfaces. The recorded findings show why both the host and the packaging path belong in the test matrix.

### Evidence s09

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Practical implications · lines 36–36

> Evaluate the skill file, the conditions that load it, and the agent behavior it produces as separate layers. Tie consequential requirements to checks that inspect the artifact or its actual behavior.

### Evidence s10

[[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Source note]] · Limitations and open questions · lines 40–40

> This is an analysis of a repository snapshot. Routing results depend on the tested client version, and a deterministic ranking proxy cannot establish how a live host will route every request.

<!-- kg-data
{
  "id": "osmani-agent-skills-architecture",
  "raw": "Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills.md",
  "title": "Agent Skills Architecture: A Bottom-Up Analysis",
  "source_kind": "analysis",
  "url": "https://github.com/addyosmani/agent-skills",
  "published": null,
  "entities": {
    "osmani-agent-skills-snapshot": [
      "Osmani agent-skills November 2026 snapshot",
      "artifact",
      "Repository-level study at the shallow checkout current on 2026-11-28."
    ],
    "osmani-skill-anatomy-contract": [
      "Osmani skill file contract",
      "rule",
      "Enforce required metadata, permitted optional fields, portable structure and body conventions."
    ],
    "osmani-shared-reference-sync": [
      "Osmani generated shared reference sync",
      "implementation",
      "Create identical local checklist copies so a single-skill install resolves shared references."
    ],
    "osmani-shared-checklists": [
      "Osmani shared skill checklists",
      "artifact",
      "Common readiness, testing, security, performance, accessibility, observability and orchestration references."
    ],
    "osmani-lifecycle-catalog": [
      "Osmani six-phase skills catalog",
      "artifact",
      "Each standard skill packages a complete delivery workflow; the onboarding skill routes among phases."
    ],
    "osmani-using-agent-skills": [
      "Osmani using-agent-skills meta-skill",
      "implementation",
      "Route task to lifecycle phase to skill and describe cross-cutting operating behaviors."
    ],
    "osmani-session-start-adapter": [
      "Osmani reference SessionStart adapter",
      "implementation",
      "Example hook injecting the meta-skill only for hosts without their own discovery layer."
    ],
    "osmani-review-personas": [
      "Osmani specialist reviewer personas",
      "artifact",
      "Five independent prompts with specialized rubrics, severity and result formatting."
    ],
    "osmani-code-reviewer": [
      "Osmani code-reviewer",
      "agent",
      "Evaluates correctness, readability, architecture, security, and performance with a four-level severity scale."
    ],
    "osmani-security-auditor": [
      "Osmani security-auditor",
      "agent",
      "Reviews scoped security concerns with tailored risk severity and LLM-specific checks."
    ],
    "osmani-test-engineer": [
      "Osmani test-engineer",
      "agent",
      "Independently reviews test and verification quality."
    ],
    "osmani-web-performance-auditor": [
      "Osmani web-performance-auditor",
      "agent",
      "Reviews runtime performance with a domain-specific rubric."
    ],
    "osmani-accessibility-auditor": [
      "Osmani accessibility-auditor",
      "agent",
      "Reviews inclusive interface behavior and accessibility requirements."
    ],
    "acceptance-criteria": [
      "Change acceptance criteria",
      "rule",
      "Task-specific requirements determining whether the intended change was built."
    ],
    "definition-of-done": [
      "Standing definition of done",
      "rule",
      "Shared release-readiness criteria that continue across individual changes."
    ],
    "osmani-persona-no-delegation": [
      "Osmani persona orchestration boundary",
      "rule",
      "Human or slash command coordinates, and reviewer personas do not spawn other personas."
    ],
    "osmani-command-adapter-parity": [
      "Osmani command surface parity",
      "rule",
      "Keep separate host-specific command directories functionally synchronized through CI."
    ],
    "osmani-ship-orchestration": [
      "Osmani /ship orchestration",
      "process",
      "Classify change risk, run bounded independent review when needed, and produce a rollback-backed decision."
    ],
    "osmani-ship-classify": [
      "Classify shipping change",
      "step",
      "Determine files, diff size and sensitive areas before review."
    ],
    "osmani-ship-fanout": [
      "Fan out independent reviews",
      "step",
      "Launch code, testing and security reviewers together."
    ],
    "osmani-ship-streamlined": [
      "Use streamlined review",
      "step",
      "Skip specialist fan-out only when all small-change constraints are satisfied."
    ],
    "osmani-ship-consolidate": [
      "Consolidate readiness and rollback",
      "step",
      "Merge independent reports and ground GO or NO-GO in criteria and rollback plan."
    ],
    "osmani-build-auto": [
      "Osmani /build auto workflow",
      "process",
      "Run aligned plan and implementation with per-task test, regression, build and commit steps and explicit escalation."
    ],
    "osmani-build-agent-teams": [
      "Osmani experimental Agent Teams mode",
      "implementation",
      "Use the same persona source for bidirectional teammates rather than report-only review."
    ],
    "osmani-simplify-ignore": [
      "Osmani simplify-ignore hook",
      "implementation",
      "Temporarily hide marked file regions behind content-addressed placeholders and restore edits safely."
    ],
    "osmani-simplify-ignore-workflow": [
      "Osmani simplify-ignore workflow",
      "process",
      "Filter marked blocks, preserve hidden bytes through visible edits, and restore based on evidence at exit."
    ],
    "osmani-simplify-lock-filter": [
      "Back up and hide protected regions under a lock",
      "step",
      "Keep copies of the original and marked bytes while replacing hidden regions in the file."
    ],
    "osmani-simplify-recover-blocks": [
      "Restore edited regions with preserved blocks",
      "step",
      "Expand matched placeholders if still present and reject missing references."
    ],
    "osmani-simplify-stop-reconcile": [
      "Reconcile active file on stop",
      "step",
      "Accept verified newer source or preserve partial changes then recover content."
    ],
    "osmani-simplify-active-file-contract": [
      "Osmani filtered-file authority contract",
      "rule",
      "During a session, the working file plus expansion map represents current state; backup is fallback."
    ],
    "osmani-fetch-validator-cache": [
      "Osmani validator-based WebFetch cache",
      "implementation",
      "Use current HTTP validators to reuse content when still unchanged."
    ],
    "osmani-hook-regression-suite": [
      "Osmani shell hook regression suite",
      "dataset",
      "Regression scripts for block filtering, HTTP validators and session-start injection."
    ],
    "osmani-skill-eval-stack": [
      "Osmani three-tier skill evaluation system",
      "method",
      "Separate static validation, offline routing proxy, and optional behavioral runs."
    ],
    "osmani-skill-structure-validation": [
      "Osmani Tier 1 structural validation",
      "method",
      "Deterministic check of schemas, anchors, paths, and host adapter parity."
    ],
    "osmani-routing-ranker": [
      "Osmani Tier 2 routing ranker",
      "implementation",
      "Deterministic custom TF-IDF proxy over skill names and descriptions."
    ],
    "osmani-behavioral-eval": [
      "Osmani Tier 3 behavioral runs",
      "method",
      "Run live headless agents over disposable fixtures and compare observed actions to expectations."
    ],
    "osmani-td-description-routing-study": [
      "Osmani TDD description routing study",
      "experiment",
      "Tracked real activation changes for specific prompt and host versions."
    ],
    "osmani-plugin-live-eval": [
      "Osmani plugin live evaluation",
      "method",
      "Compare agent output with or without the full plugin under the real host."
    ],
    "osmani-constraint-driven-development": [
      "Osmani constraint-driven development skill",
      "implementation",
      "Elicit an executable project constraint contract and test its enforcement."
    ],
    "osmani-constraints-artifact": [
      "Osmani CONSTRAINTS.md",
      "artifact",
      "Always-enforced floor and numbered constraint dimensions with runnable checks."
    ],
    "osmani-constraint-fail-floor": [
      "Osmani anti-gaming floor guard",
      "implementation",
      "A diff-scoped check for weakened tests, changed thresholds and other false-green paths."
    ],
    "osmani-quality-gate": [
      "Osmani scan-completeness gate",
      "implementation",
      "Reject scanner output that lacks completeness evidence before using severity and success."
    ],
    "osmani-constraint-check-classes": [
      "Osmani check independence taxonomy",
      "artifact",
      "Separate external, project-owned and suite checks by susceptibility to false success."
    ],
    "osmani-interview-me": [
      "Osmani interview-me skill",
      "implementation",
      "Invocable workflow in the define phase of Osmani's agent-skills snapshot."
    ],
    "osmani-idea-refine": [
      "Osmani idea-refine skill",
      "implementation",
      "Invocable workflow in the define phase of Osmani's agent-skills snapshot."
    ],
    "osmani-spec-driven-development": [
      "Osmani spec-driven-development skill",
      "implementation",
      "Invocable workflow in the define phase of Osmani's agent-skills snapshot."
    ],
    "osmani-planning-and-task-breakdown": [
      "Osmani planning-and-task-breakdown skill",
      "implementation",
      "Invocable workflow in the plan phase of Osmani's agent-skills snapshot."
    ],
    "osmani-incremental-implementation": [
      "Osmani incremental-implementation skill",
      "implementation",
      "Invocable workflow in the build phase of Osmani's agent-skills snapshot."
    ],
    "osmani-test-driven-development": [
      "Osmani test-driven-development skill",
      "implementation",
      "Invocable workflow in the build phase of Osmani's agent-skills snapshot."
    ],
    "osmani-context-engineering": [
      "Osmani context-engineering skill",
      "implementation",
      "Invocable workflow in the build phase of Osmani's agent-skills snapshot."
    ],
    "osmani-source-driven-development": [
      "Osmani source-driven-development skill",
      "implementation",
      "Invocable workflow in the build phase of Osmani's agent-skills snapshot."
    ],
    "osmani-frontend-ui-engineering": [
      "Osmani frontend-ui-engineering skill",
      "implementation",
      "Invocable workflow in the build phase of Osmani's agent-skills snapshot."
    ],
    "osmani-api-and-interface-design": [
      "Osmani api-and-interface-design skill",
      "implementation",
      "Invocable workflow in the build phase of Osmani's agent-skills snapshot."
    ],
    "osmani-browser-testing-with-devtools": [
      "Osmani browser-testing-with-devtools skill",
      "implementation",
      "Invocable workflow in the verify phase of Osmani's agent-skills snapshot."
    ],
    "osmani-debugging-and-error-recovery": [
      "Osmani debugging-and-error-recovery skill",
      "implementation",
      "Invocable workflow in the verify phase of Osmani's agent-skills snapshot."
    ],
    "osmani-code-review-and-quality": [
      "Osmani code-review-and-quality skill",
      "implementation",
      "Invocable workflow in the review phase of Osmani's agent-skills snapshot."
    ],
    "osmani-code-simplification": [
      "Osmani code-simplification skill",
      "implementation",
      "Invocable workflow in the review phase of Osmani's agent-skills snapshot."
    ],
    "osmani-security-and-hardening": [
      "Osmani security-and-hardening skill",
      "implementation",
      "Invocable workflow in the review phase of Osmani's agent-skills snapshot."
    ],
    "osmani-performance-optimization": [
      "Osmani performance-optimization skill",
      "implementation",
      "Invocable workflow in the review phase of Osmani's agent-skills snapshot."
    ],
    "osmani-accessibility-engineering": [
      "Osmani accessibility-engineering skill",
      "implementation",
      "Invocable workflow in the review phase of Osmani's agent-skills snapshot."
    ],
    "osmani-git-workflow-and-versioning": [
      "Osmani git-workflow-and-versioning skill",
      "implementation",
      "Invocable workflow in the ship phase of Osmani's agent-skills snapshot."
    ],
    "osmani-ci-cd-and-automation": [
      "Osmani ci-cd-and-automation skill",
      "implementation",
      "Invocable workflow in the ship phase of Osmani's agent-skills snapshot."
    ],
    "osmani-deprecation-and-migration": [
      "Osmani deprecation-and-migration skill",
      "implementation",
      "Invocable workflow in the ship phase of Osmani's agent-skills snapshot."
    ],
    "osmani-documentation-and-adrs": [
      "Osmani documentation-and-adrs skill",
      "implementation",
      "Invocable workflow in the ship phase of Osmani's agent-skills snapshot."
    ],
    "osmani-observability-and-instrumentation": [
      "Osmani observability-and-instrumentation skill",
      "implementation",
      "Invocable workflow in the ship phase of Osmani's agent-skills snapshot."
    ],
    "osmani-shipping-and-launch": [
      "Osmani shipping-and-launch skill",
      "implementation",
      "Invocable workflow in the ship phase of Osmani's agent-skills snapshot."
    ],
    "shared-resource-serialization": [
      "Shared resource serialization",
      "method",
      "Serialize access where concurrent work must update a shared state."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "osmani-agent-skills-repo",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "osmani-agent-skills-snapshot",
      "evaluates",
      "osmani-agent-skills-repo",
      "observation",
      [
        "r02",
        "s10"
      ],
      {
        "checked_out": "2026-11-28",
        "basis": "Repository files rather than the comparison video."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "enforces",
      "osmani-skill-anatomy-contract",
      "description",
      [
        "r04",
        "r05",
        "r06",
        "r07"
      ],
      {
        "required": [
          "name",
          "description"
        ],
        "optional": [
          "license",
          "compatibility",
          "metadata",
          "allowed-tools"
        ],
        "recommended_body": [
          "Overview",
          "When to Use",
          "Process",
          "Common Rationalizations",
          "Red Flags",
          "Verification"
        ],
        "scope": "Host-specific controls go in metadata or adapters."
      }
    ],
    [
      "osmani-skill-anatomy-contract",
      "applies",
      "agent-skills-format",
      "description",
      [
        "r04",
        "r05"
      ]
    ],
    [
      "osmani-skill-anatomy-contract",
      "uses",
      "agent-skill-progressive-disclosure",
      "description",
      [
        "r06"
      ],
      {
        "scope": "Description explains what and when. Put activation indicators where routing can see them."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "uses",
      "osmani-shared-reference-sync",
      "description",
      [
        "r08",
        "r40"
      ],
      {
        "scope": "CI checks byte-identical generated copies for isolated installs. Root files remain canonical."
      }
    ],
    [
      "osmani-shared-reference-sync",
      "consumes",
      "osmani-shared-checklists",
      "description",
      [
        "r08"
      ]
    ],
    [
      "osmani-agent-skills-repo",
      "has_part",
      "osmani-lifecycle-catalog",
      "description",
      [
        "r09",
        "r10",
        "r11",
        "r36",
        "s01",
        "s03"
      ],
      {
        "granularity": "Whole workflows with shared reference checklists; Pstack additionally exposes short invocable principles."
      }
    ],
    [
      "osmani-using-agent-skills",
      "selects",
      "osmani-lifecycle-catalog",
      "description",
      [
        "r12"
      ],
      {
        "route": "Task → phase → skill.",
        "behaviors": [
          "surface assumptions",
          "actively resolve confusion",
          "push back",
          "simplicity",
          "scope discipline",
          "verify"
        ]
      }
    ],
    [
      "osmani-session-start-adapter",
      "invokes",
      "osmani-using-agent-skills",
      "description",
      [
        "r13"
      ],
      {
        "configuration": "Reference hook not wired in default plugin; only for hosts without native skill discovery."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "contains",
      "osmani-review-personas",
      "description",
      [
        "r14",
        "s03"
      ],
      {
        "scope": "Complete system prompts with their own rubrics, severity semantics and outputs."
      }
    ],
    [
      "osmani-review-personas",
      "uses",
      "osmani-shared-checklists",
      "description",
      [
        "r15",
        "s03"
      ],
      {
        "member_references": [
          "definition of done",
          "testing",
          "security",
          "performance",
          "accessibility",
          "observability",
          "orchestration"
        ]
      }
    ],
    [
      "osmani-shared-checklists",
      "contains",
      "acceptance-criteria",
      "definition",
      [
        "r15"
      ]
    ],
    [
      "osmani-shared-checklists",
      "contains",
      "definition-of-done",
      "definition",
      [
        "r15"
      ]
    ],
    [
      "osmani-agent-skills-repo",
      "enforces",
      "osmani-persona-no-delegation",
      "description",
      [
        "r16",
        "r38",
        "s04"
      ],
      {
        "platform": "Claude Code subagents cannot spawn subagents. Anti-patterns include router persona, nested calls, paraphrasing and deep trees."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "enforces",
      "osmani-command-adapter-parity",
      "description",
      [
        "r17",
        "r40",
        "s02",
        "s08"
      ],
      {
        "adapters": [
          ".claude Markdown",
          "Gemini CLI TOML",
          "legacy Antigravity TOML"
        ],
        "enforcement": "CI validation prevents differences without merging host-specific entry arrangements."
      }
    ],
    [
      "osmani-ship-orchestration",
      "enforces",
      "osmani-persona-no-delegation",
      "description",
      [
        "r18",
        "r38",
        "s04"
      ]
    ],
    [
      "osmani-ship-fanout",
      "invokes",
      "osmani-code-reviewer",
      "description",
      [
        "r18"
      ]
    ],
    [
      "osmani-ship-fanout",
      "invokes",
      "osmani-security-auditor",
      "description",
      [
        "r18"
      ]
    ],
    [
      "osmani-ship-fanout",
      "invokes",
      "osmani-test-engineer",
      "description",
      [
        "r18"
      ]
    ],
    [
      "osmani-ship-consolidate",
      "applies",
      "definition-of-done",
      "description",
      [
        "r18"
      ]
    ],
    [
      "osmani-agent-skills-repo",
      "implements",
      "osmani-build-auto",
      "description",
      [
        "r18"
      ],
      {
        "checks": "Each task keeps RED, GREEN, regression, build and commit. Stop on ambiguity, irreversible operations or actions a revert cannot undo."
      }
    ],
    [
      "osmani-build-agent-teams",
      "uses",
      "osmani-review-personas",
      "description",
      [
        "r19"
      ],
      {
        "example": "Competing hypotheses exchange counterevidence. Teammates inherit session tools unlike isolated subagents."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "has_part",
      "osmani-simplify-ignore",
      "description",
      [
        "r20",
        "r37",
        "s07"
      ]
    ],
    [
      "osmani-simplify-ignore",
      "implements",
      "osmani-simplify-ignore-workflow",
      "description",
      [
        "r21",
        "r22",
        "r23",
        "r24"
      ]
    ],
    [
      "osmani-simplify-ignore-workflow",
      "enforces",
      "osmani-simplify-active-file-contract",
      "description",
      [
        "r25"
      ]
    ],
    [
      "osmani-simplify-lock-filter",
      "applies",
      "shared-resource-serialization",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-simplify-recover-blocks",
      "enforces",
      "osmani-simplify-active-file-contract",
      "description",
      [
        "r23"
      ],
      {
        "fallback": "Exact line, reindented line, or matching hash token. Missing placeholder is a hard stop."
      }
    ],
    [
      "osmani-simplify-stop-reconcile",
      "enforces",
      "osmani-simplify-active-file-contract",
      "description",
      [
        "r24"
      ],
      {
        "cases": "A matching whole file written elsewhere is kept; a missing block preserves edited bytes and recovers the last good copy."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "has_part",
      "osmani-fetch-validator-cache",
      "description",
      [
        "r26"
      ],
      {
        "reuse": "ETag or Last-Modified on final response, revalidate conditionally, reuse on 304, keep original extraction prompt with result."
      }
    ],
    [
      "osmani-hook-regression-suite",
      "evaluates",
      "osmani-simplify-ignore",
      "description",
      [
        "r27"
      ]
    ],
    [
      "osmani-hook-regression-suite",
      "evaluates",
      "osmani-fetch-validator-cache",
      "description",
      [
        "r27"
      ]
    ],
    [
      "osmani-hook-regression-suite",
      "evaluates",
      "osmani-session-start-adapter",
      "description",
      [
        "r27"
      ]
    ],
    [
      "osmani-agent-skills-repo",
      "uses",
      "osmani-skill-eval-stack",
      "description",
      [
        "r28",
        "r37",
        "s02",
        "s05",
        "s09"
      ]
    ],
    [
      "osmani-skill-eval-stack",
      "has_part",
      "osmani-skill-structure-validation",
      "description",
      [
        "r29"
      ]
    ],
    [
      "osmani-skill-eval-stack",
      "has_part",
      "osmani-routing-ranker",
      "description",
      [
        "r30"
      ],
      {
        "method": "Stem and alias terms, double-weight names, cosine rank against all skill descriptions."
      }
    ],
    [
      "osmani-skill-eval-stack",
      "has_part",
      "osmani-behavioral-eval",
      "description",
      [
        "r31"
      ],
      {
        "basis": "Full JSON trace in disposable repo with skills and fixtures. Opt-in rather than CI."
      }
    ],
    [
      "osmani-td-description-routing-study",
      "evaluates",
      "osmani-skill-anatomy-contract",
      "observation",
      [
        "r32",
        "r39",
        "s08",
        "s10"
      ],
      {
        "condition": "Host point releases and phrase wording changed actual activation; offline proxy and live behavior have distinct evidence."
      }
    ],
    [
      "osmani-plugin-live-eval",
      "applies",
      "two-arm-skill-evaluation",
      "description",
      [
        "r33"
      ],
      {
        "scope": "Whole plugin enabled versus absent on live Claude Code, with delta in judged answer properties."
      }
    ],
    [
      "osmani-constraint-driven-development",
      "produces",
      "osmani-constraints-artifact",
      "description",
      [
        "r34",
        "s06"
      ],
      {
        "method": "Four questions with defaults. A floor applies in all projects and commands suit the environment."
      }
    ],
    [
      "osmani-constraint-driven-development",
      "uses",
      "osmani-constraint-check-classes",
      "description",
      [
        "r35",
        "s06",
        "s09"
      ],
      {
        "criterion": "At least one External check; Project checks have human-owned linter configuration; Suite can be circular."
      }
    ],
    [
      "osmani-constraint-fail-floor",
      "enforces",
      "osmani-constraints-artifact",
      "description",
      [
        "r35"
      ],
      {
        "checks": "Tracked and untracked changes, weakened assertions, suppressed tools, stubs and threshold direction."
      }
    ],
    [
      "osmani-quality-gate",
      "enforces",
      "agent-quality-gate",
      "description",
      [
        "r35"
      ],
      {
        "mechanism": "Reject incomplete scanner output before using a successful status or severity count."
      }
    ],
    [
      "osmani-review-personas",
      "contains",
      "osmani-code-reviewer",
      "definition",
      [
        "r14"
      ]
    ],
    [
      "osmani-review-personas",
      "contains",
      "osmani-security-auditor",
      "definition",
      [
        "r14"
      ]
    ],
    [
      "osmani-review-personas",
      "contains",
      "osmani-test-engineer",
      "definition",
      [
        "r14"
      ]
    ],
    [
      "osmani-review-personas",
      "contains",
      "osmani-web-performance-auditor",
      "definition",
      [
        "r14"
      ]
    ],
    [
      "osmani-review-personas",
      "contains",
      "osmani-accessibility-auditor",
      "definition",
      [
        "r14"
      ]
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-interview-me",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "define"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-idea-refine",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "define"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-spec-driven-development",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "define"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-constraint-driven-development",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "define"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-planning-and-task-breakdown",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "plan"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-incremental-implementation",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "build"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-test-driven-development",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "build"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-context-engineering",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "build"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-source-driven-development",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "build"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-doubt-driven-development",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "build"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-frontend-ui-engineering",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "build"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-api-and-interface-design",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "build"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-browser-testing-with-devtools",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "verify"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-debugging-and-error-recovery",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "verify"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-code-review-and-quality",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "review"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-code-simplification",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "review"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-security-and-hardening",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "review"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-performance-optimization",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "review"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-accessibility-engineering",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "review"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-git-workflow-and-versioning",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "ship"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-ci-cd-and-automation",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "ship"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-deprecation-and-migration",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "ship"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-documentation-and-adrs",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "ship"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-observability-and-instrumentation",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "ship"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "contains",
      "osmani-shipping-and-launch",
      "definition",
      [
        "r09",
        "r10"
      ],
      {
        "phase": "ship"
      }
    ],
    [
      "osmani-test-driven-development",
      "implements",
      "test-driven-development",
      "description",
      [
        "r11"
      ],
      {
        "requirements": "Discover the project's real test command. Use RED, GREEN, refactor, and a test resource budget."
      }
    ],
    [
      "osmani-ship-orchestration",
      "has_step",
      "osmani-ship-classify",
      "description",
      [
        "r18",
        "r38"
      ]
    ],
    [
      "osmani-ship-orchestration",
      "has_step",
      "osmani-ship-fanout",
      "description",
      [
        "r18",
        "r38"
      ]
    ],
    [
      "osmani-ship-orchestration",
      "has_step",
      "osmani-ship-streamlined",
      "description",
      [
        "r18",
        "r38"
      ]
    ],
    [
      "osmani-ship-orchestration",
      "has_step",
      "osmani-ship-consolidate",
      "description",
      [
        "r18",
        "r38"
      ]
    ],
    [
      "osmani-ship-fanout",
      "precedes",
      "osmani-ship-consolidate",
      "description",
      [
        "r18",
        "r38"
      ],
      {
        "workflow": "osmani-ship-orchestration"
      }
    ],
    [
      "osmani-ship-streamlined",
      "precedes",
      "osmani-ship-consolidate",
      "description",
      [
        "r18",
        "r38"
      ],
      {
        "workflow": "osmani-ship-orchestration"
      }
    ],
    [
      "osmani-ship-classify",
      "branches_to",
      "osmani-ship-fanout",
      "description",
      [
        "r18",
        "r38"
      ],
      {
        "workflow": "osmani-ship-orchestration",
        "condition": "At least one streamlined condition fails, so fan out review."
      }
    ],
    [
      "osmani-ship-classify",
      "branches_to",
      "osmani-ship-streamlined",
      "description",
      [
        "r18",
        "r38"
      ],
      {
        "workflow": "osmani-ship-orchestration",
        "condition": "At most two files and under 50 diff lines, with no auth, payments, data-access or config changes."
      }
    ],
    [
      "osmani-simplify-ignore-workflow",
      "has_step",
      "osmani-simplify-lock-filter",
      "description",
      [
        "r21",
        "r22",
        "r23",
        "r24"
      ]
    ],
    [
      "osmani-simplify-ignore-workflow",
      "has_step",
      "osmani-simplify-recover-blocks",
      "description",
      [
        "r21",
        "r22",
        "r23",
        "r24"
      ]
    ],
    [
      "osmani-simplify-ignore-workflow",
      "has_step",
      "osmani-simplify-stop-reconcile",
      "description",
      [
        "r21",
        "r22",
        "r23",
        "r24"
      ]
    ],
    [
      "osmani-simplify-lock-filter",
      "precedes",
      "osmani-simplify-recover-blocks",
      "description",
      [
        "r22",
        "r23"
      ],
      {
        "workflow": "osmani-simplify-ignore-workflow"
      }
    ],
    [
      "osmani-simplify-lock-filter",
      "precedes",
      "osmani-simplify-stop-reconcile",
      "description",
      [
        "r22",
        "r24"
      ],
      {
        "workflow": "osmani-simplify-ignore-workflow"
      }
    ],
    [
      "osmani-simplify-recover-blocks",
      "repeats",
      "osmani-simplify-lock-filter",
      "description",
      [
        "r22",
        "r23"
      ],
      {
        "workflow": "osmani-simplify-ignore-workflow",
        "condition": "A subsequent relevant read requires the protected regions to be hidden again."
      }
    ],
    [
      "osmani-agent-skills-snapshot",
      "has_value",
      {
        "value": 280,
        "unit": "files",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "metric": "repository snapshot inventory"
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "has_value",
      {
        "value": 26,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r09",
        "r36"
      ],
      {
        "metric": "catalog including meta-skill",
        "scope": "2026-11-28 vault snapshot. October video reports a differently scoped count."
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "has_value",
      {
        "value": 25,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r09",
        "r36"
      ],
      {
        "metric": "lifecycle workflows",
        "scope": "2026-11-28 vault snapshot. October video reports a differently scoped count."
      }
    ],
    [
      "osmani-lifecycle-catalog",
      "has_value",
      {
        "value": 6,
        "unit": "phases",
        "datatype": "integer"
      },
      "reported",
      [
        "r09",
        "r36"
      ],
      {
        "metric": "lifecycle coverage",
        "scope": "2026-11-28 vault snapshot. October video reports a differently scoped count."
      }
    ],
    [
      "osmani-routing-ranker",
      "has_value",
      {
        "value": 95,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r30"
      ],
      {
        "metric": "minimum rank-one rate",
        "scope": "Offline lexical routing proxy gate."
      }
    ],
    [
      "osmani-routing-ranker",
      "has_value",
      {
        "value": 50,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r30"
      ],
      {
        "metric": "description collision warning threshold",
        "scope": "Offline lexical routing proxy gate."
      }
    ],
    [
      "osmani-routing-ranker",
      "has_value",
      {
        "value": 75,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r30"
      ],
      {
        "metric": "description collision failure threshold",
        "scope": "Offline lexical routing proxy gate."
      }
    ],
    [
      "osmani-td-description-routing-study",
      "has_value",
      {
        "value": 0,
        "unit": "fires",
        "datatype": "integer"
      },
      "reported",
      [
        "r32"
      ],
      {
        "metric": "earlier wording matches",
        "attempts": 6
      }
    ],
    [
      "osmani-td-description-routing-study",
      "has_value",
      {
        "value": 6,
        "unit": "fires",
        "datatype": "integer"
      },
      "reported",
      [
        "r32"
      ],
      {
        "metric": "updated wording on original host",
        "attempts": 6
      }
    ],
    [
      "osmani-td-description-routing-study",
      "has_value",
      {
        "value": 1,
        "unit": "fires",
        "datatype": "integer"
      },
      "reported",
      [
        "r32"
      ],
      {
        "metric": "same wording on CLI 2.1.312",
        "attempts": 12
      }
    ],
    [
      "osmani-simplify-lock-filter",
      "has_value",
      {
        "value": 60,
        "unit": "seconds",
        "datatype": "integer"
      },
      "reported",
      [
        "r22"
      ],
      {
        "metric": "stale-lock reclamation threshold"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and repository-relative citation convention."
    ],
    "r03": [
      "metadata",
      "Vault classification and repository-relative citation convention."
    ],
    "s11": [
      "navigation",
      "Related topic links."
    ],
    "s12": [
      "navigation",
      "Related topic links."
    ],
    "s13": [
      "navigation",
      "Related topic links."
    ]
  },
  "raw_sha256": "fa991c2ab89db096a6697b12f14c1ae570940ff3557070b3ca74a1f2a5229938",
  "summary_sha256": "669b099f7c67675a30dc826c3b59608f70baf84fdae369c040e4f53ddaa19428"
}
-->
