---
type: kg-entity
kg_id: git-worktree
entity_kind: technology
aliases: ["Git worktree"]
tags: ["kg/technology", "topic/orchestration", "topic/infrastructure"]
---
# Git worktree

Separate checkout that shares Git repository history with other checkouts.

## Outgoing

- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/same-checkout-conflict|Same-checkout write collision]] · description · scope = Checkout writes are isolated. Changes can still conflict at merge. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-ce7b39419b19|Loop Engineering]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code|Claude Code]] **uses** this entity · description · scope = Git command, launch flag, or subagent setting. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-d33eed87e780|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/codex-harness|Codex harness]] **uses** this entity · description · scope = Built-in worktree per thread as described. · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-bdcfe7de2474|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/loop-engineering|Loop engineering]] **uses** this entity · definition · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-f464891e6680|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-loop-isolate|Isolate selected repair]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/osmani-loop-engineering#^a-8406fa6ed224|Loop Engineering]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-isolate|Create isolated worktree in sandbox]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/pocock-full-coding-workflow#^a-383b5bf7710e|Full Walkthrough Workflow for AI Coding]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-cleanup-worktrees|Pstack worktree cleanup playbook]] **uses** this entity · description · requirement = Protect active and uncommitted checkouts and pause for a person if needed. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-d17dbcac92d7|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-repo-factory|ZazenCodes repository-local factory]] **uses** this entity · reported · scope = One checkout per parallel session, demonstrated with separate tmux panes. · [[AI Engineer - Knowledge Graph/Graph/Sources/zazencodes-repo-local-factory#^a-e0f9be04c1d6|Build Your Own AI Software Factory with Claude Code]]
