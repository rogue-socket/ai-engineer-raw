---
type: kg-source
kg_id: osmani-loop-engineering
document_key: "addyosmani.com/blog/loop-engineering"
raw_sha256: cbf248029e027b2dc43c422248a73e255ced45bb28f086360e6b1ec668721139
summary_sha256: bdd4c69b32bde9c0264e17729374028c0d69ea2730b3790d30ceee263c0002fb
source_kind: article
tags: ["kg/source", "source/article", "topic/orchestration", "topic/agent-harnesses", "topic/software-factories"]
source_url: "https://addyosmani.com/blog/loop-engineering/"
published: "2026-06-07"
---
# Loop Engineering

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Raw note]] · [[AI Engineer - Structured/Loop Engineering — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/loop-engineering/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering-article|Loop Engineering]] · reported · [[#Evidence r02|r02]] ^a-5827f241567d
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering-article|Loop Engineering]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] · proposal · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r29|r29]] [[#Evidence s01|s01]] ^a-01963228c35c
- [[AI Engineer - Knowledge Graph/Graph/Entities/peter-steinberger|Peter Steinberger]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] · reported · scope = Credited by Osmani for the system-that-prompts framing. · [[#Evidence r03|r03]] ^a-ac9b487192d3
- [[AI Engineer - Knowledge Graph/Graph/Entities/boris-cherny|Boris Cherny]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] · reported · scope = Describes designing loops to prompt Claude. · [[#Evidence r03|r03]] ^a-0c3929aadd64
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] · definition · [[#Evidence r04|r04]] ^a-401452c493de
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-execution-loop|Agent execution loop]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · definition · [[#Evidence r04|r04]] ^a-1cdc8b2fb24a
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] · definition · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence r12|r12]] ^a-c1c89c7cfc9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · definition · [[#Evidence r07|r07]] ^a-f464891e6680
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · definition · [[#Evidence r08|r08]] ^a-b298789fc748
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-plugin-package|Agent plugin package]] · definition · [[#Evidence r09|r09]] ^a-4aa44b3c2d06
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · definition · [[#Evidence r10|r10]] [[#Evidence r20|r20]] [[#Evidence r21|r21]] ^a-3366ae895b8b
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-state-artifact|External loop state]] · definition · forms = ['Markdown note', 'Linear board'] · [[#Evidence r11|r11]] ^a-c000ce2b711b
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · scope = Built-in worktree per thread as described. · [[#Evidence r07|r07]] ^a-bdcfe7de2474
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code|Claude Code]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · scope = Git command, launch flag, or subagent setting. · [[#Evidence r07|r07]] ^a-d33eed87e780
- [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/same-checkout-conflict|Same-checkout write collision]] · description · scope = Checkout writes are isolated. Changes can still conflict at merge. · [[#Evidence r14|r14]] ^a-ce7b39419b19
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **has constraint** [[AI Engineer - Knowledge Graph/Graph/Entities/review-capacity|Human review capacity]] · description · [[#Evidence r15|r15]] ^a-3c42717075d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-goal-command|Claude Code /goal]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · description · [[#Evidence r06|r06]] [[#Evidence r12|r12]] [[#Evidence r21|r21]] ^a-9310bcb6b29b
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-goal-command|Codex /goal]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] · description · [[#Evidence r06|r06]] [[#Evidence r12|r12]] ^a-b0a035209445
- [[AI Engineer - Knowledge Graph/Graph/Entities/goal-based-agent-loop|Goal-based agent loop]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · scope = A separate evaluator checks the stated stopping condition. · [[#Evidence r12|r12]] [[#Evidence r21|r21]] ^a-089f5209e625
- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-loop-command|Claude Code /loop]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] · description · [[#Evidence r06|r06]] [[#Evidence r12|r12]] ^a-7720710157a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/scheduled-agent-automation|Scheduled agent automation]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · recommendation · examples = OpenAI uses automations for triage, CI summaries, commit briefings and recent bug investigation. · [[#Evidence r13|r13]] ^a-3f3640f15bbb
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · definition · format = SKILL.md with metadata and instructions plus optional scripts, references, and assets. · [[#Evidence r16|r16]] [[#Evidence r17|r17]] ^a-c7df2c4ddff7
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-intent-debt|Agent intent debt]] · recommendation · [[#Evidence r17|r17]] ^a-93005b4bf8b3
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-plugin-package|Agent plugin package]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · definition · [[#Evidence r18|r18]] ^a-d6d9052be51b
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-plugin-package|Agent plugin package]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-connector|Agent tool connector]] · definition · [[#Evidence r18|r18]] ^a-d76413047c75
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-connector|Agent tool connector]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/model-context-protocol|Model Context Protocol]] · description · scope = Can support portability between MCP-speaking clients. The article says usually, with platform details potentially varying. · [[#Evidence r09|r09]] [[#Evidence r19|r19]] ^a-0c4cda92e72f
- [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] · recommendation · scope = An independent check can find errors overlooked by the maker. Pay token overhead where a second opinion merits it. · [[#Evidence r20|r20]] [[#Evidence r21|r21]] [[#Evidence r23|r23]] ^a-0e9af8fcf4c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering-article|Loop Engineering]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · illustration · [[#Evidence r22|r22]] [[#Evidence r29|r29]] ^a-e4d8f0ee5a28
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-find|Discover and retain candidate work]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · description · [[#Evidence r22|r22]] ^a-97bd5dbf5054
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-find|Discover and retain candidate work]] **records** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-state-artifact|External loop state]] · description · [[#Evidence r22|r22]] ^a-09906e3ff55a
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/git-worktree|Git worktree]] · description · [[#Evidence r22|r22]] ^a-8406fa6ed224
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · [[#Evidence r22|r22]] ^a-7a7b7923ee1c
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-publish|Open PR and update issue]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-tool-connector|Agent tool connector]] · description · [[#Evidence r22|r22]] ^a-adbdc36ae587
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-escalate|Leave unresolved work for a person]] **triggers** [[AI Engineer - Knowledge Graph/Graph/Entities/review-escalation|Review escalation]] · description · [[#Evidence r22|r22]] ^a-0fb923b253bf
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/loop-state-artifact|External loop state]] · description · scope = Next morning reads attempted, successful, and pending work. · [[#Evidence r22|r22]] ^a-188f9c278759
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering-article|Loop Engineering]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/comprehension-debt|Comprehension debt]] · description · [[#Evidence r24|r24]] [[#Evidence r29|r29]] ^a-ae6fd0f6506e
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering-article|Loop Engineering]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-cognitive-surrender|Cognitive surrender]] · description · [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r29|r29]] ^a-901478a78bf7
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · scope = Design the loop, verify outcomes, and balance automation with direct prompting. · [[#Evidence r23|r23]] [[#Evidence r25|r25]] [[#Evidence r26|r26]] [[#Evidence r27|r27]] ^a-3716a2ab8e9d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-find|Discover and retain candidate work]] · description · [[#Evidence r22|r22]] ^a-320e8617236e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] · description · [[#Evidence r22|r22]] ^a-36351934b4ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-draft|Draft repair in worktree]] · description · [[#Evidence r22|r22]] ^a-56f4002f5ee8
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] · description · [[#Evidence r22|r22]] ^a-e339d9359fa2
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-publish|Open PR and update issue]] · description · [[#Evidence r22|r22]] ^a-91b7bae6517c
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-escalate|Leave unresolved work for a person]] · description · [[#Evidence r22|r22]] ^a-d4be1e4ebd22
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-draft|Draft repair in worktree]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · [[#Evidence r22|r22]] ^a-671acdfde734
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-draft|Draft repair in worktree]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · [[#Evidence r22|r22]] ^a-18be1b145bfc
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-find|Discover and retain candidate work]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The finding is actionable in the loop. · [[#Evidence r22|r22]] ^a-49266ae18ef6
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-publish|Open PR and update issue]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The draft meets the specification and check. · [[#Evidence r22|r22]] ^a-0ddaad8fdcf6
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-verify|Verify draft against specification]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-escalate|Leave unresolved work for a person]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-morning-code-triage|Osmani's morning code triage workflow]] · condition = The loop cannot handle or resolve the finding. · [[#Evidence r22|r22]] ^a-9dd478d41838

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category and article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-5827f241567d|a-5827f241567d]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-01963228c35c|a-01963228c35c]] [[#^a-ac9b487192d3|a-ac9b487192d3]] [[#^a-0c3929aadd64|a-0c3929aadd64]]
- r04 · Raw 11–11 · 1. The Shift: From Prompting to Designing the System That Prompts · [[#Evidence r04|evidence]] for [[#^a-01963228c35c|a-01963228c35c]] [[#^a-401452c493de|a-401452c493de]] [[#^a-1cdc8b2fb24a|a-1cdc8b2fb24a]]
- r05 · Raw 13–13 · 1. The Shift: From Prompting to Designing the System That Prompts · [[#Evidence r05|evidence]] for [[#^a-01963228c35c|a-01963228c35c]] [[#^a-c1c89c7cfc9d|a-c1c89c7cfc9d]]
- r06 · Raw 18–18 · 2. The Five Pieces, Plus Memory · [[#Evidence r06|evidence]] for [[#^a-c1c89c7cfc9d|a-c1c89c7cfc9d]] [[#^a-9310bcb6b29b|a-9310bcb6b29b]] [[#^a-b0a035209445|a-b0a035209445]] [[#^a-7720710157a8|a-7720710157a8]]
- r07 · Raw 19–19 · 2. The Five Pieces, Plus Memory · [[#Evidence r07|evidence]] for [[#^a-f464891e6680|a-f464891e6680]] [[#^a-bdcfe7de2474|a-bdcfe7de2474]] [[#^a-d33eed87e780|a-d33eed87e780]]
- r08 · Raw 20–20 · 2. The Five Pieces, Plus Memory · [[#Evidence r08|evidence]] for [[#^a-b298789fc748|a-b298789fc748]]
- r09 · Raw 21–21 · 2. The Five Pieces, Plus Memory · [[#Evidence r09|evidence]] for [[#^a-4aa44b3c2d06|a-4aa44b3c2d06]] [[#^a-0c4cda92e72f|a-0c4cda92e72f]]
- r10 · Raw 22–22 · 2. The Five Pieces, Plus Memory · [[#Evidence r10|evidence]] for [[#^a-3366ae895b8b|a-3366ae895b8b]]
- r11 · Raw 23–23 · 2. The Five Pieces, Plus Memory · [[#Evidence r11|evidence]] for [[#^a-c000ce2b711b|a-c000ce2b711b]]
- r12 · Raw 28–28 · 3. Automations: The Loop's Heartbeat · [[#Evidence r12|evidence]] for [[#^a-c1c89c7cfc9d|a-c1c89c7cfc9d]] [[#^a-9310bcb6b29b|a-9310bcb6b29b]] [[#^a-b0a035209445|a-b0a035209445]] [[#^a-089f5209e625|a-089f5209e625]] [[#^a-7720710157a8|a-7720710157a8]]
- r13 · Raw 30–30 · 3. Automations: The Loop's Heartbeat · [[#Evidence r13|evidence]] for [[#^a-3f3640f15bbb|a-3f3640f15bbb]]
- r14 · Raw 35–35 · 4. Worktrees: Keeping Parallel Agents From Colliding · [[#Evidence r14|evidence]] for [[#^a-ce7b39419b19|a-ce7b39419b19]]
- r15 · Raw 37–37 · 4. Worktrees: Keeping Parallel Agents From Colliding · [[#Evidence r15|evidence]] for [[#^a-3c42717075d5|a-3c42717075d5]]
- r16 · Raw 42–42 · 5. Skills: Stop Re-Explaining the Project Every Session · [[#Evidence r16|evidence]] for [[#^a-c7df2c4ddff7|a-c7df2c4ddff7]]
- r17 · Raw 44–44 · 5. Skills: Stop Re-Explaining the Project Every Session · [[#Evidence r17|evidence]] for [[#^a-c7df2c4ddff7|a-c7df2c4ddff7]] [[#^a-93005b4bf8b3|a-93005b4bf8b3]]
- r18 · Raw 46–46 · 5. Skills: Stop Re-Explaining the Project Every Session · [[#Evidence r18|evidence]] for [[#^a-d6d9052be51b|a-d6d9052be51b]] [[#^a-d76413047c75|a-d76413047c75]]
- r19 · Raw 51–51 · 6. Plugins & Connectors: Touching Real Tools · [[#Evidence r19|evidence]] for [[#^a-0c4cda92e72f|a-0c4cda92e72f]]
- r20 · Raw 56–56 · 7. Sub-Agents: Keep the Maker Away From the Checker · [[#Evidence r20|evidence]] for [[#^a-3366ae895b8b|a-3366ae895b8b]] [[#^a-0e9af8fcf4c4|a-0e9af8fcf4c4]]
- r21 · Raw 58–58 · 7. Sub-Agents: Keep the Maker Away From the Checker · [[#Evidence r21|evidence]] for [[#^a-3366ae895b8b|a-3366ae895b8b]] [[#^a-9310bcb6b29b|a-9310bcb6b29b]] [[#^a-089f5209e625|a-089f5209e625]] [[#^a-0e9af8fcf4c4|a-0e9af8fcf4c4]]
- r22 · Raw 63–63 · 8. A Worked Example: What One Loop Looks Like End to End · [[#Evidence r22|evidence]] for [[#^a-e4d8f0ee5a28|a-e4d8f0ee5a28]] [[#^a-97bd5dbf5054|a-97bd5dbf5054]] [[#^a-09906e3ff55a|a-09906e3ff55a]] [[#^a-8406fa6ed224|a-8406fa6ed224]] [[#^a-7a7b7923ee1c|a-7a7b7923ee1c]] [[#^a-adbdc36ae587|a-adbdc36ae587]] [[#^a-0fb923b253bf|a-0fb923b253bf]] [[#^a-188f9c278759|a-188f9c278759]] [[#^a-320e8617236e|a-320e8617236e]] [[#^a-36351934b4ad|a-36351934b4ad]] [[#^a-56f4002f5ee8|a-56f4002f5ee8]] [[#^a-e339d9359fa2|a-e339d9359fa2]] [[#^a-91b7bae6517c|a-91b7bae6517c]] [[#^a-d4be1e4ebd22|a-d4be1e4ebd22]] [[#^a-671acdfde734|a-671acdfde734]] [[#^a-18be1b145bfc|a-18be1b145bfc]] [[#^a-49266ae18ef6|a-49266ae18ef6]] [[#^a-0ddaad8fdcf6|a-0ddaad8fdcf6]] [[#^a-9dd478d41838|a-9dd478d41838]]
- r23 · Raw 68–68 · 9. What the Loop Still Doesn't Do for You · [[#Evidence r23|evidence]] for [[#^a-0e9af8fcf4c4|a-0e9af8fcf4c4]] [[#^a-3716a2ab8e9d|a-3716a2ab8e9d]]
- r24 · Raw 70–70 · 9. What the Loop Still Doesn't Do for You · [[#Evidence r24|evidence]] for [[#^a-ae6fd0f6506e|a-ae6fd0f6506e]]
- r25 · Raw 72–72 · 9. What the Loop Still Doesn't Do for You · [[#Evidence r25|evidence]] for [[#^a-901478a78bf7|a-901478a78bf7]] [[#^a-3716a2ab8e9d|a-3716a2ab8e9d]]
- r26 · Raw 77–77 · 10. The Closing Argument: Build the Loop, Stay the Engineer · [[#Evidence r26|evidence]] for [[#^a-901478a78bf7|a-901478a78bf7]] [[#^a-3716a2ab8e9d|a-3716a2ab8e9d]]
- r27 · Raw 79–79 · 10. The Closing Argument: Build the Loop, Stay the Engineer · [[#Evidence r27|evidence]] for [[#^a-3716a2ab8e9d|a-3716a2ab8e9d]]
- r28 · Raw 82–82 · 10. The Closing Argument: Build the Loop, Stay the Engineer · metadata · Vault category and article link.
- r29 · Raw 84–84 · 10. The Closing Argument: Build the Loop, Stay the Engineer · [[#Evidence r29|evidence]] for [[#^a-01963228c35c|a-01963228c35c]] [[#^a-e4d8f0ee5a28|a-e4d8f0ee5a28]] [[#^a-ae6fd0f6506e|a-ae6fd0f6506e]] [[#^a-901478a78bf7|a-901478a78bf7]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-01963228c35c|a-01963228c35c]]
- s02 · Structured 17–17 · Topics covered · navigation · Section list and topic navigation.
- s03 · Structured 18–18 · Topics covered · navigation · Section list and topic navigation.
- s04 · Structured 19–19 · Topics covered · navigation · Section list and topic navigation.
- s05 · Structured 20–20 · Topics covered · navigation · Section list and topic navigation.
- s06 · Structured 21–21 · Topics covered · navigation · Section list and topic navigation.
- s07 · Structured 22–22 · Topics covered · navigation · Section list and topic navigation.
- s08 · Structured 23–23 · Topics covered · navigation · Section list and topic navigation.
- s09 · Structured 24–24 · Topics covered · navigation · Section list and topic navigation.
- s10 · Structured 25–25 · Topics covered · navigation · Section list and topic navigation.
- s11 · Structured 26–26 · Topics covered · navigation · Section list and topic navigation.
- s12 · Structured 30–30 · Knowledge graph · navigation · Section list and topic navigation.

### Evidence r02

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Loop Engineering** (`[https://addyosmani.com/blog/loop-engineering/](https://addyosmani.com/blog/loop-engineering/)`), written by **Addy Osmani**, published on **2026-06-07** on addyosmani.com, focusing on Claude Code, Codex, harnesses/scaffolding, and the primitives needed to build autonomous agent loops.

### Evidence r03

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> Osmani's framing: **loop engineering is replacing yourself as the person who prompts the agent—you design the system that does it instead.** He credits Peter Steinberger ("You shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents") and Boris Cherny, head of Claude Code at Anthropic ("I don't prompt Claude anymore. I have loops running that prompt Claude... My job is to write loops"). He's explicitly skeptical and early-stage about this—flagging token cost risk—but walks through the five structural pieces (plus memory) that both Codex and Claude Code now ship natively, maps them side by side, and closes with three problems that get *sharper*, not easier, as loops improve.

### Evidence r04

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 1. The Shift: From Prompting to Designing the System That Prompts · lines 11–11

> - **Loop engineering sits one floor above harness engineering:** A harness is the environment a single agent runs inside; a loop is that harness running on a timer, spawning helpers, and feeding itself (*opening*).

### Evidence r05

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 1. The Shift: From Prompting to Designing the System That Prompts · lines 13–13

> - **No longer a hand-rolled, tool-specific hack:** A year ago, building a loop meant writing and maintaining your own pile of bash scripts, yours alone. Now the same five pieces ship natively inside both Codex and Claude Code—Steinberger's list maps almost exactly onto both products, so the design question becomes "what loop works regardless of which tool I'm in," not "which tool is best" (*"The five pieces, and then notes"*).

### Evidence r06

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 2. The Five Pieces, Plus Memory · lines 18–18

> - **Automations** — scheduled discovery/triage, the loop's heartbeat (Codex: Automations tab with project/prompt/cadence/environment, results to a Triage inbox, `/goal` for run-until-done; Claude Code: scheduled tasks/cron, `/loop`, `/goal`, hooks, GitHub Actions).

### Evidence r07

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 2. The Five Pieces, Plus Memory · lines 19–19

> - **Worktrees** — isolate parallel agents so they don't collide on the same files (Codex: built-in worktree per thread; Claude Code: `git worktree`, `--worktree` flag, `isolation: worktree` setting on a subagent).

### Evidence r08

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 2. The Five Pieces, Plus Memory · lines 20–20

> - **Skills** — codify project knowledge the agent would otherwise guess (both: a `SKILL.md`-based folder format, invoked explicitly or triggered implicitly by description match).

### Evidence r09

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 2. The Five Pieces, Plus Memory · lines 21–21

> - **Plugins/connectors** — connect the agent to real tools via MCP (Codex: Connectors + plugins for distribution; Claude Code: MCP servers + plugins).

### Evidence r10

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 2. The Five Pieces, Plus Memory · lines 22–22

> - **Sub-agents** — separate the one who writes from the one who checks (Codex: subagents as TOML in `.codex/agents/`; Claude Code: subagents in `.claude/agents/` plus agent teams).

### Evidence r11

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 2. The Five Pieces, Plus Memory · lines 23–23

> - **State/memory (the sixth thing)** — a markdown file or Linear board living outside any single conversation, holding what's done and what's next—because the model forgets between runs, so memory has to live on disk, not in context: "the agent forgets, the repo doesn't" (*"The five pieces, and then notes"*).

### Evidence r12

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 3. Automations: The Loop's Heartbeat · lines 28–28

> - **`/goal` vs. `/loop` as the two in-session primitives:** `/loop` re-runs on a fixed cadence; `/goal` keeps going until a condition you wrote is actually true, with a *separate, smaller model* checking after every turn whether you're done—so the agent that wrote the code isn't the one grading it. Example: "all tests in test/auth pass and lint is clean," then walk away. Codex has the identical primitive, also called `/goal`, with pause/resume/clear support—"same primitive, both tools," which Osmani calls the pattern for the whole article (*"Automations, this is the heartbeat"*).

### Evidence r13

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 3. Automations: The Loop's Heartbeat · lines 30–30

> - **Real internal use at OpenAI:** Automations are used for daily issue triage, summarizing CI failures, writing commit briefings, and hunting bugs introduced the prior week—and an automation can call a skill directly, keeping the recurring task maintainable instead of pasting a giant wall of instructions into a schedule nobody will ever update (*"Automations, this is the heartbeat"*).

### Evidence r14

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 4. Worktrees: Keeping Parallel Agents From Colliding · lines 35–35

> - **The core failure mode without them:** Two agents writing the same file is the same headache as two engineers committing to the same lines without talking—a git worktree (a separate working directory on its own branch sharing repo history) means one agent's edits literally cannot touch another's checkout (*"Worktrees so parallel doesn't turn into chaos"*).

### Evidence r15

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 4. Worktrees: Keeping Parallel Agents From Colliding · lines 37–37

> - **The real ceiling is still you:** Worktrees remove the *mechanical* collision, but your review bandwidth—not the tooling—decides how many agents you can actually run in parallel, a point Osmani ties back to his earlier writing on "the orchestration tax" (*"Worktrees so parallel doesn't turn into chaos"*).

### Evidence r16

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 5. Skills: Stop Re-Explaining the Project Every Session · lines 42–42

> - **Both tools use the same format:** A folder with `SKILL.md` (instructions + metadata) plus optional scripts/references/assets; invoked explicitly (`$name` / `/skills`) or triggered implicitly when the task matches the skill's description—which is why a tight, boring description beats a clever one (*"Skills, so you stop explaining your project every single time"*).

### Evidence r17

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 5. Skills: Stop Re-Explaining the Project Every Session · lines 44–44

> - **Skills are where "intent debt" stops compounding:** An agent starts every session cold and fills any gap in your stated intent with a confident guess. A skill is intent written down once—conventions, build steps, "we don't do it like this because of that one incident"—read by the agent every run. Without skills, the loop re-derives your whole project from zero each cycle; with them, understanding compounds instead of resetting (*"Skills, so you stop explaining your project every single time"*).

### Evidence r18

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 5. Skills: Stop Re-Explaining the Project Every Session · lines 46–46

> - **Skill vs. plugin distinction:** A skill is the authoring format; a plugin is how you ship/bundle skills (and connectors) across repos or teammates—true in both Codex and Claude Code (*"Skills, so you stop explaining your project every single time"*).

### Evidence r19

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 6. Plugins & Connectors: Touching Real Tools · lines 51–51

> - **MCP is the shared substrate:** Connectors let the agent read an issue tracker, query a database, hit a staging API, or post to Slack—since both Codex and Claude Code speak MCP, a connector built for one "usually just works" in the other. This is the difference between an agent that says "here is the fix" and a loop that opens the PR, links the ticket, and pings the channel once CI is green, entirely on its own (*"Plugins and connectors, the loop touches your real tools"*).

### Evidence r20

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 7. Sub-Agents: Keep the Maker Away From the Checker · lines 56–56

> - **The single most useful structural move in a loop:** The model that wrote the code is "way too nice grading its own homework"—a second agent, with different instructions and sometimes a different model, catches what the first talked itself into. Codex subagents are defined as TOML in `.codex/agents/` (name, description, instructions, optional model/reasoning-effort—e.g., a strong model on high effort for a security reviewer, a fast read-only model for an explorer); Claude Code mirrors this with subagents and agent teams passing work between them. The usual split: one explores, one implements, one verifies against spec (*"Sub-agents, keep the maker away from the checker"*).

### Evidence r21

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 7. Sub-Agents: Keep the Maker Away From the Checker · lines 58–58

> - **Why this matters specifically inside a loop (not just a single session):** A loop runs while you aren't watching—a verifier you actually trust is the only reason you can walk away. Sub-agents burn more tokens (each does its own model/tool work), so spend them where a second opinion is worth paying for. `/goal`'s stop-condition check is this same maker/checker split applied to *deciding when the loop itself is done* (*"Sub-agents, keep the maker away from the checker"*).

### Evidence r22

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 8. A Worked Example: What One Loop Looks Like End to End · lines 63–63

> - **The assembled shape Osmani actually runs:** An automation runs every morning, calling a triage skill that reads yesterday's CI failures, open issues, and recent commits, writing findings to a markdown file or Linear board. For each finding worth acting on, the thread opens an isolated worktree, sends a sub-agent to draft the fix, and a second sub-agent reviews that draft against project skills and existing tests. Connectors let the loop open the PR and update the ticket; anything it can't handle lands in a triage inbox for a human. The state file is the spine—remembering what was tried, what passed, what's still open—so the next morning's run picks up exactly where the prior one stopped. The key point: this was designed *once*; none of the individual steps were prompted (*"What one loop looks like"*).

### Evidence r23

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 9. What the Loop Still Doesn't Do for You · lines 68–68

> - **Verification stays on you:** A loop running unattended is also a loop making mistakes unattended—splitting a verifier sub-agent from the maker is meant to make "it's done" mean something, but "done" remains a claim, not a proof. Osmani repeats his standing line: "your job is to ship code you confirmed works" (*"What the loop still does not do for you"*).

### Evidence r24

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 9. What the Loop Still Doesn't Do for You · lines 70–70

> - **Understanding still rots if you let it:** The faster a loop ships code you didn't write, the larger the gap between what exists and what you actually understand—**comprehension debt**—and a smoother loop just grows that debt faster unless you actually read what it produced (*"What the loop still does not do for you"*).

### Evidence r25

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 9. What the Loop Still Doesn't Do for You · lines 72–72

> - **The comfortable posture is the dangerous one:** Once a loop runs itself, it's tempting to stop having an opinion and just accept whatever comes back—what Osmani elsewhere calls **cognitive surrender**. Designing the loop with judgment is the cure; designing it to avoid thinking is the exact same action with the opposite result (*"What the loop still does not do for you"*).

### Evidence r26

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 10. The Closing Argument: Build the Loop, Stay the Engineer · lines 77–77

> - **Two people, identical loop, opposite outcomes:** One person uses a loop to move faster on work they understand deeply; another uses the same loop to avoid understanding the work at all. "The loop doesn't know the difference. You do." That's why loop design is *harder* than prompt engineering, not easier—Cherny's underlying point isn't that the work got easier, it's that the leverage point moved (*closing*).

### Evidence r27

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 10. The Closing Argument: Build the Loop, Stay the Engineer · lines 79–79

> - **Osmani's own stance:** He's genuinely building loops, but not giving up direct prompting—finding the right balance matters more than committing fully to either mode. His closing instruction: "Build the loop. But build it like someone who intends to stay the engineer, not just the person who presses go." (*closing*).

### Evidence r29

[[AI Engineer - Raw/Loop Engineering — Addy Osmani|Source note]] · 10. The Closing Argument: Build the Loop, Stay the Engineer · lines 84–84

> This article directly covers Addy Osmani's breakdown of loop engineering—the five structural primitives (automations, worktrees, skills, plugins/connectors, sub-agents) plus external state/memory that both Codex and Claude Code now ship natively, a concrete end-to-end worked loop example, and why verification, comprehension debt, and the temptation toward cognitive surrender get sharper, not easier, as loops become more capable.

### Evidence s01

[[AI Engineer - Structured/Loop Engineering — Addy Osmani|Source note]] · Overview · lines 13–13

> Osmani's framing: **loop engineering is replacing yourself as the person who prompts the agent—you design the system that does it instead.** He credits Peter Steinberger ("You shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents") and Boris Cherny, head of Claude Code at Anthropic ("I don't prompt Claude anymore. I have loops running that prompt Claude... My job is to write loops"). He's explicitly skeptical and early-stage about this—flagging token cost risk—but walks through the five structural pieces (plus memory) that both Codex and Claude Code now ship natively, maps them side by side, and closes with three problems that get *sharper*, not easier, as loops improve.

<!-- kg-data
{
  "id": "osmani-loop-engineering",
  "raw": "Loop Engineering — Addy Osmani.md",
  "title": "Loop Engineering",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/loop-engineering/",
  "published": "2026-06-07",
  "entities": {
    "loop-engineering-article": [
      "Loop Engineering",
      "artifact",
      "Osmani's explanation of designing systems that prompt agents and sustain autonomous loops."
    ],
    "loop-engineering": [
      "Loop engineering",
      "method",
      "Design an autonomous feedback cycle with trigger, execution environment, verification, and retained state."
    ],
    "peter-steinberger": [
      "Peter Steinberger",
      "person",
      "Practitioner credited by Osmani for framing loop design as the work."
    ],
    "boris-cherny": [
      "Boris Cherny",
      "person",
      "Claude Code lead cited by Osmani for using loops to prompt Claude."
    ],
    "scheduled-agent-automation": [
      "Scheduled agent automation",
      "method",
      "Start recurring discovery or maintenance work on a calendar or interval."
    ],
    "git-worktree": [
      "Git worktree",
      "technology",
      "Separate checkout that shares Git repository history with other checkouts."
    ],
    "agent-plugin-package": [
      "Agent plugin package",
      "artifact",
      "Distribution bundle for skills, connectors, or both across teams and repositories."
    ],
    "agent-tool-connector": [
      "Agent tool connector",
      "implementation",
      "Integration that gives an agent access to an external tool or service."
    ],
    "worker-verifier-separation": [
      "Worker–verifier separation",
      "method",
      "Assign drafting and independent checking to separate agents or model contexts."
    ],
    "loop-state-artifact": [
      "External loop state",
      "artifact",
      "Persisted facts about completed work, attempts and pending tasks used across runs."
    ],
    "claude-goal-command": [
      "Claude Code /goal",
      "implementation",
      "Claude Code primitive with an evaluator that checks hard completion criteria when the agent would stop."
    ],
    "codex-goal-command": [
      "Codex /goal",
      "implementation",
      "Codex command for continuing work until a stated goal with pause, resume and clear controls in the source."
    ],
    "goal-based-agent-loop": [
      "Goal-based agent loop",
      "process",
      "Repeat work until an evaluator confirms an explicit completion condition or a stopping budget is reached."
    ],
    "claude-loop-command": [
      "Claude Code /loop",
      "implementation",
      "Session-local command that runs work at a fixed cadence."
    ],
    "same-checkout-conflict": [
      "Same-checkout write collision",
      "problem",
      "Parallel agents interfere by editing a shared checkout."
    ],
    "agent-intent-debt": [
      "Agent intent debt",
      "problem",
      "Conventions and reasoning have to be guessed repeatedly because team knowledge is absent from reusable instructions."
    ],
    "osmani-morning-code-triage": [
      "Osmani's morning code triage workflow",
      "process",
      "Scheduled triage of CI failures, issues, and commits with isolated fix drafting, secondary review, and human escalation."
    ],
    "osmani-loop-find": [
      "Discover and retain candidate work",
      "step",
      "Run the triage skill and record actionable findings in external state."
    ],
    "osmani-loop-isolate": [
      "Isolate selected repair",
      "step",
      "Open a worktree for the actionable finding."
    ],
    "osmani-loop-draft": [
      "Draft repair in worktree",
      "step",
      "Delegate an isolated change to a worker agent."
    ],
    "osmani-loop-verify": [
      "Verify draft against specification",
      "step",
      "Give a separate agent the changes, project skill, and tests."
    ],
    "osmani-loop-publish": [
      "Open PR and update issue",
      "step",
      "Use the available connector to record verified change and issue state."
    ],
    "osmani-loop-escalate": [
      "Leave unresolved work for a person",
      "step",
      "Route items the loop cannot handle to the human triage inbox."
    ],
    "agent-cognitive-surrender": [
      "Cognitive surrender",
      "problem",
      "Person accepts agent outputs without maintaining understanding or exercising judgment."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "loop-engineering-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "loop-engineering-article",
      "proposes",
      "loop-engineering",
      "proposal",
      [
        "r03",
        "r04",
        "r05",
        "r29",
        "s01"
      ]
    ],
    [
      "peter-steinberger",
      "proposes",
      "loop-engineering",
      "reported",
      [
        "r03"
      ],
      {
        "scope": "Credited by Osmani for the system-that-prompts framing."
      }
    ],
    [
      "boris-cherny",
      "uses",
      "loop-engineering",
      "reported",
      [
        "r03"
      ],
      {
        "scope": "Describes designing loops to prompt Claude."
      }
    ],
    [
      "loop-engineering",
      "applies",
      "agent-execution-loop",
      "definition",
      [
        "r04"
      ]
    ],
    [
      "agent-execution-loop",
      "depends_on",
      "agent-harness",
      "definition",
      [
        "r04"
      ]
    ],
    [
      "loop-engineering",
      "uses",
      "scheduled-agent-automation",
      "definition",
      [
        "r05",
        "r06",
        "r12"
      ]
    ],
    [
      "loop-engineering",
      "uses",
      "git-worktree",
      "definition",
      [
        "r07"
      ]
    ],
    [
      "loop-engineering",
      "uses",
      "agent-skill",
      "definition",
      [
        "r08"
      ]
    ],
    [
      "loop-engineering",
      "uses",
      "agent-plugin-package",
      "definition",
      [
        "r09"
      ]
    ],
    [
      "loop-engineering",
      "uses",
      "worker-verifier-separation",
      "definition",
      [
        "r10",
        "r20",
        "r21"
      ]
    ],
    [
      "loop-engineering",
      "uses",
      "loop-state-artifact",
      "definition",
      [
        "r11"
      ],
      {
        "forms": [
          "Markdown note",
          "Linear board"
        ]
      }
    ],
    [
      "codex-harness",
      "uses",
      "git-worktree",
      "description",
      [
        "r07"
      ],
      {
        "scope": "Built-in worktree per thread as described."
      }
    ],
    [
      "claude-code",
      "uses",
      "git-worktree",
      "description",
      [
        "r07"
      ],
      {
        "scope": "Git command, launch flag, or subagent setting."
      }
    ],
    [
      "git-worktree",
      "mitigates",
      "same-checkout-conflict",
      "description",
      [
        "r14"
      ],
      {
        "scope": "Checkout writes are isolated. Changes can still conflict at merge."
      }
    ],
    [
      "loop-engineering",
      "has_constraint",
      "review-capacity",
      "description",
      [
        "r15"
      ]
    ],
    [
      "claude-goal-command",
      "implements",
      "goal-based-agent-loop",
      "description",
      [
        "r06",
        "r12",
        "r21"
      ]
    ],
    [
      "codex-goal-command",
      "implements",
      "goal-based-agent-loop",
      "description",
      [
        "r06",
        "r12"
      ]
    ],
    [
      "goal-based-agent-loop",
      "uses",
      "worker-verifier-separation",
      "description",
      [
        "r12",
        "r21"
      ],
      {
        "scope": "A separate evaluator checks the stated stopping condition."
      }
    ],
    [
      "claude-loop-command",
      "implements",
      "scheduled-agent-automation",
      "description",
      [
        "r06",
        "r12"
      ]
    ],
    [
      "scheduled-agent-automation",
      "invokes",
      "agent-skill",
      "recommendation",
      [
        "r13"
      ],
      {
        "examples": "OpenAI uses automations for triage, CI summaries, commit briefings and recent bug investigation."
      }
    ],
    [
      "agent-skill",
      "records",
      "design-decision-context",
      "definition",
      [
        "r16",
        "r17"
      ],
      {
        "format": "SKILL.md with metadata and instructions plus optional scripts, references, and assets."
      }
    ],
    [
      "agent-skill",
      "mitigates",
      "agent-intent-debt",
      "recommendation",
      [
        "r17"
      ]
    ],
    [
      "agent-plugin-package",
      "contains",
      "agent-skill",
      "definition",
      [
        "r18"
      ]
    ],
    [
      "agent-plugin-package",
      "contains",
      "agent-tool-connector",
      "definition",
      [
        "r18"
      ]
    ],
    [
      "agent-tool-connector",
      "uses",
      "model-context-protocol",
      "description",
      [
        "r09",
        "r19"
      ],
      {
        "scope": "Can support portability between MCP-speaking clients. The article says usually, with platform details potentially varying."
      }
    ],
    [
      "worker-verifier-separation",
      "supports",
      "review-trust-decision",
      "recommendation",
      [
        "r20",
        "r21",
        "r23"
      ],
      {
        "scope": "An independent check can find errors overlooked by the maker. Pay token overhead where a second opinion merits it."
      }
    ],
    [
      "loop-engineering-article",
      "uses",
      "osmani-morning-code-triage",
      "illustration",
      [
        "r22",
        "r29"
      ]
    ],
    [
      "osmani-loop-find",
      "invokes",
      "agent-skill",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-loop-find",
      "records",
      "loop-state-artifact",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-loop-isolate",
      "uses",
      "git-worktree",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-loop-verify",
      "applies",
      "worker-verifier-separation",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-loop-publish",
      "uses",
      "agent-tool-connector",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-loop-escalate",
      "triggers",
      "review-escalation",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-morning-code-triage",
      "consumes",
      "loop-state-artifact",
      "description",
      [
        "r22"
      ],
      {
        "scope": "Next morning reads attempted, successful, and pending work."
      }
    ],
    [
      "loop-engineering-article",
      "warns_about",
      "comprehension-debt",
      "description",
      [
        "r24",
        "r29"
      ]
    ],
    [
      "loop-engineering-article",
      "warns_about",
      "agent-cognitive-surrender",
      "description",
      [
        "r25",
        "r26",
        "r29"
      ]
    ],
    [
      "loop-engineering",
      "requires",
      "human-engineering-judgment",
      "recommendation",
      [
        "r23",
        "r25",
        "r26",
        "r27"
      ],
      {
        "scope": "Design the loop, verify outcomes, and balance automation with direct prompting."
      }
    ],
    [
      "osmani-morning-code-triage",
      "has_step",
      "osmani-loop-find",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-morning-code-triage",
      "has_step",
      "osmani-loop-isolate",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-morning-code-triage",
      "has_step",
      "osmani-loop-draft",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-morning-code-triage",
      "has_step",
      "osmani-loop-verify",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-morning-code-triage",
      "has_step",
      "osmani-loop-publish",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-morning-code-triage",
      "has_step",
      "osmani-loop-escalate",
      "description",
      [
        "r22"
      ]
    ],
    [
      "osmani-loop-isolate",
      "precedes",
      "osmani-loop-draft",
      "description",
      [
        "r22"
      ],
      {
        "workflow": "osmani-morning-code-triage"
      }
    ],
    [
      "osmani-loop-draft",
      "precedes",
      "osmani-loop-verify",
      "description",
      [
        "r22"
      ],
      {
        "workflow": "osmani-morning-code-triage"
      }
    ],
    [
      "osmani-loop-find",
      "branches_to",
      "osmani-loop-isolate",
      "description",
      [
        "r22"
      ],
      {
        "workflow": "osmani-morning-code-triage",
        "condition": "The finding is actionable in the loop."
      }
    ],
    [
      "osmani-loop-verify",
      "branches_to",
      "osmani-loop-publish",
      "description",
      [
        "r22"
      ],
      {
        "workflow": "osmani-morning-code-triage",
        "condition": "The draft meets the specification and check."
      }
    ],
    [
      "osmani-loop-verify",
      "branches_to",
      "osmani-loop-escalate",
      "description",
      [
        "r22"
      ],
      {
        "workflow": "osmani-morning-code-triage",
        "condition": "The loop cannot handle or resolve the finding."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category and article link."
    ],
    "r28": [
      "metadata",
      "Vault category and article link."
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
    ],
    "s10": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s11": [
      "navigation",
      "Section list and topic navigation."
    ],
    "s12": [
      "navigation",
      "Section list and topic navigation."
    ]
  },
  "raw_sha256": "cbf248029e027b2dc43c422248a73e255ced45bb28f086360e6b1ec668721139",
  "summary_sha256": "bdd4c69b32bde9c0264e17729374028c0d69ea2730b3790d30ceee263c0002fb"
}
-->
