---
type: kg-source
kg_id: osmani-practical-loop-engineering
document_key: "addyosmani.com/blog/practical-loop-engineering"
raw_sha256: 6d00669eb199e4ff317947d1157eaf15c80367b1e09ec46701cd80a0e7fe7b29
summary_sha256: cced7bec8caa0215adc94f07b8f6f527fa2de1e9beb4ad3fad85b1a434f3115d
source_kind: article
tags: ["kg/source", "source/article", "topic/orchestration", "topic/agent-harnesses", "topic/verification"]
source_url: "https://addyosmani.com/blog/practical-loop-engineering/"
published: "2026-08-14"
---
# Practical Loop Engineering

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Raw note]] · [[AI Engineer - Structured/Practical Loop Engineering — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/practical-loop-engineering/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] · reported · [[#Evidence r02|r02]] ^a-dac156ef6954
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] · recommendation · [[#Evidence r03|r03]] [[#Evidence r29|r29]] [[#Evidence s01|s01]] ^a-472d6c0eef59
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ralph-loop|Ralph loop]] · reported · role = Earlier hand-rolled practice, attributed to Geoff Huntley. · [[#Evidence r04|r04]] ^a-d42060af1b77
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/falsifiable-stop-condition|Falsifiable stop condition]] · recommendation · scope = Fuzzy subjective design or open-ended exploration needs more human judgment. · [[#Evidence r05|r05]] [[#Evidence r24|r24]] ^a-34e3d2076c77
- [[AI Engineer - Knowledge Graph/Graph/Entities/prompt-directed-loop|Prompt-directed agent loop]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · control = Human reviews each response and supplies the next prompt. · [[#Evidence r06|r06]] ^a-14c8489fb2d4
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · [[#Evidence r07|r07]] ^a-ab07dc407391
- [[AI Engineer - Knowledge Graph/Graph/Entities/time-based-agent-loop|Time-based agent loop]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · [[#Evidence r08|r08]] [[#Evidence r12|r12]] ^a-3bc30b4059f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · description · scope = Tier in the Claude Code team's taxonomy. Events or schedules trigger tasks, and a separately controlled routine stays active. · [[#Evidence r09|r09]] ^a-1eda5bb8c033
- [[AI Engineer - Knowledge Graph/Graph/Entities/proactive-agent-loop|Proactive agent loop]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/model-capability-routing|Model capability routing]] · recommendation · scope = Routine work on smaller models and elevated judgment calls on a more capable model. · [[#Evidence r09|r09]] ^a-970a6d01bb4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-loop-command|Claude Code /loop]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/time-based-agent-loop|Time-based agent loop]] · description · environment = Local session. Turning the machine off stops it. Resuming can restore an unexpired loop. · [[#Evidence r08|r08]] [[#Evidence r12|r12]] [[#Evidence r26|r26]] ^a-124977f6da5c
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-schedule-command|Claude Code /schedule]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/time-based-agent-loop|Time-based agent loop]] · description · environment = Cloud. Use for work that outlives the local session. · [[#Evidence r08|r08]] [[#Evidence r26|r26]] ^a-1ec6e778a529
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-goal-evaluator|Claude Code goal evaluator]] · definition · [[#Evidence r07|r07]] [[#Evidence r19|r19]] ^a-78064b8548c2
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-goal-evaluator|Claude Code goal evaluator]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/falsifiable-stop-condition|Falsifiable stop condition]] · definition · evidence = Conversation transcript. · scope = Checks stated conditions. General content quality requires other evidence or judgment. · [[#Evidence r07|r07]] [[#Evidence r11|r11]] [[#Evidence r19|r19]] ^a-137ad9778970
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · reported · [[#Evidence r10|r10]] ^a-385c43317558
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-interact|Interact and capture evidence]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-verification-feedback|Agent verification feedback]] · description · outputs = ['visible state change', 'before and after screenshots'] · [[#Evidence r10|r10]] ^a-296071e7c7fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-performance|Trace browser performance]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · tool = Chrome DevTools MCP · [[#Evidence r10|r10]] ^a-4602bca356d7
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-dashboard-goal-example|Dashboard refactor goal example]] · illustration · [[#Evidence r13|r13]] [[#Evidence r14|r14]] ^a-97651b37b5ae
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-dashboard-goal-example|Dashboard refactor goal example]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/falsifiable-stop-condition|Falsifiable stop condition]] · illustration · evaluator = Lighthouse CLI. · all of = ['score at least 92', 'LCP under 1.8 seconds'] · invariant = Preserve public hook APIs. · attempt rule = Improve at least one metric in each turn. Abort after two turns without improvement. Limit to 10 turns. · [[#Evidence r14|r14]] ^a-b529a8cebe72
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] · recommendation · scope = Delegate clearly bounded documentation or coverage checks, with closer oversight for auth, security and finance. · [[#Evidence r03|r03]] [[#Evidence r16|r16]] [[#Evidence s01|s01]] ^a-8c46c84855ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · recommendation · example = Check the target mobile scenario even when the builder already measured desktop performance. · [[#Evidence r17|r17]] ^a-6c052b6c3d95
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-cognitive-surrender|Cognitive surrender]] · illustration · [[#Evidence r18|r18]] ^a-100700dde722
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-judgment-near-miss|Osmani's competitor-gap delegation near miss]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · description · scope = Assess whether added complexity serves the users. · [[#Evidence r18|r18]] ^a-fda36158e1b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hourly-repo-triage|Osmani's hourly repository triage]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] · reported · [[#Evidence r20|r20]] ^a-0dffac25a911
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hourly-repo-triage|Osmani's hourly repository triage]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-loop-command|Claude Code /loop]] · reported · task = Summarize new issue urgency and reconcile affected issues with active rework. · [[#Evidence r20|r20]] [[#Evidence r23|r23]] ^a-5236b234f41d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] · illustration · [[#Evidence r21|r21]] [[#Evidence r22|r22]] ^a-f8bfefed21a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-find-report|Find matching issue or report]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] · illustration · [[#Evidence r21|r21]] [[#Evidence r22|r22]] ^a-e91655b1b9a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-complete-goal|Complete bounded follow-up]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · illustration · scope = Per-run success can mean local tests pass or all current reports are handled. · [[#Evidence r21|r21]] [[#Evidence r22|r22]] ^a-3d8a0ca5f5a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-auto-mode|Claude Code auto mode]] · illustration · other components = ['verification skills', 'dynamic workflow', 'triage/fix/review subagents'] · [[#Evidence r22|r22]] ^a-63a10250ade7
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hourly-repo-triage|Osmani's hourly repository triage]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/falsifiable-stop-condition|Falsifiable stop condition]] · illustration · case = Use the contribution guidelines to classify an unsupported translation proposal. · [[#Evidence r23|r23]] ^a-f1993ca785a1
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-stagnation|Loop stagnation]] · recommendation · indicator = Repeated command with the same outcome across attempts. · [[#Evidence r25|r25]] [[#Evidence r29|r29]] ^a-5dfdf94c97b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-practical-loops-article|Practical Loop Engineering]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] · recommendation · scope = Start with a regularly repeated manual check. · [[#Evidence r27|r27]] ^a-354aa2e973d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-attempt|Attempt work toward goal]] · description · [[#Evidence r07|r07]] ^a-ad9f7eaaeb79
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] · description · [[#Evidence r07|r07]] ^a-246121522d60
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-finish|Finish goal run]] · description · [[#Evidence r07|r07]] ^a-e74a2558b1d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-attempt|Attempt work toward goal]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · [[#Evidence r07|r07]] ^a-5e7041489f12
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-finish|Finish goal run]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · condition = Success checks pass or the turn limit has been reached. · [[#Evidence r07|r07]] ^a-6ba9182fdb22
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-check-transcript|Evaluate stated completion]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-attempt|Attempt work toward goal]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · condition = Goal remains unmet within the turn budget. · [[#Evidence r07|r07]] ^a-667d956aba6f
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-start|Start development server]] · description · [[#Evidence r10|r10]] ^a-400b10a7920e
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-interact|Interact and capture evidence]] · description · [[#Evidence r10|r10]] ^a-007ad8cb1d85
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-console|Check the browser console]] · description · [[#Evidence r10|r10]] ^a-67e79effedb8
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-performance|Trace browser performance]] · description · [[#Evidence r10|r10]] ^a-6b13ec5d589a
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-start|Start development server]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-interact|Interact and capture evidence]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · [[#Evidence r10|r10]] ^a-6dd3a86279b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-interact|Interact and capture evidence]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-console|Check the browser console]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · [[#Evidence r10|r10]] ^a-a3fbb1811689
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-console|Check the browser console]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-performance|Trace browser performance]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · [[#Evidence r10|r10]] ^a-05dfe0ef9567
- [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-performance|Trace browser performance]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-start|Start development server]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/verify-frontend-change-skill|verify-frontend-change skill]] · condition = Any verification part fails. · [[#Evidence r10|r10]] ^a-f9407d4e8e2d
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-find-report|Find matching issue or report]] · description · [[#Evidence r21|r21]] ^a-c284e8d5d0b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-complete-goal|Complete bounded follow-up]] · description · [[#Evidence r21|r21]] ^a-d68bb93992a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-find-report|Find matching issue or report]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-complete-goal|Complete bounded follow-up]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-goal-composition|Scheduled goal composition]] · condition = The scan finds a matching issue or report. · [[#Evidence r21|r21]] ^a-7ab65af2c65f
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has value** 80000 GitHub stars · reported · metric = repository popularity · comparison = more than · [[#Evidence r20|r20]] ^a-0f5e72fff82b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has value** 80 PRs per day · reported · metric = incoming review load · bound = lower · [[#Evidence r20|r20]] ^a-40f7ca5b4b9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has value** 90 PRs per day · reported · metric = incoming review load · bound = upper · [[#Evidence r20|r20]] ^a-f617bcdc5429
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-hourly-repo-triage|Osmani's hourly repository triage]] **has value** 1 hour · reported · metric = cadence · [[#Evidence r20|r20]] ^a-ae38c82b9328
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-loop-command|Claude Code /loop]] **has value** 7 days · reported · metric = recurring task expiry · scope = From creation in the session-local implementation described. · correction = Osmani corrects the earlier three-day statement. · [[#Evidence r26|r26]] ^a-9bac09277ba4
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-parallel-agent-work|Osmani's parallel agent sessions]] **has value** 5 agents · reported · metric = daily concurrency · bound = lower · [[#Evidence r03|r03]] ^a-cf9bfda6517b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-parallel-agent-work|Osmani's parallel agent sessions]] **has value** 10 agents · reported · metric = daily concurrency · bound = upper · [[#Evidence r03|r03]] ^a-63f51f9e8a39

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category, example's source-section pointer, and article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-dac156ef6954|a-dac156ef6954]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-472d6c0eef59|a-472d6c0eef59]] [[#^a-8c46c84855ad|a-8c46c84855ad]] [[#^a-cf9bfda6517b|a-cf9bfda6517b]] [[#^a-63f51f9e8a39|a-63f51f9e8a39]]
- r04 · Raw 11–11 · 1. From Hand-Rolled Bash Loops to Built-In Primitives · [[#Evidence r04|evidence]] for [[#^a-d42060af1b77|a-d42060af1b77]]
- r05 · Raw 13–13 · 1. From Hand-Rolled Bash Loops to Built-In Primitives · [[#Evidence r05|evidence]] for [[#^a-34e3d2076c77|a-34e3d2076c77]]
- r06 · Raw 18–18 · 2. The Claude Code Team's Four Loop Tiers · [[#Evidence r06|evidence]] for [[#^a-14c8489fb2d4|a-14c8489fb2d4]]
- r07 · Raw 20–20 · 2. The Claude Code Team's Four Loop Tiers · [[#Evidence r07|evidence]] for [[#^a-ab07dc407391|a-ab07dc407391]] [[#^a-78064b8548c2|a-78064b8548c2]] [[#^a-137ad9778970|a-137ad9778970]] [[#^a-ad9f7eaaeb79|a-ad9f7eaaeb79]] [[#^a-246121522d60|a-246121522d60]] [[#^a-e74a2558b1d2|a-e74a2558b1d2]] [[#^a-5e7041489f12|a-5e7041489f12]] [[#^a-6ba9182fdb22|a-6ba9182fdb22]] [[#^a-667d956aba6f|a-667d956aba6f]]
- r08 · Raw 22–22 · 2. The Claude Code Team's Four Loop Tiers · [[#Evidence r08|evidence]] for [[#^a-3bc30b4059f6|a-3bc30b4059f6]] [[#^a-124977f6da5c|a-124977f6da5c]] [[#^a-1ec6e778a529|a-1ec6e778a529]]
- r09 · Raw 24–24 · 2. The Claude Code Team's Four Loop Tiers · [[#Evidence r09|evidence]] for [[#^a-1eda5bb8c033|a-1eda5bb8c033]] [[#^a-970a6d01bb4e|a-970a6d01bb4e]]
- r10 · Raw 26–26 · 2. The Claude Code Team's Four Loop Tiers · [[#Evidence r10|evidence]] for [[#^a-385c43317558|a-385c43317558]] [[#^a-296071e7c7fb|a-296071e7c7fb]] [[#^a-4602bca356d7|a-4602bca356d7]] [[#^a-400b10a7920e|a-400b10a7920e]] [[#^a-007ad8cb1d85|a-007ad8cb1d85]] [[#^a-67e79effedb8|a-67e79effedb8]] [[#^a-6b13ec5d589a|a-6b13ec5d589a]] [[#^a-6dd3a86279b1|a-6dd3a86279b1]] [[#^a-a3fbb1811689|a-a3fbb1811689]] [[#^a-05dfe0ef9567|a-05dfe0ef9567]] [[#^a-f9407d4e8e2d|a-f9407d4e8e2d]]
- r11 · Raw 31–31 · 3. Goal vs. Loop in Practice · [[#Evidence r11|evidence]] for [[#^a-137ad9778970|a-137ad9778970]]
- r12 · Raw 33–33 · 3. Goal vs. Loop in Practice · [[#Evidence r12|evidence]] for [[#^a-3bc30b4059f6|a-3bc30b4059f6]] [[#^a-124977f6da5c|a-124977f6da5c]]
- r13 · Raw 35–35 · 3. Goal vs. Loop in Practice · [[#Evidence r13|evidence]] for [[#^a-97651b37b5ae|a-97651b37b5ae]]
- r14 · Raw 36–42 · 3. Goal vs. Loop in Practice · [[#Evidence r14|evidence]] for [[#^a-97651b37b5ae|a-97651b37b5ae]] [[#^a-b529a8cebe72|a-b529a8cebe72]]
- r15 · Raw 43–43 · 3. Goal vs. Loop in Practice · metadata · Vault category, example's source-section pointer, and article link.
- r16 · Raw 48–48 · 4. What Gets Delegated, and What Gets Watched · [[#Evidence r16|evidence]] for [[#^a-8c46c84855ad|a-8c46c84855ad]]
- r17 · Raw 50–50 · 4. What Gets Delegated, and What Gets Watched · [[#Evidence r17|evidence]] for [[#^a-6c052b6c3d95|a-6c052b6c3d95]]
- r18 · Raw 52–52 · 4. What Gets Delegated, and What Gets Watched · [[#Evidence r18|evidence]] for [[#^a-100700dde722|a-100700dde722]] [[#^a-fda36158e1b8|a-fda36158e1b8]]
- r19 · Raw 54–54 · 4. What Gets Delegated, and What Gets Watched · [[#Evidence r19|evidence]] for [[#^a-78064b8548c2|a-78064b8548c2]] [[#^a-137ad9778970|a-137ad9778970]]
- r20 · Raw 59–59 · 5. His Daily Workflow: Triaging an 80,000-Star Repo · [[#Evidence r20|evidence]] for [[#^a-0dffac25a911|a-0dffac25a911]] [[#^a-5236b234f41d|a-5236b234f41d]] [[#^a-0f5e72fff82b|a-0f5e72fff82b]] [[#^a-40f7ca5b4b9d|a-40f7ca5b4b9d]] [[#^a-f617bcdc5429|a-f617bcdc5429]] [[#^a-ae38c82b9328|a-ae38c82b9328]]
- r21 · Raw 61–61 · 5. His Daily Workflow: Triaging an 80,000-Star Repo · [[#Evidence r21|evidence]] for [[#^a-f8bfefed21a4|a-f8bfefed21a4]] [[#^a-e91655b1b9a8|a-e91655b1b9a8]] [[#^a-3d8a0ca5f5a4|a-3d8a0ca5f5a4]] [[#^a-c284e8d5d0b1|a-c284e8d5d0b1]] [[#^a-d68bb93992a4|a-d68bb93992a4]] [[#^a-7ab65af2c65f|a-7ab65af2c65f]]
- r22 · Raw 63–63 · 5. His Daily Workflow: Triaging an 80,000-Star Repo · [[#Evidence r22|evidence]] for [[#^a-f8bfefed21a4|a-f8bfefed21a4]] [[#^a-e91655b1b9a8|a-e91655b1b9a8]] [[#^a-3d8a0ca5f5a4|a-3d8a0ca5f5a4]] [[#^a-63a10250ade7|a-63a10250ade7]]
- r23 · Raw 65–65 · 5. His Daily Workflow: Triaging an 80,000-Star Repo · [[#Evidence r23|evidence]] for [[#^a-5236b234f41d|a-5236b234f41d]] [[#^a-f1993ca785a1|a-f1993ca785a1]]
- r24 · Raw 70–70 · 6. Where Loop Engineering Doesn't Fit · [[#Evidence r24|evidence]] for [[#^a-34e3d2076c77|a-34e3d2076c77]]
- r25 · Raw 75–75 · 7. Practical Fine Print · [[#Evidence r25|evidence]] for [[#^a-5dfdf94c97b6|a-5dfdf94c97b6]]
- r26 · Raw 77–77 · 7. Practical Fine Print · [[#Evidence r26|evidence]] for [[#^a-124977f6da5c|a-124977f6da5c]] [[#^a-1ec6e778a529|a-1ec6e778a529]] [[#^a-9bac09277ba4|a-9bac09277ba4]]
- r27 · Raw 79–79 · 7. Practical Fine Print · [[#Evidence r27|evidence]] for [[#^a-354aa2e973d2|a-354aa2e973d2]]
- r28 · Raw 82–82 · 7. Practical Fine Print · metadata · Vault category, example's source-section pointer, and article link.
- r29 · Raw 84–84 · 7. Practical Fine Print · [[#Evidence r29|evidence]] for [[#^a-472d6c0eef59|a-472d6c0eef59]] [[#^a-5dfdf94c97b6|a-5dfdf94c97b6]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-472d6c0eef59|a-472d6c0eef59]] [[#^a-8c46c84855ad|a-8c46c84855ad]]
- s02 · Structured 17–17 · Topics covered · navigation · Section list and topic navigation.
- s03 · Structured 18–18 · Topics covered · navigation · Section list and topic navigation.
- s04 · Structured 19–19 · Topics covered · navigation · Section list and topic navigation.
- s05 · Structured 20–20 · Topics covered · navigation · Section list and topic navigation.
- s06 · Structured 21–21 · Topics covered · navigation · Section list and topic navigation.
- s07 · Structured 22–22 · Topics covered · navigation · Section list and topic navigation.
- s08 · Structured 23–23 · Topics covered · navigation · Section list and topic navigation.
- s09 · Structured 27–27 · Knowledge graph · navigation · Section list and topic navigation.

### Evidence r02

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Practical Loop Engineering** (`[https://addyosmani.com/blog/practical-loop-engineering/](https://addyosmani.com/blog/practical-loop-engineering/)`), written by **Addy Osmani**, published on **2026-08-14** on addyosmani.com (originally on his Substack), focusing on Claude Code, prompting/goal-setting, harnesses/scaffolding, and verification for running autonomous agent loops day to day.

### Evidence r03

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> Osmani runs 5–10 agents in parallel daily, fully delegating tasks with clear stopping conditions while watching more closely over anything sensitive. He grounds this in **loop engineering**—"an autonomous, self-correcting feedback cycle where an AI agent repeatedly acts, tests its results and adjusts its approach until a specific goal is met"—and walks through Claude Code's two core primitives (`/goal` and `/loop`), how the Claude Code team frames four tiers of loops, and his own daily workflow triaging an 80,000-star open-source repo's PR/issue volume with them.

### Evidence r04

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 1. From Hand-Rolled Bash Loops to Built-In Primitives · lines 11–11

> - **Before primitives existed:** Early loop engineering meant hand-rolling your own bash loop—Osmani references the community's experimentation with Geoff Huntley's "Ralph loop" earlier in the year, largely on personal projects where hitting a wall cost little (*"Before the primitives were primitives"*).

### Evidence r05

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 1. From Hand-Rolled Bash Loops to Built-In Primitives · lines 13–13

> - **Nuance remains despite better tooling:** Even with Claude Code/Codex primitives now reliable enough to lean on, an unattended loop with a poorly defined end goal or constraints can still leave you in a bad state—which is why using it on an evergreen, user-less codebase is a very different risk profile than using it on a brownfield bank codebase (*"Before the primitives were primitives"*).

### Evidence r06

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 2. The Claude Code Team's Four Loop Tiers · lines 18–18

> - **The agentic loop (manual, every prompt):** You direct each turn—Claude gathers context, acts, checks its work, repeats if needed, and responds; you then manually review and write the next prompt (*"How the Claude Code team frames loops"*).

### Evidence r07

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 2. The Claude Code Team's Four Loop Tiers · lines 20–20

> - **Goal-based loops (`/goal`):** For tasks where a single turn isn't enough, `/goal` defines what "done" looks like so Claude doesn't self-determine "good enough" and stop early. An evaluator model checks the stated condition each time Claude tries to stop, sending it back until the goal is met or a turn limit is hit—deterministic criteria (test pass counts, score thresholds) work best, e.g. `/goal get the homepage Lighthouse score to 90 or above, stop after 5 tries` (*"How the Claude Code team frames loops"*).

### Evidence r08

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 2. The Claude Code Team's Four Loop Tiers · lines 22–22

> - **Time-based loops (`/loop`):** For recurring work where the task stays fixed but inputs change (e.g., summarizing Slack messages every morning) or work that depends on polling an external system (e.g., checking a PR for new review comments or CI failures) — `/loop 5m check my PR, address review comments, and fix failing CI`. `/loop` runs locally and stops if you turn your machine off; `/schedule` moves the loop to the cloud (*"How the Claude Code team frames loops"*).

### Evidence r09

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 2. The Claude Code Team's Four Loop Tiers · lines 24–24

> - **Proactive loops (top rung):** Triggered by an event or schedule with no human present in real time; each task exits when its own goal is met, while the routine itself runs until manually turned off. Best for recurring streams of well-defined work (bug reports, issue triage, migrations, dependency upgrades), typically routing most of the routine to smaller/faster models and reserving the most capable model for genuine judgment calls (*"How the Claude Code team frames loops"*).

### Evidence r10

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 2. The Claude Code Team's Four Loop Tiers · lines 26–26

> - **A reusable verification skill (quoted in full):** A `verify-frontend-change` skill the Claude Code team ships is designed to move "did this actually work?" checking from a human into the agent's own loop: start the dev server, interact with the change directly (click, confirm state change, screenshot before/after), check the browser console for zero new errors, and run a Chrome DevTools MCP performance trace / Core Web Vitals audit—re-running from step 1 on any failure rather than handing back partially verified work (*"How the Claude Code team frames loops"*).

### Evidence r11

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 3. Goal vs. Loop in Practice · lines 31–31

> - **`/goal` for provably-done work:** Used for a specific piece of work carried to completion against an independent evaluation check—e.g., running through the last 10 GitHub issues, or "make this page load 50% faster." Osmani notes results are mixed; it's inherently experimental, and being more specific about which tooling verifies success helps (*"Goal"*).

### Evidence r12

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 3. Goal vs. Loop in Practice · lines 33–33

> - **`/loop` as a cron-like scheduler:** Best for polling logs, monitoring external state, or any task you find yourself doing on a repeating cadence (*"Loop"*).

### Evidence r13

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 3. Goal vs. Loop in Practice · lines 35–35

> - **Example `/goal` with hard, falsifiable constraints:**

### Evidence r14

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 3. Goal vs. Loop in Practice · lines 36–42

>   ```
>   /goal Refactor the data-fetching layer in Dashboard.tsx until Lighthouse
>   performance score is >= 92 and LCP is under 1.8s as shown by the Lighthouse
>   CLI output. Do not change the public API of any hooks. Each turn must
>   improve at least one reported metric; abort if two consecutive turns show
>   no improvement. Stop after 10 turns.
>   ```

### Evidence r16

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 4. What Gets Delegated, and What Gets Watched · lines 48–48

> - **Risk-tiered delegation:** Safer tasks (write docs for a feature just implemented, double-check test coverage) get more autonomy; anything touching authentication, security, or finance—or anything where even a good spec/stopping condition still leaves meaningful room for error—gets watched closely (*"What I delegate, and what I watch"*).

### Evidence r17

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 4. What Gets Delegated, and What Gets Watched · lines 50–50

> - **The agent that did the work shouldn't grade the work:** One sub-agent drafts the change; a separate one verifies it—since the drafting agent can be confidently wrong about dimensions it wasn't asked to check (his example: an agent confident about performance, but only measured on desktop, while the actual concern was mobile) (*"What I delegate, and what I watch"*).

### Evidence r18

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 4. What Gets Delegated, and What Gets Watched · lines 52–52

> - **A personal near-miss on delegating judgment, not just the task:** Osmani asked an agent to research competitor gaps and draft local (unpushed) PRs addressing them. He read the research but not the implementations closely enough, and nearly pushed changes that would have added real complexity for users for comparatively little gain. His lesson: you can delegate the *task* without meaning to delegate the *taste and judgment* behind evaluating it—you still have to check the result against your own bar (*"What I delegate, and what I watch"*).

### Evidence r19

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 4. What Gets Delegated, and What Gets Watched · lines 54–54

> - **What the `/goal` evaluator actually checks:** It is not a quality judge—it only examines the conversation transcript to verify whether the hard, stated rules were met, nothing about whether the content is actually good (*"What I delegate, and what I watch"*).

### Evidence r20

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 5. His Daily Workflow: Triaging an 80,000-Star Repo · lines 59–59

> - **The problem `/loop` solved:** His open-source **Agent Skills** repo (80,000+ stars) was generating 80–90 PRs/day needing review. A simple hourly loop now handles first-pass triage: `/loop every 1h "Check the GitHub repository for any new open issues. Provide a bulleted summary of their urgency."` (*"The workflow I run every day"*).

### Evidence r21

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 5. His Daily Workflow: Triaging an 80,000-Star Repo · lines 61–61

> - **Composing `/loop` + `/goal`:** Scheduling the check and solving the problem can be chained: `/loop every 24h "Check GitHub for issues labeled 'bug'. If one exists, use /goal to implement a fix until all local tests pass and push the branch."`—though `/goal` has real limits on how much can be crammed into one invocation (*"Combining loops and goals"*).

### Evidence r22

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 5. His Daily Workflow: Triaging an 80,000-Star Repo · lines 63–63

> - **Where this is heading—composed primitives:** The Claude Code team's own example chains `/schedule` (hourly check for new feedback reports), `/goal` (don't stop until every report this run is triaged/actioned/responded to), skills (documenting how to verify), dynamic workflows (orchestrating triage/fix/review sub-agents, e.g. exploring three solutions in parallel worktrees with an adversarial judge), and auto mode (so the routine runs without stopping for permission) (*"How the Claude Code team frames loops"*).

### Evidence r23

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 5. His Daily Workflow: Triaging an 80,000-Star Repo · lines 65–65

> - **Concrete triage payoff:** Combining loops and goals lets Osmani stay on top of incoming PRs/issues daily and cross-reference them against active rework (e.g., ensuring issues touching a part of the system he's redoing get closed as part of that rework, without stepping on other contributors). A good stopping condition example: auto-closing PRs/issues that violate a known contribution-guideline boundary (e.g., the project doesn't accept translation contributions because the maintainers can't maintain every language) (*"What the triage system actually does"*).

### Evidence r24

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 6. Where Loop Engineering Doesn't Fit · lines 70–70

> - **Loops need a falsifiable "done":** If you can't clearly define what done/good means, loop engineering is probably the wrong pattern. A vague goal like "keep going until this UI design is good" fails immediately—good to whom, evaluated how? Tasks needing human taste, subjective design judgment, or open-ended creative exploration aren't a good fit; tasks with a clear goal are (*"What loops don't buy you"*).

### Evidence r25

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 7. Practical Fine Print · lines 75–75

> - **Spinning in place:** A classic sign a loop is stuck is the same command being retried with no change in result—if the third attempt looks identical to the second, it's probably time to stop (*"The fine print"*).

### Evidence r26

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 7. Practical Fine Print · lines 77–77

> - **Loop lifetime and scoping:** Recurring loops expire **seven days** after creation (Osmani notes he'd previously been telling people three days—corrected here). Loops are session-scoped and stop when a new conversation starts, though resuming a session with `--resume`/`--continue` restores any recurring task still inside its 7-day window. Anything that needs to outlive a session should run via `/schedule` in the cloud instead (*"The fine print"*).

### Evidence r27

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 7. Practical Fine Print · lines 79–79

> - **Finding your first loop:** His closing heuristic—whatever check you already run by hand every morning is your first candidate loop. For him, that was the pull request pile (*"The fine print"*).

### Evidence r29

[[AI Engineer - Raw/Practical Loop Engineering — Addy Osmani|Source note]] · 7. Practical Fine Print · lines 84–84

> This article directly covers Addy Osmani's hands-on use of Claude Code's `/goal` and `/loop` primitives—the Claude Code team's four-tier loop framework, a reusable frontend-verification skill, his daily 5–10 parallel agent workflow, a near-miss on delegating judgment along with the task, and the practical limits (falsifiable goals, 7-day loop expiry, stuck-loop detection) of running autonomous agent loops in production.

### Evidence s01

[[AI Engineer - Structured/Practical Loop Engineering — Addy Osmani|Source note]] · Overview · lines 13–13

> Osmani runs 5–10 agents in parallel daily, fully delegating tasks with clear stopping conditions while watching more closely over anything sensitive. He grounds this in **loop engineering**—"an autonomous, self-correcting feedback cycle where an AI agent repeatedly acts, tests its results and adjusts its approach until a specific goal is met"—and walks through Claude Code's two core primitives (`/goal` and `/loop`), how the Claude Code team frames four tiers of loops, and his own daily workflow triaging an 80,000-star open-source repo's PR/issue volume with them.

<!-- kg-data
{
  "id": "osmani-practical-loop-engineering",
  "raw": "Practical Loop Engineering — Addy Osmani.md",
  "title": "Practical Loop Engineering",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/practical-loop-engineering/",
  "published": "2026-08-14",
  "entities": {
    "osmani-practical-loops-article": [
      "Practical Loop Engineering",
      "artifact",
      "Osmani's account of running goal-based, time-based, and proactive loops."
    ],
    "ralph-loop": [
      "Ralph loop",
      "method",
      "Community hand-rolled shell loop approach credited to Geoff Huntley."
    ],
    "prompt-directed-loop": [
      "Prompt-directed agent loop",
      "process",
      "Agent iterates within each prompt and the person reviews before issuing another prompt."
    ],
    "time-based-agent-loop": [
      "Time-based agent loop",
      "process",
      "A recurring interval triggers work on changing inputs or polls an external state."
    ],
    "claude-schedule-command": [
      "Claude Code /schedule",
      "implementation",
      "Cloud scheduler that allows a recurring Claude Code task to outlive a local session."
    ],
    "claude-goal-evaluator": [
      "Claude Code goal evaluator",
      "agent",
      "Independent check of a written goal against the conversation transcript."
    ],
    "falsifiable-stop-condition": [
      "Falsifiable stop condition",
      "rule",
      "Criterion with evidence that can show whether a loop should stop."
    ],
    "goal-attempt": [
      "Attempt work toward goal",
      "step",
      "Perform another iteration toward stated objective under its constraints."
    ],
    "goal-check-transcript": [
      "Evaluate stated completion",
      "step",
      "Check the transcript against the explicit rules before allowing the task to stop."
    ],
    "goal-finish": [
      "Finish goal run",
      "step",
      "Stop success or stop on the attempt limit."
    ],
    "verify-frontend-change-skill": [
      "verify-frontend-change skill",
      "implementation",
      "Claude Code team's skill for directly testing a frontend change in a browser and re-running verification when needed."
    ],
    "verify-frontend-start": [
      "Start development server",
      "step",
      "Start the server that can exercise the change."
    ],
    "verify-frontend-interact": [
      "Interact and capture evidence",
      "step",
      "Exercise the actual UI behavior and record before and after state."
    ],
    "verify-frontend-console": [
      "Check the browser console",
      "step",
      "Look for new runtime errors."
    ],
    "verify-frontend-performance": [
      "Trace browser performance",
      "step",
      "Collect performance evidence such as Core Web Vitals."
    ],
    "osmani-dashboard-goal-example": [
      "Dashboard refactor goal example",
      "artifact",
      "Example goal with performance thresholds, API invariants, improvement checks, and attempt limits."
    ],
    "osmani-agent-skills-repo": [
      "Osmani's Agent Skills repository",
      "artifact",
      "Public repository whose incoming issues and PRs motivated the recurring triage examples."
    ],
    "osmani-hourly-repo-triage": [
      "Osmani's hourly repository triage",
      "process",
      "Recurring task to read new issues and summarize their urgency."
    ],
    "scheduled-goal-composition": [
      "Scheduled goal composition",
      "process",
      "Trigger a recurring discovery task and start a bounded goal-based run when work exists."
    ],
    "scheduled-find-report": [
      "Find matching issue or report",
      "step",
      "Poll on a schedule for work matching the routing rules."
    ],
    "scheduled-complete-goal": [
      "Complete bounded follow-up",
      "step",
      "Use explicit criteria on a matching issue or feedback batch."
    ],
    "osmani-judgment-near-miss": [
      "Osmani's competitor-gap delegation near miss",
      "event",
      "An agent researched competitors and drafted changes whose added complexity nearly went unreviewed."
    ],
    "loop-stagnation": [
      "Loop stagnation",
      "problem",
      "Repeated attempts produce the same outcome with no improvement."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "osmani-practical-loops-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "osmani-practical-loops-article",
      "proposes",
      "loop-engineering",
      "recommendation",
      [
        "r03",
        "r29",
        "s01"
      ]
    ],
    [
      "osmani-practical-loops-article",
      "uses",
      "ralph-loop",
      "reported",
      [
        "r04"
      ],
      {
        "role": "Earlier hand-rolled practice, attributed to Geoff Huntley."
      }
    ],
    [
      "agent-execution-loop",
      "requires",
      "falsifiable-stop-condition",
      "recommendation",
      [
        "r05",
        "r24"
      ],
      {
        "scope": "Fuzzy subjective design or open-ended exploration needs more human judgment."
      }
    ],
    [
      "prompt-directed-loop",
      "subtype_of",
      "agent-execution-loop",
      "definition",
      [
        "r06"
      ],
      {
        "control": "Human reviews each response and supplies the next prompt."
      }
    ],
    [
      "goal-based-agent-loop",
      "subtype_of",
      "agent-execution-loop",
      "definition",
      [
        "r07"
      ]
    ],
    [
      "time-based-agent-loop",
      "subtype_of",
      "agent-execution-loop",
      "definition",
      [
        "r08",
        "r12"
      ]
    ],
    [
      "proactive-agent-loop",
      "subtype_of",
      "agent-execution-loop",
      "description",
      [
        "r09"
      ],
      {
        "scope": "Tier in the Claude Code team's taxonomy. Events or schedules trigger tasks, and a separately controlled routine stays active."
      }
    ],
    [
      "proactive-agent-loop",
      "applies",
      "model-capability-routing",
      "recommendation",
      [
        "r09"
      ],
      {
        "scope": "Routine work on smaller models and elevated judgment calls on a more capable model."
      }
    ],
    [
      "claude-loop-command",
      "implements",
      "time-based-agent-loop",
      "description",
      [
        "r08",
        "r12",
        "r26"
      ],
      {
        "environment": "Local session. Turning the machine off stops it. Resuming can restore an unexpired loop."
      }
    ],
    [
      "claude-schedule-command",
      "implements",
      "time-based-agent-loop",
      "description",
      [
        "r08",
        "r26"
      ],
      {
        "environment": "Cloud. Use for work that outlives the local session."
      }
    ],
    [
      "goal-check-transcript",
      "invokes",
      "claude-goal-evaluator",
      "definition",
      [
        "r07",
        "r19"
      ]
    ],
    [
      "claude-goal-evaluator",
      "validates",
      "falsifiable-stop-condition",
      "definition",
      [
        "r07",
        "r11",
        "r19"
      ],
      {
        "evidence": "Conversation transcript.",
        "scope": "Checks stated conditions. General content quality requires other evidence or judgment."
      }
    ],
    [
      "osmani-practical-loops-article",
      "uses",
      "verify-frontend-change-skill",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "verify-frontend-interact",
      "produces",
      "agent-verification-feedback",
      "description",
      [
        "r10"
      ],
      {
        "outputs": [
          "visible state change",
          "before and after screenshots"
        ]
      }
    ],
    [
      "verify-frontend-performance",
      "uses",
      "model-context-protocol",
      "description",
      [
        "r10"
      ],
      {
        "tool": "Chrome DevTools MCP"
      }
    ],
    [
      "osmani-practical-loops-article",
      "uses",
      "osmani-dashboard-goal-example",
      "illustration",
      [
        "r13",
        "r14"
      ]
    ],
    [
      "osmani-dashboard-goal-example",
      "applies",
      "falsifiable-stop-condition",
      "illustration",
      [
        "r14"
      ],
      {
        "evaluator": "Lighthouse CLI.",
        "all_of": [
          "score at least 92",
          "LCP under 1.8 seconds"
        ],
        "invariant": "Preserve public hook APIs.",
        "attempt_rule": "Improve at least one metric in each turn. Abort after two turns without improvement. Limit to 10 turns."
      }
    ],
    [
      "osmani-practical-loops-article",
      "proposes",
      "risk-tiered-review",
      "recommendation",
      [
        "r03",
        "r16",
        "s01"
      ],
      {
        "scope": "Delegate clearly bounded documentation or coverage checks, with closer oversight for auth, security and finance."
      }
    ],
    [
      "osmani-practical-loops-article",
      "proposes",
      "worker-verifier-separation",
      "recommendation",
      [
        "r17"
      ],
      {
        "example": "Check the target mobile scenario even when the builder already measured desktop performance."
      }
    ],
    [
      "osmani-practical-loops-article",
      "warns_about",
      "agent-cognitive-surrender",
      "illustration",
      [
        "r18"
      ]
    ],
    [
      "osmani-judgment-near-miss",
      "requires",
      "human-engineering-judgment",
      "description",
      [
        "r18"
      ],
      {
        "scope": "Assess whether added complexity serves the users."
      }
    ],
    [
      "osmani-hourly-repo-triage",
      "uses",
      "osmani-agent-skills-repo",
      "reported",
      [
        "r20"
      ]
    ],
    [
      "osmani-hourly-repo-triage",
      "uses",
      "claude-loop-command",
      "reported",
      [
        "r20",
        "r23"
      ],
      {
        "task": "Summarize new issue urgency and reconcile affected issues with active rework."
      }
    ],
    [
      "osmani-practical-loops-article",
      "proposes",
      "scheduled-goal-composition",
      "illustration",
      [
        "r21",
        "r22"
      ]
    ],
    [
      "scheduled-find-report",
      "applies",
      "scheduled-agent-automation",
      "illustration",
      [
        "r21",
        "r22"
      ]
    ],
    [
      "scheduled-complete-goal",
      "invokes",
      "goal-based-agent-loop",
      "illustration",
      [
        "r21",
        "r22"
      ],
      {
        "scope": "Per-run success can mean local tests pass or all current reports are handled."
      }
    ],
    [
      "scheduled-goal-composition",
      "uses",
      "claude-auto-mode",
      "illustration",
      [
        "r22"
      ],
      {
        "other_components": [
          "verification skills",
          "dynamic workflow",
          "triage/fix/review subagents"
        ]
      }
    ],
    [
      "osmani-hourly-repo-triage",
      "uses",
      "falsifiable-stop-condition",
      "illustration",
      [
        "r23"
      ],
      {
        "case": "Use the contribution guidelines to classify an unsupported translation proposal."
      }
    ],
    [
      "osmani-practical-loops-article",
      "warns_about",
      "loop-stagnation",
      "recommendation",
      [
        "r25",
        "r29"
      ],
      {
        "indicator": "Repeated command with the same outcome across attempts."
      }
    ],
    [
      "osmani-practical-loops-article",
      "proposes",
      "scheduled-agent-automation",
      "recommendation",
      [
        "r27"
      ],
      {
        "scope": "Start with a regularly repeated manual check."
      }
    ],
    [
      "goal-based-agent-loop",
      "has_step",
      "goal-attempt",
      "description",
      [
        "r07"
      ]
    ],
    [
      "goal-based-agent-loop",
      "has_step",
      "goal-check-transcript",
      "description",
      [
        "r07"
      ]
    ],
    [
      "goal-based-agent-loop",
      "has_step",
      "goal-finish",
      "description",
      [
        "r07"
      ]
    ],
    [
      "goal-attempt",
      "precedes",
      "goal-check-transcript",
      "description",
      [
        "r07"
      ],
      {
        "workflow": "goal-based-agent-loop"
      }
    ],
    [
      "goal-check-transcript",
      "branches_to",
      "goal-finish",
      "description",
      [
        "r07"
      ],
      {
        "workflow": "goal-based-agent-loop",
        "condition": "Success checks pass or the turn limit has been reached."
      }
    ],
    [
      "goal-check-transcript",
      "repeats",
      "goal-attempt",
      "description",
      [
        "r07"
      ],
      {
        "workflow": "goal-based-agent-loop",
        "condition": "Goal remains unmet within the turn budget."
      }
    ],
    [
      "verify-frontend-change-skill",
      "has_step",
      "verify-frontend-start",
      "description",
      [
        "r10"
      ]
    ],
    [
      "verify-frontend-change-skill",
      "has_step",
      "verify-frontend-interact",
      "description",
      [
        "r10"
      ]
    ],
    [
      "verify-frontend-change-skill",
      "has_step",
      "verify-frontend-console",
      "description",
      [
        "r10"
      ]
    ],
    [
      "verify-frontend-change-skill",
      "has_step",
      "verify-frontend-performance",
      "description",
      [
        "r10"
      ]
    ],
    [
      "verify-frontend-start",
      "precedes",
      "verify-frontend-interact",
      "description",
      [
        "r10"
      ],
      {
        "workflow": "verify-frontend-change-skill"
      }
    ],
    [
      "verify-frontend-interact",
      "precedes",
      "verify-frontend-console",
      "description",
      [
        "r10"
      ],
      {
        "workflow": "verify-frontend-change-skill"
      }
    ],
    [
      "verify-frontend-console",
      "precedes",
      "verify-frontend-performance",
      "description",
      [
        "r10"
      ],
      {
        "workflow": "verify-frontend-change-skill"
      }
    ],
    [
      "verify-frontend-performance",
      "repeats",
      "verify-frontend-start",
      "description",
      [
        "r10"
      ],
      {
        "workflow": "verify-frontend-change-skill",
        "condition": "Any verification part fails."
      }
    ],
    [
      "scheduled-goal-composition",
      "has_step",
      "scheduled-find-report",
      "description",
      [
        "r21"
      ]
    ],
    [
      "scheduled-goal-composition",
      "has_step",
      "scheduled-complete-goal",
      "description",
      [
        "r21"
      ]
    ],
    [
      "scheduled-find-report",
      "branches_to",
      "scheduled-complete-goal",
      "description",
      [
        "r21"
      ],
      {
        "workflow": "scheduled-goal-composition",
        "condition": "The scan finds a matching issue or report."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "has_value",
      {
        "value": 80000,
        "unit": "GitHub stars",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "repository popularity",
        "comparison": "more than"
      }
    ],
    [
      "osmani-agent-skills-repo",
      "has_value",
      {
        "value": 80,
        "unit": "PRs per day",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "incoming review load",
        "bound": "lower"
      }
    ],
    [
      "osmani-agent-skills-repo",
      "has_value",
      {
        "value": 90,
        "unit": "PRs per day",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "incoming review load",
        "bound": "upper"
      }
    ],
    [
      "osmani-hourly-repo-triage",
      "has_value",
      {
        "value": 1,
        "unit": "hour",
        "datatype": "integer"
      },
      "reported",
      [
        "r20"
      ],
      {
        "metric": "cadence"
      }
    ],
    [
      "claude-loop-command",
      "has_value",
      {
        "value": 7,
        "unit": "days",
        "datatype": "integer"
      },
      "reported",
      [
        "r26"
      ],
      {
        "metric": "recurring task expiry",
        "scope": "From creation in the session-local implementation described.",
        "correction": "Osmani corrects the earlier three-day statement."
      }
    ],
    [
      "osmani-parallel-agent-work",
      "has_value",
      {
        "value": 5,
        "unit": "agents",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "metric": "daily concurrency",
        "bound": "lower"
      }
    ],
    [
      "osmani-parallel-agent-work",
      "has_value",
      {
        "value": 10,
        "unit": "agents",
        "datatype": "integer"
      },
      "reported",
      [
        "r03"
      ],
      {
        "metric": "daily concurrency",
        "bound": "upper"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category, example's source-section pointer, and article link."
    ],
    "r15": [
      "metadata",
      "Vault category, example's source-section pointer, and article link."
    ],
    "r28": [
      "metadata",
      "Vault category, example's source-section pointer, and article link."
    ],
    "s02": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s03": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s04": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s05": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s06": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s07": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s08": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s09": [
      "navigation",
      "Section list and topic navigation."
    ]
  },
  "raw_sha256": "6d00669eb199e4ff317947d1157eaf15c80367b1e09ec46701cd80a0e7fe7b29",
  "summary_sha256": "cced7bec8caa0215adc94f07b8f6f527fa2de1e9beb4ad3fad85b1a434f3115d"
}
-->
