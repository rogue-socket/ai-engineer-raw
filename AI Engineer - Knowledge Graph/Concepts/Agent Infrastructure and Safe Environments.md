---
type: concept
status: active
tags: ["kg/topic", "topic/infrastructure", "topic/agent-safety"]
---
# Agent Infrastructure and Safe Environments

## Core idea

Agent-scale execution requires isolated environments, controlled credentials, and infrastructure that handles concurrent work.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/repository-write-quorum|Repository-wide write quorum]]. GitHub's write quorum connects durable acknowledgments and replica consistency.
- [[AI Engineer - Knowledge Graph/Graph/Entities/stripe-claimable-sandbox|Stripe claimable sandbox]]. Stripe assigns short-lived test environments to a specific use.
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-test-containment|Containment for authorized agent testing]]. Shopify's containment layer links isolation, access control, and independent oversight.

## Implications and trade-offs

Examples include per-reference Git quorums, claimable payment test environments, and production security testing with layered containment. Their controls address different risks and are not interchangeable.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/Agent Environments and Isolation|Agent Environments and Isolation]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Autonomy and Safety|Agent Autonomy and Safety]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]

## Sources by category

### AI Engineering

- [[AI Engineer - Structured/Cyber Chaos Monkey — Dan Scofield, Shopify|Cyber Chaos Monkey — Dan Scofield, Shopify]]
- [[AI Engineer - Structured/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil]]
- [[AI Engineer - Structured/Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub|Building Git Infrastructure for Agent-Scale Development — Brian Celenza, Eleanor White, Victoria Dye, GitHub]]

### Developer Guide

- [[AI Engineer - Structured/Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil|Build the Workshop Before the Software Factory (Developer Guide) — Armin Ronacher, Earendil]]
- [[AI Engineer - Structured/Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe|Claimable Sandboxes: Frictionless Stripe Accounts for Agents — Mathew Varughese, Cara Mecozzi, Stripe]]
