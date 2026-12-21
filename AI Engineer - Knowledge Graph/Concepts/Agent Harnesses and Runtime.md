---
type: concept
status: active
aliases:
  - agent harness
  - agent runtime
tags: ["kg/topic", "topic/agent-harnesses", "topic/context-engineering"]
---
# Agent Harnesses and Runtime

## Definition

The execution layer that connects a model to context, tools, environment, memory, lifecycle controls, and outcomes.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]]. Open the shared runtime concept and its links to tools, state, and checks.
- [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-dispatch-resolver|GSD runtime role dispatch resolver]]. GSD resolves roles against host capability and reconciles artifacts when completion signals are unreliable.
- [[AI Engineer - Knowledge Graph/Graph/Entities/durable-agent-execution|Durable agent execution]]. Checkpointing allows long runs to suspend and resume.

## Design principles

- Treat the harness as a product: it shapes agent reliability as much as the model does.
- Separate portable execution semantics from host-specific storage or infrastructure.
- Expose lifecycle events, observability, and composable interfaces instead of burying them in prompts.
- Support multiple working surfaces without losing shared context.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[Domain-Scoped and Composable Agents]]
- [[Agent Environments and Isolation]]
- [[Multi-Agent Reliability]]
- [[Context, Skills, and Prompting]]

## Evidence

- [[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Standard Agents]] proposes typed threads, tools, hooks, effects, and runtime contracts.
- [[AI Engineer - Structured/The Future Is Domain-Specific Agents — Justin Schroeder, Standard Agents|Schroeder on domain-specific agents]] packages a specialist with hooks, execution rules, artifact storage, and a sandbox.
- [[AI Engineer - Structured/New Ways of Working with Codex — Dominik Kundel & Charlie Guo, OpenAI|Codex]] presents a harness across local, cloud, Slack, and ChatGPT surfaces.
- [[AI Engineer - Structured/40x More Merged PRs With 2.7x the Engineers — Walden Yan, CPO, Cognition|Cognition]] makes the environment and repair loop part of the harness.
- [[AI Engineer - Structured/Build Your Own AI Software Factory with Claude Code|ZazenCodes]] shows a deliberately small, inspectable harness built from skills, Markdown state, dashboards, and worktrees.
- [[AI Engineer - Structured/Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley|UC Berkeley]] separates model proposal from harness execution and validation.
- [[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Will Brown on Verifiers V1]] composes task sets, harnesses, and runtimes, then routes inference through the same harness interface for evaluation and training.

## What changes outcomes

[[AI Engineer - Structured/My Last Video About AI Harnesses — Theo Browne, t3.gg|Theo Browne on harnesses]] distinguishes the human interface from the runtime that executes the model’s requests. A model picker can change the runtime as well, so compare capabilities and behavior across the specific model–harness pair.

Osmani reports results from changing the harness while holding the model fixed. Ronacher describes growing capability with a largely stable toolset as models improved. These observations isolate different variables. Use representative tasks to test whether the current bottleneck is the model, the harness, or their interaction.

- [[AI Engineer - Structured/The New Software Lifecycle — Addy Osmani|Osmani on the software lifecycle]]
- [[AI Engineer - Structured/Build the Workshop Before the Software Factory (AI Engineering) — Armin Ronacher, Earendil|Ronacher on the workshop and harness]]

## Workflow and skill-pack examples

- [[AI Engineer - Structured/GSD Core Architecture- A Bottom-Up Analysis — OpenGSD, open-gsd-gsd-core|GSD Core architecture]] uses fresh worker contexts and a typed contract for file-backed state across sessions.
- [[AI Engineer - Structured/Pstack Architecture- A Bottom-Up Analysis — Lauren Tan, cursor-plugins|Pstack architecture]] routes playbooks through a worker contract and keeps model selection in a separate policy.
