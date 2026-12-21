---
type: kg-source
kg_id: petrov-skill-item-evaluation
document_key: "youtube:yzx4IuEh_tU"
raw_sha256: eb347b7bf41845b329c1b83f9ac1b06c81b009c1006670c00152930a2264720b
summary_sha256: fbdb243ff54eaba9444bd057c80e7a6b976e2a671240346a31ccd5dbba099af8
source_kind: talk
tags: ["kg/source", "source/talk", "topic/agent-skills", "topic/evaluation", "topic/context-engineering"]
source_url: "https://www.youtube.com/watch?v=yzx4IuEh_tU"
published: "2026-11-11"
---
# Your SKILL.md Is 70% Stuff the Model Already Knows

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Raw note]] · [[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Structured note]]

[Published source](https://www.youtube.com/watch?v=yzx4IuEh_tU)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/nikolay-petrov|Nikolay Petrov]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-skill-evaluation-talk|Your SKILL.md Is 70% Stuff the Model Already Knows]] · reported · [[#Evidence r01|r01]] [[#Evidence r02|r02]] ^a-9c44139c55a5
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-skill-evaluation-talk|Your SKILL.md Is 70% Stuff the Model Already Knows]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · description · origin = Wrap a repeated prompt as durable and portable capability. · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence r18|r18]] ^a-71f40052774f
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-knowledge-skill|Agent knowledge skill]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · definition · [[#Evidence r04|r04]] [[#Evidence s03|s03]] ^a-83e20123b11b
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-steering-skill|Agent steering skill]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · definition · [[#Evidence r04|r04]] [[#Evidence s03|s03]] ^a-400c9905f3d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-skill-evaluation-talk|Your SKILL.md Is 70% Stuff the Model Already Knows]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · recommendation · [[#Evidence r05|r05]] [[#Evidence s01|s01]] [[#Evidence s02|s02]] [[#Evidence s04|s04]] ^a-cb94ff6dcb08
- [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · recommendation · other metrics = ['task pass rate', 'completion time'] · [[#Evidence r05|r05]] [[#Evidence s04|s04]] ^a-64f8eb10dae4
- [[AI Engineer - Knowledge Graph/Graph/Entities/document-context-evaluation|Document context evaluation framework]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · reported · also evaluates = ['AGENTS.md', 'MCP', 'tools', 'routing descriptions'] · [[#Evidence r02|r02]] [[#Evidence r16|r16]] [[#Evidence r18|r18]] ^a-aadf6175d436
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] ^a-74cf080503ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-itemize|Itemize skill instructions]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] · description · scope = Itemized general and exact questions define what gets classified after the arms complete. · inspiration = FActScore-style itemization. · [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-0d5ac14ac6ef
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] · recommendation · scope = Prefer a distinct model family or panel and hold the tool configuration appropriate to the question. · [[#Evidence r07|r07]] [[#Evidence s11|s11]] ^a-3e4c670d6fad
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] · description · [[#Evidence r07|r07]] [[#Evidence s05|s05]] ^a-3197ac249a27
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-already-known|Already known and unaffected]] · definition · [[#Evidence r08|r08]] ^a-2450727eec6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-degraded|Degraded with skill]] · definition · priority = Repair or prune the harmful instruction. · [[#Evidence r09|r09]] [[#Evidence s08|s08]] ^a-54b4d5723a4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-new-capability|New capability with skill]] · definition · [[#Evidence r10|r10]] ^a-903e95313488
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-outcome-matrix|Petrov four-outcome comparison matrix]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-still-missed|Not demonstrated in either arm]] · definition · possible reason = Incomplete or unclear instructions. · [[#Evidence r11|r11]] ^a-35cf1434a5f8
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-skill-evaluation-talk|Your SKILL.md Is 70% Stuff the Model Already Knows]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-frontier-familiarity-test|Petrov frontier-model skill familiarity comparison]] · reported · comparison = Smaller models generally had lower background familiarity; skill novelty varied. · [[#Evidence r12|r12]] [[#Evidence r13|r13]] [[#Evidence s07|s07]] ^a-e6b6846c7091
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-edit-skill|Revise or trim skill content]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · recommendation · requirement = Check task outcomes still hold before accepting pruning. · [[#Evidence r14|r14]] [[#Evidence s10|s10]] ^a-63a07caa1b57
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-skill-evaluation-talk|Your SKILL.md Is 70% Stuff the Model Already Knows]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-run-cost|Petrov sample skill-evaluation run]] · illustration · [[#Evidence r15|r15]] [[#Evidence s09|s09]] ^a-6eebbe1332f8
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-itemize|Itemize skill instructions]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r14|r14]] ^a-e466245497e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-run-both-arms|Run skill comparison arms]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r14|r14]] ^a-4a9be90b315b
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r14|r14]] ^a-5d28578ff2c1
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-edit-skill|Revise or trim skill content]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r14|r14]] ^a-a707aaaeb47d
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-confirm|Confirm skill behavior after edits]] · recommendation · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r07|r07]] [[#Evidence r14|r14]] ^a-bf0f4f507112
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-itemize|Itemize skill instructions]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-run-both-arms|Run skill comparison arms]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-a75553774446
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-run-both-arms|Run skill comparison arms]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[#Evidence r07|r07]] ^a-f7835465a98a
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-edit-skill|Revise or trim skill content]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-confirm|Confirm skill behavior after edits]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · [[#Evidence r14|r14]] ^a-70c36555ce24
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-diagnose|Classify before-and-after outcome]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-edit-skill|Revise or trim skill content]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] · condition = Diagnostics identify instructions to fix or material worth testing for removal. · [[#Evidence r09|r09]] [[#Evidence r14|r14]] ^a-d033df7913fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has value** 25 evaluation items · reported · metric = typical number per skill · bound = approximate lower · [[#Evidence r06|r06]] ^a-def4dc1f213c
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-audit|Petrov skill item audit workflow]] **has value** 30 evaluation items · reported · metric = typical number per skill · bound = approximate upper · [[#Evidence r06|r06]] ^a-d7768d7a5f5b
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-frontier-familiarity-test|Petrov frontier-model skill familiarity comparison]] **has value** 70 percent · reported · metric = general understanding · scope = Reported on larger frontier models; applies to the comparison in the talk. · [[#Evidence r12|r12]] ^a-1a194ee735c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-frontier-familiarity-test|Petrov frontier-model skill familiarity comparison]] **has value** 22 percent · reported · metric = strict exact-detail accuracy · scope = Reported on larger frontier models; applies to the comparison in the talk. · [[#Evidence r12|r12]] ^a-fd4326acc207
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-run-cost|Petrov sample skill-evaluation run]] **has value** 29 skills · reported · metric = count evaluated · setup = Haiku calls with Sonnet judge. · [[#Evidence r15|r15]] ^a-98e300a15282
- [[AI Engineer - Knowledge Graph/Graph/Entities/petrov-item-run-cost|Petrov sample skill-evaluation run]] **has value** 14 USD · reported · metric = approximate run cost · setup = Haiku calls with Sonnet judge. · approximate = True · [[#Evidence r15|r15]] ^a-79be63fc3e37

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-9c44139c55a5|a-9c44139c55a5]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-9c44139c55a5|a-9c44139c55a5]] [[#^a-71f40052774f|a-71f40052774f]] [[#^a-aadf6175d436|a-aadf6175d436]]
- r03 · Raw 13–13 · 1. Coding Agents, Skills & How to Use AI for Coding · [[#Evidence r03|evidence]] for [[#^a-71f40052774f|a-71f40052774f]]
- r04 · Raw 15–15 · 1. Coding Agents, Skills & How to Use AI for Coding · [[#Evidence r04|evidence]] for [[#^a-83e20123b11b|a-83e20123b11b]] [[#^a-400c9905f3d6|a-400c9905f3d6]]
- r05 · Raw 17–17 · 1. Coding Agents, Skills & How to Use AI for Coding · [[#Evidence r05|evidence]] for [[#^a-cb94ff6dcb08|a-cb94ff6dcb08]] [[#^a-64f8eb10dae4|a-64f8eb10dae4]] [[#^a-74cf080503ba|a-74cf080503ba]] [[#^a-e466245497e5|a-e466245497e5]] [[#^a-4a9be90b315b|a-4a9be90b315b]] [[#^a-5d28578ff2c1|a-5d28578ff2c1]] [[#^a-a707aaaeb47d|a-a707aaaeb47d]] [[#^a-bf0f4f507112|a-bf0f4f507112]] [[#^a-a75553774446|a-a75553774446]]
- r06 · Raw 22–22 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r06|evidence]] for [[#^a-74cf080503ba|a-74cf080503ba]] [[#^a-0d5ac14ac6ef|a-0d5ac14ac6ef]] [[#^a-e466245497e5|a-e466245497e5]] [[#^a-4a9be90b315b|a-4a9be90b315b]] [[#^a-5d28578ff2c1|a-5d28578ff2c1]] [[#^a-a707aaaeb47d|a-a707aaaeb47d]] [[#^a-bf0f4f507112|a-bf0f4f507112]] [[#^a-a75553774446|a-a75553774446]] [[#^a-def4dc1f213c|a-def4dc1f213c]] [[#^a-d7768d7a5f5b|a-d7768d7a5f5b]]
- r07 · Raw 24–24 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r07|evidence]] for [[#^a-74cf080503ba|a-74cf080503ba]] [[#^a-0d5ac14ac6ef|a-0d5ac14ac6ef]] [[#^a-3e4c670d6fad|a-3e4c670d6fad]] [[#^a-3197ac249a27|a-3197ac249a27]] [[#^a-e466245497e5|a-e466245497e5]] [[#^a-4a9be90b315b|a-4a9be90b315b]] [[#^a-5d28578ff2c1|a-5d28578ff2c1]] [[#^a-a707aaaeb47d|a-a707aaaeb47d]] [[#^a-bf0f4f507112|a-bf0f4f507112]] [[#^a-f7835465a98a|a-f7835465a98a]]
- r08 · Raw 26–26 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r08|evidence]] for [[#^a-2450727eec6a|a-2450727eec6a]]
- r09 · Raw 28–28 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r09|evidence]] for [[#^a-54b4d5723a4e|a-54b4d5723a4e]] [[#^a-d033df7913fc|a-d033df7913fc]]
- r10 · Raw 30–30 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r10|evidence]] for [[#^a-903e95313488|a-903e95313488]]
- r11 · Raw 32–32 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r11|evidence]] for [[#^a-35cf1434a5f8|a-35cf1434a5f8]]
- r12 · Raw 34–34 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r12|evidence]] for [[#^a-e6b6846c7091|a-e6b6846c7091]] [[#^a-1a194ee735c5|a-1a194ee735c5]] [[#^a-fd4326acc207|a-fd4326acc207]]
- r13 · Raw 36–36 · 2. Prompting, Skill Auditing & Avoiding Regressions · [[#Evidence r13|evidence]] for [[#^a-e6b6846c7091|a-e6b6846c7091]]
- r14 · Raw 41–41 · 3. Engineering Setups, Harnesses & Optimization Loops · [[#Evidence r14|evidence]] for [[#^a-63a07caa1b57|a-63a07caa1b57]] [[#^a-e466245497e5|a-e466245497e5]] [[#^a-4a9be90b315b|a-4a9be90b315b]] [[#^a-5d28578ff2c1|a-5d28578ff2c1]] [[#^a-a707aaaeb47d|a-a707aaaeb47d]] [[#^a-bf0f4f507112|a-bf0f4f507112]] [[#^a-70c36555ce24|a-70c36555ce24]] [[#^a-d033df7913fc|a-d033df7913fc]]
- r15 · Raw 43–43 · 3. Engineering Setups, Harnesses & Optimization Loops · [[#Evidence r15|evidence]] for [[#^a-6eebbe1332f8|a-6eebbe1332f8]] [[#^a-98e300a15282|a-98e300a15282]] [[#^a-79be63fc3e37|a-79be63fc3e37]]
- r16 · Raw 45–45 · 3. Engineering Setups, Harnesses & Optimization Loops · [[#Evidence r16|evidence]] for [[#^a-aadf6175d436|a-aadf6175d436]]
- r17 · Raw 48–48 · 3. Engineering Setups, Harnesses & Optimization Loops · metadata · Vault classification and direct source link.
- r18 · Raw 52–52 · 3. Engineering Setups, Harnesses & Optimization Loops · [[#Evidence r18|evidence]] for [[#^a-71f40052774f|a-71f40052774f]] [[#^a-aadf6175d436|a-aadf6175d436]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-cb94ff6dcb08|a-cb94ff6dcb08]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-cb94ff6dcb08|a-cb94ff6dcb08]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-83e20123b11b|a-83e20123b11b]] [[#^a-400c9905f3d6|a-400c9905f3d6]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-cb94ff6dcb08|a-cb94ff6dcb08]] [[#^a-64f8eb10dae4|a-64f8eb10dae4]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-3197ac249a27|a-3197ac249a27]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-0d5ac14ac6ef|a-0d5ac14ac6ef]]
- s07 · Structured 35–35 · Evidence and examples · [[#Evidence s07|evidence]] for [[#^a-e6b6846c7091|a-e6b6846c7091]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-54b4d5723a4e|a-54b4d5723a4e]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-6eebbe1332f8|a-6eebbe1332f8]]
- s10 · Structured 41–41 · Practical implications · [[#Evidence s10|evidence]] for [[#^a-63a07caa1b57|a-63a07caa1b57]]
- s11 · Structured 45–45 · Limitations and open questions · [[#Evidence s11|evidence]] for [[#^a-3e4c670d6fad|a-3e4c670d6fad]]
- s12 · Structured 49–49 · Knowledge graph · navigation · Section labels and topic links.
- s13 · Structured 50–50 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r01

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Your SKILL.md Is 70% Stuff the Model Already Knows — Nikolay Petrov, Intel** (`[http://www.youtube.com/watch?v=yzx4IuEh_tU](http://www.youtube.com/watch?v=yzx4IuEh_tU)`), published on **2026-11-11** by **AI Engineer** (14m 01s), focusing on coding agents, skills/prompts, engineering setups, harnesses/scaffolding, and how developers can use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · High-Level Overview · lines 7–7

> Intel's **Nikolay Petrov** examines how developers package repeated prompts into **agent skills** (`SKILL.md`), why a large share of skill instructions can overlap with what models already know, and how to evaluate and trim skills systematically rather than guessing [​[00:00](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=0)], [​[00:15](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=15)], [​[01:35](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=95)], [​[03:22](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=202)]. Using experiments conducted with a framework called **Document** (which evaluates agent context such as skills, `AGENTS.md`, MCPs, and tools), he shows how testing **with vs. without a skill** helps cut bloat, save context/tokens, and catch instructions that actually hurt model performance [​[01:58](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=118)], [​[07:28](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=448)], [​[12:33](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=753)], [​[13:05](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=785)].

### Evidence r03

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 1. Coding Agents, Skills & How to Use AI for Coding · lines 13–13

> - **From repeated prompts to skills:** Developers start by repeating prompts on new tasks and then package those workflows into skills to create repeatable, portable functionality for agents [​[00:08](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=8)], [​[00:15](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=15)].

### Evidence r04

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 1. Coding Agents, Skills & How to Use AI for Coding · lines 15–15

> - **Knowledge skills vs. steering/process skills:** Petrov distinguishes between skills that add _new_ domain knowledge/capabilities and "steering" or process skills that standardize a sequence of actions without necessarily introducing brand-new facts [​[00:40](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=40)], [​[00:49](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=49)].

### Evidence r05

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 1. Coding Agents, Skills & How to Use AI for Coding · lines 17–17

> - **Don't rely purely on "vibes" to judge skills:** Moving past gut feel ("does it work or not?"), he advocates deterministic evaluations—running **evals** across two arms (**no skill** vs. **with skill**) to compare task pass rates (e.g., 3/5 vs. 5/5 tasks solved), token usage, and completion time [​[01:29](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=89)], [​[01:35](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=95)], [​[02:13](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=133)].

### Evidence r06

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 22–22

> - **Decomposing skills into testable items:** Inspired by FActScore-style itemization, Petrov breaks a skill's instructions down into concrete question-and-answer items—covering both general propositions/ideas and strict contracts/expectations—often around 25–30 items per skill [​[04:00](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=240)], [​[04:20](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=260)], [​[04:50](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=290)].

### Evidence r07

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 24–24

> - **The four-outcome matrix (what skills actually change):** Comparing answers _without_ vs. _with_ a skill across target models (ideally judged by a different model family or judge panel, with or without tools depending on what you are testing) reveals four outcomes [​[05:11](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=311)], [​[05:39](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=339)], [​[05:58](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=358)]:

### Evidence r08

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 26–26

>     1. **Already known & unaffected:** The model gets it right either way—meaning the skill adds no new knowledge there [​[06:16](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=376)].

### Evidence r09

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 28–28

>     2. **Degraded performance:** The model got it right _without_ the skill, but adding the skill caused a drop—a top priority to fix or prune [​[06:30](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=390)], [​[07:28](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=448)].

### Evidence r10

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 30–30

>     3. **True new capability:** The model couldn't answer without the skill, and succeeds with it—the primary goal of knowledge skills [​[06:48](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=408)].

### Evidence r11

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 32–32

>     4. **Still missed:** Neither arm succeeds, signaling unclear or incomplete instructions on an important concept [​[07:02](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=422)].

### Evidence r12

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 34–34

> - **General concepts vs. exact specifics:** Petrov notes a sharp drop-off when checking strict accuracy versus high-level familiarity—citing a drop from **70%** general understanding down to **22%** on exact specifics (such as precise keys, parameters, values, or steps) on larger frontier models [​[09:20](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=560)], [​[09:54](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=594)]. Models often grasp broad concepts well, so skills are most valuable where exact details or specific contracts matter [​[10:15](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=615)].

### Evidence r13

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 2. Prompting, Skill Auditing & Avoiding Regressions · lines 36–36

> - **Model size differences:** Across comparisons of popular skill repositories across models, smaller models generally show lower baseline understanding of skill material than larger models (such as a larger Sonnet model), while exact novelty varies widely from skill to skill [​[10:30](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=630)], [​[11:24](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=684)].

### Evidence r14

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 3. Engineering Setups, Harnesses & Optimization Loops · lines 41–41

> - **Trim redundant instructions and validate with evals:** Rather than brute-forcing line-by-line edits blindly, use novelty/item diagnostics as an initial signal to prune redundant instructions and run evals to verify that scores hold while saving context and tokens [​[03:22](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=202)], [​[11:55](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=715)], [​[12:22](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=742)].

### Evidence r15

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 3. Engineering Setups, Harnesses & Optimization Loops · lines 43–43

> - **Low-cost evaluation runs:** Petrov notes that running item-level checks can be relatively inexpensive—for instance, testing 29 skills cost roughly **$14** using Haiku calls with a Sonnet judge in his setup [​[08:52](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=532)].

### Evidence r16

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 3. Engineering Setups, Harnesses & Optimization Loops · lines 45–45

> - **Broader context & routing considerations:** Within the **Document** framework, skill evaluation sits alongside other context surfaces (`AGENTS.md`, MCPs, tools) and touches on related factors like routing/descriptions and context impact—all aimed at making deliberate, data-backed decisions about what stays in an agent's context window [​[12:33](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=753)], [​[13:05](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=785)], [​[13:28](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=808)].

### Evidence r18

[[AI Engineer - Raw/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · 3. Engineering Setups, Harnesses & Optimization Loops · lines 52–52

> This video directly covers Nikolay Petrov's presentation on auditing and optimizing agent `SKILL.md` instructions and context using evaluations rather than guesswork.

### Evidence s01

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Overview · lines 20–20

> A method for deciding whether agent skills add useful context or merely consume tokens: itemize instructions, test with and without the skill, then keep only the material that demonstrably helps.

### Evidence s02

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Central claim · lines 24–24

> Do not judge skills by intuition. Their value is empirical and usually highest for exact, non-obvious facts, constraints, and contracts—not general ideas the model already knows.

### Evidence s03

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Knowledge vs. steering skills:** distinguish new domain capability from a process recipe.

### Evidence s04

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Two-arm evaluation:** compare no-skill and with-skill performance, token use, and completion time.

### Evidence s05

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Four-outcome matrix:** already known, degraded, true new capability, or still missed.

### Evidence s06

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Item-level diagnostics:** break instructions into testable claims before pruning or revising them.

### Evidence s07

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Evidence and examples · lines 35–35

> - The note cites a 70% general-understanding rate falling to 22% for precise details.

### Evidence s08

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Evidence and examples · lines 36–36

> - Degradation is treated as a high-priority failure: the model succeeds without the skill but fails with it.

### Evidence s09

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Evidence and examples · lines 37–37

> - The cited evaluation setup tested 29 skills for roughly $14 using a smaller model and a judge.

### Evidence s10

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Practical implications · lines 41–41

> Put precise, repository-specific, or contractual information into skills; measure the result. Remove redundant prose only after verifying that task quality holds.

### Evidence s11

[[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Source note]] · Limitations and open questions · lines 45–45

> An evaluation depends on task coverage, model choice, judges, and tool configuration. A skill’s apparent value can change as models and the surrounding context change.

<!-- kg-data
{
  "id": "petrov-skill-item-evaluation",
  "raw": "Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel.md",
  "title": "Your SKILL.md Is 70% Stuff the Model Already Knows",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=yzx4IuEh_tU",
  "published": "2026-11-11",
  "entities": {
    "nikolay-petrov": [
      "Nikolay Petrov",
      "person",
      "Intel presenter of a method for measuring the contribution of agent context."
    ],
    "petrov-skill-evaluation-talk": [
      "Your SKILL.md Is 70% Stuff the Model Already Knows",
      "artifact",
      "Talk on skill-item testing, variance and incremental context value."
    ],
    "document-context-evaluation": [
      "Document context evaluation framework",
      "implementation",
      "Framework used by Petrov to evaluate skills, repository instructions, MCPs, and tools."
    ],
    "agent-knowledge-skill": [
      "Agent knowledge skill",
      "artifact",
      "Skill intended to supply repository or domain facts or capabilities."
    ],
    "agent-steering-skill": [
      "Agent steering skill",
      "artifact",
      "Skill intended to standardize a process the model should follow."
    ],
    "two-arm-skill-evaluation": [
      "With-and-without skill evaluation",
      "method",
      "Compare results for the same task or test item with skill exposure and a baseline without exposure."
    ],
    "petrov-item-audit": [
      "Petrov skill item audit workflow",
      "process",
      "Turn skill text into test items, compare both arms, diagnose outcome, prune and confirm behavior."
    ],
    "petrov-itemize": [
      "Itemize skill instructions",
      "step",
      "Generate testable question–answer items covering general propositions and exact contracts."
    ],
    "petrov-run-both-arms": [
      "Run skill comparison arms",
      "step",
      "Run the matched cases with and without the skill for each target configuration."
    ],
    "petrov-item-diagnose": [
      "Classify before-and-after outcome",
      "step",
      "Check matched results with a judge against expected behavior."
    ],
    "petrov-edit-skill": [
      "Revise or trim skill content",
      "step",
      "Address harmful, redundant or insufficient instructions according to results."
    ],
    "petrov-confirm": [
      "Confirm skill behavior after edits",
      "step",
      "Repeat task-level evaluations and inspect performance and resource use."
    ],
    "petrov-outcome-matrix": [
      "Petrov four-outcome comparison matrix",
      "artifact",
      "Cases distinguished by success or failure in the two skill exposure arms."
    ],
    "petrov-already-known": [
      "Already known and unaffected",
      "outcome",
      "Both arms succeed under the specified test."
    ],
    "petrov-degraded": [
      "Degraded with skill",
      "outcome",
      "Baseline succeeds and the arm with the skill fails."
    ],
    "petrov-new-capability": [
      "New capability with skill",
      "outcome",
      "Baseline fails and the arm with the skill succeeds."
    ],
    "petrov-still-missed": [
      "Not demonstrated in either arm",
      "outcome",
      "Neither arm passes the tested item."
    ],
    "petrov-frontier-familiarity-test": [
      "Petrov frontier-model skill familiarity comparison",
      "experiment",
      "Compares general familiarity with strict accuracy about details in analyzed skills."
    ],
    "petrov-item-run-cost": [
      "Petrov sample skill-evaluation run",
      "experiment",
      "Cost example using Haiku calls and a Sonnet judge."
    ]
  },
  "claims": [
    [
      "nikolay-petrov",
      "author_of",
      "petrov-skill-evaluation-talk",
      "reported",
      [
        "r01",
        "r02"
      ]
    ],
    [
      "petrov-skill-evaluation-talk",
      "uses",
      "agent-skill",
      "description",
      [
        "r02",
        "r03",
        "r18"
      ],
      {
        "origin": "Wrap a repeated prompt as durable and portable capability."
      }
    ],
    [
      "agent-knowledge-skill",
      "subtype_of",
      "agent-skill",
      "definition",
      [
        "r04",
        "s03"
      ]
    ],
    [
      "agent-steering-skill",
      "subtype_of",
      "agent-skill",
      "definition",
      [
        "r04",
        "s03"
      ]
    ],
    [
      "petrov-skill-evaluation-talk",
      "proposes",
      "two-arm-skill-evaluation",
      "recommendation",
      [
        "r05",
        "s01",
        "s02",
        "s04"
      ]
    ],
    [
      "two-arm-skill-evaluation",
      "has_metric",
      "agent-context-cost",
      "recommendation",
      [
        "r05",
        "s04"
      ],
      {
        "other_metrics": [
          "task pass rate",
          "completion time"
        ]
      }
    ],
    [
      "document-context-evaluation",
      "implements",
      "petrov-item-audit",
      "reported",
      [
        "r02",
        "r16",
        "r18"
      ],
      {
        "also_evaluates": [
          "AGENTS.md",
          "MCP",
          "tools",
          "routing descriptions"
        ]
      }
    ],
    [
      "petrov-item-audit",
      "applies",
      "two-arm-skill-evaluation",
      "recommendation",
      [
        "r05",
        "r06",
        "r07"
      ]
    ],
    [
      "petrov-itemize",
      "supports",
      "petrov-outcome-matrix",
      "description",
      [
        "r06",
        "r07",
        "s06"
      ],
      {
        "scope": "Itemized general and exact questions define what gets classified after the arms complete.",
        "inspiration": "FActScore-style itemization."
      }
    ],
    [
      "petrov-item-diagnose",
      "uses",
      "llm-judge",
      "recommendation",
      [
        "r07",
        "s11"
      ],
      {
        "scope": "Prefer a distinct model family or panel and hold the tool configuration appropriate to the question."
      }
    ],
    [
      "petrov-item-diagnose",
      "uses",
      "petrov-outcome-matrix",
      "description",
      [
        "r07",
        "s05"
      ]
    ],
    [
      "petrov-outcome-matrix",
      "contains",
      "petrov-already-known",
      "definition",
      [
        "r08"
      ]
    ],
    [
      "petrov-outcome-matrix",
      "contains",
      "petrov-degraded",
      "definition",
      [
        "r09",
        "s08"
      ],
      {
        "priority": "Repair or prune the harmful instruction."
      }
    ],
    [
      "petrov-outcome-matrix",
      "contains",
      "petrov-new-capability",
      "definition",
      [
        "r10"
      ]
    ],
    [
      "petrov-outcome-matrix",
      "contains",
      "petrov-still-missed",
      "definition",
      [
        "r11"
      ],
      {
        "possible_reason": "Incomplete or unclear instructions."
      }
    ],
    [
      "petrov-skill-evaluation-talk",
      "uses",
      "petrov-frontier-familiarity-test",
      "reported",
      [
        "r12",
        "r13",
        "s07"
      ],
      {
        "comparison": "Smaller models generally had lower background familiarity; skill novelty varied."
      }
    ],
    [
      "petrov-edit-skill",
      "optimizes",
      "agent-context-cost",
      "recommendation",
      [
        "r14",
        "s10"
      ],
      {
        "requirement": "Check task outcomes still hold before accepting pruning."
      }
    ],
    [
      "petrov-skill-evaluation-talk",
      "uses",
      "petrov-item-run-cost",
      "illustration",
      [
        "r15",
        "s09"
      ]
    ],
    [
      "petrov-item-audit",
      "has_step",
      "petrov-itemize",
      "recommendation",
      [
        "r05",
        "r06",
        "r07",
        "r14"
      ]
    ],
    [
      "petrov-item-audit",
      "has_step",
      "petrov-run-both-arms",
      "recommendation",
      [
        "r05",
        "r06",
        "r07",
        "r14"
      ]
    ],
    [
      "petrov-item-audit",
      "has_step",
      "petrov-item-diagnose",
      "recommendation",
      [
        "r05",
        "r06",
        "r07",
        "r14"
      ]
    ],
    [
      "petrov-item-audit",
      "has_step",
      "petrov-edit-skill",
      "recommendation",
      [
        "r05",
        "r06",
        "r07",
        "r14"
      ]
    ],
    [
      "petrov-item-audit",
      "has_step",
      "petrov-confirm",
      "recommendation",
      [
        "r05",
        "r06",
        "r07",
        "r14"
      ]
    ],
    [
      "petrov-itemize",
      "precedes",
      "petrov-run-both-arms",
      "recommendation",
      [
        "r05",
        "r06"
      ],
      {
        "workflow": "petrov-item-audit"
      }
    ],
    [
      "petrov-run-both-arms",
      "precedes",
      "petrov-item-diagnose",
      "recommendation",
      [
        "r07"
      ],
      {
        "workflow": "petrov-item-audit"
      }
    ],
    [
      "petrov-edit-skill",
      "precedes",
      "petrov-confirm",
      "recommendation",
      [
        "r14"
      ],
      {
        "workflow": "petrov-item-audit"
      }
    ],
    [
      "petrov-item-diagnose",
      "branches_to",
      "petrov-edit-skill",
      "recommendation",
      [
        "r09",
        "r14"
      ],
      {
        "workflow": "petrov-item-audit",
        "condition": "Diagnostics identify instructions to fix or material worth testing for removal."
      }
    ],
    [
      "petrov-item-audit",
      "has_value",
      {
        "value": 25,
        "unit": "evaluation items",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "metric": "typical number per skill",
        "bound": "approximate lower"
      }
    ],
    [
      "petrov-item-audit",
      "has_value",
      {
        "value": 30,
        "unit": "evaluation items",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "metric": "typical number per skill",
        "bound": "approximate upper"
      }
    ],
    [
      "petrov-frontier-familiarity-test",
      "has_value",
      {
        "value": 70,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "general understanding",
        "scope": "Reported on larger frontier models; applies to the comparison in the talk."
      }
    ],
    [
      "petrov-frontier-familiarity-test",
      "has_value",
      {
        "value": 22,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "strict exact-detail accuracy",
        "scope": "Reported on larger frontier models; applies to the comparison in the talk."
      }
    ],
    [
      "petrov-item-run-cost",
      "has_value",
      {
        "value": 29,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "count evaluated",
        "setup": "Haiku calls with Sonnet judge."
      }
    ],
    [
      "petrov-item-run-cost",
      "has_value",
      {
        "value": 14,
        "unit": "USD",
        "datatype": "integer"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "approximate run cost",
        "setup": "Haiku calls with Sonnet judge.",
        "approximate": true
      }
    ]
  ],
  "dispositions": {
    "r17": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s12": [
      "navigation",
      "Section labels and topic links."
    ],
    "s13": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "eb347b7bf41845b329c1b83f9ac1b06c81b009c1006670c00152930a2264720b",
  "summary_sha256": "fbdb243ff54eaba9444bd057c80e7a6b976e2a671240346a31ccd5dbba099af8"
}
-->
