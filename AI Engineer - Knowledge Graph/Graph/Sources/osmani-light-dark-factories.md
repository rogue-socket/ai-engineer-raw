---
type: kg-source
kg_id: osmani-light-dark-factories
document_key: "addyosmani.com/blog/software-factories"
raw_sha256: 8f46229c943a8479c9faa0983b19c0afd82bbb4936fe1854274f98a9680e5f48
summary_sha256: 1fd16914e0ed505d727c648cd0ddde353b78245957b4c457e3a5657e67614f28
source_kind: article
tags: ["kg/source", "source/article", "topic/software-factories", "topic/verification", "topic/human-judgment"]
source_url: "https://addyosmani.com/blog/software-factories/"
published: "2026-07-20"
---
# Software Factories, Light and Dark

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Raw note]] · [[AI Engineer - Structured/Software Factories, Light and Dark — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/software-factories/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-light-dark-article|Software Factories, Light and Dark]] · reported · [[#Evidence r02|r02]] ^a-76a5de80d925
- [[AI Engineer - Knowledge Graph/Graph/Entities/dex-horthy|Dex Horthy]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-harness-not-enough-talk|Harness Engineering is not Enough]] · reported · [[#Evidence r02|r02]] ^a-9c1ac95a7920
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-light-dark-article|Software Factories, Light and Dark]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-harness-not-enough-talk|Harness Engineering is not Enough]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-42c4970f759f
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] · definition · [[#Evidence r05|r05]] ^a-144d33f29802
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · definition · other components = ['tools', 'durable memory', 'completion gates'] · [[#Evidence r05|r05]] ^a-bfecd29e90ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-f57defea236d
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · scope = Many harnessed loops are coordinated under organizational ownership. · [[#Evidence r03|r03]] [[#Evidence r06|r06]] [[#Evidence r29|r29]] [[#Evidence s01|s01]] ^a-8bd0e3ee70f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-work-queue|Factory work queue]] · definition · [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-19fb5260125a
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-release-review-gate|Factory release review gate]] · definition · [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-9d538b3a15b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-production-feedback|Factory production monitoring feedback]] · description · [[#Evidence r07|r07]] ^a-39776d52f541
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-production-feedback|Factory production monitoring feedback]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-work-queue|Factory work queue]] · description · transfer = Adds follow-up work signals after deployment. · [[#Evidence r07|r07]] ^a-23764b7ee9fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/light-software-factory|Light software factory]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · definition · [[#Evidence r03|r03]] [[#Evidence r16|r16]] [[#Evidence r29|r29]] [[#Evidence s01|s01]] ^a-1b431cf77c7d
- [[AI Engineer - Knowledge Graph/Graph/Entities/dark-software-factory|Dark software factory]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-software-factory|Agentic software factory]] · definition · term origin = Physical lights-out manufacturing. The article gives FANUC and Xiaomi as examples. · [[#Evidence r03|r03]] [[#Evidence r08|r08]] [[#Evidence r29|r29]] [[#Evidence s01|s01]] ^a-2992f4e306ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/dark-software-factory|Dark software factory]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/comprehension-debt|Comprehension debt]] · reported · condition = Change arrives faster than people can understand it while automated tests may continue passing. · [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r12|r12]] [[#Evidence r21|r21]] ^a-9705800bf552
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-dark-factory-case|Horthy's unattended factory experience]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/comprehension-debt|Comprehension debt]] · reported · [[#Evidence r11|r11]] ^a-5bc9852d1d58
- [[AI Engineer - Knowledge Graph/Graph/Entities/dark-software-factory|Dark software factory]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-capacity|Verification capacity]] · recommendation · scope = Autonomy should scale only with cheap, reliable verification. Long-horizon architectural quality is costly to measure. · [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r15|r15]] [[#Evidence r21|r21]] ^a-6fa5ab7a4145
- [[AI Engineer - Knowledge Graph/Graph/Entities/dark-software-factory|Dark software factory]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-oracle|Factory verification oracle]] · recommendation · criterion = ['cheap', 'frequent', 'hard to fool', 'immediate', 'stable over time'] · [[#Evidence r19|r19]] [[#Evidence r20|r20]] ^a-c9bfd1c18b4c
- [[AI Engineer - Knowledge Graph/Graph/Entities/light-software-factory|Light software factory]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-upstream-judgment|Upstream factory judgment]] · recommendation · condition = Expensive incorrect changes, large blast radius, subtle requirements, or decisions shaping long-term work. · [[#Evidence r16|r16]] [[#Evidence r21|r21]] ^a-63039b26ebc3
- [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-boundary|Architecture boundary]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/change-blast-radius|Change blast radius]] · recommendation · supporting design = ['legible layout', 'small call stacks', 'dependency injection', 'types and test seams'] · [[#Evidence r17|r17]] ^a-60f5afca9aba
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-oracle|Factory verification oracle]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · scope = Highly checkable signal can include type checking, property tests or a rubric. · [[#Evidence r17|r17]] [[#Evidence r19|r19]] ^a-611b78078a08
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-nightly-antipattern-fix|Horthy's nightly anti-pattern cleanup]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-oracle|Factory verification oracle]] · illustration · scope = GitHub Actions cron fixes one small, checkable violation and opens a pull request. High-risk areas remain under human review. · [[#Evidence r18|r18]] ^a-9bb335995db4
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-light-dark-article|Software Factories, Light and Dark]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-workflow-graph|Explicit workflow graph]] · recommendation · [[#Evidence r22|r22]] [[#Evidence r23|r23]] [[#Evidence r24|r24]] ^a-f6e04a1ce406
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-workflow-graph|Explicit workflow graph]] · illustration · [[#Evidence r23|r23]] [[#Evidence r24|r24]] ^a-74f70962d7ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/explicit-workflow-graph|Explicit workflow graph]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-back-pressure|Verification back-pressure]] · recommendation · mechanism = Mandatory checks and identifiable failure points constrain allowed control flow. · [[#Evidence r24|r24]] ^a-31917dc384b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-inner-loop|Agent inner loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · description · [[#Evidence r25|r25]] ^a-ea216c82f1fe
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-inner-loop|Agent inner loop]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-review-evidence|Factory review evidence]] · recommendation · [[#Evidence r25|r25]] [[#Evidence r26|r26]] ^a-6e89d98e1437
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-outer-loop|Accountable factory outer loop]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-review-evidence|Factory review evidence]] · recommendation · [[#Evidence r26|r26]] ^a-b4f7cd81885b
- [[AI Engineer - Knowledge Graph/Graph/Entities/factory-outer-loop|Accountable factory outer loop]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · scope = Review approach and diagnosis, choose approval, own consequences. · [[#Evidence r21|r21]] [[#Evidence r25|r25]] [[#Evidence r27|r27]] [[#Evidence r29|r29]] ^a-9e179d25c6de
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-context|Gather loop context]] · description · [[#Evidence r04|r04]] ^a-89c05ac9dab9
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-act|Act inside one loop]] · description · [[#Evidence r04|r04]] ^a-d639e5321fce
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-check|Check action result]] · description · [[#Evidence r04|r04]] ^a-fdf3ec3d4cd8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-context|Gather loop context]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-act|Act inside one loop]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · [[#Evidence r04|r04]] ^a-1c3cb0a24bfb
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-act|Act inside one loop]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-check|Check action result]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · [[#Evidence r04|r04]] ^a-512e42c906ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-check|Check action result]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-context|Gather loop context]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · condition = The result has not met the stop condition. · [[#Evidence r04|r04]] ^a-20814afd19ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-reproduce|Reproduce reported behavior]] · description · [[#Evidence r23|r23]] ^a-2c64420c160d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-needs-info|Request missing behavior information]] · description · [[#Evidence r23|r23]] ^a-86b42acf0592
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-diagnose|Identify the cause]] · description · [[#Evidence r23|r23]] ^a-137cb8a2ff66
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix|Implement a candidate fix]] · description · [[#Evidence r23|r23]] ^a-fc5994809504
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-test|Verify the candidate fix]] · description · [[#Evidence r23|r23]] ^a-d53e16906343
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-review|Approve the tested change]] · description · [[#Evidence r23|r23]] ^a-3e45d12fe804
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-done|Mark the bug-fix workflow done]] · description · [[#Evidence r23|r23]] ^a-0b6593ebab61
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-diagnose|Identify the cause]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix|Implement a candidate fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · [[#Evidence r23|r23]] ^a-9a53721b5f1e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix|Implement a candidate fix]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-test|Verify the candidate fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · [[#Evidence r23|r23]] ^a-d12047ef285e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-reproduce|Reproduce reported behavior]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-needs-info|Request missing behavior information]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = Reproduction lacks required information. · [[#Evidence r23|r23]] ^a-34495ff914ee
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-reproduce|Reproduce reported behavior]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-diagnose|Identify the cause]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = The reported behavior is reproduced. · [[#Evidence r23|r23]] ^a-5302b006d17f
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-test|Verify the candidate fix]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-review|Approve the tested change]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = Tests pass. · [[#Evidence r23|r23]] ^a-ed245df30fee
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-review|Approve the tested change]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-done|Mark the bug-fix workflow done]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = The reviewer approves. · [[#Evidence r23|r23]] ^a-20c9cafc2cb6
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-test|Verify the candidate fix]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix|Implement a candidate fix]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-bug-fix-workflow|Osmani's bug-fix workflow example]] · condition = Verification fails and the fix needs revision. · [[#Evidence r23|r23]] ^a-3444eaa8e475
- [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-dark-factory-case|Horthy's unattended factory experience]] **has value** 4 months · reported · metric = operation without a human reading code · scope = Horthy retrospective experience cited by Osmani. · approximate = True · [[#Evidence r11|r11]] ^a-9546220eab27
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has value** 3 steps · reported · metric = rough agent working horizon · scope = Dex Horthy's rule of thumb as quoted by Osmani. · role = lower typical bound · [[#Evidence r20|r20]] ^a-f8629b89bac8
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has value** 10 steps · reported · metric = rough agent working horizon · scope = Dex Horthy's rule of thumb as quoted by Osmani. · role = upper typical bound · [[#Evidence r20|r20]] ^a-5248abbc93f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **has value** 20 steps · reported · metric = rough agent working horizon · scope = Dex Horthy's rule of thumb as quoted by Osmani. · role = after this point attention reportedly starts to degrade · [[#Evidence r20|r20]] ^a-914328c21d2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/light-software-factory|Light software factory]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · illustration · example = Osmani contrasts roughly one hour reviewing a decision with reviewing a 2,000-line diff versus a 200-line plan. This is an illustration. · [[#Evidence r16|r16]] ^a-22394b2f6375

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category and canonical article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-76a5de80d925|a-76a5de80d925]] [[#^a-9c1ac95a7920|a-9c1ac95a7920]] [[#^a-42c4970f759f|a-42c4970f759f]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-42c4970f759f|a-42c4970f759f]] [[#^a-8bd0e3ee70f1|a-8bd0e3ee70f1]] [[#^a-1b431cf77c7d|a-1b431cf77c7d]] [[#^a-2992f4e306ea|a-2992f4e306ea]]
- r04 · Raw 11–11 · 1. The Three-Layer Stack: Loop → Harness → Factory · [[#Evidence r04|evidence]] for [[#^a-f57defea236d|a-f57defea236d]] [[#^a-89c05ac9dab9|a-89c05ac9dab9]] [[#^a-d639e5321fce|a-d639e5321fce]] [[#^a-fdf3ec3d4cd8|a-fdf3ec3d4cd8]] [[#^a-1c3cb0a24bfb|a-1c3cb0a24bfb]] [[#^a-512e42c906ea|a-512e42c906ea]] [[#^a-20814afd19ae|a-20814afd19ae]]
- r05 · Raw 13–13 · 1. The Three-Layer Stack: Loop → Harness → Factory · [[#Evidence r05|evidence]] for [[#^a-144d33f29802|a-144d33f29802]] [[#^a-bfecd29e90ab|a-bfecd29e90ab]] [[#^a-f57defea236d|a-f57defea236d]]
- r06 · Raw 15–15 · 1. The Three-Layer Stack: Loop → Harness → Factory · [[#Evidence r06|evidence]] for [[#^a-f57defea236d|a-f57defea236d]] [[#^a-8bd0e3ee70f1|a-8bd0e3ee70f1]] [[#^a-19fb5260125a|a-19fb5260125a]] [[#^a-9d538b3a15b7|a-9d538b3a15b7]]
- r07 · Raw 17–17 · 1. The Three-Layer Stack: Loop → Harness → Factory · [[#Evidence r07|evidence]] for [[#^a-19fb5260125a|a-19fb5260125a]] [[#^a-9d538b3a15b7|a-9d538b3a15b7]] [[#^a-39776d52f541|a-39776d52f541]] [[#^a-23764b7ee9fb|a-23764b7ee9fb]]
- r08 · Raw 22–22 · 2. What "Dark" Actually Means, and Why It's Tempting · [[#Evidence r08|evidence]] for [[#^a-2992f4e306ea|a-2992f4e306ea]]
- r09 · Raw 24–24 · 2. What "Dark" Actually Means, and Why It's Tempting · [[#Evidence r09|evidence]] for [[#^a-9705800bf552|a-9705800bf552]]
- r10 · Raw 29–29 · 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough · [[#Evidence r10|evidence]] for [[#^a-9705800bf552|a-9705800bf552]]
- r11 · Raw 31–31 · 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough · [[#Evidence r11|evidence]] for [[#^a-5bc9852d1d58|a-5bc9852d1d58]] [[#^a-9546220eab27|a-9546220eab27]]
- r12 · Raw 33–33 · 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough · [[#Evidence r12|evidence]] for [[#^a-9705800bf552|a-9705800bf552]]
- r13 · Raw 38–38 · 4. The Bottleneck Was Never Generation · [[#Evidence r13|evidence]] for [[#^a-6fa5ab7a4145|a-6fa5ab7a4145]]
- r14 · Raw 40–40 · 4. The Bottleneck Was Never Generation · [[#Evidence r14|evidence]] for [[#^a-6fa5ab7a4145|a-6fa5ab7a4145]]
- r15 · Raw 42–42 · 4. The Bottleneck Was Never Generation · [[#Evidence r15|evidence]] for [[#^a-6fa5ab7a4145|a-6fa5ab7a4145]]
- r16 · Raw 47–47 · 5. Turning the Lights Back On · [[#Evidence r16|evidence]] for [[#^a-1b431cf77c7d|a-1b431cf77c7d]] [[#^a-63039b26ebc3|a-63039b26ebc3]] [[#^a-22394b2f6375|a-22394b2f6375]]
- r17 · Raw 49–49 · 5. Turning the Lights Back On · [[#Evidence r17|evidence]] for [[#^a-60f5afca9aba|a-60f5afca9aba]] [[#^a-611b78078a08|a-611b78078a08]]
- r18 · Raw 51–51 · 5. Turning the Lights Back On · [[#Evidence r18|evidence]] for [[#^a-9bb335995db4|a-9bb335995db4]]
- r19 · Raw 56–56 · 6. What Actually Earns a Loop "Dark" (Fully Automated) Status · [[#Evidence r19|evidence]] for [[#^a-c9bfd1c18b4c|a-c9bfd1c18b4c]] [[#^a-611b78078a08|a-611b78078a08]]
- r20 · Raw 58–58 · 6. What Actually Earns a Loop "Dark" (Fully Automated) Status · [[#Evidence r20|evidence]] for [[#^a-c9bfd1c18b4c|a-c9bfd1c18b4c]] [[#^a-f8629b89bac8|a-f8629b89bac8]] [[#^a-5248abbc93f9|a-5248abbc93f9]] [[#^a-914328c21d2d|a-914328c21d2d]]
- r21 · Raw 60–60 · 6. What Actually Earns a Loop "Dark" (Fully Automated) Status · [[#Evidence r21|evidence]] for [[#^a-9705800bf552|a-9705800bf552]] [[#^a-6fa5ab7a4145|a-6fa5ab7a4145]] [[#^a-63039b26ebc3|a-63039b26ebc3]] [[#^a-9e179d25c6de|a-9e179d25c6de]]
- r22 · Raw 65–65 · 7. Loops, Graphs, or State Machines? · [[#Evidence r22|evidence]] for [[#^a-f6e04a1ce406|a-f6e04a1ce406]]
- r23 · Raw 67–67 · 7. Loops, Graphs, or State Machines? · [[#Evidence r23|evidence]] for [[#^a-f6e04a1ce406|a-f6e04a1ce406]] [[#^a-74f70962d7ed|a-74f70962d7ed]] [[#^a-2c64420c160d|a-2c64420c160d]] [[#^a-86b42acf0592|a-86b42acf0592]] [[#^a-137cb8a2ff66|a-137cb8a2ff66]] [[#^a-fc5994809504|a-fc5994809504]] [[#^a-d53e16906343|a-d53e16906343]] [[#^a-3e45d12fe804|a-3e45d12fe804]] [[#^a-0b6593ebab61|a-0b6593ebab61]] [[#^a-9a53721b5f1e|a-9a53721b5f1e]] [[#^a-d12047ef285e|a-d12047ef285e]] [[#^a-34495ff914ee|a-34495ff914ee]] [[#^a-5302b006d17f|a-5302b006d17f]] [[#^a-ed245df30fee|a-ed245df30fee]] [[#^a-20c9cafc2cb6|a-20c9cafc2cb6]] [[#^a-3444eaa8e475|a-3444eaa8e475]]
- r24 · Raw 69–69 · 7. Loops, Graphs, or State Machines? · [[#Evidence r24|evidence]] for [[#^a-f6e04a1ce406|a-f6e04a1ce406]] [[#^a-74f70962d7ed|a-74f70962d7ed]] [[#^a-31917dc384b4|a-31917dc384b4]]
- r25 · Raw 74–74 · 8. Where the Human Actually Goes · [[#Evidence r25|evidence]] for [[#^a-ea216c82f1fe|a-ea216c82f1fe]] [[#^a-6e89d98e1437|a-6e89d98e1437]] [[#^a-9e179d25c6de|a-9e179d25c6de]]
- r26 · Raw 76–76 · 8. Where the Human Actually Goes · [[#Evidence r26|evidence]] for [[#^a-6e89d98e1437|a-6e89d98e1437]] [[#^a-b4f7cd81885b|a-b4f7cd81885b]]
- r27 · Raw 78–78 · 8. Where the Human Actually Goes · [[#Evidence r27|evidence]] for [[#^a-9e179d25c6de|a-9e179d25c6de]]
- r28 · Raw 81–81 · 8. Where the Human Actually Goes · metadata · Vault category and canonical article link.
- r29 · Raw 83–83 · 8. Where the Human Actually Goes · [[#Evidence r29|evidence]] for [[#^a-8bd0e3ee70f1|a-8bd0e3ee70f1]] [[#^a-1b431cf77c7d|a-1b431cf77c7d]] [[#^a-2992f4e306ea|a-2992f4e306ea]] [[#^a-9e179d25c6de|a-9e179d25c6de]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-8bd0e3ee70f1|a-8bd0e3ee70f1]] [[#^a-1b431cf77c7d|a-1b431cf77c7d]] [[#^a-2992f4e306ea|a-2992f4e306ea]]
- s02 · Structured 17–17 · Topics covered · navigation · Section and topic navigation.
- s03 · Structured 18–18 · Topics covered · navigation · Section and topic navigation.
- s04 · Structured 19–19 · Topics covered · navigation · Section and topic navigation.
- s05 · Structured 20–20 · Topics covered · navigation · Section and topic navigation.
- s06 · Structured 21–21 · Topics covered · navigation · Section and topic navigation.
- s07 · Structured 22–22 · Topics covered · navigation · Section and topic navigation.
- s08 · Structured 23–23 · Topics covered · navigation · Section and topic navigation.
- s09 · Structured 24–24 · Topics covered · navigation · Section and topic navigation.
- s10 · Structured 28–28 · Knowledge graph · navigation · Section and topic navigation.
- s11 · Structured 29–29 · Knowledge graph · navigation · Section and topic navigation.

### Evidence r02

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Software Factories, Light and Dark** (`[https://addyosmani.com/blog/software-factories/](https://addyosmani.com/blog/software-factories/)`), written by **Addy Osmani**, published on **2026-07-20** on addyosmani.com (originally on his Substack), building on **Dex Horthy's** (HumanLayer) AI Engineer World's Fair talk *"Harness Engineering is not Enough: Why Software Factories Fail,"* focusing on engineering setups, harnesses/scaffolding, verification, and where human judgment belongs as factories scale.

### Evidence r03

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> Osmani defines a **software factory** as "harnessing loops at scale," and frames the central choice as **light vs. dark**: run the loop with humans still reading and judging (light factory—trading speed for retained understanding) or let agents scope/build/ship code with nobody really reading it (dark factory). His core argument, building on Horthy's talk: generation, tests, and scanning are all near-zero-cost at scale, but **verification is the one box that stubbornly resists scaling**—so the real engineering problem isn't producing more code, it's deciding which loops have earned full automation and which still need a human in the loop, and *where in the pipeline* that human judgment should sit.

### Evidence r04

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 1. The Three-Layer Stack: Loop → Harness → Factory · lines 11–11

> - **A loop is the atomic unit:** One agent doing a single job on repeat—gather context, take an action, check the result, go again until a condition is met. Loop engineering means designing the small system that prompts the agent, rather than prompting it turn by turn yourself (*"The loop is the atom."*).

### Evidence r05

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 1. The Three-Layer Stack: Loop → Harness → Factory · lines 13–13

> - **A harness is the walls around the loop:** The sandbox it runs in, the tools it can reach, the memory that survives between runs, and the gates that define "done." A raw model with no harness will happily spin forever—the harness is what makes it safe and useful (*"The loop is the atom."*).

### Evidence r06

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 1. The Three-Layer Stack: Loop → Harness → Factory · lines 15–15

> - **A factory is many harnessed loops at once:** Fed by a work queue and drained through a review gate into production, with humans owning the whole system from above—"not a bigger agent; it is an org chart made of loops." The real paradigm shift is moving from writing code to building and running the factory that writes it (*"The loop is the atom."*).

### Evidence r07

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 1. The Three-Layer Stack: Loop → Harness → Factory · lines 17–17

> - **The closed-loop diagram:** Intent (from engineering leadership and engineers) and production signals (incidents, user requests) feed a work queue → the harness builds a change → automated checks (CI, tests, static analysis, scanning) run at near-zero cost → a **review gate** is the one expensive, non-scaling step → deploy ships it → monitoring feeds signals back into the queue. Every box is cheap except the amber "judgment" box (*"The factory, drawn"*).

### Evidence r08

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 2. What "Dark" Actually Means, and Why It's Tempting · lines 22–22

> - **Borrowed from manufacturing, literally:** The term comes from physical lights-out factories (FANUC since 2001, Xiaomi's 2024 facility) where robots don't need light and no human reads what's assembled. In software, "dark" means the diff ships verified only by machines, with nobody—author, reviewer, or shipper—having actually read it (*"Why we call it 'dark'"*).

### Evidence r09

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 2. What "Dark" Actually Means, and Why It's Tempting · lines 24–24

> - **Why it's seductive at first:** Removing the review step makes perceived vertical throughput jump dramatically ("like you've broken the sound barrier")—but surviving dark workflows long-term is harder than it looks, because the costs are buried, not absent (*"Why we call it 'dark'"*).

### Evidence r10

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough · lines 29–29

> - **The core failure mode:** Models are good at bounded tasks but face comprehension debt in anything beyond an immediate, small-scope change—especially in complex brownfield systems. **Comprehension debt** is the widening gap between how much code exists and how much any human still understands; a dark factory doesn't pay this down, it takes it on as fast as possible, with tests staying green the entire time (*"Harness engineering is not enough"*).

### Evidence r11

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough · lines 31–31

> - **Dex Horthy's concrete failure:** Running a fully automated code factory for ~4 months with no human reading the code required painstaking manual debugging to pinpoint what had gone wrong—the underlying tension is between maximizing token utilization (the metric treated as progress) and preserving how much of the system any human still understands at a given moment (*"Harness engineering is not enough"*).

### Evidence r12

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 3. Comprehension Debt: Why Harness Engineering Alone Isn't Enough · lines 33–33

> - **The reckoning is quiet, not dramatic:** Where a dark factory shines is burning through pristine-looking code while tests stay green—the eventual failure isn't a dramatic collapse, it's "quiet and late" (*"Harness engineering is not enough"*).

### Evidence r13

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 4. The Bottleneck Was Never Generation · lines 38–38

> - **Back-pressure as the governing rule:** You can only hand a loop as much autonomy as you can cheaply and reliably verify—not one inch more. Verification, not generation, is the actual constraint on a factory (*"The bottleneck was never generation"*).

### Evidence r14

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 4. The Bottleneck Was Never Generation · lines 40–40

> - **Volume isn't the real problem—unverifiable volume is:** High volume without trustworthy gates produces manufactured defects almost by definition; that's just back-pressure asserting itself again (*"The bottleneck was never generation"*).

### Evidence r15

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 4. The Bottleneck Was Never Generation · lines 42–42

> - **Why better models don't automatically close the gap:** Training a model against architectural excellence is far harder than training it to pass simple tests—cost functions for good architecture aren't measured in seconds but in months/years, so "tidy gradients" for that kind of judgment are effectively impossible to compute. Generation is a wide mouth; verification is the narrow neck; speeding up the mouth just deepens the pile at the neck (*"The bottleneck was never generation"*).

### Evidence r16

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 5. Turning the Lights Back On · lines 47–47

> - **Lit factories move judgment upstream, not just back to the end:** Rather than tacking review onto the end of the pipeline, a lit factory puts human judgment at the *start*—on product, design, and architecture decisions, before an agent's loop even begins. An upfront hour of decision review turns what would be a frustrating 2,000-line code review into a quick read of a 200-line plan (*"Turning the lights back on"*).

### Evidence r17

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 5. Turning the Lights Back On · lines 49–49

> - **The safety net is just good architecture, finally paying a second dividend:** Good types/method signatures (catching mistakes at compile time), test seams that pin behavior and make change observable, legible code layout, short call stacks, well-defined component boundaries limiting blast radius, and dependency injection—none of this is new, but it now also functions as a cheap, hard-to-fake safety net against agent mistakes, because coding agents are reinforcement-trained to be fluent with tools, not to preserve long-term maintainability (*"Turning the lights back on"*).

### Evidence r18

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 5. Turning the Lights Back On · lines 51–51

> - **A concrete safe, unattended loop:** Horthy describes a nightly GitHub Actions cron that fixes exactly one anti-pattern (a lint violation, a needlessly optional prop), commits, and opens one small PR—fully automatable because the scope is tiny and the check is cheap. Loops touching auth, billing, or a public API contract stay lit—you don't want to wake up to a broken one of those (*"Turning the lights back on"*).

### Evidence r19

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 6. What Actually Earns a Loop "Dark" (Fully Automated) Status · lines 56–56

> - **The test for full automation:** The check must be cheap, run at high frequency, and rely on an oracle that can't be easily faked out (green/red checks, type gates, property tests, a review agent with a real rubric)—and that oracle must answer immediately without drifting over time (*"What earns a loop the dark"*).

### Evidence r20

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 6. What Actually Earns a Loop "Dark" (Fully Automated) Status · lines 58–58

> - **Short loops verify more cheaply than long ones:** Dex's rule of thumb—an agent holds up for roughly 3–10 steps, starts losing the thread past 20—because context accumulation makes longer loops more likely to wander and hide mistakes in the corners. Sprawling loops never earn lights-out status for exactly this reason (*"What earns a loop the dark"*).

### Evidence r21

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 6. What Actually Earns a Loop "Dark" (Fully Automated) Status · lines 60–60

> - **What keeps a loop lit:** If a wrong answer is expensive and only a human can catch it—subtle production bugs tests can't catch, large blast radius, decisions shaping a year or more of future work—keep it lit. The danger is setting every switch the same way: all-dark risks a comprehension-debt collapse months later; all-lit creates a review bottleneck nobody can clear in time. The skilled job is deciding, loop by loop, where each switch goes (*"What earns a loop the dark"*).

### Evidence r22

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 7. Loops, Graphs, or State Machines? · lines 65–65

> - **Autonomy was always walking a graph:** Any task handed to an agent implicitly becomes a graph/finite-state-machine/control-flow structure—every node an explicit step, every edge an explicit condition. The "new" move of letting a model freely pick its own path tool-call by tool-call felt like liberation until it met a 10-year-old codebase; owning your control flow (i.e., drawing the graph back in) is the discipline people are now rediscovering (*"Loops, graphs or state machines?"*).

### Evidence r23

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 7. Loops, Graphs, or State Machines? · lines 67–67

> - **Loop vs. graph in practice (a bug fix):** As a pure loop, the agent decides everything as it goes—what to chase, what to change, which tests to run, whether to retry or declare victory. As a graph, the path is pre-mapped: reproduce the bug (or request more info) → find cause → try a fix → run tests → failing routes back to the fix, passing routes to review → only approval reaches "done." The agent is still clever *inside* each node; it just can't wander off the sanctioned paths (*"Loops, graphs or state machines?"*).

### Evidence r24

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 7. Loops, Graphs, or State Machines? · lines 69–69

> - **The graph is back-pressure drawn as a diagram:** You trade some agent freedom for mandatory checks and legible failure points—when a run dies, you can point at the exact node that killed it. Osmani connects this to Horthy's observation that most "agents" are really "mostly deterministic code, with LLM steps sprinkled in at just the right points," and to the broader convergence visible in LangGraph, LlamaIndex Workflows, and David Khourshid's framing of this as state machines and the actor model resurfacing in new clothes. (Clarification: "graph" here means a predefined directed workflow graph, not a knowledge graph.) (*"Loops, graphs or state machines?"*).

### Evidence r25

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 8. Where the Human Actually Goes · lines 74–74

> - **The human didn't leave—they moved to the outer loop:** Agents can investigate a bug, diagnose it, implement a fix, run tests, and write a report—that's the inner loop, and they can do it efficiently. The job that was never automated is the **outer loop**: deciding whether the approach is even right, verifying the diagnosis and implementation are sound, approving the change, and carrying the consequences of being wrong (*"Where the human actually goes"*).

### Evidence r26

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 8. Where the Human Actually Goes · lines 76–76

> - **Evidence is the boundary between the two loops:** Diffs, tests, logs, and a brief explanation connecting them are what let a human oversee the outer loop without redoing the inner loop's work for every single change—types, test seams, and rubrics make this oversight tractable at scale (*"Where the human actually goes"*).

### Evidence r27

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 8. Where the Human Actually Goes · lines 78–78

> - **The closing image:** "Robots are fine operating in the dark, but humans need to see what they're doing. If everything on the factory floor is dark, and you can't see anything, and you can't even find the light switch, that's where the danger is." (*"Where the human actually goes"*).

### Evidence r29

[[AI Engineer - Raw/Software Factories, Light and Dark — Addy Osmani|Source note]] · 8. Where the Human Actually Goes · lines 83–83

> This article directly covers Addy Osmani's "light vs. dark" framework for software factories—building on Dex Horthy's talk—explaining why generation and testing scale to near-zero cost while verification remains the bottleneck, how comprehension debt accumulates invisibly in fully dark factories, which loops can safely earn full automation, and why engineers' real job relocates to owning the outer loop (deciding, verifying, approving, and carrying consequences) rather than writing every diff themselves.

### Evidence s01

[[AI Engineer - Structured/Software Factories, Light and Dark — Addy Osmani|Source note]] · Overview · lines 13–13

> Osmani defines a **software factory** as "harnessing loops at scale," and frames the central choice as **light vs. dark**: run the loop with humans still reading and judging (light factory—trading speed for retained understanding) or let agents scope/build/ship code with nobody really reading it (dark factory). His core argument, building on Horthy's talk: generation, tests, and scanning are all near-zero-cost at scale, but **verification is the one box that stubbornly resists scaling**—so the real engineering problem isn't producing more code, it's deciding which loops have earned full automation and which still need a human in the loop, and *where in the pipeline* that human judgment should sit.

<!-- kg-data
{
  "id": "osmani-light-dark-factories",
  "raw": "Software Factories, Light and Dark — Addy Osmani.md",
  "title": "Software Factories, Light and Dark",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/software-factories/",
  "published": "2026-07-20",
  "entities": {
    "osmani-light-dark-article": [
      "Software Factories, Light and Dark",
      "artifact",
      "Osmani's article on harnessed software delivery, automation eligibility and human oversight."
    ],
    "horthy-harness-not-enough-talk": [
      "Harness Engineering is not Enough",
      "artifact",
      "Earlier Dex Horthy talk on comprehension-debt failures in software factories cited by Osmani."
    ],
    "agent-execution-loop": [
      "Agent execution loop",
      "process",
      "Repeat context gathering, action, and verification until a condition is met."
    ],
    "osmani-loop-context": [
      "Gather loop context",
      "step",
      "Collect context required for a single job."
    ],
    "osmani-loop-act": [
      "Act inside one loop",
      "step",
      "Perform work toward the job."
    ],
    "osmani-loop-check": [
      "Check action result",
      "step",
      "Use the loop's feedback to determine whether to finish or continue."
    ],
    "light-software-factory": [
      "Light software factory",
      "concept",
      "Factory mode with humans exercising judgment and understanding relevant work."
    ],
    "dark-software-factory": [
      "Dark software factory",
      "concept",
      "Factory mode in which the change ships with machine verification and nobody reading its diff."
    ],
    "factory-work-queue": [
      "Factory work queue",
      "artifact",
      "Queue of work from engineering intent and monitored production signals."
    ],
    "factory-release-review-gate": [
      "Factory release review gate",
      "rule",
      "Decision boundary between candidate work and deployment."
    ],
    "factory-production-feedback": [
      "Factory production monitoring feedback",
      "activity",
      "Turn production incidents or other live observations into further work signals."
    ],
    "horthy-dark-factory-case": [
      "Horthy's unattended factory experience",
      "event",
      "Earlier fully automated operation cited by Osmani as requiring painful manual debugging."
    ],
    "factory-verification-oracle": [
      "Factory verification oracle",
      "rule",
      "Fast, reliable rule or evaluator that decides whether a given work unit meets its acceptance conditions."
    ],
    "horthy-nightly-antipattern-fix": [
      "Horthy's nightly anti-pattern cleanup",
      "implementation",
      "Scheduled job that automatically fixes one narrowly scoped code pattern and opens a small PR."
    ],
    "explicit-workflow-graph": [
      "Explicit workflow graph",
      "method",
      "Specifies allowed workflow steps, conditions, feedback paths, and exits while allowing agent decisions within steps."
    ],
    "osmani-bug-fix-workflow": [
      "Osmani's bug-fix workflow example",
      "process",
      "Explicit sequence for reproducing, diagnosing, fixing, testing, and approving a software defect change."
    ],
    "osmani-bug-reproduce": [
      "Reproduce reported behavior",
      "step",
      "Establish that the software bug can be reproduced."
    ],
    "osmani-bug-needs-info": [
      "Request missing behavior information",
      "step",
      "Ask for relevant facts when reproduction cannot proceed."
    ],
    "osmani-bug-diagnose": [
      "Identify the cause",
      "step",
      "Locate the cause of the reproducible behavior."
    ],
    "osmani-bug-fix": [
      "Implement a candidate fix",
      "step",
      "Change the software to address the diagnosed cause."
    ],
    "osmani-bug-test": [
      "Verify the candidate fix",
      "step",
      "Run tests to determine whether the fix works."
    ],
    "osmani-bug-review": [
      "Approve the tested change",
      "step",
      "Ask the reviewer to judge the evidence and change."
    ],
    "osmani-bug-done": [
      "Mark the bug-fix workflow done",
      "step",
      "Close the workflow after approval."
    ],
    "factory-inner-loop": [
      "Agent inner loop",
      "concept",
      "Agent executes bounded software work under a harness."
    ],
    "factory-outer-loop": [
      "Accountable factory outer loop",
      "concept",
      "Human decides what to build and accepts responsibility for approval and its consequences."
    ],
    "factory-review-evidence": [
      "Factory review evidence",
      "artifact",
      "Diff, test results, logs and rationale passed from the work loop to the decision loop."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "osmani-light-dark-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "dex-horthy",
      "author_of",
      "horthy-harness-not-enough-talk",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "osmani-light-dark-article",
      "uses",
      "horthy-harness-not-enough-talk",
      "reported",
      [
        "r02",
        "r03"
      ]
    ],
    [
      "agent-harness",
      "enforces",
      "agent-quality-gate",
      "definition",
      [
        "r05"
      ]
    ],
    [
      "agent-harness",
      "uses",
      "sandbox",
      "definition",
      [
        "r05"
      ],
      {
        "other_components": [
          "tools",
          "durable memory",
          "completion gates"
        ]
      }
    ],
    [
      "agent-harness",
      "supports",
      "agent-execution-loop",
      "definition",
      [
        "r04",
        "r05",
        "r06"
      ]
    ],
    [
      "agentic-software-factory",
      "contains",
      "agent-execution-loop",
      "definition",
      [
        "r03",
        "r06",
        "r29",
        "s01"
      ],
      {
        "scope": "Many harnessed loops are coordinated under organizational ownership."
      }
    ],
    [
      "agentic-software-factory",
      "has_part",
      "factory-work-queue",
      "definition",
      [
        "r06",
        "r07"
      ]
    ],
    [
      "agentic-software-factory",
      "applies",
      "factory-release-review-gate",
      "definition",
      [
        "r06",
        "r07"
      ]
    ],
    [
      "agentic-software-factory",
      "uses",
      "factory-production-feedback",
      "description",
      [
        "r07"
      ]
    ],
    [
      "factory-production-feedback",
      "produces",
      "factory-work-queue",
      "description",
      [
        "r07"
      ],
      {
        "transfer": "Adds follow-up work signals after deployment."
      }
    ],
    [
      "light-software-factory",
      "subtype_of",
      "agentic-software-factory",
      "definition",
      [
        "r03",
        "r16",
        "r29",
        "s01"
      ]
    ],
    [
      "dark-software-factory",
      "subtype_of",
      "agentic-software-factory",
      "definition",
      [
        "r03",
        "r08",
        "r29",
        "s01"
      ],
      {
        "term_origin": "Physical lights-out manufacturing. The article gives FANUC and Xiaomi as examples."
      }
    ],
    [
      "dark-software-factory",
      "contributes_to",
      "comprehension-debt",
      "reported",
      [
        "r09",
        "r10",
        "r12",
        "r21"
      ],
      {
        "condition": "Change arrives faster than people can understand it while automated tests may continue passing."
      }
    ],
    [
      "horthy-dark-factory-case",
      "has_outcome",
      "comprehension-debt",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "dark-software-factory",
      "has_constraint",
      "verification-capacity",
      "recommendation",
      [
        "r13",
        "r14",
        "r15",
        "r21"
      ],
      {
        "scope": "Autonomy should scale only with cheap, reliable verification. Long-horizon architectural quality is costly to measure."
      }
    ],
    [
      "dark-software-factory",
      "requires",
      "factory-verification-oracle",
      "recommendation",
      [
        "r19",
        "r20"
      ],
      {
        "criterion": [
          "cheap",
          "frequent",
          "hard to fool",
          "immediate",
          "stable over time"
        ]
      }
    ],
    [
      "light-software-factory",
      "applies",
      "factory-upstream-judgment",
      "recommendation",
      [
        "r16",
        "r21"
      ],
      {
        "condition": "Expensive incorrect changes, large blast radius, subtle requirements, or decisions shaping long-term work."
      }
    ],
    [
      "architecture-boundary",
      "mitigates",
      "change-blast-radius",
      "recommendation",
      [
        "r17"
      ],
      {
        "supporting_design": [
          "legible layout",
          "small call stacks",
          "dependency injection",
          "types and test seams"
        ]
      }
    ],
    [
      "factory-verification-oracle",
      "uses",
      "software-behavior-test",
      "recommendation",
      [
        "r17",
        "r19"
      ],
      {
        "scope": "Highly checkable signal can include type checking, property tests or a rubric."
      }
    ],
    [
      "horthy-nightly-antipattern-fix",
      "uses",
      "factory-verification-oracle",
      "illustration",
      [
        "r18"
      ],
      {
        "scope": "GitHub Actions cron fixes one small, checkable violation and opens a pull request. High-risk areas remain under human review."
      }
    ],
    [
      "osmani-light-dark-article",
      "proposes",
      "explicit-workflow-graph",
      "recommendation",
      [
        "r22",
        "r23",
        "r24"
      ]
    ],
    [
      "osmani-bug-fix-workflow",
      "implements",
      "explicit-workflow-graph",
      "illustration",
      [
        "r23",
        "r24"
      ]
    ],
    [
      "explicit-workflow-graph",
      "applies",
      "verification-back-pressure",
      "recommendation",
      [
        "r24"
      ],
      {
        "mechanism": "Mandatory checks and identifiable failure points constrain allowed control flow."
      }
    ],
    [
      "factory-inner-loop",
      "uses",
      "agent-execution-loop",
      "description",
      [
        "r25"
      ]
    ],
    [
      "factory-inner-loop",
      "produces",
      "factory-review-evidence",
      "recommendation",
      [
        "r25",
        "r26"
      ]
    ],
    [
      "factory-outer-loop",
      "consumes",
      "factory-review-evidence",
      "recommendation",
      [
        "r26"
      ]
    ],
    [
      "factory-outer-loop",
      "requires",
      "human-engineering-judgment",
      "recommendation",
      [
        "r21",
        "r25",
        "r27",
        "r29"
      ],
      {
        "scope": "Review approach and diagnosis, choose approval, own consequences."
      }
    ],
    [
      "agent-execution-loop",
      "has_step",
      "osmani-loop-context",
      "description",
      [
        "r04"
      ]
    ],
    [
      "agent-execution-loop",
      "has_step",
      "osmani-loop-act",
      "description",
      [
        "r04"
      ]
    ],
    [
      "agent-execution-loop",
      "has_step",
      "osmani-loop-check",
      "description",
      [
        "r04"
      ]
    ],
    [
      "osmani-loop-context",
      "precedes",
      "osmani-loop-act",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "agent-execution-loop"
      }
    ],
    [
      "osmani-loop-act",
      "precedes",
      "osmani-loop-check",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "agent-execution-loop"
      }
    ],
    [
      "osmani-loop-check",
      "repeats",
      "osmani-loop-context",
      "description",
      [
        "r04"
      ],
      {
        "workflow": "agent-execution-loop",
        "condition": "The result has not met the stop condition."
      }
    ],
    [
      "osmani-bug-fix-workflow",
      "has_step",
      "osmani-bug-reproduce",
      "description",
      [
        "r23"
      ]
    ],
    [
      "osmani-bug-fix-workflow",
      "has_step",
      "osmani-bug-needs-info",
      "description",
      [
        "r23"
      ]
    ],
    [
      "osmani-bug-fix-workflow",
      "has_step",
      "osmani-bug-diagnose",
      "description",
      [
        "r23"
      ]
    ],
    [
      "osmani-bug-fix-workflow",
      "has_step",
      "osmani-bug-fix",
      "description",
      [
        "r23"
      ]
    ],
    [
      "osmani-bug-fix-workflow",
      "has_step",
      "osmani-bug-test",
      "description",
      [
        "r23"
      ]
    ],
    [
      "osmani-bug-fix-workflow",
      "has_step",
      "osmani-bug-review",
      "description",
      [
        "r23"
      ]
    ],
    [
      "osmani-bug-fix-workflow",
      "has_step",
      "osmani-bug-done",
      "description",
      [
        "r23"
      ]
    ],
    [
      "osmani-bug-diagnose",
      "precedes",
      "osmani-bug-fix",
      "description",
      [
        "r23"
      ],
      {
        "workflow": "osmani-bug-fix-workflow"
      }
    ],
    [
      "osmani-bug-fix",
      "precedes",
      "osmani-bug-test",
      "description",
      [
        "r23"
      ],
      {
        "workflow": "osmani-bug-fix-workflow"
      }
    ],
    [
      "osmani-bug-reproduce",
      "branches_to",
      "osmani-bug-needs-info",
      "description",
      [
        "r23"
      ],
      {
        "workflow": "osmani-bug-fix-workflow",
        "condition": "Reproduction lacks required information."
      }
    ],
    [
      "osmani-bug-reproduce",
      "branches_to",
      "osmani-bug-diagnose",
      "description",
      [
        "r23"
      ],
      {
        "workflow": "osmani-bug-fix-workflow",
        "condition": "The reported behavior is reproduced."
      }
    ],
    [
      "osmani-bug-test",
      "branches_to",
      "osmani-bug-review",
      "description",
      [
        "r23"
      ],
      {
        "workflow": "osmani-bug-fix-workflow",
        "condition": "Tests pass."
      }
    ],
    [
      "osmani-bug-review",
      "branches_to",
      "osmani-bug-done",
      "description",
      [
        "r23"
      ],
      {
        "workflow": "osmani-bug-fix-workflow",
        "condition": "The reviewer approves."
      }
    ],
    [
      "osmani-bug-test",
      "repeats",
      "osmani-bug-fix",
      "description",
      [
        "r23"
      ],
      {
        "workflow": "osmani-bug-fix-workflow",
        "condition": "Verification fails and the fix needs revision."
      }
    ],
    [
      "horthy-dark-factory-case",
      "has_value",
      {
        "value": 4,
        "unit": "months",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "operation without a human reading code",
        "scope": "Horthy retrospective experience cited by Osmani.",
        "approximate": true
      }
    ],
    [
      "agent-execution-loop",
      "has_value",
      {
        "value": 3,
        "unit": "steps",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "rough agent working horizon",
        "scope": "Dex Horthy's rule of thumb as quoted by Osmani.",
        "role": "lower typical bound"
      }
    ],
    [
      "agent-execution-loop",
      "has_value",
      {
        "value": 10,
        "unit": "steps",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "rough agent working horizon",
        "scope": "Dex Horthy's rule of thumb as quoted by Osmani.",
        "role": "upper typical bound"
      }
    ],
    [
      "agent-execution-loop",
      "has_value",
      {
        "value": 20,
        "unit": "steps",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "rough agent working horizon",
        "scope": "Dex Horthy's rule of thumb as quoted by Osmani.",
        "role": "after this point attention reportedly starts to degrade"
      }
    ],
    [
      "light-software-factory",
      "uses",
      "design-decision-context",
      "illustration",
      [
        "r16"
      ],
      {
        "example": "Osmani contrasts roughly one hour reviewing a decision with reviewing a 2,000-line diff versus a 200-line plan. This is an illustration."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category and canonical article link."
    ],
    "r28": [
      "metadata",
      "Vault category and canonical article link."
    ],
    "s02": [
      "navigation",
      "Section and topic navigation."
    ],
    "s03": [
      "navigation",
      "Section and topic navigation."
    ],
    "s04": [
      "navigation",
      "Section and topic navigation."
    ],
    "s05": [
      "navigation",
      "Section and topic navigation."
    ],
    "s06": [
      "navigation",
      "Section and topic navigation."
    ],
    "s07": [
      "navigation",
      "Section and topic navigation."
    ],
    "s08": [
      "navigation",
      "Section and topic navigation."
    ],
    "s09": [
      "navigation",
      "Section and topic navigation."
    ],
    "s10": [
      "navigation",
      "Section and topic navigation."
    ],
    "s11": [
      "navigation",
      "Section and topic navigation."
    ]
  },
  "raw_sha256": "8f46229c943a8479c9faa0983b19c0afd82bbb4936fe1854274f98a9680e5f48",
  "summary_sha256": "1fd16914e0ed505d727c648cd0ddde353b78245957b4c457e3a5657e67614f28"
}
-->
