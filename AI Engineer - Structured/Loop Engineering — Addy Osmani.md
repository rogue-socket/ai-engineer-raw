---
title: Loop Engineering — Addy Osmani
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Loop Engineering — Addy Osmani

## Overview

Osmani's framing: **loop engineering is replacing yourself as the person who prompts the agent—you design the system that does it instead.** He credits Peter Steinberger ("You shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents") and Boris Cherny, head of Claude Code at Anthropic ("I don't prompt Claude anymore. I have loops running that prompt Claude... My job is to write loops"). He's explicitly skeptical and early-stage about this—flagging token cost risk—but walks through the five structural pieces (plus memory) that both Codex and Claude Code now ship natively, maps them side by side, and closes with three problems that get *sharper*, not easier, as loops improve.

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


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a detailed breakdown of **Loop Engineering** (`[https://addyosmani.com/blog/loop-engineering/](https://addyosmani.com/blog/loop-engineering/)`), written by **Addy Osmani**, published on **2026-06-07** on addyosmani.com, focusing on Claude Code, Codex, harnesses/scaffolding, and the primitives needed to build autonomous agent loops.

### High-Level Overview

Osmani's framing: **loop engineering is replacing yourself as the person who prompts the agent—you design the system that does it instead.** He credits Peter Steinberger ("You shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents") and Boris Cherny, head of Claude Code at Anthropic ("I don't prompt Claude anymore. I have loops running that prompt Claude... My job is to write loops"). He's explicitly skeptical and early-stage about this—flagging token cost risk—but walks through the five structural pieces (plus memory) that both Codex and Claude Code now ship natively, maps them side by side, and closes with three problems that get *sharper*, not easier, as loops improve.

### 1. The Shift: From Prompting to Designing the System That Prompts

- **Loop engineering sits one floor above harness engineering:** A harness is the environment a single agent runs inside; a loop is that harness running on a timer, spawning helpers, and feeding itself (*opening*).
    
- **No longer a hand-rolled, tool-specific hack:** A year ago, building a loop meant writing and maintaining your own pile of bash scripts, yours alone. Now the same five pieces ship natively inside both Codex and Claude Code—Steinberger's list maps almost exactly onto both products, so the design question becomes "what loop works regardless of which tool I'm in," not "which tool is best" (*"The five pieces, and then notes"*).
    

### 2. The Five Pieces, Plus Memory

- **Automations** — scheduled discovery/triage, the loop's heartbeat (Codex: Automations tab with project/prompt/cadence/environment, results to a Triage inbox, `/goal` for run-until-done; Claude Code: scheduled tasks/cron, `/loop`, `/goal`, hooks, GitHub Actions).
- **Worktrees** — isolate parallel agents so they don't collide on the same files (Codex: built-in worktree per thread; Claude Code: `git worktree`, `--worktree` flag, `isolation: worktree` setting on a subagent).
- **Skills** — codify project knowledge the agent would otherwise guess (both: a `SKILL.md`-based folder format, invoked explicitly or triggered implicitly by description match).
- **Plugins/connectors** — connect the agent to real tools via MCP (Codex: Connectors + plugins for distribution; Claude Code: MCP servers + plugins).
- **Sub-agents** — separate the one who writes from the one who checks (Codex: subagents as TOML in `.codex/agents/`; Claude Code: subagents in `.claude/agents/` plus agent teams).
- **State/memory (the sixth thing)** — a markdown file or Linear board living outside any single conversation, holding what's done and what's next—because the model forgets between runs, so memory has to live on disk, not in context: "the agent forgets, the repo doesn't" (*"The five pieces, and then notes"*).
    

### 3. Automations: The Loop's Heartbeat

- **`/goal` vs. `/loop` as the two in-session primitives:** `/loop` re-runs on a fixed cadence; `/goal` keeps going until a condition you wrote is actually true, with a *separate, smaller model* checking after every turn whether you're done—so the agent that wrote the code isn't the one grading it. Example: "all tests in test/auth pass and lint is clean," then walk away. Codex has the identical primitive, also called `/goal`, with pause/resume/clear support—"same primitive, both tools," which Osmani calls the pattern for the whole article (*"Automations, this is the heartbeat"*).
    
- **Real internal use at OpenAI:** Automations are used for daily issue triage, summarizing CI failures, writing commit briefings, and hunting bugs introduced the prior week—and an automation can call a skill directly, keeping the recurring task maintainable instead of pasting a giant wall of instructions into a schedule nobody will ever update (*"Automations, this is the heartbeat"*).
    

### 4. Worktrees: Keeping Parallel Agents From Colliding

- **The core failure mode without them:** Two agents writing the same file is the same headache as two engineers committing to the same lines without talking—a git worktree (a separate working directory on its own branch sharing repo history) means one agent's edits literally cannot touch another's checkout (*"Worktrees so parallel doesn't turn into chaos"*).
    
- **The real ceiling is still you:** Worktrees remove the *mechanical* collision, but your review bandwidth—not the tooling—decides how many agents you can actually run in parallel, a point Osmani ties back to his earlier writing on "the orchestration tax" (*"Worktrees so parallel doesn't turn into chaos"*).
    

