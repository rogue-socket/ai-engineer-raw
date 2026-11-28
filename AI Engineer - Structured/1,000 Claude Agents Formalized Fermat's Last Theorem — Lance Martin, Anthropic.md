---
title: 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic
category: AI Engineering
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://youtu.be/wrfbI5eyLAI"
---
# 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin, Anthropic

## Overview

**Lance Martin** of Anthropic tells two stories about pushing Claude's frontier capabilities: a **multi-agent** story, where a team of **1,000 Claude (Fable 5.2) agents** formalized Fermat's Last Theorem in **Lean** over ~30 hours using nothing but Git and a SQL database—no domain-specific harness and no human steering on the solution—and a **memory** story about how stronger models know what to write down, read back, and later "dream" over to fix mistakes and build durable knowledge [[00:24](https://youtu.be/wrfbI5eyLAI?t=24)], [[02:28](https://youtu.be/wrfbI5eyLAI?t=148)], [[03:08](https://youtu.be/wrfbI5eyLAI?t=188)], [[07:19](https://youtu.be/wrfbI5eyLAI?t=439)].

## Evidence and implications

- Martin contrasts an earlier proof effort that used specialized coordination scaffolding with a follow-up run in which one lead and 999 helpers worked in isolated environments with Git and a database. Lean provides a mechanically checkable result, which limits how far the example generalizes to work without a clear verifier.
- The lead created tables for assignments, progress, and completed work. The case separates coordination aids the agents built for themselves from the runtime and monitoring controls supplied by the experiment.
- The memory experiments separate session transcripts, notes, and later consolidation. In the reported company-data benchmark, a maintained wiki and raw search worked better together than either alone.

## Topics covered

- 1. From a Dozen Agents + a Domain Harness to 1,000 Agents + Bare Primitives
- 2. Emergent Coordination: The Lead Agent Builds Its Own Tools
- 3. Memory: "Understood Backwards, Lived Forwards"
- 4. "Dreaming": Reflecting Over Memory to Fix and Build It

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Memory and Knowledge Consolidation|Agent Memory and Knowledge Consolidation]]
- [[AI Engineer - Knowledge Graph/Concepts/Multi-Agent Reliability|Multi-Agent Reliability]]

## Source correction

The run used one lead agent and **999 helpers**, for 1,000 total. [AI Engineer’s talk page](https://ai.engineer/talks/wrfbI5eyLAI-1-000-claude-agents-formalized-fermats-last)

## Source

[Original source](https://youtu.be/wrfbI5eyLAI)
