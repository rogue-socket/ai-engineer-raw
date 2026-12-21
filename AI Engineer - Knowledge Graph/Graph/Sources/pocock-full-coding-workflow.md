---
type: kg-source
kg_id: pocock-full-coding-workflow
document_key: "youtube:-QFHIoCo-Ko"
raw_sha256: 806a312837ea9c288ee46d33a69914998c626cdf04ceec63e395e10d7a680e3c
summary_sha256: 6112f15379c6c2440c4df4a4ca57903b75247baa306d04c940ac277a9eaaebba
source_kind: workshop
tags: ["kg/source", "source/workshop", "topic/software-design", "topic/orchestration", "topic/context-engineering"]
source_url: "https://www.youtube.com/watch?v=-QFHIoCo-Ko"
published: "2026-04-24"
---
# Full Walkthrough Workflow for AI Coding

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Raw note]] · [[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Structured note]]

[Published source](https://www.youtube.com/watch?v=-QFHIoCo-Ko)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock|Matt Pocock]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ai-coding-workshop|Full Walkthrough Workflow for AI Coding]] · reported · [[#Evidence r01|r01]] [[#Evidence r02|r02]] ^a-e3682e92ea0d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ai-coding-workshop|Full Walkthrough Workflow for AI Coding]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r18|r18]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s07|s07]] [[#Evidence s11|s11]] ^a-c9ef91f44120
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ai-coding-workshop|Full Walkthrough Workflow for AI Coding]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-context-degradation-heuristic|Pocock context degradation heuristic]] · reported · attribution = Dex Horthy. Workshop treats advertised context as distinct from reliable coding working context. · [[#Evidence r03|r03]] [[#Evidence s03|s03]] [[#Evidence s12|s12]] ^a-b74c15288b61
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/manual-context-reset|Manual clean-context reset]] · recommendation · practice = Clear at phase changes and watch measured usage; trade off continuity. · [[#Evidence r04|r04]] [[#Evidence s03|s03]] [[#Evidence s12|s12]] ^a-ae8cfe12ef47
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/explorer-subagent|Explorer subagent]] · recommendation · output = Condensed exploration rather than full exploration context. · [[#Evidence r05|r05]] [[#Evidence s08|s08]] ^a-db4f026476f2
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-interview|Interview for design alignment]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-shared-design|Shared design concept]] · recommendation · influence = Fred Brooks. · example = Gamification with retroactive backfill question. · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-d16343d3a424
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-interview|Interview for design alignment]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grill-me-skill|Pocock grill-me skill]] · illustration · [[#Evidence r07|r07]] ^a-0a2b3ff89f32
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-capture-prd|Capture agreed PRD]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-prd-authoring-skill|Pocock PRD authoring skill]] · illustration · [[#Evidence r07|r07]] ^a-4e87265f64dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-capture-prd|Capture agreed PRD]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/product-requirements-document|Product requirements document]] · description · [[#Evidence r07|r07]] ^a-58fee505a746
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-ai-coding-workshop|Full Walkthrough Workflow for AI Coding]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/stale-project-documentation|Stale project documentation]] · recommendation · practice = Close superseded issues and PRDs. Alignment interview carries more review value than polishing generated prose. · [[#Evidence r08|r08]] ^a-ccb745b4b2c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-slice|Create vertical-slice issues]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-issue-dependency-graph|Pocock vertical-slice dependency graph]] · definition · [[#Evidence r09|r09]] [[#Evidence s05|s05]] ^a-be42e36c744d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-issue-dependency-graph|Pocock vertical-slice dependency graph]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/vertically-sliced-issue|Vertical slice issue]] · description · [[#Evidence r09|r09]] ^a-899eaf9a9f0e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]] · recommendation · pull = Load task-specific skill on demand for implementation. · push = Inject required reviewer rules directly. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence r12|r12]] [[#Evidence s06|s06]] ^a-96f776b8eafa
- [[AI Engineer - Knowledge Graph/Graph/Entities/sand-castle-harness|Sand Castle]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · description · scope = Night shift after work selection and signoff. · [[#Evidence r13|r13]] [[#Evidence s09|s09]] ^a-8c733a6de793
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-single-trial|Observe a single trial]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ralph-loop|Ralph loop]] · illustration · scope = One pass to tune instructions before AFK use. · [[#Evidence r13|r13]] ^a-b996d4337847
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · [[#Evidence r13|r13]] [[#Evidence s09|s09]] ^a-383b5bf7710e
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/sandbox|Execution sandbox]] · description · implementation = Docker containers. · [[#Evidence r13|r13]] [[#Evidence s09|s09]] ^a-33e3dd1c37ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/sand-castle-harness|Sand Castle]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · description · example = Faster implementer and stronger reviewer, or use fresh review context. · [[#Evidence r13|r13]] [[#Evidence s09|s09]] ^a-fc05163453b7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · other signals = ['type check', 'merge resolution'] · [[#Evidence r13|r13]] [[#Evidence r14|r14]] ^a-8a27148fd579
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-improve-architecture-skill|Pocock improve-codebase-architecture skill]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/deep-software-module|Deep software module]] · recommendation · source idea = John Ousterhout; simple interface, hidden internals and a clear test boundary. · [[#Evidence r15|r15]] [[#Evidence s10|s10]] ^a-5cc200ebd21b
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-human-qa|Conduct human review and QA]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · [[#Evidence r16|r16]] ^a-64ddb0a7942d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-interview|Interview for design alignment]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-ca474230eb24
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-capture-prd|Capture agreed PRD]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-0262020018e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-slice|Create vertical-slice issues]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-c878761115bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-single-trial|Observe a single trial]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-0c39fa0d2b49
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-44855f129f38
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-c3ef75df4b48
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-589c8dbe5ac7
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-human-qa|Conduct human review and QA]] · recommendation · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence r09|r09]] [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-60afec5509c0
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-interview|Interview for design alignment]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-capture-prd|Capture agreed PRD]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[#Evidence r07|r07]] ^a-0fd1ea2cdd5f
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-capture-prd|Capture agreed PRD]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-slice|Create vertical-slice issues]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[#Evidence r09|r09]] ^a-ca5da291ec17
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-slice|Create vertical-slice issues]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-single-trial|Observe a single trial]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[#Evidence r09|r09]] [[#Evidence r13|r13]] ^a-63158415a6ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-single-trial|Observe a single trial]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[#Evidence r13|r13]] ^a-78488087d53d
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[#Evidence r13|r13]] ^a-b50129033200
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[#Evidence r13|r13]] ^a-64f113dfab68
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-human-qa|Conduct human review and QA]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · [[#Evidence r13|r13]] [[#Evidence r16|r16]] ^a-b43a84e8924a
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-review|Review the work in fresh context]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-night-implement|Implement one qualified issue]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-day-night-workflow|Pocock day shift and night shift workflow]] · condition = Review identifies merge, type or test issues that need repair. · [[#Evidence r13|r13]] ^a-3ef4d9885083
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-context-degradation-heuristic|Pocock context degradation heuristic]] **has value** 40 percent of context · reported · metric = suggested quality threshold · scope = Workshop heuristic attributed to Horthy; validate for the specific model and task. · approximate = True · [[#Evidence r03|r03]] [[#Evidence s12|s12]] ^a-a02bf2abe667
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-context-degradation-heuristic|Pocock context degradation heuristic]] **has value** 100000 tokens · reported · metric = suggested nominal threshold · scope = Workshop heuristic attributed to Horthy; validate for the specific model and task. · approximate = True · [[#Evidence r03|r03]] [[#Evidence s12|s12]] ^a-34807b2c759a

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-e3682e92ea0d|a-e3682e92ea0d]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-e3682e92ea0d|a-e3682e92ea0d]] [[#^a-c9ef91f44120|a-c9ef91f44120]] [[#^a-ca474230eb24|a-ca474230eb24]] [[#^a-0262020018e5|a-0262020018e5]] [[#^a-c878761115bb|a-c878761115bb]] [[#^a-0c39fa0d2b49|a-0c39fa0d2b49]] [[#^a-44855f129f38|a-44855f129f38]] [[#^a-c3ef75df4b48|a-c3ef75df4b48]] [[#^a-589c8dbe5ac7|a-589c8dbe5ac7]] [[#^a-60afec5509c0|a-60afec5509c0]]
- r03 · Raw 13–13 · 1. Context Constraints, The "Smart Zone" & Clearing vs. Compacting · [[#Evidence r03|evidence]] for [[#^a-b74c15288b61|a-b74c15288b61]] [[#^a-a02bf2abe667|a-a02bf2abe667]] [[#^a-34807b2c759a|a-34807b2c759a]]
- r04 · Raw 15–15 · 1. Context Constraints, The "Smart Zone" & Clearing vs. Compacting · [[#Evidence r04|evidence]] for [[#^a-ae8cfe12ef47|a-ae8cfe12ef47]]
- r05 · Raw 17–17 · 1. Context Constraints, The "Smart Zone" & Clearing vs. Compacting · [[#Evidence r05|evidence]] for [[#^a-db4f026476f2|a-db4f026476f2]]
- r06 · Raw 22–22 · 2. Prompting, Specs & The "Grill Me" Alignment Workflow · [[#Evidence r06|evidence]] for [[#^a-d16343d3a424|a-d16343d3a424]]
- r07 · Raw 24–24 · 2. Prompting, Specs & The "Grill Me" Alignment Workflow · [[#Evidence r07|evidence]] for [[#^a-d16343d3a424|a-d16343d3a424]] [[#^a-0a2b3ff89f32|a-0a2b3ff89f32]] [[#^a-4e87265f64dd|a-4e87265f64dd]] [[#^a-58fee505a746|a-58fee505a746]] [[#^a-ca474230eb24|a-ca474230eb24]] [[#^a-0262020018e5|a-0262020018e5]] [[#^a-c878761115bb|a-c878761115bb]] [[#^a-0c39fa0d2b49|a-0c39fa0d2b49]] [[#^a-44855f129f38|a-44855f129f38]] [[#^a-c3ef75df4b48|a-c3ef75df4b48]] [[#^a-589c8dbe5ac7|a-589c8dbe5ac7]] [[#^a-60afec5509c0|a-60afec5509c0]] [[#^a-0fd1ea2cdd5f|a-0fd1ea2cdd5f]]
- r08 · Raw 26–26 · 2. Prompting, Specs & The "Grill Me" Alignment Workflow · [[#Evidence r08|evidence]] for [[#^a-ccb745b4b2c4|a-ccb745b4b2c4]]
- r09 · Raw 31–31 · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · [[#Evidence r09|evidence]] for [[#^a-be42e36c744d|a-be42e36c744d]] [[#^a-899eaf9a9f0e|a-899eaf9a9f0e]] [[#^a-ca474230eb24|a-ca474230eb24]] [[#^a-0262020018e5|a-0262020018e5]] [[#^a-c878761115bb|a-c878761115bb]] [[#^a-0c39fa0d2b49|a-0c39fa0d2b49]] [[#^a-44855f129f38|a-44855f129f38]] [[#^a-c3ef75df4b48|a-c3ef75df4b48]] [[#^a-589c8dbe5ac7|a-589c8dbe5ac7]] [[#^a-60afec5509c0|a-60afec5509c0]] [[#^a-ca5da291ec17|a-ca5da291ec17]] [[#^a-63158415a6ad|a-63158415a6ad]]
- r10 · Raw 33–33 · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · [[#Evidence r10|evidence]] for [[#^a-96f776b8eafa|a-96f776b8eafa]]
- r11 · Raw 35–35 · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · [[#Evidence r11|evidence]] for [[#^a-96f776b8eafa|a-96f776b8eafa]]
- r12 · Raw 37–37 · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · [[#Evidence r12|evidence]] for [[#^a-96f776b8eafa|a-96f776b8eafa]]
- r13 · Raw 39–39 · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · [[#Evidence r13|evidence]] for [[#^a-8c733a6de793|a-8c733a6de793]] [[#^a-b996d4337847|a-b996d4337847]] [[#^a-383b5bf7710e|a-383b5bf7710e]] [[#^a-33e3dd1c37ea|a-33e3dd1c37ea]] [[#^a-fc05163453b7|a-fc05163453b7]] [[#^a-8a27148fd579|a-8a27148fd579]] [[#^a-ca474230eb24|a-ca474230eb24]] [[#^a-0262020018e5|a-0262020018e5]] [[#^a-c878761115bb|a-c878761115bb]] [[#^a-0c39fa0d2b49|a-0c39fa0d2b49]] [[#^a-44855f129f38|a-44855f129f38]] [[#^a-c3ef75df4b48|a-c3ef75df4b48]] [[#^a-589c8dbe5ac7|a-589c8dbe5ac7]] [[#^a-60afec5509c0|a-60afec5509c0]] [[#^a-63158415a6ad|a-63158415a6ad]] [[#^a-78488087d53d|a-78488087d53d]] [[#^a-b50129033200|a-b50129033200]] [[#^a-64f113dfab68|a-64f113dfab68]] [[#^a-b43a84e8924a|a-b43a84e8924a]] [[#^a-3ef4d9885083|a-3ef4d9885083]]
- r14 · Raw 44–44 · 4. Codebase Shape, Feedback Loops & The New-Age Developer · [[#Evidence r14|evidence]] for [[#^a-8a27148fd579|a-8a27148fd579]]
- r15 · Raw 46–46 · 4. Codebase Shape, Feedback Loops & The New-Age Developer · [[#Evidence r15|evidence]] for [[#^a-5cc200ebd21b|a-5cc200ebd21b]]
- r16 · Raw 48–48 · 4. Codebase Shape, Feedback Loops & The New-Age Developer · [[#Evidence r16|evidence]] for [[#^a-64ddb0a7942d|a-64ddb0a7942d]] [[#^a-ca474230eb24|a-ca474230eb24]] [[#^a-0262020018e5|a-0262020018e5]] [[#^a-c878761115bb|a-c878761115bb]] [[#^a-0c39fa0d2b49|a-0c39fa0d2b49]] [[#^a-44855f129f38|a-44855f129f38]] [[#^a-c3ef75df4b48|a-c3ef75df4b48]] [[#^a-589c8dbe5ac7|a-589c8dbe5ac7]] [[#^a-60afec5509c0|a-60afec5509c0]] [[#^a-b43a84e8924a|a-b43a84e8924a]]
- r17 · Raw 51–51 · 4. Codebase Shape, Feedback Loops & The New-Age Developer · metadata · Vault classification and direct source link.
- r18 · Raw 55–55 · 4. Codebase Shape, Feedback Loops & The New-Age Developer · [[#Evidence r18|evidence]] for [[#^a-c9ef91f44120|a-c9ef91f44120]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-c9ef91f44120|a-c9ef91f44120]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-c9ef91f44120|a-c9ef91f44120]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-b74c15288b61|a-b74c15288b61]] [[#^a-ae8cfe12ef47|a-ae8cfe12ef47]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-d16343d3a424|a-d16343d3a424]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-be42e36c744d|a-be42e36c744d]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-96f776b8eafa|a-96f776b8eafa]]
- s07 · Structured 32–32 · Key concepts and mechanisms · [[#Evidence s07|evidence]] for [[#^a-c9ef91f44120|a-c9ef91f44120]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-db4f026476f2|a-db4f026476f2]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-8c733a6de793|a-8c733a6de793]] [[#^a-383b5bf7710e|a-383b5bf7710e]] [[#^a-33e3dd1c37ea|a-33e3dd1c37ea]] [[#^a-fc05163453b7|a-fc05163453b7]]
- s10 · Structured 38–38 · Evidence and examples · [[#Evidence s10|evidence]] for [[#^a-5cc200ebd21b|a-5cc200ebd21b]]
- s11 · Structured 42–42 · Practical implications · [[#Evidence s11|evidence]] for [[#^a-c9ef91f44120|a-c9ef91f44120]]
- s12 · Structured 46–46 · Limitations and open questions · [[#Evidence s12|evidence]] for [[#^a-b74c15288b61|a-b74c15288b61]] [[#^a-ae8cfe12ef47|a-ae8cfe12ef47]] [[#^a-a02bf2abe667|a-a02bf2abe667]] [[#^a-34807b2c759a|a-34807b2c759a]]
- s13 · Structured 50–50 · Knowledge graph · navigation · Section labels and topic links.
- s14 · Structured 51–51 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r01

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Full Walkthrough: Workflow for AI Coding — Matt Pocock** (`[http://www.youtube.com/watch?v=-QFHIoCo-Ko](http://www.youtube.com/watch?v=-QFHIoCo-Ko)`), published on **2026-04-24** by **AI Engineer** (1h 36m 30s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · High-Level Overview · lines 7–7

> **Matt Pocock** walks through a roughly two-hour live workshop on building software with AI coding agents, arguing that classic software engineering fundamentals—task sizing, feedback loops, module design, and human judgment—matter even more with AI than treating it as a magical "specs-to-code" compiler [​[00:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=38)], [​[01:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=70)], [​[12:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=757)], [​[01:34:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5646)]. He structures his workflow around **"day shift" (human-in-the-loop alignment, scoping, and vertical slicing)** and **"night shift" (AFK agent loops, isolated sandboxes/worktrees, automated review, and human QA)** [​[53:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3200)], [​[01:30:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5411)], [​[01:34:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5646)].

### Evidence r03

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 1. Context Constraints, The "Smart Zone" & Clearing vs. Compacting · lines 13–13

> - **Smart zone vs. dumb zone:** Citing Dex Horthy (Human Layer), Pocock explains that as tokens accumulate in a context window, attention relationships grow quadratically and the model degrades past roughly ~40% or ~100k tokens—regardless of whether the window advertises 200k or 1M tokens (1M mostly adds more "dumb zone" for coding, though it can help retrieval) [​[03:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=194)], [​[04:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=244)], [​[37:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2244)], [​[38:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2282)].

### Evidence r04

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 1. Context Constraints, The "Smart Zone" & Clearing vs. Compacting · lines 15–15

> - **Prefer `/clear` over compaction ("Memento" model):** Rather than repeatedly compacting/summarizing an aging thread and accumulating context "sediment," Pocock prefers wiping context back to a clean baseline when shifting phases or topics, and watching exact token counts via a status line [​[05:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=324)], [​[07:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=445)], [​[09:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=578)], [​[10:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=636)].

### Evidence r05

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 1. Context Constraints, The "Smart Zone" & Clearing vs. Compacting · lines 17–17

> - **Sub-agents for isolated exploration:** Delegating codebase exploration to a sub-agent (such as an `Explore` sub-agent) keeps heavy token exploration in a separate context window and returns only a distilled summary to the main thread [​[17:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1058)], [​[18:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1088)].

### Evidence r06

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 2. Prompting, Specs & The "Grill Me" Alignment Workflow · lines 22–22

> - **Why "specs-to-code" falls short:** Treating specs as a compiler where you ignore the code and only edit specs leads to misalignment and "slop" [​[01:13:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4388)], [​[01:13:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4409)], [​[01:23:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4988)]. Drawing on Fred Brooks' _The Design of Design_, the priority first is reaching a **shared design concept** with the agent [​[01:16:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4617)], [​[01:17:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4638)].

### Evidence r07

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 2. Prompting, Specs & The "Grill Me" Alignment Workflow · lines 24–24

> - **`/grill-me` before `/write-a-prd`:** Starting from a rough brief (e.g., adding gamification to a course platform in `clientbrief.md`), Pocock uses a `/grill-me` skill that interviews him one question at a time with recommendations (including edge cases like retroactive backfills) to surface assumptions, followed by `/write-a-prd` to capture the destination (problem, solution, user stories, implementation/testing choices, and explicit out-of-scope items) [​[14:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=845)], [​[15:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=943)], [​[19:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1185)], [​[31:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1880)], [​[58:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3503)].

### Evidence r08

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 2. Prompting, Specs & The "Grill Me" Alignment Workflow · lines 26–26

> - **Skipping doc-rot & plan-concision tricks:** Because he already aligned interactively during grilling, he often does not waste time reading or polishing the generated PRD, and he drops older "sacrifice grammar for concision" rules once he stops relying on reading long plans [​[35:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2119)], [​[47:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2875)], [​[48:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2931)]. He also prefers closing/removing completed PRDs/issues rather than leaving stale docs that cause **doc rot** [​[01:24:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5050)], [​[01:24:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5093)].

### Evidence r09

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · lines 31–31

> - **Vertical slices over horizontal layers:** Agents naturally build horizontally (all DB/schema first, then API, then UI), delaying end-to-end feedback [​[42:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2577)], [​[43:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2600)]. Borrowing "tracer bullets" from _The Pragmatic Programmer_, Pocock breaks PRDs into independently grabbable vertical slice issues (a DAG/Kanban board) that touch layers end-to-end and can be worked on in parallel [​[42:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2521)], [​[43:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2625)], [​[49:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2983)], [​[50:34](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3034)].

### Evidence r10

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · lines 33–33

> - **Push vs. pull instructions:**

### Evidence r11

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · lines 35–35

>     - **Pull** (e.g., skills with descriptions) lets an implementer agent fetch conventions or workflows (such as TDD red-green-refactor) when needed without bloating baseline context [​[01:28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5297)], [​[01:28:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5318)], [​[01:29:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5364)], [​[01:07:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4020)].

### Evidence r12

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · lines 37–37

>     - **Push** injects rules directly (such as pushing coding standards to an automated code reviewer) [​[01:28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5297)], [​[01:29:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5364)].

### Evidence r13

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`) · lines 39–39

> - **Single-run vs. AFK loops & Sand Castle:** Pocock shows running a single pass (`once.sh` / `ralph-once.sh`) to observe behavior and tune prompts before looping AFK [​[54:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3264)], [​[55:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3344)], [​[57:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3465)]. He also demos **Sand Castle**, a TypeScript harness that plans parallelizable issues, creates git worktrees inside **Docker** sandboxes, runs implement/review/merge loops (using a faster model like **Sonnet** for implementation and a stronger model like **Opus** for review, or reviewing in a fresh context so it isn't in the dumb zone), and resolves merge/type/test issues [​[01:05:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3950)], [​[01:29:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5396)], [​[01:31:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5462)], [​[01:32:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5553)].

### Evidence r14

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 4. Codebase Shape, Feedback Loops & The New-Age Developer · lines 44–44

> - **Feedback loops set the ceiling:** Automated type-checking and tests (like `npm run test`, `tsc`/typecheck, and TDD) give agents concrete signals so they aren't coding blind [​[01:09:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4188)], [​[01:10:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4206)], [​[01:10:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4220)].

### Evidence r15

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 4. Codebase Shape, Feedback Loops & The New-Age Developer · lines 46–46

> - **Deep modules & `/improve-codebase-architecture`:** Citing John Ousterhout's _A Philosophy of Software Design_, Pocock contrasts **shallow modules** (lots of small, fragmented files/mocks that trip up agents and tests) with **deep modules** (simple interfaces hiding substantial logic behind a clear test boundary) [​[01:14:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4461)], [​[01:14:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4490)], [​[01:17:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4627)]. He runs an `/improve-codebase-architecture` skill to spot clusters/modules to deepen and test cleanly, and treats module interfaces as "gray boxes" so he can delegate internals while keeping architectural clarity in his head [​[01:19:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4797)], [​[01:20:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4825)], [​[01:21:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4885)].

### Evidence r16

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 4. Codebase Shape, Feedback Loops & The New-Age Developer · lines 48–48

> - **More code review & manual QA for taste:** Delegating implementation shifts developer time toward **code review** and **manual QA** (especially for UI/UX where AI lacks human visual judgment), which is where developers enforce taste and catch subtle issues rather than shipping unreviewed slop [​[59:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3546)], [​[01:02:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3756)], [​[01:12:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4365)], [​[01:13:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4409)].

### Evidence r18

[[AI Engineer - Raw/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · 4. Codebase Shape, Feedback Loops & The New-Age Developer · lines 55–55

> This video directly covers Matt Pocock's end-to-end AI coding workflow, context management, vertical-slice planning, sandboxed agent loops (`Sand Castle`), and deep-module architecture practices.

### Evidence s01

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Overview · lines 20–20

> A full AI-coding workflow built around context hygiene, interactive alignment, vertical slices, isolated agent loops, feedback-rich architecture, and human QA.

### Evidence s02

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Central claim · lines 24–24

> AI coding does not replace software-engineering fundamentals. It amplifies the value of task sizing, clear design concepts, feedback loops, modularity, and deliberate human review.

### Evidence s03

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Context lifecycle:** remain in the “smart zone”; clear stale context instead of accumulating summary sediment.

### Evidence s04

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Alignment before implementation:** use a grilling interview to surface assumptions, then capture a concise PRD.

### Evidence s05

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Vertical slices:** create independently executable end-to-end issues instead of horizontal implementation layers.

### Evidence s06

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Push vs. pull context:** discover skills on demand for implementation; inject critical standards directly into reviewers.

### Evidence s07

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Key concepts and mechanisms · lines 32–32

> - **Day shift / night shift:** humans align and assess; agents execute isolated AFK loops with review and merge controls.

### Evidence s08

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Evidence and examples · lines 36–36

> - Explorer sub-agents isolate repository discovery and return a distilled summary.

### Evidence s09

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Evidence and examples · lines 37–37

> - Sand Castle combines Docker sandboxes, Git worktrees, model routing, fresh-context review, and merge repair.

### Evidence s10

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Evidence and examples · lines 38–38

> - Deep modules make interfaces easier to reason about and delegate than a fragmented file structure.

### Evidence s11

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Practical implications · lines 42–42

> Validate one run before automation, preserve a human mental model of the design, and structure work as small end-to-end increments with fast test signals.

### Evidence s12

[[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Source note]] · Limitations and open questions · lines 46–46

> The suggested context threshold and preference for clearing over compaction are workflow heuristics. Teams should test them against their models, tools, and continuity requirements.

<!-- kg-data
{
  "id": "pocock-full-coding-workflow",
  "raw": "Full Walkthrough Workflow for AI Coding — Matt Pocock.md",
  "title": "Full Walkthrough Workflow for AI Coding",
  "source_kind": "workshop",
  "url": "https://www.youtube.com/watch?v=-QFHIoCo-Ko",
  "published": "2026-04-24",
  "entities": {
    "matt-pocock": [
      "Matt Pocock",
      "person",
      "Software educator and presenter of the coding-agent workflow workshop."
    ],
    "pocock-ai-coding-workshop": [
      "Full Walkthrough Workflow for AI Coding",
      "artifact",
      "Workshop on preparing and executing vertical slices with agents."
    ],
    "pocock-day-night-workflow": [
      "Pocock day shift and night shift workflow",
      "process",
      "Resolve design and scope with people, run isolated agent work, and review working behavior with people."
    ],
    "pocock-context-degradation-heuristic": [
      "Pocock context degradation heuristic",
      "concept",
      "A practitioner rule of thumb for diminishing coding quality as active context grows."
    ],
    "manual-context-reset": [
      "Manual clean-context reset",
      "method",
      "Start an independent fresh context with durable handoff artifacts when changing phases."
    ],
    "explorer-subagent": [
      "Explorer subagent",
      "agent",
      "Dedicated worker inspecting a repository with an isolated context and condensed output."
    ],
    "pocock-grill-me-skill": [
      "Pocock grill-me skill",
      "implementation",
      "Interactive interview to resolve one design decision at a time."
    ],
    "pocock-prd-authoring-skill": [
      "Pocock PRD authoring skill",
      "implementation",
      "Capture the agreed problem, solution, design, tests, and exclusions."
    ],
    "pocock-shared-design": [
      "Shared design concept",
      "artifact",
      "Settled understanding of how the planned feature should work before delegation."
    ],
    "product-requirements-document": [
      "Product requirements document",
      "artifact",
      "Written problem and outcome with acceptance, scope boundaries, and decision context."
    ],
    "vertically-sliced-issue": [
      "Vertical slice issue",
      "task",
      "Independently actionable issue that traverses needed layers and demonstrates end-to-end behavior."
    ],
    "pocock-issue-dependency-graph": [
      "Pocock vertical-slice dependency graph",
      "artifact",
      "Work order over dependent and independent end-to-end issue slices."
    ],
    "sand-castle-harness": [
      "Sand Castle",
      "implementation",
      "Pocock's TypeScript harness for issuing, implementing, reviewing, and merging parallel work."
    ],
    "pocock-interview": [
      "Interview for design alignment",
      "step",
      "Reveal assumptions and propose choices against a rough brief."
    ],
    "pocock-capture-prd": [
      "Capture agreed PRD",
      "step",
      "Save the destination and exclusions once the design is shared."
    ],
    "pocock-slice": [
      "Create vertical-slice issues",
      "step",
      "Create small end-to-end issues and explicit precedence."
    ],
    "pocock-single-trial": [
      "Observe a single trial",
      "step",
      "Run one issue before launching a persistent unattended loop."
    ],
    "pocock-isolate": [
      "Create isolated worktree in sandbox",
      "step",
      "Allocate a worktree inside a Docker sandbox for independently executable work."
    ],
    "pocock-night-implement": [
      "Implement one qualified issue",
      "step",
      "Produce a testable change for the planned slice."
    ],
    "pocock-night-review": [
      "Review the work in fresh context",
      "step",
      "Inspect the change and resolve merge, type or test failures."
    ],
    "pocock-human-qa": [
      "Conduct human review and QA",
      "step",
      "Verify the interaction and behavior, especially visual and UX needs."
    ],
    "deep-software-module": [
      "Deep software module",
      "concept",
      "Interface that hides meaningful complexity and presents a stable boundary for behavioral tests."
    ],
    "pocock-improve-architecture-skill": [
      "Pocock improve-codebase-architecture skill",
      "implementation",
      "Find opportunities to group scattered logic behind a deeper testable interface."
    ],
    "stale-project-documentation": [
      "Stale project documentation",
      "problem",
      "Superseded requirements or plans mislead future work after a feature is finished."
    ]
  },
  "claims": [
    [
      "matt-pocock",
      "author_of",
      "pocock-ai-coding-workshop",
      "reported",
      [
        "r01",
        "r02"
      ]
    ],
    [
      "pocock-ai-coding-workshop",
      "proposes",
      "pocock-day-night-workflow",
      "recommendation",
      [
        "r02",
        "r18",
        "s01",
        "s02",
        "s07",
        "s11"
      ]
    ],
    [
      "pocock-ai-coding-workshop",
      "uses",
      "pocock-context-degradation-heuristic",
      "reported",
      [
        "r03",
        "s03",
        "s12"
      ],
      {
        "attribution": "Dex Horthy. Workshop treats advertised context as distinct from reliable coding working context."
      }
    ],
    [
      "pocock-day-night-workflow",
      "applies",
      "manual-context-reset",
      "recommendation",
      [
        "r04",
        "s03",
        "s12"
      ],
      {
        "practice": "Clear at phase changes and watch measured usage; trade off continuity."
      }
    ],
    [
      "pocock-day-night-workflow",
      "uses",
      "explorer-subagent",
      "recommendation",
      [
        "r05",
        "s08"
      ],
      {
        "output": "Condensed exploration rather than full exploration context."
      }
    ],
    [
      "pocock-interview",
      "produces",
      "pocock-shared-design",
      "recommendation",
      [
        "r06",
        "r07",
        "s04"
      ],
      {
        "influence": "Fred Brooks.",
        "example": "Gamification with retroactive backfill question."
      }
    ],
    [
      "pocock-interview",
      "invokes",
      "pocock-grill-me-skill",
      "illustration",
      [
        "r07"
      ]
    ],
    [
      "pocock-capture-prd",
      "invokes",
      "pocock-prd-authoring-skill",
      "illustration",
      [
        "r07"
      ]
    ],
    [
      "pocock-capture-prd",
      "produces",
      "product-requirements-document",
      "description",
      [
        "r07"
      ]
    ],
    [
      "pocock-ai-coding-workshop",
      "warns_about",
      "stale-project-documentation",
      "recommendation",
      [
        "r08"
      ],
      {
        "practice": "Close superseded issues and PRDs. Alignment interview carries more review value than polishing generated prose."
      }
    ],
    [
      "pocock-slice",
      "produces",
      "pocock-issue-dependency-graph",
      "definition",
      [
        "r09",
        "s05"
      ]
    ],
    [
      "pocock-issue-dependency-graph",
      "contains",
      "vertically-sliced-issue",
      "description",
      [
        "r09"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "applies",
      "agent-context-loading",
      "recommendation",
      [
        "r10",
        "r11",
        "r12",
        "s06"
      ],
      {
        "pull": "Load task-specific skill on demand for implementation.",
        "push": "Inject required reviewer rules directly."
      }
    ],
    [
      "sand-castle-harness",
      "implements",
      "pocock-day-night-workflow",
      "description",
      [
        "r13",
        "s09"
      ],
      {
        "scope": "Night shift after work selection and signoff."
      }
    ],
    [
      "pocock-single-trial",
      "uses",
      "ralph-loop",
      "illustration",
      [
        "r13"
      ],
      {
        "scope": "One pass to tune instructions before AFK use."
      }
    ],
    [
      "pocock-isolate",
      "uses",
      "git-worktree",
      "description",
      [
        "r13",
        "s09"
      ]
    ],
    [
      "pocock-isolate",
      "uses",
      "sandbox",
      "description",
      [
        "r13",
        "s09"
      ],
      {
        "implementation": "Docker containers."
      }
    ],
    [
      "sand-castle-harness",
      "applies",
      "model-capability-routing",
      "description",
      [
        "r13",
        "s09"
      ],
      {
        "example": "Faster implementer and stronger reviewer, or use fresh review context."
      }
    ],
    [
      "pocock-night-review",
      "uses",
      "software-behavior-test",
      "recommendation",
      [
        "r13",
        "r14"
      ],
      {
        "other_signals": [
          "type check",
          "merge resolution"
        ]
      }
    ],
    [
      "pocock-improve-architecture-skill",
      "proposes",
      "deep-software-module",
      "recommendation",
      [
        "r15",
        "s10"
      ],
      {
        "source_idea": "John Ousterhout; simple interface, hidden internals and a clear test boundary."
      }
    ],
    [
      "pocock-human-qa",
      "requires",
      "human-engineering-judgment",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-interview",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-capture-prd",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-slice",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-single-trial",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-isolate",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-night-implement",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-night-review",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-day-night-workflow",
      "has_step",
      "pocock-human-qa",
      "recommendation",
      [
        "r02",
        "r07",
        "r09",
        "r13",
        "r16"
      ]
    ],
    [
      "pocock-interview",
      "precedes",
      "pocock-capture-prd",
      "recommendation",
      [
        "r07"
      ],
      {
        "workflow": "pocock-day-night-workflow"
      }
    ],
    [
      "pocock-capture-prd",
      "precedes",
      "pocock-slice",
      "recommendation",
      [
        "r09"
      ],
      {
        "workflow": "pocock-day-night-workflow"
      }
    ],
    [
      "pocock-slice",
      "precedes",
      "pocock-single-trial",
      "recommendation",
      [
        "r09",
        "r13"
      ],
      {
        "workflow": "pocock-day-night-workflow"
      }
    ],
    [
      "pocock-single-trial",
      "precedes",
      "pocock-isolate",
      "recommendation",
      [
        "r13"
      ],
      {
        "workflow": "pocock-day-night-workflow"
      }
    ],
    [
      "pocock-isolate",
      "precedes",
      "pocock-night-implement",
      "recommendation",
      [
        "r13"
      ],
      {
        "workflow": "pocock-day-night-workflow"
      }
    ],
    [
      "pocock-night-implement",
      "precedes",
      "pocock-night-review",
      "recommendation",
      [
        "r13"
      ],
      {
        "workflow": "pocock-day-night-workflow"
      }
    ],
    [
      "pocock-night-review",
      "precedes",
      "pocock-human-qa",
      "recommendation",
      [
        "r13",
        "r16"
      ],
      {
        "workflow": "pocock-day-night-workflow"
      }
    ],
    [
      "pocock-night-review",
      "repeats",
      "pocock-night-implement",
      "recommendation",
      [
        "r13"
      ],
      {
        "workflow": "pocock-day-night-workflow",
        "condition": "Review identifies merge, type or test issues that need repair."
      }
    ],
    [
      "pocock-context-degradation-heuristic",
      "has_value",
      {
        "value": 40,
        "unit": "percent of context",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s12"
      ],
      {
        "metric": "suggested quality threshold",
        "scope": "Workshop heuristic attributed to Horthy; validate for the specific model and task.",
        "approximate": true
      }
    ],
    [
      "pocock-context-degradation-heuristic",
      "has_value",
      {
        "value": 100000,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s12"
      ],
      {
        "metric": "suggested nominal threshold",
        "scope": "Workshop heuristic attributed to Horthy; validate for the specific model and task.",
        "approximate": true
      }
    ]
  ],
  "dispositions": {
    "r17": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s13": [
      "navigation",
      "Section labels and topic links."
    ],
    "s14": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "806a312837ea9c288ee46d33a69914998c626cdf04ceec63e395e10d7a680e3c",
  "summary_sha256": "6112f15379c6c2440c4df4a4ca57903b75247baa306d04c940ac277a9eaaebba"
}
-->
