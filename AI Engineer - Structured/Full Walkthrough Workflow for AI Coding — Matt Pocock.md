---
title: "Full Walkthrough: Workflow for AI Coding"
category: Developer Guide
speaker: Matt Pocock
organization: Independent
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-04-24
duration: 1h 36m 30s
tags:
  - ai-engineering
  - coding-workflow
  - context-management
  - agent-harnesses
---
# Full Walkthrough: Workflow for AI Coding

## Overview

A full AI-coding workflow built around context hygiene, interactive alignment, vertical slices, isolated agent loops, feedback-rich architecture, and human QA.

## Central claim

AI coding does not replace software-engineering fundamentals. It amplifies the value of task sizing, clear design concepts, feedback loops, modularity, and deliberate human review.

## Key concepts and mechanisms

- **Context lifecycle:** remain in the “smart zone”; clear stale context instead of accumulating summary sediment.
- **Alignment before implementation:** use a grilling interview to surface assumptions, then capture a concise PRD.
- **Vertical slices:** create independently executable end-to-end issues instead of horizontal implementation layers.
- **Push vs. pull context:** discover skills on demand for implementation; inject critical standards directly into reviewers.
- **Day shift / night shift:** humans align and assess; agents execute isolated AFK loops with review and merge controls.

## Evidence and examples

- Explorer sub-agents isolate repository discovery and return a distilled summary.
- Sand Castle combines Docker sandboxes, Git worktrees, model routing, fresh-context review, and merge repair.
- Deep modules make interfaces easier to reason about and delegate than a fragmented file structure.

## Practical implications

Validate one run before automation, preserve a human mental model of the design, and structure work as small end-to-end increments with fast test signals.

## Limitations and open questions

The suggested context threshold and preference for clearing over compaction are workflow heuristics. Teams should test them against their models, tools, and continuity requirements.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agentic Software Factory|Agentic Software Factory]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Full Walkthrough: Workflow for AI Coding — Matt Pocock** (`[http://www.youtube.com/watch?v=-QFHIoCo-Ko](http://www.youtube.com/watch?v=-QFHIoCo-Ko)`), published on **2026-04-24** by **AI Engineer** (1h 36m 30s), focusing on coding agents, engineering setups, prompting/specs/harnesses/scaffolding, new-age developers, and how to use AI for coding.

  

### High-Level Overview

**Matt Pocock** walks through a roughly two-hour live workshop on building software with AI coding agents, arguing that classic software engineering fundamentals—task sizing, feedback loops, module design, and human judgment—matter even more with AI than treating it as a magical "specs-to-code" compiler [[00:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=38)], [[01:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=70)], [[12:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=757)], [[01:34:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5646)]. He structures his workflow around **"day shift" (human-in-the-loop alignment, scoping, and vertical slicing)** and **"night shift" (AFK agent loops, isolated sandboxes/worktrees, automated review, and human QA)** [[53:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3200)], [[01:30:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5411)], [[01:34:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5646)].

  

### 1. Context Constraints, The "Smart Zone" & Clearing vs. Compacting

- **Smart zone vs. dumb zone:** Citing Dex Horthy (Human Layer), Pocock explains that as tokens accumulate in a context window, attention relationships grow quadratically and the model degrades past roughly ~40% or ~100k tokens—regardless of whether the window advertises 200k or 1M tokens (1M mostly adds more "dumb zone" for coding, though it can help retrieval) [[03:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=194)], [[04:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=244)], [[37:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2244)], [[38:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2282)].
    
- **Prefer `/clear` over compaction ("Memento" model):** Rather than repeatedly compacting/summarizing an aging thread and accumulating context "sediment," Pocock prefers wiping context back to a clean baseline when shifting phases or topics, and watching exact token counts via a status line [[05:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=324)], [[07:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=445)], [[09:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=578)], [[10:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=636)].
    
- **Sub-agents for isolated exploration:** Delegating codebase exploration to a sub-agent (such as an `Explore` sub-agent) keeps heavy token exploration in a separate context window and returns only a distilled summary to the main thread [[17:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1058)], [[18:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1088)].
    

### 2. Prompting, Specs & The "Grill Me" Alignment Workflow

- **Why "specs-to-code" falls short:** Treating specs as a compiler where you ignore the code and only edit specs leads to misalignment and "slop" [[01:13:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4388)], [[01:13:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4409)], [[01:23:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4988)]. Drawing on Fred Brooks' _The Design of Design_, the priority first is reaching a **shared design concept** with the agent [[01:16:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4617)], [[01:17:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4638)].
    
