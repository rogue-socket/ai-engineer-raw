---
type: concept
status: active
aliases:
  - agent safety
  - permissions
  - autonomy
---
# Agent Autonomy and Safety

## Definition

The boundary-setting process that gives agents room to act while preventing unacceptable access, data exposure, or irreversible effects.

## Design principles

- Use reversibility to decide which decisions agents may make autonomously.
- Combine permissions, deny rules, sandboxing, least authority, and review; no one layer is sufficient.
- Treat agent outputs and claimed completion as untrusted until independently verified.
- Scope both tools and domain responsibility.

## Connected concepts

- [[Verification and Guardrails]]
- [[Multi-Agent Reliability]]
- [[Domain-Scoped and Composable Agents]]
- [[Agent Environments and Isolation]]

## Evidence

- [[AI Engineer - Structured/Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic|Anthropic]] distinguishes auto mode from hard deny rules and sandbox boundaries.
- [[AI Engineer - Structured/Your Sub-Agents Are a Distributed System. Treat Them Like One. - Girish Konda, Microsoft|Microsoft]] describes at-most-once effects and explicit unknown outcomes.
- [[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Standard Agents]] argues for scoped agents rather than unrestricted general authority.
- [[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|UC Berkeley]] adds domain validation and guarded side effects to the control stack.
- [[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins|Skill-pack comparison]] recommends scaling checks and ceremony to the risk of being wrong.
