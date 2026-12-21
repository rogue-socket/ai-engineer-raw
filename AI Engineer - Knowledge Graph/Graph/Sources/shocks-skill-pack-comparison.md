---
type: kg-source
kg_id: shocks-skill-pack-comparison
document_key: "youtube:sU9MW8Ycq2M"
raw_sha256: b2d63bce0e909d6c283a930c3ce64a24dac54a26e3ab4e338ff28e966963184c
summary_sha256: 264f2c19ef99f37185c93674ca59bab3a1b8ee35465ff21b6cb13a1d47e92a70
source_kind: synthesis
tags: ["kg/source", "source/synthesis", "topic/agent-skills", "topic/software-design", "topic/verification"]
source_url: "https://www.youtube.com/watch?v=sU9MW8Ycq2M"
published: "2026-10-07"
---
# Pocock vs Pstack vs Osmani: Which Skill Pack Wins?

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Raw note]] · [[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Structured note]]

[Published source](https://www.youtube.com/watch?v=sU9MW8Ycq2M)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/rob-shocks|Rob Shocks]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-skill-pack-talk|Pocock vs Pstack vs Osmani: Which Skill Pack Wins?]] · reported · [[#Evidence r01|r01]] [[#Evidence r02|r02]] ^a-3262a5b63873
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-skill-pack-talk|Pocock vs Pstack vs Osmani: Which Skill Pack Wins?]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-three-pack-comparison|Shocks three-pack comparison]] · description · scope = Practitioner comparison. No controlled experiment. · [[#Evidence r02|r02]] [[#Evidence r13|r13]] [[#Evidence s01|s01]] [[#Evidence s12|s12]] ^a-06401a99d492
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-three-pack-comparison|Shocks three-pack comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] · description · emphasis = Alignment, ADRs, specs and small composable vertical slices. · [[#Evidence r02|r02]] [[#Evidence r03|r03]] [[#Evidence s03|s03]] ^a-09ec9f62e3ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-three-pack-comparison|Shocks three-pack comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] · description · emphasis = Investigation, parallel perspectives and real verification. · [[#Evidence r02|r02]] [[#Evidence r04|r04]] [[#Evidence s04|s04]] ^a-6801dc2dda3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-three-pack-comparison|Shocks three-pack comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] · description · emphasis = Define, plan, build, verify, review, ship. Specialist roles and automation commands. · [[#Evidence r02|r02]] [[#Evidence r05|r05]] [[#Evidence s05|s05]] [[#Evidence s08|s08]] ^a-206baece2ac3
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grill-me-skill|Pocock grill-me skill]] · description · [[#Evidence r03|r03]] [[#Evidence s03|s03]] ^a-0166750cdef8
- [[AI Engineer - Knowledge Graph/Graph/Entities/matt-pocock-skills|Matt Pocock skills]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/vertically-sliced-issue|Vertical slice issue]] · description · [[#Evidence r03|r03]] [[#Evidence r07|r07]] [[#Evidence s10|s10]] ^a-bf08e4234193
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-anti-rationalization-table|Osmani anti-rationalization table]] · description · example = Address rationalizations for skipping tests. · [[#Evidence r06|r06]] [[#Evidence s08|s08]] ^a-2b65345c137e
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-doubt-driven-development|Osmani doubt-driven development]] · description · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-41c561408727
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-doubt-driven-development|Osmani doubt-driven development]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/worker-verifier-separation|Worker–verifier separation]] · description · [[#Evidence r06|r06]] [[#Evidence s06|s06]] ^a-7da139c951e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-skill-pack-talk|Pocock vs Pstack vs Osmani: Which Skill Pack Wins?]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/multi-environment-isolation|Multi-environment isolation]] · recommendation · scope = Separate databases, auth and other dependencies in addition to checkouts for concurrent agents. · [[#Evidence r08|r08]] [[#Evidence s09|s09]] ^a-c8bd771bf0f6
- [[AI Engineer - Knowledge Graph/Graph/Entities/multi-environment-isolation|Multi-environment isolation]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/same-checkout-conflict|Same-checkout write collision]] · recommendation · scope = Git isolation is necessary for edits, but does not isolate other shared resources. · [[#Evidence r08|r08]] ^a-97c1cc08676f
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-skill-pack-talk|Pocock vs Pstack vs Osmani: Which Skill Pack Wins?]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/risk-matched-skill-selection|Risk-matched skill selection]] · recommendation · [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r11|r11]] [[#Evidence s02|s02]] [[#Evidence s07|s07]] [[#Evidence s11|s11]] ^a-cf65e4e85c65
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-matched-skill-selection|Risk-matched skill selection]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-blast-radius|Change blast radius]] · recommendation · modes = ['quick UI validation', 'alignment and TDD for uncertain small features', 'phased specs and verification', 'full review for irreversible work'] · [[#Evidence r09|r09]] [[#Evidence r10|r10]] ^a-04b76f7497b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-matched-skill-selection|Risk-matched skill selection]] **addresses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-configuration-decay|Agent configuration decay]] · recommendation · scope = Prune redundant prompts and skills as practice and models change. · [[#Evidence r11|r11]] ^a-b2077b8f9850
- [[AI Engineer - Knowledge Graph/Graph/Entities/shocks-three-pack-comparison|Shocks three-pack comparison]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · illustration · related heuristics = Hyrum's Law, Chesterton's fence, small commits, and exact behavioral tests. · [[#Evidence r07|r07]] [[#Evidence s10|s10]] ^a-1cd957209837
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has value** 25 skills · reported · metric = catalog count as discussed · scope = Shocks October 7, 2026 walkthrough and selection of roles. Later repository snapshot uses its own count. · [[#Evidence r05|r05]] ^a-260c3130ff0b
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-agent-skills-repo|Osmani's Agent Skills repository]] **has value** 4 review personas · reported · metric = role count as discussed · scope = Shocks October 7, 2026 walkthrough and selection of roles. Later repository snapshot uses its own count. · [[#Evidence r05|r05]] ^a-b904890a4244

## Coverage

- r01 · Raw 1–1 · Opening · [[#Evidence r01|evidence]] for [[#^a-3262a5b63873|a-3262a5b63873]]
- r02 · Raw 7–7 · High-Level Overview · [[#Evidence r02|evidence]] for [[#^a-3262a5b63873|a-3262a5b63873]] [[#^a-06401a99d492|a-06401a99d492]] [[#^a-09ec9f62e3ba|a-09ec9f62e3ba]] [[#^a-6801dc2dda3c|a-6801dc2dda3c]] [[#^a-206baece2ac3|a-206baece2ac3]]
- r03 · Raw 13–13 · 1. Comparing the Three Skill Packs: Focus & Philosophy · [[#Evidence r03|evidence]] for [[#^a-09ec9f62e3ba|a-09ec9f62e3ba]] [[#^a-0166750cdef8|a-0166750cdef8]] [[#^a-bf08e4234193|a-bf08e4234193]]
- r04 · Raw 15–15 · 1. Comparing the Three Skill Packs: Focus & Philosophy · [[#Evidence r04|evidence]] for [[#^a-6801dc2dda3c|a-6801dc2dda3c]]
- r05 · Raw 17–17 · 1. Comparing the Three Skill Packs: Focus & Philosophy · [[#Evidence r05|evidence]] for [[#^a-206baece2ac3|a-206baece2ac3]] [[#^a-260c3130ff0b|a-260c3130ff0b]] [[#^a-b904890a4244|a-b904890a4244]]
- r06 · Raw 22–22 · 2. Engineering Setups, Harnesses & Scaffolding Patterns · [[#Evidence r06|evidence]] for [[#^a-2b65345c137e|a-2b65345c137e]] [[#^a-41c561408727|a-41c561408727]] [[#^a-7da139c951e8|a-7da139c951e8]]
- r07 · Raw 24–24 · 2. Engineering Setups, Harnesses & Scaffolding Patterns · [[#Evidence r07|evidence]] for [[#^a-bf08e4234193|a-bf08e4234193]] [[#^a-1cd957209837|a-1cd957209837]]
- r08 · Raw 26–26 · 2. Engineering Setups, Harnesses & Scaffolding Patterns · [[#Evidence r08|evidence]] for [[#^a-c8bd771bf0f6|a-c8bd771bf0f6]] [[#^a-97c1cc08676f|a-97c1cc08676f]]
- r09 · Raw 31–31 · 3. How to Use AI for Coding & Prune Your Stack · [[#Evidence r09|evidence]] for [[#^a-cf65e4e85c65|a-cf65e4e85c65]] [[#^a-04b76f7497b5|a-04b76f7497b5]]
- r10 · Raw 33–33 · 3. How to Use AI for Coding & Prune Your Stack · [[#Evidence r10|evidence]] for [[#^a-cf65e4e85c65|a-cf65e4e85c65]] [[#^a-04b76f7497b5|a-04b76f7497b5]]
- r11 · Raw 35–35 · 3. How to Use AI for Coding & Prune Your Stack · [[#Evidence r11|evidence]] for [[#^a-cf65e4e85c65|a-cf65e4e85c65]] [[#^a-b2077b8f9850|a-b2077b8f9850]]
- r12 · Raw 38–38 · 3. How to Use AI for Coding & Prune Your Stack · metadata · Vault classification and direct source link.
- r13 · Raw 42–42 · 3. How to Use AI for Coding & Prune Your Stack · [[#Evidence r13|evidence]] for [[#^a-06401a99d492|a-06401a99d492]]
- s01 · Structured 20–20 · Overview · [[#Evidence s01|evidence]] for [[#^a-06401a99d492|a-06401a99d492]]
- s02 · Structured 24–24 · Central claim · [[#Evidence s02|evidence]] for [[#^a-cf65e4e85c65|a-cf65e4e85c65]]
- s03 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-09ec9f62e3ba|a-09ec9f62e3ba]] [[#^a-0166750cdef8|a-0166750cdef8]]
- s04 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-6801dc2dda3c|a-6801dc2dda3c]]
- s05 · Structured 30–30 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-206baece2ac3|a-206baece2ac3]]
- s06 · Structured 31–31 · Key concepts and mechanisms · [[#Evidence s06|evidence]] for [[#^a-41c561408727|a-41c561408727]] [[#^a-7da139c951e8|a-7da139c951e8]]
- s07 · Structured 32–32 · Key concepts and mechanisms · [[#Evidence s07|evidence]] for [[#^a-cf65e4e85c65|a-cf65e4e85c65]]
- s08 · Structured 36–36 · Evidence and examples · [[#Evidence s08|evidence]] for [[#^a-206baece2ac3|a-206baece2ac3]] [[#^a-2b65345c137e|a-2b65345c137e]]
- s09 · Structured 37–37 · Evidence and examples · [[#Evidence s09|evidence]] for [[#^a-c8bd771bf0f6|a-c8bd771bf0f6]]
- s10 · Structured 38–38 · Evidence and examples · [[#Evidence s10|evidence]] for [[#^a-bf08e4234193|a-bf08e4234193]] [[#^a-1cd957209837|a-1cd957209837]]
- s11 · Structured 42–42 · Practical implications · [[#Evidence s11|evidence]] for [[#^a-cf65e4e85c65|a-cf65e4e85c65]]
- s12 · Structured 46–46 · Limitations and open questions · [[#Evidence s12|evidence]] for [[#^a-06401a99d492|a-06401a99d492]]
- s13 · Structured 50–50 · Knowledge graph · navigation · Section labels and topic links.
- s14 · Structured 51–51 · Knowledge graph · navigation · Section labels and topic links.

### Evidence r01

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Opening · lines 1–1

> Here is a detailed breakdown of **Pocock vs Pstack vs Osmani: Which Skill Pack Wins?** (`[http://www.youtube.com/watch?v=sU9MW8Ycq2M](http://www.youtube.com/watch?v=sU9MW8Ycq2M)`), published on **2026-10-07** by **Rob Shocks - Switch Dimension** (12m 54s), focusing on coding agents, engineering setups, prompting/skills/harnesses/scaffolding, and how developers use AI for coding.

### Evidence r02

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · High-Level Overview · lines 7–7

> **Rob Shocks** compares three prominent agent skill ecosystems—**Matt Pocock's** skills, **Lauren Tan's** **Pstack** (from Cursor), and **Addy Osmani's** newly open-sourced skill pack (written after moving from Google to Anthropic)—to show what each optimizes for, how they encode engineering judgment into Markdown/skills, and why developers should match ceremony/tooling to task stakes rather than running everything at once [​[00:00](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=0)], [​[00:19](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=19)], [​[01:06](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=66)], [​[09:13](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=553)], [​[10:02](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=602)].

### Evidence r03

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 1. Comparing the Three Skill Packs: Focus & Philosophy · lines 13–13

> - **Matt Pocock — Alignment & Design Concept First:** Focuses on making sure you and the agent agree on what is being built before writing code—centered on skills like `/grill-me` (relentless questioning with recommendations), ADRs/specs/tickets, thin vertical slices, and small composable skills rather than heavy frameworks [​[01:44](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=104)], [​[06:19](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=379)], [​[06:51](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=411)].

### Evidence r04

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 1. Comparing the Three Skill Packs: Focus & Philosophy · lines 15–15

> - **Lauren Tan (`Pstack`) — Proof, Investigation & Verification:** Focuses on _can you prove it works?_ Rather than heavy upfront planning skills, it emphasizes investigation, multi-modal review, and swarms/arenas for gnarly bugs, migrations, or long-running tasks—treating passing builds alone as insufficient proof until verified in practice [​[01:44](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=104)], [​[07:05](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=425)], [​[07:19](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=439)], [​[08:35](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=515)].

### Evidence r05

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 1. Comparing the Three Skill Packs: Focus & Philosophy · lines 17–17

> - **Addy Osmani — Full SDLC Lifecycle & Guardrails:** Structures work across six stages (**define, plan, build, verify, review, ship**) with 25 skills and four reviewer personas (staff engineer, test engineer, security auditor, web performance auditor), plus commands like `/build-auto`, `/constraints`, `/web-perf`, and `/code-simplify`—fitting existing teams and full production lifecycles [​[01:24](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=84)], [​[02:27](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=147)], [​[03:24](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=204)], [​[07:25](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=445)].

### Evidence r06

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding Patterns · lines 22–22

> - **Anti-rationalization tables & "doubt-driven development":** Osmani's skills include **anti-rationalization tables** that anticipate common excuses agents use to skip steps (such as claiming something is "too simple to test" or "tested manually") paired with rebuttals, alongside **doubt-driven development** (spinning up a fresh context to challenge non-trivial claims during a build) [​[03:40](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=220)], [​[05:16](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=316)].

### Evidence r07

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding Patterns · lines 24–24

> - **Classic engineering principles codified into instructions:** Across the packs, timeless engineering heuristics show up directly in agent rules—such as **Hyrum's Law** (API design), testing discipline ("if you liked it, put a test on it"), **Chesterton's fence** (don't delete code/logic until you understand why it exists), small commits, and vertical slices [​[04:21](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=261)], [​[05:38](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=338)], [​[05:57](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=357)], [​[06:05](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=365)].

### Evidence r08

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 2. Engineering Setups, Harnesses & Scaffolding Patterns · lines 26–26

> - **Isolated environments for multi-agent work:** When running multiple agents, Shocks highlights isolating not just git/code branches, but also dependent infrastructure—databases, storage buckets, functions, auth, and gateways (using branching platforms like **Neon**)—so concurrent agents don't collide or touch production resources [​[04:14](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=254)], [​[04:45](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=285)], [​[05:04](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=304)].

### Evidence r09

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 3. How to Use AI for Coding & Prune Your Stack · lines 31–31

> - **Match ceremony to risk/stakes:** Avoid installing 25 skills on every repo or running heavy multi-stage reviews for trivial changes like tweaking a button color—extra skill definitions bloat context and risk accidental auto-triggers [​[09:21](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=561)], [​[09:44](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=584)], [​[09:49](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=589)], [​[10:56](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=656)].

### Evidence r10

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 3. How to Use AI for Coding & Prune Your Stack · lines 33–33

> - **Scale rigor with task complexity:** Use quick visual checks for UI/prototyping, `/grill-me` + TDD for small/fuzzy features, phased specs/verification for larger features, and full review/doubt/security checks for high-stakes or irreversible production changes [​[10:02](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=602)], [​[10:31](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=631)].

### Evidence r11

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 3. How to Use AI for Coding & Prune Your Stack · lines 35–35

> - **Treat skill packs as textbooks, not dogma:** Borrow ideas from these packs, prune bloated `AGENTS.md`/skill files as models improve, and continuously refine your own personal/team harness when an agent makes a mistake [​[09:26](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=566)], [​[11:50](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=710)], [​[12:18](https://www.youtube.com/watch?v=sU9MW8Ycq2M&t=738)].

### Evidence r13

[[AI Engineer - Raw/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · 3. How to Use AI for Coding & Prune Your Stack · lines 42–42

> This video directly compares Matt Pocock's, Lauren Tan's (Pstack), and Addy Osmani's agent skill packs and explains how to structure coding-agent workflows and harnesses around real software engineering practices.

### Evidence s01

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Overview · lines 20–20

> A comparison of three agent-skill philosophies: alignment-first design, verification-first investigation, and full-lifecycle process guardrails.

### Evidence s02

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Central claim · lines 24–24

> There is no universally best skill pack. The right level of ceremony depends on task risk, ambiguity, reversibility, and the evidence required before shipping.

### Evidence s03

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Alignment-first:** interrogate assumptions, form a shared design concept, then build thin vertical slices.

### Evidence s04

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Proof-first:** investigate and verify in multiple modalities; a passing build is not sufficient evidence.

### Evidence s05

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Key concepts and mechanisms · lines 30–30

> - **Lifecycle-first:** define, plan, build, verify, review, and ship with specialized reviewer roles.

### Evidence s06

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Key concepts and mechanisms · lines 31–31

> - **Doubt-driven development:** use fresh context to challenge non-trivial claims and resist rationalized shortcuts.

### Evidence s07

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Key concepts and mechanisms · lines 32–32

> - **Risk-scaled rigor:** avoid loading every skill or review stage for trivial work.

### Evidence s08

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Evidence and examples · lines 36–36

> - Osmani’s approach includes anti-rationalization tables and distinct review personas.

### Evidence s09

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Evidence and examples · lines 37–37

> - Multi-agent isolation must cover infrastructure and data dependencies, not only Git branches.

### Evidence s10

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Evidence and examples · lines 38–38

> - Each pack encodes established engineering principles such as vertical slices, tests, and understanding before deletion.

### Evidence s11

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Practical implications · lines 42–42

> Borrow mechanisms rather than adopting a pack wholesale. Match prompts, skills, reviews, and isolation to the consequence of being wrong.

### Evidence s12

[[AI Engineer - Structured/Pocock vs Pstack vs Osmani Which Skill Pack Wins?|Source note]] · Limitations and open questions · lines 46–46

> The comparison is interpretive and the packs evolve rapidly. Local task outcomes and context costs should decide what remains in a team’s harness.

<!-- kg-data
{
  "id": "shocks-skill-pack-comparison",
  "raw": "Pocock vs Pstack vs Osmani Which Skill Pack Wins?.md",
  "title": "Pocock vs Pstack vs Osmani: Which Skill Pack Wins?",
  "source_kind": "synthesis",
  "url": "https://www.youtube.com/watch?v=sU9MW8Ycq2M",
  "published": "2026-10-07",
  "entities": {
    "rob-shocks": [
      "Rob Shocks",
      "person",
      "Presenter of the three-skill-pack comparison."
    ],
    "shocks-skill-pack-talk": [
      "Pocock vs Pstack vs Osmani: Which Skill Pack Wins?",
      "artifact",
      "Practitioner comparison of three skill packs, their design priorities and contexts."
    ],
    "matt-pocock-skills": [
      "Matt Pocock skills",
      "artifact",
      "Skill collection emphasizing shared design, vertical slicing and software modularity."
    ],
    "shocks-three-pack-comparison": [
      "Shocks three-pack comparison",
      "activity",
      "Interpretive comparison of the three workflows and practical suitability, without benchmark outcomes."
    ],
    "osmani-anti-rationalization-table": [
      "Osmani anti-rationalization table",
      "artifact",
      "Lists tempting explanations for skipping engineering checks and gives rebuttals."
    ],
    "osmani-doubt-driven-development": [
      "Osmani doubt-driven development",
      "implementation",
      "Skill directing a fresh-context challenge to claims during development."
    ],
    "multi-environment-isolation": [
      "Multi-environment isolation",
      "method",
      "Keep concurrent agent jobs separate across checkouts and mutable infrastructure."
    ],
    "risk-matched-skill-selection": [
      "Risk-matched skill selection",
      "method",
      "Choose a subset of skills and checks in proportion to uncertainty and consequence of failure."
    ]
  },
  "claims": [
    [
      "rob-shocks",
      "author_of",
      "shocks-skill-pack-talk",
      "reported",
      [
        "r01",
        "r02"
      ]
    ],
    [
      "shocks-skill-pack-talk",
      "uses",
      "shocks-three-pack-comparison",
      "description",
      [
        "r02",
        "r13",
        "s01",
        "s12"
      ],
      {
        "scope": "Practitioner comparison. No controlled experiment."
      }
    ],
    [
      "shocks-three-pack-comparison",
      "compares",
      "matt-pocock-skills",
      "description",
      [
        "r02",
        "r03",
        "s03"
      ],
      {
        "emphasis": "Alignment, ADRs, specs and small composable vertical slices."
      }
    ],
    [
      "shocks-three-pack-comparison",
      "compares",
      "pstack",
      "description",
      [
        "r02",
        "r04",
        "s04"
      ],
      {
        "emphasis": "Investigation, parallel perspectives and real verification."
      }
    ],
    [
      "shocks-three-pack-comparison",
      "compares",
      "osmani-agent-skills-repo",
      "description",
      [
        "r02",
        "r05",
        "s05",
        "s08"
      ],
      {
        "emphasis": "Define, plan, build, verify, review, ship. Specialist roles and automation commands."
      }
    ],
    [
      "matt-pocock-skills",
      "contains",
      "pocock-grill-me-skill",
      "description",
      [
        "r03",
        "s03"
      ]
    ],
    [
      "matt-pocock-skills",
      "uses",
      "vertically-sliced-issue",
      "description",
      [
        "r03",
        "r07",
        "s10"
      ]
    ],
    [
      "osmani-agent-skills-repo",
      "contains",
      "osmani-anti-rationalization-table",
      "description",
      [
        "r06",
        "s08"
      ],
      {
        "example": "Address rationalizations for skipping tests."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "contains",
      "osmani-doubt-driven-development",
      "description",
      [
        "r06",
        "s06"
      ]
    ],
    [
      "osmani-doubt-driven-development",
      "applies",
      "worker-verifier-separation",
      "description",
      [
        "r06",
        "s06"
      ]
    ],
    [
      "shocks-skill-pack-talk",
      "proposes",
      "multi-environment-isolation",
      "recommendation",
      [
        "r08",
        "s09"
      ],
      {
        "scope": "Separate databases, auth and other dependencies in addition to checkouts for concurrent agents."
      }
    ],
    [
      "multi-environment-isolation",
      "mitigates",
      "same-checkout-conflict",
      "recommendation",
      [
        "r08"
      ],
      {
        "scope": "Git isolation is necessary for edits, but does not isolate other shared resources."
      }
    ],
    [
      "shocks-skill-pack-talk",
      "proposes",
      "risk-matched-skill-selection",
      "recommendation",
      [
        "r09",
        "r10",
        "r11",
        "s02",
        "s07",
        "s11"
      ]
    ],
    [
      "risk-matched-skill-selection",
      "uses",
      "change-blast-radius",
      "recommendation",
      [
        "r09",
        "r10"
      ],
      {
        "modes": [
          "quick UI validation",
          "alignment and TDD for uncertain small features",
          "phased specs and verification",
          "full review for irreversible work"
        ]
      }
    ],
    [
      "risk-matched-skill-selection",
      "addresses",
      "agent-configuration-decay",
      "recommendation",
      [
        "r11"
      ],
      {
        "scope": "Prune redundant prompts and skills as practice and models change."
      }
    ],
    [
      "shocks-three-pack-comparison",
      "uses",
      "software-behavior-test",
      "illustration",
      [
        "r07",
        "s10"
      ],
      {
        "related_heuristics": "Hyrum's Law, Chesterton's fence, small commits, and exact behavioral tests."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "has_value",
      {
        "value": 25,
        "unit": "skills",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "catalog count as discussed",
        "scope": "Shocks October 7, 2026 walkthrough and selection of roles. Later repository snapshot uses its own count."
      }
    ],
    [
      "osmani-agent-skills-repo",
      "has_value",
      {
        "value": 4,
        "unit": "review personas",
        "datatype": "integer"
      },
      "reported",
      [
        "r05"
      ],
      {
        "metric": "role count as discussed",
        "scope": "Shocks October 7, 2026 walkthrough and selection of roles. Later repository snapshot uses its own count."
      }
    ]
  ],
  "dispositions": {
    "r12": [
      "metadata",
      "Vault classification and direct source link."
    ],
    "s13": [
      "navigation",
      "Section labels and topic links."
    ],
    "s14": [
      "navigation",
      "Section labels and topic links."
    ]
  },
  "raw_sha256": "b2d63bce0e909d6c283a930c3ce64a24dac54a26e3ab4e338ff28e966963184c",
  "summary_sha256": "264f2c19ef99f37185c93674ca59bab3a1b8ee35465ff21b6cb13a1d47e92a70"
}
-->
