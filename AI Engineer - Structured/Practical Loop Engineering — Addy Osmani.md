---
title: Practical Loop Engineering — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Practical Loop Engineering — Addy Osmani

## Overview

Osmani runs 5–10 agents in parallel daily, fully delegating tasks with clear stopping conditions while watching more closely over anything sensitive. He grounds this in **loop engineering**—"an autonomous, self-correcting feedback cycle where an AI agent repeatedly acts, tests its results and adjusts its approach until a specific goal is met"—and walks through Claude Code's two core primitives (`/goal` and `/loop`), how the Claude Code team frames four tiers of loops, and his own daily workflow triaging an 80,000-star open-source repo's PR/issue volume with them.

## Topics covered

- 1. From Hand-Rolled Bash Loops to Built-In Primitives
- 2. The Claude Code Team's Four Loop Tiers
- 3. Goal vs. Loop in Practice
- 4. What Gets Delegated, and What Gets Watched
- 5. His Daily Workflow: Triaging an 80,000-Star Repo
- 6. Where Loop Engineering Doesn't Fit
- 7. Practical Fine Print

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-practical-loop-engineering|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of **Practical Loop Engineering** (`[https://addyosmani.com/blog/practical-loop-engineering/](https://addyosmani.com/blog/practical-loop-engineering/)`), written by **Addy Osmani**, published on **2026-08-14** on addyosmani.com (originally on his Substack), focusing on Claude Code, prompting/goal-setting, harnesses/scaffolding, and verification for running autonomous agent loops day to day.

### High-Level Overview

Osmani runs 5–10 agents in parallel daily, fully delegating tasks with clear stopping conditions while watching more closely over anything sensitive. He grounds this in **loop engineering**—"an autonomous, self-correcting feedback cycle where an AI agent repeatedly acts, tests its results and adjusts its approach until a specific goal is met"—and walks through Claude Code's two core primitives (`/goal` and `/loop`), how the Claude Code team frames four tiers of loops, and his own daily workflow triaging an 80,000-star open-source repo's PR/issue volume with them.

### 1. From Hand-Rolled Bash Loops to Built-In Primitives

- **Before primitives existed:** Early loop engineering meant hand-rolling your own bash loop—Osmani references the community's experimentation with Geoff Huntley's "Ralph loop" earlier in the year, largely on personal projects where hitting a wall cost little (*"Before the primitives were primitives"*).
    
- **Nuance remains despite better tooling:** Even with Claude Code/Codex primitives now reliable enough to lean on, an unattended loop with a poorly defined end goal or constraints can still leave you in a bad state—which is why using it on an evergreen, user-less codebase is a very different risk profile than using it on a brownfield bank codebase (*"Before the primitives were primitives"*).
    

### 2. The Claude Code Team's Four Loop Tiers

- **The agentic loop (manual, every prompt):** You direct each turn—Claude gathers context, acts, checks its work, repeats if needed, and responds; you then manually review and write the next prompt (*"How the Claude Code team frames loops"*).
    
- **Goal-based loops (`/goal`):** For tasks where a single turn isn't enough, `/goal` defines what "done" looks like so Claude doesn't self-determine "good enough" and stop early. An evaluator model checks the stated condition each time Claude tries to stop, sending it back until the goal is met or a turn limit is hit—deterministic criteria (test pass counts, score thresholds) work best, e.g. `/goal get the homepage Lighthouse score to 90 or above, stop after 5 tries` (*"How the Claude Code team frames loops"*).
    
- **Time-based loops (`/loop`):** For recurring work where the task stays fixed but inputs change (e.g., summarizing Slack messages every morning) or work that depends on polling an external system (e.g., checking a PR for new review comments or CI failures) — `/loop 5m check my PR, address review comments, and fix failing CI`. `/loop` runs locally and stops if you turn your machine off; `/schedule` moves the loop to the cloud (*"How the Claude Code team frames loops"*).
    
- **Proactive loops (top rung):** Triggered by an event or schedule with no human present in real time; each task exits when its own goal is met, while the routine itself runs until manually turned off. Best for recurring streams of well-defined work (bug reports, issue triage, migrations, dependency upgrades), typically routing most of the routine to smaller/faster models and reserving the most capable model for genuine judgment calls (*"How the Claude Code team frames loops"*).
    
- **A reusable verification skill (quoted in full):** A `verify-frontend-change` skill the Claude Code team ships is designed to move "did this actually work?" checking from a human into the agent's own loop: start the dev server, interact with the change directly (click, confirm state change, screenshot before/after), check the browser console for zero new errors, and run a Chrome DevTools MCP performance trace / Core Web Vitals audit—re-running from step 1 on any failure rather than handing back partially verified work (*"How the Claude Code team frames loops"*).
    

### 3. Goal vs. Loop in Practice

- **`/goal` for provably-done work:** Used for a specific piece of work carried to completion against an independent evaluation check—e.g., running through the last 10 GitHub issues, or "make this page load 50% faster." Osmani notes results are mixed; it's inherently experimental, and being more specific about which tooling verifies success helps (*"Goal"*).
    
