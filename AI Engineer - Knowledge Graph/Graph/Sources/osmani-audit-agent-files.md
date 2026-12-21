---
type: kg-source
kg_id: osmani-audit-agent-files
document_key: "addyosmani.com/blog/audit-your-agent-files"
raw_sha256: dcfeb2b940f83d6bea415e008d5c799dc578476a742b90ce5b597281c4167789
summary_sha256: 3031b2b71bc39b98364413bd10a8198b8cb3733498159ddbdb34169ad9787ad6
source_kind: article
tags: ["kg/source", "source/article", "topic/context-engineering", "topic/agent-skills", "topic/evaluation"]
source_url: "https://addyosmani.com/blog/audit-your-agent-files/"
published: "2026-08-27"
---
# Audit Your Agent Files

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Raw note]] · [[AI Engineer - Structured/Audit Your Agent Files — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/audit-your-agent-files/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] · reported · [[#Evidence r02|r02]] ^a-f091875a26c7
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-configuration-decay|Agent configuration decay]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r07|r07]] [[#Evidence r23|r23]] [[#Evidence s01|s01]] ^a-927a6b97c9a3
- [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-accumulation-loop|Accumulating instructions after every error]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-configuration-decay|Agent configuration decay]] · description · cycle = Failure → new rule → higher context volume → declining compliance → another rule. · [[#Evidence r04|r04]] [[#Evidence r07|r07]] ^a-3806e094811b
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-configuration-decay|Agent configuration decay]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-cost|Agent context cost]] · description · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] ^a-d6bd125a23bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-config-repository-study|Agent configuration repository study]] · reported · scope = Context files frequently exceeded the cited approximate 200-line guidance. · [[#Evidence r05|r05]] ^a-54129a535ecd
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-prompt-pruning-case|Anthropic Claude Code prompt pruning observation]] · reported · result = Internal coding evaluations showed no measured loss; evaluations were not public and applied to a model generation. · [[#Evidence r06|r06]] ^a-a9ff33a54888
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]] · recommendation · scope = Permanent invariants should be executable in tests, hooks, or permissions. · [[#Evidence r06|r06]] ^a-c375c60705fc
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/personal-agent-skill-study|Personal and shared skills comparison]] · reported · outcome = Borrowed and actor-specific skills performed similarly, aggregate more broadly helpful, repeated task preferences could help. · limitation = LLM-based developer simulator. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-f0bc16d8a82e
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-intent-debt|Agent intent debt]] · recommendation · scope = Begin with reusable defaults and encode recurring individual or organization-wide requirements. · [[#Evidence r10|r10]] ^a-1f51c77d4a1f
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-file-correctness-study|Repository context file correctness study]] · reported · outcome = No clear correctness difference. One context file guided targeted tests instead of a slow full suite. · [[#Evidence r11|r11]] [[#Evidence r12|r12]] ^a-9ce56f047490
- [[AI Engineer - Knowledge Graph/Graph/Entities/repository-agent-rules|Repository agent rules]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-context|Repository context]] · recommendation · scope = Document expensive commands, generated paths, boundaries, and rules agents cannot infer. · [[#Evidence r12|r12]] [[#Evidence r13|r13]] ^a-7599b0609c01
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-code-prose-behavior-study|Code and prose behavior comprehension comparison]] · reported · scope = Preserve links to actual code for exact behavior. · [[#Evidence r13|r13]] ^a-44ec6d9a930b
- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-in-session-doctor|Claude Code in-session /doctor audit]] · reported · example = Forgotten overlapping anti-slop skills. · cadence = Every couple of weeks to monthly. · [[#Evidence r14|r14]] [[#Evidence r16|r16]] [[#Evidence r19|r19]] ^a-31ef0c51eea4
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code|Claude Code]] **exposes** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-shell-doctor|Claude Code shell installation diagnostics]] · reported · [[#Evidence r16|r16]] ^a-1537f696c867
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/skill-metadata-load|Expose listed skill metadata]] · description · scope = Claude Code lists metadata early and loads full content on invocation. · [[#Evidence r17|r17]] ^a-2f61ef28c145
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-memory|Review retained memory separately]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-memory-inspection|Claude Code /memory inspection]] · recommendation · [[#Evidence r18|r18]] ^a-ba24ee987177
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-file-audit-article|Audit Your Agent Files]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · recommendation · [[#Evidence r15|r15]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r23|r23]] ^a-d8228536a2b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-inventory|Inventory project context and skills]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-in-session-doctor|Claude Code in-session /doctor audit]] · recommendation · [[#Evidence r14|r14]] [[#Evidence r19|r19]] ^a-b7a2a7c72040
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-test-removal|Test task behavior without local skills]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/two-arm-skill-evaluation|With-and-without skill evaluation]] · recommendation · scope = Run the task using the raw model and harness as the comparison arm. · [[#Evidence r20|r20]] ^a-9c17f1a281f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-skill-creator|Anthropic Skill Creator]] · recommendation · scope = Use benchmark and quality checks on descriptions, triggers, steps and examples. · [[#Evidence r21|r21]] ^a-889144664046
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-inventory|Inventory project context and skills]] · recommendation · [[#Evidence r14|r14]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-efed472740b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-memory|Review retained memory separately]] · recommendation · [[#Evidence r14|r14]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-aa8cfbe0f952
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-test-removal|Test task behavior without local skills]] · recommendation · [[#Evidence r14|r14]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-9b42ff9add43
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] · recommendation · [[#Evidence r14|r14]] [[#Evidence r18|r18]] [[#Evidence r19|r19]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-8dc5b36aaa3b
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-inventory|Inventory project context and skills]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-test-removal|Test task behavior without local skills]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[#Evidence r19|r19]] [[#Evidence r20|r20]] ^a-e097c0e6a65b
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-memory|Review retained memory separately]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[#Evidence r18|r18]] [[#Evidence r21|r21]] ^a-5b19b38ced14
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-test-removal|Test task behavior without local skills]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-files-apply-result|Keep valuable context and enforce invariants]] · recommendation · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] · [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-349f55e73d97
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-config-repository-study|Agent configuration repository study]] **has value** 100 repositories · reported · metric = sample size · [[#Evidence r05|r05]] ^a-a951659f13b9
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-config-repository-study|Agent configuration repository study]] **has value** 62 percent · reported · metric = lint-related leakage · [[#Evidence r05|r05]] ^a-79306f8d1701
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-config-repository-study|Agent configuration repository study]] **has value** 42 percent · reported · metric = context bloat · [[#Evidence r05|r05]] ^a-58eb41b0caf9
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-config-repository-study|Agent configuration repository study]] **has value** 35 percent · reported · metric = skill leakage · [[#Evidence r05|r05]] ^a-d8f77c2b4a80
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-prompt-pruning-case|Anthropic Claude Code prompt pruning observation]] **has value** 80 percent · reported · metric = system prompt removed · scope = Claude 5-generation models; internal evals cited by Osmani. · comparison = more than · [[#Evidence r06|r06]] ^a-74a5deccfe01
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-file-correctness-study|Repository context file correctness study]] **has value** 288 runs · reported · metric = sessions · [[#Evidence r11|r11]] ^a-e2a588890f90
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-file-correctness-study|Repository context file correctness study]] **has value** 17 tasks · reported · metric = real tasks · [[#Evidence r11|r11]] ^a-4107fcfc080d
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-code-prose-behavior-study|Code and prose behavior comprehension comparison]] **has value** 4 correctly answered questions · reported · metric = behavior questions · condition = prose summaries · [[#Evidence r13|r13]] ^a-a8db18cbe0a6
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-code-prose-behavior-study|Code and prose behavior comprehension comparison]] **has value** 27 correctly answered questions · reported · metric = behavior questions · condition = source code · [[#Evidence r13|r13]] ^a-7cce8919de30
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-code-prose-behavior-study|Code and prose behavior comprehension comparison]] **has value** 45 questions · reported · metric = total behavioral questions · [[#Evidence r13|r13]] ^a-ebd03a34eecd
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] **has value** 1 percent of context window · reported · metric = approximate default skill listing budget · scope = Claude Code discovery metadata at publication. · approximate = True · [[#Evidence r17|r17]] ^a-4e89eed71b40
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has value** 250 skills · reported · metric = installed before · scope = A user anecdote cited by Osmani. · [[#Evidence r15|r15]] ^a-fd474cd5bde7
- [[AI Engineer - Knowledge Graph/Graph/Entities/audit-agent-config-cycle|Agent configuration review cycle]] **has value** 25 skills · reported · metric = installed after · scope = Same cited anecdote. · [[#Evidence r15|r15]] ^a-76f154d91446

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault classification and direct source link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-f091875a26c7|a-f091875a26c7]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-927a6b97c9a3|a-927a6b97c9a3]] [[#^a-d6bd125a23bd|a-d6bd125a23bd]]
- r04 · Raw 11–11 · 1. Why Agent Configuration Rots · [[#Evidence r04|evidence]] for [[#^a-927a6b97c9a3|a-927a6b97c9a3]] [[#^a-3806e094811b|a-3806e094811b]] [[#^a-d6bd125a23bd|a-d6bd125a23bd]]
- r05 · Raw 13–13 · 1. Why Agent Configuration Rots · [[#Evidence r05|evidence]] for [[#^a-d6bd125a23bd|a-d6bd125a23bd]] [[#^a-54129a535ecd|a-54129a535ecd]] [[#^a-a951659f13b9|a-a951659f13b9]] [[#^a-79306f8d1701|a-79306f8d1701]] [[#^a-58eb41b0caf9|a-58eb41b0caf9]] [[#^a-d8f77c2b4a80|a-d8f77c2b4a80]]
- r06 · Raw 15–15 · 1. Why Agent Configuration Rots · [[#Evidence r06|evidence]] for [[#^a-a9ff33a54888|a-a9ff33a54888]] [[#^a-c375c60705fc|a-c375c60705fc]] [[#^a-74a5deccfe01|a-74a5deccfe01]]
- r07 · Raw 17–17 · 1. Why Agent Configuration Rots · [[#Evidence r07|evidence]] for [[#^a-927a6b97c9a3|a-927a6b97c9a3]] [[#^a-3806e094811b|a-3806e094811b]]
- r08 · Raw 22–22 · 2. Do Personalized Skills Actually Help? · [[#Evidence r08|evidence]] for [[#^a-f0bc16d8a82e|a-f0bc16d8a82e]]
- r09 · Raw 24–24 · 2. Do Personalized Skills Actually Help? · [[#Evidence r09|evidence]] for [[#^a-f0bc16d8a82e|a-f0bc16d8a82e]]
- r10 · Raw 26–26 · 2. Do Personalized Skills Actually Help? · [[#Evidence r10|evidence]] for [[#^a-f0bc16d8a82e|a-f0bc16d8a82e]] [[#^a-1f51c77d4a1f|a-1f51c77d4a1f]]
- r11 · Raw 31–31 · 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help? · [[#Evidence r11|evidence]] for [[#^a-9ce56f047490|a-9ce56f047490]] [[#^a-e2a588890f90|a-e2a588890f90]] [[#^a-4107fcfc080d|a-4107fcfc080d]]
- r12 · Raw 33–33 · 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help? · [[#Evidence r12|evidence]] for [[#^a-9ce56f047490|a-9ce56f047490]] [[#^a-7599b0609c01|a-7599b0609c01]]
- r13 · Raw 35–35 · 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help? · [[#Evidence r13|evidence]] for [[#^a-7599b0609c01|a-7599b0609c01]] [[#^a-44ec6d9a930b|a-44ec6d9a930b]] [[#^a-a8db18cbe0a6|a-a8db18cbe0a6]] [[#^a-7cce8919de30|a-7cce8919de30]] [[#^a-ebd03a34eecd|a-ebd03a34eecd]]
- r14 · Raw 40–40 · 4. What Osmani Found Auditing His Own Setup · [[#Evidence r14|evidence]] for [[#^a-31ef0c51eea4|a-31ef0c51eea4]] [[#^a-b7a2a7c72040|a-b7a2a7c72040]] [[#^a-efed472740b1|a-efed472740b1]] [[#^a-aa8cfbe0f952|a-aa8cfbe0f952]] [[#^a-9b42ff9add43|a-9b42ff9add43]] [[#^a-8dc5b36aaa3b|a-8dc5b36aaa3b]]
- r15 · Raw 42–42 · 4. What Osmani Found Auditing His Own Setup · [[#Evidence r15|evidence]] for [[#^a-d8228536a2b5|a-d8228536a2b5]] [[#^a-fd474cd5bde7|a-fd474cd5bde7]] [[#^a-76f154d91446|a-76f154d91446]]
- r16 · Raw 44–44 · 4. What Osmani Found Auditing His Own Setup · [[#Evidence r16|evidence]] for [[#^a-31ef0c51eea4|a-31ef0c51eea4]] [[#^a-1537f696c867|a-1537f696c867]]
- r17 · Raw 46–46 · 4. What Osmani Found Auditing His Own Setup · [[#Evidence r17|evidence]] for [[#^a-2f61ef28c145|a-2f61ef28c145]] [[#^a-4e89eed71b40|a-4e89eed71b40]]
- r18 · Raw 48–48 · 4. What Osmani Found Auditing His Own Setup · [[#Evidence r18|evidence]] for [[#^a-ba24ee987177|a-ba24ee987177]] [[#^a-efed472740b1|a-efed472740b1]] [[#^a-aa8cfbe0f952|a-aa8cfbe0f952]] [[#^a-9b42ff9add43|a-9b42ff9add43]] [[#^a-8dc5b36aaa3b|a-8dc5b36aaa3b]] [[#^a-5b19b38ced14|a-5b19b38ced14]]
- r19 · Raw 53–53 · 5. A Practical Cadence: Audit, Then Test Removal · [[#Evidence r19|evidence]] for [[#^a-31ef0c51eea4|a-31ef0c51eea4]] [[#^a-d8228536a2b5|a-d8228536a2b5]] [[#^a-b7a2a7c72040|a-b7a2a7c72040]] [[#^a-efed472740b1|a-efed472740b1]] [[#^a-aa8cfbe0f952|a-aa8cfbe0f952]] [[#^a-9b42ff9add43|a-9b42ff9add43]] [[#^a-8dc5b36aaa3b|a-8dc5b36aaa3b]] [[#^a-e097c0e6a65b|a-e097c0e6a65b]]
- r20 · Raw 55–55 · 5. A Practical Cadence: Audit, Then Test Removal · [[#Evidence r20|evidence]] for [[#^a-d8228536a2b5|a-d8228536a2b5]] [[#^a-9c17f1a281f7|a-9c17f1a281f7]] [[#^a-efed472740b1|a-efed472740b1]] [[#^a-aa8cfbe0f952|a-aa8cfbe0f952]] [[#^a-9b42ff9add43|a-9b42ff9add43]] [[#^a-8dc5b36aaa3b|a-8dc5b36aaa3b]] [[#^a-e097c0e6a65b|a-e097c0e6a65b]] [[#^a-349f55e73d97|a-349f55e73d97]]
- r21 · Raw 57–57 · 5. A Practical Cadence: Audit, Then Test Removal · [[#Evidence r21|evidence]] for [[#^a-d8228536a2b5|a-d8228536a2b5]] [[#^a-889144664046|a-889144664046]] [[#^a-efed472740b1|a-efed472740b1]] [[#^a-aa8cfbe0f952|a-aa8cfbe0f952]] [[#^a-9b42ff9add43|a-9b42ff9add43]] [[#^a-8dc5b36aaa3b|a-8dc5b36aaa3b]] [[#^a-5b19b38ced14|a-5b19b38ced14]] [[#^a-349f55e73d97|a-349f55e73d97]]
- r22 · Raw 60–60 · 5. A Practical Cadence: Audit, Then Test Removal · metadata · Vault classification and direct source link.
- r23 · Raw 62–62 · 5. A Practical Cadence: Audit, Then Test Removal · [[#Evidence r23|evidence]] for [[#^a-927a6b97c9a3|a-927a6b97c9a3]] [[#^a-d8228536a2b5|a-d8228536a2b5]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-927a6b97c9a3|a-927a6b97c9a3]]
- s02 · Structured 17–17 · Topics covered · navigation · Section labels and topic links.
- s03 · Structured 18–18 · Topics covered · navigation · Section labels and topic links.
- s04 · Structured 19–19 · Topics covered · navigation · Section labels and topic links.
- s05 · Structured 20–20 · Topics covered · navigation · Section labels and topic links.
- s06 · Structured 21–21 · Topics covered · navigation · Section labels and topic links.
- s07 · Structured 25–25 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r02

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Audit your Agent files** (`[https://addyosmani.com/blog/audit-your-agent-files/](https://addyosmani.com/blog/audit-your-agent-files/)`), written by **Addy Osmani**, published on **2026-08-27** on addyosmani.com, focusing on prompting/skills, `CLAUDE.md`/`AGENTS.md` hygiene, harnesses/scaffolding, and research-backed guidance on what actually helps coding agents.

### Evidence r03

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> Osmani's thesis, stated as a TL;DR: a coding agent's configuration (`CLAUDE.md`, `AGENTS.md`, skills, hooks, memory) **has a half-life**. Models improve, harnesses gain new capabilities, codebases change—but the instructions written for an older, weaker setup stay behind, accumulating as bloat that raises token cost and can actively make the agent worse. Drawing on several recent empirical studies plus his own audit of his personal setup, he argues for treating agent configuration like code: periodically audited, pruned, and justified rather than endlessly appended to.

### Evidence r04

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 1. Why Agent Configuration Rots · lines 11–11

> - **The classic failure loop:** Every time an agent steers wrong, people add another rule to `CLAUDE.md`/skills. The file balloons, adherence to any single rule drops, and people respond by adding *more* rules—treating the file as a full knowledge base instead of a short decision guide (*"Why agent configuration rots"*).

### Evidence r05

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 1. Why Agent Configuration Rots · lines 13–13

> - **Quantified bloat across real repos:** A June study of 100 popular repositories found lint-related leakage in **62%**, context bloat in **42%**, and skill leakage in **35%**—with files commonly growing well past Anthropic's own ~200-line guidance, sometimes into the hundreds or thousands of lines, wasting tokens every single session (*"Why agent configuration rots"*).

### Evidence r06

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 1. Why Agent Configuration Rots · lines 15–15

> - **Anthropic's own 80%+ cut, with caveats:** In "The new rules of context engineering," Anthropic reports removing more than 80% of Claude Code's system prompt for its Claude 5-generation models with no measurable loss on internal coding evaluations. Osmani is careful to flag this as not a universal target—the evaluations aren't public, and it's specific to particular models/harness—but takes the underlying lesson seriously: instruction value expires, so archive rather than endlessly append, and anything that must *always* hold should be encoded as a test, hook, or permission rather than left as prose the model might lose (*"Why agent configuration rots"*).

### Evidence r07

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 1. Why Agent Configuration Rots · lines 17–17

> - **Common failure modes he found in his own files:** Overly long examples, content redundant with READMEs/package manifests/skill files, and a rule added every single time the agent made an error—a pattern that compounds without bound (*"Why agent configuration rots"*).

### Evidence r08

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 2. Do Personalized Skills Actually Help? · lines 22–22

> - **Personalization underperformed expectations:** A study testing whether turning a developer's own interaction history into a reusable personal skill improves Claude Code/Codex found that a skill built from *one* developer's history performed about as well as a skill borrowed from someone else entirely—while a generic skill built from many developers' aggregate history was more broadly useful (*"Do personalized skills help coding agents?"*).

### Evidence r09

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 2. Do Personalized Skills Actually Help? · lines 24–24

> - **Where personalization *did* help:** When the same specific preference recurred across several similar tasks. The caveat: the study used an LLM-based developer simulator, so Osmani treats this as promising, not conclusive (*"Do personalized skills help coding agents?"*).

### Evidence r10

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 2. Do Personalized Skills Actually Help? · lines 26–26

> - **Practical takeaway:** Start from a strong generic/community skill, add personal rules gradually and only once a preference has recurred—don't promote a one-off mention into permanent agent memory. He notes enterprises see more value in *team/org-level* skills (encoding shared engineering culture, compliance rules, internal tooling quirks) than purely individual personalization, since that compounds across many engineers (*"Do personalized skills help coding agents?"*).

### Evidence r11

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help? · lines 31–31

> - **No clear correctness gain across 288 runs:** A study testing whether `AGENTS.md`/`CLAUDE.md`-style context files improve Claude Code/Codex's ability to solve tasks ran 288 sessions across 17 real tasks and found no clear difference in *correctness* (*"Do context files help coding agents?"*).

### Evidence r12

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help? · lines 33–33

> - **But they do change *how* the agent works:** In one repo, a context file warning that the full test suite was slow led Claude to run more targeted tests and waste less time—it didn't get better at implementing the feature, but it followed the repo's workflow more efficiently. Osmani's distilled distinction: a context file can tell an agent about expensive commands, generated files, architectural boundaries, and project-specific safety rules—it can't teach subtle design judgment, since near-misses usually came down to implementation judgment that more prose wouldn't fix (*"Do context files help coding agents?"*).

### Evidence r13

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help? · lines 35–35

> - **Summaries lose detail that source code keeps:** A related study found prose summaries answered only 4 of 45 behavioral questions about code, versus 27 of 45 answered correctly from the source itself—because summaries smooth over exactly the small details that matter. His takeaway: keep context files focused on what the model genuinely can't infer from code (how to run checks, what's expensive, what must stay untouched, where unusual conventions live), skip generic "write clean code" advice, and point the agent at real code rather than descriptions of it (*"Do context files help coding agents?"*).

### Evidence r14

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 4. What Osmani Found Auditing His Own Setup · lines 40–40

> - **`/doctor` surfaced forgotten cruft:** Running Claude Code's `/doctor` hygiene command (which checks unused skills/MCP servers/plugins against their context cost, over-specified `CLAUDE.md`, slow hooks) turned up skills he'd completely forgotten installing—e.g., a pile of experimental "anti-slop" writing skills from several months earlier, with no idea whether they were conflicting, one overriding another, or all being silently ignored (*"What I found when I audited my own setup"*).

### Evidence r15

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 4. What Osmani Found Auditing His Own Setup · lines 42–42

> - **Installing ≠ keeping forever:** He cites someone on Twitter who pruned 250 installed skills down to 25. His framing: "installing a useful skill and keeping it forever are separate decisions" (*"Audit the quality, not just quantity"*).

### Evidence r16

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 4. What Osmani Found Auditing His Own Setup · lines 44–44

> - **A naming trap worth knowing:** Inside a Claude Code session, `/doctor` is the configuration audit; `claude doctor` run in a shell only prints installation diagnostics—explaining why some people report `/doctor` as "just a status check" when they ran the wrong form of the command (*"Auditing quality, not just quantity"*).

### Evidence r17

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 4. What Osmani Found Auditing His Own Setup · lines 46–46

> - **Skills don't dump their full body into every prompt:** An installed skill's name/description load for discovery within a listing budget that defaults to ~1% of the context window; the full body only loads on actual invocation—useful context for reasoning about how much skill bloat really costs per session (*"Auditing quality, not just quantity"*).

### Evidence r18

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 4. What Osmani Found Auditing His Own Setup · lines 48–48

> - **Review memory separately:** Auto-memory can retain stale preferences even after the project's config files are otherwise tidy, so Osmani reviews it via `/memory` as its own separate step, not assuming a `CLAUDE.md`/skill cleanup also cleans memory (*"Auditing quality, not just quantity"*).

### Evidence r19

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 5. A Practical Cadence: Audit, Then Test Removal · lines 53–53

> - **Run `/doctor` every couple of weeks to monthly**, auditing what still holds true in your setup (*"Audit on a cadence, then test removal"*).

### Evidence r20

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 5. A Practical Cadence: Audit, Then Test Removal · lines 55–55

> - **Actually test deletion:** When you have time, instruct the agent to complete a task using *only* the raw model and harness, with no local skills at all, and see whether it's genuinely fine without them—rather than keeping installed skills as a trust crutch because you're unsure the underlying model/harness has gotten good enough to not need them (*"Audit on a cadence, then test removal"*).

### Evidence r21

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 5. A Practical Cadence: Audit, Then Test Removal · lines 57–57

> - **Keep auditing quality and security, not just count:** Use tools like Anthropic's Skill Creator (which now includes evals/benchmark mode) and community `SKILL.md` quality/security auditors to check descriptions, triggers, steps, and examples are actually clear—hygiene is an ongoing practice, not a one-time cleanup (*"Audit on a cadence, then test removal"*).

### Evidence r23

[[AI Engineer - Raw/Audit Your Agent Files — Addy Osmani|Source note]] · 5. A Practical Cadence: Audit, Then Test Removal · lines 62–62

> This article directly covers Addy Osmani's research-backed case for periodically auditing and pruning `CLAUDE.md`/`AGENTS.md` files, skills, and agent memory—citing studies on configuration bloat, personalized vs. generic skills, and whether context files improve correctness—plus his own practical cadence (`/doctor` runs, memory review, and testing whether skills can simply be removed).

### Evidence s01

[[AI Engineer - Structured/Audit Your Agent Files — Addy Osmani|Source note]] · Overview · lines 13–13

> Osmani's thesis, stated as a TL;DR: a coding agent's configuration (`CLAUDE.md`, `AGENTS.md`, skills, hooks, memory) **has a half-life**. Models improve, harnesses gain new capabilities, codebases change—but the instructions written for an older, weaker setup stay behind, accumulating as bloat that raises token cost and can actively make the agent worse. Drawing on several recent empirical studies plus his own audit of his personal setup, he argues for treating agent configuration like code: periodically audited, pruned, and justified rather than endlessly appended to.

<!-- kg-data
{
  "id": "osmani-audit-agent-files",
  "raw": "Audit Your Agent Files — Addy Osmani.md",
  "title": "Audit Your Agent Files",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/audit-your-agent-files/",
  "published": "2026-08-27",
  "entities": {
    "osmani-agent-file-audit-article": [
      "Audit Your Agent Files",
      "artifact",
      "Osmani's guidance on revisiting agent configuration, context files, skills, and memory as foundations change."
    ],
    "agent-configuration-decay": [
      "Agent configuration decay",
      "problem",
      "Instructions lose their marginal value as the model, harness and repository evolve."
    ],
    "instruction-accumulation-loop": [
      "Accumulating instructions after every error",
      "process",
      "Each agent mistake prompts another rule, increasing context overhead and reducing adherence."
    ],
    "agent-config-repository-study": [
      "Agent configuration repository study",
      "experiment",
      "June study cited by Osmani on leakage and bloat in 100 popular repositories."
    ],
    "anthropic-prompt-pruning-case": [
      "Anthropic Claude Code prompt pruning observation",
      "experiment",
      "Internal check of shortening the system prompt on Claude 5-generation models."
    ],
    "personal-agent-skill-study": [
      "Personal and shared skills comparison",
      "experiment",
      "Simulated developer study comparing personal, borrowed and aggregate skills for Claude Code or Codex."
    ],
    "agent-context-file-correctness-study": [
      "Repository context file correctness study",
      "experiment",
      "Test of whether repository instructions improve accuracy and affect tool behavior."
    ],
    "agent-code-prose-behavior-study": [
      "Code and prose behavior comprehension comparison",
      "experiment",
      "Comparison of answering behavioral questions from summaries versus source code."
    ],
    "claude-in-session-doctor": [
      "Claude Code in-session /doctor audit",
      "implementation",
      "Session command that surfaces unused context, long instructions and slow hooks."
    ],
    "claude-shell-doctor": [
      "Claude Code shell installation diagnostics",
      "implementation",
      "Shell command identified for installation diagnostics."
    ],
    "claude-memory-inspection": [
      "Claude Code /memory inspection",
      "implementation",
      "Command used to inspect separately persisted memory and stale preferences."
    ],
    "anthropic-skill-creator": [
      "Anthropic Skill Creator",
      "implementation",
      "Skill-authoring tool reported to include evaluation mode."
    ],
    "audit-agent-config-cycle": [
      "Agent configuration review cycle",
      "process",
      "Inventory instructions, review separate memory, test alternatives without stale instructions and decide durable enforcement."
    ],
    "audit-agent-files-inventory": [
      "Inventory project context and skills",
      "step",
      "Read configuration diagnostics and inspect instruction relevance, thresholds and overlap."
    ],
    "audit-agent-files-memory": [
      "Review retained memory separately",
      "step",
      "Inspect persistent preferences for instructions already stale or removed elsewhere."
    ],
    "audit-agent-files-test-removal": [
      "Test task behavior without local skills",
      "step",
      "Compare to the underlying model and harness with the local skill disabled."
    ],
    "audit-agent-files-apply-result": [
      "Keep valuable context and enforce invariants",
      "step",
      "Retain configuration with evidence of value, archive obsolete guidance and make invariants executable."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "osmani-agent-file-audit-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "osmani-agent-file-audit-article",
      "warns_about",
      "agent-configuration-decay",
      "description",
      [
        "r03",
        "r04",
        "r07",
        "r23",
        "s01"
      ]
    ],
    [
      "instruction-accumulation-loop",
      "contributes_to",
      "agent-configuration-decay",
      "description",
      [
        "r04",
        "r07"
      ],
      {
        "cycle": "Failure → new rule → higher context volume → declining compliance → another rule."
      }
    ],
    [
      "agent-configuration-decay",
      "contributes_to",
      "agent-context-cost",
      "description",
      [
        "r03",
        "r04",
        "r05"
      ]
    ],
    [
      "osmani-agent-file-audit-article",
      "uses",
      "agent-config-repository-study",
      "reported",
      [
        "r05"
      ],
      {
        "scope": "Context files frequently exceeded the cited approximate 200-line guidance."
      }
    ],
    [
      "osmani-agent-file-audit-article",
      "uses",
      "anthropic-prompt-pruning-case",
      "reported",
      [
        "r06"
      ],
      {
        "result": "Internal coding evaluations showed no measured loss; evaluations were not public and applied to a model generation."
      }
    ],
    [
      "audit-agent-files-apply-result",
      "uses",
      "agent-quality-gate",
      "recommendation",
      [
        "r06"
      ],
      {
        "scope": "Permanent invariants should be executable in tests, hooks, or permissions."
      }
    ],
    [
      "osmani-agent-file-audit-article",
      "uses",
      "personal-agent-skill-study",
      "reported",
      [
        "r08",
        "r09",
        "r10"
      ],
      {
        "outcome": "Borrowed and actor-specific skills performed similarly, aggregate more broadly helpful, repeated task preferences could help.",
        "limitation": "LLM-based developer simulator."
      }
    ],
    [
      "agent-skill",
      "addresses",
      "agent-intent-debt",
      "recommendation",
      [
        "r10"
      ],
      {
        "scope": "Begin with reusable defaults and encode recurring individual or organization-wide requirements."
      }
    ],
    [
      "osmani-agent-file-audit-article",
      "uses",
      "agent-context-file-correctness-study",
      "reported",
      [
        "r11",
        "r12"
      ],
      {
        "outcome": "No clear correctness difference. One context file guided targeted tests instead of a slow full suite."
      }
    ],
    [
      "repository-agent-rules",
      "uses",
      "repository-context",
      "recommendation",
      [
        "r12",
        "r13"
      ],
      {
        "scope": "Document expensive commands, generated paths, boundaries, and rules agents cannot infer."
      }
    ],
    [
      "osmani-agent-file-audit-article",
      "uses",
      "agent-code-prose-behavior-study",
      "reported",
      [
        "r13"
      ],
      {
        "scope": "Preserve links to actual code for exact behavior."
      }
    ],
    [
      "addy-osmani",
      "uses",
      "claude-in-session-doctor",
      "reported",
      [
        "r14",
        "r16",
        "r19"
      ],
      {
        "example": "Forgotten overlapping anti-slop skills.",
        "cadence": "Every couple of weeks to monthly."
      }
    ],
    [
      "claude-code",
      "exposes",
      "claude-shell-doctor",
      "reported",
      [
        "r16"
      ]
    ],
    [
      "agent-skill-progressive-disclosure",
      "uses",
      "skill-metadata-load",
      "description",
      [
        "r17"
      ],
      {
        "scope": "Claude Code lists metadata early and loads full content on invocation."
      }
    ],
    [
      "audit-agent-files-memory",
      "invokes",
      "claude-memory-inspection",
      "recommendation",
      [
        "r18"
      ]
    ],
    [
      "osmani-agent-file-audit-article",
      "proposes",
      "audit-agent-config-cycle",
      "recommendation",
      [
        "r15",
        "r19",
        "r20",
        "r21",
        "r23"
      ]
    ],
    [
      "audit-agent-files-inventory",
      "invokes",
      "claude-in-session-doctor",
      "recommendation",
      [
        "r14",
        "r19"
      ]
    ],
    [
      "audit-agent-files-test-removal",
      "applies",
      "two-arm-skill-evaluation",
      "recommendation",
      [
        "r20"
      ],
      {
        "scope": "Run the task using the raw model and harness as the comparison arm."
      }
    ],
    [
      "audit-agent-files-apply-result",
      "uses",
      "anthropic-skill-creator",
      "recommendation",
      [
        "r21"
      ],
      {
        "scope": "Use benchmark and quality checks on descriptions, triggers, steps and examples."
      }
    ],
    [
      "audit-agent-config-cycle",
      "has_step",
      "audit-agent-files-inventory",
      "recommendation",
      [
        "r14",
        "r18",
        "r19",
        "r20",
        "r21"
      ]
    ],
    [
      "audit-agent-config-cycle",
      "has_step",
      "audit-agent-files-memory",
      "recommendation",
      [
        "r14",
        "r18",
        "r19",
        "r20",
        "r21"
      ]
    ],
    [
      "audit-agent-config-cycle",
      "has_step",
      "audit-agent-files-test-removal",
      "recommendation",
      [
        "r14",
        "r18",
        "r19",
        "r20",
        "r21"
      ]
    ],
    [
      "audit-agent-config-cycle",
      "has_step",
      "audit-agent-files-apply-result",
      "recommendation",
      [
        "r14",
        "r18",
        "r19",
        "r20",
        "r21"
      ]
    ],
    [
      "audit-agent-files-inventory",
      "precedes",
      "audit-agent-files-test-removal",
      "recommendation",
      [
        "r19",
        "r20"
      ],
      {
        "workflow": "audit-agent-config-cycle"
      }
    ],
    [
      "audit-agent-files-memory",
      "precedes",
      "audit-agent-files-apply-result",
      "recommendation",
      [
        "r18",
        "r21"
      ],
      {
        "workflow": "audit-agent-config-cycle"
      }
    ],
    [
      "audit-agent-files-test-removal",
      "precedes",
      "audit-agent-files-apply-result",
      "recommendation",
      [
        "r20",
        "r21"
      ],
      {
        "workflow": "audit-agent-config-cycle"
      }
    ],
    [
      "agent-config-repository-study",
      "has_value",
      {
        "value": 100,
        "unit": "repositories",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "sample size"
      }
    ],
    [
      "agent-config-repository-study",
      "has_value",
      {
        "value": 62,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "lint-related leakage"
      }
    ],
    [
      "agent-config-repository-study",
      "has_value",
      {
        "value": 42,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "context bloat"
      }
    ],
    [
      "agent-config-repository-study",
      "has_value",
      {
        "value": 35,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "skill leakage"
      }
    ],
    [
      "anthropic-prompt-pruning-case",
      "has_value",
      {
        "value": 80,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "metric": "system prompt removed",
        "scope": "Claude 5-generation models; internal evals cited by Osmani.",
        "comparison": "more than"
      }
    ],
    [
      "agent-context-file-correctness-study",
      "has_value",
      {
        "value": 288,
        "unit": "runs",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "sessions"
      }
    ],
    [
      "agent-context-file-correctness-study",
      "has_value",
      {
        "value": 17,
        "unit": "tasks",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "real tasks"
      }
    ],
    [
      "agent-code-prose-behavior-study",
      "has_value",
      {
        "value": 4,
        "unit": "correctly answered questions",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "behavior questions",
        "condition": "prose summaries"
      }
    ],
    [
      "agent-code-prose-behavior-study",
      "has_value",
      {
        "value": 27,
        "unit": "correctly answered questions",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "behavior questions",
        "condition": "source code"
      }
    ],
    [
      "agent-code-prose-behavior-study",
      "has_value",
      {
        "value": 45,
        "unit": "questions",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "total behavioral questions"
      }
    ],
    [
      "agent-skill-progressive-disclosure",
      "has_value",
      {
        "value": 1,
        "unit": "percent of context window",
        "datatype": "integer"
      },
      "reported",
      [
        "r17"
      ],
      {
        "metric": "approximate default skill listing budget",
        "scope": "Claude Code discovery metadata at publication.",
        "approximate": true
      }
    ],
    [
      "audit-agent-config-cycle",
      "has_value",
      {
        "value": 250,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "installed before",
        "scope": "A user anecdote cited by Osmani."
      }
    ],
    [
      "audit-agent-config-cycle",
      "has_value",
      {
        "value": 25,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r15"
      ],
      {
        "metric": "installed after",
        "scope": "Same cited anecdote."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "r22": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s02": [
      "navigation",
      "Section labels and topic links."
    ],
    "s03": [
      "navigation",
      "Section labels and topic links."
    ],
    "s04": [
      "navigation",
      "Section labels and topic links."
    ],
    "s05": [
      "navigation",
      "Section labels and topic links."
    ],
    "s06": [
      "navigation",
      "Section labels and topic links."
    ],
    "s07": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "dcfeb2b940f83d6bea415e008d5c799dc578476a742b90ce5b597281c4167789",
  "summary_sha256": "3031b2b71bc39b98364413bd10a8198b8cb3733498159ddbdb34169ad9787ad6"
}
-->
