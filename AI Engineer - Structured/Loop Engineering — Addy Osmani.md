---
title: Loop Engineering — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/loop-engineering/"
---
# Loop Engineering — Addy Osmani

## Overview

Osmani's framing: **loop engineering is replacing yourself as the person who prompts the agent—you design the system that does it instead.** He credits Peter Steinberger ("You shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents") and Boris Cherny, head of Claude Code at Anthropic ("I don't prompt Claude anymore. I have loops running that prompt Claude... My job is to write loops"). He's explicitly skeptical and early-stage about this—flagging token cost risk—but walks through the five structural pieces (plus memory) that both Codex and Claude Code now ship natively, maps them side by side, and closes with three problems that get *sharper*, not easier, as loops improve.

## Evidence and implications

- A loop needs a trigger, a bounded worker, and a way to check or stop. Worktrees isolate concurrent changes, skills load recurring playbooks, and connectors provide relevant tools.
- Separate maker and checker context where independent verification matters. Keep durable state and recap enough information for a later session to resume.
- Measure loop costs and failure modes before increasing autonomy or frequency.

## Topics covered

- 1. The Shift: From Prompting to Designing the System That Prompts
- 2. The Five Pieces, Plus Memory
- 3. Automations: The Loop's Heartbeat
- 4. Worktrees: Keeping Parallel Agents From Colliding
- 5. Skills: Stop Re-Explaining the Project Every Session
- 6. Plugins & Connectors: Touching Real Tools
- 7. Sub-Agents: Keep the Maker Away From the Checker
- 8. A Worked Example: What One Loop Looks Like End to End
- 9. What the Loop Still Doesn't Do for You
- 10. The Closing Argument: Build the Loop, Stay the Engineer

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]

## Source

[Original source](https://addyosmani.com/blog/loop-engineering/)