- **`/loop` as a cron-like scheduler:** Best for polling logs, monitoring external state, or any task you find yourself doing on a repeating cadence (*"Loop"*).
    
- **Example `/goal` with hard, falsifiable constraints:**
  ```
  /goal Refactor the data-fetching layer in Dashboard.tsx until Lighthouse
  performance score is >= 92 and LCP is under 1.8s as shown by the Lighthouse
  CLI output. Do not change the public API of any hooks. Each turn must
  improve at least one reported metric; abort if two consecutive turns show
  no improvement. Stop after 10 turns.
  ```
  (*"Goal"*)
    

### 4. What Gets Delegated, and What Gets Watched

- **Risk-tiered delegation:** Safer tasks (write docs for a feature just implemented, double-check test coverage) get more autonomy; anything touching authentication, security, or finance—or anything where even a good spec/stopping condition still leaves meaningful room for error—gets watched closely (*"What I delegate, and what I watch"*).
    
- **The agent that did the work shouldn't grade the work:** One sub-agent drafts the change; a separate one verifies it—since the drafting agent can be confidently wrong about dimensions it wasn't asked to check (his example: an agent confident about performance, but only measured on desktop, while the actual concern was mobile) (*"What I delegate, and what I watch"*).
    
- **A personal near-miss on delegating judgment, not just the task:** Osmani asked an agent to research competitor gaps and draft local (unpushed) PRs addressing them. He read the research but not the implementations closely enough, and nearly pushed changes that would have added real complexity for users for comparatively little gain. His lesson: you can delegate the *task* without meaning to delegate the *taste and judgment* behind evaluating it—you still have to check the result against your own bar (*"What I delegate, and what I watch"*).
    
- **What the `/goal` evaluator actually checks:** It is not a quality judge—it only examines the conversation transcript to verify whether the hard, stated rules were met, nothing about whether the content is actually good (*"What I delegate, and what I watch"*).
    

### 5. His Daily Workflow: Triaging an 80,000-Star Repo

- **The problem `/loop` solved:** His open-source **Agent Skills** repo (80,000+ stars) was generating 80–90 PRs/day needing review. A simple hourly loop now handles first-pass triage: `/loop every 1h "Check the GitHub repository for any new open issues. Provide a bulleted summary of their urgency."` (*"The workflow I run every day"*).
    
- **Composing `/loop` + `/goal`:** Scheduling the check and solving the problem can be chained: `/loop every 24h "Check GitHub for issues labeled 'bug'. If one exists, use /goal to implement a fix until all local tests pass and push the branch."`—though `/goal` has real limits on how much can be crammed into one invocation (*"Combining loops and goals"*).
    
- **Where this is heading—composed primitives:** The Claude Code team's own example chains `/schedule` (hourly check for new feedback reports), `/goal` (don't stop until every report this run is triaged/actioned/responded to), skills (documenting how to verify), dynamic workflows (orchestrating triage/fix/review sub-agents, e.g. exploring three solutions in parallel worktrees with an adversarial judge), and auto mode (so the routine runs without stopping for permission) (*"How the Claude Code team frames loops"*).
    
- **Concrete triage payoff:** Combining loops and goals lets Osmani stay on top of incoming PRs/issues daily and cross-reference them against active rework (e.g., ensuring issues touching a part of the system he's redoing get closed as part of that rework, without stepping on other contributors). A good stopping condition example: auto-closing PRs/issues that violate a known contribution-guideline boundary (e.g., the project doesn't accept translation contributions because the maintainers can't maintain every language) (*"What the triage system actually does"*).
    

### 6. Where Loop Engineering Doesn't Fit

- **Loops need a falsifiable "done":** If you can't clearly define what done/good means, loop engineering is probably the wrong pattern. A vague goal like "keep going until this UI design is good" fails immediately—good to whom, evaluated how? Tasks needing human taste, subjective design judgment, or open-ended creative exploration aren't a good fit; tasks with a clear goal are (*"What loops don't buy you"*).
    

### 7. Practical Fine Print

- **Spinning in place:** A classic sign a loop is stuck is the same command being retried with no change in result—if the third attempt looks identical to the second, it's probably time to stop (*"The fine print"*).
    
- **Loop lifetime and scoping:** Recurring loops expire **seven days** after creation (Osmani notes he'd previously been telling people three days—corrected here). Loops are session-scoped and stop when a new conversation starts, though resuming a session with `--resume`/`--continue` restores any recurring task still inside its 7-day window. Anything that needs to outlive a session should run via `/schedule` in the cloud instead (*"The fine print"*).
    
- **Finding your first loop:** His closing heuristic—whatever check you already run by hand every morning is your first candidate loop. For him, that was the pull request pile (*"The fine print"*).
    

[Practical Loop Engineering](https://addyosmani.com/blog/practical-loop-engineering/)

This article directly covers Addy Osmani's hands-on use of Claude Code's `/goal` and `/loop` primitives—the Claude Code team's four-tier loop framework, a reusable frontend-verification skill, his daily 5–10 parallel agent workflow, a near-miss on delegating judgment along with the task, and the practical limits (falsifiable goals, 7-day loop expiry, stuck-loop detection) of running autonomous agent loops in production.
