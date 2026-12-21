---
type: kg-source
kg_id: yan-cognition-pr-throughput-2026
document_key: "youtube:U92J5mCDLMc"
raw_sha256: 8a003d82c5d7004d57395974a85a331699b77e868d01fd32d1faee31af4bab74
summary_sha256: 34e8f6d7ffc17617f283cb77c57ea43732b8f157aa93f5c93e503e27f78dc0d2
source_kind: talk
tags: ["kg/source", "source/talk", "topic/software-factories", "topic/orchestration", "topic/verification"]
source_url: "https://www.youtube.com/watch?v=U92J5mCDLMc"
published: "2026-11-18"
---
# 40× More Merged PRs With 2.7× the Engineers

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Raw note]] · [[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Structured note]]

[Published source](https://www.youtube.com/watch?v=U92J5mCDLMc)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-throughput-comparison|Cognition merged PR comparison]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/walden-yan|Walden Yan]] · reported · [[#Evidence r01|r01]] [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-888704e1f84c
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-throughput-comparison|Cognition merged PR comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/merged-pr-throughput|Merged PR throughput]] · reported · scope = Internal comparison over roughly a year, speaker attributes gain to multiple concurrent changes and reports no quality reduction. · [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-33f36eac2329
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition|Cognition]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · reported · scope = Internal operating model with isolated environments, feedback loops and people retaining judgment. · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] ^a-5874bf0960e0
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] · illustration · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-da61fae56405
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-intake|Forward customer bug evidence]] · description · [[#Evidence r04|r04]] ^a-3f4d73d8955b
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] · description · [[#Evidence r04|r04]] ^a-6d92b0c2fcf1
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-review-merge|Review, merge and follow up]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-b063bc59853c
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-intake|Forward customer bug evidence]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/bug-reproduction-evidence|Bug reproduction evidence]] · illustration · channel = Forward customer Slack evidence to the internal agent channel. · [[#Evidence r04|r04]] ^a-7d6e155c7a7e
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-intake|Forward customer bug evidence]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] · [[#Evidence r04|r04]] ^a-f718e75f0c14
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/devin|Devin]] · reported · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-f16494ea677e
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · reported · [[#Evidence r04|r04]] ^a-b22585e756b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-recording|Verification recording]] · reported · [[#Evidence r04|r04]] ^a-cf89cd8028b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-fix-pr|Prepare fix and proof]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-review-merge|Review, merge and follow up]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-bug-to-pr|Cognition bug-to-PR loop]] · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-db665729644a
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-review-merge|Review, merge and follow up]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] · reported · condition = Human judgment when needed; review can happen in the original chat. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] ^a-3bbef1337f59
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-isolated-vm|Cognition isolated agent VM]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · reported · previous = Shared staging and live dependencies. · impact = Reduced dependence on local machines and keys. · [[#Evidence r08|r08]] [[#Evidence r11|r11]] [[#Evidence s04|s04]] ^a-2684c6a2430f
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-isolated-vm|Cognition isolated agent VM]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/docker-compose|Docker Compose]] · reported · [[#Evidence r08|r08]] [[#Evidence s04|s04]] ^a-0faf7b2224ca
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-isolated-vm|Cognition isolated agent VM]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mock-service|Mock service]] · reported · [[#Evidence r08|r08]] [[#Evidence s04|s04]] ^a-c07b4f155f4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-isolated-vm|Cognition isolated agent VM]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/integration-check|Integration check]] · illustration · example = Multiple test accounts exchange voice messages end to end inside the VM. · [[#Evidence r10|r10]] ^a-a6a13c1ebabe
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-vm-refresh|Cognition VM snapshot refresh]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/snapshot-environment|Environment snapshot]] · reported · frequency = Hourly from current code. · [[#Evidence r09|r09]] [[#Evidence s08|s08]] ^a-a6b7bf836b96
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-vm-refresh|Cognition VM snapshot refresh]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/devin|Devin]] · reported · condition = Repair broken snapshots before the next agents start. · [[#Evidence r09|r09]] [[#Evidence s08|s08]] ^a-6da266a2e5b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-gpu-tuning-run|Vera Rubin throughput job]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-job|Metric-driven agent job]] · illustration · target = Inference throughput per minute; dedicated Vera Rubin GPUs for about one week. · result = Reportedly exceeded GB300 throughput after about 8–9 suggested changes, submitted for human approval. · [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-6b3095f24c34
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-platform-parity-run|iOS-to-Android parity job]] **instance of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-job|Metric-driven agent job]] · reported · duration days = 44 · guidance = Track iOS changes and Slack, use persistent hooks and minimal human prompting. · [[#Evidence r05|r05]] [[#Evidence r07|r07]] [[#Evidence s09|s09]] ^a-c6fd0df15bff
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-platform-parity-run|iOS-to-Android parity job]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pixel-parity-check|Pixel parity verification]] · reported · [[#Evidence r07|r07]] ^a-a193bd3c08b2
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-platform-parity-run|iOS-to-Android parity job]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/merged-pr-throughput|Merged PR throughput]] · reported · reported active range = 40–50 merged PRs/day during active stretches; not period average. · [[#Evidence r07|r07]] [[#Evidence s09|s09]] ^a-2baaccdc999c
- [[AI Engineer - Knowledge Graph/Graph/Entities/devin|Devin]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · reported · scope = Cloud agents maintain test procedures as code evolves. · [[#Evidence r12|r12]] [[#Evidence s05|s05]] ^a-72c35b12f1cf
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · reported · other evidence = PRs, decision records and code changes. · examples = Daily suggestions for CI setup, linting, tests and skills. · [[#Evidence r13|r13]] [[#Evidence s05|s05]] ^a-53aba143f88d
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-improvement-loop|Factory improvement loop]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/continuous-integration|Continuous integration]] · reported · example = Node setup saved about a minute; separate lint suggestions aimed to catch roughly 20% more bugs before AI review. · [[#Evidence r13|r13]] [[#Evidence s05|s05]] ^a-07ee5a95027e
- [[AI Engineer - Knowledge Graph/Graph/Entities/walden-yan|Walden Yan]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-job|Metric-driven agent job]] · recommendation · set = Outcome metric, boundaries, telemetry, alerts, and reporting cadence. · examples = P99 latency, layout shifts or onboarding retention. · [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] [[#Evidence s03|s03]] [[#Evidence s10|s10]] ^a-fa3ed01e3c85
- [[AI Engineer - Knowledge Graph/Graph/Entities/vertical-product-pod|Vertical product pod]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · reported · size = Illustratively two to three engineers; own QA, customer feedback, product decisions and delegation. · [[#Evidence r17|r17]] [[#Evidence r18|r18]] [[#Evidence s06|s06]] ^a-cd4dc7550c02
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/team-ambition|Team ambition]] · hypothesis · speaker view = In well-functioning agent loops, team ambition can become the bottleneck; cases are organization-specific and highly resourced. · [[#Evidence r19|r19]] [[#Evidence s11|s11]] ^a-7540caba28be
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-throughput-comparison|Cognition merged PR comparison]] **has value** 40 × · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/merged-pr-throughput|Merged PR throughput]] · period = Roughly 12 months · [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-26362f3a1774
- [[AI Engineer - Knowledge Graph/Graph/Entities/cognition-throughput-comparison|Cognition merged PR comparison]] **has value** 2.7 × · reported · measurement = Engineering headcount growth · period = Roughly 12 months · [[#Evidence r02|r02]] [[#Evidence s07|s07]] ^a-a36e79d627ec

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-888704e1f84c|a-888704e1f84c]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-888704e1f84c|a-888704e1f84c]] [[#^a-33f36eac2329|a-33f36eac2329]] [[#^a-5874bf0960e0|a-5874bf0960e0]] [[#^a-26362f3a1774|a-26362f3a1774]] [[#^a-a36e79d627ec|a-a36e79d627ec]]
- r03 · Raw 11–11 · 1. Coding Agents & How Cognition Uses Them · [[#Evidence r03|evidence]] for [[#^a-5874bf0960e0|a-5874bf0960e0]] [[#^a-da61fae56405|a-da61fae56405]] [[#^a-b063bc59853c|a-b063bc59853c]] [[#^a-f16494ea677e|a-f16494ea677e]] [[#^a-db665729644a|a-db665729644a]] [[#^a-3bbef1337f59|a-3bbef1337f59]]
- r04 · Raw 13–13 · 1. Coding Agents & How Cognition Uses Them · [[#Evidence r04|evidence]] for [[#^a-da61fae56405|a-da61fae56405]] [[#^a-3f4d73d8955b|a-3f4d73d8955b]] [[#^a-6d92b0c2fcf1|a-6d92b0c2fcf1]] [[#^a-b063bc59853c|a-b063bc59853c]] [[#^a-7d6e155c7a7e|a-7d6e155c7a7e]] [[#^a-f718e75f0c14|a-f718e75f0c14]] [[#^a-f16494ea677e|a-f16494ea677e]] [[#^a-b22585e756b3|a-b22585e756b3]] [[#^a-cf89cd8028b6|a-cf89cd8028b6]] [[#^a-db665729644a|a-db665729644a]] [[#^a-3bbef1337f59|a-3bbef1337f59]]
- r05 · Raw 15–15 · 1. Coding Agents & How Cognition Uses Them · [[#Evidence r05|evidence]] for [[#^a-6b3095f24c34|a-6b3095f24c34]] [[#^a-c6fd0df15bff|a-c6fd0df15bff]]
- r06 · Raw 17–17 · 1. Coding Agents & How Cognition Uses Them · [[#Evidence r06|evidence]] for [[#^a-6b3095f24c34|a-6b3095f24c34]]
- r07 · Raw 19–19 · 1. Coding Agents & How Cognition Uses Them · [[#Evidence r07|evidence]] for [[#^a-c6fd0df15bff|a-c6fd0df15bff]] [[#^a-a193bd3c08b2|a-a193bd3c08b2]] [[#^a-2baaccdc999c|a-2baaccdc999c]]
- r08 · Raw 24–24 · 2. Engineering Setups & Infrastructure · [[#Evidence r08|evidence]] for [[#^a-2684c6a2430f|a-2684c6a2430f]] [[#^a-0faf7b2224ca|a-0faf7b2224ca]] [[#^a-c07b4f155f4e|a-c07b4f155f4e]]
- r09 · Raw 26–26 · 2. Engineering Setups & Infrastructure · [[#Evidence r09|evidence]] for [[#^a-a6b7bf836b96|a-a6b7bf836b96]] [[#^a-6da266a2e5b1|a-6da266a2e5b1]]
- r10 · Raw 28–28 · 2. Engineering Setups & Infrastructure · [[#Evidence r10|evidence]] for [[#^a-a6a13c1ebabe|a-a6a13c1ebabe]]
- r11 · Raw 30–30 · 2. Engineering Setups & Infrastructure · [[#Evidence r11|evidence]] for [[#^a-2684c6a2430f|a-2684c6a2430f]]
- r12 · Raw 35–35 · 3. Harnesses, Scaffolding & Recursive Self-Improvement · [[#Evidence r12|evidence]] for [[#^a-72c35b12f1cf|a-72c35b12f1cf]]
- r13 · Raw 37–37 · 3. Harnesses, Scaffolding & Recursive Self-Improvement · [[#Evidence r13|evidence]] for [[#^a-53aba143f88d|a-53aba143f88d]] [[#^a-07ee5a95027e|a-07ee5a95027e]]
- r14 · Raw 42–42 · 4. Prompting vs. Giving "Jobs" & Measurable Goals · [[#Evidence r14|evidence]] for [[#^a-fa3ed01e3c85|a-fa3ed01e3c85]]
- r15 · Raw 44–44 · 4. Prompting vs. Giving "Jobs" & Measurable Goals · [[#Evidence r15|evidence]] for [[#^a-fa3ed01e3c85|a-fa3ed01e3c85]]
- r16 · Raw 46–46 · 4. Prompting vs. Giving "Jobs" & Measurable Goals · [[#Evidence r16|evidence]] for [[#^a-fa3ed01e3c85|a-fa3ed01e3c85]]
- r17 · Raw 51–51 · 5. New-Age Developers & Team Structure · [[#Evidence r17|evidence]] for [[#^a-cd4dc7550c02|a-cd4dc7550c02]]
- r18 · Raw 53–53 · 5. New-Age Developers & Team Structure · [[#Evidence r18|evidence]] for [[#^a-cd4dc7550c02|a-cd4dc7550c02]]
- r19 · Raw 55–55 · 5. New-Age Developers & Team Structure · [[#Evidence r19|evidence]] for [[#^a-7540caba28be|a-7540caba28be]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-5874bf0960e0|a-5874bf0960e0]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-5874bf0960e0|a-5874bf0960e0]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-fa3ed01e3c85|a-fa3ed01e3c85]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-2684c6a2430f|a-2684c6a2430f]] [[#^a-0faf7b2224ca|a-0faf7b2224ca]] [[#^a-c07b4f155f4e|a-c07b4f155f4e]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-72c35b12f1cf|a-72c35b12f1cf]] [[#^a-53aba143f88d|a-53aba143f88d]] [[#^a-07ee5a95027e|a-07ee5a95027e]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-cd4dc7550c02|a-cd4dc7550c02]]
- s07 · Structured 35–35 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-888704e1f84c|a-888704e1f84c]] [[#^a-33f36eac2329|a-33f36eac2329]] [[#^a-26362f3a1774|a-26362f3a1774]] [[#^a-a36e79d627ec|a-a36e79d627ec]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-a6b7bf836b96|a-a6b7bf836b96]] [[#^a-6da266a2e5b1|a-6da266a2e5b1]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-c6fd0df15bff|a-c6fd0df15bff]] [[#^a-2baaccdc999c|a-2baaccdc999c]]
- s10 · Structured 41–41 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-fa3ed01e3c85|a-fa3ed01e3c85]]
- s11 · Structured 45–45 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-7540caba28be|a-7540caba28be]]
- s12 · Structured 49–49 · Knowledge graph · navigation · Legacy concept-index links.
- s13 · Structured 50–50 · Knowledge graph · navigation · Legacy concept-index links.
- s14 · Structured 51–51 · Knowledge graph · navigation · Legacy concept-index links.
- s15 · Structured 52–52 · Knowledge graph · navigation · Legacy concept-index links.
- s16 · Structured 53–53 · Knowledge graph · navigation · Legacy concept-index links.

### Evidence r01

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition** (`[http://www.youtube.com/watch?v=U92J5mCDLMc](http://www.youtube.com/watch?v=U92J5mCDLMc)`), published on **2026-11-18** by **AI Engineer** (14m 08s), with focus on coding agents, engineering setups, prompting/goal-setting, harnesses/scaffolding, new-age developers, and how to use AI for coding.

### Evidence r02

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · High-Level Overview · lines 7–7

> Cognition co-founder and CPO **Walden Yan** shares how his internal engineering team scaled **merged PR throughput by 40x** over roughly 12 months alongside **2.7x engineering headcount growth** (over 10x output per engineer) without lowering quality [​[00:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=12)], [​[00:38](https://www.youtube.com/watch?v=U92J5mCDLMc&t=38)], [​[01:04](https://www.youtube.com/watch?v=U92J5mCDLMc&t=64)]. Rather than just buying an agent, the shift came from restructuring team ownership, building isolated VM/testing infrastructure and self-improving harnesses, and moving from one-off tasks to long-running, metric-driven **jobs** [​[01:30](https://www.youtube.com/watch?v=U92J5mCDLMc&t=90)], [​[04:34](https://www.youtube.com/watch?v=U92J5mCDLMc&t=274)], [​[08:01](https://www.youtube.com/watch?v=U92J5mCDLMc&t=481)].

### Evidence r03

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 1. Coding Agents & How Cognition Uses Them · lines 11–11

> - **End-to-end "software factory" defaults:** Cognition aims for a self-driving flow where PRs can go from initial bug report to merge, monitoring, and maintenance with **Devin** running the default end-to-end loop and escalating to humans when judgment is needed [​[01:49](https://www.youtube.com/watch?v=U92J5mCDLMc&t=109)].

### Evidence r04

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 1. Coding Agents & How Cognition Uses Them · lines 13–13

> - **Slack-first, evidence-video workflows:** Customer bug reports (such as a video on Slack) get forwarded into an internal channel where Devin is tagged [​[03:34](https://www.youtube.com/watch?v=U92J5mCDLMc&t=214)]. Devin opens a PR and posts back a **video showing the fix and proof**, letting engineers review/respond in Slack without constantly opening an IDE or GitHub [​[03:46](https://www.youtube.com/watch?v=U92J5mCDLMc&t=226)].

### Evidence r05

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 1. Coding Agents & How Cognition Uses Them · lines 15–15

> - **Real-world multi-agent & long-horizon examples:**

### Evidence r06

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 1. Coding Agents & How Cognition Uses Them · lines 17–17

>     - **Vera Rubin GPU inference stack:** Allocated dedicated GPUs and given a throughput/TPM goal over ~1 week, an agent explored and tested strategies, surfacing ~8–9 changes (submitted for human approval) that lifted throughput past GB300 performance [​[09:49](https://www.youtube.com/watch?v=U92J5mCDLMc&t=589)].

### Evidence r07

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 1. Coding Agents & How Cognition Uses Them · lines 19–19

>     - **iOS-to-Android parity loop:** An engineer named Sam set up Devin with a high-level goal and permanent hooks to track iOS changes and Slack feedback, run live pixel-for-pixel QA against iOS, and merge upward of ~40–50 PRs/day on active stretches over 44 days with minimal human messages [​[11:08](https://www.youtube.com/watch?v=U92J5mCDLMc&t=668)], [​[12:20](https://www.youtube.com/watch?v=U92J5mCDLMc&t=740)].

### Evidence r08

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 2. Engineering Setups & Infrastructure · lines 24–24

> - **Docker Compose + mocked third-party services in VMs:** Previously, engineers tested against cloud staging environments and live servers/databases with manual clicks [​[04:42](https://www.youtube.com/watch?v=U92J5mCDLMc&t=282)]. Cognition migrated services to run locally via **Docker Compose** with mocked third-party services inside a single **VM** per agent—isolating agents from live services [​[04:53](https://www.youtube.com/watch?v=U92J5mCDLMc&t=293)].

### Evidence r09

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 2. Engineering Setups & Infrastructure · lines 26–26

> - **Hourly fresh VM rebuilds + auto-repair:** VMs rebuild every hour from scratch with the latest codebase; if a build breaks amid fast changes, Devin acts as first responder to fix the VM snapshot so new agents start on a fresh environment [​[05:18](https://www.youtube.com/watch?v=U92J5mCDLMc&t=318)].

### Evidence r10

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 2. Engineering Setups & Infrastructure · lines 28–28

> - **Advanced in-VM testing:** For features like joining voice on Zoom calls, an agent spun up multiple accounts inside its VM, joined the same call, and exchanged voice memos to test end-to-end behavior [​[06:38](https://www.youtube.com/watch?v=U92J5mCDLMc&t=398)].

### Evidence r11

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 2. Engineering Setups & Infrastructure · lines 30–30

> - **iPads & stronger security:** Because testing runs in controlled cloud VMs rather than relying on local machine setups/secrets, engineers don't need laptops to test changes—some use **iPads**, reducing local key/DevOps exposure risks [​[06:10](https://www.youtube.com/watch?v=U92J5mCDLMc&t=370)].

### Evidence r12

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 3. Harnesses, Scaffolding & Recursive Self-Improvement · lines 35–35

> - **Agents maintaining their own test skills:** Agents need to learn how to test the codebase, and cloud agents can maintain their own testing **skills** as the codebase and test procedures evolve [​[05:47](https://www.youtube.com/watch?v=U92J5mCDLMc&t=347)].

### Evidence r13

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 3. Harnesses, Scaffolding & Recursive Self-Improvement · lines 37–37

> - **Agents optimizing the software factory itself:** Because PRs, code changes, decisions, and execution data are tracked across the codebase, agents can analyze where time or tokens are wasted, propose scripts or tests, and post daily suggestions in a channel—such as shaving ~1 minute off CI via Node setup tweaks or catching ~20% more bugs earlier via lint scripts before AI code review [​[07:06](https://www.youtube.com/watch?v=U92J5mCDLMc&t=426)], [​[07:39](https://www.youtube.com/watch?v=U92J5mCDLMc&t=459)].

### Evidence r14

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 4. Prompting vs. Giving "Jobs" & Measurable Goals · lines 42–42

> - **Shift from tasks to ongoing jobs:** Yan argues the next step is moving from giving agents isolated _tasks_ to giving them _jobs_ like co-workers [​[08:01](https://www.youtube.com/watch?v=U92J5mCDLMc&t=481)].

### Evidence r15

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 4. Prompting vs. Giving "Jobs" & Measurable Goals · lines 44–44

> - **Don't just prompt—set metrics and long-horizon goals:** Instead of micromanaging step-by-step instructions for something like **P99 latency**, give the goal and let the agent add telemetry, set up alerts (such as Datadog alerts), break down tasks, post weekly Slack updates, and send daily phone progress reports [​[08:27](https://www.youtube.com/watch?v=U92J5mCDLMc&t=507)].

### Evidence r16

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 4. Prompting vs. Giving "Jobs" & Measurable Goals · lines 46–46

> - **Turn anything measurable into a 24/7 loop:** If a target can be boiled down to a metric—latency, click latency, UI layout shifts (bounding boxes), or onboarding retention—set up an agent to optimize it continuously [​[09:12](https://www.youtube.com/watch?v=U92J5mCDLMc&t=552)].

### Evidence r17

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 5. New-Age Developers & Team Structure · lines 51–51

> - **Stop just picking off tickets for an agent:** Around March of that year, Cognition told engineers that simply grabbing a Linear ticket and handing it to an agent to implement isn't enough when routine describable implementation can go to Devin [​[02:17](https://www.youtube.com/watch?v=U92J5mCDLMc&t=137)].

### Evidence r18

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 5. New-Age Developers & Team Structure · lines 53–53

> - **Small full-stack/vertical pods:** Large teams were split into small pods (e.g., 2–3 engineers) equipped with agent swarms and broader ownership—handling customer bug listening, QA, and product management, while each engineer runs their own Linear board and delegates implementation to agents [​[02:45](https://www.youtube.com/watch?v=U92J5mCDLMc&t=165)].

### Evidence r19

[[AI Engineer - Raw/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · 5. New-Age Developers & Team Structure · lines 55–55

> - **Ambition as the bottleneck:** When agent loops are set up well, team ambition—not raw coding throughput—becomes the main constraint [​[13:31](https://www.youtube.com/watch?v=U92J5mCDLMc&t=811)].

### Evidence s01

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Overview · lines 20–20

> A case study in treating agentic engineering as a software factory: autonomous agents work in isolated, continuously repaired environments and optimize measurable, long-running jobs rather than isolated tickets.

### Evidence s02

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Central claim · lines 24–24

> The throughput gain comes from redesigning ownership, environments, and feedback loops around agents—not from adding an agent to the existing ticket workflow.

### Evidence s03

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Jobs over tasks:** define an ongoing outcome, metric, and reporting cadence instead of a one-off prompt.

### Evidence s04

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Isolated execution:** give each agent a reproducible VM with local services and mocked dependencies.

### Evidence s05

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Self-improving factory:** collect execution data so agents can improve CI, linting, tests, and their own skills.

### Evidence s06

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Vertical ownership:** small pods own the customer signal, QA, product judgment, and agent delegation.

### Evidence s07

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Evidence and examples · lines 35–35

> - Merged PR throughput rose 40× while engineering headcount grew 2.7×.

### Evidence s08

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Evidence and examples · lines 36–36

> - A fresh VM is rebuilt hourly; agents can repair broken snapshots.

### Evidence s09

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Evidence and examples · lines 37–37

> - An iOS-to-Android parity loop reportedly merged 40–50 PRs/day during active periods.

### Evidence s10

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Practical implications · lines 41–41

> Make an agent’s environment safe, reproducible, and observable before expanding its scope. Convert measurable product or operational outcomes into recurring agent jobs.

### Evidence s11

[[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Source note]] · Limitations and open questions · lines 45–45

> The examples are highly resourced and organization-specific. A smaller team should start with a narrow metric and a bounded environment before adopting a full software-factory model.

<!-- kg-data
{
  "id": "yan-cognition-pr-throughput-2026",
  "raw": "40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition.md",
  "title": "40× More Merged PRs With 2.7× the Engineers",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=U92J5mCDLMc",
  "published": "2026-11-18",
  "entities": {
    "walden-yan": [
      "Walden Yan",
      "person",
      "Cognition co-founder presenting reported agent-assisted engineering results."
    ],
    "cognition": [
      "Cognition",
      "organization",
      "Developer of Devin and organization behind the reported workflow."
    ],
    "devin": [
      "Devin",
      "agent",
      "Cognition's coding agent used for implementation, QA, monitoring and infrastructure support."
    ],
    "agentic-software-factory": [
      "Agentic software factory",
      "process",
      "Operational system that coordinates agent-assisted implementation, verification, review and feedback over ongoing work."
    ],
    "cognition-throughput-comparison": [
      "Cognition merged PR comparison",
      "result",
      "Reported before-and-after output and staffing comparison over roughly one year."
    ],
    "cognition-bug-to-pr": [
      "Cognition bug-to-PR loop",
      "process",
      "Use customer evidence to diagnose a bug, propose a fix with proof and continue through review, merge and monitoring."
    ],
    "cognition-bug-intake": [
      "Forward customer bug evidence",
      "step",
      "Route relevant customer context to Devin from an internal channel."
    ],
    "cognition-fix-pr": [
      "Prepare fix and proof",
      "step",
      "Produce a pull request and attach a recording demonstrating the fix."
    ],
    "cognition-review-merge": [
      "Review, merge and follow up",
      "step",
      "Review the evidence, escalate when judgment is needed, and monitor the result."
    ],
    "bug-reproduction-evidence": [
      "Bug reproduction evidence",
      "artifact",
      "Customer report or recording showing a bug's visible behavior."
    ],
    "verification-recording": [
      "Verification recording",
      "artifact",
      "Video demonstrating changed behavior in the relevant application, attached for review."
    ],
    "cognition-isolated-vm": [
      "Cognition isolated agent VM",
      "environment",
      "Reproducible execution environment running local services and mocked third parties."
    ],
    "docker-compose": [
      "Docker Compose",
      "technology",
      "Orchestration for local groups of containerized services."
    ],
    "mock-service": [
      "Mock service",
      "implementation",
      "A controlled implementation providing test responses in place of a live dependency."
    ],
    "cognition-vm-refresh": [
      "Cognition VM snapshot refresh",
      "process",
      "Rebuild a fresh environment from the current repository hourly and repair failures."
    ],
    "cognition-gpu-tuning-run": [
      "Vera Rubin throughput job",
      "experiment",
      "Dedicated-GPU inference throughput tuning case described in the talk."
    ],
    "cognition-platform-parity-run": [
      "iOS-to-Android parity job",
      "process",
      "Recurring job monitoring iOS changes and Slack feedback to verify Android parity."
    ],
    "pixel-parity-check": [
      "Pixel parity verification",
      "activity",
      "Compare live rendered Android and iOS views in the reported parity workflow."
    ],
    "agent-job": [
      "Metric-driven agent job",
      "task",
      "Ongoing responsibility with a measurable target and reporting cadence."
    ],
    "factory-improvement-loop": [
      "Factory improvement loop",
      "process",
      "Inspect operational evidence and propose improvements to tools, tests, and harnesses."
    ],
    "merged-pr-throughput": [
      "Merged PR throughput",
      "metric",
      "Number of pull requests merged in a defined time interval."
    ],
    "vertical-product-pod": [
      "Vertical product pod",
      "role",
      "Small cross-functional ownership group responsible for customer signal, QA, product judgment, and work delegation."
    ],
    "team-ambition": [
      "Team ambition",
      "concept",
      "Willingness to choose broader or more valuable work once implementation capacity expands."
    ]
  },
  "claims": [
    [
      "cognition-throughput-comparison",
      "reported_by",
      "walden-yan",
      "reported",
      [
        "r01",
        "r02",
        "s07"
      ]
    ],
    [
      "cognition-throughput-comparison",
      "has_metric",
      "merged-pr-throughput",
      "reported",
      [
        "r02",
        "s07"
      ],
      {
        "scope": "Internal comparison over roughly a year, speaker attributes gain to multiple concurrent changes and reports no quality reduction."
      }
    ],
    [
      "cognition",
      "performs",
      "agentic-software-factory",
      "reported",
      [
        "r02",
        "r03",
        "s01",
        "s02"
      ],
      {
        "scope": "Internal operating model with isolated environments, feedback loops and people retaining judgment."
      }
    ],
    [
      "agentic-software-factory",
      "uses",
      "cognition-bug-to-pr",
      "illustration",
      [
        "r03",
        "r04"
      ]
    ],
    [
      "cognition-bug-to-pr",
      "has_step",
      "cognition-bug-intake",
      "description",
      [
        "r04"
      ]
    ],
    [
      "cognition-bug-to-pr",
      "has_step",
      "cognition-fix-pr",
      "description",
      [
        "r04"
      ]
    ],
    [
      "cognition-bug-to-pr",
      "has_step",
      "cognition-review-merge",
      "description",
      [
        "r03",
        "r04"
      ]
    ],
    [
      "cognition-bug-intake",
      "consumes",
      "bug-reproduction-evidence",
      "illustration",
      [
        "r04"
      ],
      {
        "channel": "Forward customer Slack evidence to the internal agent channel."
      }
    ],
    [
      "cognition-bug-intake",
      "precedes",
      "cognition-fix-pr",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "cognition-bug-to-pr"
      }
    ],
    [
      "cognition-fix-pr",
      "invokes",
      "devin",
      "reported",
      [
        "r03",
        "r04"
      ]
    ],
    [
      "cognition-fix-pr",
      "produces",
      "github-pull-request",
      "reported",
      [
        "r04"
      ]
    ],
    [
      "cognition-fix-pr",
      "produces",
      "verification-recording",
      "reported",
      [
        "r04"
      ]
    ],
    [
      "cognition-fix-pr",
      "precedes",
      "cognition-review-merge",
      "description",
      [
        "r03",
        "r04"
      ],
      {
        "workflow": "cognition-bug-to-pr"
      }
    ],
    [
      "cognition-review-merge",
      "invokes",
      "human-code-review",
      "reported",
      [
        "r03",
        "r04"
      ],
      {
        "condition": "Human judgment when needed; review can happen in the original chat."
      }
    ],
    [
      "cognition-isolated-vm",
      "instance_of",
      "sandbox",
      "reported",
      [
        "r08",
        "r11",
        "s04"
      ],
      {
        "previous": "Shared staging and live dependencies.",
        "impact": "Reduced dependence on local machines and keys."
      }
    ],
    [
      "cognition-isolated-vm",
      "uses",
      "docker-compose",
      "reported",
      [
        "r08",
        "s04"
      ]
    ],
    [
      "cognition-isolated-vm",
      "uses",
      "mock-service",
      "reported",
      [
        "r08",
        "s04"
      ]
    ],
    [
      "cognition-isolated-vm",
      "supports",
      "integration-check",
      "illustration",
      [
        "r10"
      ],
      {
        "example": "Multiple test accounts exchange voice messages end to end inside the VM."
      }
    ],
    [
      "cognition-vm-refresh",
      "produces",
      "snapshot-environment",
      "reported",
      [
        "r09",
        "s08"
      ],
      {
        "frequency": "Hourly from current code."
      }
    ],
    [
      "cognition-vm-refresh",
      "invokes",
      "devin",
      "reported",
      [
        "r09",
        "s08"
      ],
      {
        "condition": "Repair broken snapshots before the next agents start."
      }
    ],
    [
      "cognition-gpu-tuning-run",
      "addresses",
      "agent-job",
      "illustration",
      [
        "r05",
        "r06"
      ],
      {
        "target": "Inference throughput per minute; dedicated Vera Rubin GPUs for about one week.",
        "result": "Reportedly exceeded GB300 throughput after about 8–9 suggested changes, submitted for human approval."
      }
    ],
    [
      "cognition-platform-parity-run",
      "instance_of",
      "agent-job",
      "reported",
      [
        "r05",
        "r07",
        "s09"
      ],
      {
        "duration_days": 44,
        "guidance": "Track iOS changes and Slack, use persistent hooks and minimal human prompting."
      }
    ],
    [
      "cognition-platform-parity-run",
      "invokes",
      "pixel-parity-check",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "cognition-platform-parity-run",
      "has_metric",
      "merged-pr-throughput",
      "reported",
      [
        "r07",
        "s09"
      ],
      {
        "reported_active_range": "40–50 merged PRs/day during active stretches; not period average."
      }
    ],
    [
      "devin",
      "modifies",
      "agent-skill",
      "reported",
      [
        "r12",
        "s05"
      ],
      {
        "scope": "Cloud agents maintain test procedures as code evolves."
      }
    ],
    [
      "factory-improvement-loop",
      "consumes",
      "execution-trace",
      "reported",
      [
        "r13",
        "s05"
      ],
      {
        "other_evidence": "PRs, decision records and code changes.",
        "examples": "Daily suggestions for CI setup, linting, tests and skills."
      }
    ],
    [
      "factory-improvement-loop",
      "optimizes",
      "continuous-integration",
      "reported",
      [
        "r13",
        "s05"
      ],
      {
        "example": "Node setup saved about a minute; separate lint suggestions aimed to catch roughly 20% more bugs before AI review."
      }
    ],
    [
      "walden-yan",
      "proposes",
      "agent-job",
      "recommendation",
      [
        "r14",
        "r15",
        "r16",
        "s03",
        "s10"
      ],
      {
        "set": "Outcome metric, boundaries, telemetry, alerts, and reporting cadence.",
        "examples": "P99 latency, layout shifts or onboarding retention."
      }
    ],
    [
      "vertical-product-pod",
      "uses",
      "agentic-software-factory",
      "reported",
      [
        "r17",
        "r18",
        "s06"
      ],
      {
        "size": "Illustratively two to three engineers; own QA, customer feedback, product decisions and delegation."
      }
    ],
    [
      "agentic-software-factory",
      "has_constraint",
      "team-ambition",
      "hypothesis",
      [
        "r19",
        "s11"
      ],
      {
        "speaker_view": "In well-functioning agent loops, team ambition can become the bottleneck; cases are organization-specific and highly resourced."
      }
    ],
    [
      "cognition-throughput-comparison",
      "has_value",
      {
        "value": 40,
        "unit": "×",
        "datatype": "integer"
      },
      "reported",
      [
        "r02",
        "s07"
      ],
      {
        "metric": "merged-pr-throughput",
        "period": "Roughly 12 months"
      }
    ],
    [
      "cognition-throughput-comparison",
      "has_value",
      {
        "value": 2.7,
        "unit": "×",
        "datatype": "decimal"
      },
      "reported",
      [
        "r02",
        "s07"
      ],
      {
        "measurement": "Engineering headcount growth",
        "period": "Roughly 12 months"
      }
    ]
  ],
  "dispositions": {
    "s12": [
      "navigation",
      "Legacy concept-index links."
    ],
    "s13": [
      "navigation",
      "Legacy concept-index links."
    ],
    "s14": [
      "navigation",
      "Legacy concept-index links."
    ],
    "s15": [
      "navigation",
      "Legacy concept-index links."
    ],
    "s16": [
      "navigation",
      "Legacy concept-index links."
    ]
  },
  "raw_sha256": "8a003d82c5d7004d57395974a85a331699b77e868d01fd32d1faee31af4bab74",
  "summary_sha256": "34e8f6d7ffc17617f283cb77c57ea43732b8f157aa93f5c93e503e27f78dc0d2"
}
-->
