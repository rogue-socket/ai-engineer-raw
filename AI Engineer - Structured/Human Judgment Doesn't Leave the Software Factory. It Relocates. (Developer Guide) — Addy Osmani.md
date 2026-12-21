---
title: Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer
  Guide) — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
---
# Human Judgment Doesn't Leave the Software Factory. It Relocates. (Developer Guide) — Addy Osmani

## Overview

Running dozens of agent sessions doesn't change a basic fact: a single person's cognitive bandwidth doesn't scale the way agent throughput does. Osmani walks through what his actual day-to-day looks like juggling production client work and personal projects, the concrete mistakes he's made running parallel sessions, and why understanding a feature you approved can quietly rot even when you were the one who reviewed it.

## Topics covered

- 1. What Osmani's Own Day-to-Day Looks Like
- 2. Cognitive Bandwidth Doesn't Scale With Agent Count
- 3. Deciding What Deserves to Exist
- 4. The Feature He Had to Relearn
- 5. What Parallel Work Does to Understanding

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Loops and Factory Operations|Agent Loops and Factory Operations]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Expertise and AI Adoption|Human Expertise and AI Adoption]]

See the companion edition from the same source, [[AI Engineer - Structured/Human Judgment Doesn't Leave the Software Factory. It Relocates. (AI Engineering) — Addy Osmani|AI Engineering]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/osmani-human-judgment-practice|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

Here is a detailed breakdown of the developer-practice half of **Human judgment doesn't leave the software factory. It relocates.** (`[https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)`), written by **Addy Osmani**, published on **2026-08-21** on addyosmani.com (originally on his Substack). This half covers the personal, day-to-day practices Osmani uses while running many parallel agent sessions; the systems/architecture half of this same article (verification budgets, run taxonomies, autonomy-as-a-dial, the factory-design principles) is covered in the companion **AI Engineering** copy of this note.

### High-Level Overview

Running dozens of agent sessions doesn't change a basic fact: a single person's cognitive bandwidth doesn't scale the way agent throughput does. Osmani walks through what his actual day-to-day looks like juggling production client work and personal projects, the concrete mistakes he's made running parallel sessions, and why understanding a feature you approved can quietly rot even when you were the one who reviewed it.

### 1. What Osmani's Own Day-to-Day Looks Like

- **A "lights-on" factory running real and personal work side by side:** Cloud tasks split between production client work (real auth, payments, subscriptions—genuine risk requiring tests/constraints/quality checks) and lower-stakes personal projects (open source, book companion sites, tools)—often sharing nothing but the tool used to build them (*"What my day looks like now"*).
    
- **Generating code isn't the hard part anymore:** Given enough context, agents can implement, test, inspect failures, and revise. The actual work is getting to a place where enough human taste is encoded into the environment that human attention can be reserved for where it's needed most—not reading every line of a volume of code that was never realistic for humans to fully review in the first place (*"What my day looks like now"*).
    

### 2. Cognitive Bandwidth Doesn't Scale With Agent Count

- **Agents parallelize; your attention doesn't:** Running dozens/hundreds of agents doesn't scale your own cognitive bandwidth, risking what Osmani calls **comprehension debt**. He ties this to the older engineering-culture discussion of context-switching cost (the "someone walked up to your desk" flow-state tax)—except now it's self-inflicted across 5–10 simultaneous project sessions (*"My cognitive bandwidth does not scale with the agents"*).
    
- **Optimize for the reviewer, not just throughput:** Since every approach still routes its output to one person's attention eventually, the real question is how much cheaper the factory makes the decisions a human still has to make (*"My cognitive bandwidth does not scale with the agents"*).
    
- **A concrete wrong-project mistake:** Osmani describes accidentally pasting a dark-mode prompt meant for one project into a different project's session—illustrating exactly the kind of mistake that should be designed out, not just apologized for after the fact (*"A wrong-project mistake"*).
    

### 3. Deciding What Deserves to Exist

- **Reviving old projects raises the same judgment question, not a new one:** Agents make it trivial to finish long-abandoned weekend projects (get it building again, patch dependencies/vulnerabilities, add missing tests, modernize the UI stack)—but doing so still surfaces the human question of whether the project deserves to exist, who it's for, and whether it's worth maintaining once shipped, even to five users (*"Which old projects deserve another life?"*).
    

### 4. The Feature He Had to Relearn

- **Green tests ≠ understood system:** Osmani merged a "favoriting" feature after its tests passed and a quick manual browser check looked fine. Returning days later to make a small UI tweak, he found he could no longer explain how the feature actually worked—his own understanding hadn't kept pace with code he'd approved. He had to rebuild his mental model from scratch, step by step, before he could safely guide the agent on the tweak (*"The feature I had to relearn"*).
    

### 5. What Parallel Work Does to Understanding

- **Parallel sessions multiply cold mental models, not just review volume:** Running 5–10 concurrent sessions means several mental models go cold while attention is elsewhere; context compaction erases the "why" behind rejected approaches, and code typically preserves a decision without preserving the reasoning behind it (*"What parallel work does to understanding"*).
    
- **A practical mitigation:** Explicitly ask the agent to record its trajectory and interesting lessons about how it approached a problem—optionally committed to the repo, kept local, or shared with a team—so that reasoning survives past the session rather than relying on memory or scrollback (*"What parallel work does to understanding"*).
    

[Human judgment doesn't leave the software factory. It relocates.](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)

This half of the article directly covers Addy Osmani's personal practices for staying oriented while running many parallel agent sessions: the cognitive-bandwidth limit, a concrete wrong-project mistake, the judgment question of reviving old projects, a feature he had to relearn after merging it too quickly, and why parallel work erodes understanding faster than it erodes review time.
