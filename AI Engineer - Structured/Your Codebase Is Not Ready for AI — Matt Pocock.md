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
