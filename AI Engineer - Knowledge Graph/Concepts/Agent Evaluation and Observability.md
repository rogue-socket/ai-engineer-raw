---
type: concept
status: active
aliases:
  - agent evaluation
  - observability
  - agent metrics
tags: ["kg/topic", "topic/evaluation", "topic/verification"]
---
# Agent Evaluation and Observability

## Definition

The measurement of agent quality, cost, behavior, evidence, and operational outcomes so that the system can be improved deliberately.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]]. Compare how GEPA and tic-tac-toe training consume rollout scores.
- [[AI Engineer - Knowledge Graph/Graph/Entities/task-replay-evaluation|Task replay evaluation]]. Trace how production examples become repeatable checks.
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-trajectory-evaluation|Agent trajectory evaluation]]. Evaluate how an agent acted and what checks it performed.

## Design principles

- Measure task outcomes and failure modes, not just activity or token use.
- Compare interventions experimentally, including with/without context or skills.
- Preserve evidence and telemetry so reviewers can distinguish real work from plausible narration.
- Use metrics to identify the next bottleneck in the operating loop.

## Connected concepts

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]
- [[Verification and Guardrails]]
- [[Context, Skills, and Prompting]]
- [[Multi-Agent Reliability]]
- [[Agentic Software Factory]]

## Evidence

- [[AI Engineer - Structured/Your SKILL.md Is 70% Stuff the Model Already Knows - Nikolay Petrov, Intel|Intel]] evaluates skill value through controlled comparisons.
- [[AI Engineer - Structured/225,000 Lines of Tests, Written and Merged by Agents - Kush Agrawal, Duolingo|Duolingo]] tracks coverage, CI failures, review outcomes, and recurring agent failures.
- [[AI Engineer - Structured/Every Company Is Building Agents That Can't Work Together - Justin Schroeder, Standard Agents|Standard Agents]] exposes thread-level request and token/cache inspection.
- [[AI Engineer - Structured/Thinner Agents on a Smarter Substrate The Ontology-based Semantic Layer — Emil Eifrem, Neo4j|Neo4j]] treats runtime execution traces as shared learning signals across agents.

- [[AI Engineer - Structured/How to Build a Software Factory That Improves Itself - Zach Lloyd, Warp|Warp]] combines online scoring, execution traces, and curated task replay to compare quality, speed, and cost.
- [[AI Engineer - Structured/RL Environments Explained- How AI Agents Learn Real-World Work — Brendan Foody, Mercor|Mercor]] compares automated rubric scores with expert judgments across sampled attempts.
- [[AI Engineer - Structured/Let LLMs Wander- Engineering RL Environments — Stefano Fiorucci, deepset|Stefano Fiorucci]] uses rollout inspection to detect strategies that exploit predictable opponent behavior.
- [[AI Engineer - Structured/RL Environments at Scale — Will Brown, Prime Intellect|Will Brown]] separates diagnostic metrics from the reward used to train the agent.
- [[AI Engineer - Structured/How to Train Your Agent- Building Reliable Agents with RL — Kyle Corbitt, OpenPipe|Kyle Corbitt]] uses prompted baselines and rollout inspection to check whether reward gains reflect better task performance.
- [[AI Engineer - Structured/Modern Post-Training- A Deep Dive — Will Brown, Prime Intellect|Will Brown’s post-training workshop]] uses group-level rewards to compare successful attempts and reward conciseness.
- [[AI Engineer - Structured/7 Agent Orchestration Patterns Backed by Research — YK Sugi, CS Dojo|YK Sugi]] uses a repeatable evaluator to compare independent attempts in best-of-N workflows.
- [[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Daniel Han]] tracks answer correctness and formatting separately when evaluating a GRPO run.
- [[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Lakshya Agrawal]] uses diagnostic traces to guide candidate revisions and human annotations to improve judge prompts.
