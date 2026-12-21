---
type: concept
status: active
aliases:
  - context engineering
  - skills
  - prompting
tags: ["kg/topic", "topic/context-engineering", "topic/agent-skills", "topic/prompt-optimization"]
---
# Context, Skills, and Prompting

## Definition

The information and guidance supplied to an agent: repository rules, skills, tool descriptions, examples, retrieved context, and task instructions.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-context-loading|Agent context loading]]. Route static and on-demand context according to when it is needed.
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]]. Trace discovery metadata, full skill instructions, and reference loading.
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-context-pointer|Pocock context pointer]]. Use an in-context pointer to say what external material exists and when it matters.

## Design principles

- Put only non-obvious, exact, or repository-specific knowledge into persistent instructions.
- Evaluate a skill with and without the skill; do not assume more context helps.
- Use progressive disclosure and relevant tools to avoid a single oversized prompt.
- Move recurring behavioral requirements into code or checks when feasible.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[Agent Evaluation and Observability]]
- [[Verification and Guardrails]]
- [[Human Role and Specification Layers]]
- [[Agent Harnesses and Runtime]]

## Evidence

- [[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Intel]] supplies the with/without evaluation method and four-outcome matrix.
- [[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Anthropic]] recommends trimming obvious or urgent-sounding rules.
- [[AI Engineer - Structured/The Sweet Side of the Bitter Lesson — Thariq Shihipar, Independent|Shihipar]] favors MCP, skills, and progressive disclosure over bash-only interaction.
- [[AI Engineer - Structured/Andrej Karpathy "99% Use AI & LLMs Wrong" (Here’s How He Does It)|Karpathy]] treats the context window as working memory and recommends resetting it at task boundaries.
- [[AI Engineer - Structured/Full Walkthrough Workflow for AI Coding — Matt Pocock|Matt Pocock]] distinguishes context’s productive “smart zone” from accumulated context sediment.
- [[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Skill-pack comparison]] recommends risk-scaled skill usage rather than loading every rule by default.