- **`/grill-me` before `/write-a-prd`:** Starting from a rough brief (e.g., adding gamification to a course platform in `clientbrief.md`), Pocock uses a `/grill-me` skill that interviews him one question at a time with recommendations (including edge cases like retroactive backfills) to surface assumptions, followed by `/write-a-prd` to capture the destination (problem, solution, user stories, implementation/testing choices, and explicit out-of-scope items) [[14:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=845)], [[15:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=943)], [[19:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1185)], [[31:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1880)], [[58:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3503)].
    
- **Skipping doc-rot & plan-concision tricks:** Because he already aligned interactively during grilling, he often does not waste time reading or polishing the generated PRD, and he drops older "sacrifice grammar for concision" rules once he stops relying on reading long plans [[35:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2119)], [[47:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2875)], [[48:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2931)]. He also prefers closing/removing completed PRDs/issues rather than leaving stale docs that cause **doc rot** [[01:24:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5050)], [[01:24:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5093)].
    

### 3. Vertical Slices ("Tracer Bullets"), Harnesses & AFK Loops (`Sand Castle`)

- **Vertical slices over horizontal layers:** Agents naturally build horizontally (all DB/schema first, then API, then UI), delaying end-to-end feedback [[42:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2577)], [[43:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2600)]. Borrowing "tracer bullets" from _The Pragmatic Programmer_, Pocock breaks PRDs into independently grabbable vertical slice issues (a DAG/Kanban board) that touch layers end-to-end and can be worked on in parallel [[42:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2521)], [[43:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2625)], [[49:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2983)], [[50:34](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3034)].
    
- **Push vs. pull instructions:**
    
    - **Pull** (e.g., skills with descriptions) lets an implementer agent fetch conventions or workflows (such as TDD red-green-refactor) when needed without bloating baseline context [[01:28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5297)], [[01:28:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5318)], [[01:29:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5364)], [[01:07:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4020)].
        
    - **Push** injects rules directly (such as pushing coding standards to an automated code reviewer) [[01:28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5297)], [[01:29:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5364)].
        
- **Single-run vs. AFK loops & Sand Castle:** Pocock shows running a single pass (`once.sh` / `ralph-once.sh`) to observe behavior and tune prompts before looping AFK [[54:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3264)], [[55:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3344)], [[57:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3465)]. He also demos **Sand Castle**, a TypeScript harness that plans parallelizable issues, creates git worktrees inside **Docker** sandboxes, runs implement/review/merge loops (using a faster model like **Sonnet** for implementation and a stronger model like **Opus** for review, or reviewing in a fresh context so it isn't in the dumb zone), and resolves merge/type/test issues [[01:05:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3950)], [[01:29:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5396)], [[01:31:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5462)], [[01:32:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5553)].
    

### 4. Codebase Shape, Feedback Loops & The New-Age Developer

- **Feedback loops set the ceiling:** Automated type-checking and tests (like `npm run test`, `tsc`/typecheck, and TDD) give agents concrete signals so they aren't coding blind [[01:09:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4188)], [[01:10:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4206)], [[01:10:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4220)].
    
- **Deep modules & `/improve-codebase-architecture`:** Citing John Ousterhout's _A Philosophy of Software Design_, Pocock contrasts **shallow modules** (lots of small, fragmented files/mocks that trip up agents and tests) with **deep modules** (simple interfaces hiding substantial logic behind a clear test boundary) [[01:14:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4461)], [[01:14:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4490)], [[01:17:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4627)]. He runs an `/improve-codebase-architecture` skill to spot clusters/modules to deepen and test cleanly, and treats module interfaces as "gray boxes" so he can delegate internals while keeping architectural clarity in his head [[01:19:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4797)], [[01:20:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4825)], [[01:21:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4885)].
    
- **More code review & manual QA for taste:** Delegating implementation shifts developer time toward **code review** and **manual QA** (especially for UI/UX where AI lacks human visual judgment), which is where developers enforce taste and catch subtle issues rather than shipping unreviewed slop [[59:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3546)], [[01:02:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3756)], [[01:12:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4365)], [[01:13:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4409)].
    

[Full Walkthrough: Workflow for AI Coding video](https://www.youtube.com/watch?v=-QFHIoCo-Ko)

  

This video directly covers Matt Pocock's end-to-end AI coding workflow, context management, vertical-slice planning, sandboxed agent loops (`Sand Castle`), and deep-module architecture practices.