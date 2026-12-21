---
type: kg-source
kg_id: horthy-factory-rules
document_key: "youtube:-NFMsM2y0Vk"
raw_sha256: d44c0ba58290d9d66711f0879ea65d822154a968014416d1be32151e32249fc9
summary_sha256: 5a45243927dd8e562635d1b4bee44b2c9026710624d66350cd6fcacb64038f69
source_kind: talk
tags: ["kg/source", "source/talk", "topic/software-factories", "topic/verification", "topic/code-review"]
source_url: "https://www.youtube.com/watch?v=-NFMsM2y0Vk"
published: "2026-11-23"
---
# 12 Rules for a Software Factory That Doesn't Ship Slop

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Raw note]] · [[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Structured note]]

[Published source](https://www.youtube.com/watch?v=-NFMsM2y0Vk)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/dex-horthy|Dex Horthy]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] · reported · scope = Speaker and presenter · [[#Evidence r01|r01]] [[#Evidence r02|r02]] ^a-64b42405d8cf
- [[AI Engineer - Knowledge Graph/Graph/Entities/dex-horthy|Dex Horthy]] **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/company-cofounder-role|Company co-founder]] · reported · organization = Human Layer · [[#Evidence r02|r02]] ^a-875dd0fe80a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/dex-horthy|Dex Horthy]] **has role** [[AI Engineer - Knowledge Graph/Graph/Entities/chief-executive-role|Chief executive officer]] · reported · organization = Human Layer · time = Former at the time of the talk. · [[#Evidence r02|r02]] ^a-f33691eec20f
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-organization|Factory]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/human-layer|Human Layer]] · reported · [[#Evidence r02|r02]] ^a-7b55dc7a1847
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/anti-slop-manifesto|Anti-Slop Manifesto]] · reported · scope = Co-introduced by Horthy and collaborators including swyx and Philip. · [[#Evidence r02|r02]] [[#Evidence r14|r14]] ^a-e222e72a36d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · proposal · [[#Evidence r02|r02]] [[#Evidence r14|r14]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-40851f953cc7
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/software-delivery-lifecycle|Software delivery lifecycle]] · description · scope = Automate appropriate manual execution within existing practices including issues, checks, rollouts and alerts. · [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-8027009be519
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-start-work|Start work from a signal]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence s03|s03]] ^a-ad543ed37820
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] · description · [[#Evidence r03|r03]] [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-112a86bd1293
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-revise-change|Revise candidate from feedback]] · description · [[#Evidence r05|r05]] ^a-66481aa8144a
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-start-work|Start work from a signal]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-forward-pressure|Factory forward pressure]] · proposal · [[#Evidence r04|r04]] [[#Evidence s03|s03]] ^a-be9ceec06b7a
- [[AI Engineer - Knowledge Graph/Graph/Entities/feature-request|Feature request]] **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-start-work|Start work from a signal]] · description · [[#Evidence r04|r04]] [[#Evidence s03|s03]] ^a-009275d62f5d
- [[AI Engineer - Knowledge Graph/Graph/Entities/production-incident|Production incident]] **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-start-work|Start work from a signal]] · illustration · example = An incident page comes with a candidate PR and stack trace. · [[#Evidence r04|r04]] [[#Evidence s03|s03]] [[#Evidence s08|s08]] ^a-648e57bfed87
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-back-pressure|Verification back-pressure]] · definition · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-53d6ac9d5865
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · description · [[#Evidence r05|r05]] ^a-59e28411e078
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/formal-verification|Formal verification]] · description · scope = Illustrative formal or Lean checks, alongside CI, review, tests and lint. · [[#Evidence r05|r05]] ^a-9b9db8a21dae
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-start-work|Start work from a signal]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] ^a-6b7ec4930353
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-revise-change|Revise candidate from feedback]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · condition = Feedback flags a candidate issue the agent can address. · [[#Evidence r05|r05]] ^a-6c23af2de3cd
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-revise-change|Revise candidate from feedback]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-check-change|Check candidate change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-control|Horthy's factory feedback loop]] · condition = A revised candidate is available for verification. · [[#Evidence r05|r05]] ^a-1d977c150ca4
- [[AI Engineer - Knowledge Graph/Graph/Entities/slopcodebench-talk-result|SlopCodeBench results reported in Horthy's talk]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/slopcodebench|SlopCodeBench]] · reported · [[#Evidence r06|r06]] [[#Evidence s07|s07]] ^a-be9c4f92fc89
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/short-horizon-test-optimization|Short-horizon test optimization]] · reported · examples = ['greater cyclomatic complexity and lines per symbol', 'exceptions over tuples', 'older string formatting'] · claimant = Dex Horthy · [[#Evidence r06|r06]] [[#Evidence s07|s07]] [[#Evidence s11|s11]] ^a-4ac0c35bbdf6
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/software-maintainability|Software maintainability]] · reported · condition = Agents pass short-horizon tests while eroding long-term maintainability. · [[#Evidence r06|r06]] [[#Evidence s07|s07]] [[#Evidence s11|s11]] ^a-43bb8923b8eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-pain-planning|Expected-pain planning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-likelihood|Likelihood of future change]] · definition · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-d1e7b7f90f96
- [[AI Engineer - Knowledge Graph/Graph/Entities/expected-pain-planning|Expected-pain planning]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-difficulty|Difficulty of later change]] · definition · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-86453e5bbd8f
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/expected-pain-planning|Expected-pain planning]] · recommendation · examples = Light planning for trivial changes and more planning for high-change or hard-to-reverse components like schema. · [[#Evidence r07|r07]] [[#Evidence s01|s01]] [[#Evidence s10|s10]] ^a-b471e94de227
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-show-me|Horthy's show-me skill]] · recommendation · role = Materialize proposed behavior for alignment. · [[#Evidence r08|r08]] [[#Evidence s05|s05]] [[#Evidence s08|s08]] ^a-11d7fb46e643
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-specific-verification|Repository-specific verification]] · recommendation · examples = ['browsers', 'screenshots or video', 'HTTP calls', 'compiled apps or simulators'] · distinction = Environments and control planes can be purchased. The repository-specific checks still need to be built. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence s05|s05]] [[#Evidence s08|s08]] [[#Evidence s10|s10]] ^a-27012a4007a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/gated-experiment|Gated software experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/feature-flag|Feature flag]] · recommendation · [[#Evidence r09|r09]] [[#Evidence r11|r11]] [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-ac0a9d1f06b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · recommendation · scope = Keep design rationale unified instead of dispersed across copied chats. · [[#Evidence r09|r09]] [[#Evidence s06|s06]] ^a-620c64e3aab2
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/review-cost-asymmetry|Review cost asymmetry]] · description · [[#Evidence r10|r10]] [[#Evidence s02|s02]] [[#Evidence s09|s09]] ^a-c016f440da94
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/unverified-durable-change|Unverified durable software change]] · recommendation · [[#Evidence r11|r11]] [[#Evidence s02|s02]] ^a-6c388167ae0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/unverified-durable-change|Unverified durable software change]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/software-maintainability-degradation|Software maintainability degradation]] · reported · [[#Evidence r11|r11]] ^a-cc2244dc33e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · scope = Developers own outcomes and retain understanding and accountability even with automated checks. · [[#Evidence r12|r12]] [[#Evidence s01|s01]] [[#Evidence s10|s10]] [[#Evidence s11|s11]] ^a-5c7d4493a845
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-factory-talk|12 Rules for a Software Factory That Doesn't Ship Slop]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-lint-rule|Architecture lint rule]] · recommendation · examples = Dylan Moy's rules, Factory's ESLint plugin and adapting benchmark rules. · [[#Evidence r09|r09]] ^a-a13ddb09b392
- [[AI Engineer - Knowledge Graph/Graph/Entities/slopcodebench-talk-result|SlopCodeBench results reported in Horthy's talk]] **has value** 15 percent · reported · bound = approximate lower bound · scope = Models including GPT-5.5 and Astra, across an evolving codebase. This summary does not assign an exact score to each model. · [[#Evidence r06|r06]] ^a-65dc996ecc55
- [[AI Engineer - Knowledge Graph/Graph/Entities/slopcodebench-talk-result|SlopCodeBench results reported in Horthy's talk]] **has value** 16 percent · reported · bound = approximate upper bound · scope = Models including GPT-5.5 and Astra, across an evolving codebase. This summary does not assign an exact score to each model. · [[#Evidence r06|r06]] ^a-ae47beb8a9fa

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-64b42405d8cf|a-64b42405d8cf]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-64b42405d8cf|a-64b42405d8cf]] [[#^a-875dd0fe80a9|a-875dd0fe80a9]] [[#^a-f33691eec20f|a-f33691eec20f]] [[#^a-7b55dc7a1847|a-7b55dc7a1847]] [[#^a-e222e72a36d3|a-e222e72a36d3]] [[#^a-40851f953cc7|a-40851f953cc7]] [[#^a-8027009be519|a-8027009be519]]
- r03 · Raw 13–13 · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · [[#Evidence r03|evidence]] for [[#^a-8027009be519|a-8027009be519]] [[#^a-ad543ed37820|a-ad543ed37820]] [[#^a-112a86bd1293|a-112a86bd1293]] [[#^a-6b7ec4930353|a-6b7ec4930353]]
- r04 · Raw 15–15 · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · [[#Evidence r04|evidence]] for [[#^a-ad543ed37820|a-ad543ed37820]] [[#^a-be9ceec06b7a|a-be9ceec06b7a]] [[#^a-009275d62f5d|a-009275d62f5d]] [[#^a-648e57bfed87|a-648e57bfed87]] [[#^a-6b7ec4930353|a-6b7ec4930353]]
- r05 · Raw 17–17 · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · [[#Evidence r05|evidence]] for [[#^a-112a86bd1293|a-112a86bd1293]] [[#^a-66481aa8144a|a-66481aa8144a]] [[#^a-53d6ac9d5865|a-53d6ac9d5865]] [[#^a-59e28411e078|a-59e28411e078]] [[#^a-9b9db8a21dae|a-9b9db8a21dae]] [[#^a-6b7ec4930353|a-6b7ec4930353]] [[#^a-6c23af2de3cd|a-6c23af2de3cd]] [[#^a-1d977c150ca4|a-1d977c150ca4]]
- r06 · Raw 19–19 · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · [[#Evidence r06|evidence]] for [[#^a-be9c4f92fc89|a-be9c4f92fc89]] [[#^a-4ac0c35bbdf6|a-4ac0c35bbdf6]] [[#^a-43bb8923b8eb|a-43bb8923b8eb]] [[#^a-65dc996ecc55|a-65dc996ecc55]] [[#^a-ae47beb8a9fa|a-ae47beb8a9fa]]
- r07 · Raw 24–24 · 2. Planning Calibration, Visual Alignment & Harnesses/Scaffolding · [[#Evidence r07|evidence]] for [[#^a-d1e7b7f90f96|a-d1e7b7f90f96]] [[#^a-86453e5bbd8f|a-86453e5bbd8f]] [[#^a-b471e94de227|a-b471e94de227]]
- r08 · Raw 26–26 · 2. Planning Calibration, Visual Alignment & Harnesses/Scaffolding · [[#Evidence r08|evidence]] for [[#^a-11d7fb46e643|a-11d7fb46e643]] [[#^a-27012a4007a4|a-27012a4007a4]]
- r09 · Raw 28–28 · 2. Planning Calibration, Visual Alignment & Harnesses/Scaffolding · [[#Evidence r09|evidence]] for [[#^a-27012a4007a4|a-27012a4007a4]] [[#^a-ac0a9d1f06b7|a-ac0a9d1f06b7]] [[#^a-620c64e3aab2|a-620c64e3aab2]] [[#^a-a13ddb09b392|a-a13ddb09b392]]
- r10 · Raw 33–33 · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · [[#Evidence r10|evidence]] for [[#^a-c016f440da94|a-c016f440da94]]
- r11 · Raw 35–35 · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · [[#Evidence r11|evidence]] for [[#^a-ac0a9d1f06b7|a-ac0a9d1f06b7]] [[#^a-6c388167ae0c|a-6c388167ae0c]] [[#^a-cc2244dc33e7|a-cc2244dc33e7]]
- r12 · Raw 37–37 · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · [[#Evidence r12|evidence]] for [[#^a-5c7d4493a845|a-5c7d4493a845]]
- r13 · Raw 40–40 · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · metadata · Direct link to the talk.
- r14 · Raw 44–44 · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · [[#Evidence r14|evidence]] for [[#^a-e222e72a36d3|a-e222e72a36d3]] [[#^a-40851f953cc7|a-40851f953cc7]]
- s01 · Structured 19–19 · Overview · [[#Evidence s01|evidence]] for [[#^a-40851f953cc7|a-40851f953cc7]] [[#^a-b471e94de227|a-b471e94de227]] [[#^a-5c7d4493a845|a-5c7d4493a845]]
- s02 · Structured 23–23 · Central claim · [[#Evidence s02|evidence]] for [[#^a-40851f953cc7|a-40851f953cc7]] [[#^a-c016f440da94|a-c016f440da94]] [[#^a-6c388167ae0c|a-6c388167ae0c]]
- s03 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-ad543ed37820|a-ad543ed37820]] [[#^a-112a86bd1293|a-112a86bd1293]] [[#^a-be9ceec06b7a|a-be9ceec06b7a]] [[#^a-009275d62f5d|a-009275d62f5d]] [[#^a-648e57bfed87|a-648e57bfed87]] [[#^a-53d6ac9d5865|a-53d6ac9d5865]]
- s04 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-d1e7b7f90f96|a-d1e7b7f90f96]] [[#^a-86453e5bbd8f|a-86453e5bbd8f]]
- s05 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-11d7fb46e643|a-11d7fb46e643]] [[#^a-27012a4007a4|a-27012a4007a4]]
- s06 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-ac0a9d1f06b7|a-ac0a9d1f06b7]] [[#^a-620c64e3aab2|a-620c64e3aab2]]
- s07 · Structured 34–34 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-be9c4f92fc89|a-be9c4f92fc89]] [[#^a-4ac0c35bbdf6|a-4ac0c35bbdf6]] [[#^a-43bb8923b8eb|a-43bb8923b8eb]]
- s08 · Structured 35–35 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-648e57bfed87|a-648e57bfed87]] [[#^a-11d7fb46e643|a-11d7fb46e643]] [[#^a-27012a4007a4|a-27012a4007a4]] [[#^a-ac0a9d1f06b7|a-ac0a9d1f06b7]]
- s09 · Structured 36–36 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-c016f440da94|a-c016f440da94]]
- s10 · Structured 40–40 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-b471e94de227|a-b471e94de227]] [[#^a-27012a4007a4|a-27012a4007a4]] [[#^a-5c7d4493a845|a-5c7d4493a845]]
- s11 · Structured 44–44 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-4ac0c35bbdf6|a-4ac0c35bbdf6]] [[#^a-43bb8923b8eb|a-43bb8923b8eb]] [[#^a-5c7d4493a845|a-5c7d4493a845]]
- s12 · Structured 48–48 · Knowledge graph · navigation · Legacy topical navigation.
- s13 · Structured 49–49 · Knowledge graph · navigation · Legacy topical navigation.

### Evidence r01

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory** (`[http://www.youtube.com/watch?v=-NFMsM2y0Vk](http://www.youtube.com/watch?v=-NFMsM2y0Vk)`), published on **2026-11-23** by **AI Engineer** (20m 24s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

### Evidence r02

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · High-Level Overview · lines 7–7

> **Dex Horthy** (formerly CEO/co-founder of **Human Layer**, now part of **Factory**) clarifies that he is not anti-software-factory—he argues that **software factories are fundamentally good engineering**, and that many factory practices have existed for decades [​[00:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=30)], [​[00:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=46)], [​[01:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=105)], [​[02:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=135)], [​[02:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=175)]. Drawing on data (such as the **SlopCodeBench** benchmark from the University of Wisconsin and **Gabe Waransky**'s lab, and findings from **Faros**) and co-introducing the **Anti-Slop Manifesto** (`slopmanifesto.com`) alongside collaborators like **swyx** and **Philip**, he breaks down how to scale coding agents without degrading codebases or burning out human reviewers [​[01:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=75)], [​[01:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=96)], [​[05:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=345)], [​[08:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=486)], [​[14:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=883)], [​[14:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=894)].

### Evidence r03

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · lines 13–13

> - **Pre-AI SDLC to agentic factories:** Traditional software delivery already has issue trackers, coding, tests, PRs, CI/linters, canary rollouts/feature flags, user feedback, and alerting [​[02:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=164)], [​[03:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=208)], [​[03:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=227)]. Making it agentic means replacing manual execution where appropriate while controlling two forces:

### Evidence r04

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · lines 15–15

>     - **Forward pressure:** Automatically starting work from feature requests or production incidents (e.g., arriving at a 3 a.m. page with a candidate PR alongside the stack trace) [​[04:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=251)], [​[04:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=256)].

### Evidence r05

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · lines 17–17

>     - **Back pressure:** Fast verification loops—agentic reviews/tests, strong CI, linters, or formal/lean checks—so agents can hill-climb autonomously before a human steps in [​[04:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=271)], [​[04:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=280)], [​[04:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=292)], [​[05:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=304)].

### Evidence r06

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 1. Forward Pressure, Back Pressure & Why Unattended Agents Accumulate Slop · lines 19–19

> - **Why "know your enemy" matters:** Horthy points to **SlopCodeBench** (where models like GPT-5.5 and Astra scored around ~15–16% on evolving codebases over time) to show that models often optimize for passing immediate tests rather than maintaining long-term architecture—exhibiting high cyclomatic complexity/lines per symbol, preferring exceptions over tuples in Python, reverting to older `%s` string formatting over f-strings, and compounding slop as future agents read slop-heavy code [​[01:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=75)], [​[01:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=85)], [​[06:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=387)], [​[07:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=453)], [​[07:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=470)], [​[08:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=506)], [​[08:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=524)], [​[16:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1005)].

### Evidence r07

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 2. Planning Calibration, Visual Alignment & Harnesses/Scaffolding · lines 24–24

> - **Calibrate planning to "expected pain":** Over-specifying trivial tasks wastes time, while under-specifying high-change or hard-to-reverse components (like database schemas) creates costly rework [​[10:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=607)], [​[10:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=639)], [​[10:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=650)]. Horthy weighs _how likely something is to change_ against _how hard it is to change later_ [​[10:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=639)].

### Evidence r08

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 2. Planning Calibration, Visual Alignment & Harnesses/Scaffolding · lines 26–26

> - **Visual alignment & concrete test environments:** He mentions his `show-me` skill to communicate via HTML mockups, tables, and charts rather than walls of text, and stresses giving agents real verification tools (browsers, screenshots, video, `curl`, app builds/simulators) [​[11:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=664)], [​[11:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=688)], [​[11:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=695)].

### Evidence r09

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 2. Planning Calibration, Visual Alignment & Harnesses/Scaffolding · lines 28–28

> - **Anti-slop rules, feature flags & unified forge:** He highlights linters/rule sets (such as **Dylan Moy**'s Cloudflare anti-slop rules, Factory's ESLint plugin, and forking SlopCodeBench rules), using **feature flags** (e.g., PostHog, Statsig, LaunchDarkly) to safely test risky/experimental changes, keeping design/decision context unified rather than copy-pasting agent chats across Slack/docs, and recognizing what can vs. cannot be bought off-the-shelf (VMs/dev environments, harnesses like OpenCode or Pi, control planes vs. repo-specific verification) [​[11:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=708)], [​[11:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=718)], [​[12:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=748)], [​[12:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=764)], [​[13:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=808)], [​[13:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=818)], [​[14:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=840)].

### Evidence r10

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · lines 33–33

> - **Review cost is asymmetric:** Agent swarms can generate thousands of lines of code or long docs almost for free, while human attention and review effort remain finite—slop happens when the effort to produce something is much lower than the effort required to understand or verify it [​[15:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=935)], [​[15:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=942)], [​[16:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=972)].

### Evidence r11

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · lines 35–35

> - **Slop is a tool in the right place, a liability in the wrong one:** Rapid prototyping or gated experiments behind feature flags can be great, but shipping unverified output into durable systems without taking ownership undermines maintainability and user outcomes [​[12:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=732)], [​[15:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=952)], [​[19:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1140)].

### Evidence r12

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · lines 37–37

> - **Core ethos for developers:** AI amplifies human judgment—good or bad—and automated checks/linters aren't a full substitute for human care, taste, and accountability ("outcomes over outputs," "understanding over speed," and "give a shit") [​[15:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=910)], [​[16:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=962)], [​[18:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1116)], [​[19:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1190)].

### Evidence r14

[[AI Engineer - Raw/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · 3. The New-Age Developer: Judgment, Asymmetric Review & "Slop" Responsibility · lines 44–44

> This video directly covers Dex Horthy's 12 practices for software factories, forward/back pressure loops, SlopCodeBench findings on AI-generated code quality, and the anti-slop principles for building with coding agents.

### Evidence s01

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Overview · lines 19–19

> A perspective on maintaining code quality and human understanding as agents increase software production, emphasizing feedback, proportional planning, and accountable review.

### Evidence s02

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Central claim · lines 23–23

> Scale the pressure to start work together with fast verification and sufficient human judgment; otherwise generated code and review costs accumulate.

### Evidence s03

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Forward pressure** starts work from requests or incidents; **back pressure** supplies tests, reviews, linters, and other feedback before human review.

### Evidence s04

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Key concepts and mechanisms · lines 28–28

> - Calibrate planning to expected pain: likelihood of change and difficulty of changing later.

### Evidence s05

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Key concepts and mechanisms · lines 29–29

> - Use visual artifacts and real application verification to align on behavior.

### Evidence s06

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Key concepts and mechanisms · lines 30–30

> - Keep experimental work gated and preserve the context behind decisions.

### Evidence s07

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Evidence and examples · lines 34–34

> - The talk cites SlopCodeBench to illustrate deterioration on evolving codebases and the tendency to optimize for immediate tests.

### Evidence s08

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Evidence and examples · lines 35–35

> - Candidate incident fixes, feature flags, visual mockups, and repository-specific checks illustrate the approach.

### Evidence s09

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Evidence and examples · lines 36–36

> - Generated output can be cheaper to produce than to understand and review.

### Evidence s10

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Practical implications · lines 40–40

> Match verification and planning to risk; invest in maintainable architecture and reviewer capacity as throughput increases.

### Evidence s11

[[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Source note]] · Limitations and open questions · lines 44–44

> Benchmark results and proposed rules are reported by the source; passing checks alone cannot establish long-term maintainability or user value.

<!-- kg-data
{
  "id": "horthy-factory-rules",
  "raw": "12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory.md",
  "title": "12 Rules for a Software Factory That Doesn't Ship Slop",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=-NFMsM2y0Vk",
  "published": "2026-11-23",
  "entities": {
    "dex-horthy": [
      "Dex Horthy",
      "person",
      "Software factory practitioner affiliated with Human Layer and Factory in the source."
    ],
    "human-layer": [
      "Human Layer",
      "organization",
      "Organization Horthy co-founded and formerly led, described as part of Factory."
    ],
    "factory-organization": [
      "Factory",
      "organization",
      "Developer tooling company Horthy is affiliated with in the talk."
    ],
    "horthy-factory-talk": [
      "12 Rules for a Software Factory That Doesn't Ship Slop",
      "artifact",
      "Dex Horthy's AI Engineer talk on scaling agentic software delivery and preserving quality."
    ],
    "anti-slop-manifesto": [
      "Anti-Slop Manifesto",
      "artifact",
      "Set of principles Horthy introduced with collaborators for responsible use of generated output."
    ],
    "horthy-factory-control": [
      "Horthy's factory feedback loop",
      "process",
      "Workflow that starts candidate changes from product and operational events and checks them continuously."
    ],
    "software-delivery-lifecycle": [
      "Software delivery lifecycle",
      "process",
      "Activities for initiating, implementing, verifying, releasing, and learning from a software change."
    ],
    "horthy-start-work": [
      "Start work from a signal",
      "step",
      "Launch an agent task when a feature request or incident arrives."
    ],
    "horthy-check-change": [
      "Check candidate change",
      "step",
      "Run fast automated verification against the candidate change before human review."
    ],
    "horthy-revise-change": [
      "Revise candidate from feedback",
      "step",
      "Use a verification failure to guide another implementation attempt."
    ],
    "factory-forward-pressure": [
      "Factory forward pressure",
      "concept",
      "Mechanism that automatically converts incoming signals into candidate work."
    ],
    "feature-request": [
      "Feature request",
      "artifact",
      "Request giving a candidate improvement for a product."
    ],
    "production-incident": [
      "Production incident",
      "event",
      "Operational problem that can initiate a remediation task."
    ],
    "slopcodebench": [
      "SlopCodeBench",
      "benchmark",
      "Benchmark cited for sustained model performance as a codebase evolves through successive changes."
    ],
    "slopcodebench-talk-result": [
      "SlopCodeBench results reported in Horthy's talk",
      "result",
      "Approximate reported results for models including GPT-5.5 and Astra under the evolving-codebase setup."
    ],
    "short-horizon-test-optimization": [
      "Short-horizon test optimization",
      "problem",
      "Optimizing a change to satisfy immediate tests while degrading future maintenance."
    ],
    "software-maintainability": [
      "Software maintainability",
      "concept",
      "Ability of the codebase to be understood and adapted over time."
    ],
    "expected-pain-planning": [
      "Expected-pain planning",
      "method",
      "Set planning effort using likelihood and difficulty of later changes."
    ],
    "change-likelihood": [
      "Likelihood of future change",
      "metric",
      "How likely it is that a design or component will need revision."
    ],
    "change-difficulty": [
      "Difficulty of later change",
      "metric",
      "Cost or effort required to revise a design after adoption."
    ],
    "horthy-show-me": [
      "Horthy's show-me skill",
      "implementation",
      "Skill producing visual artifacts such as HTML mockups, charts, or tables to communicate proposed work."
    ],
    "feature-flag": [
      "Feature flag",
      "rule",
      "Runtime control that selectively enables or disables a software capability."
    ],
    "repository-specific-verification": [
      "Repository-specific verification",
      "method",
      "Executable feedback tailored to a repository's required behavior and conventions."
    ],
    "design-decision-context": [
      "Design decision context",
      "artifact",
      "Reasons and trade-offs recorded alongside a design or implementation decision."
    ],
    "review-cost-asymmetry": [
      "Review cost asymmetry",
      "problem",
      "Work can be generated more cheaply than a reviewer can understand or verify it."
    ],
    "unverified-durable-change": [
      "Unverified durable software change",
      "problem",
      "Generated change enters a long-lived system without verification and ownership."
    ],
    "gated-experiment": [
      "Gated software experiment",
      "activity",
      "Exploratory change whose exposure is controlled to limit the consequences of failure."
    ],
    "software-maintainability-degradation": [
      "Software maintainability degradation",
      "outcome",
      "An enduring change makes the software less understandable or harder to adapt."
    ],
    "company-cofounder-role": [
      "Company co-founder",
      "role",
      "Person who helped establish an organization."
    ],
    "chief-executive-role": [
      "Chief executive officer",
      "role",
      "Executive responsible for leading an organization."
    ]
  },
  "claims": [
    [
      "dex-horthy",
      "author_of",
      "horthy-factory-talk",
      "reported",
      [
        "r01",
        "r02"
      ],
      {
        "scope": "Speaker and presenter"
      }
    ],
    [
      "dex-horthy",
      "has_role",
      "company-cofounder-role",
      "reported",
      [
        "r02"
      ],
      {
        "organization": "Human Layer"
      }
    ],
    [
      "dex-horthy",
      "has_role",
      "chief-executive-role",
      "reported",
      [
        "r02"
      ],
      {
        "organization": "Human Layer",
        "time": "Former at the time of the talk."
      }
    ],
    [
      "factory-organization",
      "has_part",
      "human-layer",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "horthy-factory-talk",
      "contains",
      "anti-slop-manifesto",
      "reported",
      [
        "r02",
        "r14"
      ],
      {
        "scope": "Co-introduced by Horthy and collaborators including swyx and Philip."
      }
    ],
    [
      "horthy-factory-talk",
      "proposes",
      "horthy-factory-control",
      "proposal",
      [
        "r02",
        "r14",
        "s01",
        "s02"
      ]
    ],
    [
      "agentic-software-factory",
      "modifies",
      "software-delivery-lifecycle",
      "description",
      [
        "r02",
        "r03"
      ],
      {
        "scope": "Automate appropriate manual execution within existing practices including issues, checks, rollouts and alerts."
      }
    ],
    [
      "horthy-factory-control",
      "has_step",
      "horthy-start-work",
      "description",
      [
        "r03",
        "r04",
        "s03"
      ]
    ],
    [
      "horthy-factory-control",
      "has_step",
      "horthy-check-change",
      "description",
      [
        "r03",
        "r05",
        "s03"
      ]
    ],
    [
      "horthy-factory-control",
      "has_step",
      "horthy-revise-change",
      "description",
      [
        "r05"
      ]
    ],
    [
      "horthy-start-work",
      "applies",
      "factory-forward-pressure",
      "proposal",
      [
        "r04",
        "s03"
      ]
    ],
    [
      "feature-request",
      "triggers",
      "horthy-start-work",
      "description",
      [
        "r04",
        "s03"
      ]
    ],
    [
      "production-incident",
      "triggers",
      "horthy-start-work",
      "illustration",
      [
        "r04",
        "s03",
        "s08"
      ],
      {
        "example": "An incident page comes with a candidate PR and stack trace."
      }
    ],
    [
      "horthy-check-change",
      "applies",
      "verification-back-pressure",
      "definition",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "horthy-check-change",
      "uses",
      "software-behavior-test",
      "description",
      [
        "r05"
      ]
    ],
    [
      "horthy-check-change",
      "uses",
      "formal-verification",
      "description",
      [
        "r05"
      ],
      {
        "scope": "Illustrative formal or Lean checks, alongside CI, review, tests and lint."
      }
    ],
    [
      "horthy-start-work",
      "precedes",
      "horthy-check-change",
      "description",
      [
        "r03",
        "r04",
        "r05"
      ],
      {
        "workflow": "horthy-factory-control"
      }
    ],
    [
      "horthy-check-change",
      "branches_to",
      "horthy-revise-change",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "horthy-factory-control",
        "condition": "Feedback flags a candidate issue the agent can address."
      }
    ],
    [
      "horthy-revise-change",
      "repeats",
      "horthy-check-change",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "horthy-factory-control",
        "condition": "A revised candidate is available for verification."
      }
    ],
    [
      "slopcodebench-talk-result",
      "observed_in",
      "slopcodebench",
      "reported",
      [
        "r06",
        "s07"
      ]
    ],
    [
      "horthy-factory-talk",
      "warns_about",
      "short-horizon-test-optimization",
      "reported",
      [
        "r06",
        "s07",
        "s11"
      ],
      {
        "examples": [
          "greater cyclomatic complexity and lines per symbol",
          "exceptions over tuples",
          "older string formatting"
        ],
        "claimant": "Dex Horthy"
      }
    ],
    [
      "horthy-factory-talk",
      "warns_about",
      "software-maintainability",
      "reported",
      [
        "r06",
        "s07",
        "s11"
      ],
      {
        "condition": "Agents pass short-horizon tests while eroding long-term maintainability."
      }
    ],
    [
      "expected-pain-planning",
      "uses",
      "change-likelihood",
      "definition",
      [
        "r07",
        "s04"
      ]
    ],
    [
      "expected-pain-planning",
      "uses",
      "change-difficulty",
      "definition",
      [
        "r07",
        "s04"
      ]
    ],
    [
      "horthy-factory-talk",
      "proposes",
      "expected-pain-planning",
      "recommendation",
      [
        "r07",
        "s01",
        "s10"
      ],
      {
        "examples": "Light planning for trivial changes and more planning for high-change or hard-to-reverse components like schema."
      }
    ],
    [
      "horthy-factory-talk",
      "proposes",
      "horthy-show-me",
      "recommendation",
      [
        "r08",
        "s05",
        "s08"
      ],
      {
        "role": "Materialize proposed behavior for alignment."
      }
    ],
    [
      "horthy-factory-talk",
      "proposes",
      "repository-specific-verification",
      "recommendation",
      [
        "r08",
        "r09",
        "s05",
        "s08",
        "s10"
      ],
      {
        "examples": [
          "browsers",
          "screenshots or video",
          "HTTP calls",
          "compiled apps or simulators"
        ],
        "distinction": "Environments and control planes can be purchased. The repository-specific checks still need to be built."
      }
    ],
    [
      "gated-experiment",
      "uses",
      "feature-flag",
      "recommendation",
      [
        "r09",
        "r11",
        "s06",
        "s08"
      ]
    ],
    [
      "horthy-factory-talk",
      "proposes",
      "design-decision-context",
      "recommendation",
      [
        "r09",
        "s06"
      ],
      {
        "scope": "Keep design rationale unified instead of dispersed across copied chats."
      }
    ],
    [
      "horthy-factory-talk",
      "warns_about",
      "review-cost-asymmetry",
      "description",
      [
        "r10",
        "s02",
        "s09"
      ]
    ],
    [
      "horthy-factory-talk",
      "warns_about",
      "unverified-durable-change",
      "recommendation",
      [
        "r11",
        "s02"
      ]
    ],
    [
      "unverified-durable-change",
      "contributes_to",
      "software-maintainability-degradation",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "horthy-factory-talk",
      "proposes",
      "human-engineering-judgment",
      "recommendation",
      [
        "r12",
        "s01",
        "s10",
        "s11"
      ],
      {
        "scope": "Developers own outcomes and retain understanding and accountability even with automated checks."
      }
    ],
    [
      "horthy-factory-talk",
      "proposes",
      "architecture-lint-rule",
      "recommendation",
      [
        "r09"
      ],
      {
        "examples": "Dylan Moy's rules, Factory's ESLint plugin and adapting benchmark rules."
      }
    ],
    [
      "slopcodebench-talk-result",
      "has_value",
      {
        "value": 15,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "bound": "approximate lower bound",
        "scope": "Models including GPT-5.5 and Astra, across an evolving codebase. This summary does not assign an exact score to each model."
      }
    ],
    [
      "slopcodebench-talk-result",
      "has_value",
      {
        "value": 16,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "bound": "approximate upper bound",
        "scope": "Models including GPT-5.5 and Astra, across an evolving codebase. This summary does not assign an exact score to each model."
      }
    ]
  ],
  "dispositions": {
    "r13": [
      "metadata",
      "Direct link to the talk."
    ],
    "s12": [
      "navigation",
      "Legacy topical navigation."
    ],
    "s13": [
      "navigation",
      "Legacy topical navigation."
    ]
  },
  "raw_sha256": "d44c0ba58290d9d66711f0879ea65d822154a968014416d1be32151e32249fc9",
  "summary_sha256": "5a45243927dd8e562635d1b4bee44b2c9026710624d66350cd6fcacb64038f69"
}
-->