### 5. Skills: Stop Re-Explaining the Project Every Session

- **Both tools use the same format:** A folder with `SKILL.md` (instructions + metadata) plus optional scripts/references/assets; invoked explicitly (`$name` / `/skills`) or triggered implicitly when the task matches the skill's description—which is why a tight, boring description beats a clever one (*"Skills, so you stop explaining your project every single time"*).
    
- **Skills are where "intent debt" stops compounding:** An agent starts every session cold and fills any gap in your stated intent with a confident guess. A skill is intent written down once—conventions, build steps, "we don't do it like this because of that one incident"—read by the agent every run. Without skills, the loop re-derives your whole project from zero each cycle; with them, understanding compounds instead of resetting (*"Skills, so you stop explaining your project every single time"*).
    
- **Skill vs. plugin distinction:** A skill is the authoring format; a plugin is how you ship/bundle skills (and connectors) across repos or teammates—true in both Codex and Claude Code (*"Skills, so you stop explaining your project every single time"*).
    

### 6. Plugins & Connectors: Touching Real Tools

- **MCP is the shared substrate:** Connectors let the agent read an issue tracker, query a database, hit a staging API, or post to Slack—since both Codex and Claude Code speak MCP, a connector built for one "usually just works" in the other. This is the difference between an agent that says "here is the fix" and a loop that opens the PR, links the ticket, and pings the channel once CI is green, entirely on its own (*"Plugins and connectors, the loop touches your real tools"*).
    

### 7. Sub-Agents: Keep the Maker Away From the Checker

- **The single most useful structural move in a loop:** The model that wrote the code is "way too nice grading its own homework"—a second agent, with different instructions and sometimes a different model, catches what the first talked itself into. Codex subagents are defined as TOML in `.codex/agents/` (name, description, instructions, optional model/reasoning-effort—e.g., a strong model on high effort for a security reviewer, a fast read-only model for an explorer); Claude Code mirrors this with subagents and agent teams passing work between them. The usual split: one explores, one implements, one verifies against spec (*"Sub-agents, keep the maker away from the checker"*).
    
- **Why this matters specifically inside a loop (not just a single session):** A loop runs while you aren't watching—a verifier you actually trust is the only reason you can walk away. Sub-agents burn more tokens (each does its own model/tool work), so spend them where a second opinion is worth paying for. `/goal`'s stop-condition check is this same maker/checker split applied to *deciding when the loop itself is done* (*"Sub-agents, keep the maker away from the checker"*).
    

### 8. A Worked Example: What One Loop Looks Like End to End

- **The assembled shape Osmani actually runs:** An automation runs every morning, calling a triage skill that reads yesterday's CI failures, open issues, and recent commits, writing findings to a markdown file or Linear board. For each finding worth acting on, the thread opens an isolated worktree, sends a sub-agent to draft the fix, and a second sub-agent reviews that draft against project skills and existing tests. Connectors let the loop open the PR and update the ticket; anything it can't handle lands in a triage inbox for a human. The state file is the spine—remembering what was tried, what passed, what's still open—so the next morning's run picks up exactly where the prior one stopped. The key point: this was designed *once*; none of the individual steps were prompted (*"What one loop looks like"*).
    

### 9. What the Loop Still Doesn't Do for You

- **Verification stays on you:** A loop running unattended is also a loop making mistakes unattended—splitting a verifier sub-agent from the maker is meant to make "it's done" mean something, but "done" remains a claim, not a proof. Osmani repeats his standing line: "your job is to ship code you confirmed works" (*"What the loop still does not do for you"*).
    
- **Understanding still rots if you let it:** The faster a loop ships code you didn't write, the larger the gap between what exists and what you actually understand—**comprehension debt**—and a smoother loop just grows that debt faster unless you actually read what it produced (*"What the loop still does not do for you"*).
    
- **The comfortable posture is the dangerous one:** Once a loop runs itself, it's tempting to stop having an opinion and just accept whatever comes back—what Osmani elsewhere calls **cognitive surrender**. Designing the loop with judgment is the cure; designing it to avoid thinking is the exact same action with the opposite result (*"What the loop still does not do for you"*).
    

### 10. The Closing Argument: Build the Loop, Stay the Engineer

- **Two people, identical loop, opposite outcomes:** One person uses a loop to move faster on work they understand deeply; another uses the same loop to avoid understanding the work at all. "The loop doesn't know the difference. You do." That's why loop design is *harder* than prompt engineering, not easier—Cherny's underlying point isn't that the work got easier, it's that the leverage point moved (*closing*).
    
- **Osmani's own stance:** He's genuinely building loops, but not giving up direct prompting—finding the right balance matters more than committing fully to either mode. His closing instruction: "Build the loop. But build it like someone who intends to stay the engineer, not just the person who presses go." (*closing*).
    

[Loop Engineering](https://addyosmani.com/blog/loop-engineering/)

This article directly covers Addy Osmani's breakdown of loop engineering—the five structural primitives (automations, worktrees, skills, plugins/connectors, sub-agents) plus external state/memory that both Codex and Claude Code now ship natively, a concrete end-to-end worked loop example, and why verification, comprehension debt, and the temptation toward cognitive surrender get sharper, not easier, as loops become more capable.
