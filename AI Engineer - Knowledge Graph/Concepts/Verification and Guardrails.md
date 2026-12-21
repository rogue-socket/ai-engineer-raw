---
type: concept
status: active
aliases:
  - verification
  - guardrails
tags: ["kg/topic", "topic/verification", "topic/agent-safety", "topic/evaluation"]
---
# Verification and Guardrails

## Definition

Controls that turn desired agent behavior into repeatable evidence or enforceable boundaries, rather than relying only on instructions.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-quality-gate|Software quality gate]]. Inspect candidate checks and which workflow phase they constrain.
- [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]]. Follow cases where independent evidence makes a completion claim stronger.
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart-workflow|Pstack statechart verification and rendering]]. Trace verification of a generated diagram against modeled behavior and inspect the fallback path.

## Design principles

- Prefer deterministic checks, architectural constraints, types, and lint rules over prose when a mistake recurs.
- Give agents the ability to test or inspect real behavior, not only code.
- Make review focus on behavior and artifacts where generated diffs are too large to inspect manually.
- Feed failures and reviewer findings back into the harness.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Code Review and Comprehension Debt|Code Review and Comprehension Debt]]
- [[Agentic Software Factory]]
- [[Agent Autonomy and Safety]]
- [[Agent Evaluation and Observability]]
- [[Context, Skills, and Prompting]]

## Evidence

- [[AI Engineer - Structured/Your Codebase Is Not Ready for AI — Matt Pocock|Matt Pocock on deep modules]] puts fast checks at public interfaces so a fresh agent can verify observable behavior without reconstructing the entire implementation.
- [[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|YK Sugi]] uses a fresh verifier to check the builder’s work and separate read-only reviewers for distinct concerns.

- [[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Lauren Tan, AI Engineering]] prioritizes deterministic architecture and verification over rules files.
- [[AI Engineer - Structured/225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo|Duolingo]] uses PR-scoped change checks, automated review, and a judge agent.
- [[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Anthropic]] uses hooks, CI autofix, and risk-tiered review.

- [[AI Engineer - Structured/12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory|Dex Horthy]] calls fast verification “back pressure” and highlights the asymmetry between generating output and reviewing it.

## Skill-pack examples

### AI Engineering

- [[AI Engineer - Structured/Agent Skills Architecture- A Bottom-Up Analysis — Addy Osmani, agent-skills|Agent Skills architecture]] turns requirements into structured constraints for downstream checks.
- [[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Pstack architecture]] validates that its generated diagrams retain the transitions and counterexample loops present in the model-checker trace.

### Developer Guide

- [[AI Engineer - Structured/Pstack- How a Cursor Engineer Ships Code With AI — Eric Tech|Eric Tech’s Pstack walkthrough]] pairs code-level tests with checks that exercise real user behavior in the running app.
