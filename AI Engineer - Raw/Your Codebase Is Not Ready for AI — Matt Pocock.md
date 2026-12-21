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
