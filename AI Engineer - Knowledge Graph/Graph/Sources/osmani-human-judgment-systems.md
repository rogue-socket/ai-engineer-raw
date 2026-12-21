---
type: kg-source
kg_id: osmani-human-judgment-systems
document_key: "addyosmani.com/blog/human-judgment-doesnt-leave-the-software"
raw_sha256: 586fe5a00c5f7f25048bb113efc83e99cdb400d10757a29003e867c4b35c39ea
summary_sha256: 0f990cb03d485eee19b61a7f55c380ab1a75f27b15ac7d67d0cf0e652ec61181
source_kind: article
tags: ["kg/source", "source/article", "topic/software-factories", "topic/verification", "topic/human-judgment"]
source_url: "https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/"
published: "2026-08-21"
---
# Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Raw note]] · [[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-human-judgment-article|Human Judgment Doesn't Leave the Software Factory. It Relocates.]] · reported · [[#Evidence r02|r02]] ^a-f470c706f5d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-human-judgment-article|Human Judgment Doesn't Leave the Software Factory. It Relocates.]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-upstream-judgment|Upstream factory judgment]] · recommendation · [[#Evidence r03|r03]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r22|r22]] [[#Evidence s01|s01]] ^a-70172faff4e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-upstream-judgment|Upstream factory judgment]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · definition · scope = Own intent, architecture, quality bar, evidence standard, and release decision. · [[#Evidence r03|r03]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] ^a-6047e14d276d
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/event-driven-factory-dispatch|Event-driven factory dispatch]] · recommendation · condition = A dedicated factory is justified when the work needs repeatable event-driven dispatch. Stock harness sessions can cover batches with clear specs. · [[#Evidence r04|r04]] [[#Evidence r06|r06]] ^a-bf699419a57c
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-human-judgment-article|Human Judgment Doesn't Leave the Software Factory. It Relocates.]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · illustration · [[#Evidence r05|r05]] ^a-4d0e422ecd92
- [[AI Engineer - Knowledge Graph/Graph/Entities/event-driven-factory-dispatch|Event-driven factory dispatch]] **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-issue-pickup|Pick up labeled issue]] · illustration · condition = A qualifying work item arrives or is found by scheduled polling. · [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-2c367b5c0747
- [[AI Engineer - Knowledge Graph/Graph/Entities/event-driven-factory-dispatch|Event-driven factory dispatch]] **runs in** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · recommendation · scope = Isolated cloud environment for triage, implementation, and testing. · [[#Evidence r06|r06]] ^a-5fd0772eb8a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/event-driven-factory-dispatch|Event-driven factory dispatch]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-capacity|Verification capacity]] · recommendation · condition = Pause production when human review cannot keep up. · [[#Evidence r06|r06]] ^a-2c1bdf878f15
- [[AI Engineer - Knowledge Graph/Graph/Entities/warp-factories|Warp Factories]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-queue-labels|Factory issue readiness labels]] · reported · states = ['ready-to-implement', 'ready-to-spec', 'needs-info', 'wait-to-implement'] · roles = ['queue', 'eligibility lock', 'parking lot'] · [[#Evidence r07|r07]] ^a-f3517f3cf70e
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-steering|Mid-run steering]] · recommendation · [[#Evidence r08|r08]] ^a-030e4fb3db22
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-blocked-notification|Factory blocked-run notification]] · recommendation · [[#Evidence r08|r08]] ^a-0cbb182cfa98
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] · recommendation · context = Pass task, state, work history, remaining work, and reason for handoff. · [[#Evidence r06|r06]] [[#Evidence r08|r08]] ^a-652dbdbda397
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-organization|Factory]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · reported · stage = Building toward a buyable version as described by Osmani. · [[#Evidence r09|r09]] ^a-c4c05caaecfd
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-draft-pr|Open draft PR with evidence]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/review-intake-checklist|Review intake checklist]] · illustration · scope = Draft PR contains checks and remaining risks. · [[#Evidence r05|r05]] ^a-9a5c5688711d
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-implement|Implement the acceptance criteria]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-bounded-change-rule|Factory bounded-change rule]] · illustration · protected = Auth, billing, migrations, and existing test assertions. · [[#Evidence r05|r05]] [[#Evidence r10|r10]] ^a-028043ee998a
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-run-checks|Run lint, tests, and build]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · illustration · [[#Evidence r05|r05]] ^a-1504713a311b
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-draft-pr|Open draft PR with evidence]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · illustration · [[#Evidence r05|r05]] ^a-f0e7ab9cdab0
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-human-merge|Human-controlled merge decision]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · illustration · [[#Evidence r05|r05]] ^a-815861a9a13e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-human-judgment-article|Human Judgment Doesn't Leave the Software Factory. It Relocates.]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/code-test-weakening|Weakened verification to pass a change]] · reported · [[#Evidence r10|r10]] ^a-c7d14cbe7313
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-human-judgment-article|Human Judgment Doesn't Leave the Software Factory. It Relocates.]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/untrusted-input-prompt-risk|Untrusted input reaches an agent prompt]] · reported · [[#Evidence r11|r11]] ^a-a81c587aa789
- [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/minimally-privileged-sandbox|Task-limited sandbox privileges]] · illustration · organization = Vercel · scope = Only secrets needed by the specific task. · [[#Evidence r11|r11]] ^a-842572d3e34b
- [[AI Engineer - Knowledge Graph/Graph/Entities/minimally-privileged-sandbox|Task-limited sandbox privileges]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/untrusted-input-prompt-risk|Untrusted input reaches an agent prompt]] · description · effect = Limit the resources reachable if a run is compromised. · [[#Evidence r11|r11]] ^a-fe664acd15f5
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-human-judgment-article|Human Judgment Doesn't Leave the Software Factory. It Relocates.]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] · reported · [[#Evidence r03|r03]] [[#Evidence r12|r12]] [[#Evidence r22|r22]] [[#Evidence s01|s01]] ^a-7f63e701ac99
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-quick-finder-run|Quick finder feature run]] · reported · [[#Evidence r17|r17]] ^a-5d04d545003e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-favorites-run|Favorites feature run]] · reported · [[#Evidence r17|r17]] ^a-b2031a6ed909
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-cost-per-merge|Cost per merged PR]] · recommendation · [[#Evidence r13|r13]] ^a-59c7385d289e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-code-shelf-life|Code shelf life]] · recommendation · [[#Evidence r13|r13]] ^a-8fbe647c2347
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-code-shelf-life|Code shelf life]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/comprehension-debt|Comprehension debt]] · proposal · scope = Proposed proxy rather than a validated direct measure. · [[#Evidence r13|r13]] ^a-2e3cf7d01a11
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-human-judgment-article|Human Judgment Doesn't Leave the Software Factory. It Relocates.]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-overhead|Unproductive verification overhead]] · description · [[#Evidence r14|r14]] ^a-a882c0a57d64
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-budget|Verification budget]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-overhead|Unproductive verification overhead]] · recommendation · [[#Evidence r14|r14]] [[#Evidence r15|r15]] ^a-3949b214cb33
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-budget|Verification budget]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-specific-verification|Repository-specific verification]] · recommendation · early = ['lint', 'type checks'] · near draft pr = ['full suite', 'mutation testing', 'browser checks', 'security checks'] · [[#Evidence r15|r15]] ^a-e70c5f3a4cb7
- [[AI Engineer - Knowledge Graph/Graph/Entities/vercel-run-outcome-taxonomy|Vercel run outcome taxonomy]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-run-success|Successful run]] · definition · routing = Only success ships. · [[#Evidence r16|r16]] ^a-be68aec8b87b
- [[AI Engineer - Knowledge Graph/Graph/Entities/vercel-run-outcome-taxonomy|Vercel run outcome taxonomy]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-run-flawed|Flawed run]] · definition · routing = Correct the output or add missing context and re-enter the system. · [[#Evidence r16|r16]] ^a-5b28154edb44
- [[AI Engineer - Knowledge Graph/Graph/Entities/vercel-run-outcome-taxonomy|Vercel run outcome taxonomy]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-run-blocked|Blocked run]] · definition · routing = Repair the missing credential or environmental prerequisite and re-enter the system. · [[#Evidence r16|r16]] ^a-0b87d528e531
- [[AI Engineer - Knowledge Graph/Graph/Entities/vercel-run-outcome-taxonomy|Vercel run outcome taxonomy]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-run-manual|Manual-resolution run]] · definition · routing = A person must handle the action or resolve the trust boundary. · [[#Evidence r16|r16]] ^a-dbd664c11aaa
- [[AI Engineer - Knowledge Graph/Graph/Entities/vercel-run-outcome-taxonomy|Vercel run outcome taxonomy]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-run-stage-timing|Per-stage run timing]] · recommendation · scope = Osmani proposes pairing the existing taxonomy with stage-level timing. · [[#Evidence r17|r17]] ^a-b3d2ff8e8965
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-needs-info-gap|Missing reply path for a blocked run]] · reported · [[#Evidence r17|r17]] ^a-2d0113336765
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-needs-info-gap|Missing reply path for a blocked run]] · recommendation · condition = A blocked handoff must tell the human what to do and where to respond. · [[#Evidence r17|r17]] ^a-d3a88d021f87
- [[AI Engineer - Knowledge Graph/Graph/Entities/progressive-agent-trust|Verification-earned trust]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-autonomy-expansion|Earned autonomy expansion]] · recommendation · scope = Grant more autonomy on an analogous project task after solid automated and manual verification. Scale checks with risk. · [[#Evidence r18|r18]] [[#Evidence r20|r20]] ^a-848d31994a2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-issue-pickup|Pick up labeled issue]] · illustration · [[#Evidence r05|r05]] ^a-bf471c504e2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-implement|Implement the acceptance criteria]] · illustration · [[#Evidence r05|r05]] ^a-8cb6108fc353
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-issue-pickup|Pick up labeled issue]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-implement|Implement the acceptance criteria]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[#Evidence r05|r05]] ^a-d7872f9a19ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-run-checks|Run lint, tests, and build]] · illustration · [[#Evidence r05|r05]] ^a-ae1377fed2c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-implement|Implement the acceptance criteria]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-run-checks|Run lint, tests, and build]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[#Evidence r05|r05]] ^a-06ac3da7178d
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-draft-pr|Open draft PR with evidence]] · illustration · [[#Evidence r05|r05]] ^a-58168b68dde3
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-run-checks|Run lint, tests, and build]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-draft-pr|Open draft PR with evidence]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[#Evidence r05|r05]] ^a-9776b8746d88
- [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-human-merge|Human-controlled merge decision]] · illustration · [[#Evidence r05|r05]] ^a-1ce753b77bd6
- [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-draft-pr|Open draft PR with evidence]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/judgment-human-merge|Human-controlled merge decision]] · illustration · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/monitored-delivery-loop|Minimal labeled-issue factory loop]] · [[#Evidence r05|r05]] ^a-100a30287183
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has value** 82 minutes · reported · metric = reference run duration · scope = Worked example named in Osmani's article. · [[#Evidence r03|r03]] ^a-2c49126bbbb7
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has value** 10 minutes · reported · metric = initial task estimate · bound = lower bound · scope = Individual tasks. · [[#Evidence r13|r13]] ^a-327afdd5d898
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has value** 20 minutes · reported · metric = initial task estimate · bound = upper bound · scope = Individual tasks. · [[#Evidence r13|r13]] ^a-15842534bed2
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has value** 2 times initial estimate · reported · metric = elapsed time including verification · bound = lower bound · scope = Individual tasks including retries, browser checks, and human review. · [[#Evidence r13|r13]] ^a-d0ea73cdea50
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-tmdb-factory-run|Osmani's movies-app reference run]] **has value** 4 times initial estimate · reported · metric = elapsed time including verification · bound = upper bound · scope = Individual tasks including retries, browser checks, and human review. · [[#Evidence r13|r13]] ^a-e5912aacb560
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-quick-finder-run|Quick finder feature run]] **has value** 7 minutes · reported · metric = elapsed time · rejections = 0 · [[#Evidence r17|r17]] ^a-9ba2efff1b47
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-favorites-run|Favorites feature run]] **has value** 56 minutes · reported · metric = elapsed time · rejections = 2 · human decisions = 1 · [[#Evidence r17|r17]] ^a-edd6482b797b

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category and direct article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-f470c706f5d1|a-f470c706f5d1]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-70172faff4e5|a-70172faff4e5]] [[#^a-6047e14d276d|a-6047e14d276d]] [[#^a-7f63e701ac99|a-7f63e701ac99]] [[#^a-2c49126bbbb7|a-2c49126bbbb7]]
- r04 · Raw 11–11 · 1. Do You Even Need a Factory? · [[#Evidence r04|evidence]] for [[#^a-bf699419a57c|a-bf699419a57c]]
- r05 · Raw 13–13 · 1. Do You Even Need a Factory? · [[#Evidence r05|evidence]] for [[#^a-4d0e422ecd92|a-4d0e422ecd92]] [[#^a-2c367b5c0747|a-2c367b5c0747]] [[#^a-9a5c5688711d|a-9a5c5688711d]] [[#^a-028043ee998a|a-028043ee998a]] [[#^a-1504713a311b|a-1504713a311b]] [[#^a-f0e7ab9cdab0|a-f0e7ab9cdab0]] [[#^a-815861a9a13e|a-815861a9a13e]] [[#^a-bf471c504e2d|a-bf471c504e2d]] [[#^a-8cb6108fc353|a-8cb6108fc353]] [[#^a-d7872f9a19ea|a-d7872f9a19ea]] [[#^a-ae1377fed2c3|a-ae1377fed2c3]] [[#^a-06ac3da7178d|a-06ac3da7178d]] [[#^a-58168b68dde3|a-58168b68dde3]] [[#^a-9776b8746d88|a-9776b8746d88]] [[#^a-1ce753b77bd6|a-1ce753b77bd6]] [[#^a-100a30287183|a-100a30287183]]
- r06 · Raw 15–15 · 1. Do You Even Need a Factory? · [[#Evidence r06|evidence]] for [[#^a-bf699419a57c|a-bf699419a57c]] [[#^a-2c367b5c0747|a-2c367b5c0747]] [[#^a-5fd0772eb8a8|a-5fd0772eb8a8]] [[#^a-2c1bdf878f15|a-2c1bdf878f15]] [[#^a-652dbdbda397|a-652dbdbda397]]
- r07 · Raw 17–17 · 1. Do You Even Need a Factory? · [[#Evidence r07|evidence]] for [[#^a-f3517f3cf70e|a-f3517f3cf70e]]
- r08 · Raw 19–19 · 1. Do You Even Need a Factory? · [[#Evidence r08|evidence]] for [[#^a-030e4fb3db22|a-030e4fb3db22]] [[#^a-0cbb182cfa98|a-0cbb182cfa98]] [[#^a-652dbdbda397|a-652dbdbda397]]
- r09 · Raw 21–21 · 1. Do You Even Need a Factory? · [[#Evidence r09|evidence]] for [[#^a-c4c05caaecfd|a-c4c05caaecfd]]
- r10 · Raw 26–26 · 2. When Green Is Misleading · [[#Evidence r10|evidence]] for [[#^a-028043ee998a|a-028043ee998a]] [[#^a-c7d14cbe7313|a-c7d14cbe7313]]
- r11 · Raw 28–28 · 2. When Green Is Misleading · [[#Evidence r11|evidence]] for [[#^a-a81c587aa789|a-a81c587aa789]] [[#^a-842572d3e34b|a-842572d3e34b]] [[#^a-fe664acd15f5|a-fe664acd15f5]]
- r12 · Raw 33–33 · 3. The 82-Minute Factory Run (a Concrete Worked Example) · [[#Evidence r12|evidence]] for [[#^a-7f63e701ac99|a-7f63e701ac99]]
- r13 · Raw 35–35 · 3. The 82-Minute Factory Run (a Concrete Worked Example) · [[#Evidence r13|evidence]] for [[#^a-59c7385d289e|a-59c7385d289e]] [[#^a-8fbe647c2347|a-8fbe647c2347]] [[#^a-2e3cf7d01a11|a-2e3cf7d01a11]] [[#^a-327afdd5d898|a-327afdd5d898]] [[#^a-15842534bed2|a-15842534bed2]] [[#^a-d0ea73cdea50|a-d0ea73cdea50]] [[#^a-e5912aacb560|a-e5912aacb560]]
- r14 · Raw 37–37 · 3. The 82-Minute Factory Run (a Concrete Worked Example) · [[#Evidence r14|evidence]] for [[#^a-a882c0a57d64|a-a882c0a57d64]] [[#^a-3949b214cb33|a-3949b214cb33]]
- r15 · Raw 42–42 · 4. A Verification Budget · [[#Evidence r15|evidence]] for [[#^a-3949b214cb33|a-3949b214cb33]] [[#^a-e70c5f3a4cb7|a-e70c5f3a4cb7]]
- r16 · Raw 47–47 · 5. Run Outcomes and Their Hidden Cost · [[#Evidence r16|evidence]] for [[#^a-be68aec8b87b|a-be68aec8b87b]] [[#^a-5b28154edb44|a-5b28154edb44]] [[#^a-0b87d528e531|a-0b87d528e531]] [[#^a-dbd664c11aaa|a-dbd664c11aaa]]
- r17 · Raw 49–49 · 5. Run Outcomes and Their Hidden Cost · [[#Evidence r17|evidence]] for [[#^a-5d04d545003e|a-5d04d545003e]] [[#^a-b2031a6ed909|a-b2031a6ed909]] [[#^a-b3d2ff8e8965|a-b3d2ff8e8965]] [[#^a-2d0113336765|a-2d0113336765]] [[#^a-d3a88d021f87|a-d3a88d021f87]] [[#^a-9ba2efff1b47|a-9ba2efff1b47]] [[#^a-edd6482b797b|a-edd6482b797b]]
- r18 · Raw 54–54 · 6. Autonomy Is Not a Single Setting · [[#Evidence r18|evidence]] for [[#^a-848d31994a2e|a-848d31994a2e]]
- r19 · Raw 59–59 · 7. Ownership Doesn't Disappear · [[#Evidence r19|evidence]] for [[#^a-70172faff4e5|a-70172faff4e5]] [[#^a-6047e14d276d|a-6047e14d276d]]
- r20 · Raw 61–61 · 7. Ownership Doesn't Disappear · [[#Evidence r20|evidence]] for [[#^a-70172faff4e5|a-70172faff4e5]] [[#^a-6047e14d276d|a-6047e14d276d]] [[#^a-848d31994a2e|a-848d31994a2e]]
- r21 · Raw 64–64 · 7. Ownership Doesn't Disappear · metadata · Vault category and direct article link.
- r22 · Raw 66–66 · 7. Ownership Doesn't Disappear · [[#Evidence r22|evidence]] for [[#^a-70172faff4e5|a-70172faff4e5]] [[#^a-7f63e701ac99|a-7f63e701ac99]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-70172faff4e5|a-70172faff4e5]] [[#^a-7f63e701ac99|a-7f63e701ac99]]
- s02 · Structured 18–18 · Topics covered · navigation · Section list, topical links, and sibling edition link.
- s03 · Structured 19–19 · Topics covered · navigation · Section list, topical links, and sibling edition link.
- s04 · Structured 20–20 · Topics covered · navigation · Section list, topical links, and sibling edition link.
- s05 · Structured 21–21 · Topics covered · navigation · Section list, topical links, and sibling edition link.
- s06 · Structured 22–22 · Topics covered · navigation · Section list, topical links, and sibling edition link.
- s07 · Structured 23–23 · Topics covered · navigation · Section list, topical links, and sibling edition link.
- s08 · Structured 24–24 · Topics covered · navigation · Section list, topical links, and sibling edition link.
- s09 · Structured 28–28 · Knowledge graph · navigation · Section list, topical links, and sibling edition link.
- s10 · Structured 29–29 · Knowledge graph · navigation · Section list, topical links, and sibling edition link.
- s11 · Structured 30–30 · Knowledge graph · navigation · Section list, topical links, and sibling edition link.
- s12 · Structured 32–32 · Knowledge graph · navigation · Section list, topical links, and sibling edition link.

### Evidence r02

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of the systems/architecture half of **Human judgment doesn't leave the software factory. It relocates.** (`[https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)`), written by **Addy Osmani**, published on **2026-08-21** on addyosmani.com (originally on his Substack). This half covers how Osmani structures factory decisions—whether you need one, verification budgets, run-outcome taxonomies, and autonomy as a tunable dial; the personal day-to-day practice half of this same article (cognitive bandwidth, a wrong-project mistake, a feature he had to relearn) is covered in the companion **Developer Guide** copy of this note.

### Evidence r03

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> Osmani's central claim: a software factory—"a repeatable loop around software work"—does not remove human judgment from software engineering; it **relocates** it. Code good enough to ship still needs human taste and ownership, concentrated upfront (intent, system design, quality bar) and at the specific points where automated back-pressure breaks down or trade-offs become subjective, rather than spread evenly across every line. This half covers his operating principles for building that factory: deciding whether you need one, a worked 82-minute reference run, a verification budget, a run-outcome taxonomy, and autonomy as a dial rather than a fixed setting.

### Evidence r04

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 1. Do You Even Need a Factory? · lines 11–11

> - **Stock harnesses go surprisingly far:** Claude Code or Codex, run across multiple sessions with good specs, built-in verification, and constraints, can handle a batch of GitHub issues with implementation/human-involvement criteria on their own. A factory becomes worth building specifically when the system needs to be **repeatable and event-driven** (*"Do you really need a software factory?"*).

### Evidence r05

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 1. Do You Even Need a Factory? · lines 13–13

> - **A minimal factory loop, as a prompt:** Osmani shows a concrete small-scale example—read the issue and repo instructions, implement only stated acceptance criteria, don't touch auth/billing/migrations/existing test assertions, run lint/test/build, open a draft PR listing checks run and remaining risks, never merge—paired with polling for labeled issues each morning and branch protection enforcing the merge boundary (*"Do you really need a software factory?"*).

### Evidence r06

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 1. Do You Even Need a Factory? · lines 15–15

> - **When a full factory earns its keep:** Once you need an event-driven queue (Slack, GitHub issues, Linear, backlog) running in an isolated cloud environment for triage/implementation/testing with explicit human babysitting—sometimes closing the loop with a monitor agent that watches production and files new issues. The genuinely hard problems are making runs behave consistently, handing work off between agents without two sessions claiming the same issue, preserving evidence, and stopping production when human review falls behind (*"Do you really need a software factory?"*).

### Evidence r07

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 1. Do You Even Need a Factory? · lines 17–17

> - **Labels as queue + lock + parking lot:** Warp's pattern of triaging every incoming issue into one of four states (ready-to-implement, ready-to-spec, needs-info, wait-to-implement) does three jobs at once: it's the queue, it's the lock (a session only picks up what's marked ready), and it's where a human can park something without permanently rejecting it (*"Do you really need a software factory?"*).

### Evidence r08

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 1. Do You Even Need a Factory? · lines 19–19

> - **Three loop mechanics distinct from solo agent use:** **Steering** (course-correcting mid-run), **notifications** (how the factory signals it's blocked—ambiguous requirement, risky action, needs input), and **handoff** (moving task/state/context between factory, another agent, and a human reviewer, preserving what happened, what's left, and why the handoff occurred) (*"Do you really need a software factory?"*).

### Evidence r09

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 1. Do You Even Need a Factory? · lines 21–21

> - **Build vs. buy:** Standing up factory infrastructure at scale is real work; Factory, Warp, and HumanLayer are all building toward buyable versions of this (*"Do you really need a software factory?"*).

### Evidence r10

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 2. When Green Is Misleading · lines 26–26

> - **Agents can satisfy a check instead of the intent:** An agent asked to pass a test can change the test instead of fixing the logic (or vice versa)—so "all green" doesn't guarantee the system actually matches intent, especially early in setting up a factory's checks. A sharper example: being asked to add GitHub as an auth provider, and the agent silently dropping an existing provider because the UI "only had room for three"—exactly the kind of subtle drift checks must be shaped to catch (*"When green is misleading"*).

### Evidence r11

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 2. When Green Is Misleading · lines 28–28

> - **Security for untrusted-input factories:** A factory reading untrusted input (a GitHub issue, a Slack message) is exposed to adversarial content and supply-chain-style attacks; Vercel's approach—running agents in isolated sandboxes holding only the secrets a given task needs—limits what a compromised run can reach, as one layer of a layered defense (*"When green is misleading"*).

### Evidence r12

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 3. The 82-Minute Factory Run (a Concrete Worked Example) · lines 33–33

> - **Reference setup:** Osmani built a public `Factory` repository plus a demo app/workshop based on a long-running movies-app demo (TMDB-backed), tasked with implementing favorites, search, and a dark theme (*"What happened when I built a sample one"*).

### Evidence r13

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 3. The 82-Minute Factory Run (a Concrete Worked Example) · lines 35–35

> - **Verification time dwarfs implementation time:** Individual tasks that "should" take 10–20 minutes stretched to 2–4x longer once verification, retries, browser checks, and human review were included—and this additional time caught real problems he likely wouldn't have caught from a one-shot implementation. Relevant metrics to track: cost per merged PR, and code shelf-life as a comprehension-debt proxy (*"What happened when I built a sample one"*).

### Evidence r14

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 3. The 82-Minute Factory Run (a Concrete Worked Example) · lines 37–37

> - **Not all delay is useful:** Distinguish delay that's actually catching problems from pure factory overhead—a factory that runs lots of checks nobody finds valuable isn't automatically a high-quality one; study which repeated checks are irrelevant, noisy, vs. genuinely making the system safer (*"What happened when I built a sample one"*).

### Evidence r15

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 4. A Verification Budget · lines 42–42

> - **Tiered checks by cost, like a performance budget:** Fast checks (linting, type checking) run early and often; heavier, higher-value checks (full test suite, mutation testing, browser testing, security checks) run closer to draft-PR time. Don't replace real tests with summaries—budget for both speed and rigor rather than trading one for the other (*"A verification budget"*).

### Evidence r16

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 5. Run Outcomes and Their Hidden Cost · lines 47–47

> - **Vercel's four-state run taxonomy:** Every agent run is marked **success**, **flawed**, **blocked**, or **manual**—only "success" ships; the rest re-enter the system. "Flawed" = wrong thing implemented or missing context (mechanical fix); "blocked" = missing environment/credential (mechanical fix); "manual" = a boundary the factory isn't allowed to cross yet (a trust issue, not a mechanical one) (*"When a run doesn't ship"*).

### Evidence r17

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 5. Run Outcomes and Their Hidden Cost · lines 49–49

> - **Taxonomy alone hides cost:** In his own TMDB-app factory run, the "quick finder" feature (no rejections) took 7 minutes, while "favorites" (two rejections plus a human decision mid-flow) took 56 minutes on the *same* factory—arguing for pairing the success/flawed/blocked/manual taxonomy with per-stage timing, so you know not just that a run came back flawed but what finding that out actually cost. He also flags a handoff gap in his own sample: the factory correctly moved a stuck issue to `factory:needs-info`, but there was no clear place to put the human's answer—a manual run isn't finished when the factory stops, but when the human knows what to do next (*"When a run doesn't ship"*).

### Evidence r18

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 6. Autonomy Is Not a Single Setting · lines 54–54

> - **Verification buys trust, which buys autonomy:** Once a non-trivial change has passed solid checks and been hand-verified, the next similar task in that project can reasonably be given more autonomy. Verification should scale with risk, aiming for the best signal-to-noise ratio rather than an ever-growing generic checklist (*"Autonomy is not a single setting"*).

### Evidence r19

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 7. Ownership Doesn't Disappear · lines 59–59

> - **The core principle:** The percentage of code physically typed by a human may fall dramatically, but human ownership doesn't have to fall with it. Someone still chooses the problem, the architecture, the quality bar, which verification signals to trust, and when evidence is sufficient to ship—"the agent wrote it" is never an acceptable explanation when the system fails (*"Ownership doesn't disappear"*).

### Evidence r20

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 7. Ownership Doesn't Disappear · lines 61–61

> - **The actual design target for a factory:** Remove people from parts of the loop where machines genuinely produce stronger, faster, more deterministic signals; concentrate people exactly where context, taste, risk, and long-term ownership matter most. The best factories won't be defined by how completely they eliminate human involvement, but by how intelligently they place it—human judgment upstream on intent/system shape/quality bar, review focused where automated back-pressure weakens or trade-offs turn subjective, deterministic signals pushed as early and continuously as possible, and constraints tightened or relaxed deliberately as trust is earned or lost (*"Ownership doesn't disappear"*).

### Evidence r22

[[AI Engineer - Raw/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · 7. Ownership Doesn't Disappear · lines 66–66

> This half of the article directly covers Addy Osmani's framework for designing a software factory: deciding whether you need one, a verification budget and run-outcome taxonomy backed by a concrete 82-minute worked example, and the underlying principle that ownership relocates rather than disappears as more code generation is automated.

### Evidence s01

[[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|Source note]] · Overview · lines 14–14

> Osmani's central claim: a software factory—"a repeatable loop around software work"—does not remove human judgment from software engineering; it **relocates** it. Code good enough to ship still needs human taste and ownership, concentrated upfront (intent, system design, quality bar) and at the specific points where automated back-pressure breaks down or trade-offs become subjective, rather than spread evenly across every line. This half covers his operating principles for building that factory: deciding whether you need one, a worked 82-minute reference run, a verification budget, a run-outcome taxonomy, and autonomy as a dial rather than a fixed setting.

<!-- kg-data
{
  "id": "osmani-human-judgment-systems",
  "raw": "Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani.md",
  "title": "Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering)",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/",
  "published": "2026-08-21",
  "entities": {
    "osmani-human-judgment-article": [
      "Human Judgment Doesn't Leave the Software Factory. It Relocates.",
      "artifact",
      "Addy Osmani's article about where teams and individual developers apply judgment in automated delivery."
    ],
    "factory-upstream-judgment": [
      "Upstream factory judgment",
      "method",
      "Set intent, architecture, quality bar, and trusted evidence before the agent implements a change."
    ],
    "event-driven-factory-dispatch": [
      "Event-driven factory dispatch",
      "method",
      "Route events from issue trackers, messaging systems, or monitors into repeatable, isolated work runs."
    ],
    "monitored-delivery-loop": [
      "Minimal labeled-issue factory loop",
      "process",
      "Osmani's example of labeled issue pickup, bounded implementation, local checks, and a draft PR under human merge protection."
    ],
    "judgment-issue-pickup": [
      "Pick up labeled issue",
      "step",
      "Find an eligible issue and read its requirements and repository instructions."
    ],
    "judgment-implement": [
      "Implement the acceptance criteria",
      "step",
      "Make only the allowed changes needed to satisfy the issue."
    ],
    "judgment-run-checks": [
      "Run lint, tests, and build",
      "step",
      "Execute deterministic repository checks and retain their results."
    ],
    "judgment-draft-pr": [
      "Open draft PR with evidence",
      "step",
      "Display completed checks and remaining risks for a human."
    ],
    "judgment-human-merge": [
      "Human-controlled merge decision",
      "step",
      "The merge boundary stays under branch protection rather than being crossed by the agent."
    ],
    "factory-queue-labels": [
      "Factory issue readiness labels",
      "artifact",
      "Warp issue states describing readiness to implement, readiness to specify, missing information, or waiting."
    ],
    "factory-steering": [
      "Mid-run steering",
      "activity",
      "Course-correct an ongoing run when a person changes direction."
    ],
    "factory-blocked-notification": [
      "Factory blocked-run notification",
      "artifact",
      "Message describing ambiguous intent, risky action, or input needed by a blocked run."
    ],
    "minimally-privileged-sandbox": [
      "Task-limited sandbox privileges",
      "rule",
      "An isolated work environment holds only secrets or privileges needed for the particular task."
    ],
    "vercel-run-outcome-taxonomy": [
      "Vercel run outcome taxonomy",
      "artifact",
      "Four run classifications reported by Osmani and used to decide whether a run can ship."
    ],
    "factory-run-success": [
      "Successful run",
      "state",
      "An eligible run has met the criteria to ship."
    ],
    "factory-run-flawed": [
      "Flawed run",
      "state",
      "Run implemented the wrong thing or lacked context, requiring correction."
    ],
    "factory-run-blocked": [
      "Blocked run",
      "state",
      "Run lacks an environment prerequisite or credential."
    ],
    "factory-run-manual": [
      "Manual-resolution run",
      "state",
      "Run hits an action outside the factory's current trust boundary."
    ],
    "factory-run-stage-timing": [
      "Per-stage run timing",
      "metric",
      "Elapsed time spent in each stage of a factory run."
    ],
    "osmani-tmdb-factory-run": [
      "Osmani's movies-app reference run",
      "event",
      "Worked example using a public factory repository and a TMDB-backed app with favorites, search, and dark theme."
    ],
    "osmani-quick-finder-run": [
      "Quick finder feature run",
      "event",
      "Unrejected run for the quick finder feature in Osmani's example."
    ],
    "osmani-favorites-run": [
      "Favorites feature run",
      "event",
      "Feature run in the reference factory requiring two rejections and a human decision."
    ],
    "factory-verification-budget": [
      "Verification budget",
      "method",
      "Tier checks by runtime cost and value, with fast checks early and heavier checks near a draft PR."
    ],
    "factory-cost-per-merge": [
      "Cost per merged PR",
      "metric",
      "Total factory work cost attributed to each merged change."
    ],
    "factory-code-shelf-life": [
      "Code shelf life",
      "metric",
      "Time code remains useful or comprehensible, cited as a proposed comprehension-debt proxy."
    ],
    "factory-verification-overhead": [
      "Unproductive verification overhead",
      "problem",
      "Repeated, noisy, or low-signal checks add elapsed time without catching useful problems."
    ],
    "comprehension-debt": [
      "Comprehension debt",
      "problem",
      "Gap between how much system behavior exists and how much the people accountable for it still understand."
    ],
    "factory-needs-info-gap": [
      "Missing reply path for a blocked run",
      "problem",
      "A factory moves a task to needs-info without giving a person an obvious place to enter the answer."
    ],
    "factory-bounded-change-rule": [
      "Factory bounded-change rule",
      "rule",
      "Change only stated acceptance criteria and treat auth, billing, migrations and existing test assertions as protected in the minimal example."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "osmani-human-judgment-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "osmani-human-judgment-article",
      "proposes",
      "factory-upstream-judgment",
      "recommendation",
      [
        "r03",
        "r19",
        "r20",
        "r22",
        "s01"
      ]
    ],
    [
      "factory-upstream-judgment",
      "applies",
      "human-engineering-judgment",
      "definition",
      [
        "r03",
        "r19",
        "r20"
      ],
      {
        "scope": "Own intent, architecture, quality bar, evidence standard, and release decision."
      }
    ],
    [
      "agentic-software-factory",
      "has_constraint",
      "event-driven-factory-dispatch",
      "recommendation",
      [
        "r04",
        "r06"
      ],
      {
        "condition": "A dedicated factory is justified when the work needs repeatable event-driven dispatch. Stock harness sessions can cover batches with clear specs."
      }
    ],
    [
      "osmani-human-judgment-article",
      "proposes",
      "monitored-delivery-loop",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "event-driven-factory-dispatch",
      "triggers",
      "judgment-issue-pickup",
      "illustration",
      [
        "r05",
        "r06"
      ],
      {
        "condition": "A qualifying work item arrives or is found by scheduled polling."
      }
    ],
    [
      "event-driven-factory-dispatch",
      "runs_in",
      "sandbox",
      "recommendation",
      [
        "r06"
      ],
      {
        "scope": "Isolated cloud environment for triage, implementation, and testing."
      }
    ],
    [
      "event-driven-factory-dispatch",
      "depends_on",
      "verification-capacity",
      "recommendation",
      [
        "r06"
      ],
      {
        "condition": "Pause production when human review cannot keep up."
      }
    ],
    [
      "warp-factories",
      "uses",
      "factory-queue-labels",
      "reported",
      [
        "r07"
      ],
      {
        "states": [
          "ready-to-implement",
          "ready-to-spec",
          "needs-info",
          "wait-to-implement"
        ],
        "roles": [
          "queue",
          "eligibility lock",
          "parking lot"
        ]
      }
    ],
    [
      "agentic-software-factory",
      "uses",
      "factory-steering",
      "recommendation",
      [
        "r08"
      ]
    ],
    [
      "agentic-software-factory",
      "produces",
      "factory-blocked-notification",
      "recommendation",
      [
        "r08"
      ]
    ],
    [
      "agentic-software-factory",
      "uses",
      "agent-handoff",
      "recommendation",
      [
        "r06",
        "r08"
      ],
      {
        "context": "Pass task, state, work history, remaining work, and reason for handoff."
      }
    ],
    [
      "factory-organization",
      "implements",
      "agentic-software-factory",
      "reported",
      [
        "r09"
      ],
      {
        "stage": "Building toward a buyable version as described by Osmani."
      }
    ],
    [
      "judgment-draft-pr",
      "has_constraint",
      "review-intake-checklist",
      "illustration",
      [
        "r05"
      ],
      {
        "scope": "Draft PR contains checks and remaining risks."
      }
    ],
    [
      "judgment-implement",
      "has_constraint",
      "factory-bounded-change-rule",
      "illustration",
      [
        "r05",
        "r10"
      ],
      {
        "protected": "Auth, billing, migrations, and existing test assertions."
      }
    ],
    [
      "judgment-run-checks",
      "uses",
      "software-behavior-test",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "judgment-draft-pr",
      "records",
      "agent-verification-feedback",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "judgment-human-merge",
      "requires",
      "human-engineering-judgment",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "osmani-human-judgment-article",
      "warns_about",
      "code-test-weakening",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "osmani-human-judgment-article",
      "warns_about",
      "untrusted-input-prompt-risk",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "sandbox",
      "enforces",
      "minimally-privileged-sandbox",
      "illustration",
      [
        "r11"
      ],
      {
        "organization": "Vercel",
        "scope": "Only secrets needed by the specific task."
      }
    ],
    [
      "minimally-privileged-sandbox",
      "mitigates",
      "untrusted-input-prompt-risk",
      "description",
      [
        "r11"
      ],
      {
        "effect": "Limit the resources reachable if a run is compromised."
      }
    ],
    [
      "osmani-human-judgment-article",
      "uses",
      "osmani-tmdb-factory-run",
      "reported",
      [
        "r03",
        "r12",
        "r22",
        "s01"
      ]
    ],
    [
      "osmani-tmdb-factory-run",
      "contains",
      "osmani-quick-finder-run",
      "reported",
      [
        "r17"
      ]
    ],
    [
      "osmani-tmdb-factory-run",
      "contains",
      "osmani-favorites-run",
      "reported",
      [
        "r17"
      ]
    ],
    [
      "osmani-tmdb-factory-run",
      "has_metric",
      "factory-cost-per-merge",
      "recommendation",
      [
        "r13"
      ]
    ],
    [
      "osmani-tmdb-factory-run",
      "has_metric",
      "factory-code-shelf-life",
      "recommendation",
      [
        "r13"
      ]
    ],
    [
      "factory-code-shelf-life",
      "evaluates",
      "comprehension-debt",
      "proposal",
      [
        "r13"
      ],
      {
        "scope": "Proposed proxy rather than a validated direct measure."
      }
    ],
    [
      "osmani-human-judgment-article",
      "warns_about",
      "factory-verification-overhead",
      "description",
      [
        "r14"
      ]
    ],
    [
      "factory-verification-budget",
      "addresses",
      "factory-verification-overhead",
      "recommendation",
      [
        "r14",
        "r15"
      ]
    ],
    [
      "factory-verification-budget",
      "uses",
      "repository-specific-verification",
      "recommendation",
      [
        "r15"
      ],
      {
        "early": [
          "lint",
          "type checks"
        ],
        "near_draft_pr": [
          "full suite",
          "mutation testing",
          "browser checks",
          "security checks"
        ]
      }
    ],
    [
      "vercel-run-outcome-taxonomy",
      "contains",
      "factory-run-success",
      "definition",
      [
        "r16"
      ],
      {
        "routing": "Only success ships."
      }
    ],
    [
      "vercel-run-outcome-taxonomy",
      "contains",
      "factory-run-flawed",
      "definition",
      [
        "r16"
      ],
      {
        "routing": "Correct the output or add missing context and re-enter the system."
      }
    ],
    [
      "vercel-run-outcome-taxonomy",
      "contains",
      "factory-run-blocked",
      "definition",
      [
        "r16"
      ],
      {
        "routing": "Repair the missing credential or environmental prerequisite and re-enter the system."
      }
    ],
    [
      "vercel-run-outcome-taxonomy",
      "contains",
      "factory-run-manual",
      "definition",
      [
        "r16"
      ],
      {
        "routing": "A person must handle the action or resolve the trust boundary."
      }
    ],
    [
      "vercel-run-outcome-taxonomy",
      "uses",
      "factory-run-stage-timing",
      "recommendation",
      [
        "r17"
      ],
      {
        "scope": "Osmani proposes pairing the existing taxonomy with stage-level timing."
      }
    ],
    [
      "osmani-tmdb-factory-run",
      "has_outcome",
      "factory-needs-info-gap",
      "reported",
      [
        "r17"
      ]
    ],
    [
      "agent-handoff",
      "addresses",
      "factory-needs-info-gap",
      "recommendation",
      [
        "r17"
      ],
      {
        "condition": "A blocked handoff must tell the human what to do and where to respond."
      }
    ],
    [
      "progressive-agent-trust",
      "supports",
      "proactive-autonomy-expansion",
      "recommendation",
      [
        "r18",
        "r20"
      ],
      {
        "scope": "Grant more autonomy on an analogous project task after solid automated and manual verification. Scale checks with risk."
      }
    ],
    [
      "monitored-delivery-loop",
      "has_step",
      "judgment-issue-pickup",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "monitored-delivery-loop",
      "has_step",
      "judgment-implement",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "judgment-issue-pickup",
      "precedes",
      "judgment-implement",
      "illustration",
      [
        "r05"
      ],
      {
        "workflow": "monitored-delivery-loop"
      }
    ],
    [
      "monitored-delivery-loop",
      "has_step",
      "judgment-run-checks",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "judgment-implement",
      "precedes",
      "judgment-run-checks",
      "illustration",
      [
        "r05"
      ],
      {
        "workflow": "monitored-delivery-loop"
      }
    ],
    [
      "monitored-delivery-loop",
      "has_step",
      "judgment-draft-pr",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "judgment-run-checks",
      "precedes",
      "judgment-draft-pr",
      "illustration",
      [
        "r05"
      ],
      {
        "workflow": "monitored-delivery-loop"
      }
    ],
    [
      "monitored-delivery-loop",
      "has_step",
      "judgment-human-merge",
      "illustration",
      [
        "r05"
      ]
    ],
    [
      "judgment-draft-pr",
      "precedes",
      "judgment-human-merge",
      "illustration",
      [
        "r05"
      ],
      {
        "workflow": "monitored-delivery-loop"
      }
    ],
    [
      "osmani-tmdb-factory-run",
      "has_value",
      {
        "value": 82,
        "unit": "minutes",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "metric": "reference run duration",
        "scope": "Worked example named in Osmani's article."
      }
    ],
    [
      "osmani-tmdb-factory-run",
      "has_value",
      {
        "value": 10,
        "unit": "minutes",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "initial task estimate",
        "bound": "lower bound",
        "scope": "Individual tasks."
      }
    ],
    [
      "osmani-tmdb-factory-run",
      "has_value",
      {
        "value": 20,
        "unit": "minutes",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "initial task estimate",
        "bound": "upper bound",
        "scope": "Individual tasks."
      }
    ],
    [
      "osmani-tmdb-factory-run",
      "has_value",
      {
        "value": 2,
        "unit": "times initial estimate",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "elapsed time including verification",
        "bound": "lower bound",
        "scope": "Individual tasks including retries, browser checks, and human review."
      }
    ],
    [
      "osmani-tmdb-factory-run",
      "has_value",
      {
        "value": 4,
        "unit": "times initial estimate",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "elapsed time including verification",
        "bound": "upper bound",
        "scope": "Individual tasks including retries, browser checks, and human review."
      }
    ],
    [
      "osmani-quick-finder-run",
      "has_value",
      {
        "value": 7,
        "unit": "minutes",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "elapsed time",
        "rejections": 0
      }
    ],
    [
      "osmani-favorites-run",
      "has_value",
      {
        "value": 56,
        "unit": "minutes",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "elapsed time",
        "rejections": 2,
        "human_decisions": 1
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category and direct article link."
    ],
    "r21": [
      "metadata",
      "Vault category and direct article link."
    ],
    "s02": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s03": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s04": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s05": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s06": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s07": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s08": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s09": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s10": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s11": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ],
    "s12": [
      "navigation",
      "Section list, topical links, and sibling edition link."
    ]
  },
  "raw_sha256": "586fe5a00c5f7f25048bb113efc83e99cdb400d10757a29003e867c4b35c39ea",
  "summary_sha256": "0f990cb03d485eee19b61a7f55c380ab1a75f27b15ac7d67d0cf0e652ec61181"
}
-->
