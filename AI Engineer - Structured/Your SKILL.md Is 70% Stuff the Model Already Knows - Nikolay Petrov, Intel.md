---
title: Your SKILL.md Is 70% Stuff the Model Already Knows
category: AI Engineering
speaker: Nikolay Petrov
organization: Intel
source_type: YouTube talk
source_channel: AI Engineer
video_published: 2026-11-11
duration: 14m 01s
tags:
  - ai-engineering
  - skills
  - agent-evaluation
  - prompting
---
# Your SKILL.md Is 70% Stuff the Model Already Knows

## Overview

A method for deciding whether agent skills add useful context or merely consume tokens: itemize instructions, test with and without the skill, then keep only the material that demonstrably helps.

## Central claim

Do not judge skills by intuition. Their value is empirical and usually highest for exact, non-obvious facts, constraints, and contracts—not general ideas the model already knows.

## Key concepts and mechanisms

- **Knowledge vs. steering skills:** distinguish new domain capability from a process recipe.
- **Two-arm evaluation:** compare no-skill and with-skill performance, token use, and completion time.
- **Four-outcome matrix:** already known, degraded, true new capability, or still missed.
- **Item-level diagnostics:** break instructions into testable claims before pruning or revising them.

## Evidence and examples

- The note cites a 70% general-understanding rate falling to 22% for precise details.
- Degradation is treated as a high-priority failure: the model succeeds without the skill but fails with it.
- The cited evaluation setup tested 29 skills for roughly $14 using a smaller model and a judge.

## Practical implications

Put precise, repository-specific, or contractual information into skills; measure the result. Remove redundant prose only after verifying that task quality holds.

## Limitations and open questions

An evaluation depends on task coverage, model choice, judges, and tool configuration. A skill’s apparent value can change as models and the surrounding context change.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]
- [[AI Engineer - Knowledge Graph/Concepts/Context, Skills, and Prompting|Context, Skills, and Prompting]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/petrov-skill-item-evaluation|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

Here is a detailed breakdown of **Your SKILL.md Is 70% Stuff the Model Already Knows — Nikolay Petrov, Intel** (`[http://www.youtube.com/watch?v=yzx4IuEh_tU](http://www.youtube.com/watch?v=yzx4IuEh_tU)`), published on **2026-11-11** by **AI Engineer** (14m 01s), focusing on coding agents, skills/prompts, engineering setups, harnesses/scaffolding, and how developers can use AI for coding.

  

### High-Level Overview

Intel's **Nikolay Petrov** examines how developers package repeated prompts into **agent skills** (`SKILL.md`), why a large share of skill instructions can overlap with what models already know, and how to evaluate and trim skills systematically rather than guessing [[00:00](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=0)], [[00:15](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=15)], [[01:35](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=95)], [[03:22](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=202)]. Using experiments conducted with a framework called **Document** (which evaluates agent context such as skills, `AGENTS.md`, MCPs, and tools), he shows how testing **with vs. without a skill** helps cut bloat, save context/tokens, and catch instructions that actually hurt model performance [[01:58](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=118)], [[07:28](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=448)], [[12:33](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=753)], [[13:05](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=785)].

  

### 1. Coding Agents, Skills & How to Use AI for Coding

- **From repeated prompts to skills:** Developers start by repeating prompts on new tasks and then package those workflows into skills to create repeatable, portable functionality for agents [[00:08](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=8)], [[00:15](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=15)].
    
- **Knowledge skills vs. steering/process skills:** Petrov distinguishes between skills that add _new_ domain knowledge/capabilities and "steering" or process skills that standardize a sequence of actions without necessarily introducing brand-new facts [[00:40](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=40)], [[00:49](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=49)].
    
- **Don't rely purely on "vibes" to judge skills:** Moving past gut feel ("does it work or not?"), he advocates deterministic evaluations—running **evals** across two arms (**no skill** vs. **with skill**) to compare task pass rates (e.g., 3/5 vs. 5/5 tasks solved), token usage, and completion time [[01:29](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=89)], [[01:35](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=95)], [[02:13](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=133)].
    

### 2. Prompting, Skill Auditing & Avoiding Regressions

- **Decomposing skills into testable items:** Inspired by FActScore-style itemization, Petrov breaks a skill's instructions down into concrete question-and-answer items—covering both general propositions/ideas and strict contracts/expectations—often around 25–30 items per skill [[04:00](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=240)], [[04:20](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=260)], [[04:50](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=290)].
    
- **The four-outcome matrix (what skills actually change):** Comparing answers _without_ vs. _with_ a skill across target models (ideally judged by a different model family or judge panel, with or without tools depending on what you are testing) reveals four outcomes [[05:11](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=311)], [[05:39](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=339)], [[05:58](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=358)]:
    
    1. **Already known & unaffected:** The model gets it right either way—meaning the skill adds no new knowledge there [[06:16](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=376)].
        
    2. **Degraded performance:** The model got it right _without_ the skill, but adding the skill caused a drop—a top priority to fix or prune [[06:30](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=390)], [[07:28](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=448)].
        
    3. **True new capability:** The model couldn't answer without the skill, and succeeds with it—the primary goal of knowledge skills [[06:48](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=408)].
        
    4. **Still missed:** Neither arm succeeds, signaling unclear or incomplete instructions on an important concept [[07:02](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=422)].
        
- **General concepts vs. exact specifics:** Petrov notes a sharp drop-off when checking strict accuracy versus high-level familiarity—citing a drop from **70%** general understanding down to **22%** on exact specifics (such as precise keys, parameters, values, or steps) on larger frontier models [[09:20](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=560)], [[09:54](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=594)]. Models often grasp broad concepts well, so skills are most valuable where exact details or specific contracts matter [[10:15](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=615)].
    
- **Model size differences:** Across comparisons of popular skill repositories across models, smaller models generally show lower baseline understanding of skill material than larger models (such as a larger Sonnet model), while exact novelty varies widely from skill to skill [[10:30](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=630)], [[11:24](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=684)].
    

### 3. Engineering Setups, Harnesses & Optimization Loops

- **Trim redundant instructions and validate with evals:** Rather than brute-forcing line-by-line edits blindly, use novelty/item diagnostics as an initial signal to prune redundant instructions and run evals to verify that scores hold while saving context and tokens [[03:22](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=202)], [[11:55](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=715)], [[12:22](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=742)].
    
- **Low-cost evaluation runs:** Petrov notes that running item-level checks can be relatively inexpensive—for instance, testing 29 skills cost roughly **$14** using Haiku calls with a Sonnet judge in his setup [[08:52](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=532)].
    
- **Broader context & routing considerations:** Within the **Document** framework, skill evaluation sits alongside other context surfaces (`AGENTS.md`, MCPs, tools) and touches on related factors like routing/descriptions and context impact—all aimed at making deliberate, data-backed decisions about what stays in an agent's context window [[12:33](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=753)], [[13:05](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=785)], [[13:28](https://www.youtube.com/watch?v=yzx4IuEh_tU&t=808)].
    

[Your SKILL.md Is 70% Stuff the Model Already Knows talk](https://www.google.com/search?q=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3Dyzx4IuEh_tU)

  

This video directly covers Nikolay Petrov's presentation on auditing and optimizing agent `SKILL.md` instructions and context using evaluations rather than guesswork.