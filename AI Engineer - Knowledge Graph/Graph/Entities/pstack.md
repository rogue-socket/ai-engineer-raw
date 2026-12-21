---
type: kg-entity
kg_id: pstack
entity_kind: artifact
aliases: ["Pstack"]
tags: ["kg/artifact", "topic/verification"]
---
# Pstack

Tan's coding-agent plugin with tools and skills for artifact-producing workflows.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill-progressive-disclosure|Progressive disclosure for agent skills]] · description · scope = An index points to separate principle files. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-02d63d01ac26|Pstack: How a Cursor Engineer Ships Code With AI]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skills-format|Open Agent Skills format]] · description · layout = SKILL.md with YAML and optional references and scripts. Playbooks directory belongs to poteto-mode. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-4a5301b6e963|Pstack Architecture: A Bottom-Up Analysis]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-no-comments-principle|Pstack no-comments principle]] · description · motivation = Reduce confusion when commentary diverges from source. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-115513f17732|Pstack: How a Cursor Engineer Ships Code With AI]]
- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-typescript-discipline|Pstack TypeScript discipline]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-d5d387ee6518|Pstack: How a Cursor Engineer Ships Code With AI]]
- **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-benny|Pstack Benny pack]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-93311bf610fa|Pstack Architecture: A Bottom-Up Analysis]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-explicit-invocation|Pstack explicit invocation policy]] · description · exception = setup-pstack may load from user's text. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-9afdeb9eda55|Pstack Architecture: A Bottom-Up Analysis]]
- **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-separate-executable-script|Pstack versioned executable references]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-e3326b382b96|Pstack Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-poteto-mode|Pstack poteto-mode]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-c812c71d26dd|Pstack Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack principle catalog]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-c200ec71fafc|Pstack Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-statechart|Pstack statechart compiler]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-7cf1eeef40db|Pstack Architecture: A Bottom-Up Analysis]]
- **has part** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-verb-catalog|Pstack verb skill catalog]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-71b9b6652f3e|Pstack Architecture: A Bottom-Up Analysis]]
- **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/parallel-context-switching|Parallel project context switching]] · description · skills = Catch-up and plain-talk help restore project understanding. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-a3b1255dd31e|Pstack: How a Cursor Engineer Ships Code With AI]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/state-chart|State chart]] · illustration · scope = State-chart skill in the plugin. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-all-code-is-slop-2026#^a-4ad87dce8f2d|All Code Is Slop (Except Mine) — Combined]] · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-all-code-is-slop-architecture-2026#^a-f4070d4e1540|All Code Is Slop (Except Mine) — AI Engineering]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-brownfield-investigation|Pstack brownfield investigation]] · description · skills = ['how', 'why', 'teach', 'figure-out', 'show-me-your-work'] · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-98ffa77d89bc|Pstack: How a Cursor Engineer Ships Code With AI]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-cleanup-diff|Pstack cleanup-diff skill]] · description · checks = Comments, swallowed exceptions, untyped values and nesting. Check unchanged behavior with tests. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-845c5ab6712e|Pstack: How a Cursor Engineer Ships Code With AI]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-design-arena|Pstack design arena]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-4f47e65cc26a|Pstack: How a Cursor Engineer Ships Code With AI]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-potato-router|Pstack potato-mode router]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-35f99ca62d73|Pstack: How a Cursor Engineer Ships Code With AI]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-pr-lifecycle|Pstack pull request lifecycle guidance]] · description · tasks = Prepare PR, process review/CI and resolve merge conflicts. · limit claim = The speaker found less emphasis on intake from production maintenance. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-edcb64510431|Pstack: How a Cursor Engineer Ships Code With AI]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/eric-pstack-talk|Pstack: How a Cursor Engineer Ships Code With AI]] **uses** this entity · reported · context = Practitioner interpretation along six SDLC stages, not a source-code audit. · [[AI Engineer - Knowledge Graph/Graph/Sources/eric-pstack-practitioner-workflow#^a-d2cbf9720712|Pstack: How a Cursor Engineer Ships Code With AI]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] **author of** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-a858654b56ce|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-01548-snapshot|Pstack 0.15.48 analysis snapshot]] **evaluates** this entity · observation · version = 0.15.48 · license = MIT · sampling = Near-duplicate TLA+ fixtures and unit tests sampled. · [[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture#^a-f490a9f854ce|Pstack Architecture: A Bottom-Up Analysis]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-three-pack-comparison|Shocks three-pack comparison]] **compares** this entity · description · emphasis = Investigation, parallel perspectives and real verification. · [[AI Engineer - Knowledge Graph/Graph/Sources/shocks-skill-pack-comparison#^a-6801dc2dda3c|Pocock vs Pstack vs Osmani: Which Skill Pack Wins?]]
