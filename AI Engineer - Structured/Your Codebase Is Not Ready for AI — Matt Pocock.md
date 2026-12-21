---
title: "Your Codebase Is Not Ready for AI"
category: Developer Guide
speaker: Matt Pocock
source_type: YouTube talk
source_channel: Matt Pocock
video_published: "2026-02-26"
duration: "8m 50s"
source_url: https://www.youtube.com/watch?v=uC44zFz7JSM
tags:
  - developer-guide
  - software-architecture
  - testing
---
# Your Codebase Is Not Ready for AI

## Overview

Pocock argues that repository structure and test feedback shape how effectively a coding agent can navigate, change, and verify work. A fresh session needs to recover the boundaries that an experienced developer already sees.

## Key concepts and mechanisms

- Make the domain visible in the file layout. Group cohesive responsibilities and have callers use a small public interface.
- A deep module carries substantial behavior behind a simple contract. Its interface gives an agent enough information to use it, with implementation details available when needed.
- Keep interface design and important guarantees under human ownership. Test observable behavior at the boundary, then delegate implementation changes within that scope.

## Evidence and examples

- The video sketches an editor with separate thumbnail, video, and authentication responsibilities to show why a tangle of imports hides the domain map.
- Pocock suggests naming the affected modules, interface changes, and relevant checks in specs and implementation issues. He mentions Effect as one way he implements module boundaries in TypeScript.

## Practical implications

Start with one area whose behavior is hard to trace. Compare how many files a fresh session needs and how quickly a boundary test can confirm the change.

## Evidence limits

This is a design argument without benchmark results. The companion article and published transcript support the extraction.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

## Source

[Original source](https://www.youtube.com/watch?v=uC44zFz7JSM) · [Pocock’s companion article](https://www.aihero.dev/how-to-make-codebases-ai-agents-love) · [Video transcript](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf)


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/pocock-codebase-readiness|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** Developer Guide — practical, day-to-day guidance for using coding agents like Claude Code, Codex, or Cursor.

**Source:** [Your codebase is NOT ready for AI (here’s how to fix it)](https://www.youtube.com/watch?v=uC44zFz7JSM), published by Matt Pocock on 2026-02-26 (8m 50s).

**Extraction basis:** The [video transcript](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf) and Pocock’s companion article, [How To Make Codebases AI Agents Love](https://www.aihero.dev/how-to-make-codebases-ai-agents-love). The transcript supplies page references rather than timecodes.

### High-Level Overview

Pocock argues that repository structure shapes an agent’s output more than prompt tweaks or extra rules in `AGENTS.md`. A fresh session has to reconstruct where responsibilities live and how to verify changes. Unclear boundaries and slow feedback make developers do that work repeatedly, too. [Transcript, pp. 1–2](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf#page=1)

### 1. Make the repository reflect the domain

Pocock sketches a codebase with features such as thumbnail editing, video editing, and authentication. The developer sees those groups, but unrestricted cross-imports and a jumbled file layout hide them from a newcomer. He recommends making the groupings visible in the repository and routing callers through clear public interfaces. [Transcript, p. 2](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf#page=2)

### 2. Use deep modules as delegation boundaries

A *deep module*, from John Ousterhout’s *A Philosophy of Software Design*, puts substantial behavior behind a small interface. An agent can read that interface and open the internals only when its task calls for them. Pocock treats the module as a *grey box*: the developer owns the public contract, tests specify observable behavior, and the agent can change the implementation within that boundary. Humans can still inspect the implementation when performance or design judgment matters. [Companion article](https://www.aihero.dev/how-to-make-codebases-ai-agents-love)

### 3. Carry those boundaries into planning and testing

Identify the affected modules, interface changes, and verification steps when writing a PRD or implementation issue. Fast boundary tests help a fresh agent see the effects of a change. Pocock mentions Effect as one way he implements these boundaries in TypeScript. [Transcript, p. 3](https://www.usetranscribe.io/yt/uC44zFz7JSM/transcript.pdf#page=3)

### Practical implication

Pick one feature that is hard to trace. Document its public operations, add a test that exercises one important behavior through that interface, then ask the agent to make a bounded change. Check how many unrelated files it needed to inspect and how quickly it could verify the result. This is an application of Pocock’s advice. The video presents a design argument, without benchmark results.
