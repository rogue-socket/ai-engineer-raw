---
type: kg-source
kg_id: tan-pstack-architecture
document_key: "github.com/cursor/plugins/tree/main/pstack"
raw_sha256: 43eb4bfd546a626dc96bd22b17d1a3b0d71d528e6e80b6b4f7adfdd787e90100
summary_sha256: 5e118fdeb0150fd2463a5e32bffbcdc28bb5147375a3f6b8a74c95540d89caa0
source_kind: analysis
tags: ["kg/source", "source/analysis", "topic/agent-skills", "topic/orchestration", "topic/verification"]
source_url: "https://github.com/cursor/plugins/tree/main/pstack"
published: null
---
# Pstack Architecture: A Bottom-Up Analysis

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Raw note]] · [[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Structured note]]

[Published source](https://github.com/cursor/plugins/tree/main/pstack)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] · reported · [[#Evidence r02|r02]] ^a-a858654b56ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-01548-snapshot|Pstack 0.15.48 analysis snapshot]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] · observation · version = 0.15.48 · license = MIT · sampling = Near-duplicate TLA+ fixtures and unit tests sampled. · [[#Evidence r02|r02]] [[#Evidence s01|s01]] [[#Evidence s10|s10]] ^a-f490a9f854ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skills-format|Open Agent Skills format]] · description · layout = SKILL.md with YAML and optional references and scripts. Playbooks directory belongs to poteto-mode. · [[#Evidence r04|r04]] ^a-4a5301b6e963
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-explicit-invocation|Pstack explicit invocation policy]] · description · exception = setup-pstack may load from user's text. · [[#Evidence r05|r05]] [[#Evidence r08|r08]] ^a-9afdeb9eda55
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-routing-description-index|Pstack routing description index]] · description · [[#Evidence r06|r06]] [[#Evidence r69|r69]] ^a-0c7ad58c3c5f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-help|Pstack poteto-help]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-routing-description-index|Pstack routing description index]] · description · scope = Choose and describe a skill; leave actual paid execution to the user to initiate. · [[#Evidence r06|r06]] [[#Evidence r67|r67]] ^a-70e201594497
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-separate-executable-script|Pstack versioned executable references]] · description · [[#Evidence r07|r07]] [[#Evidence s09|s09]] ^a-e3326b382b96
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] · description · [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r128|r128]] [[#Evidence s03|s03]] ^a-c200ec71fafc
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] · description · [[#Evidence r40|r40]] [[#Evidence r128|r128]] [[#Evidence s01|s01]] ^a-71b9b6652f3e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] · description · reuse = Link canonical principles by name; index reused in poteto-mode. · [[#Evidence r09|r09]] [[#Evidence r40|r40]] ^a-c787b15b819a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-how-skill|Pstack how skill]] · description · [[#Evidence r41|r41]] ^a-7a12bd76285e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-why-skill|Pstack why skill]] · description · evidence = Commits, PR discussions and scope-limited inference. · [[#Evidence r42|r42]] ^a-8ce8bc4a4654
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-teach-skill|Pstack teach skill]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-how-skill|Pstack how skill]] · description · parallelism = How and why investigated independently. · [[#Evidence r43|r43]] ^a-989f89fcb571
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-teach-skill|Pstack teach skill]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-why-skill|Pstack why skill]] · description · [[#Evidence r43|r43]] ^a-282489e0f177
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-teach-skill|Pstack teach skill]] · description · [[#Evidence r43|r43]] ^a-12054caaa262
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-recall-skill|Pstack recall skill]] · description · [[#Evidence r44|r44]] ^a-3edc0e61f653
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-blast-radius-skill|Pstack blast-radius skill]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/change-blast-radius|Change blast radius]] · description · evidence scale = Five ranks from unsupported self-report through live reproduction. · [[#Evidence r45|r45]] ^a-1be8d7489cd8
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-blast-radius-skill|Pstack blast-radius skill]] · description · [[#Evidence r45|r45]] ^a-88c5f78b1985
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-design-arena|Pstack design arena]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-arena-rubric|Pstack arena rubric]] · description · judging = Different vendor from parent; candidate attempts share brief and have separate worktrees. · [[#Evidence r46|r46]] ^a-0c40d55db282
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-design-arena|Pstack design arena]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-arena-graft|Pstack arena grafting]] · description · [[#Evidence r46|r46]] ^a-b0adc29cf07a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-swarm|Pstack swarm]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-lanes|Parallel lanes]] · description · scope = Workers take distinct slices and report PASS, ISSUES or BLOCKED. Aggregate evidence without selecting a base. · [[#Evidence r47|r47]] ^a-715c145523f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-interrogate|Pstack interrogate worker or review skill]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · gate = Retain functional review findings after independent rerun; document rejected claims and why. · [[#Evidence r48|r48]] ^a-4e7f38902695
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-blind-skill-eval|Pstack eval playbook]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · description · scope = Blind arms; inspect real file-opening behavior in transcripts, not descriptions. · [[#Evidence r49|r49]] ^a-c0b39c103f68
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-unslop|Pstack unslop skill]] · description · [[#Evidence r50|r50]] ^a-ddba669a7520
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-no-comments-principle|Pstack no-comments principle]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-comment-sicko|Pstack Comment Sicko]] · description · exceptions = License notices, public docs and proven external-dependency surprises. · [[#Evidence r51|r51]] [[#Evidence r86|r86]] ^a-0c49ad702e25
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-technical-writing|Pstack technical-writing skill]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-unslop|Pstack unslop skill]] · description · additional standards = ['Diátaxis', 'Google developer style', 'Simplified Technical English', 'Global English'] · [[#Evidence r52|r52]] ^a-696ff57826bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-user-communication-skills|Pstack user communication skills]] · description · members = ['bro', 'ketchup', 'ketchup-video'] · [[#Evidence r53|r53]] ^a-eaa9a56ba9d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-test-driven-development|Pstack TDD skill]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · description · scope = Start with smallest failing regression check and favor a real command over brittle mocks. · [[#Evidence r54|r54]] ^a-9d7a36f38e22
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-create-verification|Pstack create-verification skill]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] · description · [[#Evidence r56|r56]] ^a-ceb834ff1464
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-maintain-verification|Pstack verification skill maintenance]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-create-verification|Pstack create-verification skill]] · description · prerequisites = Parallel read-only audits and one mandatory live run. Outcome clean, changed or blocked. · [[#Evidence r57|r57]] ^a-6b66ec032687
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-formal-verification-generation|Pstack formal verification skill generation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/formal-verification|Formal verification]] · description · scope = Select model check, SMT, or proof; deliberately demonstrate a failing model. · [[#Evidence r58|r58]] ^a-32d0c4d28795
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-automate-me|Pstack automate-me skill]] · description · scope = Active workspace transcript only; avoid single-conversation overfit. · [[#Evidence r60|r60]] ^a-882ffe456f45
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-reflect|Pstack reflect skill]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · description · outcomes = ['Accepted', 'Rejected', 'Backlog'] · constraint = No editing without approval. · [[#Evidence r61|r61]] ^a-67b072e0370c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-correct|Pstack correct skill]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-configuration-decay|Agent configuration decay]] · description · order = ['architecture', 'types', 'actionable lint or CI', 'test', 'prose'] · input = Commit, revert and review patterns. · [[#Evidence r62|r62]] [[#Evidence r124|r124]] ^a-a283a8522d96
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-setup|Pstack setup skill]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-model-policy|Pstack model routing policy]] · description · [[#Evidence r63|r63]] ^a-d98039355258
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-figure-it-out|Pstack figure-it-out skill]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-workflow-graph|Explicit workflow graph]] · description · cycle = Frame, design, execute, retain audit, verify. · [[#Evidence r64|r64]] ^a-dd600af2fb01
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-show-work-log|Pstack show-me-your-work decision log]] · description · format = Append-only TSV with escaping for spreadsheet-safe reading. · [[#Evidence r65|r65]] [[#Evidence s09|s09]] ^a-8f18fce8e1d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-prompt-refinement|Pstack sharpen and reframe skills]] · description · meaning = Sharpen rewrites a request; reframe supplies verified professional vocabulary. · [[#Evidence r66|r66]] ^a-e3e75afbfb38
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-webhook-credential-policy|Pstack bot webhook credential policy]] · description · [[#Evidence r68|r68]] ^a-55135bdbdd03
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] · description · [[#Evidence r69|r69]] [[#Evidence r128|r128]] [[#Evidence s04|s04]] ^a-c812c71d26dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] · description · [[#Evidence r09|r09]] [[#Evidence r69|r69]] ^a-3b1bd7a61834
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] · description · [[#Evidence r69|r69]] [[#Evidence r72|r72]] [[#Evidence s04|s04]] ^a-1730eb215d4f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-worker-contract|Pstack worker contract]] · description · boundaries = Use kickoff acceptance bar. Pause for irreversible or external actions. PRs follow a structured brief template. · [[#Evidence r70|r70]] [[#Evidence s04|s04]] ^a-b8790506c077
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · [[#Evidence r71|r71]] [[#Evidence s04|s04]] ^a-a653e1f984a7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-model-policy|Pstack model routing policy]] · description · default = Opus 5.5 for code, prose, judgment. Mechanical edits use a lower tier. Diverse panels draw cross-vendor. · fable condition = Outside review, explicit request or after two failed Opus runs with same brief. · [[#Evidence r63|r63]] [[#Evidence r71|r71]] ^a-1b56572ee23c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-diagnosis-playbooks|Pstack read-only diagnosis playbooks]] · description · [[#Evidence r73|r73]] ^a-dc18c05c69fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-build-playbooks|Pstack baseline-first build playbooks]] · description · baseline mapping = {'bug-fix': 'reproduction', 'feature': 'data shape', 'refactor': 'characterization', 'performance': 'measured baseline'} · [[#Evidence r74|r74]] ^a-0a27fde9ac89
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-hillclimb|Pstack hillclimb playbook]] · description · invariant = Freeze validated measurement and log every attempt. · [[#Evidence r75|r75]] ^a-f95a7c02d921
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-prototype|Pstack disposable prototype playbook]] · description · local override = Disposable code values speed over refinements; selected direction goes to the feature playbook. · [[#Evidence r76|r76]] ^a-e284e0e0f07b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-visual-parity|Pstack visual parity playbook]] · description · [[#Evidence r77|r77]] ^a-f36f91fa8aea
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-meta-playbooks|Pstack meta-authoring playbooks]] · description · [[#Evidence r78|r78]] ^a-ed0514666d03
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-meta-playbooks|Pstack meta-authoring playbooks]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-blind-skill-eval|Pstack eval playbook]] · description · [[#Evidence r49|r49]] [[#Evidence r78|r78]] ^a-7568597947ac
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-babysit|Pstack babysit playbook]] · description · order = ['conflicts', 'review threads', 'CI'] · mode = ['drive', 'threads-only', 'check'] · permission = Cannot merge. · [[#Evidence r79|r79]] ^a-1fbfae0bad7e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-shipping|Pstack shipping playbook]] · description · merge condition = Independent verification, bottom-up order, stop at first PR without proof. · [[#Evidence r79|r79]] ^a-0dea5bc0b488
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-autonomous-playbooks|Pstack autonomous work playbooks]] · description · types = One goal, queue through merge, or stack handed back verified and unmerged. Recheck only changed patch IDs. · [[#Evidence r80|r80]] ^a-55240c7fb51b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-session-handoff|Pstack session continuation playbooks]] · description · roles = Session pickup consumes authoritative decision log and safe pause persists a checkpoint and resume note. · [[#Evidence r81|r81]] ^a-2efca6820a76
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-multi-phase-plan|Pstack multi-phase plan playbook]] · description · [[#Evidence r82|r82]] [[#Evidence r125|r125]] [[#Evidence s03|s03]] ^a-b3fa2f4ba4ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-multi-phase-plan|Pstack multi-phase plan playbook]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · description · precondition = Prototype or compare designs before generating the plan. This playbook produces a plan only. · [[#Evidence r82|r82]] [[#Evidence r125|r125]] ^a-27e314dc9472
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-cleanup-worktrees|Pstack worktree cleanup playbook]] · description · [[#Evidence r83|r83]] ^a-fa29ec0d9056
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-cleanup-worktrees|Pstack worktree cleanup playbook]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · requirement = Protect active and uncommitted checkouts and pause for a person if needed. · [[#Evidence r83|r83]] ^a-d17dbcac92d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-bugbot-pattern-catalog|Pstack BugBot dismissal pattern catalog]] · description · evidence = Dominion of each dismissal is confidence graded with skip/do-not-skip boundaries and a real PR. · [[#Evidence r84|r84]] ^a-af6a16ac3e44
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-agent|Pstack poteto-agent]] · description · scope = Load full matching version of orchestrator and principles; avoid a generic delegate. · [[#Evidence r85|r85]] ^a-d84fbf52b716
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-laziness-protocol|Laziness protocol]] · definition · family = core · scope = Prefer removal and the smallest adequate change. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-440f4ba183fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-foundational-thinking|Foundational thinking]] · definition · family = core · scope = Choose a sound data shape and analyze concurrent mutations first. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r13|r13]] ^a-f5c1b9dc4f12
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-redesign-first-principles|Redesign from first principles]] · definition · family = core · scope = Treat the new requirement as foundational to a coherent design. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r14|r14]] ^a-cf79381437dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-attacks-premise-rule|Pstack attack-the-premise principle]] · definition · family = core · scope = Two failed shared-assumption fixes should trigger a direct assumption test. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r15|r15]] ^a-27fe936fb881
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-subtract-first|Subtract before adding]] · definition · family = core · scope = Remove dead implementation before extending it. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r16|r16]] ^a-7c7e688c8660
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-minimize-reader-load|Minimize reader load]] · definition · family = core · scope = Reduce unnecessary indirection and carried state. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r17|r17]] ^a-a9fe216dbd23
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-outcome-execution|Outcome-oriented execution]] · definition · family = core · scope = Converge with phase boundaries on a stable target rather than every intermediate. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r18|r18]] ^a-f4605f37c023
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-experience-first|Experience first]] · definition · family = core · scope = Optimize observable user delight and polish over implementation ease. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r19|r19]] ^a-f9d454e8dbcc
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-exhaust-design-space|Exhaust the design space]] · definition · family = core · scope = Try a small number of alternative prototypes for novel decisions. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r20|r20]] ^a-f88c898ffbc8
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-build-lever|Build the lever]] · definition · family = core · scope = Produce rerunnable tools to do or verify nontrivial work. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r21|r21]] ^a-d20d732943ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-model-the-domain|Model the domain]] · definition · family = architecture · scope = Encode coherent states and transitions in domain structures. · [[#Evidence r10|r10]] [[#Evidence r22|r22]] [[#Evidence r23|r23]] ^a-c77880881b67
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-boundary-discipline|Boundary discipline]] · definition · family = architecture · scope = Validate outside data at boundaries and reason using trusted internal types. · [[#Evidence r10|r10]] [[#Evidence r22|r22]] [[#Evidence r24|r24]] ^a-0aae84a0711f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-reject-impossible-state|Pstack impossible-state rejection principle]] · definition · family = architecture · scope = Render illegal combined states unrepresentable and parse external inputs. · [[#Evidence r10|r10]] [[#Evidence r22|r22]] [[#Evidence r25|r25]] ^a-b5f23d621c0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-idempotent-operations|Idempotent operations]] · definition · family = architecture · scope = Retries and recovery converge on the same state. · [[#Evidence r10|r10]] [[#Evidence r22|r22]] [[#Evidence r26|r26]] ^a-624f4f6542d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-retire-legacy-api|Migrate callers and remove legacy APIs]] · definition · family = architecture · scope = Finish migration of consumers and delete obsolete entry points in one wave. · [[#Evidence r10|r10]] [[#Evidence r22|r22]] [[#Evidence r27|r27]] ^a-088ff346aaea
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-isolate-before-serialize|Isolate before serializing]] · definition · family = architecture · scope = Separate writable state where possible and lock genuinely shared writes. · [[#Evidence r10|r10]] [[#Evidence r22|r22]] [[#Evidence r28|r28]] ^a-80a39a6e6a41
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-prove-it|Prove it works]] · definition · family = verification · scope = Require direct evidence of real observed behavior or stored state. · [[#Evidence r10|r10]] [[#Evidence r29|r29]] [[#Evidence r30|r30]] ^a-a982ab2e07e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-root-causes|Fix root causes]] · definition · family = verification · scope = Trace the first invalid transition before patching a symptom. · [[#Evidence r10|r10]] [[#Evidence r29|r29]] [[#Evidence r31|r31]] ^a-bbf8ba6b6a79
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-sequence-verifiable-units|Sequence verifiable units]] · definition · family = verification · scope = Advance between small steps that end in evidence. · [[#Evidence r10|r10]] [[#Evidence r29|r29]] [[#Evidence r32|r32]] ^a-80c605cf9ad4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-test-behavior|Test behavior rather than implementation]] · definition · family = verification · scope = Fail tests on behavioral regressions and preserve results across equivalent internal changes. · [[#Evidence r10|r10]] [[#Evidence r29|r29]] [[#Evidence r33|r33]] ^a-eedaa078aab4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-explain-number|Explain the number]] · definition · family = verification · scope = Name measured work, bottleneck, and alternative interpretations. · [[#Evidence r10|r10]] [[#Evidence r29|r29]] [[#Evidence r34|r34]] ^a-49375330727c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-guard-context|Guard the context window]] · definition · family = delegation · scope = Delegate bulk reads and keep distilled findings. · [[#Evidence r10|r10]] [[#Evidence r35|r35]] [[#Evidence r36|r36]] ^a-ea2022b4dfa9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-reversible-authority|Reversible work authority]] · definition · family = delegation · scope = Proceed with reversible work and stop for irreversible actions. · [[#Evidence r10|r10]] [[#Evidence r35|r35]] [[#Evidence r37|r37]] ^a-3f7652a25767
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-encode-lessons|Encode lessons in structure]] · definition · family = [[AI Engineer - Knowledge Graph/Graph/Entities/meta|Meta]] · scope = Turn repeated guidance into enforceable architecture, types, lint, tests, or scripts. · [[#Evidence r10|r10]] [[#Evidence r38|r38]] [[#Evidence r39|r39]] ^a-5e6bd5c23047
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-design-arena|Pstack design arena]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-exhaust-design-space|Exhaust the design space]] · description · [[#Evidence r20|r20]] ^a-0a2acb95e479
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-separate-executable-script|Pstack versioned executable references]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-build-lever|Build the lever]] · description · [[#Evidence r07|r07]] ^a-b800aa943f11
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benchmark-checklist|Pstack benchmark checklist]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-explain-number|Explain the number]] · description · [[#Evidence r55|r55]] ^a-c69fa014d1ef
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-correct|Pstack correct skill]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-encode-lessons|Encode lessons in structure]] · description · [[#Evidence r62|r62]] ^a-53231471819b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-correct|Pstack correct skill]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-root-causes|Fix root causes]] · description · [[#Evidence r62|r62]] ^a-a862ff71e170
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-correct|Pstack correct skill]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-redesign-first-principles|Redesign from first principles]] · description · [[#Evidence r09|r09]] ^a-64fbb000d55d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-visual-parity|Pstack visual parity playbook]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-prove-it|Prove it works]] · description · [[#Evidence r77|r77]] ^a-5722a5573b32
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-bugbot-pattern-catalog|Pstack BugBot dismissal pattern catalog]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-encode-lessons|Encode lessons in structure]] · description · [[#Evidence r84|r84]] ^a-0e8ba37648ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-worker-contract|Pstack worker contract]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-reversible-authority|Reversible work authority]] · description · [[#Evidence r70|r70]] ^a-5b445eb27414
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-discover|Discover the repository's executable surface]] · description · [[#Evidence r56|r56]] ^a-4e07dd351d58
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-compose|Write project-specific verification skill]] · description · [[#Evidence r56|r56]] ^a-30e0a27975fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-prove|Execute generated skill on a scratch change]] · description · [[#Evidence r56|r56]] ^a-124a5f326381
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-discover|Discover the repository's executable surface]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-compose|Write project-specific verification skill]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] · [[#Evidence r56|r56]] ^a-236ad8913edf
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-compose|Write project-specific verification skill]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verification-prove|Execute generated skill on a scratch change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-project-verification-generator|Pstack project verification skill generator]] · [[#Evidence r56|r56]] ^a-ff02302e87b2
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-01548-snapshot|Pstack 0.15.48 analysis snapshot]] **has value** 554 files · reported · metric = repository file inventory · [[#Evidence r02|r02]] ^a-9a8805128fb5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] **has value** 24 principles · reported · metric = catalog size · [[#Evidence r09|r09]] ^a-8afc37430de7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] **has value** 32 workflow skills · reported · metric = approximate verb skill inventory · approximate = True · [[#Evidence r40|r40]] ^a-14ea81db2ce8
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **has value** 17 files · reported · metric = observed independent playbooks · [[#Evidence r69|r69]] ^a-43b602296f3e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-playbook-catalog|Pstack playbook catalog]] **has value** 22 entries · reported · metric = documented names and variants · [[#Evidence r69|r69]] ^a-45609a224dd2
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] · description · [[#Evidence r87|r87]] [[#Evidence s06|s06]] ^a-ce625e051b9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-number-brand|Pstack parsed PR number]] · description · [[#Evidence r88|r88]] ^a-e233c23f7569
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-ci-state|Pstack CI state union]] · description · [[#Evidence r89|r89]] ^a-d140aa8fd97e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-ci-state|Pstack CI state union]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-model-the-domain|Model the domain]] · description · variants = ['ci-failing', 'ci-github-rejected', 'ci-pending', 'ci-clean'] · [[#Evidence r89|r89]] ^a-db152d882207
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-number-brand|Pstack parsed PR number]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-reject-impossible-state|Pstack impossible-state rejection principle]] · description · [[#Evidence r88|r88]] ^a-5dbb58e7802d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-github-reader|Pstack GitHub reader boundary]] · description · [[#Evidence r90|r90]] ^a-d6718a2a73b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-decision-core|Pstack pure PR decision core]] · description · [[#Evidence r90|r90]] ^a-35ce053cf2ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-decision-core|Pstack pure PR decision core]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-boundary-discipline|Boundary discipline]] · description · [[#Evidence r90|r90]] ^a-b20cdcb03592
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-decision-core|Pstack pure PR decision core]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-queue-state-machine|Pstack queued-stack state machine]] · description · work kinds = ['whole-stack-sweep', 'frontier-poll'] · [[#Evidence r91|r91]] ^a-ab53bd190139
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-watch-pr|Pstack watch-pr CLI]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-terminal-verdict|Pstack terminal verdict contract]] · description · exit contract = BLOCKER 2–7, TIMEOUT 5, READY/STATUS/COMPLETE 0. · [[#Evidence r92|r92]] ^a-39a2462d0989
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-queue-state-machine|Pstack queued-stack state machine]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-wrong-pr-attribution|Pstack pending-check attribution bug]] · description · correctness = Maintain pending rows under the actual owner rather than accumulate under a frontier. · [[#Evidence r93|r93]] ^a-9241a11eaf7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart|Pstack statechart compiler]] · description · [[#Evidence r59|r59]] [[#Evidence r94|r94]] [[#Evidence r111|r111]] [[#Evidence r128|r128]] [[#Evidence s05|s05]] ^a-7cf1eeef40db
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart|Pstack statechart compiler]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · description · [[#Evidence r94|r94]] [[#Evidence r96|r96]] [[#Evidence r108|r108]] [[#Evidence s05|s05]] ^a-b6443dd9dbcf
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tlaplus|TLA+]] · description · [[#Evidence r94|r94]] ^a-0fa54bd72de7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-view|Pstack statechart view module]] · description · exports = ['state', 'optional step', 'group', 'colors', 'title'] · ownership = A person supplies meaningful labels and grouping. · [[#Evidence r95|r95]] ^a-4c5ea360b787
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-pin-tools|Pin reproducible model-checker runtime]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tlc-model-checker|TLC model checker]] · description · version = TLC 1.7.4 with Temurin 25, one worker and pinned checking settings. · [[#Evidence r96|r96]] ^a-0073f30a5a8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-sequence-verifiable-units|Sequence verifiable units]] · description · stop = No undecided rule or the configured distinct-state cutoff. · [[#Evidence r97|r97]] ^a-8c54bc2a0fea
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-bound-model|Generate a bounded model-checking module]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chartbound-module|Pstack ChartBound module]] · description · artifact = Generated ChartBound module after first failure. · [[#Evidence r98|r98]] ^a-740ac7cdedf9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-mark-states|Generate state labels for drawing]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chartrun-module|Pstack ChartRun module]] · description · artifact = ChartRun and invariant markers paired with TLC visited states. · [[#Evidence r99|r99]] ^a-b1bab49d0b27
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-parse|Parse TLC results and values]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-tlc-evidence|TLC check output]] · description · inputs = Framed messages, formal literals and DOT graph payload; parse type and rule name. · [[#Evidence r100|r100]] [[#Evidence r101|r101]] ^a-42520051e7bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-choose-graph|Choose full reachable graph or witness paths]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tlc-model-checker|TLC model checker]] · description · large space path = Construct shortest counterexample witnesses in the same graph representation. · [[#Evidence r102|r102]] ^a-030fb3864914
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-validate-view|Validate the pure view functions]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-view|Pstack statechart view module]] · description · [[#Evidence r103|r103]] ^a-1272bf4bb65c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-label-regions|Infer and label state regions]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-view|Pstack statechart view module]] · description · derivation = Test label predicates against recorded state combinations before simplifying. · [[#Evidence r104|r104]] ^a-0061ff0595ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Verify implied region transitions]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-prove-it|Prove it works]] · description · test = Both transition sets must agree. Unmatched transition in either direction causes fallback. · [[#Evidence r105|r105]] ^a-d46fdc597de9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/mermaid-state-diagram|Mermaid state diagram]] · description · scope = Validate chart paths along infinite liveness witness loops. · [[#Evidence r106|r106]] ^a-c326b23b34ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-lift-common|Lift identical outgoing transitions]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/mermaid-state-diagram|Mermaid state diagram]] · description · invariant = Lift only identical outgoing transitions to the common parent. · [[#Evidence r107|r107]] ^a-ae12d96ef592
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-render-report|Render chart and disclose bounds]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/mermaid-state-diagram|Mermaid state diagram]] · description · report = Explain flattened fallback and bounds that can make an apparent deadlock inconclusive. · [[#Evidence r108|r108]] ^a-b4a576e7b2c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-worker-cleanup|Pstack compiler worker cleanup]] · description · note = Worker termination supervision and atomic output publication protect separate failure paths. · [[#Evidence r109|r109]] ^a-ceca0eb5a12b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-counter-fixture|Pstack Counter fixture]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · illustration · scope = Counter increments from zero to three. Low checked only in initial states. · [[#Evidence r110|r110]] [[#Evidence s07|s07]] ^a-b9826d5552e0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny|Pstack Benny pack]] · description · [[#Evidence r112|r112]] [[#Evidence r121|r121]] [[#Evidence r128|r128]] [[#Evidence s06|s06]] ^a-93311bf610fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny|Pstack Benny pack]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · description · [[#Evidence r112|r112]] ^a-d27014a11c7a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny|Pstack Benny pack]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] · description · [[#Evidence r112|r112]] ^a-735d5697346d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny|Pstack Benny pack]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-layered-guard-policy|Pstack layered guard policy]] · description · [[#Evidence r113|r113]] [[#Evidence r121|r121]] [[#Evidence r123|r123]] [[#Evidence s08|s08]] [[#Evidence s02|s02]] ^a-d957273b3b1c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-thread-rule|Benny immutable thread targeting]] · description · stop = No fallback channel or root-level retry. · [[#Evidence r114|r114]] ^a-4c0cace21697
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-accept-verdict|Check triage identity and thread]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-marker-rule|Benny trusted triage handoff]] · description · [[#Evidence r115|r115]] ^a-f2206fc6367e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-child-isolation|Benny delegated-worker boundary]] · description · constraint = Coordinator performs edit when write delegation cannot be isolated. · [[#Evidence r116|r116]] ^a-bd87616f3de9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-reproduce|Verify symptom through actual UI]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-control-adapter|Benny observable UI adapter]] · description · [[#Evidence r117|r117]] ^a-66890840e0b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-read-ownership|Check existing ownership or patch]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-ownership-gate|Benny change ownership gate]] · description · [[#Evidence r118|r118]] ^a-31035e9da19e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-reproduce|Verify symptom through actual UI]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-feature-map|Benny user-facing feature map]] · description · failure = Stop if no approved feature path is known. Prefer stable ARIA or role selectors. · [[#Evidence r119|r119]] ^a-04976d293912
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-compensate|Compensate verified partial failure]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-idempotent-operations|Idempotent operations]] · description · verification = Confirm reversal or record failure rather than retrying blindly. · [[#Evidence r120|r120]] ^a-ea3d89d5b855
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-harness-adapter-map|Pstack host compatibility map]] · description · examples = Task to Agent; Cursor rules to project instruction files; explicit skip for unavailable host feature. · [[#Evidence r126|r126]] ^a-5ecc2403bccf
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-pin-tools|Pin reproducible model-checker runtime]] · description · [[#Evidence r96|r96]] ^a-2587c33afe56
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-validate-view|Validate the pure view functions]] · description · [[#Evidence r103|r103]] ^a-4306b260d93d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] · description · [[#Evidence r97|r97]] ^a-0a1aaa8cd092
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-bound-model|Generate a bounded model-checking module]] · description · [[#Evidence r98|r98]] ^a-84f6a3e4f673
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-mark-states|Generate state labels for drawing]] · description · [[#Evidence r99|r99]] ^a-8c7efdc490e1
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-parse|Parse TLC results and values]] · description · [[#Evidence r100|r100]] [[#Evidence r101|r101]] ^a-72cd91f360ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-choose-graph|Choose full reachable graph or witness paths]] · description · [[#Evidence r102|r102]] ^a-f75787c1aa52
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-label-regions|Infer and label state regions]] · description · [[#Evidence r104|r104]] ^a-646921ff5e5d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Verify implied region transitions]] · description · [[#Evidence r105|r105]] ^a-4178f918eb00
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-flatten|Use conservative flat chart]] · description · [[#Evidence r105|r105]] ^a-da504e05f9a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] · description · [[#Evidence r106|r106]] ^a-f5adfa45f38e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-lift-common|Lift identical outgoing transitions]] · description · [[#Evidence r107|r107]] ^a-8ec9303ddb8c
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-render-report|Render chart and disclose bounds]] · description · [[#Evidence r108|r108]] ^a-a250254c8b8e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-publish|Publish complete rendering output]] · description · [[#Evidence r109|r109]] ^a-446d8239a107
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-pin-tools|Pin reproducible model-checker runtime]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r96|r96]] [[#Evidence r97|r97]] ^a-486ba65d32e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-validate-view|Validate the pure view functions]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-label-regions|Infer and label state regions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r103|r103]] [[#Evidence r104|r104]] ^a-d875883babd0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-mark-states|Generate state labels for drawing]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-parse|Parse TLC results and values]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] ^a-21bf669d6340
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-parse|Parse TLC results and values]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-choose-graph|Choose full reachable graph or witness paths]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r101|r101]] [[#Evidence r102|r102]] ^a-b7c41d338217
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-choose-graph|Choose full reachable graph or witness paths]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-label-regions|Infer and label state regions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r102|r102]] [[#Evidence r104|r104]] ^a-88420c79ae3b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-label-regions|Infer and label state regions]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Verify implied region transitions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r104|r104]] [[#Evidence r105|r105]] ^a-30a9b7f0a15e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-lift-common|Lift identical outgoing transitions]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r106|r106]] [[#Evidence r107|r107]] ^a-547bc635ac17
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-lift-common|Lift identical outgoing transitions]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-render-report|Render chart and disclose bounds]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r107|r107]] [[#Evidence r108|r108]] ^a-84d48905997f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-render-report|Render chart and disclose bounds]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-publish|Publish complete rendering output]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · [[#Evidence r108|r108]] [[#Evidence r109|r109]] ^a-916c50651e7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-bound-model|Generate a bounded model-checking module]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = An earlier checked property has failed and exploration must remain bounded. · [[#Evidence r97|r97]] [[#Evidence r98|r98]] ^a-6a8753233895
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-mark-states|Generate state labels for drawing]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Rule judging completes under the configured bounds. · [[#Evidence r97|r97]] [[#Evidence r99|r99]] ^a-d090bb833ea9
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Verify implied region transitions]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-flatten|Use conservative flat chart]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Regional chart overstates or omits a modeled edge. · [[#Evidence r105|r105]] ^a-b9aee2af1eb1
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Verify implied region transitions]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Chart edge interpretation agrees with the modeled transitions. · [[#Evidence r105|r105]] [[#Evidence r106|r106]] ^a-5e7d03e86892
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-flatten|Use conservative flat chart]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-check-loop|Verify counterexample loops]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = Use the flattened conservative representation for remaining checks. · [[#Evidence r105|r105]] [[#Evidence r106|r106]] ^a-e8335d33fa08
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = A checked rule was decided but further undecided rules remain within scope. · [[#Evidence r97|r97]] ^a-29cf24d82b2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-accept-verdict|Check triage identity and thread]] · description · [[#Evidence r112|r112]] [[#Evidence r115|r115]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] ^a-53afcb0e40fa
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-read-ownership|Check existing ownership or patch]] · description · [[#Evidence r112|r112]] [[#Evidence r115|r115]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] ^a-384b36c07a6d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-reproduce|Verify symptom through actual UI]] · description · [[#Evidence r112|r112]] [[#Evidence r115|r115]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] ^a-f8b24df60d04
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-verify-existing|Check existing fix without writing]] · description · [[#Evidence r112|r112]] [[#Evidence r115|r115]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] ^a-09e1494577cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-draft-fix|Make bounded repair and open draft]] · description · [[#Evidence r112|r112]] [[#Evidence r115|r115]] [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] ^a-ff634bdd70af
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-accept-verdict|Check triage identity and thread]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-read-ownership|Check existing ownership or patch]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] · [[#Evidence r115|r115]] [[#Evidence r118|r118]] ^a-480613b0245a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-read-ownership|Check existing ownership or patch]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-reproduce|Verify symptom through actual UI]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] · condition = No one owns an existing fix and the mapped feature is available. · [[#Evidence r117|r117]] [[#Evidence r118|r118]] [[#Evidence r119|r119]] ^a-c6134d9d6b0a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-read-ownership|Check existing ownership or patch]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-verify-existing|Check existing fix without writing]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] · condition = An existing PR or commit could have resolved the issue. · [[#Evidence r118|r118]] ^a-024642f34f7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-reproduce|Verify symptom through actual UI]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-draft-fix|Make bounded repair and open draft]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-fix|Pstack Benny reproduction and fix workflow]] · condition = The same observable symptom is confirmed twice in the actual UI. · [[#Evidence r117|r117]] ^a-ca3569d76bc6
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-freeze-thread|Freeze source thread]] · description · [[#Evidence r112|r112]] [[#Evidence r114|r114]] [[#Evidence r120|r120]] ^a-1df1c53258dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage-dedupe|Classify and deduplicate report]] · description · [[#Evidence r112|r112]] [[#Evidence r114|r114]] [[#Evidence r120|r120]] ^a-7efc390aab76
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-record-tracker|Write tracker issue when needed]] · description · [[#Evidence r112|r112]] [[#Evidence r114|r114]] [[#Evidence r120|r120]] ^a-2dc6265b30dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] · description · [[#Evidence r112|r112]] [[#Evidence r114|r114]] [[#Evidence r120|r120]] ^a-25cef0a310fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-compensate|Compensate verified partial failure]] · description · [[#Evidence r112|r112]] [[#Evidence r114|r114]] [[#Evidence r120|r120]] ^a-62b60eecbf97
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-freeze-thread|Freeze source thread]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage-dedupe|Classify and deduplicate report]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · [[#Evidence r112|r112]] [[#Evidence r114|r114]] ^a-b41e63861996
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-record-tracker|Write tracker issue when needed]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · [[#Evidence r120|r120]] ^a-0cf63222edc5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage-dedupe|Classify and deduplicate report]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-record-tracker|Write tracker issue when needed]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · condition = A new tracker issue is warranted. · [[#Evidence r112|r112]] [[#Evidence r120|r120]] ^a-5c9d975dc647
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage-dedupe|Classify and deduplicate report]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · condition = Use the existing record or verdict without a new issue. · [[#Evidence r112|r112]] ^a-0083bf6dcf90
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-post-verdict|Verify destination and post verdict]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-compensate|Compensate verified partial failure]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny-triage|Pstack Benny triage workflow]] · condition = A tracker write succeeded but verdict delivery failed. · [[#Evidence r120|r120]] ^a-c23646063a25
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] **has value** 100000 distinct states · reported · metric = cutoff for repeated judging · [[#Evidence r97|r97]] [[#Evidence r98|r98]] ^a-9cd06fb2f4a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-choose-graph|Choose full reachable graph or witness paths]] **has value** 500 states · reported · metric = above this threshold use shortest counterexample paths · [[#Evidence r102|r102]] ^a-794afe392087
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-counter-fixture|Pstack Counter fixture]] **has value** 4 states · reported · metric = model reachability · [[#Evidence r110|r110]] ^a-0c7f6c304908
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-counter-fixture|Pstack Counter fixture]] **has value** 3 arrows · reported · metric = rendered model steps · [[#Evidence r110|r110]] ^a-4c6637dca62f
- [[AI Engineer - Knowledge Graph/Graph/Entities/tlc-model-checker|TLC model checker]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-tlc-evidence|TLC check output]] · description · [[#Evidence r99|r99]] [[#Evidence r100|r100]] [[#Evidence r101|r101]] ^a-36348e539a58
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-idempotent-operations|Idempotent operations]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/idempotent-state-operation|Idempotent state operation]] · definition · [[#Evidence r26|r26]] ^a-dc0b4d2295f5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-isolate-before-serialize|Isolate before serializing]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/shared-resource-serialization|Shared resource serialization]] · definition · scope = When a shared write is a real invariant and separate state cannot satisfy it. · [[#Evidence r28|r28]] ^a-5e5be72a5c8b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-bound-model|Generate a bounded model-checking module]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-judge-rules|Judge property rules iteratively]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]] · condition = The bound is generated and remaining rules still need judgment. · [[#Evidence r97|r97]] [[#Evidence r98|r98]] ^a-3d7297c7b271

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and repository link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-a858654b56ce|a-a858654b56ce]] [[#^a-f490a9f854ce|a-f490a9f854ce]] [[#^a-9a8805128fb5|a-9a8805128fb5]]
- r03 · Raw 7–7 · How to read this note · navigation · Reading sequence, section introduction, topic and companion links.
- r04 · Raw 13–13 · Layer 0: The Physical Unit — What a "Skill" Actually Is · [[#Evidence r04|evidence]] for [[#^a-4a5301b6e963|a-4a5301b6e963]]
- r05 · Raw 15–15 · Layer 0: The Physical Unit — What a "Skill" Actually Is · [[#Evidence r05|evidence]] for [[#^a-9afdeb9eda55|a-9afdeb9eda55]]
- r06 · Raw 16–16 · Layer 0: The Physical Unit — What a "Skill" Actually Is · [[#Evidence r06|evidence]] for [[#^a-0c7ad58c3c5f|a-0c7ad58c3c5f]] [[#^a-70e201594497|a-70e201594497]]
- r07 · Raw 17–17 · Layer 0: The Physical Unit — What a "Skill" Actually Is · [[#Evidence r07|evidence]] for [[#^a-e3326b382b96|a-e3326b382b96]] [[#^a-b800aa943f11|a-b800aa943f11]]
- r08 · Raw 19–19 · Layer 0: The Physical Unit — What a "Skill" Actually Is · [[#Evidence r08|evidence]] for [[#^a-9afdeb9eda55|a-9afdeb9eda55]]
- r09 · Raw 25–25 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r09|evidence]] for [[#^a-c200ec71fafc|a-c200ec71fafc]] [[#^a-c787b15b819a|a-c787b15b819a]] [[#^a-3b1bd7a61834|a-3b1bd7a61834]] [[#^a-64fbb000d55d|a-64fbb000d55d]] [[#^a-8afc37430de7|a-8afc37430de7]]
- r10 · Raw 27–27 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r10|evidence]] for [[#^a-c200ec71fafc|a-c200ec71fafc]] [[#^a-440f4ba183fd|a-440f4ba183fd]] [[#^a-f5c1b9dc4f12|a-f5c1b9dc4f12]] [[#^a-cf79381437dc|a-cf79381437dc]] [[#^a-27fe936fb881|a-27fe936fb881]] [[#^a-7c7e688c8660|a-7c7e688c8660]] [[#^a-a9fe216dbd23|a-a9fe216dbd23]] [[#^a-f4605f37c023|a-f4605f37c023]] [[#^a-f9d454e8dbcc|a-f9d454e8dbcc]] [[#^a-f88c898ffbc8|a-f88c898ffbc8]] [[#^a-d20d732943ea|a-d20d732943ea]] [[#^a-c77880881b67|a-c77880881b67]] [[#^a-0aae84a0711f|a-0aae84a0711f]] [[#^a-b5f23d621c0c|a-b5f23d621c0c]] [[#^a-624f4f6542d7|a-624f4f6542d7]] [[#^a-088ff346aaea|a-088ff346aaea]] [[#^a-80a39a6e6a41|a-80a39a6e6a41]] [[#^a-a982ab2e07e3|a-a982ab2e07e3]] [[#^a-bbf8ba6b6a79|a-bbf8ba6b6a79]] [[#^a-80c605cf9ad4|a-80c605cf9ad4]] [[#^a-eedaa078aab4|a-eedaa078aab4]] [[#^a-49375330727c|a-49375330727c]] [[#^a-ea2022b4dfa9|a-ea2022b4dfa9]] [[#^a-3f7652a25767|a-3f7652a25767]] [[#^a-5e6bd5c23047|a-5e6bd5c23047]]
- r11 · Raw 29–29 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r11|evidence]] for [[#^a-440f4ba183fd|a-440f4ba183fd]] [[#^a-f5c1b9dc4f12|a-f5c1b9dc4f12]] [[#^a-cf79381437dc|a-cf79381437dc]] [[#^a-27fe936fb881|a-27fe936fb881]] [[#^a-7c7e688c8660|a-7c7e688c8660]] [[#^a-a9fe216dbd23|a-a9fe216dbd23]] [[#^a-f4605f37c023|a-f4605f37c023]] [[#^a-f9d454e8dbcc|a-f9d454e8dbcc]] [[#^a-f88c898ffbc8|a-f88c898ffbc8]] [[#^a-d20d732943ea|a-d20d732943ea]]
- r12 · Raw 30–30 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r12|evidence]] for [[#^a-440f4ba183fd|a-440f4ba183fd]]
- r13 · Raw 31–31 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r13|evidence]] for [[#^a-f5c1b9dc4f12|a-f5c1b9dc4f12]]
- r14 · Raw 32–32 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r14|evidence]] for [[#^a-cf79381437dc|a-cf79381437dc]]
- r15 · Raw 33–33 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r15|evidence]] for [[#^a-27fe936fb881|a-27fe936fb881]]
- r16 · Raw 34–34 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r16|evidence]] for [[#^a-7c7e688c8660|a-7c7e688c8660]]
- r17 · Raw 35–35 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r17|evidence]] for [[#^a-a9fe216dbd23|a-a9fe216dbd23]]
- r18 · Raw 36–36 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r18|evidence]] for [[#^a-f4605f37c023|a-f4605f37c023]]
- r19 · Raw 37–37 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r19|evidence]] for [[#^a-f9d454e8dbcc|a-f9d454e8dbcc]]
- r20 · Raw 38–38 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r20|evidence]] for [[#^a-f88c898ffbc8|a-f88c898ffbc8]] [[#^a-0a2acb95e479|a-0a2acb95e479]]
- r21 · Raw 39–39 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r21|evidence]] for [[#^a-d20d732943ea|a-d20d732943ea]]
- r22 · Raw 41–41 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r22|evidence]] for [[#^a-c77880881b67|a-c77880881b67]] [[#^a-0aae84a0711f|a-0aae84a0711f]] [[#^a-b5f23d621c0c|a-b5f23d621c0c]] [[#^a-624f4f6542d7|a-624f4f6542d7]] [[#^a-088ff346aaea|a-088ff346aaea]] [[#^a-80a39a6e6a41|a-80a39a6e6a41]]
- r23 · Raw 42–42 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r23|evidence]] for [[#^a-c77880881b67|a-c77880881b67]]
- r24 · Raw 43–43 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r24|evidence]] for [[#^a-0aae84a0711f|a-0aae84a0711f]]
- r25 · Raw 44–44 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r25|evidence]] for [[#^a-b5f23d621c0c|a-b5f23d621c0c]]
- r26 · Raw 45–45 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r26|evidence]] for [[#^a-624f4f6542d7|a-624f4f6542d7]] [[#^a-dc0b4d2295f5|a-dc0b4d2295f5]]
- r27 · Raw 46–46 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r27|evidence]] for [[#^a-088ff346aaea|a-088ff346aaea]]
- r28 · Raw 47–47 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r28|evidence]] for [[#^a-80a39a6e6a41|a-80a39a6e6a41]] [[#^a-5e5be72a5c8b|a-5e5be72a5c8b]]
- r29 · Raw 49–49 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r29|evidence]] for [[#^a-a982ab2e07e3|a-a982ab2e07e3]] [[#^a-bbf8ba6b6a79|a-bbf8ba6b6a79]] [[#^a-80c605cf9ad4|a-80c605cf9ad4]] [[#^a-eedaa078aab4|a-eedaa078aab4]] [[#^a-49375330727c|a-49375330727c]]
- r30 · Raw 50–50 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r30|evidence]] for [[#^a-a982ab2e07e3|a-a982ab2e07e3]]
- r31 · Raw 51–51 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r31|evidence]] for [[#^a-bbf8ba6b6a79|a-bbf8ba6b6a79]]
- r32 · Raw 52–52 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r32|evidence]] for [[#^a-80c605cf9ad4|a-80c605cf9ad4]]
- r33 · Raw 53–53 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r33|evidence]] for [[#^a-eedaa078aab4|a-eedaa078aab4]]
- r34 · Raw 54–54 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r34|evidence]] for [[#^a-49375330727c|a-49375330727c]]
- r35 · Raw 56–56 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r35|evidence]] for [[#^a-ea2022b4dfa9|a-ea2022b4dfa9]] [[#^a-3f7652a25767|a-3f7652a25767]]
- r36 · Raw 57–57 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r36|evidence]] for [[#^a-ea2022b4dfa9|a-ea2022b4dfa9]]
- r37 · Raw 58–58 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r37|evidence]] for [[#^a-3f7652a25767|a-3f7652a25767]]
- r38 · Raw 60–60 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r38|evidence]] for [[#^a-5e6bd5c23047|a-5e6bd5c23047]]
- r39 · Raw 61–61 · Layer 1: The Atomic Layer — 24 Principles · [[#Evidence r39|evidence]] for [[#^a-5e6bd5c23047|a-5e6bd5c23047]]
- r40 · Raw 67–67 · Layer 2: The Verb Layer — Skills Built Directly on Principles · [[#Evidence r40|evidence]] for [[#^a-71b9b6652f3e|a-71b9b6652f3e]] [[#^a-c787b15b819a|a-c787b15b819a]] [[#^a-14ea81db2ce8|a-14ea81db2ce8]]
- r41 · Raw 70–70 · 2a. Investigation primitives (read-only, build a mental model before touching code) · [[#Evidence r41|evidence]] for [[#^a-7a12bd76285e|a-7a12bd76285e]]
- r42 · Raw 71–71 · 2a. Investigation primitives (read-only, build a mental model before touching code) · [[#Evidence r42|evidence]] for [[#^a-8ce8bc4a4654|a-8ce8bc4a4654]]
- r43 · Raw 72–72 · 2a. Investigation primitives (read-only, build a mental model before touching code) · [[#Evidence r43|evidence]] for [[#^a-989f89fcb571|a-989f89fcb571]] [[#^a-282489e0f177|a-282489e0f177]] [[#^a-12054caaa262|a-12054caaa262]]
- r44 · Raw 73–73 · 2a. Investigation primitives (read-only, build a mental model before touching code) · [[#Evidence r44|evidence]] for [[#^a-3edc0e61f653|a-3edc0e61f653]]
- r45 · Raw 74–74 · 2a. Investigation primitives (read-only, build a mental model before touching code) · [[#Evidence r45|evidence]] for [[#^a-1be8d7489cd8|a-1be8d7489cd8]] [[#^a-88c5f78b1985|a-88c5f78b1985]]
- r46 · Raw 77–77 · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · [[#Evidence r46|evidence]] for [[#^a-0c40d55db282|a-0c40d55db282]] [[#^a-b0adc29cf07a|a-b0adc29cf07a]]
- r47 · Raw 78–78 · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · [[#Evidence r47|evidence]] for [[#^a-715c145523f4|a-715c145523f4]]
- r48 · Raw 79–79 · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · [[#Evidence r48|evidence]] for [[#^a-4e7f38902695|a-4e7f38902695]]
- r49 · Raw 80–80 · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · [[#Evidence r49|evidence]] for [[#^a-c0b39c103f68|a-c0b39c103f68]] [[#^a-7568597947ac|a-7568597947ac]]
- r50 · Raw 83–83 · 2c. Writing-discipline primitives · [[#Evidence r50|evidence]] for [[#^a-ddba669a7520|a-ddba669a7520]]
- r51 · Raw 84–84 · 2c. Writing-discipline primitives · [[#Evidence r51|evidence]] for [[#^a-0c49ad702e25|a-0c49ad702e25]]
- r52 · Raw 85–85 · 2c. Writing-discipline primitives · [[#Evidence r52|evidence]] for [[#^a-696ff57826bd|a-696ff57826bd]]
- r53 · Raw 86–86 · 2c. Writing-discipline primitives · [[#Evidence r53|evidence]] for [[#^a-eaa9a56ba9d9|a-eaa9a56ba9d9]]
- r54 · Raw 89–89 · 2d. Verification-generator primitives (the system's deepest investment) · [[#Evidence r54|evidence]] for [[#^a-9d7a36f38e22|a-9d7a36f38e22]]
- r55 · Raw 90–90 · 2d. Verification-generator primitives (the system's deepest investment) · [[#Evidence r55|evidence]] for [[#^a-c69fa014d1ef|a-c69fa014d1ef]]
- r56 · Raw 91–91 · 2d. Verification-generator primitives (the system's deepest investment) · [[#Evidence r56|evidence]] for [[#^a-ceb834ff1464|a-ceb834ff1464]] [[#^a-4e07dd351d58|a-4e07dd351d58]] [[#^a-30e0a27975fc|a-30e0a27975fc]] [[#^a-124a5f326381|a-124a5f326381]] [[#^a-236ad8913edf|a-236ad8913edf]] [[#^a-ff02302e87b2|a-ff02302e87b2]]
- r57 · Raw 92–92 · 2d. Verification-generator primitives (the system's deepest investment) · [[#Evidence r57|evidence]] for [[#^a-6b66ec032687|a-6b66ec032687]]
- r58 · Raw 93–93 · 2d. Verification-generator primitives (the system's deepest investment) · [[#Evidence r58|evidence]] for [[#^a-32d0c4d28795|a-32d0c4d28795]]
- r59 · Raw 94–94 · 2d. Verification-generator primitives (the system's deepest investment) · [[#Evidence r59|evidence]] for [[#^a-7cf1eeef40db|a-7cf1eeef40db]]
- r60 · Raw 97–97 · 2e. Meta / self-improvement primitives · [[#Evidence r60|evidence]] for [[#^a-882ffe456f45|a-882ffe456f45]]
- r61 · Raw 98–98 · 2e. Meta / self-improvement primitives · [[#Evidence r61|evidence]] for [[#^a-67b072e0370c|a-67b072e0370c]]
- r62 · Raw 99–99 · 2e. Meta / self-improvement primitives · [[#Evidence r62|evidence]] for [[#^a-a283a8522d96|a-a283a8522d96]] [[#^a-53231471819b|a-53231471819b]] [[#^a-a862ff71e170|a-a862ff71e170]]
- r63 · Raw 100–100 · 2e. Meta / self-improvement primitives · [[#Evidence r63|evidence]] for [[#^a-d98039355258|a-d98039355258]] [[#^a-1b56572ee23c|a-1b56572ee23c]]
- r64 · Raw 101–101 · 2e. Meta / self-improvement primitives · [[#Evidence r64|evidence]] for [[#^a-dd600af2fb01|a-dd600af2fb01]]
- r65 · Raw 102–102 · 2e. Meta / self-improvement primitives · [[#Evidence r65|evidence]] for [[#^a-8f18fce8e1d2|a-8f18fce8e1d2]]
- r66 · Raw 103–103 · 2e. Meta / self-improvement primitives · [[#Evidence r66|evidence]] for [[#^a-e3e75afbfb38|a-e3e75afbfb38]]
- r67 · Raw 104–104 · 2e. Meta / self-improvement primitives · [[#Evidence r67|evidence]] for [[#^a-70e201594497|a-70e201594497]]
- r68 · Raw 105–105 · 2e. Meta / self-improvement primitives · [[#Evidence r68|evidence]] for [[#^a-55135bdbdd03|a-55135bdbdd03]]
- r69 · Raw 111–111 · Layer 3: The Orchestration Layer — `poteto-mode` · [[#Evidence r69|evidence]] for [[#^a-0c7ad58c3c5f|a-0c7ad58c3c5f]] [[#^a-c812c71d26dd|a-c812c71d26dd]] [[#^a-3b1bd7a61834|a-3b1bd7a61834]] [[#^a-1730eb215d4f|a-1730eb215d4f]] [[#^a-43b602296f3e|a-43b602296f3e]] [[#^a-45609a224dd2|a-45609a224dd2]]
- r70 · Raw 114–114 · The worker contract (`skills/poteto-mode/worker.md`) · [[#Evidence r70|evidence]] for [[#^a-b8790506c077|a-b8790506c077]] [[#^a-5b445eb27414|a-5b445eb27414]]
- r71 · Raw 117–117 · Model routing as policy-as-data · [[#Evidence r71|evidence]] for [[#^a-a653e1f984a7|a-a653e1f984a7]] [[#^a-1b56572ee23c|a-1b56572ee23c]]
- r72 · Raw 120–120 · The 17 playbooks, by shape · [[#Evidence r72|evidence]] for [[#^a-1730eb215d4f|a-1730eb215d4f]]
- r73 · Raw 122–122 · The 17 playbooks, by shape · [[#Evidence r73|evidence]] for [[#^a-dc18c05c69fd|a-dc18c05c69fd]]
- r74 · Raw 123–123 · The 17 playbooks, by shape · [[#Evidence r74|evidence]] for [[#^a-0a27fde9ac89|a-0a27fde9ac89]]
- r75 · Raw 124–124 · The 17 playbooks, by shape · [[#Evidence r75|evidence]] for [[#^a-f95a7c02d921|a-f95a7c02d921]]
- r76 · Raw 125–125 · The 17 playbooks, by shape · [[#Evidence r76|evidence]] for [[#^a-e284e0e0f07b|a-e284e0e0f07b]]
- r77 · Raw 126–126 · The 17 playbooks, by shape · [[#Evidence r77|evidence]] for [[#^a-f36f91fa8aea|a-f36f91fa8aea]] [[#^a-5722a5573b32|a-5722a5573b32]]
- r78 · Raw 127–127 · The 17 playbooks, by shape · [[#Evidence r78|evidence]] for [[#^a-ed0514666d03|a-ed0514666d03]] [[#^a-7568597947ac|a-7568597947ac]]
- r79 · Raw 128–128 · The 17 playbooks, by shape · [[#Evidence r79|evidence]] for [[#^a-1fbfae0bad7e|a-1fbfae0bad7e]] [[#^a-0dea5bc0b488|a-0dea5bc0b488]]
- r80 · Raw 129–129 · The 17 playbooks, by shape · [[#Evidence r80|evidence]] for [[#^a-55240c7fb51b|a-55240c7fb51b]]
- r81 · Raw 130–130 · The 17 playbooks, by shape · [[#Evidence r81|evidence]] for [[#^a-2efca6820a76|a-2efca6820a76]]
- r82 · Raw 131–131 · The 17 playbooks, by shape · [[#Evidence r82|evidence]] for [[#^a-b3fa2f4ba4ce|a-b3fa2f4ba4ce]] [[#^a-27e314dc9472|a-27e314dc9472]]
- r83 · Raw 132–132 · The 17 playbooks, by shape · [[#Evidence r83|evidence]] for [[#^a-fa29ec0d9056|a-fa29ec0d9056]] [[#^a-d17dbcac92d7|a-d17dbcac92d7]]
- r84 · Raw 134–134 · The 17 playbooks, by shape · [[#Evidence r84|evidence]] for [[#^a-af6a16ac3e44|a-af6a16ac3e44]] [[#^a-0e8ba37648ba|a-0e8ba37648ba]]
- r85 · Raw 137–137 · The two first-class subagents · [[#Evidence r85|evidence]] for [[#^a-d84fbf52b716|a-d84fbf52b716]]
- r86 · Raw 138–138 · The two first-class subagents · [[#Evidence r86|evidence]] for [[#^a-0c49ad702e25|a-0c49ad702e25]]
- r87 · Raw 144–144 · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · [[#Evidence r87|evidence]] for [[#^a-ce625e051b9d|a-ce625e051b9d]]
- r88 · Raw 146–146 · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · [[#Evidence r88|evidence]] for [[#^a-e233c23f7569|a-e233c23f7569]] [[#^a-5dbb58e7802d|a-5dbb58e7802d]]
- r89 · Raw 147–147 · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · [[#Evidence r89|evidence]] for [[#^a-d140aa8fd97e|a-d140aa8fd97e]] [[#^a-db152d882207|a-db152d882207]]
- r90 · Raw 148–148 · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · [[#Evidence r90|evidence]] for [[#^a-d6718a2a73b1|a-d6718a2a73b1]] [[#^a-35ce053cf2ce|a-35ce053cf2ce]] [[#^a-b20cdcb03592|a-b20cdcb03592]]
- r91 · Raw 149–149 · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · [[#Evidence r91|evidence]] for [[#^a-ab53bd190139|a-ab53bd190139]]
- r92 · Raw 150–150 · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · [[#Evidence r92|evidence]] for [[#^a-39a2462d0989|a-39a2462d0989]]
- r93 · Raw 151–151 · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · [[#Evidence r93|evidence]] for [[#^a-9241a11eaf7b|a-9241a11eaf7b]]
- r94 · Raw 157–157 · Layer 5: The Deepest Subsystem — `statechart`, a TLA+-to-Mermaid Compiler · [[#Evidence r94|evidence]] for [[#^a-7cf1eeef40db|a-7cf1eeef40db]] [[#^a-b6443dd9dbcf|a-b6443dd9dbcf]] [[#^a-0fa54bd72de7|a-0fa54bd72de7]]
- r95 · Raw 160–160 · Why it exists · [[#Evidence r95|evidence]] for [[#^a-4c5ea360b787|a-4c5ea360b787]]
- r96 · Raw 164–164 · The pipeline, traced bottom-up through the actual source · [[#Evidence r96|evidence]] for [[#^a-b6443dd9dbcf|a-b6443dd9dbcf]] [[#^a-0073f30a5a8c|a-0073f30a5a8c]] [[#^a-2587c33afe56|a-2587c33afe56]] [[#^a-486ba65d32e6|a-486ba65d32e6]]
- r97 · Raw 165–165 · The pipeline, traced bottom-up through the actual source · [[#Evidence r97|evidence]] for [[#^a-8c54bc2a0fea|a-8c54bc2a0fea]] [[#^a-0a1aaa8cd092|a-0a1aaa8cd092]] [[#^a-486ba65d32e6|a-486ba65d32e6]] [[#^a-6a8753233895|a-6a8753233895]] [[#^a-d090bb833ea9|a-d090bb833ea9]] [[#^a-29cf24d82b2e|a-29cf24d82b2e]] [[#^a-9cd06fb2f4a4|a-9cd06fb2f4a4]] [[#^a-3d7297c7b271|a-3d7297c7b271]]
- r98 · Raw 166–166 · The pipeline, traced bottom-up through the actual source · [[#Evidence r98|evidence]] for [[#^a-740ac7cdedf9|a-740ac7cdedf9]] [[#^a-84f6a3e4f673|a-84f6a3e4f673]] [[#^a-6a8753233895|a-6a8753233895]] [[#^a-9cd06fb2f4a4|a-9cd06fb2f4a4]] [[#^a-3d7297c7b271|a-3d7297c7b271]]
- r99 · Raw 167–167 · The pipeline, traced bottom-up through the actual source · [[#Evidence r99|evidence]] for [[#^a-b1bab49d0b27|a-b1bab49d0b27]] [[#^a-8c7efdc490e1|a-8c7efdc490e1]] [[#^a-21bf669d6340|a-21bf669d6340]] [[#^a-d090bb833ea9|a-d090bb833ea9]] [[#^a-36348e539a58|a-36348e539a58]]
- r100 · Raw 168–168 · The pipeline, traced bottom-up through the actual source · [[#Evidence r100|evidence]] for [[#^a-42520051e7bd|a-42520051e7bd]] [[#^a-72cd91f360ee|a-72cd91f360ee]] [[#^a-21bf669d6340|a-21bf669d6340]] [[#^a-36348e539a58|a-36348e539a58]]
- r101 · Raw 169–169 · The pipeline, traced bottom-up through the actual source · [[#Evidence r101|evidence]] for [[#^a-42520051e7bd|a-42520051e7bd]] [[#^a-72cd91f360ee|a-72cd91f360ee]] [[#^a-21bf669d6340|a-21bf669d6340]] [[#^a-b7c41d338217|a-b7c41d338217]] [[#^a-36348e539a58|a-36348e539a58]]
- r102 · Raw 170–170 · The pipeline, traced bottom-up through the actual source · [[#Evidence r102|evidence]] for [[#^a-030fb3864914|a-030fb3864914]] [[#^a-f75787c1aa52|a-f75787c1aa52]] [[#^a-b7c41d338217|a-b7c41d338217]] [[#^a-88420c79ae3b|a-88420c79ae3b]] [[#^a-794afe392087|a-794afe392087]]
- r103 · Raw 171–171 · The pipeline, traced bottom-up through the actual source · [[#Evidence r103|evidence]] for [[#^a-1272bf4bb65c|a-1272bf4bb65c]] [[#^a-4306b260d93d|a-4306b260d93d]] [[#^a-d875883babd0|a-d875883babd0]]
- r104 · Raw 172–172 · The pipeline, traced bottom-up through the actual source · [[#Evidence r104|evidence]] for [[#^a-0061ff0595ab|a-0061ff0595ab]] [[#^a-646921ff5e5d|a-646921ff5e5d]] [[#^a-d875883babd0|a-d875883babd0]] [[#^a-88420c79ae3b|a-88420c79ae3b]] [[#^a-30a9b7f0a15e|a-30a9b7f0a15e]]
- r105 · Raw 173–173 · The pipeline, traced bottom-up through the actual source · [[#Evidence r105|evidence]] for [[#^a-d46fdc597de9|a-d46fdc597de9]] [[#^a-4178f918eb00|a-4178f918eb00]] [[#^a-da504e05f9a5|a-da504e05f9a5]] [[#^a-30a9b7f0a15e|a-30a9b7f0a15e]] [[#^a-b9aee2af1eb1|a-b9aee2af1eb1]] [[#^a-5e7d03e86892|a-5e7d03e86892]] [[#^a-e8335d33fa08|a-e8335d33fa08]]
- r106 · Raw 174–174 · The pipeline, traced bottom-up through the actual source · [[#Evidence r106|evidence]] for [[#^a-c326b23b34ec|a-c326b23b34ec]] [[#^a-f5adfa45f38e|a-f5adfa45f38e]] [[#^a-547bc635ac17|a-547bc635ac17]] [[#^a-5e7d03e86892|a-5e7d03e86892]] [[#^a-e8335d33fa08|a-e8335d33fa08]]
- r107 · Raw 175–175 · The pipeline, traced bottom-up through the actual source · [[#Evidence r107|evidence]] for [[#^a-ae12d96ef592|a-ae12d96ef592]] [[#^a-8ec9303ddb8c|a-8ec9303ddb8c]] [[#^a-547bc635ac17|a-547bc635ac17]] [[#^a-84d48905997f|a-84d48905997f]]
- r108 · Raw 176–176 · The pipeline, traced bottom-up through the actual source · [[#Evidence r108|evidence]] for [[#^a-b6443dd9dbcf|a-b6443dd9dbcf]] [[#^a-b4a576e7b2c4|a-b4a576e7b2c4]] [[#^a-a250254c8b8e|a-a250254c8b8e]] [[#^a-84d48905997f|a-84d48905997f]] [[#^a-916c50651e7f|a-916c50651e7f]]
- r109 · Raw 177–177 · The pipeline, traced bottom-up through the actual source · [[#Evidence r109|evidence]] for [[#^a-ceca0eb5a12b|a-ceca0eb5a12b]] [[#^a-446d8239a107|a-446d8239a107]] [[#^a-916c50651e7f|a-916c50651e7f]]
- r110 · Raw 178–178 · The pipeline, traced bottom-up through the actual source · [[#Evidence r110|evidence]] for [[#^a-b9826d5552e0|a-b9826d5552e0]] [[#^a-0c7f6c304908|a-0c7f6c304908]] [[#^a-4c6637dca62f|a-4c6637dca62f]]
- r111 · Raw 180–180 · The pipeline, traced bottom-up through the actual source · [[#Evidence r111|evidence]] for [[#^a-7cf1eeef40db|a-7cf1eeef40db]]
- r112 · Raw 186–186 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r112|evidence]] for [[#^a-93311bf610fa|a-93311bf610fa]] [[#^a-d27014a11c7a|a-d27014a11c7a]] [[#^a-735d5697346d|a-735d5697346d]] [[#^a-53afcb0e40fa|a-53afcb0e40fa]] [[#^a-384b36c07a6d|a-384b36c07a6d]] [[#^a-f8b24df60d04|a-f8b24df60d04]] [[#^a-09e1494577cb|a-09e1494577cb]] [[#^a-ff634bdd70af|a-ff634bdd70af]] [[#^a-1df1c53258dc|a-1df1c53258dc]] [[#^a-7efc390aab76|a-7efc390aab76]] [[#^a-2dc6265b30dd|a-2dc6265b30dd]] [[#^a-25cef0a310fe|a-25cef0a310fe]] [[#^a-62b60eecbf97|a-62b60eecbf97]] [[#^a-b41e63861996|a-b41e63861996]] [[#^a-5c9d975dc647|a-5c9d975dc647]] [[#^a-0083bf6dcf90|a-0083bf6dcf90]]
- r113 · Raw 188–188 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r113|evidence]] for [[#^a-d957273b3b1c|a-d957273b3b1c]]
- r114 · Raw 189–189 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r114|evidence]] for [[#^a-4c0cace21697|a-4c0cace21697]] [[#^a-1df1c53258dc|a-1df1c53258dc]] [[#^a-7efc390aab76|a-7efc390aab76]] [[#^a-2dc6265b30dd|a-2dc6265b30dd]] [[#^a-25cef0a310fe|a-25cef0a310fe]] [[#^a-62b60eecbf97|a-62b60eecbf97]] [[#^a-b41e63861996|a-b41e63861996]]
- r115 · Raw 190–190 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r115|evidence]] for [[#^a-f2206fc6367e|a-f2206fc6367e]] [[#^a-53afcb0e40fa|a-53afcb0e40fa]] [[#^a-384b36c07a6d|a-384b36c07a6d]] [[#^a-f8b24df60d04|a-f8b24df60d04]] [[#^a-09e1494577cb|a-09e1494577cb]] [[#^a-ff634bdd70af|a-ff634bdd70af]] [[#^a-480613b0245a|a-480613b0245a]]
- r116 · Raw 191–191 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r116|evidence]] for [[#^a-bd87616f3de9|a-bd87616f3de9]]
- r117 · Raw 192–192 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r117|evidence]] for [[#^a-66890840e0b1|a-66890840e0b1]] [[#^a-53afcb0e40fa|a-53afcb0e40fa]] [[#^a-384b36c07a6d|a-384b36c07a6d]] [[#^a-f8b24df60d04|a-f8b24df60d04]] [[#^a-09e1494577cb|a-09e1494577cb]] [[#^a-ff634bdd70af|a-ff634bdd70af]] [[#^a-c6134d9d6b0a|a-c6134d9d6b0a]] [[#^a-ca3569d76bc6|a-ca3569d76bc6]]
- r118 · Raw 193–193 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r118|evidence]] for [[#^a-31035e9da19e|a-31035e9da19e]] [[#^a-53afcb0e40fa|a-53afcb0e40fa]] [[#^a-384b36c07a6d|a-384b36c07a6d]] [[#^a-f8b24df60d04|a-f8b24df60d04]] [[#^a-09e1494577cb|a-09e1494577cb]] [[#^a-ff634bdd70af|a-ff634bdd70af]] [[#^a-480613b0245a|a-480613b0245a]] [[#^a-c6134d9d6b0a|a-c6134d9d6b0a]] [[#^a-024642f34f7b|a-024642f34f7b]]
- r119 · Raw 194–194 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r119|evidence]] for [[#^a-04976d293912|a-04976d293912]] [[#^a-53afcb0e40fa|a-53afcb0e40fa]] [[#^a-384b36c07a6d|a-384b36c07a6d]] [[#^a-f8b24df60d04|a-f8b24df60d04]] [[#^a-09e1494577cb|a-09e1494577cb]] [[#^a-ff634bdd70af|a-ff634bdd70af]] [[#^a-c6134d9d6b0a|a-c6134d9d6b0a]]
- r120 · Raw 195–195 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r120|evidence]] for [[#^a-ea3d89d5b855|a-ea3d89d5b855]] [[#^a-1df1c53258dc|a-1df1c53258dc]] [[#^a-7efc390aab76|a-7efc390aab76]] [[#^a-2dc6265b30dd|a-2dc6265b30dd]] [[#^a-25cef0a310fe|a-25cef0a310fe]] [[#^a-62b60eecbf97|a-62b60eecbf97]] [[#^a-0cf63222edc5|a-0cf63222edc5]] [[#^a-5c9d975dc647|a-5c9d975dc647]] [[#^a-c23646063a25|a-c23646063a25]]
- r121 · Raw 197–197 · Layer 6: Applying the Whole Stack Unattended — `benny` · [[#Evidence r121|evidence]] for [[#^a-93311bf610fa|a-93311bf610fa]] [[#^a-d957273b3b1c|a-d957273b3b1c]]
- r122 · Raw 203–203 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · navigation · Reading sequence, section introduction, topic and companion links.
- r123 · Raw 205–205 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r123|evidence]] for [[#^a-d957273b3b1c|a-d957273b3b1c]]
- r124 · Raw 206–206 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r124|evidence]] for [[#^a-a283a8522d96|a-a283a8522d96]]
- r125 · Raw 207–207 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r125|evidence]] for [[#^a-b3fa2f4ba4ce|a-b3fa2f4ba4ce]] [[#^a-27e314dc9472|a-27e314dc9472]]
- r126 · Raw 208–208 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r126|evidence]] for [[#^a-5ecc2403bccf|a-5ecc2403bccf]]
- r127 · Raw 210–210 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · metadata · Vault classification and repository link.
- r128 · Raw 212–212 · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · [[#Evidence r128|evidence]] for [[#^a-c200ec71fafc|a-c200ec71fafc]] [[#^a-71b9b6652f3e|a-71b9b6652f3e]] [[#^a-c812c71d26dd|a-c812c71d26dd]] [[#^a-7cf1eeef40db|a-7cf1eeef40db]] [[#^a-93311bf610fa|a-93311bf610fa]]
- s01 · Structured 16–16 · Overview · [[#Evidence s01|evidence]] for [[#^a-f490a9f854ce|a-f490a9f854ce]] [[#^a-71b9b6652f3e|a-71b9b6652f3e]]
- s02 · Structured 20–20 · Central claim · [[#Evidence s02|evidence]] for [[#^a-d957273b3b1c|a-d957273b3b1c]]
- s03 · Structured 24–24 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-c200ec71fafc|a-c200ec71fafc]] [[#^a-b3fa2f4ba4ce|a-b3fa2f4ba4ce]]
- s04 · Structured 25–25 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-c812c71d26dd|a-c812c71d26dd]] [[#^a-1730eb215d4f|a-1730eb215d4f]] [[#^a-b8790506c077|a-b8790506c077]] [[#^a-a653e1f984a7|a-a653e1f984a7]]
- s05 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-7cf1eeef40db|a-7cf1eeef40db]] [[#^a-b6443dd9dbcf|a-b6443dd9dbcf]]
- s06 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-ce625e051b9d|a-ce625e051b9d]] [[#^a-93311bf610fa|a-93311bf610fa]]
- s07 · Structured 31–31 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-b9826d5552e0|a-b9826d5552e0]]
- s08 · Structured 32–32 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-d957273b3b1c|a-d957273b3b1c]]
- s09 · Structured 36–36 · Practical implications · [[#Evidence s09|evidence]] for [[#^a-e3326b382b96|a-e3326b382b96]] [[#^a-8f18fce8e1d2|a-8f18fce8e1d2]]
- s10 · Structured 40–40 · Limitations and open questions · [[#Evidence s10|evidence]] for [[#^a-f490a9f854ce|a-f490a9f854ce]]
- s11 · Structured 44–44 · Knowledge graph · navigation · Reading sequence, section introduction, topic and companion links.
- s12 · Structured 45–45 · Knowledge graph · navigation · Reading sequence, section introduction, topic and companion links.
- s13 · Structured 46–46 · Knowledge graph · navigation · Reading sequence, section introduction, topic and companion links.
- s14 · Structured 48–48 · Knowledge graph · navigation · Reading sequence, section introduction, topic and companion links.

### Evidence r02

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Opening · lines 3–3

> Here is a ground-up architecture analysis of **Pstack** (`[https://github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)`), the open-source Cursor/Claude Code plugin authored by **Lauren Tan** ("Poteto" — principal engineer at SpaceX, technical staff at Cursor, React core team member). Unlike the rest of this repository's notes, this is not a summary of a talk or article but a direct reading of the source: every `SKILL.md`, every reference file, every script, the full `poteto-mode` orchestrator and its 17 playbooks, the `watch-pr` TypeScript CLI, the complete `statechart` TLA+-to-Mermaid compiler pipeline, and the dormant `benny` Slack automation pack (554 files total, MIT-licensed, version 0.15.48 at the time of reading). The ~300 near-duplicate TLA+ regression-test fixtures under `statechart/scripts/test/corpus/` and the `.test.ts` unit test files were sampled rather than read exhaustively, since they are golden-output snapshots of behavior already fully specified in the source files that *were* read in full; everything else was read file by file. Citations below are repo-relative file paths, since this is a codebase rather than a talk or article.

### Evidence r04

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 0: The Physical Unit — What a "Skill" Actually Is · lines 13–13

> Before any concept, the format. Every skill in Pstack is a directory under `skills/<name>/` containing at minimum a `SKILL.md` with YAML frontmatter (`name`, `description`, and almost universally `disable-model-invocation: true`) followed by a Markdown body, plus optional `references/` (longer prose the skill links to but doesn't inline), `scripts/` (executable code the skill shells out to), and `playbooks/` (only for `poteto-mode`) (`skills/*/SKILL.md` throughout; `plugin.json`, `.cursor-plugin/plugin.json`).

### Evidence r05

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 0: The Physical Unit — What a "Skill" Actually Is · lines 15–15

> - **`disable-model-invocation: true` is load-bearing, not incidental.** Nearly every skill sets this flag, meaning the model cannot trigger the skill on its own judgment from its description alone — it only loads when a human types the slash command, or when another skill (chiefly `poteto-mode`) explicitly invokes it. This is a deliberate inversion of the more common pattern (where skills auto-trigger from a matched description): Pstack treats most of its ~40 skills as a **library poteto-mode calls**, not as independent agents competing to activate on ambiguous signals. The exceptions prove the rule: `setup-pstack` has no `disable-model-invocation` line at all, because it's explicitly meant to be the one skill that *can* load from the user's own words during onboarding (`skills/poteto-help/SKILL.md`: "Only `/setup-pstack` loads from the user's words").

### Evidence r06

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 0: The Physical Unit — What a "Skill" Actually Is · lines 16–16

> - **Frontmatter `description` doubles as a routing index, even when invocation is disabled.** Because `poteto-help` and `poteto-mode` both need to map a user's plain-English intent to the right skill, every description is written as a trigger condition ("Use for X, Y, or Z") rather than a pure summary — the description *is* the dispatch table (`skills/poteto-help/SKILL.md`, the "Pick a skill" table cross-referencing every skill's description).

### Evidence r07

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 0: The Physical Unit — What a "Skill" Actually Is · lines 17–17

> - **Scripts are isolated, not inlined.** Any skill with executable logic (`show-me-your-work/scripts/log.sh`, `statechart/scripts/*.ts`, `poteto-mode/scripts/*`) keeps that logic in versioned files the skill's prose merely references by relative path — never pastes inline. This is `principle-build-the-lever` (below) applied to the skills themselves: a script is "the artifact a reviewer can rerun," and keeping it as a real file means it has its own diff history, can have its own tests, and can be audited independently of the prose that invokes it.

### Evidence r08

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 0: The Physical Unit — What a "Skill" Actually Is · lines 19–19

> This single structural choice — skills as an invokable library, not autonomous triggers — is the seed every higher layer builds on.

### Evidence r09

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 25–25

> Beneath every workflow skill sits a layer of 24 **principle skills** (`skills/principle-*/SKILL.md`), each one a single named rule, almost always under 15 lines, with no workflow of its own. `poteto-mode` inlines a compressed index of all 24 directly in its own `SKILL.md` and re-reads that index "at task start" (`skills/poteto-mode/SKILL.md`, "## Principles"), and every other skill that needs a principle references it **by name as a link**, never by re-explaining it (e.g., `skills/correct/SKILL.md` citing "the **principle-fix-root-causes** and **principle-redesign-from-first-principles** skills"). This is the system's core DRY mechanism: write a rule once, as a standalone file, and let every consumer point at it.

### Evidence r10

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 27–27

> The 24 are grouped into four families by what kind of decision they govern:

### Evidence r11

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 29–29

> **Core (10) — how much to build, and when to rethink the shape:**

### Evidence r12

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 30–30

> - `laziness-protocol`: bias toward deletion and the smallest diff that solves the problem (`skills/principle-laziness-protocol/SKILL.md`).

### Evidence r13

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 31–31

> - `foundational-thinking`: get the data shape right before writing logic; ask what happens if a concurrent actor mutates shared state (`skills/principle-foundational-thinking/SKILL.md`).

### Evidence r14

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 32–32

> - `redesign-from-first-principles`: integrate a new requirement as if it had been foundational from day one, not bolted on (`skills/principle-redesign-from-first-principles/SKILL.md`).

### Evidence r15

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 33–33

> - `attack-the-premise`: when two or more fixes sharing one assumption have failed the same gate, write the assumption down and test *it* directly before writing a third fix (`skills/principle-attack-the-premise/SKILL.md`).

### Evidence r16

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 34–34

> - `subtract-before-you-add`: remove dead weight before building on top of it (`skills/principle-subtract-before-you-add/SKILL.md`).

### Evidence r17

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 35–35

> - `minimize-reader-load`: count the layers between a question and its answer and the hidden state a reader must hold in their head; collapse one-caller wrappers (`skills/principle-minimize-reader-load/SKILL.md`).

### Evidence r18

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 36–36

> - `outcome-oriented-execution`: for planned migrations with explicit phase boundaries, converge on the target architecture rather than preserving every intermediate state as stable (`skills/principle-outcome-oriented-execution/SKILL.md`).

### Evidence r19

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 37–37

> - `experience-first`: choose user delight over implementation convenience; ship fewer, more polished features (`skills/principle-experience-first/SKILL.md`).

### Evidence r20

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 38–38

> - `exhaust-the-design-space`: build 2–3 competing prototypes before committing to a novel decision (`skills/principle-exhaust-the-design-space/SKILL.md` — notably the thinnest file in the entire repo, a single sentence; its substance lives in the `arena` skill it feeds).

### Evidence r21

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 39–39

> - `build-the-lever`: for any non-trivial work, build the tool that does it or proves it, rather than doing it by hand — "the tool is the artifact a reviewer can rerun" (`skills/principle-build-the-lever/SKILL.md`).

### Evidence r22

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 41–41

> **Architecture (6) — where state, validation, and compatibility live:**

### Evidence r23

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 42–42

> - `model-the-domain`: encode the domain in a data structure (state machine, discriminated union, registry) instead of scattered conditionals; the tell that you skipped this is a growing if/else chain or a second boolean that must stay in sync with the first (`skills/principle-model-the-domain/SKILL.md`).

### Evidence r24

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 43–43

> - `boundary-discipline`: concentrate validation at system boundaries (CLI args, network, external APIs); trust internal types completely inside (`skills/principle-boundary-discipline/SKILL.md`).

### Evidence r25

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 44–44

> - `type-system-discipline`: make illegal states unrepresentable, brand semantic primitives, parse external data at the boundary (`skills/principle-type-system-discipline/SKILL.md`).

### Evidence r26

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 45–45

> - `make-operations-idempotent`: every state-changing operation must converge to the same end state regardless of how many times it ran or where a prior run crashed (`skills/principle-make-operations-idempotent/SKILL.md`).

### Evidence r27

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 46–46

> - `migrate-callers-then-delete-legacy-apis`: migrate every caller and delete the old API in the same wave, not behind a compatibility shim (`skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md`).

### Evidence r28

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 47–47

> - `separate-before-serializing-shared-state`: when concurrent actors might write the same file/branch/key, default to giving each its own, and reach for a lock only when one shared writer is a real invariant (`skills/principle-separate-before-serializing-shared-state/SKILL.md`).

### Evidence r29

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 49–49

> **Verification (5) — what counts as proof:**

### Evidence r30

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 50–50

> - `prove-it-works`: verify the real artifact (run the feature, read the actual stored value) — "it compiles" or a self-report never counts (`skills/principle-prove-it-works/SKILL.md`).

### Evidence r31

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 51–51

> - `fix-root-causes`: trace a symptom to the first place the system did something wrong; a guard is only a fix if the state it handles is legitimate (`skills/principle-fix-root-causes/SKILL.md`).

### Evidence r32

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 52–52

> - `sequence-verifiable-units`: break multi-step work into units that each end in a checkable state, verifying each before the next rather than batching checks at the end (`skills/principle-sequence-verifiable-units/SKILL.md`).

### Evidence r33

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 53–53

> - `test-behavior-not-implementation`: a test must fail when user-observable behavior breaks and keep passing when only internals change — judged against two imagined edits (`skills/principle-test-behavior-not-implementation/SKILL.md`).

### Evidence r34

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 54–54

> - `explain-the-number`: before trusting a measured number, name what limits it and rule out that it measured something else (`skills/principle-explain-the-number/SKILL.md`) — this is the principle that the `benchmark-checklist` skill operationalizes into seven concrete questions (below).

### Evidence r35

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 56–56

> **Delegation (2) — keeping parallel/async work sane:**

### Evidence r36

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 57–57

> - `guard-the-context-window`: route bulk reading to subagents; keep only distilled findings in the main thread (`skills/principle-guard-the-context-window/SKILL.md`).

### Evidence r37

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 58–58

> - `never-block-on-the-human`: for reversible work, proceed and present the result rather than asking "should I do X?" — reserve confirmation for truly irreversible actions (`skills/principle-never-block-on-the-human/SKILL.md`).

### Evidence r38

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 60–60

> **Meta (1) — how the system improves itself:**

### Evidence r39

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 1: The Atomic Layer — 24 Principles · lines 61–61

> - `encode-lessons-in-structure`: when you catch yourself repeating an instruction, encode it as a lint/type/runtime-check/script instead of adding more prose (`skills/principle-encode-lessons-in-structure/SKILL.md`). This single principle is the hinge the entire "harness over prose" philosophy (Layer 6) turns on.

### Evidence r40

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 2: The Verb Layer — Skills Built Directly on Principles · lines 67–67

> Above the principles sits a layer of ~32 "verb" skills — one action each, composed from one or more principles. They cluster into five functional families.

### Evidence r41

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2a. Investigation primitives (read-only, build a mental model before touching code) · lines 70–70

> - `how` spawns one read-only subagent to explain "how does X work" at the level of a senior engineer onboarding onto the subsystem (`skills/how/SKILL.md`).

### Evidence r42

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2a. Investigation primitives (read-only, build a mental model before touching code) · lines 71–71

> - `why` answers from the *record*, not the code — commits and PR discussions, with the agent's own inferences explicitly marked as inferences and a statement of what the record simply doesn't answer (`skills/why/SKILL.md`). The how/why split is explicit: "`how` explains what the code does. `why` explains why it's shaped that way" (`skills/poteto-help/SKILL.md`).

### Evidence r43

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2a. Investigation primitives (read-only, build a mental model before touching code) · lines 72–72

> - `teach` runs `how` and `why` in parallel and weaves their findings into one plain explanation built up "diagram by diagram" — one new element added per redraw rather than one dense all-at-once diagram (`skills/teach/SKILL.md`).

### Evidence r44

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2a. Investigation primitives (read-only, build a mental model before touching code) · lines 73–73

> - `recall` rebuilds a user's own recent working context by fanning out parallel subagents across their own chat transcripts, cross-checked against the "shared record" (tickets, incidents, prior fixes) (`skills/recall/SKILL.md`).

### Evidence r45

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2a. Investigation primitives (read-only, build a mental model before touching code) · lines 74–74

> - `blast-radius` finds what a small-looking change could break *outside* the diff — and explicitly refuses to trust its own writeup, instead ranking every safety claim on a 5-step "how sure are you" ladder from "you said so" (worthless) up to "you reproduced it in the running app" (`skills/blast-radius/SKILL.md`).

### Evidence r46

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · lines 77–77

> - `arena` runs N parallel candidate attempts at **the same brief**, each in its own worktree, then has a cross-judge from a *different model vendor* than the parent score them against a rubric defined before any candidate starts, picks a base, and manually **grafts** 1–2 good ideas from the losers into it rather than averaging or pasting mechanically (`skills/arena/SKILL.md`). The vendor-diversity rule is explicit and mechanical: "Fable counts as Claude for that check, so use the first entry from another vendor."

### Evidence r47

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · lines 78–78

> - `swarm` is `arena`'s sibling for coverage, not design: N workers each take an independent slice or race arm, report `PASS`/`ISSUES`/`BLOCKED`, and get aggregated into one report — no base-picking, no grafting (`skills/swarm/SKILL.md`). The repo is careful to keep these two mental models distinct everywhere they're mentioned.

### Evidence r48

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · lines 79–79

> - `interrogate` spawns adversarial reviewers (reusing `arena`'s fan-out machinery) whose only job is to **break** a diff or design, with a finding kept only if a rerun of the exact command the adversary ran proves it breaks the stated intent — findings a rerun can't reproduce are discarded, and the report explicitly lists what was dropped and why (`skills/interrogate/SKILL.md`).

### Evidence r49

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2b. Multi-model synthesis primitives (the system's most distinctive idea) · lines 80–80

> - `eval` (a `poteto-mode` playbook, not a standalone skill) applies the same blind-judging discipline to testing a *skill change itself*: candidates never see the words "eval," "test," or "candidate," never know rival candidates exist, and chain-following is graded from which files a candidate actually opened (read from its real transcript), never from its own self-report (`skills/poteto-mode/playbooks/eval.md`).

### Evidence r50

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2c. Writing-discipline primitives · lines 83–83

> - `unslop` is a numbered catalog of 20+ specific AI writing tells to strip (banned words like "delve"/"crucial"/"testament," banned structures like "not just X but Y," a ban on abstract metaphor nouns including, pointedly, "harness" and "scaffolding" themselves) (`skills/unslop/SKILL.md`).

### Evidence r51

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2c. Writing-discipline primitives · lines 84–84

> - `no-comments` spawns a dedicated adversarial subagent, **Comment Sicko** (`agents/comment-sicko.md`), whose entire persona is "I hate comments" — it deletes essentially all of them except license headers, doc comments on public APIs, and genuinely external-dependency surprises, and specifically flags any `// do not remove` or `IMPORTANT` comment as either provably justified (traced via `/why`) or deleted outright, since "a long justification without a proven keep-list exception is a confession."

### Evidence r52

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2c. Writing-discipline primitives · lines 85–85

> - `technical-writing` layers four named external style systems (Diátaxis structure, Google developer style, Simplified Technical English rules, Global English syntax) into one checklist, explicitly deferring the slop-catalog itself to `unslop` rather than duplicating it (`skills/technical-writing/SKILL.md`).

### Evidence r53

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2c. Writing-discipline primitives · lines 86–86

> - `bro` and `ketchup`/`ketchup-video` are user-facing communication skills: `bro` restates the last message in plain human language (`skills/bro/SKILL.md`); `ketchup` catches a user up on a chat since their last message with a strict word-budget-by-item-count formula and a hard rule that a Markdown table never counts as a "visual" (`skills/ketchup/SKILL.md`); `ketchup-video` renders the same catch-up as a subtitled slide video with a word-count-derived minimum hold time per slide (`skills/ketchup-video/SKILL.md`).

### Evidence r54

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2d. Verification-generator primitives (the system's deepest investment) · lines 89–89

> - `tdd` writes the smallest failing regression test before a bug fix, but explicitly refuses to force a test "through brittle mocks" when a real command/repro is stronger evidence (`skills/tdd/SKILL.md`).

### Evidence r55

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2d. Verification-generator primitives (the system's deepest investment) · lines 90–90

> - `benchmark-checklist` operationalizes `explain-the-number` into seven concrete, evidence-demanding questions (why not double, was it tuned, did it break a physical limit, did it error, does it reproduce across alternating runs, does it matter end-to-end, did the work even happen inside the timed region) (`skills/benchmark-checklist/SKILL.md`).

### Evidence r56

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2d. Verification-generator primitives (the system's deepest investment) · lines 91–91

> - `create-verification-skill` **interviews the repository, not the user** — it determines the app's surface, run command, and drivable interaction method by reading the codebase, then generates a project-local skill with Launch/Doctor/Drive/Evidence/Cleanup sections plus a per-feature map, and — critically — proves its own generated output once on a scratch change before handing it over: "A generated skill that was never executed is a draft, not a deliverable" (`skills/create-verification-skill/SKILL.md`).

### Evidence r57

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2d. Verification-generator primitives (the system's deepest investment) · lines 92–92

> - `maintain-verification-skill` is the upkeep loop for the above: parallel read-only source auditors per feature, then one mandatory live pass, ending in exactly one of `clean`/`changed`/`blocked` (`skills/maintain-verification-skill/SKILL.md`).

### Evidence r58

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2d. Verification-generator primitives (the system's deepest investment) · lines 93–93

> - `create-formal-verification-skill` and `maintain-formal-verification-skill` go a level deeper — past what tests can reach into formally modeled properties (concurrency, retries, state machines) — choosing the cheapest adequate tool (model checker, SMT verifier, proof) and proving the generated skill *can fail* on a deliberately broken variant before handing it off, because "a check you have never seen fail proves nothing" (`skills/create-formal-verification-skill/SKILL.md`, `skills/maintain-formal-verification-skill/SKILL.md`).

### Evidence r59

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2d. Verification-generator primitives (the system's deepest investment) · lines 94–94

> - `statechart` is the terminal node of this chain and gets its own full treatment in Layer 5, below.

### Evidence r60

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 97–97

> - `automate-me` mines a user's own recent transcripts (scoped strictly to the active workspace's transcript directory, never crossing into other projects) to draft a personal `<name>-mode` skill, with a structured `AskQuestion` flow rather than a blank "describe your style" prompt, explicitly warning against overfitting to one conversation (`skills/automate-me/SKILL.md`).

### Evidence r61

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 98–98

> - `reflect` mines the *current* transcript for durable lessons and routes each to a proposed edit on an *existing* skill, sorted into Accepted/Rejected/Backlog, never editing without approval (`skills/reflect/SKILL.md`).

### Evidence r62

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 99–99

> - `correct` treats a whole repository as the object of improvement: it mines commits, reverts, and review comments for repeated mistake classes, then fixes each at the *highest* enforcement level that works — architecture first, then types, then a lint whose error names the fix, then a test, prose last — and keeps a living table pairing every rule with what mechanically enforces it (`skills/correct/SKILL.md`).

### Evidence r63

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 100–100

> - `setup-pstack` writes a single always-applied rule file mapping each "role" (code, judgment, review-panel seats) to a specific model + reasoning effort, with careful migration logic for detecting and replacing stale defaults across plugin versions without clobbering a user's deliberate overrides (`skills/setup-pstack/SKILL.md`).

### Evidence r64

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 101–101

> - `figure-it-out` is the escape valve for anything the other 21 playbooks don't fit: it designs a brand-new, scaled-rigor playbook on the spot, running a Frame → Design → Run-the-loop → Audit-trail → Verify cycle (`skills/figure-it-out/SKILL.md`).

### Evidence r65

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 102–102

> - `show-me-your-work` is the audit-trail primitive every long-running playbook routes through: a single append-only TSV (ts/phase/decision/why/evidence/result), with a shell helper (`scripts/log.sh`) that defensively neutralizes spreadsheet-formula-injection characters (`=`, `+`, `-`, `@`) in any logged cell — because the log's own author anticipated it being opened in a spreadsheet by a human reviewer, and a PR title or filename is attacker-adjacent text (`skills/show-me-your-work/SKILL.md`, `skills/show-me-your-work/scripts/log.sh`).

### Evidence r66

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 103–103

> - `sharpen` and `reframe` operate one level above a task prompt itself: `sharpen` asks what a top professional would do that wasn't asked for and rewrites the prompt to request exactly that, without doing the task (`skills/sharpen/SKILL.md`); `reframe` teaches the user the *expert vocabulary* for what they're building, including terms borrowed from neighboring fields, with every cited analogy's link actually opened and verified before being kept (`skills/reframe/SKILL.md`).

### Evidence r67

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 104–104

> - `poteto-help` is the system's own documentation front-end — a routing table over every other skill/playbook/principle, with an explicit refusal to do the actual work: "a pstack run spends real tokens, so let them send the prompt" (`skills/poteto-help/SKILL.md`).

### Evidence r68

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · 2e. Meta / self-improvement primitives · lines 105–105

> - `make-bot-ui` is the one skill entirely about a different product surface (Grok Bot webhooks) — notable mainly for its security discipline: a webhook sender key is requested via a dedicated `secret-request` card, is handled by a local server bound to `0.0.0.0` (not `127.0.0.1`, so a Tailscale peer can reach it) rather than the browser, and the agent is explicitly told it "does not see the sender key in the wake" (`skills/make-bot-ui/SKILL.md`).

### Evidence r69

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 3: The Orchestration Layer — `poteto-mode` · lines 111–111

> `poteto-mode` (`skills/poteto-mode/SKILL.md`, 111 lines) is the single entry point almost everyone is meant to use ("just use `/poteto-mode`" — `README.md`). Structurally it is thin: it inlines the 24-principle index (Layer 1), a short "Non-negotiables" cross-reference table routing specific triggers to specific skills ("Code → name the data shape first. Across a function boundary → **architect**. Fan-out → **swarm**. Bakeoff → **arena**."), a model-routing policy (below), an autonomy policy, and a list of 22 playbook names. All the actual step-by-step logic lives in 17 separate playbook files under `skills/poteto-mode/playbooks/*.md` (the README's doc counts 22; 17 are present as files, with the remainder — session-pickup-adjacent variants and the always-appended "Opening a PR" — folded in or referenced).

### Evidence r70

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The worker contract (`skills/poteto-mode/worker.md`) · lines 114–114

> Every subagent `poteto-mode` spawns is first told, verbatim, to read a tiny 11-line contract before anything else: the bar stated in its kickoff is the *whole* bar (no extra gates invented mid-task), it should never call a tool that shows a human a confirmation dialog, it should stop only for deploys/data deletion/force-pushes/external messages, and every PR it opens must be ready-for-review (never draft) with a strict `## Why / ## What changed / ## Scope / ## Tradeoffs / ## Blast Radius / ## Verification` body capped at 40 lines. This is the single file that makes "never block on the human" (Layer 1) operational for every delegate, regardless of which playbook spawned it.

### Evidence r71

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Model routing as policy-as-data · lines 117–117

> Rather than hard-coding a model per task type, every role reads from `~/.cursor/rules/pstack-models.mdc` (written by `setup-pstack`), with explicit fallback chains, a documented migration path across plugin versions (old Gemini slugs, old "unlimited" budgets, retired roles), and a strict rule that **Fable 5.2 only runs outside a review panel when the user names it, or after two Opus runs of the same brief have already failed** — "Difficulty alone never qualifies" (`skills/poteto-mode/SKILL.md`, "## Subagents"). The default split: code/prose/judgment at `claude-opus-5-5-xhigh-fast`; trivial mechanical edits one tier down; diverse panels (arena/interrogate) spread across Fable, Opus, and Gemini specifically to get genuine cross-vendor disagreement.

### Evidence r72

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 120–120

> Reading all 17 in full surfaces a clear taxonomy, not a flat list:

### Evidence r73

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 122–122

> - **Read-only diagnosis** (produce a cited explanation, never a code change): `investigation`, `runtime-forensics` (instrument the *live* process), `trace-forensics` (read an *already-captured* artifact — explicitly distinguished from runtime-forensics by whether the data already exists or must be generated).

### Evidence r74

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 123–123

> - **Standard build loops**, each pinning a different invariant before code moves: `bug-fix` (pins a *reproduction* first — "every shipped line traces to runtime evidence"), `feature` (pins the *data shape*, with a mandatory parallelization checkpoint written as four todo items even when a dimension is `n/a`), `refactoring` (pins *behavior* via a characterization test before any structure moves — explicitly distinct from `feature`, which changes behavior, and `bug-fix`, which corrects it), `perf-issue` (pins a *measured baseline*, applying seven "performance mantras" cheapest-first: don't do it, do it once, do it less, do it later, do it when they're not looking, do it concurrently, do it cheaper).

### Evidence r75

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 124–124

> - **Sustained optimization**: `hillclimb` — the one playbook built around a frozen, pre-validated measurement harness and a strict one-row-per-attempt decision log, explicitly warning against "creative goal reinterpretation" over long unattended runs.

### Evidence r76

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 125–125

> - **Design-before-code**: `prototype` — the single playbook where the Laziness Protocol *inverts*: "speed over polish, code quality does not matter, no planning," because the entire point is answering a design question as cheaply as possible, then handing the chosen direction back to `feature`.

### Evidence r77

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 126–126

> - **Pixel-exact migration**: `visual-parity` — baseline-first, explicit anti-shortcut clauses forbidding the agent from editing its own baseline harness to make a diff pass.

### Evidence r78

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 127–127

> - **Meta-authoring**: `authoring-a-skill` (routes through Cursor's built-in `create-skill`, "when in doubt, delete") and `eval` (described in Layer 2 above).

### Evidence r79

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 128–128

> - **PR lifecycle, strictly separated by what they're allowed to do**: `babysit` declares an explicit mode (`drive`/`threads-only`/`check`) and processes blockers in a fixed order — conflicts, then review threads, then CI — and is explicitly forbidden from ever merging, even when everything is green; `shipping` is the only playbook that *does* merge, and only after an independent verifier (never the PR's own author) proves each PR live, landing bottom-up through a stack and stopping at the first unverified PR; `opening-a-pr` is appended to the end of every other playbook, standardizing commit shape and PR body.

### Evidence r80

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 129–129

> - **Unattended/long-horizon**: `autonomous-run` (drives one task to a stated predicate, discarding rather than accumulating unhelpful changes), `autopilot-full` (runs an entire *queue* of independent PRs to merged, with one owner agent per PR and a swarm of fresh verifiers who never authored the code they're checking — explicit patch-id tracking so a rebase that changes nothing meaningful doesn't force a full re-verify), `autopilot-stack` (the same machinery minus the merge step, handing verified-but-unmerged PRs back to a human).

### Evidence r81

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 130–130

> - **Session continuity**: `session-pickup` (treats a prior agent's decision log as *authoritative input*, not something to re-derive — "a 'let me verify from scratch' pass means you're treating the trail as untrustworthy when it's authoritative") and `pause-safely` (the inverse — commits a `wip:` checkpoint and writes an off-context resume note, explicitly *not* triggered by "keep going").

### Evidence r82

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 131–131

> - **Planning**: `multi-phase-plan` — notably, this is the closest thing to a "planning skill" in the whole system, and even it insists: "The plan is a checklist... Do not implement," landing only after design has already been settled by prototypes.

### Evidence r83

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 132–132

> - **Housekeeping**: `worktree-cleanup` — audits every git worktree by merge state, uncommitted work, and (via a parallel transcript scan) which chats are still actively using it, pausing for a human on anything holding uncommitted work, framed in its own text as "the one playbook that deletes user state with no code review to catch a slip, so the gates above are the review."

### Evidence r84

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The 17 playbooks, by shape · lines 134–134

> A cross-cutting detail worth surfacing: **Bugbot triage is encoded as learned, versioned pattern data, not fixed logic** (`skills/poteto-mode/references/bugbot-triage.md`). Rather than hard-coding when to dismiss an automated review comment, the file maintains a confidence-graded catalog (`candidate` → `recurring` → `strong`) of specific dismissal patterns, each with a "skip when" / "do not skip when" boundary and a cited real PR as evidence — the system's own correction-encoding principle (`encode-lessons-in-structure`) applied to itself, growing a decision table from observed cases instead of growing an ever-longer prose rule.

### Evidence r85

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The two first-class subagents · lines 137–137

> - **`poteto-agent`** (`agents/poteto-agent.md`) is the standard delegate wrapper: it is told, before anything else, to read `poteto-mode`'s own `SKILL.md` in full, including its inline principles index, and explicitly forbidden from being substituted with a generic subagent type, "or you'll drift." It even has a self-locating fallback: if its parent didn't pass an absolute path, it searches `~/.cursor/plugins/` itself for the right versioned copy.

### Evidence r86

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The two first-class subagents · lines 138–138

> - **`comment-sicko`** (`agents/comment-sicko.md`) is a read-only persona-driven reviewer (described in Layer 2) that the system is explicit should normally be invoked only *through* the `no-comments` skill, never spawned raw.

### Evidence r87

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · lines 144–144

> Buried inside `poteto-mode`'s own `scripts/` directory is a complete, independently-testable TypeScript application (`skills/poteto-mode/scripts/watch-pr/{cli,github,policy,render,types}.ts`) that exists purely to let the `babysit`/`shipping`/`autopilot-*` playbooks poll real GitHub PR state. It is worth dwelling on because it is the single clearest piece of evidence that the architecture principles in Layer 1 aren't just prose for agents — the plugin's own author built real infrastructure the same way:

### Evidence r88

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · lines 146–146

> - **Branded types at the boundary** (`type-system-discipline`): `PrNumber` is `number & { readonly [brand]: "PrNumber" }`, constructed only through a `parsePrNumber` validator, so a raw `number` can never silently stand in for a PR number (`types.ts`).

### Evidence r89

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · lines 147–147

> - **Illegal states made unrepresentable via discriminated unions** (`model-the-domain`): `CiState` is a tagged union of exactly `ci-failing | ci-github-rejected | ci-pending | ci-clean`, each variant carrying only the fields that are actually coherent for that state (`types.ts`), and every `switch` over it ends in a `const exhaustive: never = x` compile-time check (`policy.ts`, `render.ts`) — the exact pattern the `typescript-best-practices` skill's reference file documents as the canonical exhaustiveness idiom (`skills/typescript-best-practices/references/patterns.md`).

### Evidence r90

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · lines 148–148

> - **A pure decision core cleanly separated from I/O** (`boundary-discipline`): `classifyPr` and `selectTierMajorStackDecision` (`policy.ts`) are ordinary pure functions over already-fetched snapshots; all GitHub I/O lives behind one `GitHubReader` interface implemented by `GhGitHubReader`, which shells out to `gh`/GraphQL and does nothing else (`github.ts`).

### Evidence r91

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · lines 149–149

> - **A real state machine for the queued-stack polling loop** (`model-the-domain` again): `planQueue` / `applyQueueSnapshot` / `evaluateQueue` (`policy.ts`) thread an explicit `QueueState` with typed `QueueWork` variants (`whole-stack-sweep` vs. `frontier-poll`) through every poll tick, rather than a tangle of booleans.

### Evidence r92

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · lines 150–150

> - **Exit codes as a closed, typed contract**: every terminal verdict (`BLOCKER` exit 2–7, `TIMEOUT` exit 5, `READY`/`STATUS`/`COMPLETE` exit 0) is encoded as a discriminated `TerminalVerdict` union with the exit code baked into the type itself (`types.ts`), so a caller cannot construct an invalid (kind, exitCode) pairing.

### Evidence r93

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI · lines 151–151

> - **A documented, deliberate design decision to *not* pool pending checks under the wrong PR** — a code comment explains that "pooling every row's pending under the bottom PR's number misattributed upstack waits to the frontier," i.e., a bug the author found and fixed by *design*, not by patching symptoms (`types.ts`, the `WaitingDecision` doc comment) — `fix-root-causes` applied to the harness's own code.

### Evidence r94

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 5: The Deepest Subsystem — `statechart`, a TLA+-to-Mermaid Compiler · lines 157–157

> `statechart` (`skills/statechart/SKILL.md` plus ~30 TypeScript files under `scripts/`) is the single most architecturally sophisticated artifact in the repository: a complete, self-contained compiler pipeline that takes a formal TLA+ model, model-checks it with TLC, and emits a plain-English Mermaid statechart diagram a non-technical reader (a PM, a designer) can act on — with the diagram and the formally-checked model mathematically guaranteed not to drift apart, because the diagram is *generated from* the checked model's actual reachable-state graph, not hand-drawn alongside it.

### Evidence r95

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Why it exists · lines 160–160

> `create-formal-verification-skill` already lets an agent model-check a property like "a job never runs twice." The problem `statechart` solves is translation: a TLA+ counterexample is a sequence of variable assignments in math notation, useless to anyone who isn't the engineer who wrote the spec. `statechart`'s `SKILL.md` is explicit that *the engineer's job* is exactly the part a tool can't automate — "the words on each state and arrow, the phases and their colors, the title" — via a user-authored **view module** that exports `state(vars)`, optional `step(action, from, to)`, `group(vars)`, `colors`, and `title` functions. The command calls these functions at most once per model state/step and requires them to be pure functions of their arguments (`skills/statechart/SKILL.md`).

### Evidence r96

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 164–164

> 1. **TLC invocation and tool acquisition** (`scripts/run.ts`): on first run, `mise` is used to install a pinned TLC (`tla2tools.jar` v1.7.4, checksum-pinned) and a pinned Java (`temurin-25`) — `PINNED_FLAGS = ["-workers", "1", "-fp", "0", "-lncheck", "final"]` locks TLC to single-threaded, deterministic, final-liveness-check mode so results are reproducible.

### Evidence r97

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 165–165

> 2. **Incremental rule elimination** (`run.ts`, the `judge` closure): rather than one TLC run checking every invariant/property at once (which would stop at the *first* violation and hide the rest), the pipeline runs TLC repeatedly, each time checking only the rules not yet decided, removing a rule from the next round the moment it's found broken — until no rule remains undecided or a 100,000-distinct-state cutoff (`RERUN_STATES`) is hit. This is exactly `sequence-verifiable-units` (Layer 1) applied to a model-checker's own execution strategy.

### Evidence r98

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 166–166

> 3. **A dynamically synthesized bounding module**: the pipeline writes a *new* TLA+ module, `ChartBound.tla`, at runtime — `ChartBound == ChartNaturals!<(ChartTLC!TLCGet("distinct"), 100000)` — and swaps it in as the spec being checked once a first rule has already broken, so a model with no natural termination doesn't run forever after the interesting counterexample is already found (`backends/cfg.ts`, `boundRun`).

### Evidence r99

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 167–167

> 4. **A second synthesized module for drawing** (`chartRun`): once verdicts are known, a *second* generated module, `ChartRun.tla`, adds a `ChartMark` invariant that, for every state, computes which invariants are currently broken and prints a uniquely-tagged marker line via `TLC!PrintT` — this is how the renderer later knows, for every single state TLC visits, exactly which rules (if any) it violates, without re-deriving that from the raw counterexample trace (`backends/cfg.ts`, `chartRun`; consumed by `frontends/marks.ts`).

### Evidence r100

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 168–168

> 5. **Parsing TLC's own wire format**: TLC's stdout is a stream of `@!@!@STARTMSG n:level@!@!@ ... @!@!@ENDMSG n@!@!@` framed messages; `frontends/messages.ts` reconstructs this into a typed `Message` tree (handling the documented edge case where plain TLC prints its JVM GC-flag warning twice but the tool's own reader should report it once), and `frontends/verdict.ts` maps specific numeric TLC error codes (e.g. `2110 = TLC_INVARIANT_VIOLATED_BEHAVIOR`) to a typed `Break` outcome via regex extraction of the violated rule's name from the message body.

### Evidence r101

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 169–169

> 6. **A hand-rolled TLA+ value parser and tokenizer** (`frontends/value.ts`, `frontends/dot.ts`): TLC's state dumps use TLA+'s own literal syntax (`<<...>>` tuples, `[k |-> v]` records, `(k :> v) @@ ...` function overrides, `lo..hi` intervals) — the tool implements a complete recursive-descent parser for this notation from scratch, including DOT-format unescaping for the `-dump dot` graph export.

### Evidence r102

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 170–170

> 7. **A directed-graph-from-counterexample builder** (`passes/paths.ts`): when the state space is too large to draw in full (above `CHART_STATES = 500`), the pipeline falls back to building a minimal path-only graph purely from each broken rule's shortest counterexample trace — different code path, same output types, so everything downstream is agnostic to which source produced the graph.

### Evidence r103

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 171–171

> 8. **View validation with a closed-world check** (`frontends/view.ts`): the user's view module is checked for extra unexpected exports, wrong types per export, and — specifically — that every `group()` returns a key present in `colors`, all *before* the expensive TLC run's output is even touched, so a broken view file fails fast with a precise error rather than crashing deep in rendering.

### Evidence r104

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 172–172

> 9. **The labeling/region passes** (`passes/label.ts`, `passes/regions.ts`): this is where the view's `state()` answers get turned into chart topology — states are bucketed by their returned shape, parallel regions get inferred `and`/`or`/arbitrary-tuple conditions describing exactly when a transition between them is enabled (derived by testing the condition against every observed combination of region states, not assumed), and multi-condition arrows are only merged into a compact word (e.g., "when X or Y") if testing the candidate condition against the full observed state space proves it's *exactly* equivalent.

### Evidence r105

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 173–173

> 10. **Self-verification that the chart didn't lie** (`passes/region-check.ts`): after drawing a multi-region chart, the tool re-derives, from the regions chart's own drawn arrows, every transition it implies is possible, and separately re-derives every transition the *underlying model* actually took — and if the two sets disagree in either direction ("lets X go to Y... which the model never does" or "the model goes from X to Y... which the regions chart cannot show"), it throws and falls back to a flattened parent-state chart instead of silently shipping a misleading diagram. This is `prove-it-works` (Layer 1) applied *inside the rendering code itself* — the renderer checks its own output against ground truth before it's allowed to call its own job done.

### Evidence r106

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 174–174

> 11. **Loop-reachability verification for infinite counterexamples** (`passes/loop-check.ts`): for a liveness-property bug whose witness is an infinite repeating cycle, the pass confirms every step the drawn loop implies is actually traversable by the labeled chart arrows, catching the case where hiding a step (per the SKILL.md's own hide-steps rules) would silently make a loop look like it has an exit it doesn't.

### Evidence r107

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 175–175

> 12. **State lifting for readability** (`passes/lift.ts`): child states that all share an identical outgoing transition get that transition "lifted" to their shared parent state in the Mermaid hierarchy, purely as a visual-compression pass that never changes what's true, only how densely it's drawn.

### Evidence r108

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 176–176

> 13. **Rendering and reporting** (`backends/mermaid.ts`, `backends/report.ts`, `backends/plain-text.ts`): the Mermaid backend does careful text-escaping for Mermaid's own fragile syntax (direction keywords, double brackets, literal "C4" substring collisions with Mermaid's C4-diagram extension, marker-end regex collisions) via a from-scratch Unicode-aware encoder; the report backend writes a plain-English Markdown summary explaining exactly what was and wasn't checked, including an explicit disclosure whenever the chart "lies" about regions and falls back to parent states, and whenever TLC's CONSTRAINT/ACTION_CONSTRAINT bounds mean a reported deadlock might not be a real deadlock.

### Evidence r109

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 177–177

> 14. **Process hygiene around a long-running external tool** (`worker.ts`, `janitor.ts`, `kill.ts`): the top-level `statechart` binary spawns a detached worker process plus a separate "janitor" watchdog that outlives SIGINT/SIGTERM handling specifically to guarantee the TLC/Java child process group is actually killed (`process.kill(-pid, "SIGKILL")` on POSIX, `taskkill /t /f` on Windows) even if the parent is killed uncleanly — and output is only ever staged into a temp directory and atomically `renameSync`'d into the real output directory on success, so a crash never leaves a half-written report.

### Evidence r110

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 178–178

> 15. **A concrete worked example, read directly from the test corpus** (`scripts/test/corpus/Counter/`): a 10-line TLA+ spec (`Counter.tla`, a counter incrementing from 0 to 3) compiles to a 4-state, 3-arrow Mermaid chart (`chart.mmd`) and a report (`report.md`) stating in plain English that "TLC reached 4 states and 3 steps... Low only checked in the initial states" — a complete, traceable, bottom-up demonstration of steps 1–13 above acting on the simplest possible input.

### Evidence r111

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · The pipeline, traced bottom-up through the actual source · lines 180–180

> This subsystem alone is a stronger argument than any prose in the README for the thesis "if you want to go fast, go deep first" — it is the single most labor-intensive artifact in the repo, and its entire purpose is making a *different* part of the system (formal verification) legible to people who will never read TLA+.

### Evidence r112

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 186–186

> `automations/benny/` is a shipped-but-"dormant" pack (not registered as slash skills; installed by copying its files wholesale into a *target* repository) implementing two cooperating Slack automations: **triage** (classify a bug report, dedupe against a tracker, post one verdict) and **reproduce-and-fix** (reproduce a confirmed bug through real UI, optionally open a bounded draft PR). It is worth analyzing because it is the system's answer to the hardest version of the problem every other layer sets up for: running completely unattended, against a *production* communication channel, with no human reviewing each step.

### Evidence r113

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 188–188

> The safety engineering is dense and specific, not generic:

### Evidence r114

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 189–189

> - **Immutable coordinates, checked twice**: both automations freeze `SOURCE_CHANNEL_ID`/`SOURCE_THREAD_TS` as the very first action, before any other work, and re-verify the parent message still exists immediately before every single post — "If any check fails, post nothing. Never retry at the root or in a fallback channel" (`automations/benny/skills/triage-issue-reports/SKILL.md`).

### Evidence r115

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 190–190

> - **A marker-based trust handshake between the two automations**: `reproduce-and-fix-issues` will only act on a triage verdict if it comes from the exact configured Slack identity, in the exact source thread, carrying exactly one of three literal marker strings (`[benny:bug]`, `[benny:performance]`, `[benny:other]`) — a deliberately narrow, grep-able contract instead of free-form NLU matching another bot's prose (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md`).

### Evidence r116

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 191–191

> - **Hard capability isolation for delegated workers**: every child prompt spawned during analysis or a fix attempt must explicitly forbid `SendSlackMessage`/`PostToSlack`/`chat.postMessage` — "If a child needs Slack write access to run, do not launch it" — and a code-writing delegate is only allowed during the fix phase if tool isolation *provably* excludes Slack credentials from its environment; otherwise the coordinator itself must make the edit (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md`).

### Evidence r117

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 192–192

> - **A real/no-real-repro discipline that prevents hallucinated fixes**: the exact discriminating symptom must be observed twice, through actual UI interaction via a formally specified `control-adapter.md` contract (bring-up / drive-UI / inspect-state / screenshot / record / cleanup, each with defined inputs and outputs) — state inspection is explicitly read-only and "must not inject or force the symptom," and arranging a precondition is explicitly not permission to inject the reported bug itself (`automations/benny/skills/reproduce-and-fix-issues/references/control-adapter.md`).

### Evidence r118

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 193–193

> - **Ownership-gate before touching code at all**: if an open PR or merged commit might already fix the issue, the automation switches entirely into a verify-only mode (`references/verify-existing-fix.md`) and is explicitly forbidden from authoring a competing patch; if a human has claimed the fix without producing an artifact yet, the automation stops rather than racing them.

### Evidence r119

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 194–194

> - **A user-facing feature map as the drivability contract** (`references/feature-map.example.md`): every reproducible UI feature must be documented from the user's point of view (click path, stable ARIA/role selectors only — generated CSS classes and DOM-position selectors are explicitly banned — states to exercise, evidence to capture), and the repro automation is required to fail closed rather than invent a path when a reported bug touches a feature with no map entry.

### Evidence r120

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 195–195

> - **Compensating transactions for partial failure**: if a tracker ticket is created but the Slack verdict post then fails, the automation is required to call the tracker adapter's compensation action (cancel/close/delete) and *verify* that compensation succeeded, logging a failure to the run output if it can't be confirmed (`automations/benny/skills/triage-issue-reports/SKILL.md`) — this is `make-operations-idempotent` (Layer 1) applied to a cross-system side effect that can't be undone by simple retry.

### Evidence r121

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Layer 6: Applying the Whole Stack Unattended — `benny` · lines 197–197

> Benny is, in effect, a demonstration that the principles, verb skills, and orchestration machinery documented above compose all the way up to "safely automate a customer-facing support loop with no human in the hot path" — provided every one of these specific, concrete safety gates is also implemented.

### Evidence r123

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 205–205

> 1. **It is one system, re-expressed at every scale.** The same handful of moves — pure-function cores with I/O pushed to the edges, discriminated unions with exhaustiveness checks, self-verification before declaring success, fail-closed defaults, provenance/evidence over self-report — appear identically in a 10-line principle file, in the 1,500-line `watch-pr` CLI, in the TLA+ compiler's own region-check pass, and in Benny's Slack safety gates. The principles aren't a separate "style guide" layered on top of the code; the code *is* the principles, applied recursively to the tool that applies them.

### Evidence r124

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 206–206

> 2. **The system explicitly refuses to be a growing prose document.** Every meta-layer mechanism (`correct`, `encode-lessons-in-structure`, the Bugbot-triage pattern catalog, `reflect`'s "approve only if it changes a future decision" gate) exists specifically to prevent the common failure mode of agent configuration: an ever-growing `CLAUDE.md`/`AGENTS.md`/rules file that nobody prunes. Pstack's answer is structural, not disciplinary — push a fix to the highest enforceable layer (architecture > types > lint/CI > test > prose, in that explicit order, per `correct`), and prose is reserved only for judgment calls nothing mechanical can catch.

### Evidence r125

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 207–207

> 3. **"No planning skill" is a real architectural stance, not an omission.** Three separate places independently state the same philosophy: the README ("the best spec is code"), the guide's design page ("Plan after the design settles"), and `multi-phase-plan` itself ("The plan is the deliverable. Do not implement"). Design questions route to prototypes (cheap, disposable, running code) or `architect`/`arena` (competing real designs, synthesized by evidence), and a written plan is only generated *after* those have already resolved the open questions — inverting the usual plan-then-build order.

### Evidence r126

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 208–208

> 4. **Harness portability is engineered as a literal lookup table, not aspirational.** `docs/harness/claude-code.md` is a dense, mechanical translation layer (Cursor's `Task` → Claude's `Agent`, `readonly: true` → `subagent_type: "Explore"`, the `.mdc` rule file → `CLAUDE.md`/`AGENTS.md`, Cursor-only features like Bugbot/Automations explicitly enumerated with a fixed "skip and say so" protocol) — the same `SKILL.md` prose is designed to be interpreted correctly by a structurally different harness, with every Cursor-specific primitive given an explicit equivalent or an explicit "this cannot be done here, announce that and continue" fallback.

### Evidence r128

[[AI Engineer - Raw/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't · lines 212–212

> This note directly covers a ground-up architecture reading of Lauren Tan's Pstack plugin: the 24 atomic principle skills it's built from, the ~32 verb skills composed from them, the `poteto-mode` orchestrator and its 17 playbooks, the self-dogfooded type-disciplined `watch-pr` CLI, the complete TLA+-to-Mermaid `statechart` compiler pipeline, the safety-engineered `benny` Slack automation pack, and the cross-cutting architectural philosophy (push fixes to the highest enforceable layer, prove before declaring done, design through running code before writing a plan) that only becomes visible once every layer has been read in dependency order.

### Evidence s01

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Overview · lines 16–16

> A source-level reading of Lauren Tan’s Pstack. The pack composes small, retrievable principles into investigation and verification skills, then uses playbooks to coordinate larger jobs.

### Evidence s02

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Central claim · lines 20–20

> Pstack makes trustworthy output a product of how work is routed, how state is isolated, and what evidence tools can produce.

### Evidence s03

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Key concepts and mechanisms · lines 24–24

> - The snapshot identifies 24 individually addressable principles that workflow skills can load when relevant. Its design guidance favors prototyping before fixing an implementation plan.

### Evidence s04

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Key concepts and mechanisms · lines 25–25

> - `poteto-mode` selects a playbook. A worker contract and a separate model policy govern delegated tasks and model selection.

### Evidence s05

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Key concepts and mechanisms · lines 26–26

> - The `statechart` compiler draws Mermaid charts from TLA+ model-checker traces and checks that the resulting chart preserves modeled transitions and counterexample loops.

### Evidence s06

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Key concepts and mechanisms · lines 27–27

> - The `watch-pr` tool and `benny` automation illustrate the same design across different scales. They use observable state and narrow worker permissions to constrain what work can proceed.

### Evidence s07

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Evidence and examples · lines 31–31

> - The statechart example follows a small counter through model checking, rendering, and consistency validation.

### Evidence s08

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Evidence and examples · lines 32–32

> - The analysis traces the user-facing feature map, recorded reproduction evidence, ownership checks, and compensation for incomplete automation steps.

### Evidence s09

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Practical implications · lines 36–36

> Keep durable principles discoverable, encode repeatable behavior in tools, and make evidence a prerequisite for consequential steps. The daily workflow walkthrough gives a complementary developer view.

### Evidence s10

[[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Source note]] · Limitations and open questions · lines 40–40

> This source is a repository snapshot. The formal tooling verifies modeled behavior and the accuracy of its representation under the modeled conditions.

<!-- kg-data
{
  "id": "tan-pstack-architecture",
  "raw": "Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins.md",
  "title": "Pstack Architecture: A Bottom-Up Analysis",
  "source_kind": "analysis",
  "url": "https://github.com/cursor/plugins/tree/main/pstack",
  "published": null,
  "entities": {
    "pstack-01548-snapshot": [
      "Pstack 0.15.48 analysis snapshot",
      "artifact",
      "Vault analysis of the MIT-licensed repository, sampling large mechanically repeated test corpora."
    ],
    "pstack-explicit-invocation": [
      "Pstack explicit invocation policy",
      "rule",
      "Skill is normally invoked by a person or another skill. Setup can be discovered from user wording."
    ],
    "pstack-routing-description-index": [
      "Pstack routing description index",
      "artifact",
      "Trigger phrasing and dispatch lookup for poteto-mode and poteto-help."
    ],
    "pstack-separate-executable-script": [
      "Pstack versioned executable references",
      "rule",
      "Keep reusable scripts in independently testable files linked by the invoking instructions."
    ],
    "pstack-principle-catalog": [
      "Pstack principle catalog",
      "artifact",
      "Individually named constraints arranged into core, architecture, verification, delegation and meta groups."
    ],
    "pstack-verb-catalog": [
      "Pstack verb skill catalog",
      "artifact",
      "Individual directly invokable workflows that assemble named principles for one action."
    ],
    "pstack-how-skill": [
      "Pstack how skill",
      "implementation",
      "Read-only code mapping by a delegated investigator."
    ],
    "pstack-why-skill": [
      "Pstack why skill",
      "implementation",
      "Recover design reasons from commits and discussions, with inference separate from the record."
    ],
    "pstack-teach-skill": [
      "Pstack teach skill",
      "implementation",
      "Synthesizes independent how and why analyses into an incremental explanation."
    ],
    "pstack-recall-skill": [
      "Pstack recall skill",
      "implementation",
      "Rebuild recent project context from workspace transcripts cross-checked against shared records."
    ],
    "pstack-blast-radius-skill": [
      "Pstack blast-radius skill",
      "implementation",
      "Grade claims about effects outside a diff by strength of supporting evidence."
    ],
    "pstack-arena-rubric": [
      "Pstack arena rubric",
      "artifact",
      "Decision criteria written before attempts; cross-vendor judgment ranks candidates."
    ],
    "pstack-arena-graft": [
      "Pstack arena grafting",
      "method",
      "Use a selected base design and deliberately import a small number of strong ideas from alternatives."
    ],
    "pstack-blind-skill-eval": [
      "Pstack eval playbook",
      "implementation",
      "Blind candidate evaluation measuring behavior and transcript-based skill-following."
    ],
    "pstack-unslop": [
      "Pstack unslop skill",
      "implementation",
      "Writing guidance removing common unwanted language patterns."
    ],
    "pstack-comment-sicko": [
      "Pstack Comment Sicko",
      "agent",
      "Read-only adversarial comments reviewer used through the no-comments skill."
    ],
    "pstack-technical-writing": [
      "Pstack technical-writing skill",
      "implementation",
      "Integrates four named documentation and language standards."
    ],
    "pstack-user-communication-skills": [
      "Pstack user communication skills",
      "artifact",
      "Bro and ketchup variants support plain-language and slide-based catch-up."
    ],
    "pstack-benchmark-checklist": [
      "Pstack benchmark checklist",
      "implementation",
      "Seven checks for what a measurement captures, reproducibility, and limits."
    ],
    "pstack-project-verification-generator": [
      "Pstack project verification skill generator",
      "process",
      "Discover how a repository runs, build reusable behavior checks, and verify the generator output on a scratch change."
    ],
    "pstack-verification-discover": [
      "Discover the repository's executable surface",
      "step",
      "Find product surface, executable run command, and interaction method."
    ],
    "pstack-verification-compose": [
      "Write project-specific verification skill",
      "step",
      "Generate launch, diagnosis, drive, evidence and cleanup guidance with a feature map."
    ],
    "pstack-verification-prove": [
      "Execute generated skill on a scratch change",
      "step",
      "Run the generated skill against a controlled change before handoff."
    ],
    "pstack-maintain-verification": [
      "Pstack verification skill maintenance",
      "process",
      "Inspect source changes in parallel and run a live validation before classifying clean, changed or blocked."
    ],
    "pstack-formal-verification-generation": [
      "Pstack formal verification skill generation",
      "method",
      "Choose an adequate formal tool, formalize a property and confirm that a broken model fails."
    ],
    "pstack-automate-me": [
      "Pstack automate-me skill",
      "implementation",
      "Use current project transcript evidence to propose a personal mode without extrapolating from one run."
    ],
    "pstack-reflect": [
      "Pstack reflect skill",
      "implementation",
      "Propose durable edits from current outcomes and await approval."
    ],
    "pstack-correct": [
      "Pstack correct skill",
      "implementation",
      "Group recurring engineering failures and address them at the highest reliable enforcement layer."
    ],
    "pstack-setup": [
      "Pstack setup skill",
      "implementation",
      "Configure model roles and migrate stale defaults while preserving intentional overrides."
    ],
    "pstack-figure-it-out": [
      "Pstack figure-it-out skill",
      "implementation",
      "Design and verify a scaled-rigor workflow when named playbooks do not apply."
    ],
    "pstack-show-work-log": [
      "Pstack show-me-your-work decision log",
      "artifact",
      "Append-only TSV capturing timing, phase, decision, why, evidence, and outcome."
    ],
    "pstack-prompt-refinement": [
      "Pstack sharpen and reframe skills",
      "artifact",
      "Prompt and domain-vocabulary improvements that can precede doing work."
    ],
    "pstack-poteto-help": [
      "Pstack poteto-help",
      "implementation",
      "Routing advice over available skills, playbooks and principles."
    ],
    "pstack-webhook-credential-policy": [
      "Pstack bot webhook credential policy",
      "rule",
      "Request credentials intentionally and keep direct credentials outside the agent wake payload."
    ],
    "pstack-poteto-mode": [
      "Pstack poteto-mode",
      "implementation",
      "Thin policy and playbook dispatcher with explicit reusable worker handoffs."
    ],
    "pstack-worker-contract": [
      "Pstack worker contract",
      "rule",
      "Enforce the agreed acceptance bar, bounded authority and a readable PR template for delegates."
    ],
    "pstack-model-policy": [
      "Pstack model routing policy",
      "artifact",
      "Versioned role-to-model and reasoning-effort mapping with fallbacks and migration."
    ],
    "pstack-playbook-catalog": [
      "Pstack playbook catalog",
      "artifact",
      "Set of separately stored workflows, with some documented variations embedded elsewhere."
    ],
    "pstack-diagnosis-playbooks": [
      "Pstack read-only diagnosis playbooks",
      "artifact",
      "Investigation, live runtime inspection, and pre-captured trace inspection."
    ],
    "pstack-build-playbooks": [
      "Pstack baseline-first build playbooks",
      "artifact",
      "Different starting evidence for bug fixes, features, refactors, and performance work."
    ],
    "pstack-hillclimb": [
      "Pstack hillclimb playbook",
      "implementation",
      "Iteratively improve a measured goal with fixed measurement and audit log."
    ],
    "pstack-prototype": [
      "Pstack disposable prototype playbook",
      "implementation",
      "Resolve an uncertain design with quick runnable prototypes."
    ],
    "pstack-visual-parity": [
      "Pstack visual parity playbook",
      "implementation",
      "Verify migration with a fixed evidence baseline and prevent baseline weakening."
    ],
    "pstack-meta-playbooks": [
      "Pstack meta-authoring playbooks",
      "artifact",
      "Support authoring and controlled evaluation of skill changes."
    ],
    "pstack-babysit": [
      "Pstack babysit playbook",
      "implementation",
      "Process PR conflicts, review feedback and CI issues without merge authority."
    ],
    "pstack-shipping": [
      "Pstack shipping playbook",
      "implementation",
      "Independently verify then land a PR stack from its base up."
    ],
    "pstack-autonomous-playbooks": [
      "Pstack autonomous work playbooks",
      "artifact",
      "Complete one goal or run a queue with independent evidence and explicit delivery authority."
    ],
    "pstack-session-handoff": [
      "Pstack session continuation playbooks",
      "artifact",
      "Checkpoint and resume using a durable decision trail."
    ],
    "pstack-multi-phase-plan": [
      "Pstack multi-phase plan playbook",
      "implementation",
      "Produce a checklist only after resolving design questions."
    ],
    "pstack-cleanup-worktrees": [
      "Pstack worktree cleanup playbook",
      "implementation",
      "Audit active usage, merge state and uncommitted work before cleaning checkouts."
    ],
    "pstack-bugbot-pattern-catalog": [
      "Pstack BugBot dismissal pattern catalog",
      "artifact",
      "Evidence-backed decision table distinguishing candidate, recurring and strong patterns."
    ],
    "pstack-poteto-agent": [
      "Pstack poteto-agent",
      "agent",
      "Delegated wrapper with the full matching orchestration instructions."
    ],
    "pstack-laziness-protocol": [
      "Laziness protocol",
      "rule",
      "Prefer removal and the smallest adequate change."
    ],
    "pstack-foundational-thinking": [
      "Foundational thinking",
      "rule",
      "Choose a sound data shape and analyze concurrent mutations first."
    ],
    "pstack-redesign-first-principles": [
      "Redesign from first principles",
      "rule",
      "Treat the new requirement as foundational to a coherent design."
    ],
    "pstack-subtract-first": [
      "Subtract before adding",
      "rule",
      "Remove dead implementation before extending it."
    ],
    "pstack-minimize-reader-load": [
      "Minimize reader load",
      "rule",
      "Reduce unnecessary indirection and carried state."
    ],
    "pstack-outcome-execution": [
      "Outcome-oriented execution",
      "rule",
      "Converge with phase boundaries on a stable target rather than every intermediate."
    ],
    "pstack-experience-first": [
      "Experience first",
      "rule",
      "Optimize observable user delight and polish over implementation ease."
    ],
    "pstack-exhaust-design-space": [
      "Exhaust the design space",
      "rule",
      "Try a small number of alternative prototypes for novel decisions."
    ],
    "pstack-build-lever": [
      "Build the lever",
      "rule",
      "Produce rerunnable tools to do or verify nontrivial work."
    ],
    "pstack-model-the-domain": [
      "Model the domain",
      "rule",
      "Encode coherent states and transitions in domain structures."
    ],
    "pstack-boundary-discipline": [
      "Boundary discipline",
      "rule",
      "Validate outside data at boundaries and reason using trusted internal types."
    ],
    "pstack-idempotent-operations": [
      "Idempotent operations",
      "rule",
      "Retries and recovery converge on the same state."
    ],
    "pstack-retire-legacy-api": [
      "Migrate callers and remove legacy APIs",
      "rule",
      "Finish migration of consumers and delete obsolete entry points in one wave."
    ],
    "pstack-isolate-before-serialize": [
      "Isolate before serializing",
      "rule",
      "Separate writable state where possible and lock genuinely shared writes."
    ],
    "pstack-prove-it": [
      "Prove it works",
      "rule",
      "Require direct evidence of real observed behavior or stored state."
    ],
    "pstack-root-causes": [
      "Fix root causes",
      "rule",
      "Trace the first invalid transition before patching a symptom."
    ],
    "pstack-sequence-verifiable-units": [
      "Sequence verifiable units",
      "rule",
      "Advance between small steps that end in evidence."
    ],
    "pstack-test-behavior": [
      "Test behavior rather than implementation",
      "rule",
      "Fail tests on behavioral regressions and preserve results across equivalent internal changes."
    ],
    "pstack-explain-number": [
      "Explain the number",
      "rule",
      "Name measured work, bottleneck, and alternative interpretations."
    ],
    "pstack-guard-context": [
      "Guard the context window",
      "rule",
      "Delegate bulk reads and keep distilled findings."
    ],
    "pstack-reversible-authority": [
      "Reversible work authority",
      "rule",
      "Proceed with reversible work and stop for irreversible actions."
    ],
    "pstack-encode-lessons": [
      "Encode lessons in structure",
      "rule",
      "Turn repeated guidance into enforceable architecture, types, lint, tests, or scripts."
    ],
    "pstack-watch-pr": [
      "Pstack watch-pr CLI",
      "implementation",
      "TypeScript tool observing GitHub pull request stacks for lifecycle playbooks."
    ],
    "pstack-pr-number-brand": [
      "Pstack parsed PR number",
      "artifact",
      "Branded number type constructed through boundary validation."
    ],
    "pstack-ci-state": [
      "Pstack CI state union",
      "artifact",
      "Typed result for clean, waiting, failing or GitHub-rejected CI."
    ],
    "pstack-github-reader": [
      "Pstack GitHub reader boundary",
      "implementation",
      "All remote fetching happens behind one reader interface."
    ],
    "pstack-pr-decision-core": [
      "Pstack pure PR decision core",
      "implementation",
      "Classifies already fetched snapshots and selects the next stack decision."
    ],
    "pstack-queue-state-machine": [
      "Pstack queued-stack state machine",
      "implementation",
      "Carry typed queue state through planning, applying snapshots and re-evaluation."
    ],
    "pstack-terminal-verdict": [
      "Pstack terminal verdict contract",
      "artifact",
      "Closed pairing of status and process exit code."
    ],
    "pstack-wrong-pr-attribution": [
      "Pstack pending-check attribution bug",
      "problem",
      "Pending checks were attributed to the bottom PR instead of the owning PR."
    ],
    "pstack-statechart": [
      "Pstack statechart compiler",
      "implementation",
      "Check a TLA+ model with TLC and render verified reachability and counterexamples for people."
    ],
    "tlaplus": [
      "TLA+",
      "technology",
      "Formal specification language used as compiler input."
    ],
    "tlc-model-checker": [
      "TLC model checker",
      "implementation",
      "Tool computing reachable state and property verdicts for a bounded TLA+ model."
    ],
    "mermaid-state-diagram": [
      "Mermaid state diagram",
      "artifact",
      "Readable diagram representing modeled states and transitions."
    ],
    "pstack-statechart-view": [
      "Pstack statechart view module",
      "artifact",
      "User-supplied pure semantic labeling and grouping functions and display choices."
    ],
    "pstack-statechart-workflow": [
      "Pstack statechart verification and rendering",
      "process",
      "Translate checked model evidence into a reviewed diagram or a conservative fallback."
    ],
    "pstack-chart-pin-tools": [
      "Pin reproducible model-checker runtime",
      "step",
      "Select pinned tool and Java versions with stable checking settings."
    ],
    "pstack-chart-validate-view": [
      "Validate the pure view functions",
      "step",
      "Reject unsupported exports, bad output types, or uncovered group color keys."
    ],
    "pstack-chart-judge-rules": [
      "Judge property rules iteratively",
      "step",
      "Check undecided rules and remove each refuted rule from subsequent runs."
    ],
    "pstack-chart-bound-model": [
      "Generate a bounded model-checking module",
      "step",
      "Add a constraint once an interesting counterexample has been found."
    ],
    "pstack-chart-mark-states": [
      "Generate state labels for drawing",
      "step",
      "Collect invariant failures from a model-generated marker per visited state."
    ],
    "pstack-chart-parse": [
      "Parse TLC results and values",
      "step",
      "Read framed logs, specific result types and state literal or DOT data."
    ],
    "pstack-chart-choose-graph": [
      "Choose full reachable graph or witness paths",
      "step",
      "Use the observed state graph when small enough and minimal counterexample paths for large models."
    ],
    "pstack-chart-label-regions": [
      "Infer and label state regions",
      "step",
      "Group model states by view and test concise transition conditions against observations."
    ],
    "pstack-chart-verify-regions": [
      "Verify implied region transitions",
      "step",
      "Compare transitions implied by a chart with actual model edges in both directions."
    ],
    "pstack-chart-flatten": [
      "Use conservative flat chart",
      "step",
      "Replace inconsistent region construction with a flattened parent-state view."
    ],
    "pstack-chart-check-loop": [
      "Verify counterexample loops",
      "step",
      "Ensure witness loops remain reachable as drawn."
    ],
    "pstack-chart-lift-common": [
      "Lift identical outgoing transitions",
      "step",
      "Compress repeated transitions into parent-state edges when semantics remain unchanged."
    ],
    "pstack-chart-render-report": [
      "Render chart and disclose bounds",
      "step",
      "Produce Mermaid with escaped labels and a report explaining verification, limitations and fallbacks."
    ],
    "pstack-chart-publish": [
      "Publish complete rendering output",
      "step",
      "Stage outputs and swap into place only after successful generation."
    ],
    "pstack-chart-worker-cleanup": [
      "Pstack compiler worker cleanup",
      "rule",
      "Use separate supervision to terminate child model-checker processes even when worker exits abruptly."
    ],
    "pstack-counter-fixture": [
      "Pstack Counter fixture",
      "experiment",
      "Small counter verifies that the generated chart and report describe exactly the checked increment model."
    ],
    "pstack-benny": [
      "Pstack Benny pack",
      "implementation",
      "Shipped optional support automation combining bug triage, verified reproduction and bounded draft fixes."
    ],
    "pstack-benny-triage": [
      "Pstack Benny triage workflow",
      "process",
      "Deduplicate reports and publish a source-thread verdict only under a validated contract."
    ],
    "pstack-benny-fix": [
      "Pstack Benny reproduction and fix workflow",
      "process",
      "Accept a trusted verdict and verify a reported symptom before any code or draft PR work."
    ],
    "pstack-benny-thread-rule": [
      "Benny immutable thread targeting",
      "rule",
      "Freeze source thread coordinates, check them on every post and stop if destination cannot be verified."
    ],
    "pstack-benny-marker-rule": [
      "Benny trusted triage handoff",
      "rule",
      "Accept a verdict only from the configured identity in the source thread and with exactly one allowed marker."
    ],
    "pstack-benny-child-isolation": [
      "Benny delegated-worker boundary",
      "rule",
      "Prevent child posting and isolate delegated implementation from communication credentials."
    ],
    "pstack-benny-control-adapter": [
      "Benny observable UI adapter",
      "artifact",
      "Bring up, drive, inspect read-only, record evidence, and clean up under defined IO."
    ],
    "pstack-benny-feature-map": [
      "Benny user-facing feature map",
      "artifact",
      "Reference for human navigation, stable selectors, behaviors, and evidence per feature."
    ],
    "pstack-benny-ownership-gate": [
      "Benny change ownership gate",
      "rule",
      "Verify existing fixes only, and stop when someone else has claimed work."
    ],
    "pstack-benny-accept-verdict": [
      "Check triage identity and thread",
      "step",
      "Accept only a validated handoff with the expected destination and marker."
    ],
    "pstack-benny-read-ownership": [
      "Check existing ownership or patch",
      "step",
      "Identify work already in flight or validated changes that might fix the issue."
    ],
    "pstack-benny-reproduce": [
      "Verify symptom through actual UI",
      "step",
      "Use the project map and adapter to observe the reported behavior."
    ],
    "pstack-benny-verify-existing": [
      "Check existing fix without writing",
      "step",
      "Verify an existing patch if it might solve the problem."
    ],
    "pstack-benny-draft-fix": [
      "Make bounded repair and open draft",
      "step",
      "Use constrained tooling to make a repair only after confirming prerequisites."
    ],
    "pstack-benny-freeze-thread": [
      "Freeze source thread",
      "step",
      "Read and retain the message coordinates."
    ],
    "pstack-benny-triage-dedupe": [
      "Classify and deduplicate report",
      "step",
      "Compare with the tracker and choose the supported verdict."
    ],
    "pstack-benny-record-tracker": [
      "Write tracker issue when needed",
      "step",
      "Create an issue only in the appropriate path."
    ],
    "pstack-benny-post-verdict": [
      "Verify destination and post verdict",
      "step",
      "Check the parent thread just before one response."
    ],
    "pstack-benny-compensate": [
      "Compensate verified partial failure",
      "step",
      "Undo an earlier tracker write when verdict delivery fails and verify the compensation."
    ],
    "pstack-harness-adapter-map": [
      "Pstack host compatibility map",
      "artifact",
      "Translates Cursor-specific tools and context to Claude Code equivalents or explicit unavailable paths."
    ],
    "pstack-layered-guard-policy": [
      "Pstack layered guard policy",
      "rule",
      "Cross-check independent evidence, encode permissions, and make failure explicit before advancing."
    ],
    "pstack-chartbound-module": [
      "Pstack ChartBound module",
      "artifact",
      "TLA+ module generated to bound continued exploration after a failed property."
    ],
    "pstack-chartrun-module": [
      "Pstack ChartRun module",
      "artifact",
      "TLA+ module generated to emit visited-state invariant markers for rendering."
    ],
    "pstack-tlc-evidence": [
      "TLC check output",
      "artifact",
      "Framed verdicts, formal states, and graph exports used to build a statechart."
    ]
  },
  "claims": [
    [
      "lauren-tan",
      "author_of",
      "pstack",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "pstack-01548-snapshot",
      "evaluates",
      "pstack",
      "observation",
      [
        "r02",
        "s01",
        "s10"
      ],
      {
        "version": "0.15.48",
        "license": "MIT",
        "sampling": "Near-duplicate TLA+ fixtures and unit tests sampled."
      }
    ],
    [
      "pstack",
      "applies",
      "agent-skills-format",
      "description",
      [
        "r04"
      ],
      {
        "layout": "SKILL.md with YAML and optional references and scripts. Playbooks directory belongs to poteto-mode."
      }
    ],
    [
      "pstack",
      "enforces",
      "pstack-explicit-invocation",
      "description",
      [
        "r05",
        "r08"
      ],
      {
        "exception": "setup-pstack may load from user's text."
      }
    ],
    [
      "pstack-poteto-mode",
      "uses",
      "pstack-routing-description-index",
      "description",
      [
        "r06",
        "r69"
      ]
    ],
    [
      "pstack-poteto-help",
      "uses",
      "pstack-routing-description-index",
      "description",
      [
        "r06",
        "r67"
      ],
      {
        "scope": "Choose and describe a skill; leave actual paid execution to the user to initiate."
      }
    ],
    [
      "pstack",
      "enforces",
      "pstack-separate-executable-script",
      "description",
      [
        "r07",
        "s09"
      ]
    ],
    [
      "pstack",
      "has_part",
      "pstack-principle-catalog",
      "description",
      [
        "r09",
        "r10",
        "r128",
        "s03"
      ]
    ],
    [
      "pstack",
      "has_part",
      "pstack-verb-catalog",
      "description",
      [
        "r40",
        "r128",
        "s01"
      ]
    ],
    [
      "pstack-verb-catalog",
      "uses",
      "pstack-principle-catalog",
      "description",
      [
        "r09",
        "r40"
      ],
      {
        "reuse": "Link canonical principles by name; index reused in poteto-mode."
      }
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-how-skill",
      "description",
      [
        "r41"
      ]
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-why-skill",
      "description",
      [
        "r42"
      ],
      {
        "evidence": "Commits, PR discussions and scope-limited inference."
      }
    ],
    [
      "pstack-teach-skill",
      "invokes",
      "pstack-how-skill",
      "description",
      [
        "r43"
      ],
      {
        "parallelism": "How and why investigated independently."
      }
    ],
    [
      "pstack-teach-skill",
      "invokes",
      "pstack-why-skill",
      "description",
      [
        "r43"
      ]
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-teach-skill",
      "description",
      [
        "r43"
      ]
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-recall-skill",
      "description",
      [
        "r44"
      ]
    ],
    [
      "pstack-blast-radius-skill",
      "evaluates",
      "change-blast-radius",
      "description",
      [
        "r45"
      ],
      {
        "evidence_scale": "Five ranks from unsupported self-report through live reproduction."
      }
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-blast-radius-skill",
      "description",
      [
        "r45"
      ]
    ],
    [
      "pstack-design-arena",
      "uses",
      "pstack-arena-rubric",
      "description",
      [
        "r46"
      ],
      {
        "judging": "Different vendor from parent; candidate attempts share brief and have separate worktrees."
      }
    ],
    [
      "pstack-design-arena",
      "applies",
      "pstack-arena-graft",
      "description",
      [
        "r46"
      ]
    ],
    [
      "pstack-swarm",
      "uses",
      "parallel-lanes",
      "description",
      [
        "r47"
      ],
      {
        "scope": "Workers take distinct slices and report PASS, ISSUES or BLOCKED. Aggregate evidence without selecting a base."
      }
    ],
    [
      "pstack-interrogate",
      "uses",
      "worker-verifier-separation",
      "description",
      [
        "r48"
      ],
      {
        "gate": "Retain functional review findings after independent rerun; document rejected claims and why."
      }
    ],
    [
      "pstack-blind-skill-eval",
      "applies",
      "two-arm-skill-evaluation",
      "description",
      [
        "r49"
      ],
      {
        "scope": "Blind arms; inspect real file-opening behavior in transcripts, not descriptions."
      }
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-unslop",
      "description",
      [
        "r50"
      ]
    ],
    [
      "pstack-no-comments-principle",
      "invokes",
      "pstack-comment-sicko",
      "description",
      [
        "r51",
        "r86"
      ],
      {
        "exceptions": "License notices, public docs and proven external-dependency surprises."
      }
    ],
    [
      "pstack-technical-writing",
      "uses",
      "pstack-unslop",
      "description",
      [
        "r52"
      ],
      {
        "additional_standards": [
          "Diátaxis",
          "Google developer style",
          "Simplified Technical English",
          "Global English"
        ]
      }
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-user-communication-skills",
      "description",
      [
        "r53"
      ],
      {
        "members": [
          "bro",
          "ketchup",
          "ketchup-video"
        ]
      }
    ],
    [
      "pstack-test-driven-development",
      "uses",
      "software-behavior-test",
      "description",
      [
        "r54"
      ],
      {
        "scope": "Start with smallest failing regression check and favor a real command over brittle mocks."
      }
    ],
    [
      "pstack-create-verification",
      "implements",
      "pstack-project-verification-generator",
      "description",
      [
        "r56"
      ]
    ],
    [
      "pstack-maintain-verification",
      "modifies",
      "pstack-create-verification",
      "description",
      [
        "r57"
      ],
      {
        "prerequisites": "Parallel read-only audits and one mandatory live run. Outcome clean, changed or blocked."
      }
    ],
    [
      "pstack-formal-verification-generation",
      "uses",
      "formal-verification",
      "description",
      [
        "r58"
      ],
      {
        "scope": "Select model check, SMT, or proof; deliberately demonstrate a failing model."
      }
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-automate-me",
      "description",
      [
        "r60"
      ],
      {
        "scope": "Active workspace transcript only; avoid single-conversation overfit."
      }
    ],
    [
      "pstack-reflect",
      "produces",
      "design-decision-context",
      "description",
      [
        "r61"
      ],
      {
        "outcomes": [
          "Accepted",
          "Rejected",
          "Backlog"
        ],
        "constraint": "No editing without approval."
      }
    ],
    [
      "pstack-correct",
      "addresses",
      "agent-configuration-decay",
      "description",
      [
        "r62",
        "r124"
      ],
      {
        "order": [
          "architecture",
          "types",
          "actionable lint or CI",
          "test",
          "prose"
        ],
        "input": "Commit, revert and review patterns."
      }
    ],
    [
      "pstack-setup",
      "produces",
      "pstack-model-policy",
      "description",
      [
        "r63"
      ]
    ],
    [
      "pstack-figure-it-out",
      "supports",
      "explicit-workflow-graph",
      "description",
      [
        "r64"
      ],
      {
        "cycle": "Frame, design, execute, retain audit, verify."
      }
    ],
    [
      "pstack-poteto-mode",
      "records",
      "pstack-show-work-log",
      "description",
      [
        "r65",
        "s09"
      ],
      {
        "format": "Append-only TSV with escaping for spreadsheet-safe reading."
      }
    ],
    [
      "pstack-verb-catalog",
      "contains",
      "pstack-prompt-refinement",
      "description",
      [
        "r66"
      ],
      {
        "meaning": "Sharpen rewrites a request; reframe supplies verified professional vocabulary."
      }
    ],
    [
      "pstack-verb-catalog",
      "applies",
      "pstack-webhook-credential-policy",
      "description",
      [
        "r68"
      ]
    ],
    [
      "pstack",
      "has_part",
      "pstack-poteto-mode",
      "description",
      [
        "r69",
        "r128",
        "s04"
      ]
    ],
    [
      "pstack-poteto-mode",
      "uses",
      "pstack-principle-catalog",
      "description",
      [
        "r09",
        "r69"
      ]
    ],
    [
      "pstack-poteto-mode",
      "uses",
      "pstack-playbook-catalog",
      "description",
      [
        "r69",
        "r72",
        "s04"
      ]
    ],
    [
      "pstack-poteto-mode",
      "enforces",
      "pstack-worker-contract",
      "description",
      [
        "r70",
        "s04"
      ],
      {
        "boundaries": "Use kickoff acceptance bar. Pause for irreversible or external actions. PRs follow a structured brief template."
      }
    ],
    [
      "pstack-poteto-mode",
      "applies",
      "model-capability-routing",
      "description",
      [
        "r71",
        "s04"
      ]
    ],
    [
      "pstack-poteto-mode",
      "uses",
      "pstack-model-policy",
      "description",
      [
        "r63",
        "r71"
      ],
      {
        "default": "Opus 5.5 for code, prose, judgment. Mechanical edits use a lower tier. Diverse panels draw cross-vendor.",
        "fable_condition": "Outside review, explicit request or after two failed Opus runs with same brief."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-diagnosis-playbooks",
      "description",
      [
        "r73"
      ]
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-build-playbooks",
      "description",
      [
        "r74"
      ],
      {
        "baseline_mapping": {
          "bug-fix": "reproduction",
          "feature": "data shape",
          "refactor": "characterization",
          "performance": "measured baseline"
        }
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-hillclimb",
      "description",
      [
        "r75"
      ],
      {
        "invariant": "Freeze validated measurement and log every attempt."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-prototype",
      "description",
      [
        "r76"
      ],
      {
        "local_override": "Disposable code values speed over refinements; selected direction goes to the feature playbook."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-visual-parity",
      "description",
      [
        "r77"
      ]
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-meta-playbooks",
      "description",
      [
        "r78"
      ]
    ],
    [
      "pstack-meta-playbooks",
      "contains",
      "pstack-blind-skill-eval",
      "description",
      [
        "r49",
        "r78"
      ]
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-babysit",
      "description",
      [
        "r79"
      ],
      {
        "order": [
          "conflicts",
          "review threads",
          "CI"
        ],
        "mode": [
          "drive",
          "threads-only",
          "check"
        ],
        "permission": "Cannot merge."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-shipping",
      "description",
      [
        "r79"
      ],
      {
        "merge_condition": "Independent verification, bottom-up order, stop at first PR without proof."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-autonomous-playbooks",
      "description",
      [
        "r80"
      ],
      {
        "types": "One goal, queue through merge, or stack handed back verified and unmerged. Recheck only changed patch IDs."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-session-handoff",
      "description",
      [
        "r81"
      ],
      {
        "roles": "Session pickup consumes authoritative decision log and safe pause persists a checkpoint and resume note."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-multi-phase-plan",
      "description",
      [
        "r82",
        "r125",
        "s03"
      ]
    ],
    [
      "pstack-multi-phase-plan",
      "consumes",
      "design-decision-context",
      "description",
      [
        "r82",
        "r125"
      ],
      {
        "precondition": "Prototype or compare designs before generating the plan. This playbook produces a plan only."
      }
    ],
    [
      "pstack-playbook-catalog",
      "contains",
      "pstack-cleanup-worktrees",
      "description",
      [
        "r83"
      ]
    ],
    [
      "pstack-cleanup-worktrees",
      "uses",
      "git-worktree",
      "description",
      [
        "r83"
      ],
      {
        "requirement": "Protect active and uncommitted checkouts and pause for a person if needed."
      }
    ],
    [
      "pstack-poteto-mode",
      "uses",
      "pstack-bugbot-pattern-catalog",
      "description",
      [
        "r84"
      ],
      {
        "evidence": "Dominion of each dismissal is confidence graded with skip/do-not-skip boundaries and a real PR."
      }
    ],
    [
      "pstack-poteto-mode",
      "invokes",
      "pstack-poteto-agent",
      "description",
      [
        "r85"
      ],
      {
        "scope": "Load full matching version of orchestrator and principles; avoid a generic delegate."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-laziness-protocol",
      "definition",
      [
        "r10",
        "r11",
        "r12"
      ],
      {
        "family": "core",
        "scope": "Prefer removal and the smallest adequate change."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-foundational-thinking",
      "definition",
      [
        "r10",
        "r11",
        "r13"
      ],
      {
        "family": "core",
        "scope": "Choose a sound data shape and analyze concurrent mutations first."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-redesign-first-principles",
      "definition",
      [
        "r10",
        "r11",
        "r14"
      ],
      {
        "family": "core",
        "scope": "Treat the new requirement as foundational to a coherent design."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-attacks-premise-rule",
      "definition",
      [
        "r10",
        "r11",
        "r15"
      ],
      {
        "family": "core",
        "scope": "Two failed shared-assumption fixes should trigger a direct assumption test."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-subtract-first",
      "definition",
      [
        "r10",
        "r11",
        "r16"
      ],
      {
        "family": "core",
        "scope": "Remove dead implementation before extending it."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-minimize-reader-load",
      "definition",
      [
        "r10",
        "r11",
        "r17"
      ],
      {
        "family": "core",
        "scope": "Reduce unnecessary indirection and carried state."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-outcome-execution",
      "definition",
      [
        "r10",
        "r11",
        "r18"
      ],
      {
        "family": "core",
        "scope": "Converge with phase boundaries on a stable target rather than every intermediate."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-experience-first",
      "definition",
      [
        "r10",
        "r11",
        "r19"
      ],
      {
        "family": "core",
        "scope": "Optimize observable user delight and polish over implementation ease."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-exhaust-design-space",
      "definition",
      [
        "r10",
        "r11",
        "r20"
      ],
      {
        "family": "core",
        "scope": "Try a small number of alternative prototypes for novel decisions."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-build-lever",
      "definition",
      [
        "r10",
        "r11",
        "r21"
      ],
      {
        "family": "core",
        "scope": "Produce rerunnable tools to do or verify nontrivial work."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-model-the-domain",
      "definition",
      [
        "r10",
        "r22",
        "r23"
      ],
      {
        "family": "architecture",
        "scope": "Encode coherent states and transitions in domain structures."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-boundary-discipline",
      "definition",
      [
        "r10",
        "r22",
        "r24"
      ],
      {
        "family": "architecture",
        "scope": "Validate outside data at boundaries and reason using trusted internal types."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-reject-impossible-state",
      "definition",
      [
        "r10",
        "r22",
        "r25"
      ],
      {
        "family": "architecture",
        "scope": "Render illegal combined states unrepresentable and parse external inputs."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-idempotent-operations",
      "definition",
      [
        "r10",
        "r22",
        "r26"
      ],
      {
        "family": "architecture",
        "scope": "Retries and recovery converge on the same state."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-retire-legacy-api",
      "definition",
      [
        "r10",
        "r22",
        "r27"
      ],
      {
        "family": "architecture",
        "scope": "Finish migration of consumers and delete obsolete entry points in one wave."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-isolate-before-serialize",
      "definition",
      [
        "r10",
        "r22",
        "r28"
      ],
      {
        "family": "architecture",
        "scope": "Separate writable state where possible and lock genuinely shared writes."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-prove-it",
      "definition",
      [
        "r10",
        "r29",
        "r30"
      ],
      {
        "family": "verification",
        "scope": "Require direct evidence of real observed behavior or stored state."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-root-causes",
      "definition",
      [
        "r10",
        "r29",
        "r31"
      ],
      {
        "family": "verification",
        "scope": "Trace the first invalid transition before patching a symptom."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-sequence-verifiable-units",
      "definition",
      [
        "r10",
        "r29",
        "r32"
      ],
      {
        "family": "verification",
        "scope": "Advance between small steps that end in evidence."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-test-behavior",
      "definition",
      [
        "r10",
        "r29",
        "r33"
      ],
      {
        "family": "verification",
        "scope": "Fail tests on behavioral regressions and preserve results across equivalent internal changes."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-explain-number",
      "definition",
      [
        "r10",
        "r29",
        "r34"
      ],
      {
        "family": "verification",
        "scope": "Name measured work, bottleneck, and alternative interpretations."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-guard-context",
      "definition",
      [
        "r10",
        "r35",
        "r36"
      ],
      {
        "family": "delegation",
        "scope": "Delegate bulk reads and keep distilled findings."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-reversible-authority",
      "definition",
      [
        "r10",
        "r35",
        "r37"
      ],
      {
        "family": "delegation",
        "scope": "Proceed with reversible work and stop for irreversible actions."
      }
    ],
    [
      "pstack-principle-catalog",
      "contains",
      "pstack-encode-lessons",
      "definition",
      [
        "r10",
        "r38",
        "r39"
      ],
      {
        "family": "meta",
        "scope": "Turn repeated guidance into enforceable architecture, types, lint, tests, or scripts."
      }
    ],
    [
      "pstack-design-arena",
      "applies",
      "pstack-exhaust-design-space",
      "description",
      [
        "r20"
      ]
    ],
    [
      "pstack-separate-executable-script",
      "applies",
      "pstack-build-lever",
      "description",
      [
        "r07"
      ]
    ],
    [
      "pstack-benchmark-checklist",
      "applies",
      "pstack-explain-number",
      "description",
      [
        "r55"
      ]
    ],
    [
      "pstack-correct",
      "applies",
      "pstack-encode-lessons",
      "description",
      [
        "r62"
      ]
    ],
    [
      "pstack-correct",
      "applies",
      "pstack-root-causes",
      "description",
      [
        "r62"
      ]
    ],
    [
      "pstack-correct",
      "applies",
      "pstack-redesign-first-principles",
      "description",
      [
        "r09"
      ]
    ],
    [
      "pstack-visual-parity",
      "applies",
      "pstack-prove-it",
      "description",
      [
        "r77"
      ]
    ],
    [
      "pstack-bugbot-pattern-catalog",
      "applies",
      "pstack-encode-lessons",
      "description",
      [
        "r84"
      ]
    ],
    [
      "pstack-worker-contract",
      "applies",
      "pstack-reversible-authority",
      "description",
      [
        "r70"
      ]
    ],
    [
      "pstack-project-verification-generator",
      "has_step",
      "pstack-verification-discover",
      "description",
      [
        "r56"
      ]
    ],
    [
      "pstack-project-verification-generator",
      "has_step",
      "pstack-verification-compose",
      "description",
      [
        "r56"
      ]
    ],
    [
      "pstack-project-verification-generator",
      "has_step",
      "pstack-verification-prove",
      "description",
      [
        "r56"
      ]
    ],
    [
      "pstack-verification-discover",
      "precedes",
      "pstack-verification-compose",
      "description",
      [
        "r56"
      ],
      {
        "workflow": "pstack-project-verification-generator"
      }
    ],
    [
      "pstack-verification-compose",
      "precedes",
      "pstack-verification-prove",
      "description",
      [
        "r56"
      ],
      {
        "workflow": "pstack-project-verification-generator"
      }
    ],
    [
      "pstack-01548-snapshot",
      "has_value",
      {
        "value": 554,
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
      "pstack-principle-catalog",
      "has_value",
      {
        "value": 24,
        "unit": "principles",
        "datatype": "integer"
      },
      "reported",
      [
        "r09"
      ],
      {
        "metric": "catalog size"
      }
    ],
    [
      "pstack-verb-catalog",
      "has_value",
      {
        "value": 32,
        "unit": "workflow skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r40"
      ],
      {
        "metric": "approximate verb skill inventory",
        "approximate": true
      }
    ],
    [
      "pstack-playbook-catalog",
      "has_value",
      {
        "value": 17,
        "unit": "files",
        "datatype": "integer"
      },
      "reported",
      [
        "r69"
      ],
      {
        "metric": "observed independent playbooks"
      }
    ],
    [
      "pstack-playbook-catalog",
      "has_value",
      {
        "value": 22,
        "unit": "entries",
        "datatype": "integer"
      },
      "reported",
      [
        "r69"
      ],
      {
        "metric": "documented names and variants"
      }
    ],
    [
      "pstack-poteto-mode",
      "uses",
      "pstack-watch-pr",
      "description",
      [
        "r87",
        "s06"
      ]
    ],
    [
      "pstack-watch-pr",
      "uses",
      "pstack-pr-number-brand",
      "description",
      [
        "r88"
      ]
    ],
    [
      "pstack-watch-pr",
      "uses",
      "pstack-ci-state",
      "description",
      [
        "r89"
      ]
    ],
    [
      "pstack-ci-state",
      "applies",
      "pstack-model-the-domain",
      "description",
      [
        "r89"
      ],
      {
        "variants": [
          "ci-failing",
          "ci-github-rejected",
          "ci-pending",
          "ci-clean"
        ]
      }
    ],
    [
      "pstack-pr-number-brand",
      "applies",
      "pstack-reject-impossible-state",
      "description",
      [
        "r88"
      ]
    ],
    [
      "pstack-watch-pr",
      "has_part",
      "pstack-github-reader",
      "description",
      [
        "r90"
      ]
    ],
    [
      "pstack-watch-pr",
      "has_part",
      "pstack-pr-decision-core",
      "description",
      [
        "r90"
      ]
    ],
    [
      "pstack-pr-decision-core",
      "applies",
      "pstack-boundary-discipline",
      "description",
      [
        "r90"
      ]
    ],
    [
      "pstack-pr-decision-core",
      "uses",
      "pstack-queue-state-machine",
      "description",
      [
        "r91"
      ],
      {
        "work_kinds": [
          "whole-stack-sweep",
          "frontier-poll"
        ]
      }
    ],
    [
      "pstack-watch-pr",
      "enforces",
      "pstack-terminal-verdict",
      "description",
      [
        "r92"
      ],
      {
        "exit_contract": "BLOCKER 2–7, TIMEOUT 5, READY/STATUS/COMPLETE 0."
      }
    ],
    [
      "pstack-queue-state-machine",
      "addresses",
      "pstack-wrong-pr-attribution",
      "description",
      [
        "r93"
      ],
      {
        "correctness": "Maintain pending rows under the actual owner rather than accumulate under a frontier."
      }
    ],
    [
      "pstack",
      "has_part",
      "pstack-statechart",
      "description",
      [
        "r59",
        "r94",
        "r111",
        "r128",
        "s05"
      ]
    ],
    [
      "pstack-statechart",
      "implements",
      "pstack-statechart-workflow",
      "description",
      [
        "r94",
        "r96",
        "r108",
        "s05"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "uses",
      "tlaplus",
      "description",
      [
        "r94"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "uses",
      "pstack-statechart-view",
      "description",
      [
        "r95"
      ],
      {
        "exports": [
          "state",
          "optional step",
          "group",
          "colors",
          "title"
        ],
        "ownership": "A person supplies meaningful labels and grouping."
      }
    ],
    [
      "pstack-chart-pin-tools",
      "uses",
      "tlc-model-checker",
      "description",
      [
        "r96"
      ],
      {
        "version": "TLC 1.7.4 with Temurin 25, one worker and pinned checking settings."
      }
    ],
    [
      "pstack-chart-judge-rules",
      "applies",
      "pstack-sequence-verifiable-units",
      "description",
      [
        "r97"
      ],
      {
        "stop": "No undecided rule or the configured distinct-state cutoff."
      }
    ],
    [
      "pstack-chart-bound-model",
      "produces",
      "pstack-chartbound-module",
      "description",
      [
        "r98"
      ],
      {
        "artifact": "Generated ChartBound module after first failure."
      }
    ],
    [
      "pstack-chart-mark-states",
      "produces",
      "pstack-chartrun-module",
      "description",
      [
        "r99"
      ],
      {
        "artifact": "ChartRun and invariant markers paired with TLC visited states."
      }
    ],
    [
      "pstack-chart-parse",
      "consumes",
      "pstack-tlc-evidence",
      "description",
      [
        "r100",
        "r101"
      ],
      {
        "inputs": "Framed messages, formal literals and DOT graph payload; parse type and rule name."
      }
    ],
    [
      "pstack-chart-choose-graph",
      "uses",
      "tlc-model-checker",
      "description",
      [
        "r102"
      ],
      {
        "large_space_path": "Construct shortest counterexample witnesses in the same graph representation."
      }
    ],
    [
      "pstack-chart-validate-view",
      "validates",
      "pstack-statechart-view",
      "description",
      [
        "r103"
      ]
    ],
    [
      "pstack-chart-label-regions",
      "uses",
      "pstack-statechart-view",
      "description",
      [
        "r104"
      ],
      {
        "derivation": "Test label predicates against recorded state combinations before simplifying."
      }
    ],
    [
      "pstack-chart-verify-regions",
      "applies",
      "pstack-prove-it",
      "description",
      [
        "r105"
      ],
      {
        "test": "Both transition sets must agree. Unmatched transition in either direction causes fallback."
      }
    ],
    [
      "pstack-chart-check-loop",
      "validates",
      "mermaid-state-diagram",
      "description",
      [
        "r106"
      ],
      {
        "scope": "Validate chart paths along infinite liveness witness loops."
      }
    ],
    [
      "pstack-chart-lift-common",
      "modifies",
      "mermaid-state-diagram",
      "description",
      [
        "r107"
      ],
      {
        "invariant": "Lift only identical outgoing transitions to the common parent."
      }
    ],
    [
      "pstack-chart-render-report",
      "produces",
      "mermaid-state-diagram",
      "description",
      [
        "r108"
      ],
      {
        "report": "Explain flattened fallback and bounds that can make an apparent deadlock inconclusive."
      }
    ],
    [
      "pstack-statechart-workflow",
      "enforces",
      "pstack-chart-worker-cleanup",
      "description",
      [
        "r109"
      ],
      {
        "note": "Worker termination supervision and atomic output publication protect separate failure paths."
      }
    ],
    [
      "pstack-counter-fixture",
      "evaluates",
      "pstack-statechart-workflow",
      "illustration",
      [
        "r110",
        "s07"
      ],
      {
        "scope": "Counter increments from zero to three. Low checked only in initial states."
      }
    ],
    [
      "pstack",
      "contains",
      "pstack-benny",
      "description",
      [
        "r112",
        "r121",
        "r128",
        "s06"
      ]
    ],
    [
      "pstack-benny",
      "has_part",
      "pstack-benny-triage",
      "description",
      [
        "r112"
      ]
    ],
    [
      "pstack-benny",
      "has_part",
      "pstack-benny-fix",
      "description",
      [
        "r112"
      ]
    ],
    [
      "pstack-benny",
      "applies",
      "pstack-layered-guard-policy",
      "description",
      [
        "r113",
        "r121",
        "r123",
        "s08",
        "s02"
      ]
    ],
    [
      "pstack-benny-post-verdict",
      "enforces",
      "pstack-benny-thread-rule",
      "description",
      [
        "r114"
      ],
      {
        "stop": "No fallback channel or root-level retry."
      }
    ],
    [
      "pstack-benny-accept-verdict",
      "enforces",
      "pstack-benny-marker-rule",
      "description",
      [
        "r115"
      ]
    ],
    [
      "pstack-benny-fix",
      "enforces",
      "pstack-benny-child-isolation",
      "description",
      [
        "r116"
      ],
      {
        "constraint": "Coordinator performs edit when write delegation cannot be isolated."
      }
    ],
    [
      "pstack-benny-reproduce",
      "uses",
      "pstack-benny-control-adapter",
      "description",
      [
        "r117"
      ]
    ],
    [
      "pstack-benny-read-ownership",
      "enforces",
      "pstack-benny-ownership-gate",
      "description",
      [
        "r118"
      ]
    ],
    [
      "pstack-benny-reproduce",
      "consumes",
      "pstack-benny-feature-map",
      "description",
      [
        "r119"
      ],
      {
        "failure": "Stop if no approved feature path is known. Prefer stable ARIA or role selectors."
      }
    ],
    [
      "pstack-benny-compensate",
      "applies",
      "pstack-idempotent-operations",
      "description",
      [
        "r120"
      ],
      {
        "verification": "Confirm reversal or record failure rather than retrying blindly."
      }
    ],
    [
      "pstack-poteto-mode",
      "uses",
      "pstack-harness-adapter-map",
      "description",
      [
        "r126"
      ],
      {
        "examples": "Task to Agent; Cursor rules to project instruction files; explicit skip for unavailable host feature."
      }
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-pin-tools",
      "description",
      [
        "r96"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-validate-view",
      "description",
      [
        "r103"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-judge-rules",
      "description",
      [
        "r97"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-bound-model",
      "description",
      [
        "r98"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-mark-states",
      "description",
      [
        "r99"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-parse",
      "description",
      [
        "r100",
        "r101"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-choose-graph",
      "description",
      [
        "r102"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-label-regions",
      "description",
      [
        "r104"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-verify-regions",
      "description",
      [
        "r105"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-flatten",
      "description",
      [
        "r105"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-check-loop",
      "description",
      [
        "r106"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-lift-common",
      "description",
      [
        "r107"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-render-report",
      "description",
      [
        "r108"
      ]
    ],
    [
      "pstack-statechart-workflow",
      "has_step",
      "pstack-chart-publish",
      "description",
      [
        "r109"
      ]
    ],
    [
      "pstack-chart-pin-tools",
      "precedes",
      "pstack-chart-judge-rules",
      "description",
      [
        "r96",
        "r97"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-validate-view",
      "precedes",
      "pstack-chart-label-regions",
      "description",
      [
        "r103",
        "r104"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-mark-states",
      "precedes",
      "pstack-chart-parse",
      "description",
      [
        "r99",
        "r100",
        "r101"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-parse",
      "precedes",
      "pstack-chart-choose-graph",
      "description",
      [
        "r101",
        "r102"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-choose-graph",
      "precedes",
      "pstack-chart-label-regions",
      "description",
      [
        "r102",
        "r104"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-label-regions",
      "precedes",
      "pstack-chart-verify-regions",
      "description",
      [
        "r104",
        "r105"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-check-loop",
      "precedes",
      "pstack-chart-lift-common",
      "description",
      [
        "r106",
        "r107"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-lift-common",
      "precedes",
      "pstack-chart-render-report",
      "description",
      [
        "r107",
        "r108"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-render-report",
      "precedes",
      "pstack-chart-publish",
      "description",
      [
        "r108",
        "r109"
      ],
      {
        "workflow": "pstack-statechart-workflow"
      }
    ],
    [
      "pstack-chart-judge-rules",
      "branches_to",
      "pstack-chart-bound-model",
      "description",
      [
        "r97",
        "r98"
      ],
      {
        "workflow": "pstack-statechart-workflow",
        "condition": "An earlier checked property has failed and exploration must remain bounded."
      }
    ],
    [
      "pstack-chart-judge-rules",
      "branches_to",
      "pstack-chart-mark-states",
      "description",
      [
        "r97",
        "r99"
      ],
      {
        "workflow": "pstack-statechart-workflow",
        "condition": "Rule judging completes under the configured bounds."
      }
    ],
    [
      "pstack-chart-verify-regions",
      "branches_to",
      "pstack-chart-flatten",
      "description",
      [
        "r105"
      ],
      {
        "workflow": "pstack-statechart-workflow",
        "condition": "Regional chart overstates or omits a modeled edge."
      }
    ],
    [
      "pstack-chart-verify-regions",
      "branches_to",
      "pstack-chart-check-loop",
      "description",
      [
        "r105",
        "r106"
      ],
      {
        "workflow": "pstack-statechart-workflow",
        "condition": "Chart edge interpretation agrees with the modeled transitions."
      }
    ],
    [
      "pstack-chart-flatten",
      "branches_to",
      "pstack-chart-check-loop",
      "description",
      [
        "r105",
        "r106"
      ],
      {
        "workflow": "pstack-statechart-workflow",
        "condition": "Use the flattened conservative representation for remaining checks."
      }
    ],
    [
      "pstack-chart-judge-rules",
      "repeats",
      "pstack-chart-judge-rules",
      "description",
      [
        "r97"
      ],
      {
        "workflow": "pstack-statechart-workflow",
        "condition": "A checked rule was decided but further undecided rules remain within scope."
      }
    ],
    [
      "pstack-benny-fix",
      "has_step",
      "pstack-benny-accept-verdict",
      "description",
      [
        "r112",
        "r115",
        "r117",
        "r118",
        "r119"
      ]
    ],
    [
      "pstack-benny-fix",
      "has_step",
      "pstack-benny-read-ownership",
      "description",
      [
        "r112",
        "r115",
        "r117",
        "r118",
        "r119"
      ]
    ],
    [
      "pstack-benny-fix",
      "has_step",
      "pstack-benny-reproduce",
      "description",
      [
        "r112",
        "r115",
        "r117",
        "r118",
        "r119"
      ]
    ],
    [
      "pstack-benny-fix",
      "has_step",
      "pstack-benny-verify-existing",
      "description",
      [
        "r112",
        "r115",
        "r117",
        "r118",
        "r119"
      ]
    ],
    [
      "pstack-benny-fix",
      "has_step",
      "pstack-benny-draft-fix",
      "description",
      [
        "r112",
        "r115",
        "r117",
        "r118",
        "r119"
      ]
    ],
    [
      "pstack-benny-accept-verdict",
      "precedes",
      "pstack-benny-read-ownership",
      "description",
      [
        "r115",
        "r118"
      ],
      {
        "workflow": "pstack-benny-fix"
      }
    ],
    [
      "pstack-benny-read-ownership",
      "branches_to",
      "pstack-benny-reproduce",
      "description",
      [
        "r117",
        "r118",
        "r119"
      ],
      {
        "workflow": "pstack-benny-fix",
        "condition": "No one owns an existing fix and the mapped feature is available."
      }
    ],
    [
      "pstack-benny-read-ownership",
      "branches_to",
      "pstack-benny-verify-existing",
      "description",
      [
        "r118"
      ],
      {
        "workflow": "pstack-benny-fix",
        "condition": "An existing PR or commit could have resolved the issue."
      }
    ],
    [
      "pstack-benny-reproduce",
      "branches_to",
      "pstack-benny-draft-fix",
      "description",
      [
        "r117"
      ],
      {
        "workflow": "pstack-benny-fix",
        "condition": "The same observable symptom is confirmed twice in the actual UI."
      }
    ],
    [
      "pstack-benny-triage",
      "has_step",
      "pstack-benny-freeze-thread",
      "description",
      [
        "r112",
        "r114",
        "r120"
      ]
    ],
    [
      "pstack-benny-triage",
      "has_step",
      "pstack-benny-triage-dedupe",
      "description",
      [
        "r112",
        "r114",
        "r120"
      ]
    ],
    [
      "pstack-benny-triage",
      "has_step",
      "pstack-benny-record-tracker",
      "description",
      [
        "r112",
        "r114",
        "r120"
      ]
    ],
    [
      "pstack-benny-triage",
      "has_step",
      "pstack-benny-post-verdict",
      "description",
      [
        "r112",
        "r114",
        "r120"
      ]
    ],
    [
      "pstack-benny-triage",
      "has_step",
      "pstack-benny-compensate",
      "description",
      [
        "r112",
        "r114",
        "r120"
      ]
    ],
    [
      "pstack-benny-freeze-thread",
      "precedes",
      "pstack-benny-triage-dedupe",
      "description",
      [
        "r112",
        "r114"
      ],
      {
        "workflow": "pstack-benny-triage"
      }
    ],
    [
      "pstack-benny-record-tracker",
      "precedes",
      "pstack-benny-post-verdict",
      "description",
      [
        "r120"
      ],
      {
        "workflow": "pstack-benny-triage"
      }
    ],
    [
      "pstack-benny-triage-dedupe",
      "branches_to",
      "pstack-benny-record-tracker",
      "description",
      [
        "r112",
        "r120"
      ],
      {
        "workflow": "pstack-benny-triage",
        "condition": "A new tracker issue is warranted."
      }
    ],
    [
      "pstack-benny-triage-dedupe",
      "branches_to",
      "pstack-benny-post-verdict",
      "description",
      [
        "r112"
      ],
      {
        "workflow": "pstack-benny-triage",
        "condition": "Use the existing record or verdict without a new issue."
      }
    ],
    [
      "pstack-benny-post-verdict",
      "branches_to",
      "pstack-benny-compensate",
      "description",
      [
        "r120"
      ],
      {
        "workflow": "pstack-benny-triage",
        "condition": "A tracker write succeeded but verdict delivery failed."
      }
    ],
    [
      "pstack-chart-judge-rules",
      "has_value",
      {
        "value": 100000,
        "unit": "distinct states",
        "datatype": "integer"
      },
      "reported",
      [
        "r97",
        "r98"
      ],
      {
        "metric": "cutoff for repeated judging"
      }
    ],
    [
      "pstack-chart-choose-graph",
      "has_value",
      {
        "value": 500,
        "unit": "states",
        "datatype": "integer"
      },
      "reported",
      [
        "r102"
      ],
      {
        "metric": "above this threshold use shortest counterexample paths"
      }
    ],
    [
      "pstack-counter-fixture",
      "has_value",
      {
        "value": 4,
        "unit": "states",
        "datatype": "integer"
      },
      "reported",
      [
        "r110"
      ],
      {
        "metric": "model reachability"
      }
    ],
    [
      "pstack-counter-fixture",
      "has_value",
      {
        "value": 3,
        "unit": "arrows",
        "datatype": "integer"
      },
      "reported",
      [
        "r110"
      ],
      {
        "metric": "rendered model steps"
      }
    ],
    [
      "tlc-model-checker",
      "produces",
      "pstack-tlc-evidence",
      "description",
      [
        "r99",
        "r100",
        "r101"
      ]
    ],
    [
      "pstack-idempotent-operations",
      "applies",
      "idempotent-state-operation",
      "definition",
      [
        "r26"
      ]
    ],
    [
      "pstack-isolate-before-serialize",
      "applies",
      "shared-resource-serialization",
      "definition",
      [
        "r28"
      ],
      {
        "scope": "When a shared write is a real invariant and separate state cannot satisfy it."
      }
    ],
    [
      "pstack-chart-bound-model",
      "repeats",
      "pstack-chart-judge-rules",
      "description",
      [
        "r97",
        "r98"
      ],
      {
        "workflow": "pstack-statechart-workflow",
        "condition": "The bound is generated and remaining rules still need judgment."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and repository link."
    ],
    "r127": [
      "metadata",
      "Vault classification and repository link."
    ],
    "r03": [
      "navigation",
      "Reading sequence, section introduction, topic and companion links."
    ],
    "r122": [
      "navigation",
      "Reading sequence, section introduction, topic and companion links."
    ],
    "s11": [
      "navigation",
      "Reading sequence, section introduction, topic and companion links."
    ],
    "s12": [
      "navigation",
      "Reading sequence, section introduction, topic and companion links."
    ],
    "s13": [
      "navigation",
      "Reading sequence, section introduction, topic and companion links."
    ],
    "s14": [
      "navigation",
      "Reading sequence, section introduction, topic and companion links."
    ]
  },
  "raw_sha256": "43eb4bfd546a626dc96bd22b17d1a3b0d71d528e6e80b6b4f7adfdd787e90100",
  "summary_sha256": "5e118fdeb0150fd2463a5e32bffbcdc28bb5147375a3f6b8a74c95540d89caa0"
}
-->
