---
type: kg-source
kg_id: pocock-skills-repository-architecture
document_key: "github.com/mattpocock/skills"
raw_sha256: cfb652a845f53e9354a653fa044a518d108b8c5223bbb828e3eba1a2228c3d2c
summary_sha256: 8a4e44b4105a3ae5e865c6448569195a320b05d8518b990345cac298bfd62c88
source_kind: analysis
tags: ["kg/source", "source/analysis", "topic/agent-skills", "topic/software-design", "topic/orchestration"]
source_url: "https://github.com/mattpocock/skills"
published: null
---
# Skills for Real Engineers: A Bottom-Up Analysis

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Raw note]] · [[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Structured note]]

[Published source](https://github.com/mattpocock/skills)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock|Matt Pocock]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] · reported · [[#Evidence r02|r02]] ^a-72b752ff8b29
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-skills-132-snapshot|Matt Pocock skills 1.3.2 snapshot]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] · observation · version = 1.3.2 · sampling = Agent metadata sidecars sampled; skill and prose references read in full. · [[#Evidence r02|r02]] [[#Evidence s01|s01]] [[#Evidence s10|s10]] ^a-965d855c4594
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skills-format|Open Agent Skills format]] · description · [[#Evidence r04|r04]] ^a-2f092a5b746d
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codex-sidecar-contract|Pocock Codex invocation sidecar contract]] · description · scope = User-only invocation flag matches Codex sidecar. Review checks semantic alignment. · [[#Evidence r05|r05]] ^a-5bf5a292a85a
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-frontmatter-check|Pocock frontmatter check]] · description · scope = CI tests YAML and required keys only. Bucket, docs and invocation semantics rely on review. · [[#Evidence r06|r06]] ^a-b115d968802b
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-lifecycle-buckets|Pocock skill lifecycle buckets]] · description · shipped = ['engineering', 'productivity'] · excluded = ['misc', 'in-progress', 'deprecated'] · [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence s06|s06]] ^a-6c3b9097a2d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-plugin-allowlist|Pocock skill release allowlist]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-lifecycle-buckets|Pocock skill lifecycle buckets]] · description · history = Explicit listed paths avoided including staged skills or duplicate copies. Codex later added array support. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-c187a30edb6c
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling|Pocock grilling]] · description · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r19|r19]] [[#Evidence r50|r50]] [[#Evidence r55|r55]] [[#Evidence s02|s02]] [[#Evidence s03|s03]] ^a-4591fc2ba65e
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] · description · [[#Evidence r10|r10]] [[#Evidence r12|r12]] [[#Evidence r55|r55]] ^a-3f3cac1c7d80
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grill-me-skill|Pocock grill-me skill]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling|Pocock grilling]] · description · [[#Evidence r11|r11]] [[#Evidence r52|r52]] ^a-a4b42809adff
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling|Pocock grilling]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · description · [[#Evidence r11|r11]] ^a-5e6d319f9f6c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-sharp-decision-tree|Pocock design decision dependency tree]] · description · [[#Evidence r11|r11]] ^a-b0aa77676029
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] **selects** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-decision-frontier|Pocock decision frontier]] · description · [[#Evidence r11|r11]] ^a-eb21bb648c83
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-find|Look up discoverable facts]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/explorer-subagent|Explorer subagent]] · description · scope = Use a fresh context to look up facts the user need not supply. · [[#Evidence r11|r11]] ^a-453aaf9af711
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-record|Resolve decisions and advance the frontier]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · description · [[#Evidence r11|r11]] ^a-e44cba797b2b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-context-pointer|Pocock context pointer]] · definition · examples = Skill description or reference line in CLAUDE.md. · [[#Evidence r13|r13]] ^a-4a0439639a08
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · definition · tradeoff = Model-discoverable metadata costs active context but reduces human effort. · [[#Evidence r14|r14]] ^a-bb48af368ab9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-human-discovery-cost|Human skill discovery cost]] · definition · [[#Evidence r14|r14]] ^a-cd416b10bdfa
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-information-hierarchy|Pocock skill information hierarchy]] · description · [[#Evidence r15|r15]] [[#Evidence r50|r50]] ^a-4e8f59d5b0e4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-information-hierarchy|Pocock skill information hierarchy]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · description · [[#Evidence r15|r15]] ^a-49d59b40b38c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-leading-word|Pocock leading word]] · description · examples = ['tracer bullet', 'frontier', 'fog of war'] · guidance = Pair prohibition with explicit desired action. · [[#Evidence r16|r16]] ^a-e76c05dc970f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-instruction-noop|Model-relative instruction no-op]] · description · test = Compare target model behavior with default. Reinforce a weak label where needed. · [[#Evidence r17|r17]] ^a-873d0fa88d46
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-retro|Review the working environment]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-writing-for-agents|Pocock writing-for-agents]] · description · rationale = Retro uses the vocabulary in all reviews, even if no edits are proposed. · [[#Evidence r18|r18]] ^a-748c027b65a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grill-with-docs|Pocock grill-with-docs]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling|Pocock grilling]] · description · [[#Evidence r20|r20]] [[#Evidence s03|s03]] ^a-2b8aa0d5da62
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grill-with-docs|Pocock grill-with-docs]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-domain-modeling|Pocock domain-modeling]] · description · [[#Evidence r20|r20]] ^a-b46fe7de1260
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-domain-modeling|Pocock domain-modeling]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-domain-glossary|Pocock domain glossary]] · description · [[#Evidence r20|r20]] ^a-99c22d7ec173
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-domain-modeling|Pocock domain-modeling]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-adr-worthiness|Pocock ADR selection rule]] · description · [[#Evidence r20|r20]] ^a-cc7ecf74f3e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-improve-architecture-skill|Pocock improve-codebase-architecture skill]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-adr-worthiness|Pocock ADR selection rule]] · description · [[#Evidence r20|r20]] ^a-977ac4a76d16
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codebase-design|Pocock codebase-design]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/deep-software-module|Deep software module]] · description · vocabulary = ['module', 'interface', 'depth', 'seam', 'adapter', 'leverage', 'locality'] · [[#Evidence r21|r21]] ^a-1194af11c3ff
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codebase-design|Pocock codebase-design]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-depth-as-leverage|Pocock depth-as-leverage measure]] · description · reason = Line-count ratio can reward implementation padding. · [[#Evidence r21|r21]] ^a-29172d90be54
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codebase-design|Pocock codebase-design]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-seam-legitimacy|Pocock seam legitimacy rule]] · description · dependency types = ['in-process', 'local substitute', 'remote owned adapter', 'true external mock'] · [[#Evidence r21|r21]] ^a-ead4adfc6ba3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-codebase-design|Pocock codebase-design]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-design-it-twice|Pocock Design It Twice]] · description · parallelism = Three or more fresh-context proposals use distinct criteria for interface, flexibility and common case. · [[#Evidence r21|r21]] ^a-f3a7e6586b8d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-teaching-skill|Pocock teach]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-learning-storage-strength|Learning storage strength]] · description · separate artifacts = ['mission', 'glossary', 'learning records', 'HTML lessons'] · contrast = Current fluency can conceal weak retention. · [[#Evidence r22|r22]] ^a-9b10a065cf75
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-to-questionnaire|Pocock to-questionnaire]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · description · scope = Adapt interview pattern toward recipient knowledge and evidence needed. Source describes behavioral reuse, without enumerating actual calls in the wrapper. · [[#Evidence r23|r23]] [[#Evidence r52|r52]] ^a-1b70bfa3993d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ask-matt-router|Pocock ask-matt]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · description · constraint = Recommends routing, checks actual skill instructions, and does not invoke directly. · [[#Evidence r24|r24]] [[#Evidence r25|r25]] [[#Evidence s04|s04]] [[#Evidence s07|s07]] ^a-1b2681608440
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · description · onramp = External issue triage or a hard bug whose postmortem feeds retro. · [[#Evidence r25|r25]] ^a-25070bcb9ade
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-grill|Align on domain and design]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grill-with-docs|Pocock grill-with-docs]] · description · [[#Evidence r25|r25]] ^a-4d304e196825
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-spec|Write spec and blocked ticket graph]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-issue-dependency-graph|Pocock vertical-slice dependency graph]] · description · output = Behavioral spec and blocked vertical slices. · [[#Evidence r25|r25]] ^a-f6d8804ee60a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-implement|Implement accepted tickets or spec graph]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/test-driven-development|Test-driven development]] · description · parallelism = Spec graph can run independent workers on one integration branch. · [[#Evidence r25|r25]] ^a-37f700ecba01
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-review|Review standards and spec axes independently]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · independence = Standards and specification findings remain separate. · [[#Evidence r25|r25]] ^a-497281c63fc7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-pr|Prepare PR evidence]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-review-evidence|Factory review evidence]] · description · [[#Evidence r25|r25]] ^a-2644c24f62f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ask-matt-router|Pocock ask-matt]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-boundary-context-tree|Pocock phase-context decision tree]] · description · ordered options = ['Continue', 'clear', 'handoff', 'subagent', 'compact'] · principle = Preserve full session context where needed; other paths use lossy but smaller handoffs. · [[#Evidence r26|r26]] [[#Evidence s04|s04]] ^a-bcbf0b589323
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-template|Pocock wizard template]] · description · [[#Evidence r27|r27]] [[#Evidence r55|r55]] ^a-00579a2c3a29
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-template|Pocock wizard template]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-safety-contract|Pocock generated wizard safety contract]] · description · behavior = Secret input remains hidden, repeated values upsert preserving existing permissions, unavailable external integration yields a manual fallback, and only current stage is visible. · [[#Evidence r28|r28]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] [[#Evidence r31|r31]] [[#Evidence r32|r32]] [[#Evidence s08|s08]] ^a-1fc79c407de2
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-template|Pocock wizard template]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-static-trace|Pocock wizard static trace]] · description · scope = Match all expected destinations and CI variable names. Interactive flow is assessed statically rather than executing human-dependent steps. · [[#Evidence r33|r33]] ^a-3a2c40369d75
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wizard-template|Pocock wizard template]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/idempotent-state-operation|Idempotent state operation]] · description · [[#Evidence r29|r29]] ^a-efa11e3af75c
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder|Pocock Wayfinder]] · description · [[#Evidence r34|r34]] [[#Evidence r55|r55]] [[#Evidence s05|s05]] ^a-61f3dcfc675e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder|Pocock Wayfinder]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · description · [[#Evidence r34|r34]] [[#Evidence r41|r41]] ^a-f4e35c87ecb7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-tracker-adapters|Wayfinder tracker adapters]] · description · [[#Evidence r35|r35]] [[#Evidence s10|s10]] ^a-793ac3ed2345
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-map|Wayfinder map issue]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-ticket|Wayfinder decision ticket]] · definition · constraint = Map links decisions; ticket is their authoritative location. · [[#Evidence r36|r36]] [[#Evidence s05|s05]] ^a-238f7059917f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-ticket|Wayfinder decision ticket]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-decision-frontier|Pocock decision frontier]] · definition · modes = {'Research': 'AFK', 'Prototype': 'HITL', 'Grilling': 'HITL', 'Task': 'HITL or AFK'} · [[#Evidence r37|r37]] [[#Evidence r38|r38]] ^a-c455db20b52d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-fog|Wayfinder fog of war]] · description · criterion = Open issue when the question can be phrased sharply even if blocked. · [[#Evidence r39|r39]] ^a-4e2777684368
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-out-of-scope|Wayfinder excluded work]] · description · scope = Explicit exclusion is closed and does not resume in the same map. · [[#Evidence r40|r40]] ^a-182707111ae6
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-claim|Claim one eligible frontier ticket]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-decision-frontier|Pocock decision frontier]] · description · claim = Assign once before work and choose only unclaimed, unblocked, open tickets. · [[#Evidence r38|r38]] ^a-ead7b47adcf5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-collapse|Collapse linked decisions into spec handoff]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-specification-handoff|Wayfinder specification handoff]] · description · routing = Hand off to to-spec; do not execute raw decision tickets as delivery work. · [[#Evidence r41|r41]] [[#Evidence s09|s09]] ^a-add208b55a7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] · description · [[#Evidence r42|r42]] [[#Evidence r43|r43]] [[#Evidence r49|r49]] [[#Evidence r55|r55]] [[#Evidence s06|s06]] ^a-4a6f2318e6fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ai-provenance-label|Pocock AI triage provenance label]] · description · [[#Evidence r44|r44]] [[#Evidence r49|r49]] ^a-650626a3cdb7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · description · scope = Verify reporter steps or actual PR checks before labeling. · [[#Evidence r45|r45]] ^a-07060444a408
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-rejection-memory|Pocock concept-level rejection memory]] · description · grain = One concept per file with dated references; closing as already implemented does not register as rejection. · [[#Evidence r46|r46]] ^a-6d8e90a0d984
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-scope|Pocock SCOPE.md eligibility bar]] · description · [[#Evidence r47|r47]] [[#Evidence r49|r49]] ^a-a4a454479c01
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-governance-triage|Pocock repository triage]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ready-agent-brief|Pocock durable AGENT-BRIEF.md]] · description · [[#Evidence r48|r48]] [[#Evidence r49|r49]] [[#Evidence s09|s09]] ^a-1157fcdca430
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-field-failure-history|Pocock field-failure decision history]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · description · source = Changelog fixes cited to issues. Documentation common questions use existing evidence. · [[#Evidence r51|r51]] [[#Evidence s08|s08]] ^a-0d048b5c40e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-compose-before-new-skill|Pocock composition-before-new-skill rule]] · description · [[#Evidence r52|r52]] [[#Evidence s09|s09]] ^a-07f541923693
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-portable-tool-naming|Pocock portable naming and runtime behavior]] · description · examples = Name the Skill tool, specify fresh context on hosts that otherwise inherit it, and resolve conflicting names in host namespaces. · [[#Evidence r53|r53]] ^a-4e59c94d30c9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] · description · [[#Evidence r11|r11]] ^a-b138c181b431
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-find|Look up discoverable facts]] · description · [[#Evidence r11|r11]] ^a-f876c7d4ab7c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-ask|Ask numbered decision round]] · description · [[#Evidence r11|r11]] ^a-77f8535968bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-record|Resolve decisions and advance the frontier]] · description · [[#Evidence r11|r11]] ^a-59f85a82293f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-find|Look up discoverable facts]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · [[#Evidence r11|r11]] ^a-ed2b928e7c29
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-find|Look up discoverable facts]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-ask|Ask numbered decision round]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · [[#Evidence r11|r11]] ^a-6f6a1022995e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-ask|Ask numbered decision round]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-record|Resolve decisions and advance the frontier]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · [[#Evidence r11|r11]] ^a-1f93e1e05a3a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-record|Resolve decisions and advance the frontier]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-pick|Identify ready decision questions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock recommendation-first interview]] · condition = Further open decisions become eligible. · [[#Evidence r11|r11]] ^a-b7554e180d2b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-grill|Align on domain and design]] · description · [[#Evidence r25|r25]] ^a-263b8052ce43
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-prototype|Prototype uncertain design and hand off]] · description · [[#Evidence r25|r25]] ^a-ce8f87407a68
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-spec|Write spec and blocked ticket graph]] · description · [[#Evidence r25|r25]] ^a-eab3c470d1bf
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-implement|Implement accepted tickets or spec graph]] · description · [[#Evidence r25|r25]] ^a-a8d1702bf109
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-review|Review standards and spec axes independently]] · description · [[#Evidence r25|r25]] ^a-23a41970edce
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-pr|Prepare PR evidence]] · description · [[#Evidence r25|r25]] ^a-0fea6d94c961
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-retro|Review the working environment]] · description · [[#Evidence r25|r25]] ^a-42ee23119bd0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-prototype|Prototype uncertain design and hand off]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-spec|Write spec and blocked ticket graph]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[#Evidence r25|r25]] ^a-b2f7fdeeb544
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-spec|Write spec and blocked ticket graph]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-implement|Implement accepted tickets or spec graph]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[#Evidence r25|r25]] ^a-db77f1e086f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-implement|Implement accepted tickets or spec graph]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-review|Review standards and spec axes independently]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[#Evidence r25|r25]] ^a-6f3554878439
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-review|Review standards and spec axes independently]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-pr|Prepare PR evidence]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[#Evidence r25|r25]] ^a-7f627b793df3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-pr|Prepare PR evidence]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-retro|Review the working environment]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · [[#Evidence r25|r25]] ^a-3c9ae6c61b27
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-grill|Align on domain and design]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-prototype|Prototype uncertain design and hand off]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · condition = Run a prototype if design remains uncertain. · [[#Evidence r25|r25]] ^a-a5cea3206948
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-grill|Align on domain and design]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-chain-spec|Write spec and blocked ticket graph]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-main-build-chain|Pocock skills build chain]] · condition = Design is clear enough for specification. · [[#Evidence r25|r25]] ^a-11e031aa2aa8
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] · description · [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] ^a-b1a6d278af72
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-claim|Claim one eligible frontier ticket]] · description · [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] ^a-35ace52c1cb4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] · description · [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] ^a-fd41306c6714
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-collapse|Collapse linked decisions into spec handoff]] · description · [[#Evidence r37|r37]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] [[#Evidence r40|r40]] [[#Evidence r41|r41]] ^a-3785510f6587
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-claim|Claim one eligible frontier ticket]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · [[#Evidence r37|r37]] [[#Evidence r38|r38]] ^a-bd830e3122c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-claim|Claim one eligible frontier ticket]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = An open, unblocked, unclaimed ticket is available. · [[#Evidence r38|r38]] ^a-6c59cbbdab83
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-collapse|Collapse linked decisions into spec handoff]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = Linked decisions settle the map and the work can move into specification. · [[#Evidence r41|r41]] ^a-efbb6a4783c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-resolve|Resolve ticket in required mode]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-classify|Classify known decisions and unknowns]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-planning|Pocock Wayfinder planning workflow]] · condition = More work remains. Resolve one ticket this session except for research. · [[#Evidence r39|r39]] [[#Evidence r41|r41]] ^a-59686505c99d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-skills-132-snapshot|Matt Pocock skills 1.3.2 snapshot]] **has value** 190 files · reported · metric = repository file inventory · [[#Evidence r02|r02]] ^a-96649aa61e0a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-plugin-allowlist|Pocock skill release allowlist]] **has value** 27 skills · reported · metric = promoted catalog size · [[#Evidence r52|r52]] ^a-0bf9753028aa
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-plugin-allowlist|Pocock skill release allowlist]] **has value** 2 buckets · reported · metric = number of promoted groups · [[#Evidence r52|r52]] ^a-979c360412f0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-ticket|Wayfinder decision ticket]] **has value** 100000 tokens · reported · metric = typical one-session sizing budget · scope = Sizing heuristic in the studied Wayfinder design. · [[#Evidence r37|r37]] ^a-03286c08d64d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-wayfinder-specification-handoff|Wayfinder specification handoff]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/product-requirements-document|Product requirements document]] · description · [[#Evidence r41|r41]] ^a-4c1eec533130

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category and repository link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-72b752ff8b29|a-72b752ff8b29]] [[#^a-965d855c4594|a-965d855c4594]] [[#^a-96649aa61e0a|a-96649aa61e0a]]
- r03 · Raw 7–7 · How to read this note · navigation · Reading order, related source editions and topic location.
- r04 · Raw 13–13 · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · [[#Evidence r04|evidence]] for [[#^a-2f092a5b746d|a-2f092a5b746d]]
- r05 · Raw 15–15 · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · [[#Evidence r05|evidence]] for [[#^a-5bf5a292a85a|a-5bf5a292a85a]]
- r06 · Raw 16–16 · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · [[#Evidence r06|evidence]] for [[#^a-b115d968802b|a-b115d968802b]]
- r07 · Raw 17–17 · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · [[#Evidence r07|evidence]] for [[#^a-6c3b9097a2d3|a-6c3b9097a2d3]] [[#^a-c187a30edb6c|a-c187a30edb6c]]
- r08 · Raw 18–18 · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · [[#Evidence r08|evidence]] for [[#^a-c187a30edb6c|a-c187a30edb6c]]
- r09 · Raw 20–20 · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · [[#Evidence r09|evidence]] for [[#^a-6c3b9097a2d3|a-6c3b9097a2d3]]
- r10 · Raw 26–26 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r10|evidence]] for [[#^a-4591fc2ba65e|a-4591fc2ba65e]] [[#^a-3f3cac1c7d80|a-3f3cac1c7d80]]
- r11 · Raw 28–28 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r11|evidence]] for [[#^a-4591fc2ba65e|a-4591fc2ba65e]] [[#^a-a4b42809adff|a-a4b42809adff]] [[#^a-5e6d319f9f6c|a-5e6d319f9f6c]] [[#^a-b0aa77676029|a-b0aa77676029]] [[#^a-eb21bb648c83|a-eb21bb648c83]] [[#^a-453aaf9af711|a-453aaf9af711]] [[#^a-e44cba797b2b|a-e44cba797b2b]] [[#^a-b138c181b431|a-b138c181b431]] [[#^a-f876c7d4ab7c|a-f876c7d4ab7c]] [[#^a-77f8535968bc|a-77f8535968bc]] [[#^a-59f85a82293f|a-59f85a82293f]] [[#^a-ed2b928e7c29|a-ed2b928e7c29]] [[#^a-6f6a1022995e|a-6f6a1022995e]] [[#^a-1f93e1e05a3a|a-1f93e1e05a3a]] [[#^a-b7554e180d2b|a-b7554e180d2b]]
- r12 · Raw 30–30 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r12|evidence]] for [[#^a-3f3cac1c7d80|a-3f3cac1c7d80]]
- r13 · Raw 32–32 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r13|evidence]] for [[#^a-4a0439639a08|a-4a0439639a08]]
- r14 · Raw 33–33 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r14|evidence]] for [[#^a-bb48af368ab9|a-bb48af368ab9]] [[#^a-cd416b10bdfa|a-cd416b10bdfa]]
- r15 · Raw 34–34 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r15|evidence]] for [[#^a-4e8f59d5b0e4|a-4e8f59d5b0e4]] [[#^a-49d59b40b38c|a-49d59b40b38c]]
- r16 · Raw 35–35 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r16|evidence]] for [[#^a-e76c05dc970f|a-e76c05dc970f]]
- r17 · Raw 36–36 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r17|evidence]] for [[#^a-873d0fa88d46|a-873d0fa88d46]]
- r18 · Raw 38–38 · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · [[#Evidence r18|evidence]] for [[#^a-748c027b65a7|a-748c027b65a7]]
- r19 · Raw 44–44 · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · [[#Evidence r19|evidence]] for [[#^a-4591fc2ba65e|a-4591fc2ba65e]]
- r20 · Raw 46–46 · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · [[#Evidence r20|evidence]] for [[#^a-2b8aa0d5da62|a-2b8aa0d5da62]] [[#^a-b46fe7de1260|a-b46fe7de1260]] [[#^a-99c22d7ec173|a-99c22d7ec173]] [[#^a-cc7ecf74f3e8|a-cc7ecf74f3e8]] [[#^a-977ac4a76d16|a-977ac4a76d16]]
- r21 · Raw 47–47 · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · [[#Evidence r21|evidence]] for [[#^a-1194af11c3ff|a-1194af11c3ff]] [[#^a-29172d90be54|a-29172d90be54]] [[#^a-ead4adfc6ba3|a-ead4adfc6ba3]] [[#^a-f3a7e6586b8d|a-f3a7e6586b8d]]
- r22 · Raw 48–48 · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · [[#Evidence r22|evidence]] for [[#^a-9b10a065cf75|a-9b10a065cf75]]
- r23 · Raw 49–49 · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · [[#Evidence r23|evidence]] for [[#^a-1b70bfa3993d|a-1b70bfa3993d]]
- r24 · Raw 55–55 · Layer 3: The Orchestration Layer — `ask-matt`'s Flow Map and the Build Chain It Routes · [[#Evidence r24|evidence]] for [[#^a-1b2681608440|a-1b2681608440]]
- r25 · Raw 57–57 · Layer 3: The Orchestration Layer — `ask-matt`'s Flow Map and the Build Chain It Routes · [[#Evidence r25|evidence]] for [[#^a-1b2681608440|a-1b2681608440]] [[#^a-25070bcb9ade|a-25070bcb9ade]] [[#^a-4d304e196825|a-4d304e196825]] [[#^a-f6d8804ee60a|a-f6d8804ee60a]] [[#^a-37f700ecba01|a-37f700ecba01]] [[#^a-497281c63fc7|a-497281c63fc7]] [[#^a-2644c24f62f3|a-2644c24f62f3]] [[#^a-263b8052ce43|a-263b8052ce43]] [[#^a-ce8f87407a68|a-ce8f87407a68]] [[#^a-eab3c470d1bf|a-eab3c470d1bf]] [[#^a-a8d1702bf109|a-a8d1702bf109]] [[#^a-23a41970edce|a-23a41970edce]] [[#^a-0fea6d94c961|a-0fea6d94c961]] [[#^a-42ee23119bd0|a-42ee23119bd0]] [[#^a-b2f7fdeeb544|a-b2f7fdeeb544]] [[#^a-db77f1e086f7|a-db77f1e086f7]] [[#^a-6f3554878439|a-6f3554878439]] [[#^a-7f627b793df3|a-7f627b793df3]] [[#^a-3c9ae6c61b27|a-3c9ae6c61b27]] [[#^a-a5cea3206948|a-a5cea3206948]] [[#^a-11e031aa2aa8|a-11e031aa2aa8]]
- r26 · Raw 59–59 · Layer 3: The Orchestration Layer — `ask-matt`'s Flow Map and the Build Chain It Routes · [[#Evidence r26|evidence]] for [[#^a-bcbf0b589323|a-bcbf0b589323]]
- r27 · Raw 65–65 · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · [[#Evidence r27|evidence]] for [[#^a-00579a2c3a29|a-00579a2c3a29]]
- r28 · Raw 67–67 · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · [[#Evidence r28|evidence]] for [[#^a-1fc79c407de2|a-1fc79c407de2]]
- r29 · Raw 69–69 · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · [[#Evidence r29|evidence]] for [[#^a-1fc79c407de2|a-1fc79c407de2]] [[#^a-efa11e3af75c|a-efa11e3af75c]]
- r30 · Raw 70–70 · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · [[#Evidence r30|evidence]] for [[#^a-1fc79c407de2|a-1fc79c407de2]]
- r31 · Raw 71–71 · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · [[#Evidence r31|evidence]] for [[#^a-1fc79c407de2|a-1fc79c407de2]]
- r32 · Raw 72–72 · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · [[#Evidence r32|evidence]] for [[#^a-1fc79c407de2|a-1fc79c407de2]]
- r33 · Raw 74–74 · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · [[#Evidence r33|evidence]] for [[#^a-3a2c40369d75|a-3a2c40369d75]]
- r34 · Raw 80–80 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r34|evidence]] for [[#^a-61f3dcfc675e|a-61f3dcfc675e]] [[#^a-f4e35c87ecb7|a-f4e35c87ecb7]]
- r35 · Raw 82–82 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r35|evidence]] for [[#^a-793ac3ed2345|a-793ac3ed2345]]
- r36 · Raw 84–84 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r36|evidence]] for [[#^a-238f7059917f|a-238f7059917f]]
- r37 · Raw 85–85 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r37|evidence]] for [[#^a-c455db20b52d|a-c455db20b52d]] [[#^a-b1a6d278af72|a-b1a6d278af72]] [[#^a-35ace52c1cb4|a-35ace52c1cb4]] [[#^a-fd41306c6714|a-fd41306c6714]] [[#^a-3785510f6587|a-3785510f6587]] [[#^a-bd830e3122c6|a-bd830e3122c6]] [[#^a-03286c08d64d|a-03286c08d64d]]
- r38 · Raw 86–86 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r38|evidence]] for [[#^a-c455db20b52d|a-c455db20b52d]] [[#^a-ead7b47adcf5|a-ead7b47adcf5]] [[#^a-b1a6d278af72|a-b1a6d278af72]] [[#^a-35ace52c1cb4|a-35ace52c1cb4]] [[#^a-fd41306c6714|a-fd41306c6714]] [[#^a-3785510f6587|a-3785510f6587]] [[#^a-bd830e3122c6|a-bd830e3122c6]] [[#^a-6c59cbbdab83|a-6c59cbbdab83]]
- r39 · Raw 87–87 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r39|evidence]] for [[#^a-4e2777684368|a-4e2777684368]] [[#^a-b1a6d278af72|a-b1a6d278af72]] [[#^a-35ace52c1cb4|a-35ace52c1cb4]] [[#^a-fd41306c6714|a-fd41306c6714]] [[#^a-3785510f6587|a-3785510f6587]] [[#^a-59686505c99d|a-59686505c99d]]
- r40 · Raw 88–88 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r40|evidence]] for [[#^a-182707111ae6|a-182707111ae6]] [[#^a-b1a6d278af72|a-b1a6d278af72]] [[#^a-35ace52c1cb4|a-35ace52c1cb4]] [[#^a-fd41306c6714|a-fd41306c6714]] [[#^a-3785510f6587|a-3785510f6587]]
- r41 · Raw 90–90 · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · [[#Evidence r41|evidence]] for [[#^a-f4e35c87ecb7|a-f4e35c87ecb7]] [[#^a-add208b55a7b|a-add208b55a7b]] [[#^a-b1a6d278af72|a-b1a6d278af72]] [[#^a-35ace52c1cb4|a-35ace52c1cb4]] [[#^a-fd41306c6714|a-fd41306c6714]] [[#^a-3785510f6587|a-3785510f6587]] [[#^a-efbb6a4783c4|a-efbb6a4783c4]] [[#^a-59686505c99d|a-59686505c99d]] [[#^a-4c1eec533130|a-4c1eec533130]]
- r42 · Raw 96–96 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r42|evidence]] for [[#^a-4a6f2318e6fd|a-4a6f2318e6fd]]
- r43 · Raw 98–98 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r43|evidence]] for [[#^a-4a6f2318e6fd|a-4a6f2318e6fd]]
- r44 · Raw 100–100 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r44|evidence]] for [[#^a-650626a3cdb7|a-650626a3cdb7]]
- r45 · Raw 101–101 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r45|evidence]] for [[#^a-07060444a408|a-07060444a408]]
- r46 · Raw 102–102 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r46|evidence]] for [[#^a-6d8e90a0d984|a-6d8e90a0d984]]
- r47 · Raw 103–103 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r47|evidence]] for [[#^a-a4a454479c01|a-a4a454479c01]]
- r48 · Raw 104–104 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r48|evidence]] for [[#^a-1157fcdca430|a-1157fcdca430]]
- r49 · Raw 106–106 · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · [[#Evidence r49|evidence]] for [[#^a-4a6f2318e6fd|a-4a6f2318e6fd]] [[#^a-650626a3cdb7|a-650626a3cdb7]] [[#^a-a4a454479c01|a-a4a454479c01]] [[#^a-1157fcdca430|a-1157fcdca430]]
- r50 · Raw 112–112 · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · [[#Evidence r50|evidence]] for [[#^a-4591fc2ba65e|a-4591fc2ba65e]] [[#^a-4e8f59d5b0e4|a-4e8f59d5b0e4]]
- r51 · Raw 113–113 · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · [[#Evidence r51|evidence]] for [[#^a-0d048b5c40e8|a-0d048b5c40e8]]
- r52 · Raw 114–114 · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · [[#Evidence r52|evidence]] for [[#^a-a4b42809adff|a-a4b42809adff]] [[#^a-1b70bfa3993d|a-1b70bfa3993d]] [[#^a-07f541923693|a-07f541923693]] [[#^a-0bf9753028aa|a-0bf9753028aa]] [[#^a-979c360412f0|a-979c360412f0]]
- r53 · Raw 115–115 · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · [[#Evidence r53|evidence]] for [[#^a-4e59c94d30c9|a-4e59c94d30c9]]
- r54 · Raw 117–117 · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · metadata · Vault category and repository link.
- r55 · Raw 119–119 · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · [[#Evidence r55|evidence]] for [[#^a-4591fc2ba65e|a-4591fc2ba65e]] [[#^a-3f3cac1c7d80|a-3f3cac1c7d80]] [[#^a-00579a2c3a29|a-00579a2c3a29]] [[#^a-61f3dcfc675e|a-61f3dcfc675e]] [[#^a-4a6f2318e6fd|a-4a6f2318e6fd]]
- s01 · Structured 16–16 · Overview · [[#Evidence s01|evidence]] for [[#^a-965d855c4594|a-965d855c4594]]
- s02 · Structured 20–20 · Central claim · [[#Evidence s02|evidence]] for [[#^a-4591fc2ba65e|a-4591fc2ba65e]]
- s03 · Structured 24–24 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-4591fc2ba65e|a-4591fc2ba65e]] [[#^a-2b8aa0d5da62|a-2b8aa0d5da62]]
- s04 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-1b2681608440|a-1b2681608440]] [[#^a-bcbf0b589323|a-bcbf0b589323]]
- s05 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-61f3dcfc675e|a-61f3dcfc675e]] [[#^a-238f7059917f|a-238f7059917f]]
- s06 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-6c3b9097a2d3|a-6c3b9097a2d3]] [[#^a-4a6f2318e6fd|a-4a6f2318e6fd]]
- s07 · Structured 31–31 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-1b2681608440|a-1b2681608440]]
- s08 · Structured 32–32 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-1fc79c407de2|a-1fc79c407de2]] [[#^a-0d048b5c40e8|a-0d048b5c40e8]]
- s09 · Structured 36–36 · Practical implications · [[#Evidence s09|evidence]] for [[#^a-add208b55a7b|a-add208b55a7b]] [[#^a-1157fcdca430|a-1157fcdca430]] [[#^a-07f541923693|a-07f541923693]]
- s10 · Structured 40–40 · Limitations and open questions · [[#Evidence s10|evidence]] for [[#^a-965d855c4594|a-965d855c4594]] [[#^a-793ac3ed2345|a-793ac3ed2345]]
- s11 · Structured 44–44 · Knowledge graph · navigation · Reading order, related source editions and topic location.
- s12 · Structured 45–45 · Knowledge graph · navigation · Reading order, related source editions and topic location.
- s13 · Structured 46–46 · Knowledge graph · navigation · Reading order, related source editions and topic location.

### Evidence r02

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Opening · lines 3–3

> Here is a ground-up architecture analysis of **mattpocock/skills** (`https://github.com/mattpocock/skills`), Matt Pocock's agent-skill pack for Claude Code, Codex, Copilot, Gemini CLI and any Agent-Skills-compatible harness. Unlike the rest of this repository's notes, this is not a summary of a talk or article but a direct reading of the source: every `SKILL.md` and its supporting reference files across all five lifecycle buckets (`engineering/`, `productivity/`, `misc/`, `in-progress/`, `deprecated/`), the repo's meta-governance layer (`SCOPE.md`, `.out-of-scope/`, `.agents/adr/`), its docs-generation convention (`docs/engineering/`, `docs/productivity/`), its plugin-packaging machinery (`.claude-plugin/`, `scripts/*.mjs`), and its changelog/changeset history as evidence of how the design actually evolved under real usage (190 files total, MIT-licensed, version 1.3.2 at the time of reading). Near-duplicate `agents/openai.yaml` sidecar files (one per skill, ~40 of them, each a thin 2-4 line Codex-UI shim) were sampled rather than read exhaustively once their format was established; every `SKILL.md` and every prose reference file was read in full. Citations below are repo-relative file paths.

### Evidence r04

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · lines 13–13

> A skill here is the same shape as in any Agent-Skills-compatible repo: a directory under `skills/<bucket>/<name>/` with a `SKILL.md` (YAML frontmatter + Markdown body), optional reference files the body links to, and optional scripts. Two conventions make this repo's physical layer stricter than the bare format requires.

### Evidence r05

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · lines 15–15

> - **Every skill carries a second, parallel frontmatter file: `agents/openai.yaml`.** This is Codex-specific UI metadata (`interface.display_name`, `interface.short_description`, and for user-invoked skills, `policy.allow_implicit_invocation: false`) that must be kept in sync with the `SKILL.md`'s own `disable-model-invocation` flag (`.agents/invocation.md`: "Keep the two in sync: a skill is user-invoked in both harnesses or neither"). This is the repo's answer to multi-harness portability at the frontmatter level — not a translation doc read on demand (as Pstack's `docs/harness/claude-code.md` is), but a file that must physically exist and agree, checked nowhere automatically; it is a convention enforced by review discipline, not tooling.

### Evidence r06

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · lines 16–16

> - **`scripts/check-frontmatter.mjs` is the one piece of enforced structure.** It walks every `SKILL.md`, parses the frontmatter block with the same YAML parser the `skills` installer uses, and fails the build if `name`/`description` are missing or the YAML doesn't parse "strict" — explicitly so a skill that would silently be skipped on install fails in CI first (`scripts/check-frontmatter.mjs:1-2`). This is the repo's only automated check; everything else (bucket membership, docs-page existence, invocation-flag agreement) is enforced by `CLAUDE.md`'s prose rules and the maintainer's own review, not code.

### Evidence r07

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · lines 17–17

> - **Five lifecycle buckets replace Pstack's flat skill directory.** `engineering/` and `productivity/` are *promoted* (shipped in the plugin, get a docs page, are indexed in the top-level README); `misc/` is frozen and unmaintained; `in-progress/` is public beta, explicitly excluded from the plugin; `deprecated/` is retired skills, currently empty by policy ("a retired skill is deleted, and the changeset that removes it names whatever replaced it" — `skills/deprecated/README.md`). `CLAUDE.md` states the invariant directly: "Every skill in `engineering/` or `productivity/` ... must have a reference in the top-level `README.md` and an entry in `.claude-plugin/plugin.json`'s `skills` array ... Skills in `misc/`, `in-progress/`, and `deprecated/` must not appear in either." Pstack has no equivalent staging concept — every skill there ships; here, shipping is a promotion a skill has to earn.

### Evidence r08

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · lines 18–18

> - **`.claude-plugin/plugin.json`'s `skills` array is an explicit allowlist of paths, not a directory scan**, specifically because Codex's plugin manifest can only take one path string and would otherwise either ship the non-promoted buckets wholesale or require symlinks Codex strips on install (`.agents/adr/0002-ship-as-a-claude-code-plugin.md`). The ADR records two rejected escape hatches (pointing at `./skills/` wholesale; committing duplicate flat copies) before settling on "ship Claude Code now, defer Codex" — and a later dated update in the same file shows Codex's own constraint changing underneath the decision (`main` later accepted a `skills` string array) without the repo ever having to revisit the choice, because the explicit-array approach already worked for both.

### Evidence r09

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format · lines 20–20

> The seed every higher layer builds on: this repo treats "is this skill allowed to exist in the shipped set" as a first-class, auditable question — a concern Pstack's single-tier skill library never has to answer.

### Evidence r10

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 26–26

> Where Pstack has 24 named `principle-*` skills as its atomic layer, this repo's bottom is narrower and denser: one behavioral primitive, and one long reference document that is the theory *behind* every other skill in the repo, including itself.

### Evidence r11

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 28–28

> **The behavioral primitive is `grilling`** (`skills/productivity/grilling/SKILL.md`), 26 lines, model-invoked. It defines a **design tree** (every decision branches into the decisions hanging off it), worked in **rounds** against the **frontier** (every decision whose prerequisites are already settled — "the questions you can ask *now* without guessing at answers you haven't heard yet"). Each round is numbered, carries the model's own recommended answer so "yes" accepts it (a specific, changelog-documented fix — `CHANGELOG.md` 1.3.2: "so agreeing never means answering 'no'", issue #706), and facts the agent could look up itself are explicitly never the user's job to supply ("dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself"). Nine user-invoked skills are one-line wrappers that call this single primitive: `grill-me` is literally `Call the Skill tool with "grilling"` and nothing else (`skills/productivity/grill-me/SKILL.md:7`). This is the repo's DRY mechanism, and it is sharper than Pstack's "principle skills referenced by name": here the *entire behavior* of several user-facing commands is this one file, invoked, not merely a cited rule.

### Evidence r12

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 30–30

> **The theory document is `writing-for-agents`** (`skills/productivity/writing-for-agents/SKILL.md` + `SKILL-MECHANICS.md`), and it is the single densest file in the repository. It defines, with working vocabulary used nowhere else in this analysis but load-bearing everywhere in the repo's own design:

### Evidence r13

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 32–32

> - **Context pointer**: a reference held in context that names out-of-context material and encodes the condition for reaching it — a skill's `description` field is one; a line in `CLAUDE.md` naming a doc is the same object.

### Evidence r14

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 33–33

> - **Two loads**: **context load** (the cost of always-loaded material, paid every turn whether or not it fires) versus **cognitive load** (the cost on the human of remembering which documents exist and when to reach for each) — the user-invoked/model-invoked split in `.agents/invocation.md` is this trade-off made concrete: a user-invoked skill pays zero context load and all cognitive load; a model-invoked one inverts the trade.

### Evidence r15

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 34–34

> - **The information hierarchy**: in-file step → in-file reference → disclosed reference, with **progressive disclosure** as the move down the ladder and **co-location** as its within-file companion.

### Evidence r16

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 35–35

> - **Leading words**: a compact, pretrained concept (*tracer bullet*, *fog of war*, *frontier*) repeated as a token rather than restated as a sentence, which "anchors a whole region of behaviour in the fewest tokens, by recruiting priors the model already holds" — and the explicit warning that **negation** ("don't do X") drags the forbidden behavior into context and makes it more available, not less, so every hard guardrail should be paired with its positive restatement.

### Evidence r17

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 36–36

> - **No-ops**: an instruction the model already obeys by default, detected by a model-relative test (does it change behavior versus the default?) rather than a reader-relative one, with the fix for a no-op leading word being a *stronger* word, not deletion of the technique.

### Evidence r18

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents · lines 38–38

> This single document is then used, not just stated: `retro` calls it on every run specifically to judge steering files against its own definitions (and a prior issue asking to defer that load until the skill *writes* something was explicitly rejected — `.out-of-scope/lazy-load-writing-for-agents.md` — because a retro that only reads still needs the yardstick). The repo's entire vocabulary of "model-invoked vs. user-invoked," "router skill," "disclosed reference" is this one file's terms used consistently everywhere else, the same way Pstack's `codebase-design`-equivalent terms (module, seam, adapter) recur everywhere once named. The difference in kind: Pstack's atomic layer is 24 *behavioral rules*; this repo's is one *interview engine* plus one *theory of how to write every other file in the repo*, including the files that constitute the interview engine itself.

### Evidence r19

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · lines 44–44

> Above the primitive sit skills that either add state to `grilling` or define a second, independent vocabulary layer other skills consume.

### Evidence r20

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · lines 46–46

> - **`grill-with-docs`** is a two-line skill: `Call the Skill tool twice, for "grilling" and "domain-modeling"` (`skills/engineering/grill-with-docs/SKILL.md:7`). `domain-modeling` (`skills/engineering/domain-modeling/SKILL.md`) is the *active* discipline of challenging fuzzy terms against `GLOSSARY.md`, stress-testing domain relationships with scenarios, and writing ADRs — explicitly distinguished from merely *reading* the glossary ("a one-line habit any skill can do"). The ADR-worthiness test it defines (hard to reverse, surprising without context, the result of a real trade-off — all three required) is reused verbatim by `improve-codebase-architecture` when deciding whether a rejected deepening candidate earns a permanent record.

### Evidence r21

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · lines 47–47

> - **`codebase-design`** (`skills/engineering/codebase-design/SKILL.md` + `DEEPENING.md` + `DESIGN-IT-TWICE.md`) is a second, independent glossary — **module, interface, depth, seam, adapter, leverage, locality** — explicitly rejecting Ousterhout's own "depth as a ratio of implementation-lines to interface-lines" metric in favor of "depth-as-leverage," because a ratio metric "rewards padding the implementation." `DEEPENING.md` classifies a dependency by four categories (in-process, local-substitutable, remote-but-owned via ports & adapters, true-external via mock) to decide how a deepened module should be tested across its seam, and states the discipline's load-bearing rule twice over: "one adapter means a hypothetical seam, two adapters means a real one." `DESIGN-IT-TWICE.md` operationalizes Ousterhout's "Design It Twice" as a literal parallel-subagent pattern: 3+ fresh-context agents, each given a *different* design constraint (minimize interface, maximize flexibility, optimize the common case), producing genuinely different artifacts to compare rather than one agent asked to "consider alternatives."

### Evidence r22

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · lines 48–48

> - **`teach`** is the one skill in this layer with no connection to `grilling` at all — a fully separate stateful system (`MISSION.md`, `GLOSSARY.md`, `learning-records/`, `lessons/*.html`) built around the pedagogy distinction between **fluency strength** (in-the-moment retrieval) and **storage strength** (long-term retention), explicitly warning that fluency "can give the user an illusory sense of mastery" while only storage strength is the real goal — a domain-modeling vocabulary borrowed from spaced-repetition research and applied to an agent's own teaching loop, parallel in shape to (but independent of) the `GLOSSARY.md`/ADR convention used everywhere else in the repo.

### Evidence r23

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary · lines 49–49

> - **`to-questionnaire`** inverts `grilling`'s direction: instead of interviewing the user about a subject, it interviews the user about **the send** — who the questionnaire is for, what they need back — and aims the generated questions at the gap between what the recipient knows and what the user needs. It is explicitly the mirror image of `grill-me`, built from the same interview instinct pointed outward instead of inward.

### Evidence r24

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 3: The Orchestration Layer — `ask-matt`'s Flow Map and the Build Chain It Routes · lines 55–55

> `ask-matt` (`skills/engineering/ask-matt/SKILL.md` + `PHASE-BOUNDARIES.md`) is this repo's `poteto-mode` equivalent, but it is explicitly **not** an executor — it is a pure router that never invokes anything itself, stating up front: "Before stating what a skill does or recommending a step be skipped, read that skill's `SKILL.md`: the summaries here are for orientation only." It defines one **main flow** (idea → ship), two **on-ramps** that merge onto it, several **standalone** skills off the flow entirely, and a **phase boundary** decision tree that is itself a second, self-contained reference.

### Evidence r25

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 3: The Orchestration Layer — `ask-matt`'s Flow Map and the Build Chain It Routes · lines 57–57

> The main flow: `grill-with-docs` (sharpen the idea, stateful) → optional prototype detour bridged by `handoff` → branch on multi-session scope → `to-spec`/`to-tickets` (spec and tracer-bullet tickets with explicit **blocking edges**) → `implement` per ticket *or* `implement-spec` for the whole task graph in parallel subagents on one integration branch → `tdd` driving every red-green cycle → `code-review` (two parallel sub-agents, Standards and Spec axes, deliberately never merged into one ranked list so one axis can't mask the other) → `pr` (shapes the body) → `retro` (closes the loop by proposing environment changes, not code changes). Two on-ramps feed this chain from outside: `triage` for issues "you didn't create," and `diagnosing-bugs` for hard bugs, which hands its own post-mortem to `retro` rather than directly to `improve-codebase-architecture` (a routing mistake the changelog records being fixed in 1.3.1 after a user, `@Ygilany`, reported the stale hand-off).

### Evidence r26

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 3: The Orchestration Layer — `ask-matt`'s Flow Map and the Build Chain It Routes · lines 59–59

> **`PHASE-BOUNDARIES.md` formalizes something Pstack never names explicitly**: the five-option decision (Continue / `/clear` / `/handoff` / subagent / `/compact`) at the boundary between chunks of work inside a session, worked as an ordered tree where "the first yes wins," with `/compact` deliberately placed at the *bottom* of the tree ("the default, not the first reach") because every option above it is cheaper or more precise, and the whole tree is justified by one abstraction — a **primary source** (the session as it happened, full information, little room to move) degrading into a **secondary source** (a summary, lossy, but roomier) at every option except Continue. This is meta-engineering of the agent's own context economy, documented as carefully as any feature skill.

### Evidence r27

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · lines 65–65

> `skills/engineering/wizard/template.sh` is this repo's clearest instance of "the skill writes the artifact, and the artifact enforces its own discipline" — the same move Pstack's `watch-pr` CLI makes, at much smaller scale. The `wizard` skill's job is to scope a human-only procedure (provisioning infrastructure, copying API keys) and generate a bash script from a fixed, never-hand-edited library (everything above a literal `STAGES` marker in the file) plus an author-written stage sequence below it.

### Evidence r28

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · lines 67–67

> The library encodes several non-obvious safety properties directly in its helper functions, not in prose the author has to remember to apply:

### Evidence r29

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · lines 69–69

> - `write_env` is idempotent (upserts a key rather than appending duplicates), creates the file at mode `0600`, and writes through an existing symlink while preserving its mode — three separate bugs the changelog shows were reported and fixed one at a time across versions (`CHANGELOG.md` 1.3.2, issue #811: "writes through a symlinked `.env` and keeps an existing file's mode").

### Evidence r30

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · lines 70–70

> - `ask_secret` hides input and, on re-run, offers the existing value as a default without ever displaying it — a UX detail (Enter-keeps-current) whose *decoding* of a double-quoted `.env` value was itself a separately reported and fixed bug (issue #1220), visible proof the template is maintained against real failures, not written once and left alone.

### Evidence r31

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · lines 71–71

> - `set_secret`/`set_var` fail soft: if `gh` is missing or unauthenticated, they record the gap in a `SKIPPED` array and print a one-line manual fallback, rather than aborting the whole wizard over one unreachable integration.

### Evidence r32

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · lines 72–72

> - Every `stage` call clears the screen first, specifically so "only the current step is visible" and nothing the human needs scrolls away — a deliberate constraint on how much the generated script is allowed to show at once, independent of what any individual wizard author writes.

### Evidence r33

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates · lines 74–74

> The `wizard` skill's own completion criterion is adversarial toward its own output: step 4 requires the author to "trace it statically... every value from step 1 is captured and lands where step 1 said, and every `set_secret` name exactly matches a `secrets.*` reference in CI" — and explicitly forbids running the generated script end-to-end, since it blocks on human input by design. The skill that writes automation is barred from testing that automation by running it.

### Evidence r34

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 80–80

> If Pstack's deepest subsystem is a compiler, this repo's is a **state machine for planning**, and it is the single most structurally dense skill in the pack (`skills/engineering/wayfinder/SKILL.md`, 129 lines, denser per-line than anything else read). `wayfinder` exists for the one case every other skill here explicitly refuses to handle: an effort "too big for one session," where "the way from here to the destination isn't visible yet."

### Evidence r35

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 82–82

> Its vocabulary, worked out precisely enough to be mechanically implementable against three different issue-tracker backends (GitHub native blocking, GitLab, local Markdown — each given its own tracker-specific "Wayfinding operations" section in `setup-matt-pocock-skills`'s seed templates):

### Evidence r36

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 84–84

> - **The map** is a single issue (`wayfinder:map` label) whose body is deliberately an **index, not a store**: "a decision lives in exactly one place, its ticket... the map never restates it, only gists it and links." This is the same no-duplication discipline `writing-for-agents` names generally, applied to a tracker's own data model.

### Evidence r37

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 85–85

> - **Tickets** are child issues, each sized to one 100K-token session, each carrying exactly one `wayfinder:<type>` label — never a triage label, because "they are decisions, not implementation work." Four types, split along a second axis the skill names explicitly: **HITL** (human in the loop, resolved only through a live exchange — "a grilling agent that answers its own questions has broken this") versus **AFK** (agent alone). Research is AFK; Prototype and Grilling are HITL; Task can be either, and is the one type that *does* rather than decides.

### Evidence r38

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 86–86

> - **The frontier** is the open, unblocked, unclaimed children — the same frontier concept `grilling` defines for decision trees, reused here for a tracker's dependency graph, and a session **claims** a ticket by assigning it to itself *before any work*, so the assignment itself is the concurrency primitive across sessions working the same map in parallel.

### Evidence r39

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 87–87

> - **Fog of war** is the deliberately incomplete remainder: "don't chart what you can't yet see." The test for whether something is a ticket or still fog is sharpness, not actionability — "**Ticket when** the question is already sharp, even if it's blocked... **Not yet specified when** you can't yet phrase it that sharply" — and fog only ever graduates toward the destination, never backward.

### Evidence r40

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 88–88

> - **Out of scope** is a third bucket, distinct from both: work ruled beyond the destination gets closed with one line and never re-enters the fog, because "out-of-scope work never graduates... and then as a fresh effort, not a resumption."

### Evidence r41

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work · lines 90–90

> The invocation protocol enforces its own patience: "never resolve more than one ticket per session, with the exception of research tickets," and when the map finally clears, it explicitly refuses to hand straight to `implement` — "it hands off, it doesn't build: merge onto the main flow at `to-spec`... Looping the map straight into `implement` skips that collapse and throws the linked detail away." A planning system this carefully specified, cross-referenced against three tracker backends in the companion setup skill, with its own vocabulary that nothing else in the repo reuses wholesale (only `frontier` crosses over from `grilling`), is the clearest single piece of evidence that this repo treats "planning at a scale no single context window can hold" as its hardest design problem — harder, by the density of the prose alone, than any feature-building skill in the main chain.

### Evidence r42

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 96–96

> Where Pstack's Layer 6 is `benny`, a Slack automation applied to a production support channel, this repo's unattended-automation analog is turned on itself: the `triage` skill, run against this repo's own live GitHub issues and PRs, posting AI-authored comments to a public audience with no human review in the loop for each individual comment.

### Evidence r43

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 98–98

> The safety engineering here is institutional rather than cryptographic, but just as deliberate:

### Evidence r44

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 100–100

> - **A mandatory disclaimer on every post**: "Every comment or issue posted to the issue tracker during triage **must** start with this disclaimer: `> *This was generated by AI during triage.*`" (`skills/engineering/triage/SKILL.md`) — provenance stated up front rather than left for a reader to infer, the same instinct as Pstack's evidence-over-self-report principle, applied to public-facing output instead of internal verification.

### Evidence r45

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 101–101

> - **A verification step before any grilling or labeling**: for a bug, reproduce it from the reporter's own steps; for a PR, check out the diff and run the actual tests or commands it claims pass — "report what happened: confirmed (with code path), failed, or insufficient detail." The skill refuses to triage on the reporter's or contributor's word alone.

### Evidence r46

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 102–102

> - **A durable, structured rejection memory** (`.out-of-scope/`, `OUT-OF-SCOPE.md`): one file per *concept*, not per issue, written "in a relaxed, readable style, more like a short design document than a database entry," explicitly distinguishing rejection (a feature the maintainer doesn't want — written here) from closure-as-already-implemented (a feature that already exists — pointed to in a comment, never recorded here, because "recording it would poison the dedup checks with false rejections"). Nine of these files already exist for the pack's own meta-decisions — frozen `misc/` skills, no new skills accepted even with a ready branch, no hard limit on grilling questions, no verify mode for setup, no guards against subagent recursion — each closing with a dated `## Prior requests` list of the actual issue numbers that asked and were told no, which is both institutional memory and a literal audit trail of the maintainer's own design taste holding firm under repeated pressure.

### Evidence r47

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 103–103

> - **`SCOPE.md`'s two-part bar**, checked before anything else: an idea must describe an *observed failure* ("a hypothetical improvement ... does not clear this part") **and** fit the philosophy (not already rejected in `.out-of-scope/`, not a config option, not a harness-specific branch). Both parts have to clear; size is explicitly irrelevant ("a one-word fix and a rewrite face the same bar").

### Evidence r48

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 104–104

> - **AGENT-BRIEF.md's durability-over-precision discipline**: a brief posted when an issue moves to `ready-for-agent` must describe interfaces and behavioral contracts, never file paths or line numbers, because the issue "may sit in `ready-for-agent` for days or weeks" while the codebase changes underneath it — the brief has to survive refactors it can't see coming, the same way `to-spec`'s and `to-tickets`' templates independently ban file paths and line numbers for the same stated reason ("they go stale").

### Evidence r49

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/` · lines 106–106

> The whole chain — verify, check `.out-of-scope/`, disclaim provenance, write a durable brief that assumes the codebase will have moved by the time anyone reads it — is this repo's version of fail-closed, evidence-based automation applied to the one surface where a mistake is maximally visible: a public open-source repo's own issue tracker.

### Evidence r50

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · lines 112–112

> 1. **The repo is a working demonstration of its own `writing-for-agents` theory, not a theory kept separate from the skills it governs.** Every structural choice documented in Layers 0-6 — bucket staging as context-load triage, `grilling`'s frontier as a literal implementation of the information hierarchy, `wayfinder`'s "ticket vs. fog" test as a sharpness-not-actionability distinction, the leading-word discipline visible in every skill's chosen vocabulary (seam, frontier, tracer bullet, fog of war, blast radius) — is an instance of a rule `writing-for-agents` states once, abstractly, for any document an agent consumes. Pstack's principles are a style guide layered on top of code that happens to follow it; here the theory document and the skills that follow it are drawn from the same well, and the theory is explicit about being that well.

### Evidence r51

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · lines 113–113

> 2. **The CHANGELOG and `.changeset/` history are themselves primary architectural evidence, not just release notes.** Nearly every fix recorded there traces back to a specific, numbered GitHub issue from a real user hitting a real failure mode (`wizard`'s `.env`-symlink bug, `to-tickets`' sub-issue wiring, `ask-matt`'s stale routing advice) — this repo's design has visibly been shaped by adversarial field use at a scale Pstack's note has no equivalent record of, because the docs pages' own "Common questions" sections are explicitly required to be sourced from "the wiki," "this repo's issues," and "`CHANGELOG.md`," never invented ("the count stays honest to the evidence... an invented question teaches the reader nothing" — `.agents/writing-docs.md`).

### Evidence r52

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · lines 114–114

> 3. **"No new skills" is this repo's version of Pstack's "no planning skill" stance: a philosophy enforced structurally, not aspirationally.** `.out-of-scope/new-skills.md` states the rule that governs the whole pack's size: "if you can compose the behaviour from existing skills, it doesn't get a new skill." This is why `grill-me`, `grill-with-docs`, and `to-questionnaire` are all thin wrappers over `grilling` rather than three independent interview implementations, and why a repo with 190 files only ships 27 promoted skills from two buckets — composition over proliferation is a closed door (nine rejected proposals cited by number, including one that arrived with a ready branch), not a preference stated once and left unenforced.

### Evidence r53

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · lines 115–115

> 4. **Harness portability here is a naming discipline, not a translation document.** Pstack solves multi-harness support with a dense lookup table (`docs/harness/claude-code.md`) translating one harness's primitives into another's. This repo solves the same problem one level earlier, by never writing a harness-specific instruction in the first place: skills name the Skill tool rather than a `/slash`-style mention ("Naming the tool is what gets it fired... spelling that out gets a higher hit rate"), fresh-context-window instructions are stated explicitly because "some harnesses (Codex, for one) fork the parent conversation by default" (a fix the changelog shows landing across eight skills in a single PR, #1341, once the gap was spotted), and skill names are never renamed to dodge a harness's own built-in command of the same name — `.out-of-scope/harness-name-collisions.md` puts the burden of resolving a name clash on the harness's own namespacing, not on this repo chasing a moving target across five different products.

### Evidence r55

[[AI Engineer - Raw/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't · lines 119–119

> This note directly covers a ground-up architecture reading of Matt Pocock's skill pack: the `grilling` interview primitive and the `writing-for-agents` meta-theory that both defines and is demonstrated by every other skill in the repo, the domain-modeling and deep-module vocabulary layers, the `ask-matt` router and the main build chain it maps, the self-enforcing `wizard` template, the `wayfinder` fog-of-war planning state machine, and the `triage`/`SCOPE.md`/`.out-of-scope/` governance layer the pack applies to its own public issue tracker — plus the cross-cutting evidence, drawn from the repo's own changelog, that this design has been shaped by real field failures rather than written once and left untested.

### Evidence s01

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Overview · lines 16–16

> A source-level reading of Matt Pocock’s skill pack. Its core is a small set of composable skills that make decisions explicit and carry those decisions through specs, tickets, tests, and handoffs.

### Evidence s02

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Central claim · lines 20–20

> The reusable unit is often an unresolved decision. The pack makes decisions easier to discuss, store, and hand off before more execution is delegated.

### Evidence s03

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Key concepts and mechanisms · lines 24–24

> - `grilling` works through the dependencies between open questions. `grill-with-docs` combines that investigation with shared vocabulary and durable design decisions.

### Evidence s04

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Key concepts and mechanisms · lines 25–25

> - `ask-matt` maps workflow steps without executing them. Its phase-boundary guide helps choose whether to continue, clear context, hand off, delegate, or compact.

### Evidence s05

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Key concepts and mechanisms · lines 26–26

> - `wayfinder` indexes sharp decisions as linked tracker tickets. Explicit dependencies identify the next open decisions, claims support coordination across sessions, and less-defined questions stay out of the ticket queue.

### Evidence s06

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Key concepts and mechanisms · lines 27–27

> - Release allowlists and staged skill promotion control what ships. The project’s triage rules and scope records apply the same decision discipline to changes to the pack itself.

### Evidence s07

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Evidence and examples · lines 31–31

> - The source traces the build chain from shared understanding through tracer-bullet tickets, implementation, tests, and review.

### Evidence s08

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Evidence and examples · lines 32–32

> - The generated wizard templates encode safety behavior in reusable helpers. The changelog shows how specific failures led to changes in those helpers and in the pack’s routing and issue-tracking guidance.

### Evidence s09

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Practical implications · lines 36–36

> Record decisions and behavioral contracts in durable artifacts that fresh sessions can use. Add a skill when its behavior cannot already be composed from existing skills.

### Evidence s10

[[AI Engineer - Structured/Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills|Source note]] · Limitations and open questions · lines 40–40

> This is an architecture snapshot. Its workflow presumes that people and agents can use shared documents or a tracker as the project’s source of decisions.

<!-- kg-data
{
  "id": "pocock-skills-repository-architecture",
  "raw": "Skills for Real Engineers- A Bottom-Up Analysis — Matt Pocock, mattpocock-skills.md",
  "title": "Skills for Real Engineers: A Bottom-Up Analysis",
  "source_kind": "analysis",
  "url": "https://github.com/mattpocock/skills",
  "published": null,
  "entities": {
    "pocock-skills-132-snapshot": [
      "Matt Pocock skills 1.3.2 snapshot",
      "artifact",
      "Source-level architecture study of the MIT-licensed Matt Pocock skills repository."
    ],
    "pocock-codex-sidecar-contract": [
      "Pocock Codex invocation sidecar contract",
      "rule",
      "Codex UI metadata and SKILL.md activation flags agree across hosts."
    ],
    "pocock-frontmatter-check": [
      "Pocock frontmatter check",
      "implementation",
      "CI uses installer-compatible strict YAML to require name and description."
    ],
    "pocock-lifecycle-buckets": [
      "Pocock skill lifecycle buckets",
      "rule",
      "Promote engineering and productivity skills; maintain separate frozen, beta, and retired paths."
    ],
    "pocock-plugin-allowlist": [
      "Pocock skill release allowlist",
      "artifact",
      "Explicit host plugin manifest selecting only promoted paths with synchronized documentation."
    ],
    "pocock-grilling": [
      "Pocock grilling",
      "implementation",
      "Reusable interview skill for settling design decisions in prerequisite order."
    ],
    "pocock-sharp-decision-tree": [
      "Pocock design decision dependency tree",
      "artifact",
      "Branches of decisions governed by their unsettled dependencies."
    ],
    "pocock-decision-frontier": [
      "Pocock decision frontier",
      "concept",
      "Set of currently open decisions whose prerequisites are already settled."
    ],
    "pocock-grilling-workflow": [
      "Pocock recommendation-first interview",
      "process",
      "Select ready questions, gather available facts, ask a prioritized round, and resolve prerequisites before continuing."
    ],
    "pocock-grilling-pick": [
      "Identify ready decision questions",
      "step",
      "Determine which decisions can be asked without guessing prerequisites."
    ],
    "pocock-grilling-find": [
      "Look up discoverable facts",
      "step",
      "Use a fresh-context worker to learn facts the user need not supply."
    ],
    "pocock-grilling-ask": [
      "Ask numbered decision round",
      "step",
      "Present a recommendation phrased so straightforward agreement accepts it."
    ],
    "pocock-grilling-record": [
      "Resolve decisions and advance the frontier",
      "step",
      "Record accepted answers and revisit newly unblocked decisions."
    ],
    "pocock-writing-for-agents": [
      "Pocock writing-for-agents",
      "artifact",
      "Source reference on activation, context economics, disclosure and wording for skills."
    ],
    "pocock-context-pointer": [
      "Pocock context pointer",
      "concept",
      "Compact reference in context that identifies external material and states when to read it."
    ],
    "pocock-human-discovery-cost": [
      "Human skill discovery cost",
      "concept",
      "Effort required to remember available procedures and know when to invoke them."
    ],
    "pocock-information-hierarchy": [
      "Pocock skill information hierarchy",
      "method",
      "Keep a task-visible step first, same-file references nearby, and deeper standalone material disclosed as needed."
    ],
    "pocock-leading-word": [
      "Pocock leading word",
      "method",
      "Use concise domain terms to call on pretrained context, with clear positive instructions for boundaries."
    ],
    "pocock-instruction-noop": [
      "Model-relative instruction no-op",
      "problem",
      "A sentence adds no measured behavioral effect because its target model already follows it."
    ],
    "pocock-grill-with-docs": [
      "Pocock grill-with-docs",
      "implementation",
      "Compose the shared interview primitive with active domain modeling."
    ],
    "pocock-domain-modeling": [
      "Pocock domain-modeling",
      "implementation",
      "Resolve vague language, challenge relationships in scenarios and record hard-to-reverse decisions."
    ],
    "pocock-domain-glossary": [
      "Pocock domain glossary",
      "artifact",
      "Shared meanings and relationships for the target project domain."
    ],
    "pocock-adr-worthiness": [
      "Pocock ADR selection rule",
      "rule",
      "Keep a decision record when irreversible or costly to reverse, surprising without context, and shaped by a real trade-off."
    ],
    "pocock-codebase-design": [
      "Pocock codebase-design",
      "implementation",
      "Vocabulary and procedures for module depth, seams, locality, and alternative designs."
    ],
    "pocock-depth-as-leverage": [
      "Pocock depth-as-leverage measure",
      "concept",
      "Value provided by a small interface rather than a ratio that rewards counting implementation lines."
    ],
    "pocock-seam-legitimacy": [
      "Pocock seam legitimacy rule",
      "rule",
      "Use real substitutability as a sign of a seam: one adapter is hypothetical, two are evidence."
    ],
    "pocock-design-it-twice": [
      "Pocock Design It Twice",
      "method",
      "Commission several fresh-context proposals with deliberately different design constraints."
    ],
    "pocock-teaching-skill": [
      "Pocock teach",
      "implementation",
      "Standalone pedagogy workflow persisting a mission, records and lessons."
    ],
    "pocock-learning-storage-strength": [
      "Learning storage strength",
      "concept",
      "Durable learning and long-term recall rather than current fluent retrieval."
    ],
    "pocock-to-questionnaire": [
      "Pocock to-questionnaire",
      "implementation",
      "Interview the user about an external audience and construct questions matching known and needed evidence."
    ],
    "pocock-ask-matt-router": [
      "Pocock ask-matt",
      "implementation",
      "Read-only flow router recommending an appropriate next skill without invoking execution."
    ],
    "pocock-main-build-chain": [
      "Pocock skills build chain",
      "process",
      "Resolve design, record scope and tickets, deliver bounded work, verify, and record environment lessons."
    ],
    "pocock-chain-grill": [
      "Align on domain and design",
      "step",
      "Clarify intent and vocabulary using the interview and glossary."
    ],
    "pocock-chain-prototype": [
      "Prototype uncertain design and hand off",
      "step",
      "Explore an idea through disposable behavior and hand findings back to the flow."
    ],
    "pocock-chain-spec": [
      "Write spec and blocked ticket graph",
      "step",
      "Create behavioral specifications and tracer-bullet tasks with explicit dependencies."
    ],
    "pocock-chain-implement": [
      "Implement accepted tickets or spec graph",
      "step",
      "Choose independent per-ticket implementation or execute the approved graph with parallel workers."
    ],
    "pocock-chain-review": [
      "Review standards and spec axes independently",
      "step",
      "Use separate subagents for standards and acceptance fit."
    ],
    "pocock-chain-pr": [
      "Prepare PR evidence",
      "step",
      "Summarize enough behavior context for pull request review."
    ],
    "pocock-chain-retro": [
      "Review the working environment",
      "step",
      "Propose harness or context changes after evaluating delivery."
    ],
    "pocock-boundary-context-tree": [
      "Pocock phase-context decision tree",
      "method",
      "Choose continue, clear, handoff, subagent or compact in ordered conditions at workflow boundaries."
    ],
    "pocock-wizard-template": [
      "Pocock wizard template",
      "implementation",
      "Fixed shell toolkit creates staged human-operated delivery routines."
    ],
    "pocock-wizard-safety-contract": [
      "Pocock generated wizard safety contract",
      "rule",
      "Idempotent secret storage, limited visibility, manual fallback, and verified value destinations."
    ],
    "pocock-wizard-static-trace": [
      "Pocock wizard static trace",
      "method",
      "Trace each input to its intended use and check references without executing interactive deployment end to end."
    ],
    "pocock-wayfinder": [
      "Pocock Wayfinder",
      "implementation",
      "Issue-backed planner for large uncertain efforts across multiple sessions."
    ],
    "pocock-wayfinder-planning": [
      "Pocock Wayfinder planning workflow",
      "process",
      "Index work, open well-formed decisions, let workers claim the frontier, and hand resolved constraints to specification."
    ],
    "pocock-wayfinder-map": [
      "Wayfinder map issue",
      "artifact",
      "Index linked authoritative decision tickets without copying their full contents."
    ],
    "pocock-wayfinder-ticket": [
      "Wayfinder decision ticket",
      "artifact",
      "Scoped decision or task linked to its prerequisites and labeled with one allowed type."
    ],
    "pocock-wayfinder-fog": [
      "Wayfinder fog of war",
      "state",
      "Questions whose formulation remains too uncertain to deserve a ticket."
    ],
    "pocock-wayfinder-out-of-scope": [
      "Wayfinder excluded work",
      "state",
      "Work consciously ruled outside the destination and kept outside subsequent planning rounds."
    ],
    "pocock-wayfinder-tracker-adapters": [
      "Wayfinder tracker adapters",
      "artifact",
      "GitHub blocking links, GitLab, and local Markdown operation instructions."
    ],
    "pocock-wayfinder-classify": [
      "Classify known decisions and unknowns",
      "step",
      "Open a ticket for sharp questions, leave ambiguous questions in fog, and exclude rejected work."
    ],
    "pocock-wayfinder-claim": [
      "Claim one eligible frontier ticket",
      "step",
      "Assign before work to coordinate with other sessions."
    ],
    "pocock-wayfinder-resolve": [
      "Resolve ticket in required mode",
      "step",
      "Use a human decision or agent research as the type requires, then record the conclusion."
    ],
    "pocock-wayfinder-collapse": [
      "Collapse linked decisions into spec handoff",
      "step",
      "Once the map is solved, pass the resolved material to to-spec."
    ],
    "pocock-governance-triage": [
      "Pocock repository triage",
      "process",
      "Check existence and scope of proposed work, verify submitted evidence, and leave a durable public-facing decision."
    ],
    "pocock-ai-provenance-label": [
      "Pocock AI triage provenance label",
      "rule",
      "Mark AI-generated issue or comment output explicitly."
    ],
    "pocock-governance-scope": [
      "Pocock SCOPE.md eligibility bar",
      "rule",
      "Require a witnessed failure and compatibility with repository philosophy."
    ],
    "pocock-rejection-memory": [
      "Pocock concept-level rejection memory",
      "artifact",
      "Store reason and prior requests for intentionally rejected ideas, separate from already-implemented closures."
    ],
    "pocock-ready-agent-brief": [
      "Pocock durable AGENT-BRIEF.md",
      "artifact",
      "Describe expected behavior and interfaces without relying on source locations that can become stale."
    ],
    "pocock-field-failure-history": [
      "Pocock field-failure decision history",
      "artifact",
      "Link observed issue reports to changelog fixes and documentation evidence."
    ],
    "pocock-compose-before-new-skill": [
      "Pocock composition-before-new-skill rule",
      "rule",
      "Do not add new shipped behavior when existing skills can already compose it."
    ],
    "pocock-portable-tool-naming": [
      "Pocock portable naming and runtime behavior",
      "rule",
      "Specify tool intent and fresh context consistently across hosts without renaming around host-local collisions."
    ],
    "idempotent-state-operation": [
      "Idempotent state operation",
      "method",
      "Repeated execution of a state change converges to the same intended state."
    ],
    "pocock-wayfinder-specification-handoff": [
      "Wayfinder specification handoff",
      "artifact",
      "Resolved map and linked decisions transferred to to-spec before implementation begins."
    ]
  },
  "claims": [
    [
      "matt-pocock",
      "author_of",
      "matt-pocock-skills",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "pocock-skills-132-snapshot",
      "evaluates",
      "matt-pocock-skills",
      "observation",
      [
        "r02",
        "s01",
        "s10"
      ],
      {
        "version": "1.3.2",
        "sampling": "Agent metadata sidecars sampled; skill and prose references read in full."
      }
    ],
    [
      "matt-pocock-skills",
      "applies",
      "agent-skills-format",
      "description",
      [
        "r04"
      ]
    ],
    [
      "matt-pocock-skills",
      "applies",
      "pocock-codex-sidecar-contract",
      "description",
      [
        "r05"
      ],
      {
        "scope": "User-only invocation flag matches Codex sidecar. Review checks semantic alignment."
      }
    ],
    [
      "matt-pocock-skills",
      "uses",
      "pocock-frontmatter-check",
      "description",
      [
        "r06"
      ],
      {
        "scope": "CI tests YAML and required keys only. Bucket, docs and invocation semantics rely on review."
      }
    ],
    [
      "matt-pocock-skills",
      "enforces",
      "pocock-lifecycle-buckets",
      "description",
      [
        "r07",
        "r09",
        "s06"
      ],
      {
        "shipped": [
          "engineering",
          "productivity"
        ],
        "excluded": [
          "misc",
          "in-progress",
          "deprecated"
        ]
      }
    ],
    [
      "pocock-plugin-allowlist",
      "enforces",
      "pocock-lifecycle-buckets",
      "description",
      [
        "r07",
        "r08"
      ],
      {
        "history": "Explicit listed paths avoided including staged skills or duplicate copies. Codex later added array support."
      }
    ],
    [
      "matt-pocock-skills",
      "contains",
      "pocock-grilling",
      "description",
      [
        "r10",
        "r11",
        "r19",
        "r50",
        "r55",
        "s02",
        "s03"
      ]
    ],
    [
      "matt-pocock-skills",
      "contains",
      "pocock-writing-for-agents",
      "description",
      [
        "r10",
        "r12",
        "r55"
      ]
    ],
    [
      "pocock-grill-me-skill",
      "invokes",
      "pocock-grilling",
      "description",
      [
        "r11",
        "r52"
      ]
    ],
    [
      "pocock-grilling",
      "implements",
      "pocock-grilling-workflow",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-grilling-pick",
      "consumes",
      "pocock-sharp-decision-tree",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-grilling-pick",
      "selects",
      "pocock-decision-frontier",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-grilling-find",
      "invokes",
      "explorer-subagent",
      "description",
      [
        "r11"
      ],
      {
        "scope": "Use a fresh context to look up facts the user need not supply."
      }
    ],
    [
      "pocock-grilling-record",
      "produces",
      "design-decision-context",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-writing-for-agents",
      "uses",
      "pocock-context-pointer",
      "definition",
      [
        "r13"
      ],
      {
        "examples": "Skill description or reference line in CLAUDE.md."
      }
    ],
    [
      "pocock-writing-for-agents",
      "uses",
      "agent-context-cost",
      "definition",
      [
        "r14"
      ],
      {
        "tradeoff": "Model-discoverable metadata costs active context but reduces human effort."
      }
    ],
    [
      "pocock-writing-for-agents",
      "uses",
      "pocock-human-discovery-cost",
      "definition",
      [
        "r14"
      ]
    ],
    [
      "pocock-writing-for-agents",
      "proposes",
      "pocock-information-hierarchy",
      "description",
      [
        "r15",
        "r50"
      ]
    ],
    [
      "pocock-information-hierarchy",
      "applies",
      "agent-skill-progressive-disclosure",
      "description",
      [
        "r15"
      ]
    ],
    [
      "pocock-writing-for-agents",
      "proposes",
      "pocock-leading-word",
      "description",
      [
        "r16"
      ],
      {
        "examples": [
          "tracer bullet",
          "frontier",
          "fog of war"
        ],
        "guidance": "Pair prohibition with explicit desired action."
      }
    ],
    [
      "pocock-writing-for-agents",
      "warns_about",
      "pocock-instruction-noop",
      "description",
      [
        "r17"
      ],
      {
        "test": "Compare target model behavior with default. Reinforce a weak label where needed."
      }
    ],
    [
      "pocock-chain-retro",
      "consumes",
      "pocock-writing-for-agents",
      "description",
      [
        "r18"
      ],
      {
        "rationale": "Retro uses the vocabulary in all reviews, even if no edits are proposed."
      }
    ],
    [
      "pocock-grill-with-docs",
      "invokes",
      "pocock-grilling",
      "description",
      [
        "r20",
        "s03"
      ]
    ],
    [
      "pocock-grill-with-docs",
      "invokes",
      "pocock-domain-modeling",
      "description",
      [
        "r20"
      ]
    ],
    [
      "pocock-domain-modeling",
      "uses",
      "pocock-domain-glossary",
      "description",
      [
        "r20"
      ]
    ],
    [
      "pocock-domain-modeling",
      "applies",
      "pocock-adr-worthiness",
      "description",
      [
        "r20"
      ]
    ],
    [
      "pocock-improve-architecture-skill",
      "applies",
      "pocock-adr-worthiness",
      "description",
      [
        "r20"
      ]
    ],
    [
      "pocock-codebase-design",
      "uses",
      "deep-software-module",
      "description",
      [
        "r21"
      ],
      {
        "vocabulary": [
          "module",
          "interface",
          "depth",
          "seam",
          "adapter",
          "leverage",
          "locality"
        ]
      }
    ],
    [
      "pocock-codebase-design",
      "uses",
      "pocock-depth-as-leverage",
      "description",
      [
        "r21"
      ],
      {
        "reason": "Line-count ratio can reward implementation padding."
      }
    ],
    [
      "pocock-codebase-design",
      "enforces",
      "pocock-seam-legitimacy",
      "description",
      [
        "r21"
      ],
      {
        "dependency_types": [
          "in-process",
          "local substitute",
          "remote owned adapter",
          "true external mock"
        ]
      }
    ],
    [
      "pocock-codebase-design",
      "applies",
      "pocock-design-it-twice",
      "description",
      [
        "r21"
      ],
      {
        "parallelism": "Three or more fresh-context proposals use distinct criteria for interface, flexibility and common case."
      }
    ],
    [
      "pocock-teaching-skill",
      "optimizes",
      "pocock-learning-storage-strength",
      "description",
      [
        "r22"
      ],
      {
        "separate_artifacts": [
          "mission",
          "glossary",
          "learning records",
          "HTML lessons"
        ],
        "contrast": "Current fluency can conceal weak retention."
      }
    ],
    [
      "pocock-to-questionnaire",
      "uses",
      "pocock-grilling-workflow",
      "description",
      [
        "r23",
        "r52"
      ],
      {
        "scope": "Adapt interview pattern toward recipient knowledge and evidence needed. Source describes behavioral reuse, without enumerating actual calls in the wrapper."
      }
    ],
    [
      "pocock-ask-matt-router",
      "uses",
      "pocock-main-build-chain",
      "description",
      [
        "r24",
        "r25",
        "s04",
        "s07"
      ],
      {
        "constraint": "Recommends routing, checks actual skill instructions, and does not invoke directly."
      }
    ],
    [
      "pocock-governance-triage",
      "supports",
      "pocock-main-build-chain",
      "description",
      [
        "r25"
      ],
      {
        "onramp": "External issue triage or a hard bug whose postmortem feeds retro."
      }
    ],
    [
      "pocock-chain-grill",
      "invokes",
      "pocock-grill-with-docs",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-chain-spec",
      "produces",
      "pocock-issue-dependency-graph",
      "description",
      [
        "r25"
      ],
      {
        "output": "Behavioral spec and blocked vertical slices."
      }
    ],
    [
      "pocock-chain-implement",
      "applies",
      "test-driven-development",
      "description",
      [
        "r25"
      ],
      {
        "parallelism": "Spec graph can run independent workers on one integration branch."
      }
    ],
    [
      "pocock-chain-review",
      "applies",
      "worker-verifier-separation",
      "description",
      [
        "r25"
      ],
      {
        "independence": "Standards and specification findings remain separate."
      }
    ],
    [
      "pocock-chain-pr",
      "produces",
      "factory-review-evidence",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-ask-matt-router",
      "uses",
      "pocock-boundary-context-tree",
      "description",
      [
        "r26",
        "s04"
      ],
      {
        "ordered_options": [
          "Continue",
          "clear",
          "handoff",
          "subagent",
          "compact"
        ],
        "principle": "Preserve full session context where needed; other paths use lossy but smaller handoffs."
      }
    ],
    [
      "matt-pocock-skills",
      "contains",
      "pocock-wizard-template",
      "description",
      [
        "r27",
        "r55"
      ]
    ],
    [
      "pocock-wizard-template",
      "enforces",
      "pocock-wizard-safety-contract",
      "description",
      [
        "r28",
        "r29",
        "r30",
        "r31",
        "r32",
        "s08"
      ],
      {
        "behavior": "Secret input remains hidden, repeated values upsert preserving existing permissions, unavailable external integration yields a manual fallback, and only current stage is visible."
      }
    ],
    [
      "pocock-wizard-template",
      "uses",
      "pocock-wizard-static-trace",
      "description",
      [
        "r33"
      ],
      {
        "scope": "Match all expected destinations and CI variable names. Interactive flow is assessed statically rather than executing human-dependent steps."
      }
    ],
    [
      "pocock-wizard-template",
      "applies",
      "idempotent-state-operation",
      "description",
      [
        "r29"
      ]
    ],
    [
      "matt-pocock-skills",
      "contains",
      "pocock-wayfinder",
      "description",
      [
        "r34",
        "r55",
        "s05"
      ]
    ],
    [
      "pocock-wayfinder",
      "implements",
      "pocock-wayfinder-planning",
      "description",
      [
        "r34",
        "r41"
      ]
    ],
    [
      "pocock-wayfinder-planning",
      "uses",
      "pocock-wayfinder-tracker-adapters",
      "description",
      [
        "r35",
        "s10"
      ]
    ],
    [
      "pocock-wayfinder-map",
      "uses",
      "pocock-wayfinder-ticket",
      "definition",
      [
        "r36",
        "s05"
      ],
      {
        "constraint": "Map links decisions; ticket is their authoritative location."
      }
    ],
    [
      "pocock-wayfinder-ticket",
      "uses",
      "pocock-decision-frontier",
      "definition",
      [
        "r37",
        "r38"
      ],
      {
        "modes": {
          "Research": "AFK",
          "Prototype": "HITL",
          "Grilling": "HITL",
          "Task": "HITL or AFK"
        }
      }
    ],
    [
      "pocock-wayfinder-classify",
      "produces",
      "pocock-wayfinder-fog",
      "description",
      [
        "r39"
      ],
      {
        "criterion": "Open issue when the question can be phrased sharply even if blocked."
      }
    ],
    [
      "pocock-wayfinder-classify",
      "produces",
      "pocock-wayfinder-out-of-scope",
      "description",
      [
        "r40"
      ],
      {
        "scope": "Explicit exclusion is closed and does not resume in the same map."
      }
    ],
    [
      "pocock-wayfinder-claim",
      "uses",
      "pocock-decision-frontier",
      "description",
      [
        "r38"
      ],
      {
        "claim": "Assign once before work and choose only unclaimed, unblocked, open tickets."
      }
    ],
    [
      "pocock-wayfinder-collapse",
      "produces",
      "pocock-wayfinder-specification-handoff",
      "description",
      [
        "r41",
        "s09"
      ],
      {
        "routing": "Hand off to to-spec; do not execute raw decision tickets as delivery work."
      }
    ],
    [
      "matt-pocock-skills",
      "uses",
      "pocock-governance-triage",
      "description",
      [
        "r42",
        "r43",
        "r49",
        "r55",
        "s06"
      ]
    ],
    [
      "pocock-governance-triage",
      "enforces",
      "pocock-ai-provenance-label",
      "description",
      [
        "r44",
        "r49"
      ]
    ],
    [
      "pocock-governance-triage",
      "uses",
      "agent-verification-feedback",
      "description",
      [
        "r45"
      ],
      {
        "scope": "Verify reporter steps or actual PR checks before labeling."
      }
    ],
    [
      "pocock-governance-triage",
      "uses",
      "pocock-rejection-memory",
      "description",
      [
        "r46"
      ],
      {
        "grain": "One concept per file with dated references; closing as already implemented does not register as rejection."
      }
    ],
    [
      "pocock-governance-triage",
      "enforces",
      "pocock-governance-scope",
      "description",
      [
        "r47",
        "r49"
      ]
    ],
    [
      "pocock-governance-triage",
      "produces",
      "pocock-ready-agent-brief",
      "description",
      [
        "r48",
        "r49",
        "s09"
      ]
    ],
    [
      "pocock-field-failure-history",
      "records",
      "design-decision-context",
      "description",
      [
        "r51",
        "s08"
      ],
      {
        "source": "Changelog fixes cited to issues. Documentation common questions use existing evidence."
      }
    ],
    [
      "matt-pocock-skills",
      "enforces",
      "pocock-compose-before-new-skill",
      "description",
      [
        "r52",
        "s09"
      ]
    ],
    [
      "matt-pocock-skills",
      "applies",
      "pocock-portable-tool-naming",
      "description",
      [
        "r53"
      ],
      {
        "examples": "Name the Skill tool, specify fresh context on hosts that otherwise inherit it, and resolve conflicting names in host namespaces."
      }
    ],
    [
      "pocock-grilling-workflow",
      "has_step",
      "pocock-grilling-pick",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-grilling-workflow",
      "has_step",
      "pocock-grilling-find",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-grilling-workflow",
      "has_step",
      "pocock-grilling-ask",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-grilling-workflow",
      "has_step",
      "pocock-grilling-record",
      "description",
      [
        "r11"
      ]
    ],
    [
      "pocock-grilling-pick",
      "precedes",
      "pocock-grilling-find",
      "description",
      [
        "r11"
      ],
      {
        "workflow": "pocock-grilling-workflow"
      }
    ],
    [
      "pocock-grilling-find",
      "precedes",
      "pocock-grilling-ask",
      "description",
      [
        "r11"
      ],
      {
        "workflow": "pocock-grilling-workflow"
      }
    ],
    [
      "pocock-grilling-ask",
      "precedes",
      "pocock-grilling-record",
      "description",
      [
        "r11"
      ],
      {
        "workflow": "pocock-grilling-workflow"
      }
    ],
    [
      "pocock-grilling-record",
      "repeats",
      "pocock-grilling-pick",
      "description",
      [
        "r11"
      ],
      {
        "workflow": "pocock-grilling-workflow",
        "condition": "Further open decisions become eligible."
      }
    ],
    [
      "pocock-main-build-chain",
      "has_step",
      "pocock-chain-grill",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-main-build-chain",
      "has_step",
      "pocock-chain-prototype",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-main-build-chain",
      "has_step",
      "pocock-chain-spec",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-main-build-chain",
      "has_step",
      "pocock-chain-implement",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-main-build-chain",
      "has_step",
      "pocock-chain-review",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-main-build-chain",
      "has_step",
      "pocock-chain-pr",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-main-build-chain",
      "has_step",
      "pocock-chain-retro",
      "description",
      [
        "r25"
      ]
    ],
    [
      "pocock-chain-prototype",
      "precedes",
      "pocock-chain-spec",
      "description",
      [
        "r25"
      ],
      {
        "workflow": "pocock-main-build-chain"
      }
    ],
    [
      "pocock-chain-spec",
      "precedes",
      "pocock-chain-implement",
      "description",
      [
        "r25"
      ],
      {
        "workflow": "pocock-main-build-chain"
      }
    ],
    [
      "pocock-chain-implement",
      "precedes",
      "pocock-chain-review",
      "description",
      [
        "r25"
      ],
      {
        "workflow": "pocock-main-build-chain"
      }
    ],
    [
      "pocock-chain-review",
      "precedes",
      "pocock-chain-pr",
      "description",
      [
        "r25"
      ],
      {
        "workflow": "pocock-main-build-chain"
      }
    ],
    [
      "pocock-chain-pr",
      "precedes",
      "pocock-chain-retro",
      "description",
      [
        "r25"
      ],
      {
        "workflow": "pocock-main-build-chain"
      }
    ],
    [
      "pocock-chain-grill",
      "branches_to",
      "pocock-chain-prototype",
      "description",
      [
        "r25"
      ],
      {
        "workflow": "pocock-main-build-chain",
        "condition": "Run a prototype if design remains uncertain."
      }
    ],
    [
      "pocock-chain-grill",
      "branches_to",
      "pocock-chain-spec",
      "description",
      [
        "r25"
      ],
      {
        "workflow": "pocock-main-build-chain",
        "condition": "Design is clear enough for specification."
      }
    ],
    [
      "pocock-wayfinder-planning",
      "has_step",
      "pocock-wayfinder-classify",
      "description",
      [
        "r37",
        "r38",
        "r39",
        "r40",
        "r41"
      ]
    ],
    [
      "pocock-wayfinder-planning",
      "has_step",
      "pocock-wayfinder-claim",
      "description",
      [
        "r37",
        "r38",
        "r39",
        "r40",
        "r41"
      ]
    ],
    [
      "pocock-wayfinder-planning",
      "has_step",
      "pocock-wayfinder-resolve",
      "description",
      [
        "r37",
        "r38",
        "r39",
        "r40",
        "r41"
      ]
    ],
    [
      "pocock-wayfinder-planning",
      "has_step",
      "pocock-wayfinder-collapse",
      "description",
      [
        "r37",
        "r38",
        "r39",
        "r40",
        "r41"
      ]
    ],
    [
      "pocock-wayfinder-claim",
      "precedes",
      "pocock-wayfinder-resolve",
      "description",
      [
        "r37",
        "r38"
      ],
      {
        "workflow": "pocock-wayfinder-planning"
      }
    ],
    [
      "pocock-wayfinder-classify",
      "branches_to",
      "pocock-wayfinder-claim",
      "description",
      [
        "r38"
      ],
      {
        "workflow": "pocock-wayfinder-planning",
        "condition": "An open, unblocked, unclaimed ticket is available."
      }
    ],
    [
      "pocock-wayfinder-resolve",
      "branches_to",
      "pocock-wayfinder-collapse",
      "description",
      [
        "r41"
      ],
      {
        "workflow": "pocock-wayfinder-planning",
        "condition": "Linked decisions settle the map and the work can move into specification."
      }
    ],
    [
      "pocock-wayfinder-resolve",
      "repeats",
      "pocock-wayfinder-classify",
      "description",
      [
        "r39",
        "r41"
      ],
      {
        "workflow": "pocock-wayfinder-planning",
        "condition": "More work remains. Resolve one ticket this session except for research."
      }
    ],
    [
      "pocock-skills-132-snapshot",
      "has_value",
      {
        "value": 190,
        "unit": "files",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "metric": "repository file inventory"
      }
    ],
    [
      "pocock-plugin-allowlist",
      "has_value",
      {
        "value": 27,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r52"
      ],
      {
        "metric": "promoted catalog size"
      }
    ],
    [
      "pocock-plugin-allowlist",
      "has_value",
      {
        "value": 2,
        "unit": "buckets",
        "datatype": "integer"
      },
      "reported",
      [
        "r52"
      ],
      {
        "metric": "number of promoted groups"
      }
    ],
    [
      "pocock-wayfinder-ticket",
      "has_value",
      {
        "value": 100000,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r37"
      ],
      {
        "metric": "typical one-session sizing budget",
        "scope": "Sizing heuristic in the studied Wayfinder design."
      }
    ],
    [
      "pocock-wayfinder-specification-handoff",
      "supports",
      "product-requirements-document",
      "description",
      [
        "r41"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category and repository link."
    ],
    "r54": [
      "metadata",
      "Vault category and repository link."
    ],
    "r03": [
      "navigation",
      "Reading order, related source editions and topic location."
    ],
    "s11": [
      "navigation",
      "Reading order, related source editions and topic location."
    ],
    "s12": [
      "navigation",
      "Reading order, related source editions and topic location."
    ],
    "s13": [
      "navigation",
      "Reading order, related source editions and topic location."
    ]
  },
  "raw_sha256": "cfb652a845f53e9354a653fa044a518d108b8c5223bbb828e3eba1a2228c3d2c",
  "summary_sha256": "8a4e44b4105a3ae5e865c6448569195a320b05d8518b990345cac298bfd62c88"
}
-->
