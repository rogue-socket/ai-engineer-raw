---
type: kg-source
kg_id: osmani-agentic-code-quality
document_key: "addyosmani.com/blog/agentic-code-quality"
raw_sha256: 13a3b4e2d36b635c87e5d8c2811c412b67825349cbc4fdd93db1936989ca4061
summary_sha256: 241490240152c1268ea3eab90bc71be575cecc41699d845cb11c2da7c9066bb4
source_kind: article
tags: ["kg/source", "source/article", "topic/verification", "topic/code-review", "topic/software-factories"]
source_url: "https://addyosmani.com/blog/agentic-code-quality/"
published: "2026-08-08"
---
# Agentic Code Quality

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Raw note]] · [[AI Engineer - Structured/Agentic Code Quality — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/agentic-code-quality/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-article|Agentic Code Quality]] · reported · [[#Evidence r02|r02]] ^a-7fc4a01e47a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-article|Agentic Code Quality]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] · proposal · [[#Evidence r03|r03]] [[#Evidence r20|r20]] [[#Evidence s01|s01]] ^a-db5ef25a7e60
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/manual-review-bottleneck|Manual review bottleneck]] · proposal · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r20|r20]] ^a-783c9df8dd05
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] · definition · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence s01|s01]] ^a-22a9b53b174e
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-back-pressure|Verification back-pressure]] · definition · [[#Evidence r03|r03]] [[#Evidence r13|r13]] [[#Evidence r20|r20]] [[#Evidence s01|s01]] ^a-4aa82be7fad0
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-early|Apply constraints before work]] · description · [[#Evidence r09|r09]] [[#Evidence r17|r17]] ^a-e89bc52cad57
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-live|Validate during implementation]] · description · [[#Evidence r09|r09]] [[#Evidence r17|r17]] ^a-d3447032955b
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-release|Check production admissibility]] · description · [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r17|r17]] ^a-af81624cdfbf
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-early|Apply constraints before work]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-live|Validate during implementation]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] · [[#Evidence r09|r09]] ^a-987855648c27
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-live|Validate during implementation]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-release|Check production admissibility]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] · [[#Evidence r09|r09]] ^a-de2611805d1e
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-live|Validate during implementation]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · description · [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r17|r17]] ^a-b587b7fa270d
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-release|Check production admissibility]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/software-production-readiness|Software production readiness]] · description · [[#Evidence r09|r09]] [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-95b92703c575
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · definition · [[#Evidence r06|r06]] ^a-97affae40cba
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mutation-testing|Mutation testing]] · definition · [[#Evidence r06|r06]] [[#Evidence r20|r20]] ^a-80562258f7b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/complexity-metric|Cyclomatic complexity]] · definition · [[#Evidence r06|r06]] [[#Evidence r20|r20]] ^a-21999a3e92be
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-lint-rule|Architecture lint rule]] · definition · implementation example = ESLint · [[#Evidence r06|r06]] [[#Evidence r13|r13]] [[#Evidence r20|r20]] ^a-cb36e5d473ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/review-escalation|Review escalation]] · recommendation · condition = An automated guardrail can no longer dispose of the issue or the issue needs human judgment. · [[#Evidence r06|r06]] [[#Evidence r10|r10]] [[#Evidence r20|r20]] ^a-15ffcc1e6b5a
- [[AI Engineer - Knowledge Graph/Graph/Entities/software-production-readiness|Software production readiness]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/software-quality-dimensions|Software quality dimensions]] · definition · [[#Evidence r12|r12]] ^a-ea43b9774835
- [[AI Engineer - Knowledge Graph/Graph/Entities/software-production-readiness|Software production readiness]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/release-quality-bar|Release quality bar]] · definition · [[#Evidence r12|r12]] [[#Evidence r16|r16]] ^a-2b5ef8aa33c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-feedback-early|Apply constraints before work]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · recommendation · scope = Push any checks that can run earlier toward the start. · [[#Evidence r17|r17]] ^a-c6d99bb89589
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/ambiguous-task-intent|Ambiguous task intent]] · description · [[#Evidence r07|r07]] ^a-f5d173a74eb2
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/nondeterministic-build|Nondeterministic build]] · description · other failure sources = ['missing permissions', 'brittle environments', 'weak tests'] · [[#Evidence r07|r07]] ^a-4c2390a3adaf
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/progressive-agent-trust|Verification-earned trust]] · recommendation · condition = Feedback is trustworthy and demonstrates correctness. · [[#Evidence r07|r07]] [[#Evidence r08|r08]] ^a-7c45b14b61f3
- [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/manual-review-bottleneck|Manual review bottleneck]] · reported · scope = Human line-by-line checks inserted in high-volume automated delivery. · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r11|r11]] ^a-e0cdfeab99c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/release-quality-bar|Release quality bar]] · recommendation · condition = The stakes determine whether the lighter review proposed for throwaway or no-user code is defensible. · attribution = Osmani's discussion of Guillermo's checklist · [[#Evidence r05|r05]] ^a-f09d7d8097f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/human-attention-budget|Human attention budget]] · recommendation · [[#Evidence r10|r10]] ^a-c9e87240eb5f
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-quality-control|Agentic code quality control]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · purpose = Accountability for what is built and how it is operated. · [[#Evidence r10|r10]] [[#Evidence r18|r18]] ^a-e32f8eadc59a
- [[AI Engineer - Knowledge Graph/Graph/Entities/verification-backlog|Verification backlog]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-capacity|Verification capacity]] · description · condition = Arrival rate exceeds checking capacity. · [[#Evidence r14|r14]] ^a-98d7275696f0
- [[AI Engineer - Knowledge Graph/Graph/Entities/verification-backlog|Verification backlog]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-change-rate|Agent change arrival rate]] · description · [[#Evidence r14|r14]] ^a-ecccea05c2e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-throughput-tradeoff|Quality and throughput trade-off]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-capacity|Verification capacity]] · recommendation · direction = increase to check more changes · sequence = 1 · [[#Evidence r14|r14]] ^a-fc14fbfaa03f
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-throughput-tradeoff|Quality and throughput trade-off]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-change-rate|Agent change arrival rate]] · recommendation · direction = reduce change production · sequence = 2 · [[#Evidence r14|r14]] ^a-06dcf1f11494
- [[AI Engineer - Knowledge Graph/Graph/Entities/quality-throughput-tradeoff|Quality and throughput trade-off]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/release-quality-bar|Release quality bar]] · recommendation · direction = relax if appropriate or tighten where needed · sequence = 3 · illustration = Security rigor and release timing can pull in different directions. · [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r16|r16]] ^a-19ae35028bc0

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and canonical article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-7fc4a01e47a2|a-7fc4a01e47a2]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-db5ef25a7e60|a-db5ef25a7e60]] [[#^a-783c9df8dd05|a-783c9df8dd05]] [[#^a-22a9b53b174e|a-22a9b53b174e]] [[#^a-4aa82be7fad0|a-4aa82be7fad0]] [[#^a-e0cdfeab99c1|a-e0cdfeab99c1]]
- r04 · Raw 11–11 · 1. Why Constraints Replace Line-by-Line Review · [[#Evidence r04|evidence]] for [[#^a-783c9df8dd05|a-783c9df8dd05]] [[#^a-e0cdfeab99c1|a-e0cdfeab99c1]]
- r05 · Raw 13–13 · 1. Why Constraints Replace Line-by-Line Review · [[#Evidence r05|evidence]] for [[#^a-f09d7d8097f6|a-f09d7d8097f6]]
- r06 · Raw 15–15 · 1. Why Constraints Replace Line-by-Line Review · [[#Evidence r06|evidence]] for [[#^a-22a9b53b174e|a-22a9b53b174e]] [[#^a-97affae40cba|a-97affae40cba]] [[#^a-80562258f7b3|a-80562258f7b3]] [[#^a-21999a3e92be|a-21999a3e92be]] [[#^a-cb36e5d473ec|a-cb36e5d473ec]] [[#^a-15ffcc1e6b5a|a-15ffcc1e6b5a]]
- r07 · Raw 20–20 · 2. What the Constraint Model Leaves Out: Autonomy and Trust · [[#Evidence r07|evidence]] for [[#^a-b587b7fa270d|a-b587b7fa270d]] [[#^a-f5d173a74eb2|a-f5d173a74eb2]] [[#^a-4c2390a3adaf|a-4c2390a3adaf]] [[#^a-7c45b14b61f3|a-7c45b14b61f3]]
- r08 · Raw 22–22 · 2. What the Constraint Model Leaves Out: Autonomy and Trust · [[#Evidence r08|evidence]] for [[#^a-7c45b14b61f3|a-7c45b14b61f3]]
- r09 · Raw 24–24 · 2. What the Constraint Model Leaves Out: Autonomy and Trust · [[#Evidence r09|evidence]] for [[#^a-22a9b53b174e|a-22a9b53b174e]] [[#^a-e89bc52cad57|a-e89bc52cad57]] [[#^a-d3447032955b|a-d3447032955b]] [[#^a-af81624cdfbf|a-af81624cdfbf]] [[#^a-987855648c27|a-987855648c27]] [[#^a-de2611805d1e|a-de2611805d1e]] [[#^a-b587b7fa270d|a-b587b7fa270d]] [[#^a-95b92703c575|a-95b92703c575]]
- r10 · Raw 29–29 · 3. Where Human Attention Should Actually Go · [[#Evidence r10|evidence]] for [[#^a-15ffcc1e6b5a|a-15ffcc1e6b5a]] [[#^a-c9e87240eb5f|a-c9e87240eb5f]] [[#^a-e32f8eadc59a|a-e32f8eadc59a]]
- r11 · Raw 31–31 · 3. Where Human Attention Should Actually Go · [[#Evidence r11|evidence]] for [[#^a-e0cdfeab99c1|a-e0cdfeab99c1]]
- r12 · Raw 33–33 · 3. Where Human Attention Should Actually Go · [[#Evidence r12|evidence]] for [[#^a-95b92703c575|a-95b92703c575]] [[#^a-ea43b9774835|a-ea43b9774835]] [[#^a-2b5ef8aa33c1|a-2b5ef8aa33c1]]
- r13 · Raw 38–38 · 4. Back-Pressure Throughout the Loop, Not Just at the End · [[#Evidence r13|evidence]] for [[#^a-22a9b53b174e|a-22a9b53b174e]] [[#^a-4aa82be7fad0|a-4aa82be7fad0]] [[#^a-af81624cdfbf|a-af81624cdfbf]] [[#^a-95b92703c575|a-95b92703c575]] [[#^a-cb36e5d473ec|a-cb36e5d473ec]]
- r14 · Raw 40–40 · 4. Back-Pressure Throughout the Loop, Not Just at the End · [[#Evidence r14|evidence]] for [[#^a-98d7275696f0|a-98d7275696f0]] [[#^a-ecccea05c2e3|a-ecccea05c2e3]] [[#^a-fc14fbfaa03f|a-fc14fbfaa03f]] [[#^a-06dcf1f11494|a-06dcf1f11494]] [[#^a-19ae35028bc0|a-19ae35028bc0]]
- r15 · Raw 42–42 · 4. Back-Pressure Throughout the Loop, Not Just at the End · [[#Evidence r15|evidence]] for [[#^a-19ae35028bc0|a-19ae35028bc0]]
- r16 · Raw 47–47 · 5. Deliberately Choosing Where to Apply Pressure · [[#Evidence r16|evidence]] for [[#^a-2b5ef8aa33c1|a-2b5ef8aa33c1]] [[#^a-19ae35028bc0|a-19ae35028bc0]]
- r17 · Raw 49–49 · 5. Deliberately Choosing Where to Apply Pressure · [[#Evidence r17|evidence]] for [[#^a-e89bc52cad57|a-e89bc52cad57]] [[#^a-d3447032955b|a-d3447032955b]] [[#^a-af81624cdfbf|a-af81624cdfbf]] [[#^a-b587b7fa270d|a-b587b7fa270d]] [[#^a-c6d99bb89589|a-c6d99bb89589]]
- r18 · Raw 51–51 · 5. Deliberately Choosing Where to Apply Pressure · [[#Evidence r18|evidence]] for [[#^a-e32f8eadc59a|a-e32f8eadc59a]]
- r19 · Raw 54–54 · 5. Deliberately Choosing Where to Apply Pressure · metadata · Vault classification and canonical article link.
- r20 · Raw 56–56 · 5. Deliberately Choosing Where to Apply Pressure · [[#Evidence r20|evidence]] for [[#^a-db5ef25a7e60|a-db5ef25a7e60]] [[#^a-783c9df8dd05|a-783c9df8dd05]] [[#^a-4aa82be7fad0|a-4aa82be7fad0]] [[#^a-80562258f7b3|a-80562258f7b3]] [[#^a-21999a3e92be|a-21999a3e92be]] [[#^a-cb36e5d473ec|a-cb36e5d473ec]] [[#^a-15ffcc1e6b5a|a-15ffcc1e6b5a]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-db5ef25a7e60|a-db5ef25a7e60]] [[#^a-22a9b53b174e|a-22a9b53b174e]] [[#^a-4aa82be7fad0|a-4aa82be7fad0]]
- s02 · Structured 17–17 · Topics covered · navigation · Section labels and topical navigation.
- s03 · Structured 18–18 · Topics covered · navigation · Section labels and topical navigation.
- s04 · Structured 19–19 · Topics covered · navigation · Section labels and topical navigation.
- s05 · Structured 20–20 · Topics covered · navigation · Section labels and topical navigation.
- s06 · Structured 21–21 · Topics covered · navigation · Section labels and topical navigation.
- s07 · Structured 25–25 · Knowledge graph · navigation · Section labels and topical navigation.
- s08 · Structured 26–26 · Knowledge graph · navigation · Section labels and topical navigation.

### Evidence r02

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Agentic Code Quality** (`[https://addyosmani.com/blog/agentic-code-quality/](https://addyosmani.com/blog/agentic-code-quality/)`), written by **Addy Osmani**, published on **2026-08-08** on addyosmani.com (originally on his Substack), focusing on harnesses/scaffolding, verification/quality gates, and engineering setups for keeping agent-generated code production-ready at volume.

### Evidence r03

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> Osmani's central claim: traditional code review (a human reading every line) doesn't scale once agents generate hundreds of thousands or millions of changes a day—so **software quality now depends on the constraints you set around your agents**, not on reading their output. He frames quality as a system of **quality gates** (tests, mutation testing, complexity metrics, linting/architecture rules, security scans) that act as **back-pressure** throughout the pipeline, not just a single review gate at the end, and works through the trade-offs involved in scaling that verification as agent throughput grows.

### Evidence r04

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 1. Why Constraints Replace Line-by-Line Review · lines 11–11

> - **Review doesn't scale; constraints do:** With too much agent-generated code for anyone to read, quality checks increasingly have to live in the harness, environment, and operating system around the agent rather than in a human reviewer's eyes (*opening*).

### Evidence r05

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 1. Why Constraints Replace Line-by-Line Review · lines 13–13

> - **Guillermo's test for whether you can skip reading:** Osmani references a checklist (attributed to "Guillermo") for when skipping code review is defensible—and notes every "yes" on that list is really a statement about how low the stakes are (no users, throwaway code, a prototype). Once stakes rise, *something* has to read the code: either a human on every diff, or the constraints (*"Guillermo's list"*).

### Evidence r06

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 1. Why Constraints Replace Line-by-Line Review · lines 15–15

> - **What a quality gate actually is:** Conventional unit/property/acceptance tests; **mutation testing** (generating code variations and running them against the same tests to catch bugs the suite is missing); code-quality metrics like cyclomatic complexity and line length; and architecture rules enforceable via tools like ESLint, often wired to hooks that pull in agents or humans when something breaks (*"Constraints define what the system is allowed to do"*).

### Evidence r07

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 2. What the Constraint Model Leaves Out: Autonomy and Trust · lines 20–20

> - **Autonomy failures aren't unique to agents:** Agents can apply their intentions well and still fail when information is missing or a task/its parameterization is ambiguous—often for the same underlying reasons humans fail to ship good code: brittle environments, nondeterministic builds, missing permissions, weak tests. The fix is the same for both: an environment that gives trustworthy feedback, allows low-damage failure, and supports progressively building up success (*"This model offers a lot, but also leaves out many pieces"*).

### Evidence r08

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 2. What the Constraint Model Leaves Out: Autonomy and Trust · lines 22–22

> - **Trust has to be earned, not assumed:** You can't credulously hand off intent to even a very capable agent without checking correctness—trust starts at a baseline and is earned through demonstrated verification, not granted upfront (*"The other important issue is trust"*).

### Evidence r09

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 2. What the Constraint Model Leaves Out: Autonomy and Trust · lines 24–24

> - **Constraints act at different pipeline stages:** Some shape work before it starts, some give live feedback mid-task, and some gate whether output can cross the production boundary at all (*"The other important issue is trust"*).

### Evidence r10

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 3. Where Human Attention Should Actually Go · lines 29–29

> - **Direct scarce human attention deliberately:** As volume rises, it gets harder for humans to review every change, so attention should go to the most nuanced problems requiring judgment—downstream humans should be pulled in only when automated guardrails break, not as a default step (*"AI gives us high volume code generation"*).

### Evidence r11

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 3. Where Human Attention Should Actually Go · lines 31–31

> - **A human check inside a machine-speed system has a cost:** If you insert a manual review step into an otherwise automated loop, expect it to visibly slow throughput—this is a deliberate trade-off to make consciously, not an accident to be surprised by (*"AI gives us high volume code generation"*).

### Evidence r12

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 3. Where Human Attention Should Actually Go · lines 33–33

> - **Quality is multi-dimensional, not one metric:** Beyond correctness, quality includes maintainability, performance, security, efficiency, and comprehensibility—what matters isn't just how many constraints exist, but whether they're actually rigorous enough to meet your production-readiness bar (*"Human 'code review' in the future is going to look very different"*).

### Evidence r13

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 4. Back-Pressure Throughout the Loop, Not Just at the End · lines 38–38

> - **Back-pressure as the unifying mechanism:** Compilers rejecting invalid code, failing tests, security policies blocking bad practices, and CI declining to deploy are all forms of back-pressure—ideally distributed throughout the loop rather than concentrated in one review at the very end (*"Constraints and back-pressure let agents catch bad work before it's a problem"*).

### Evidence r14

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 4. Back-Pressure Throughout the Loop, Not Just at the End · lines 40–40

> - **What happens when verification volume exceeds capacity:** If change volume outpaces what your verification tooling can consume, you get a queue bottlenecked at human speed. The options, in order Osmani lays them out: (1) scale the verification system itself to create more checking capacity; (2) slow the rate of agent-generated changes so verification can catch up; (3) lower the quality bar so verification pushes back less. All three need to be available levers—alongside the option to deliberately *un-constrain* in some areas (e.g., using agent swarms/software factories to generate more changes without waiting for per-change review) while tightening constraints elsewhere, maximizing throughput without sacrificing quality where it matters most (*"What happens if we can't apply the constraint"*).

### Evidence r15

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 4. Back-Pressure Throughout the Loop, Not Just at the End · lines 42–42

> - **Explicit quality trade-offs are unavoidable:** There's a real spectrum from innovation-focused to quality-focused, and teams have to consciously choose where on that spectrum they sit for a given system or moment (e.g., security rigor vs. shipping on time) (*"What happens if we can't apply the constraint"*).

### Evidence r16

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 5. Deliberately Choosing Where to Apply Pressure · lines 47–47

> - **Apply strong constraints only where they earn their keep:** Strengthen or add constraints where they serve both correctness and the broader quality dimensions (maintainability, security, performance, etc.); relax or remove ones that aren't serving either purpose. Be ready to raise or lower the bar as circumstances change—constraints at different points in the system are what give quality enforceability "teeth" (*"We need to make deliberate decisions"*).

### Evidence r17

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 5. Deliberately Choosing Where to Apply Pressure · lines 49–49

> - **Push signals earlier, not later:** Don't wait until CI is the first thing to tell you a change can't deploy—push verification signals as early and as often into the pipeline as possible, through every available pathway (*"We need to make deliberate decisions"*).

### Evidence r18

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 5. Deliberately Choosing Where to Apply Pressure · lines 51–51

> - **The final, irreducible constraint is human judgment:** Even with constraints throughout the system, someone still has to stand behind the decisions to build and operate it—and has to make a thoughtful trade-off about how much that final judgment itself acts as a back-pressure check (*"We need to make deliberate decisions"*).

### Evidence r20

[[AI Engineer - Raw/Agentic Code Quality — Addy Osmani|Source note]] · 5. Deliberately Choosing Where to Apply Pressure · lines 56–56

> This article directly covers Addy Osmani's case for treating software quality as a property of the constraints and back-pressure built into an agentic pipeline—quality gates (tests, mutation testing, complexity metrics, architecture lint rules), where to apply or relax them as throughput scales, and why scarce human attention should concentrate only where automated guardrails break down.

### Evidence s01

[[AI Engineer - Structured/Agentic Code Quality — Addy Osmani|Source note]] · Overview · lines 13–13

> Osmani's central claim: traditional code review (a human reading every line) doesn't scale once agents generate hundreds of thousands or millions of changes a day—so **software quality now depends on the constraints you set around your agents**, not on reading their output. He frames quality as a system of **quality gates** (tests, mutation testing, complexity metrics, linting/architecture rules, security scans) that act as **back-pressure** throughout the pipeline, not just a single review gate at the end, and works through the trade-offs involved in scaling that verification as agent throughput grows.

<!-- kg-data
{
  "id": "osmani-agentic-code-quality",
  "raw": "Agentic Code Quality — Addy Osmani.md",
  "title": "Agentic Code Quality",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/agentic-code-quality/",
  "published": "2026-08-08",
  "entities": {
    "addy-osmani": [
      "Addy Osmani",
      "person",
      "Author of Agentic Code Quality and related engineering articles."
    ],
    "agentic-code-quality-article": [
      "Agentic Code Quality",
      "artifact",
      "Osmani's article on throughput, quality constraints and human judgment."
    ],
    "agentic-code-quality-control": [
      "Agentic code quality control",
      "process",
      "Shaping and checking agent work with constraints across the delivery pipeline."
    ],
    "agent-quality-gate": [
      "Software quality gate",
      "rule",
      "Criterion evaluated to give feedback or stop a software change from advancing."
    ],
    "verification-back-pressure": [
      "Verification back-pressure",
      "concept",
      "Checks reject or slow work when it violates a criterion or arrives faster than verification can handle."
    ],
    "quality-feedback-early": [
      "Apply constraints before work",
      "step",
      "Guide the eligible agent work before implementation starts."
    ],
    "quality-feedback-live": [
      "Validate during implementation",
      "step",
      "Provide feedback while the candidate change is being produced."
    ],
    "quality-feedback-release": [
      "Check production admissibility",
      "step",
      "Decide whether the change meets the conditions for release."
    ],
    "software-production-readiness": [
      "Software production readiness",
      "state",
      "Meeting the necessary correctness and operational quality criteria to ship."
    ],
    "mutation-testing": [
      "Mutation testing",
      "method",
      "Change program behavior and run the suite to see which mutations it detects."
    ],
    "software-quality-dimensions": [
      "Software quality dimensions",
      "concept",
      "Correctness, maintainability, performance, security, efficiency, and comprehensibility."
    ],
    "complexity-metric": [
      "Cyclomatic complexity",
      "metric",
      "A complexity measure based on independent control-flow paths."
    ],
    "software-behavior-test": [
      "Software behavior test",
      "method",
      "Executable check of a requirement or behavior, including unit, property and acceptance tests."
    ],
    "architecture-lint-rule": [
      "Architecture lint rule",
      "rule",
      "A statically checkable rule about allowable software structure or layer dependencies."
    ],
    "verification-capacity": [
      "Verification capacity",
      "concept",
      "Rate at which available checks and reviewers can validate candidate changes."
    ],
    "agent-change-rate": [
      "Agent change arrival rate",
      "metric",
      "Candidate changes produced by agents per unit time."
    ],
    "verification-backlog": [
      "Verification backlog",
      "state",
      "Pending changes accumulate when candidate arrival outpaces verification."
    ],
    "human-engineering-judgment": [
      "Human engineering judgment",
      "activity",
      "A person's assessment of intent, trade-offs, or accountability for building and operating a system."
    ],
    "review-escalation": [
      "Review escalation",
      "step",
      "Bring a person into the quality loop when verification fails or judgment is required."
    ],
    "progressive-agent-trust": [
      "Verification-earned trust",
      "concept",
      "Increasing the discretion granted to an agent after observing verified behavior."
    ],
    "nondeterministic-build": [
      "Nondeterministic build",
      "problem",
      "The build can yield inconsistent outcomes under ostensibly similar inputs."
    ],
    "ambiguous-task-intent": [
      "Ambiguous task intent",
      "problem",
      "Task facts or parameters leave more than one interpretation open."
    ],
    "agent-verification-feedback": [
      "Agent verification feedback",
      "artifact",
      "Signals from a working environment showing whether an action succeeded."
    ],
    "release-quality-bar": [
      "Release quality bar",
      "rule",
      "Minimum rigor required under current production constraints."
    ],
    "quality-throughput-tradeoff": [
      "Quality and throughput trade-off",
      "concept",
      "Choice about verification rigor, capacity, and change rate under finite resources."
    ],
    "manual-review-bottleneck": [
      "Manual review bottleneck",
      "problem",
      "Human line-by-line review limits a high-volume automated change pipeline."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "agentic-code-quality-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "agentic-code-quality-article",
      "proposes",
      "agentic-code-quality-control",
      "proposal",
      [
        "r03",
        "r20",
        "s01"
      ]
    ],
    [
      "agentic-code-quality-control",
      "addresses",
      "manual-review-bottleneck",
      "proposal",
      [
        "r03",
        "r04",
        "r20"
      ]
    ],
    [
      "agentic-code-quality-control",
      "applies",
      "agent-quality-gate",
      "definition",
      [
        "r03",
        "r06",
        "r09",
        "r13",
        "s01"
      ]
    ],
    [
      "agentic-code-quality-control",
      "uses",
      "verification-back-pressure",
      "definition",
      [
        "r03",
        "r13",
        "r20",
        "s01"
      ]
    ],
    [
      "agentic-code-quality-control",
      "has_step",
      "quality-feedback-early",
      "description",
      [
        "r09",
        "r17"
      ]
    ],
    [
      "agentic-code-quality-control",
      "has_step",
      "quality-feedback-live",
      "description",
      [
        "r09",
        "r17"
      ]
    ],
    [
      "agentic-code-quality-control",
      "has_step",
      "quality-feedback-release",
      "description",
      [
        "r09",
        "r13",
        "r17"
      ]
    ],
    [
      "quality-feedback-early",
      "precedes",
      "quality-feedback-live",
      "description",
      [
        "r09"
      ],
      {
        "workflow": "agentic-code-quality-control"
      }
    ],
    [
      "quality-feedback-live",
      "precedes",
      "quality-feedback-release",
      "description",
      [
        "r09"
      ],
      {
        "workflow": "agentic-code-quality-control"
      }
    ],
    [
      "quality-feedback-live",
      "produces",
      "agent-verification-feedback",
      "description",
      [
        "r07",
        "r09",
        "r17"
      ]
    ],
    [
      "quality-feedback-release",
      "validates",
      "software-production-readiness",
      "description",
      [
        "r09",
        "r12",
        "r13"
      ]
    ],
    [
      "agent-quality-gate",
      "uses",
      "software-behavior-test",
      "definition",
      [
        "r06"
      ]
    ],
    [
      "agent-quality-gate",
      "uses",
      "mutation-testing",
      "definition",
      [
        "r06",
        "r20"
      ]
    ],
    [
      "agent-quality-gate",
      "uses",
      "complexity-metric",
      "definition",
      [
        "r06",
        "r20"
      ]
    ],
    [
      "agent-quality-gate",
      "enforces",
      "architecture-lint-rule",
      "definition",
      [
        "r06",
        "r13",
        "r20"
      ],
      {
        "implementation_example": "ESLint"
      }
    ],
    [
      "agent-quality-gate",
      "triggers",
      "review-escalation",
      "recommendation",
      [
        "r06",
        "r10",
        "r20"
      ],
      {
        "condition": "An automated guardrail can no longer dispose of the issue or the issue needs human judgment."
      }
    ],
    [
      "software-production-readiness",
      "depends_on",
      "software-quality-dimensions",
      "definition",
      [
        "r12"
      ]
    ],
    [
      "software-production-readiness",
      "has_constraint",
      "release-quality-bar",
      "definition",
      [
        "r12",
        "r16"
      ]
    ],
    [
      "quality-feedback-early",
      "produces",
      "agent-verification-feedback",
      "recommendation",
      [
        "r17"
      ],
      {
        "scope": "Push any checks that can run earlier toward the start."
      }
    ],
    [
      "agentic-code-quality-control",
      "warns_about",
      "ambiguous-task-intent",
      "description",
      [
        "r07"
      ]
    ],
    [
      "agentic-code-quality-control",
      "warns_about",
      "nondeterministic-build",
      "description",
      [
        "r07"
      ],
      {
        "other_failure_sources": [
          "missing permissions",
          "brittle environments",
          "weak tests"
        ]
      }
    ],
    [
      "agent-verification-feedback",
      "supports",
      "progressive-agent-trust",
      "recommendation",
      [
        "r07",
        "r08"
      ],
      {
        "condition": "Feedback is trustworthy and demonstrates correctness."
      }
    ],
    [
      "human-code-review",
      "contributes_to",
      "manual-review-bottleneck",
      "reported",
      [
        "r03",
        "r04",
        "r11"
      ],
      {
        "scope": "Human line-by-line checks inserted in high-volume automated delivery."
      }
    ],
    [
      "human-code-review",
      "has_constraint",
      "release-quality-bar",
      "recommendation",
      [
        "r05"
      ],
      {
        "condition": "The stakes determine whether the lighter review proposed for throwaway or no-user code is defensible.",
        "attribution": "Osmani's discussion of Guillermo's checklist"
      }
    ],
    [
      "human-engineering-judgment",
      "uses",
      "human-attention-budget",
      "recommendation",
      [
        "r10"
      ]
    ],
    [
      "agentic-code-quality-control",
      "requires",
      "human-engineering-judgment",
      "recommendation",
      [
        "r10",
        "r18"
      ],
      {
        "purpose": "Accountability for what is built and how it is operated."
      }
    ],
    [
      "verification-backlog",
      "depends_on",
      "verification-capacity",
      "description",
      [
        "r14"
      ],
      {
        "condition": "Arrival rate exceeds checking capacity."
      }
    ],
    [
      "verification-backlog",
      "depends_on",
      "agent-change-rate",
      "description",
      [
        "r14"
      ]
    ],
    [
      "quality-throughput-tradeoff",
      "modifies",
      "verification-capacity",
      "recommendation",
      [
        "r14"
      ],
      {
        "direction": "increase to check more changes",
        "sequence": 1
      }
    ],
    [
      "quality-throughput-tradeoff",
      "modifies",
      "agent-change-rate",
      "recommendation",
      [
        "r14"
      ],
      {
        "direction": "reduce change production",
        "sequence": 2
      }
    ],
    [
      "quality-throughput-tradeoff",
      "modifies",
      "release-quality-bar",
      "recommendation",
      [
        "r14",
        "r15",
        "r16"
      ],
      {
        "direction": "relax if appropriate or tighten where needed",
        "sequence": 3,
        "illustration": "Security rigor and release timing can pull in different directions."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and canonical article link."
    ],
    "r19": [
      "metadata",
      "Vault classification and canonical article link."
    ],
    "s02": [
      "navigation",
      "Section labels and topical navigation."
    ],
    "s03": [
      "navigation",
      "Section labels and topical navigation."
    ],
    "s04": [
      "navigation",
      "Section labels and topical navigation."
    ],
    "s05": [
      "navigation",
      "Section labels and topical navigation."
    ],
    "s06": [
      "navigation",
      "Section labels and topical navigation."
    ],
    "s07": [
      "navigation",
      "Section labels and topical navigation."
    ],
    "s08": [
      "navigation",
      "Section labels and topical navigation."
    ]
  },
  "raw_sha256": "13a3b4e2d36b635c87e5d8c2811c412b67825349cbc4fdd93db1936989ca4061",
  "summary_sha256": "241490240152c1268ea3eab90bc71be575cecc41699d845cb11c2da7c9066bb4"
}
-->
