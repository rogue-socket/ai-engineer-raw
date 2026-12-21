---
type: kg-source
kg_id: sugi-seven-orchestration-patterns-2026
document_key: "youtube:IA6tr2Vq-3s"
raw_sha256: f5d04dac0ec0ba9ca5499d7d9dc4fce54db02cb7f4b23b4520553fe8465758b9
summary_sha256: 75985ac76927e72ad7527519a8d7490c3572855c2503c5229192e5fb72fa7c4f
source_kind: talk
tags: ["kg/source", "source/talk", "topic/orchestration", "topic/evaluation"]
source_url: "https://www.youtube.com/watch?v=IA6tr2Vq-3s"
published: "2026-11-30"
---
# 7 Agent Orchestration Patterns Backed by Research

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Raw note]] · [[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Structured note]]

[Published source](https://www.youtube.com/watch?v=IA6tr2Vq-3s)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/yk-sugi|YK Sugi]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] · recommendation · choice = Consider task decomposability, evaluator quality, and coordination cost. · [[#Evidence r02|r02]] [[#Evidence s01|s01]] ^a-fe6fa1852e31
- [[AI Engineer - Knowledge Graph/Graph/Entities/builder-verifier|Builder and verifier]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/builder-implementation-step|Builder implementation step]] · recommendation · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-9e1d59ac1974
- [[AI Engineer - Knowledge Graph/Graph/Entities/builder-verifier|Builder and verifier]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/fresh-verification-step|Fresh verifier step]] · recommendation · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-c8a133a9ca7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/builder-implementation-step|Builder implementation step]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/fresh-verification-step|Fresh verifier step]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/builder-verifier|Builder and verifier]] · [[#Evidence r04|r04]] ^a-6dd60129b6b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/fresh-verification-step|Fresh verifier step]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/read-only-review|Read-only review]] · recommendation · condition = Fresh thread and check against requirements. · [[#Evidence r04|r04]] ^a-2bfce96a157f
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-lanes|Parallel lanes]] · recommendation · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-031300bae766
- [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-lanes|Parallel lanes]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/decomposable-task|Decomposable task]] · recommendation · [[#Evidence r05|r05]] [[#Evidence s02|s02]] [[#Evidence s06|s06]] ^a-3180f808322b
- [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-lanes|Parallel lanes]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/disjoint-file-ownership|Disjoint file ownership]] · recommendation · [[#Evidence r05|r05]] [[#Evidence s02|s02]] [[#Evidence s06|s06]] ^a-5a398610d3fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-lanes|Parallel lanes]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/integration-check|Integration check]] · recommendation · timing = After combining the outputs. · [[#Evidence r05|r05]] [[#Evidence s06|s06]] ^a-21b120d2389b
- [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n|Best of N]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n-generate|Generate Best-of-N alternatives]] · description · [[#Evidence r06|r06]] [[#Evidence s02|s02]] ^a-ac0b0048597f
- [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n|Best of N]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n-select|Select a passing alternative]] · description · [[#Evidence r06|r06]] [[#Evidence s02|s02]] ^a-3af193b129f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n-generate|Generate Best-of-N alternatives]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n-select|Select a passing alternative]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n|Best of N]] · [[#Evidence r06|r06]] ^a-a16b4382f167
- [[AI Engineer - Knowledge Graph/Graph/Entities/best-of-n-select|Select a passing alternative]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/automated-evaluator|Automated evaluator]] · recommendation · condition = The selector can identify passing candidates and compute budget covers the attempts. · [[#Evidence r06|r06]] [[#Evidence s02|s02]] [[#Evidence s04|s04]] ^a-d93c1e16028f
- [[AI Engineer - Knowledge Graph/Graph/Entities/council-of-models|Council of models]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/blinded-comparison|Blinded comparison]] · recommendation · scope = Subjective design or architecture trade-offs; synthesize useful ideas after comparison. · [[#Evidence r07|r07]] [[#Evidence s02|s02]] ^a-0c81f82ab07a
- [[AI Engineer - Knowledge Graph/Graph/Entities/specialist-review|Specialist review]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/read-only-review|Read-only review]] · recommendation · scope = Separate concerns on the same artifact, then consolidate. · [[#Evidence r08|r08]] [[#Evidence s02|s02]] ^a-c9a0e9053a43
- [[AI Engineer - Knowledge Graph/Graph/Entities/verbatim-handoff|Verbatim instruction handoff]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/user-request|User request]] · description · [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-75c2fbde1799
- [[AI Engineer - Knowledge Graph/Graph/Entities/verbatim-handoff|Verbatim instruction handoff]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/handoff-intent-loss|Handoff intent loss]] · recommendation · [[#Evidence r09|r09]] [[#Evidence s02|s02]] [[#Evidence s05|s05]] ^a-454ea1afbb3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-handoff|Agent handoff]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/coordination-overhead|Coordination overhead]] · description · observed risks = Delay, repetition of context, and loss of instruction detail. · [[#Evidence r11|r11]] ^a-d3e34d0574e0
- [[AI Engineer - Knowledge Graph/Graph/Entities/yk-sugi|YK Sugi]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/single-agent-baseline|Single-agent baseline]] · recommendation · condition = Use single-thread execution for simple or tightly sequenced work. · [[#Evidence r11|r11]] [[#Evidence s06|s06]] ^a-e5d73b5a849a
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-design|Council design stage]] · description · [[#Evidence r10|r10]] [[#Evidence s02|s02]] ^a-3d872d081b51
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-build|Build and verify stage]] · description · [[#Evidence r10|r10]] [[#Evidence s02|s02]] ^a-1158f7007d85
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-review|Specialist findings stage]] · description · [[#Evidence r10|r10]] [[#Evidence s02|s02]] ^a-fb8f99ff6363
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-design|Council design stage]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/council-of-models|Council of models]] · description · [[#Evidence r10|r10]] ^a-fcb1be71048f
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-build|Build and verify stage]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/builder-verifier|Builder and verifier]] · description · [[#Evidence r10|r10]] ^a-32be0b9f0007
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-review|Specialist findings stage]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/specialist-review|Specialist review]] · description · [[#Evidence r10|r10]] ^a-589cc9b66457
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-design|Council design stage]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-build|Build and verify stage]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] · [[#Evidence r10|r10]] ^a-90c977c9aecb
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-build|Build and verify stage]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-review|Specialist findings stage]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] · [[#Evidence r10|r10]] ^a-b1973b560707
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-review|Specialist findings stage]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-loop-build|Build and verify stage]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] · condition = Review findings require implementation rework. · [[#Evidence r10|r10]] ^a-be8ffe58dc55
- [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-cpp-demo|Sugi’s C++ physics, light, and sound demo]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sugi-combined-loop|Sugi's combined orchestration loop]] · illustration · control run = Unreported · project = C++ physics, light, and sound simulation · [[#Evidence r11|r11]] [[#Evidence s05|s05]] ^a-bf33014425c6
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-scaling-study|Towards a Science of Scaling Agent Systems]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/decomposable-task|Decomposable task]] · reported · reported result = Multi-agent coordination improved some decomposable workloads. · [[#Evidence s03|s03]] ^a-a734b3980430
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-scaling-study|Towards a Science of Scaling Agent Systems]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sequential-planning-benchmark|Sequential planning benchmark]] · reported · reported result = Multi-agent coordination degraded performance on this benchmark. · [[#Evidence s03|s03]] ^a-cfb6c867e38d
- [[AI Engineer - Knowledge Graph/Graph/Entities/large-language-monkeys-study|Large Language Monkeys repeated sampling study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/swe-bench-lite|SWE-bench Lite]] · reported · reported result = Repeated sampling increased coverage. · [[#Evidence s04|s04]] ^a-41ae6fd11a68
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/task-success-rate|Task success rate]] · recommendation · comparison = Single-agent baseline · [[#Evidence s06|s06]] ^a-3f6ac3aa735d
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-latency|Agent latency]] · recommendation · [[#Evidence s06|s06]] ^a-2f9814be71f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-agent-orchestration|Multi-agent orchestration]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/per-task-cost|Cost per task]] · recommendation · include = Review and retries · [[#Evidence s06|s06]] ^a-102ed9aec4b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-scaling-study|Towards a Science of Scaling Agent Systems]] **has value** 180 configurations · reported · measurement = Controlled configuration count · [[#Evidence s03|s03]] ^a-200cd1dcf668

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification or citation retained with the source.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-fe6fa1852e31|a-fe6fa1852e31]]
- r03 · Raw 5–5 · Opening · metadata · Classification or citation retained with the source.
- r04 · Raw 9–9 · Seven orchestration patterns · [[#Evidence r04|evidence]] for [[#^a-9e1d59ac1974|a-9e1d59ac1974]] [[#^a-c8a133a9ca7f|a-c8a133a9ca7f]] [[#^a-6dd60129b6b6|a-6dd60129b6b6]] [[#^a-2bfce96a157f|a-2bfce96a157f]]
- r05 · Raw 10–10 · Seven orchestration patterns · [[#Evidence r05|evidence]] for [[#^a-031300bae766|a-031300bae766]] [[#^a-3180f808322b|a-3180f808322b]] [[#^a-5a398610d3fc|a-5a398610d3fc]] [[#^a-21b120d2389b|a-21b120d2389b]]
- r06 · Raw 11–11 · Seven orchestration patterns · [[#Evidence r06|evidence]] for [[#^a-ac0b0048597f|a-ac0b0048597f]] [[#^a-3af193b129f6|a-3af193b129f6]] [[#^a-a16b4382f167|a-a16b4382f167]] [[#^a-d93c1e16028f|a-d93c1e16028f]]
- r07 · Raw 12–12 · Seven orchestration patterns · [[#Evidence r07|evidence]] for [[#^a-0c81f82ab07a|a-0c81f82ab07a]]
- r08 · Raw 13–13 · Seven orchestration patterns · [[#Evidence r08|evidence]] for [[#^a-c9a0e9053a43|a-c9a0e9053a43]]
- r09 · Raw 14–14 · Seven orchestration patterns · [[#Evidence r09|evidence]] for [[#^a-75c2fbde1799|a-75c2fbde1799]] [[#^a-454ea1afbb3c|a-454ea1afbb3c]]
- r10 · Raw 15–15 · Seven orchestration patterns · [[#Evidence r10|evidence]] for [[#^a-3d872d081b51|a-3d872d081b51]] [[#^a-1158f7007d85|a-1158f7007d85]] [[#^a-fb8f99ff6363|a-fb8f99ff6363]] [[#^a-fcb1be71048f|a-fcb1be71048f]] [[#^a-32be0b9f0007|a-32be0b9f0007]] [[#^a-589cc9b66457|a-589cc9b66457]] [[#^a-90c977c9aecb|a-90c977c9aecb]] [[#^a-b1973b560707|a-b1973b560707]] [[#^a-be8ffe58dc55|a-be8ffe58dc55]]
- r11 · Raw 19–19 · Coordination cost · [[#Evidence r11|evidence]] for [[#^a-d3e34d0574e0|a-d3e34d0574e0]] [[#^a-e5d73b5a849a|a-e5d73b5a849a]] [[#^a-bf33014425c6|a-bf33014425c6]]
- s01 · Structured 21–21 · Overview · [[#Evidence s01|evidence]] for [[#^a-fe6fa1852e31|a-fe6fa1852e31]]
- s02 · Structured 25–33 · Pattern selection · [[#Evidence s02|evidence]] for [[#^a-9e1d59ac1974|a-9e1d59ac1974]] [[#^a-c8a133a9ca7f|a-c8a133a9ca7f]] [[#^a-031300bae766|a-031300bae766]] [[#^a-3180f808322b|a-3180f808322b]] [[#^a-5a398610d3fc|a-5a398610d3fc]] [[#^a-ac0b0048597f|a-ac0b0048597f]] [[#^a-3af193b129f6|a-3af193b129f6]] [[#^a-d93c1e16028f|a-d93c1e16028f]] [[#^a-0c81f82ab07a|a-0c81f82ab07a]] [[#^a-c9a0e9053a43|a-c9a0e9053a43]] [[#^a-454ea1afbb3c|a-454ea1afbb3c]] [[#^a-3d872d081b51|a-3d872d081b51]] [[#^a-1158f7007d85|a-1158f7007d85]] [[#^a-fb8f99ff6363|a-fb8f99ff6363]]
- s03 · Structured 37–37 · Evidence and limits · [[#Evidence s03|evidence]] for [[#^a-a734b3980430|a-a734b3980430]] [[#^a-cfb6c867e38d|a-cfb6c867e38d]] [[#^a-200cd1dcf668|a-200cd1dcf668]]
- s04 · Structured 38–38 · Evidence and limits · [[#Evidence s04|evidence]] for [[#^a-d93c1e16028f|a-d93c1e16028f]] [[#^a-41ae6fd11a68|a-41ae6fd11a68]]
- s05 · Structured 39–39 · Evidence and limits · [[#Evidence s05|evidence]] for [[#^a-75c2fbde1799|a-75c2fbde1799]] [[#^a-454ea1afbb3c|a-454ea1afbb3c]] [[#^a-bf33014425c6|a-bf33014425c6]]
- s06 · Structured 43–43 · Practical implications · [[#Evidence s06|evidence]] for [[#^a-3180f808322b|a-3180f808322b]] [[#^a-5a398610d3fc|a-5a398610d3fc]] [[#^a-21b120d2389b|a-21b120d2389b]] [[#^a-e5d73b5a849a|a-e5d73b5a849a]] [[#^a-3f6ac3aa735d|a-3f6ac3aa735d]] [[#^a-2f9814be71f9|a-2f9814be71f9]] [[#^a-102ed9aec4b9|a-102ed9aec4b9]]
- s07 · Structured 47–47 · Knowledge graph · navigation · Existing article or concept navigation.
- s08 · Structured 48–48 · Knowledge graph · navigation · Existing article or concept navigation.
- s09 · Structured 49–49 · Knowledge graph · navigation · Existing article or concept navigation.
- s10 · Structured 50–50 · Knowledge graph · navigation · Existing article or concept navigation.
- s11 · Structured 51–51 · Knowledge graph · navigation · Existing article or concept navigation.
- s12 · Structured 55–55 · Source · metadata · Classification or citation retained with the source.

### Evidence r02

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Opening · lines 3–3

> **Source** — [7 Agent Orchestration Patterns Backed by Research](https://www.youtube.com/watch?v=IA6tr2Vq-3s), presented by YK Sugi and published by CS Dojo on 2026-11-30 (14m 26s).

### Evidence r04

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Seven orchestration patterns · lines 9–9

> 1. **Builder and verifier.** Have one agent implement the change and a fresh, read-only agent check it against the requirements. [01:44](https://youtu.be/IA6tr2Vq-3s?t=104)

### Evidence r05

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Seven orchestration patterns · lines 10–10

> 2. **Parallel lanes.** Give agents independent changes with separate file ownership. Bring the changes together and verify integration once the lanes finish. [02:32](https://youtu.be/IA6tr2Vq-3s?t=152)

### Evidence r06

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Seven orchestration patterns · lines 11–11

> 3. **Best of N.** Generate independent implementations of the same task. Use tests or a repeatable score to choose among them. [03:45](https://youtu.be/IA6tr2Vq-3s?t=225)

### Evidence r07

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Seven orchestration patterns · lines 12–12

> 4. **Council of models.** For design decisions with subjective trade-offs, collect independent proposals, compare them with the model labels hidden, and synthesize promising ideas. [05:06](https://youtu.be/IA6tr2Vq-3s?t=306)

### Evidence r08

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Seven orchestration patterns · lines 13–13

> 5. **Specialist reviewers.** Assign independent read-only reviews of distinct concerns, then consolidate their findings. [06:57](https://youtu.be/IA6tr2Vq-3s?t=417)

### Evidence r09

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Seven orchestration patterns · lines 14–14

> 6. **Pass instructions verbatim.** Include the original request when the coordinator hands off a task so the worker can see the user’s precise constraints. [10:15](https://youtu.be/IA6tr2Vq-3s?t=615)

### Evidence r10

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Seven orchestration patterns · lines 15–15

> 7. **Super team loop.** Use a council for the design, a builder and verifier for implementation, and specialist reviewers for the result. Repeat the relevant stages to address findings. [11:03](https://youtu.be/IA6tr2Vq-3s?t=663)

### Evidence r11

[[AI Engineer - Raw/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Coordination cost · lines 19–19

> Start with one thread for simple or tightly sequenced work. Every handoff can add delay, repeated context, and opportunities to lose intent. Sugi demonstrates the combined loop with a C++ physics, light, and sound project. The demo illustrates the workflow and has no reported control run. [08:42](https://youtu.be/IA6tr2Vq-3s?t=522) · [09:20](https://youtu.be/IA6tr2Vq-3s?t=560) · [12:13](https://youtu.be/IA6tr2Vq-3s?t=733)

### Evidence s01

[[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Overview · lines 21–21

> Sugi offers seven practical patterns for agent-assisted coding. The choice depends on whether work can be split safely, whether outputs can be scored automatically, and how costly coordination is for the task.

### Evidence s02

[[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Pattern selection · lines 25–33

> | Situation | Pattern |
> | --- | --- |
> | A change needs an independent check against requirements | Builder and verifier |
> | Several changes have separate dependencies and file ownership | Parallel lanes |
> | Multiple solutions can be compared with the same tests or score | Best of N |
> | Architecture or design calls for qualitative judgment | Council of models |
> | Reviewers need to inspect different failure modes in the same artifact | Specialist reviewers |
> | A coordinator may lose constraints during a handoff | Pass the original instruction verbatim |
> | A substantial change needs design, implementation, and review | Combine the council, builder and verifier, and specialist reviewers |

### Evidence s03

[[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Evidence and limits · lines 37–37

> - In a controlled study across 180 configurations, multi-agent coordination helped some decomposable tasks and hurt performance on the sequential planning benchmark. [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296)

### Evidence s04

[[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Evidence and limits · lines 38–38

> - Repeated sampling increased coverage on SWE-bench Lite. An actual best-of-N workflow needs a selector that can identify a passing candidate and a budget for running the attempts. [Large Language Monkeys](https://arxiv.org/abs/2407.21787)

### Evidence s05

[[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Evidence and limits · lines 39–39

> - The C++ simulation illustrates the combined workflow. Sugi describes it as an engineering experiment and cites studies of individual components. The verbatim handoff is a practical technique from his own setup. [10:15](https://youtu.be/IA6tr2Vq-3s?t=615) · [11:03](https://youtu.be/IA6tr2Vq-3s?t=663) · [12:13](https://youtu.be/IA6tr2Vq-3s?t=733)

### Evidence s06

[[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|Source note]] · Practical implications · lines 43–43

> Use one agent as a baseline. When adding parallelism, assign disjoint work or isolate competing attempts, and reserve an integration check. Compare the result with the baseline on task success, elapsed time, and total cost including review and retries.

<!-- kg-data
{
  "id": "sugi-seven-orchestration-patterns-2026",
  "raw": "7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo.md",
  "title": "7 Agent Orchestration Patterns Backed by Research",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=IA6tr2Vq-3s",
  "published": "2026-11-30",
  "entities": {
    "yk-sugi": [
      "YK Sugi",
      "person",
      "CS Dojo speaker comparing practical multi-agent coding patterns."
    ],
    "multi-agent-orchestration": [
      "Multi-agent orchestration",
      "process",
      "Coordinate distinct agent roles, information, and artifacts toward a joint task."
    ],
    "builder-verifier": [
      "Builder and verifier",
      "method",
      "Use a distinct builder and a fresh read-only verifier for the same change."
    ],
    "builder-implementation-step": [
      "Builder implementation step",
      "step",
      "The builder writes the proposed change."
    ],
    "fresh-verification-step": [
      "Fresh verifier step",
      "step",
      "A separate read-only agent checks the change against requirements."
    ],
    "read-only-review": [
      "Read-only review",
      "activity",
      "Assess an artifact without the reviewer also changing the artifact."
    ],
    "parallel-lanes": [
      "Parallel lanes",
      "method",
      "Delegate separable tasks to independent workers that own disjoint files or work."
    ],
    "disjoint-file-ownership": [
      "Disjoint file ownership",
      "rule",
      "One active lane owns edits to a given file or module."
    ],
    "integration-check": [
      "Integration check",
      "activity",
      "Verify that independently produced changes work together when combined."
    ],
    "best-of-n": [
      "Best of N",
      "method",
      "Generate independent alternatives for one task and select one using a scoring or acceptance mechanism."
    ],
    "best-of-n-generate": [
      "Generate Best-of-N alternatives",
      "step",
      "Generate independent candidate solutions to the same task."
    ],
    "best-of-n-select": [
      "Select a passing alternative",
      "step",
      "Compare and choose candidates using reproducible criteria."
    ],
    "automated-evaluator": [
      "Automated evaluator",
      "system",
      "A repeatable test or scoring procedure for candidate outputs."
    ],
    "council-of-models": [
      "Council of models",
      "method",
      "Solicit independent design proposals from several models and synthesize useful ideas."
    ],
    "blinded-comparison": [
      "Blinded comparison",
      "activity",
      "Evaluate candidate proposals with model identities hidden."
    ],
    "specialist-review": [
      "Specialist review",
      "method",
      "Assign reviewers distinct concerns and consolidate their results."
    ],
    "verbatim-handoff": [
      "Verbatim instruction handoff",
      "method",
      "Forward the original user instruction alongside a delegated task."
    ],
    "agent-handoff": [
      "Agent handoff",
      "activity",
      "Transfer work, instructions, or results from one agent role to another."
    ],
    "user-request": [
      "User request",
      "artifact",
      "The user's actual instruction and constraints for a task."
    ],
    "handoff-intent-loss": [
      "Handoff intent loss",
      "problem",
      "A delegation omits or distorts constraints that a downstream worker needs."
    ],
    "single-agent-baseline": [
      "Single-agent baseline",
      "experiment",
      "Reference performance when the same kind of task is attempted by one agent."
    ],
    "coordination-overhead": [
      "Coordination overhead",
      "problem",
      "Delay, repeated context, integration, or lost information introduced by coordination."
    ],
    "sugi-combined-loop": [
      "Sugi's combined orchestration loop",
      "process",
      "A design council, builder and verifier, and specialist review combined with a rework loop."
    ],
    "sugi-loop-design": [
      "Council design stage",
      "step",
      "Use the council to compare and synthesize designs."
    ],
    "sugi-loop-build": [
      "Build and verify stage",
      "step",
      "Implement and independently verify the selected design."
    ],
    "sugi-loop-review": [
      "Specialist findings stage",
      "step",
      "Review separate concerns and combine findings."
    ],
    "sugi-cpp-demo": [
      "Sugi’s C++ physics, light, and sound demo",
      "experiment",
      "Illustrative combined workflow demonstration without a reported control run."
    ],
    "agent-scaling-study": [
      "Towards a Science of Scaling Agent Systems",
      "experiment",
      "Controlled benchmark comparison across 180 agent system configurations."
    ],
    "sequential-planning-benchmark": [
      "Sequential planning benchmark",
      "benchmark",
      "The benchmark in the scaling study where interacting dependencies penalize coordination."
    ],
    "decomposable-task": [
      "Decomposable task",
      "task",
      "A task that can be divided into sufficiently independent pieces of work."
    ],
    "large-language-monkeys-study": [
      "Large Language Monkeys repeated sampling study",
      "experiment",
      "Study of coverage achieved by repeated inference sampling."
    ],
    "swe-bench-lite": [
      "SWE-bench Lite",
      "benchmark",
      "Software issue benchmark used in a cited repeated sampling study."
    ],
    "task-success-rate": [
      "Task success rate",
      "metric",
      "Fraction of tasks completing with the required outcome."
    ]
  },
  "claims": [
    [
      "yk-sugi",
      "proposes",
      "multi-agent-orchestration",
      "recommendation",
      [
        "r02",
        "s01"
      ],
      {
        "choice": "Consider task decomposability, evaluator quality, and coordination cost."
      }
    ],
    [
      "builder-verifier",
      "has_step",
      "builder-implementation-step",
      "recommendation",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "builder-verifier",
      "has_step",
      "fresh-verification-step",
      "recommendation",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "builder-implementation-step",
      "precedes",
      "fresh-verification-step",
      "recommendation",
      [
        "r04"
      ],
      {
        "workflow": "builder-verifier"
      }
    ],
    [
      "fresh-verification-step",
      "invokes",
      "read-only-review",
      "recommendation",
      [
        "r04"
      ],
      {
        "condition": "Fresh thread and check against requirements."
      }
    ],
    [
      "multi-agent-orchestration",
      "uses",
      "parallel-lanes",
      "recommendation",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "parallel-lanes",
      "requires",
      "decomposable-task",
      "recommendation",
      [
        "r05",
        "s02",
        "s06"
      ]
    ],
    [
      "parallel-lanes",
      "enforces",
      "disjoint-file-ownership",
      "recommendation",
      [
        "r05",
        "s02",
        "s06"
      ]
    ],
    [
      "parallel-lanes",
      "requires",
      "integration-check",
      "recommendation",
      [
        "r05",
        "s06"
      ],
      {
        "timing": "After combining the outputs."
      }
    ],
    [
      "best-of-n",
      "has_step",
      "best-of-n-generate",
      "description",
      [
        "r06",
        "s02"
      ]
    ],
    [
      "best-of-n",
      "has_step",
      "best-of-n-select",
      "description",
      [
        "r06",
        "s02"
      ]
    ],
    [
      "best-of-n-generate",
      "precedes",
      "best-of-n-select",
      "description",
      [
        "r06"
      ],
      {
        "workflow": "best-of-n"
      }
    ],
    [
      "best-of-n-select",
      "uses",
      "automated-evaluator",
      "recommendation",
      [
        "r06",
        "s02",
        "s04"
      ],
      {
        "condition": "The selector can identify passing candidates and compute budget covers the attempts."
      }
    ],
    [
      "council-of-models",
      "invokes",
      "blinded-comparison",
      "recommendation",
      [
        "r07",
        "s02"
      ],
      {
        "scope": "Subjective design or architecture trade-offs; synthesize useful ideas after comparison."
      }
    ],
    [
      "specialist-review",
      "invokes",
      "read-only-review",
      "recommendation",
      [
        "r08",
        "s02"
      ],
      {
        "scope": "Separate concerns on the same artifact, then consolidate."
      }
    ],
    [
      "verbatim-handoff",
      "consumes",
      "user-request",
      "description",
      [
        "r09",
        "s05"
      ]
    ],
    [
      "verbatim-handoff",
      "mitigates",
      "handoff-intent-loss",
      "recommendation",
      [
        "r09",
        "s02",
        "s05"
      ]
    ],
    [
      "agent-handoff",
      "contributes_to",
      "coordination-overhead",
      "description",
      [
        "r11"
      ],
      {
        "observed_risks": "Delay, repetition of context, and loss of instruction detail."
      }
    ],
    [
      "yk-sugi",
      "proposes",
      "single-agent-baseline",
      "recommendation",
      [
        "r11",
        "s06"
      ],
      {
        "condition": "Use single-thread execution for simple or tightly sequenced work."
      }
    ],
    [
      "sugi-combined-loop",
      "has_step",
      "sugi-loop-design",
      "description",
      [
        "r10",
        "s02"
      ]
    ],
    [
      "sugi-combined-loop",
      "has_step",
      "sugi-loop-build",
      "description",
      [
        "r10",
        "s02"
      ]
    ],
    [
      "sugi-combined-loop",
      "has_step",
      "sugi-loop-review",
      "description",
      [
        "r10",
        "s02"
      ]
    ],
    [
      "sugi-loop-design",
      "invokes",
      "council-of-models",
      "description",
      [
        "r10"
      ]
    ],
    [
      "sugi-loop-build",
      "invokes",
      "builder-verifier",
      "description",
      [
        "r10"
      ]
    ],
    [
      "sugi-loop-review",
      "invokes",
      "specialist-review",
      "description",
      [
        "r10"
      ]
    ],
    [
      "sugi-loop-design",
      "precedes",
      "sugi-loop-build",
      "description",
      [
        "r10"
      ],
      {
        "workflow": "sugi-combined-loop"
      }
    ],
    [
      "sugi-loop-build",
      "precedes",
      "sugi-loop-review",
      "description",
      [
        "r10"
      ],
      {
        "workflow": "sugi-combined-loop"
      }
    ],
    [
      "sugi-loop-review",
      "repeats",
      "sugi-loop-build",
      "description",
      [
        "r10"
      ],
      {
        "workflow": "sugi-combined-loop",
        "condition": "Review findings require implementation rework."
      }
    ],
    [
      "sugi-cpp-demo",
      "uses",
      "sugi-combined-loop",
      "illustration",
      [
        "r11",
        "s05"
      ],
      {
        "control_run": "Unreported",
        "project": "C++ physics, light, and sound simulation"
      }
    ],
    [
      "agent-scaling-study",
      "evaluates",
      "decomposable-task",
      "reported",
      [
        "s03"
      ],
      {
        "reported_result": "Multi-agent coordination improved some decomposable workloads."
      }
    ],
    [
      "agent-scaling-study",
      "uses",
      "sequential-planning-benchmark",
      "reported",
      [
        "s03"
      ],
      {
        "reported_result": "Multi-agent coordination degraded performance on this benchmark."
      }
    ],
    [
      "large-language-monkeys-study",
      "uses",
      "swe-bench-lite",
      "reported",
      [
        "s04"
      ],
      {
        "reported_result": "Repeated sampling increased coverage."
      }
    ],
    [
      "multi-agent-orchestration",
      "has_metric",
      "task-success-rate",
      "recommendation",
      [
        "s06"
      ],
      {
        "comparison": "Single-agent baseline"
      }
    ],
    [
      "multi-agent-orchestration",
      "has_metric",
      "agent-latency",
      "recommendation",
      [
        "s06"
      ]
    ],
    [
      "multi-agent-orchestration",
      "has_metric",
      "per-task-cost",
      "recommendation",
      [
        "s06"
      ],
      {
        "include": "Review and retries"
      }
    ],
    [
      "agent-scaling-study",
      "has_value",
      {
        "value": 180,
        "unit": "configurations",
        "datatype": "integer"
      },
      "reported",
      [
        "s03"
      ],
      {
        "measurement": "Controlled configuration count"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification or citation retained with the source."
    ],
    "r03": [
      "metadata",
      "Classification or citation retained with the source."
    ],
    "s12": [
      "metadata",
      "Classification or citation retained with the source."
    ],
    "s07": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s08": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s09": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s10": [
      "navigation",
      "Existing article or concept navigation."
    ],
    "s11": [
      "navigation",
      "Existing article or concept navigation."
    ]
  },
  "raw_sha256": "f5d04dac0ec0ba9ca5499d7d9dc4fce54db02cb7f4b23b4520553fe8465758b9",
  "summary_sha256": "75985ac76927e72ad7527519a8d7490c3572855c2503c5229192e5fb72fa7c4f"
}
-->
