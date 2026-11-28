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
source_url: "https://www.youtube.com/watch?v=yzx4IuEh_tU"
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

## Source

[Original source](https://www.youtube.com/watch?v=yzx4IuEh_tU)
