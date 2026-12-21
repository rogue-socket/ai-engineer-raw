---
type: kg-source
kg_id: tan-all-code-is-slop-2026
document_key: "youtube:O_zcc6Xl12g"
raw_sha256: 91af1b16bc341bbd953d6fc5748b94a6d23cd17e10f78bba9ea2374f665d0458
summary_sha256: e1271748128fc3654e8f3cdfa90078fe7f00aeb45ad23496262c342373aabab9
source_kind: talk
tags: ["kg/source", "source/talk", "topic/verification", "topic/code-review", "topic/software-factories"]
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g"
published: "2026-11-14"
---
# All Code Is Slop (Except Mine) — Combined

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Raw note]] · [[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Structured note]]

[Published source](https://www.youtube.com/watch?v=O_zcc6Xl12g)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] · recommendation · condition = Build quality gates before scaling agent generation. · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r13|r13]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s03|s03]] ^a-1f6778a73c1a
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/deterministic-guardrail|Deterministic guardrail]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r10|r10]] [[#Evidence r13|r13]] [[#Evidence s03|s03]] [[#Evidence s10|s10]] ^a-5cded127b7dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-agent-rules|Repository agent rules]] · recommendation · role = Lighter guidance above executable constraints. · [[#Evidence r10|r10]] [[#Evidence r13|r13]] [[#Evidence s03|s03]] ^a-317c06273a4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/codebase-gardening|Codebase gardening]] · recommendation · reason = Agents copy current patterns; automation amplifies existing failures. · [[#Evidence r04|r04]] [[#Evidence r07|r07]] [[#Evidence s02|s02]] [[#Evidence s04|s04]] ^a-254f88e31901
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/human-attention-budget|Human attention budget]] · recommendation · tradeoff = Checks take engineering investment; rigid rules can reduce flexibility. · [[#Evidence r04|r04]] [[#Evidence r18|r18]] [[#Evidence s10|s10]] [[#Evidence s11|s11]] ^a-7a9e3d8e1027
- [[AI Engineer - Knowledge Graph/Graph/Entities/useeffect-product-rule|Product useEffect restriction]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/nuance-trap|Nuance trap]] · illustration · rule = Restrict useEffect in product code to eliminate repeated misuse. · [[#Evidence r05|r05]] [[#Evidence s08|s08]] ^a-0823273ae64b
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot|Grokbot]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dune-framework|Dune]] · reported · [[#Evidence r08|r08]] [[#Evidence s05|s05]] ^a-0de03b576520
- [[AI Engineer - Knowledge Graph/Graph/Entities/dune-framework|Dune]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/electron|Electron]] · description · [[#Evidence r08|r08]] ^a-8ad5f93c0d6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/dune-framework|Dune]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-boundary|Architecture boundary]] · reported · example = Separate main/renderer directories and block cross-imports with dependency and lint checks. · [[#Evidence r08|r08]] [[#Evidence s05|s05]] ^a-c155dd0e941f
- [[AI Engineer - Knowledge Graph/Graph/Entities/react-electron-architecture-mismatch|React–Electron architecture mismatch]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/feedback-cycle-time|Feedback cycle time]] · illustration · scope = Agent timer workarounds contributed to garbage collection and application lag in the cited example. · [[#Evidence r09|r09]] ^a-6b2a4721c395
- [[AI Engineer - Knowledge Graph/Graph/Entities/executable-constraint-adoption|Executable constraint adoption]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/deterministic-guardrail|Deterministic guardrail]] · recommendation · examples = Lint rules, type checks and architecture boundaries. · [[#Evidence r10|r10]] [[#Evidence s10|s10]] ^a-e67961ee6086
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-comment-policy|Grokbot comment policy]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/nuance-trap|Nuance trap]] · recommendation · example = Grokbot reported banning 99% of comments and using lint errors to direct fixes. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-a04d6860bfd3
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime-verification|Application runtime verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/app-feature-map|Application feature map]] · recommendation · [[#Evidence r15|r15]] [[#Evidence s09|s09]] ^a-7759fced9ccd
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime-verification|Application runtime verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reusable-agent-cli|Reusable agent CLI]] · recommendation · reason = Testable runtime checks with lower token overhead. · [[#Evidence r15|r15]] [[#Evidence s09|s09]] ^a-3f64c20e794a
- [[AI Engineer - Knowledge Graph/Graph/Entities/formal-verification|Formal verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tla-plus|TLA+]] · illustration · scope = Multi-platform behavior such as notifications. · [[#Evidence r16|r16]] [[#Evidence s09|s09]] ^a-282ea89b393f
- [[AI Engineer - Knowledge Graph/Graph/Entities/formal-verification|Formal verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/lean|Lean]] · illustration · scope = Properties such as virtualization jitter. · [[#Evidence r16|r16]] [[#Evidence s09|s09]] ^a-5d886e2c85ef
- [[AI Engineer - Knowledge Graph/Graph/Entities/property-based-ui-testing|Property-based UI testing]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bombadil|Bombadil]] · illustration · [[#Evidence r16|r16]] [[#Evidence s09|s09]] ^a-623267e75742
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/state-chart|State chart]] · illustration · scope = State-chart skill in the plugin. · [[#Evidence r17|r17]] [[#Evidence s06|s06]] ^a-4ad87dce8f2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/artifact-based-review|Artifact-based review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/state-chart|State chart]] · recommendation · [[#Evidence r17|r17]] [[#Evidence s06|s06]] ^a-e3c198b6061a
- [[AI Engineer - Knowledge Graph/Graph/Entities/artifact-based-review|Artifact-based review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-recording|Verification recording]] · recommendation · [[#Evidence r17|r17]] [[#Evidence s06|s06]] ^a-9d396042d343
- [[AI Engineer - Knowledge Graph/Graph/Entities/product-engineer-role|Product engineer role]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/codebase-gardening|Codebase gardening]] · recommendation · role = Engineer shapes constraints and evidence at higher coding volume. · [[#Evidence r18|r18]] ^a-0fcd4e17c838
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot|Grokbot]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] · reported · [[#Evidence r06|r06]] ^a-58e843c0bec4
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-fuzz-build|Exercise released build]] · description · [[#Evidence r06|r06]] ^a-fd3e53b43e89
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] · description · [[#Evidence r06|r06]] ^a-22e03e55a106
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-ship-repair|Merge checked repair]] · description · [[#Evidence r06|r06]] ^a-2f78eda27b63
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-fuzz-build|Exercise released build]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] · condition = A post-release exercise finds a bug. · [[#Evidence r06|r06]] ^a-110a20c68b9a
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · description · [[#Evidence r06|r06]] ^a-e7d54a6a8286
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-ship-repair|Merge checked repair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] · condition = Underlying foundation and verification sufficiently strong. · [[#Evidence r06|r06]] ^a-26c1fd97919f
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] · reported · [[#Evidence r02|r02]] [[#Evidence r19|r19]] [[#Evidence s07|s07]] ^a-b53d12439fa0
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/merged-pr-throughput|Merged PR throughput]] · reported · scope = Speaker reported daily releases and improved startup, typing and chat interaction; no isolated causal estimate. · [[#Evidence r02|r02]] [[#Evidence r19|r19]] [[#Evidence s07|s07]] ^a-438e3b1556fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 3000 PRs/month · reported · condition = Tan personal report · [[#Evidence r02|r02]] ^a-f431d12d275f
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 11000 PRs/month · reported · condition = Grokbot team · [[#Evidence r02|r02]] [[#Evidence r19|r19]] [[#Evidence s07|s07]] ^a-12c08799a15d
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 227 contributors · reported · condition = Grokbot team · [[#Evidence r02|r02]] [[#Evidence r19|r19]] [[#Evidence s07|s07]] ^a-b9a9c3825970
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 0.5 % revert rate · reported · condition = Approximate, Grokbot team · [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-98629e2e9a4a
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **has value** 70 % of daily tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/verification-token-budget|Verification token budget]] · condition = Approximate peer report after six months. · [[#Evidence r14|r14]] ^a-d90f2cc0840d
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-token-budget|Verification token budget]] · reported · [[#Evidence r14|r14]] ^a-5a398cf7c4de

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-1f6778a73c1a|a-1f6778a73c1a]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-1f6778a73c1a|a-1f6778a73c1a]] [[#^a-5cded127b7dd|a-5cded127b7dd]] [[#^a-b53d12439fa0|a-b53d12439fa0]] [[#^a-438e3b1556fb|a-438e3b1556fb]] [[#^a-f431d12d275f|a-f431d12d275f]] [[#^a-12c08799a15d|a-12c08799a15d]] [[#^a-b9a9c3825970|a-b9a9c3825970]] [[#^a-98629e2e9a4a|a-98629e2e9a4a]]
- r03 · Raw 13–13 · 1. Coding Agents & How to Use AI for Coding · [[#Evidence r03|evidence]] for [[#^a-1f6778a73c1a|a-1f6778a73c1a]]
- r04 · Raw 15–15 · 1. Coding Agents & How to Use AI for Coding · [[#Evidence r04|evidence]] for [[#^a-254f88e31901|a-254f88e31901]] [[#^a-7a9e3d8e1027|a-7a9e3d8e1027]]
- r05 · Raw 17–17 · 1. Coding Agents & How to Use AI for Coding · [[#Evidence r05|evidence]] for [[#^a-0823273ae64b|a-0823273ae64b]]
- r06 · Raw 19–19 · 1. Coding Agents & How to Use AI for Coding · [[#Evidence r06|evidence]] for [[#^a-58e843c0bec4|a-58e843c0bec4]] [[#^a-fd3e53b43e89|a-fd3e53b43e89]] [[#^a-22e03e55a106|a-22e03e55a106]] [[#^a-2f78eda27b63|a-2f78eda27b63]] [[#^a-110a20c68b9a|a-110a20c68b9a]] [[#^a-e7d54a6a8286|a-e7d54a6a8286]] [[#^a-26c1fd97919f|a-26c1fd97919f]]
- r07 · Raw 24–24 · 2. Engineering Setups & Codebase Architecture ("Gardening") · [[#Evidence r07|evidence]] for [[#^a-254f88e31901|a-254f88e31901]]
- r08 · Raw 26–26 · 2. Engineering Setups & Codebase Architecture ("Gardening") · [[#Evidence r08|evidence]] for [[#^a-0de03b576520|a-0de03b576520]] [[#^a-8ad5f93c0d6a|a-8ad5f93c0d6a]] [[#^a-c155dd0e941f|a-c155dd0e941f]]
- r09 · Raw 28–28 · 2. Engineering Setups & Codebase Architecture ("Gardening") · [[#Evidence r09|evidence]] for [[#^a-6b2a4721c395|a-6b2a4721c395]]
- r10 · Raw 33–33 · 3. Prompting, Rules, Comments & Markdown Pitfalls · [[#Evidence r10|evidence]] for [[#^a-5cded127b7dd|a-5cded127b7dd]] [[#^a-317c06273a4e|a-317c06273a4e]] [[#^a-e67961ee6086|a-e67961ee6086]]
- r11 · Raw 35–35 · 3. Prompting, Rules, Comments & Markdown Pitfalls · [[#Evidence r11|evidence]] for [[#^a-a04d6860bfd3|a-a04d6860bfd3]]
- r12 · Raw 37–37 · 3. Prompting, Rules, Comments & Markdown Pitfalls · [[#Evidence r12|evidence]] for [[#^a-a04d6860bfd3|a-a04d6860bfd3]]
- r13 · Raw 42–42 · 4. Harnesses, Scaffolding & Verification Loops · [[#Evidence r13|evidence]] for [[#^a-1f6778a73c1a|a-1f6778a73c1a]] [[#^a-5cded127b7dd|a-5cded127b7dd]] [[#^a-317c06273a4e|a-317c06273a4e]]
- r14 · Raw 44–44 · 4. Harnesses, Scaffolding & Verification Loops · [[#Evidence r14|evidence]] for [[#^a-d90f2cc0840d|a-d90f2cc0840d]] [[#^a-5a398cf7c4de|a-5a398cf7c4de]]
- r15 · Raw 46–46 · 4. Harnesses, Scaffolding & Verification Loops · [[#Evidence r15|evidence]] for [[#^a-7759fced9ccd|a-7759fced9ccd]] [[#^a-3f64c20e794a|a-3f64c20e794a]]
- r16 · Raw 48–48 · 4. Harnesses, Scaffolding & Verification Loops · [[#Evidence r16|evidence]] for [[#^a-282ea89b393f|a-282ea89b393f]] [[#^a-5d886e2c85ef|a-5d886e2c85ef]] [[#^a-623267e75742|a-623267e75742]]
- r17 · Raw 50–50 · 4. Harnesses, Scaffolding & Verification Loops · [[#Evidence r17|evidence]] for [[#^a-4ad87dce8f2d|a-4ad87dce8f2d]] [[#^a-e3c198b6061a|a-e3c198b6061a]] [[#^a-9d396042d343|a-9d396042d343]]
- r18 · Raw 55–55 · 5. New-Age Developers · [[#Evidence r18|evidence]] for [[#^a-7a9e3d8e1027|a-7a9e3d8e1027]] [[#^a-0fcd4e17c838|a-0fcd4e17c838]]
- r19 · Raw 57–57 · 5. New-Age Developers · [[#Evidence r19|evidence]] for [[#^a-b53d12439fa0|a-b53d12439fa0]] [[#^a-438e3b1556fb|a-438e3b1556fb]] [[#^a-12c08799a15d|a-12c08799a15d]] [[#^a-b9a9c3825970|a-b9a9c3825970]]
- s01 · Structured 19–19 · Overview · [[#Evidence s01|evidence]] for [[#^a-1f6778a73c1a|a-1f6778a73c1a]]
- s02 · Structured 23–23 · Central claim · [[#Evidence s02|evidence]] for [[#^a-1f6778a73c1a|a-1f6778a73c1a]] [[#^a-254f88e31901|a-254f88e31901]]
- s03 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-1f6778a73c1a|a-1f6778a73c1a]] [[#^a-5cded127b7dd|a-5cded127b7dd]] [[#^a-317c06273a4e|a-317c06273a4e]]
- s04 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-254f88e31901|a-254f88e31901]]
- s05 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-0de03b576520|a-0de03b576520]] [[#^a-c155dd0e941f|a-c155dd0e941f]]
- s06 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-4ad87dce8f2d|a-4ad87dce8f2d]] [[#^a-e3c198b6061a|a-e3c198b6061a]] [[#^a-9d396042d343|a-9d396042d343]]
- s07 · Structured 34–34 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-b53d12439fa0|a-b53d12439fa0]] [[#^a-438e3b1556fb|a-438e3b1556fb]] [[#^a-12c08799a15d|a-12c08799a15d]] [[#^a-b9a9c3825970|a-b9a9c3825970]] [[#^a-98629e2e9a4a|a-98629e2e9a4a]]
- s08 · Structured 35–35 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-0823273ae64b|a-0823273ae64b]]
- s09 · Structured 36–36 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-7759fced9ccd|a-7759fced9ccd]] [[#^a-3f64c20e794a|a-3f64c20e794a]] [[#^a-282ea89b393f|a-282ea89b393f]] [[#^a-5d886e2c85ef|a-5d886e2c85ef]] [[#^a-623267e75742|a-623267e75742]]
- s10 · Structured 40–40 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-5cded127b7dd|a-5cded127b7dd]] [[#^a-7a9e3d8e1027|a-7a9e3d8e1027]] [[#^a-e67961ee6086|a-e67961ee6086]]
- s11 · Structured 44–44 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-7a9e3d8e1027|a-7a9e3d8e1027]]
- s12 · Structured 48–48 · Knowledge graph · navigation · Existing topic and editions of the same talk.
- s13 · Structured 50–50 · Knowledge graph · navigation · Existing topic and editions of the same talk.
- s14 · Structured 52–52 · Knowledge graph · navigation · Existing topic and editions of the same talk.
- s15 · Structured 53–53 · Knowledge graph · navigation · Existing topic and editions of the same talk.

### Evidence r01

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI** (`[http://www.youtube.com/watch?v=O_zcc6Xl12g](http://www.youtube.com/watch?v=O_zcc6Xl12g)`), published on **2026-11-14** by **AI Engineer** (17m 32s), focusing on coding agents, engineering setups, prompting/rules, harnesses/verification scaffolding, new-age developers, and how to use AI for coding.

### Evidence r02

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · High-Level Overview · lines 7–7

> Introducing herself as **Potato** (also known as **Lauren Tan**), an engineer working on **Grokbot** at **SpaceXSI** (and previously involved in React/Cursor), she explains how she shipped **3,000 PRs** personally over the prior month—and how her Grokbot team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [​[00:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12)], [​[00:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=42)], [​[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [​[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. Her core thesis is that high-volume AI coding succeeds not through "blind trust," but by investing in **earned trust** via deterministic code constraints, strong verification, and clean architecture so agents turn "slop" into reliable software [​[01:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=85)], [​[16:59](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1019)].

### Evidence r03

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 1. Coding Agents & How to Use AI for Coding · lines 13–13

> - **Anyone can become a "coding machine":** Previously, massive output came from rare outliers (like Bret Taylor rewriting Google Maps in a weekend); now agents let developers scale output dramatically—provided quality is protected [​[00:57](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=57)], [​[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)].

### Evidence r04

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 1. Coding Agents & How to Use AI for Coding · lines 15–15

> - **Invest in the environment before automating:** If your inner coding loop produces slop, automating it just produces slop faster at high token cost [​[15:38](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=938)]. Fix the codebase and verification loop first, then scale outer-loop automation [​[15:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=912)].

### Evidence r05

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 1. Coding Agents & How to Use AI for Coding · lines 17–17

> - **Eliminate nuance traps by design:** Things requiring high nuance often produce slop when left to agents [​[05:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=333)]. For example, banning `useEffect` in general product code (restricting it to framework internals) prevents a common class of agent misuse without needing manual code review [​[05:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=339)].

### Evidence r06

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 1. Coding Agents & How to Use AI for Coding · lines 19–19

> - **Outer-loop fuzzing & auto-fix PRs:** On new releases, Grokbot spins up a **Cursor** project to fuzz the build like a real user, open fix PRs for bugs found, and auto-merge them when the underlying codebase foundation is strong enough [​[16:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=981)].

### Evidence r07

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 2. Engineering Setups & Codebase Architecture ("Gardening") · lines 24–24

> - **Codebase as a garden, not static monuments:** Code used to arrive a few PRs at a time; now hundreds of PRs arrive and agents treat the existing codebase as their biggest input [​[03:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=213)], [​[04:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=265)]. If workarounds, anti-patterns, or deprecated code sit in the repo, agents will copy them like weeds [​[04:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=274)].

### Evidence r08

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 2. Engineering Setups & Codebase Architecture ("Gardening") · lines 26–26

> - **Dune framework & directory-enforced boundaries:** Tan built **Dune** (described as roughly like Next.js for Electron apps) for Grokbot [​[05:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=304)]. To stop Electron agents from accidentally importing main-thread code into the renderer thread (causing jank/long tasks), they separate `electron-renderer` and `electron-main` directories and block cross-imports with dependency graph checks and lint rules [​[06:15](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=375)].

### Evidence r09

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 2. Engineering Setups & Codebase Architecture ("Gardening") · lines 28–28

> - **Avoiding architecture mismatches:** She points to Cursor's Electron/VS Code vs. React architecture clash, where agents reached for imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as patches—causing heavy garbage collection and lag [​[07:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=448)].

### Evidence r10

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 3. Prompting, Rules, Comments & Markdown Pitfalls · lines 33–33

> - **Prefer deterministic checks over prose rules:** When an agent makes a mistake, turning the fix into a lint rule, type constraint, or architectural boundary is far more reproducible than adding another line to `AGENTS.md` or rules files [​[03:13](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=193)].

### Evidence r11

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 3. Prompting, Rules, Comments & Markdown Pitfalls · lines 35–35

> - **Why agents misuse comments and markdown:** Agents can over-rotate on a small correction and treat it as an unbreakable dogma, or write justifications in comments/markdown/skills to rationalize shortcuts [​[07:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=420)].

### Evidence r12

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 3. Prompting, Rules, Comments & Markdown Pitfalls · lines 37–37

> - **Banning 99% of comments:** Because comments easily go stale, aren't enforced, and can act as an "escape hatch" for rationalizing hard work, Grokbot banned 99% of comments—using lint rules with clear error messages to push agents to fix root causes instead [​[08:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=501)], [​[09:01](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=541)].

### Evidence r13

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 4. Harnesses, Scaffolding & Verification Loops · lines 42–42

> Tan outlines an **inverse pyramid** for agent environments: prioritize **deterministic code/architecture constraints** and **verification** first, with **prose (rules, skills, `AGENTS.md`)** as a lighter layer on top [​[02:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=124)].

### Evidence r14

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 4. Harnesses, Scaffolding & Verification Loops · lines 44–44

> - **High token share on verification:** Citing a peer ("Cindy") whose verification spend rose to ~70% of daily tokens over six months, Tan notes that most of her own token usage goes to verification—and that agents make formerly expensive verification techniques practical [​[11:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=711)], [​[12:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=730)], [​[12:45](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=765)].

### Evidence r15

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 4. Harnesses, Scaffolding & Verification Loops · lines 46–46

> - **Runtime verification, feature maps & custom CLIs:** Give agents ways to run and inspect the app themselves (such as Chrome DevTools protocol), paired with a **feature map** (shared user-facing vocabulary for UI elements) and reusable **custom CLIs** inside skills to cut token costs and stay testable [​[10:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=602)], [​[10:19](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=619)], [​[10:37](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=637)].

### Evidence r16

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 4. Harnesses, Scaffolding & Verification Loops · lines 48–48

> - **Formal verification & property-based UI testing:** Grokbot uses **TLA+** to model-check multi-device/platform flows (like notifications), **Lean** to check properties/algorithms (such as avoiding jitter/flicker in a custom virtualization library), and **Bombadil** for property-based UI testing [​[10:52](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=652)], [​[11:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=665)], [​[11:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=700)].

### Evidence r17

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 4. Harnesses, Scaffolding & Verification Loops · lines 50–50

> - **Reviewing artifacts instead of raw diffs:** With a **state chart** skill in her **pstack** plugin alongside screenshots, videos, and diagrams, code review shifts toward verifying behavior and state machines rather than manually inspecting every line of generated code [​[09:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=590)], [​[13:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=785)].

### Evidence r18

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 5. New-Age Developers · lines 55–55

> - **Changing role of the engineer:** Being a software engineer increasingly means acting like a **gardener** and **verifier**—shaping constraints, guardrails, and verification loops so high-velocity agent output stays clean, fast, and aligned with intent [​[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)], [​[04:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=258)], [​[12:55](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=775)].

### Evidence r19

[[AI Engineer - Raw/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · 5. New-Age Developers · lines 57–57

> - **High velocity without chaos:** Shipping ~11,000 PRs in a month with ~227 contributors and daily client releases still yielded better startup, typing, chat-creation, and chat-switching speed in Grokbot when backed by strong guardrails and verification [​[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [​[14:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=879)].

### Evidence s01

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Overview · lines 19–19

> A thesis on high-velocity AI coding: quality comes from architecture and deterministic verification that make bad paths hard or impossible, not from asking agents to be careful.

### Evidence s02

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Central claim · lines 23–23

> Scale agent output only after building a codebase “garden” with enforceable boundaries and strong verification. Prose rules are the weakest layer of control.

### Evidence s03

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Inverse pyramid:** deterministic architecture and verification first; rules, skills, and markdown guidance above them.

### Evidence s04

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Codebase gardening:** remove legacy patterns and workarounds that agents would otherwise copy.

### Evidence s05

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Architectural constraints:** use directories, dependency checks, type rules, and linting to remove nuance traps.

### Evidence s06

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Artifact-based review:** review screenshots, videos, diagrams, and state machines—not only generated diffs.

### Evidence s07

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Evidence and examples · lines 34–34

> - The Grokbot team reportedly shipped 11,000 PRs/month across 227 contributors with a roughly 0.5% revert rate.

### Evidence s08

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Evidence and examples · lines 35–35

> - A ban on general-product-code useEffect use removes a repeated misuse path.

### Evidence s09

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Evidence and examples · lines 36–36

> - Runtime inspection, formal methods, and property-based UI testing broaden what agents can verify.

### Evidence s10

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Practical implications · lines 40–40

> When an agent repeatedly fails in the same way, make the correct path executable or enforced. Invest verification tokens where human review cannot scale.

### Evidence s11

[[AI Engineer - Structured/All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI|Source note]] · Limitations and open questions · lines 44–44

> Strong constraints can make a codebase less flexible if designed poorly. The approach assumes enough engineering investment to build and maintain high-signal checks.

<!-- kg-data
{
  "id": "tan-all-code-is-slop-2026",
  "raw": "All Code Is Slop (Except Mine) — Lauren Tan, SpaceXSI.md",
  "title": "All Code Is Slop (Except Mine) — Combined",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=O_zcc6Xl12g",
  "published": "2026-11-14",
  "entities": {
    "lauren-tan": [
      "Lauren Tan",
      "person",
      "Engineer presenting Grokbot's agentic development constraints and verification."
    ],
    "grokbot": [
      "Grokbot",
      "system",
      "Electron application project used in Tan's case study."
    ],
    "dune-framework": [
      "Dune",
      "implementation",
      "Grokbot's Electron framework described as analogous to Next.js."
    ],
    "electron": [
      "Electron",
      "technology",
      "Desktop application technology separating renderer and main processes."
    ],
    "deterministic-guardrail": [
      "Deterministic guardrail",
      "rule",
      "An executable boundary or check applied consistently without open-ended judgment."
    ],
    "architecture-boundary": [
      "Architecture boundary",
      "rule",
      "Enforced separation restricting dependencies or operations between components."
    ],
    "codebase-gardening": [
      "Codebase gardening",
      "activity",
      "Remove misleading examples and strengthen the environment agents work within."
    ],
    "nuance-trap": [
      "Nuance trap",
      "problem",
      "Subtle implementation choice where common agent behavior leads to recurring defects."
    ],
    "useeffect-product-rule": [
      "Product useEffect restriction",
      "rule",
      "Restrict useEffect to framework internals."
    ],
    "agent-comment-policy": [
      "Grokbot comment policy",
      "rule",
      "Strongly limit potentially stale comments that rationalize behavior instead of enforcing it."
    ],
    "app-feature-map": [
      "Application feature map",
      "artifact",
      "Shared user vocabulary for features used in runtime checks."
    ],
    "reusable-agent-cli": [
      "Reusable agent CLI",
      "artifact",
      "Testable function packaged as a command for repeated use by agents."
    ],
    "agent-runtime-verification": [
      "Application runtime verification",
      "activity",
      "Run changes in a representative interface and observe behavior."
    ],
    "tla-plus": [
      "TLA+",
      "technology",
      "Temporal specification language used for modeling and checking behavior."
    ],
    "bombadil": [
      "Bombadil",
      "implementation",
      "Tool named for property-based UI testing."
    ],
    "formal-verification": [
      "Formal verification",
      "activity",
      "Use formal models or machine-checkable arguments to establish stated properties."
    ],
    "property-based-ui-testing": [
      "Property-based UI testing",
      "activity",
      "Exercise varied user sequences and check application invariants."
    ],
    "pstack": [
      "Pstack",
      "artifact",
      "Tan's coding-agent plugin with tools and skills for artifact-producing workflows."
    ],
    "state-chart": [
      "State chart",
      "artifact",
      "Graphical representation of states and transitions."
    ],
    "artifact-based-review": [
      "Artifact-based review",
      "activity",
      "Assess behavioral evidence such as state diagrams, screenshots, or recordings when reviewing work."
    ],
    "grokbot-release-fuzzing": [
      "Grokbot post-release fuzzing loop",
      "process",
      "Exercise released builds and propose checked fixes."
    ],
    "grokbot-fuzz-build": [
      "Exercise released build",
      "step",
      "Use Cursor to simulate user actions on the new build."
    ],
    "grokbot-propose-fix": [
      "Submit a repair PR",
      "step",
      "Create a fix proposal for a detected issue."
    ],
    "grokbot-ship-repair": [
      "Merge checked repair",
      "step",
      "Automatically merge qualifying repairs where safeguards are adequate."
    ],
    "inverse-pyramid-harness": [
      "Grokbot inverse-pyramid harness",
      "method",
      "Use enforceable architecture and verification as the foundation for lighter language instructions."
    ],
    "grokbot-output-report": [
      "Grokbot high-volume shipping report",
      "result",
      "Tan's reported volume, contributors, revert rate and application behavior."
    ],
    "verification-token-budget": [
      "Verification token budget",
      "metric",
      "Tokens spent on checking rather than generating changes."
    ],
    "react-electron-architecture-mismatch": [
      "React–Electron architecture mismatch",
      "problem",
      "Incompatible assumptions leading agents to timer-based workarounds with application performance effects."
    ],
    "executable-constraint-adoption": [
      "Executable constraint adoption",
      "activity",
      "Turn wanted behavior into an interface, type, or test when recurring failures appear."
    ]
  },
  "claims": [
    [
      "lauren-tan",
      "proposes",
      "inverse-pyramid-harness",
      "recommendation",
      [
        "r01",
        "r02",
        "r03",
        "r13",
        "s01",
        "s02",
        "s03"
      ],
      {
        "condition": "Build quality gates before scaling agent generation."
      }
    ],
    [
      "inverse-pyramid-harness",
      "uses",
      "deterministic-guardrail",
      "recommendation",
      [
        "r02",
        "r10",
        "r13",
        "s03",
        "s10"
      ]
    ],
    [
      "inverse-pyramid-harness",
      "uses",
      "repository-agent-rules",
      "recommendation",
      [
        "r10",
        "r13",
        "s03"
      ],
      {
        "role": "Lighter guidance above executable constraints."
      }
    ],
    [
      "inverse-pyramid-harness",
      "requires",
      "codebase-gardening",
      "recommendation",
      [
        "r04",
        "r07",
        "s02",
        "s04"
      ],
      {
        "reason": "Agents copy current patterns; automation amplifies existing failures."
      }
    ],
    [
      "inverse-pyramid-harness",
      "has_constraint",
      "human-attention-budget",
      "recommendation",
      [
        "r04",
        "r18",
        "s10",
        "s11"
      ],
      {
        "tradeoff": "Checks take engineering investment; rigid rules can reduce flexibility."
      }
    ],
    [
      "useeffect-product-rule",
      "mitigates",
      "nuance-trap",
      "illustration",
      [
        "r05",
        "s08"
      ],
      {
        "rule": "Restrict useEffect in product code to eliminate repeated misuse."
      }
    ],
    [
      "grokbot",
      "uses",
      "dune-framework",
      "reported",
      [
        "r08",
        "s05"
      ]
    ],
    [
      "dune-framework",
      "uses",
      "electron",
      "description",
      [
        "r08"
      ]
    ],
    [
      "dune-framework",
      "enforces",
      "architecture-boundary",
      "reported",
      [
        "r08",
        "s05"
      ],
      {
        "example": "Separate main/renderer directories and block cross-imports with dependency and lint checks."
      }
    ],
    [
      "react-electron-architecture-mismatch",
      "contributes_to",
      "feedback-cycle-time",
      "illustration",
      [
        "r09"
      ],
      {
        "scope": "Agent timer workarounds contributed to garbage collection and application lag in the cited example."
      }
    ],
    [
      "executable-constraint-adoption",
      "produces",
      "deterministic-guardrail",
      "recommendation",
      [
        "r10",
        "s10"
      ],
      {
        "examples": "Lint rules, type checks and architecture boundaries."
      }
    ],
    [
      "agent-comment-policy",
      "mitigates",
      "nuance-trap",
      "recommendation",
      [
        "r11",
        "r12"
      ],
      {
        "example": "Grokbot reported banning 99% of comments and using lint errors to direct fixes."
      }
    ],
    [
      "agent-runtime-verification",
      "uses",
      "app-feature-map",
      "recommendation",
      [
        "r15",
        "s09"
      ]
    ],
    [
      "agent-runtime-verification",
      "uses",
      "reusable-agent-cli",
      "recommendation",
      [
        "r15",
        "s09"
      ],
      {
        "reason": "Testable runtime checks with lower token overhead."
      }
    ],
    [
      "formal-verification",
      "uses",
      "tla-plus",
      "illustration",
      [
        "r16",
        "s09"
      ],
      {
        "scope": "Multi-platform behavior such as notifications."
      }
    ],
    [
      "formal-verification",
      "uses",
      "lean",
      "illustration",
      [
        "r16",
        "s09"
      ],
      {
        "scope": "Properties such as virtualization jitter."
      }
    ],
    [
      "property-based-ui-testing",
      "uses",
      "bombadil",
      "illustration",
      [
        "r16",
        "s09"
      ]
    ],
    [
      "pstack",
      "produces",
      "state-chart",
      "illustration",
      [
        "r17",
        "s06"
      ],
      {
        "scope": "State-chart skill in the plugin."
      }
    ],
    [
      "artifact-based-review",
      "uses",
      "state-chart",
      "recommendation",
      [
        "r17",
        "s06"
      ]
    ],
    [
      "artifact-based-review",
      "uses",
      "verification-recording",
      "recommendation",
      [
        "r17",
        "s06"
      ]
    ],
    [
      "product-engineer-role",
      "performs",
      "codebase-gardening",
      "recommendation",
      [
        "r18"
      ],
      {
        "role": "Engineer shapes constraints and evidence at higher coding volume."
      }
    ],
    [
      "grokbot",
      "uses",
      "grokbot-release-fuzzing",
      "reported",
      [
        "r06"
      ]
    ],
    [
      "grokbot-release-fuzzing",
      "has_step",
      "grokbot-fuzz-build",
      "description",
      [
        "r06"
      ]
    ],
    [
      "grokbot-release-fuzzing",
      "has_step",
      "grokbot-propose-fix",
      "description",
      [
        "r06"
      ]
    ],
    [
      "grokbot-release-fuzzing",
      "has_step",
      "grokbot-ship-repair",
      "description",
      [
        "r06"
      ]
    ],
    [
      "grokbot-fuzz-build",
      "branches_to",
      "grokbot-propose-fix",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "grokbot-release-fuzzing",
        "condition": "A post-release exercise finds a bug."
      }
    ],
    [
      "grokbot-propose-fix",
      "produces",
      "github-pull-request",
      "description",
      [
        "r06"
      ]
    ],
    [
      "grokbot-propose-fix",
      "branches_to",
      "grokbot-ship-repair",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "grokbot-release-fuzzing",
        "condition": "Underlying foundation and verification sufficiently strong."
      }
    ],
    [
      "grokbot-output-report",
      "reported_by",
      "lauren-tan",
      "reported",
      [
        "r02",
        "r19",
        "s07"
      ]
    ],
    [
      "grokbot-output-report",
      "has_metric",
      "merged-pr-throughput",
      "reported",
      [
        "r02",
        "r19",
        "s07"
      ],
      {
        "scope": "Speaker reported daily releases and improved startup, typing and chat interaction; no isolated causal estimate."
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 3000,
        "unit": "PRs/month",
        "datatype": "integer"
      },
      "reported",
      [
        "r02"
      ],
      {
        "condition": "Tan personal report"
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 11000,
        "unit": "PRs/month",
        "datatype": "integer"
      },
      "reported",
      [
        "r02",
        "r19",
        "s07"
      ],
      {
        "condition": "Grokbot team"
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 227,
        "unit": "contributors",
        "datatype": "integer"
      },
      "reported",
      [
        "r02",
        "r19",
        "s07"
      ],
      {
        "condition": "Grokbot team"
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 0.5,
        "unit": "% revert rate",
        "datatype": "decimal"
      },
      "reported",
      [
        "r02",
        "s07"
      ],
      {
        "condition": "Approximate, Grokbot team"
      }
    ],
    [
      "inverse-pyramid-harness",
      "has_value",
      {
        "value": 70,
        "unit": "% of daily tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r14"
      ],
      {
        "metric": "verification-token-budget",
        "condition": "Approximate peer report after six months."
      }
    ],
    [
      "inverse-pyramid-harness",
      "has_metric",
      "verification-token-budget",
      "reported",
      [
        "r14"
      ]
    ]
  ],
  "dispositions": {
    "s12": [
      "navigation",
      "Existing topic and editions of the same talk."
    ],
    "s13": [
      "navigation",
      "Existing topic and editions of the same talk."
    ],
    "s14": [
      "navigation",
      "Existing topic and editions of the same talk."
    ],
    "s15": [
      "navigation",
      "Existing topic and editions of the same talk."
    ]
  },
  "raw_sha256": "91af1b16bc341bbd953d6fc5748b94a6d23cd17e10f78bba9ea2374f665d0458",
  "summary_sha256": "e1271748128fc3654e8f3cdfa90078fe7f00aeb45ad23496262c342373aabab9"
}
-->
