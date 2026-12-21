---
title: Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher,
  Earendil
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil

## Overview

Armin Ronacher, creator of Earendil's **Pi** coding agent, argues that **human attention remains the real bottleneck** on software quality even as models get dramatically more capable—backed by a year of his own Pi session data. This half focuses on what that means day to day: starting projects is trivially easy now, but maintaining them is not; knowing when to push back on an agent is a core skill; and staying inside your own understanding (rather than just reading an executive summary) still matters.

## Topics covered

- 1. Human Attention Is the Real Bottleneck
- 2. Knowing When to Push Back, and Staying Inside Your Understanding
- 3. Collaboration, Open Formats & Building Toward Excellence

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Infrastructure and Safe Environments|Agent Infrastructure and Safe Environments]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]

See the companion edition from the same source, [[AI Engineer - Structured/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|AI Engineering]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/ronacher-workshop-practice|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of the developer-practice half of **Build the Workshop Before the Software Factory — Armin Ronacher, Earendil** (`[https://youtu.be/JNexz3Tbiu8](https://youtu.be/JNexz3Tbiu8)`), published on **2026-11-23** by **AI Engineer** (19m 55s). This half covers Ronacher's personal practices for staying in control while delegating more to his Pi coding agent; the harness/infrastructure half of this same talk (durable agents, code mode, classifier models) is covered in the companion **AI Engineering** copy of this note.

### High-Level Overview

Armin Ronacher, creator of Earendil's **Pi** coding agent, argues that **human attention remains the real bottleneck** on software quality even as models get dramatically more capable—backed by a year of his own Pi session data. This half focuses on what that means day to day: starting projects is trivially easy now, but maintaining them is not; knowing when to push back on an agent is a core skill; and staying inside your own understanding (rather than just reading an executive summary) still matters.

### 1. Human Attention Is the Real Bottleneck

- **Starting is easy; maintaining is not:** New projects have become trivially easy to spin up (especially right after a new model drops), but maintaining them hasn't gotten easier—Ronacher's own data shows **141 Git repositories started** over the year, with only **~10–15** receiving commits on a regular (5+ day return) cadence, a pattern he says friends report too [[05:16](https://youtu.be/JNexz3Tbiu8?t=316)], [[05:23](https://youtu.be/JNexz3Tbiu8?t=323)], [[06:19](https://youtu.be/JNexz3Tbiu8?t=379)], [[06:48](https://youtu.be/JNexz3Tbiu8?t=408)], [[07:03](https://youtu.be/JNexz3Tbiu8?t=423)].
    
- **Even full automation needs a reason to keep running:** A friend fully automated an open-source project's issue triage/review/commit loop to remove the human bottleneck entirely—then turned it off once he personally stopped caring about the project, showing that attention (not automation capacity) ultimately decides whether something stays alive [[07:17](https://youtu.be/JNexz3Tbiu8?t=437)], [[07:33](https://youtu.be/JNexz3Tbiu8?t=453)], [[07:41](https://youtu.be/JNexz3Tbiu8?t=461)].
    
- **Prompt volume is flat; agent-hours are exponential:** His own daily prompt count stayed roughly flat (~120–190/day) over the year, while total agent-active time went from under a working day to many multiples of one—an efficiency gain that only compounds if a human is still able to review and steer the output [[06:11](https://youtu.be/JNexz3Tbiu8?t=371)], [[06:19](https://youtu.be/JNexz3Tbiu8?t=379)], [[06:37](https://youtu.be/JNexz3Tbiu8?t=397)].
    

### 2. Knowing When to Push Back, and Staying Inside Your Understanding

- **Agents are rewarded for completing a goal, not for taste:** Like an RL training signal, an agent treats "did it succeed" as the metric, which doesn't guarantee the result is something you're happy with long-term—so knowing when to push back and reject an agent's approach is, in Ronacher's view, one of the three most important skills for building a workshop [[08:07](https://youtu.be/JNexz3Tbiu8?t=487)], [[08:16](https://youtu.be/JNexz3Tbiu8?t=496)], [[08:23](https://youtu.be/JNexz3Tbiu8?t=503)], [[08:32](https://youtu.be/JNexz3Tbiu8?t=512)].
    
- **"True skill" vs. "agent skill":** The same prompting system produces very different quality outcomes depending on whether an experienced engineer or a novice is driving it—illustrated by his own son's pull requests on a shared project, built with identical tooling but visibly different quality [[09:06](https://youtu.be/JNexz3Tbiu8?t=546)], [[09:13](https://youtu.be/JNexz3Tbiu8?t=553)], [[09:24](https://youtu.be/JNexz3Tbiu8?t=564)], [[09:32](https://youtu.be/JNexz3Tbiu8?t=572)].
    
- **Executive summaries instead of reading every diff:** As his own commit volume grew, Ronacher started prompting agents to generate a short executive summary (a typeset HTML page) at roughly the 70% mark, before final verification, as a deliberate checkpoint to stay oriented without reading all the generated code—while still cautioning that understanding what's being built, and moderating speed to stay within that understanding, remains genuinely valuable [[10:04](https://youtu.be/JNexz3Tbiu8?t=604)], [[10:28](https://youtu.be/JNexz3Tbiu8?t=628)], [[10:44](https://youtu.be/JNexz3Tbiu8?t=644)], [[11:07](https://youtu.be/JNexz3Tbiu8?t=667)].
    

### 3. Collaboration, Open Formats & Building Toward Excellence

- **"Wildwuchs" (uncontrolled growth) in shared formats:** Because agents can now implement any file format/protocol on demand, divergent interpretations proliferate (he cites a real-world tar-archive parsing ambiguity across implementations)—and the hard part of standards was never technical, it's getting humans to agree on what a format means and how it should be interpreted [[11:32](https://youtu.be/JNexz3Tbiu8?t=692)], [[11:45](https://youtu.be/JNexz3Tbiu8?t=705)], [[12:08](https://youtu.be/JNexz3Tbiu8?t=728)], [[12:16](https://youtu.be/JNexz3Tbiu8?t=736)], [[12:25](https://youtu.be/JNexz3Tbiu8?t=745)].
    
- **Open source collaboration is thinning, not thickening:** Despite more repos and commits overall, Ronacher sees less real human-to-human collaboration in open source, with projects fragmenting into many forks because forking is now easier than upstreaming a change—an argument for deliberately resisting the urge to just let an agent solve something alone and instead working with other people when the problem calls for it [[12:52](https://youtu.be/JNexz3Tbiu8?t=772)], [[13:11](https://youtu.be/JNexz3Tbiu8?t=791)], [[13:20](https://youtu.be/JNexz3Tbiu8?t=800)], [[13:27](https://youtu.be/JNexz3Tbiu8?t=807)].
    
- **Build toward excellence, not just more output:** He points approvingly to trends like formally verified software (acknowledging the tooling isn't fully there yet), and memory-safe/native rewrites (e.g., choosing Rust over another Electron wrapper) as examples of agents being pointed at genuinely higher engineering bars rather than just higher volume [[13:36](https://youtu.be/JNexz3Tbiu8?t=816)], [[13:44](https://youtu.be/JNexz3Tbiu8?t=824)], [[14:16](https://youtu.be/JNexz3Tbiu8?t=856)], [[14:32](https://youtu.be/JNexz3Tbiu8?t=872)].
    

[Build the Workshop Before the Software Factory talk](https://youtu.be/JNexz3Tbiu8)

This half of the talk directly covers Armin Ronacher's personal practices for staying in control of ambitious agent-assisted work: why human attention—not model capability—limits how much you can actually maintain, when to push back on an agent's approach, and how to stay oriented with executive summaries without reading every line.
