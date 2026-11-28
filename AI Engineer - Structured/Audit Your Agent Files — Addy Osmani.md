---
title: Audit Your Agent Files — Addy Osmani
category: Developer Guide
type: structured-source
extraction: source-derived
tags:
- ai-engineering
source_url: "https://addyosmani.com/blog/audit-your-agent-files/"
---
# Audit Your Agent Files — Addy Osmani

## Overview

Osmani's thesis, stated as a TL;DR: a coding agent's configuration (`CLAUDE.md`, `AGENTS.md`, skills, hooks, memory) **has a half-life**. Models improve, harnesses gain new capabilities, codebases change—but the instructions written for an older, weaker setup stay behind, accumulating as bloat that raises token cost and can actively make the agent worse. Drawing on several recent empirical studies plus his own audit of his personal setup, he argues for treating agent configuration like code: periodically audited, pruned, and justified rather than endlessly appended to.

## Evidence and implications

- Inventory configuration that loads by default, including instruction files, hooks, memory, and skills. Look for duplicated rules and workarounds whose underlying failure no longer occurs.
- Test removal on representative tasks. Compare task quality and context cost before and after so a shorter configuration does not erase a valuable safeguard.
- Keep specific local facts and verified constraints. Move situational guidance to on-demand skills and revisit configuration after material model or harness changes.

## Topics covered

- 1. Why Agent Configuration Rots
- 2. Do Personalized Skills Actually Help?
- 3. Do Context Files (`AGENTS.md`/`CLAUDE.md`) Actually Help?
- 4. What Osmani Found Auditing His Own Setup
- 5. A Practical Cadence: Audit, Then Test Removal

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]

## Source

[Original source](https://addyosmani.com/blog/audit-your-agent-files/)
