---
type: kg-source
kg_id: tan-all-code-is-slop-practice-2026
document_key: "youtube:O_zcc6Xl12g"
raw_sha256: c4da2b57bdefd363cbe87b926d7bdf01b8383f2584ff368493a28b49f87b0e6c
summary_sha256: c7eb833f3dd04d15a60d5a03ebd7cb11164439ac2c5e7a9d5d35efb9ae34c145
source_kind: talk
tags: ["kg/source", "source/talk", "topic/code-review", "topic/verification", "topic/software-design"]
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g"
published: "2026-11-14"
---
# All Code Is Slop (Except Mine) — Developer Guide

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Raw note]] · [[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Structured note]]

[Published source](https://www.youtube.com/watch?v=O_zcc6Xl12g)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] · recommendation · condition = Build quality gates before scaling agent generation. · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r04|r04]] [[#Evidence r13|r13]] ^a-c7bd4a12e466
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/deterministic-guardrail|Deterministic guardrail]] · recommendation · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r07|r07]] [[#Evidence r05|r05]] [[#Evidence r13|r13]] ^a-ff8dc06553cc
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-agent-rules|Repository agent rules]] · recommendation · role = Lighter guidance above executable constraints. · [[#Evidence r07|r07]] ^a-e5fa173ebf7e
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/codebase-gardening|Codebase gardening]] · recommendation · reason = Agents copy current patterns; automation amplifies existing failures. · [[#Evidence r05|r05]] ^a-affa54278bf9
- [[AI Engineer - Knowledge Graph/Graph/Entities/useeffect-product-rule|Product useEffect restriction]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/nuance-trap|Nuance trap]] · illustration · rule = Restrict useEffect in product code to eliminate repeated misuse. · [[#Evidence r06|r06]] ^a-673182c56189
- [[AI Engineer - Knowledge Graph/Graph/Entities/executable-constraint-adoption|Executable constraint adoption]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/deterministic-guardrail|Deterministic guardrail]] · recommendation · examples = Lint rules, type checks and architecture boundaries. · [[#Evidence r07|r07]] [[#Evidence r05|r05]] [[#Evidence r13|r13]] ^a-c83a61e5246e
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-comment-policy|Grokbot comment policy]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/nuance-trap|Nuance trap]] · recommendation · example = Grokbot reported banning 99% of comments and using lint errors to direct fixes. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] ^a-f2076c6daca2
- [[AI Engineer - Knowledge Graph/Graph/Entities/product-engineer-role|Product engineer role]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/codebase-gardening|Codebase gardening]] · recommendation · role = Engineer shapes constraints and evidence at higher coding volume. · [[#Evidence r10|r10]] ^a-7804e61b6fff
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] · reported · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r11|r11]] ^a-eb2fa0557aa4
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/merged-pr-throughput|Merged PR throughput]] · reported · scope = Speaker reported daily releases and improved startup, typing and chat interaction; no isolated causal estimate. · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r11|r11]] ^a-f2ce4871f19b
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 3000 PRs/month · reported · condition = Tan personal report · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-16cb7f24b5a8
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 11000 PRs/month · reported · condition = Grokbot team · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r11|r11]] ^a-8a3e03a4dc81
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 227 contributors · reported · condition = Grokbot team · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r11|r11]] ^a-1d9cf08101d9
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 0.5 % revert rate · reported · condition = Approximate, Grokbot team · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-61fdedbbeb9d

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification and source citation.
- r02 · Raw 3–3 · Opening · metadata · Classification and source citation.
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-c7bd4a12e466|a-c7bd4a12e466]] [[#^a-ff8dc06553cc|a-ff8dc06553cc]] [[#^a-eb2fa0557aa4|a-eb2fa0557aa4]] [[#^a-f2ce4871f19b|a-f2ce4871f19b]] [[#^a-16cb7f24b5a8|a-16cb7f24b5a8]] [[#^a-8a3e03a4dc81|a-8a3e03a4dc81]] [[#^a-1d9cf08101d9|a-1d9cf08101d9]] [[#^a-61fdedbbeb9d|a-61fdedbbeb9d]]
- r04 · Raw 11–11 · 1. Coding Agents & How to Use AI for Coding · [[#Evidence r04|evidence]] for [[#^a-c7bd4a12e466|a-c7bd4a12e466]]
- r05 · Raw 13–13 · 1. Coding Agents & How to Use AI for Coding · [[#Evidence r05|evidence]] for [[#^a-ff8dc06553cc|a-ff8dc06553cc]] [[#^a-affa54278bf9|a-affa54278bf9]] [[#^a-c83a61e5246e|a-c83a61e5246e]]
- r06 · Raw 15–15 · 1. Coding Agents & How to Use AI for Coding · [[#Evidence r06|evidence]] for [[#^a-673182c56189|a-673182c56189]]
- r07 · Raw 20–20 · 2. Prompting, Rules, Comments & Markdown Pitfalls · [[#Evidence r07|evidence]] for [[#^a-ff8dc06553cc|a-ff8dc06553cc]] [[#^a-e5fa173ebf7e|a-e5fa173ebf7e]] [[#^a-c83a61e5246e|a-c83a61e5246e]]
- r08 · Raw 22–22 · 2. Prompting, Rules, Comments & Markdown Pitfalls · [[#Evidence r08|evidence]] for [[#^a-f2076c6daca2|a-f2076c6daca2]]
- r09 · Raw 24–24 · 2. Prompting, Rules, Comments & Markdown Pitfalls · [[#Evidence r09|evidence]] for [[#^a-f2076c6daca2|a-f2076c6daca2]]
- r10 · Raw 29–29 · 3. New-Age Developers · [[#Evidence r10|evidence]] for [[#^a-7804e61b6fff|a-7804e61b6fff]]
- r11 · Raw 31–31 · 3. New-Age Developers · [[#Evidence r11|evidence]] for [[#^a-eb2fa0557aa4|a-eb2fa0557aa4]] [[#^a-f2ce4871f19b|a-f2ce4871f19b]] [[#^a-8a3e03a4dc81|a-8a3e03a4dc81]] [[#^a-1d9cf08101d9|a-1d9cf08101d9]]
- r12 · Raw 34–34 · 3. New-Age Developers · metadata · Classification and source citation.
- r13 · Raw 36–36 · 3. New-Age Developers · [[#Evidence r13|evidence]] for [[#^a-c7bd4a12e466|a-c7bd4a12e466]] [[#^a-ff8dc06553cc|a-ff8dc06553cc]] [[#^a-c83a61e5246e|a-c83a61e5246e]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-c7bd4a12e466|a-c7bd4a12e466]] [[#^a-ff8dc06553cc|a-ff8dc06553cc]] [[#^a-eb2fa0557aa4|a-eb2fa0557aa4]] [[#^a-f2ce4871f19b|a-f2ce4871f19b]] [[#^a-16cb7f24b5a8|a-16cb7f24b5a8]] [[#^a-8a3e03a4dc81|a-8a3e03a4dc81]] [[#^a-1d9cf08101d9|a-1d9cf08101d9]] [[#^a-61fdedbbeb9d|a-61fdedbbeb9d]]
- s02 · Structured 17–17 · Topics covered · navigation · Section, concept, or same-talk edition link.
- s03 · Structured 18–18 · Topics covered · navigation · Section, concept, or same-talk edition link.
- s04 · Structured 19–19 · Topics covered · navigation · Section, concept, or same-talk edition link.
- s05 · Structured 23–23 · Knowledge graph · navigation · Section, concept, or same-talk edition link.
- s06 · Structured 24–24 · Knowledge graph · navigation · Section, concept, or same-talk edition link.
- s07 · Structured 26–26 · Knowledge graph · navigation · Section, concept, or same-talk edition link.
- s08 · Structured 28–28 · Knowledge graph · navigation · Section, concept, or same-talk edition link.

### Evidence r03

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · High-Level Overview · lines 7–7

> Introducing herself as **Potato** (also known as **Lauren Tan**), an engineer working on **Grokbot** at **SpaceXSI** (and previously involved in React/Cursor), she explains how she shipped **3,000 PRs** personally over the prior month—and how her Grokbot team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [​[00:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12)], [​[00:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=42)], [​[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [​[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. This half focuses on the concrete day-to-day habits and rules she applies when prompting and reviewing agent output.

### Evidence r04

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 1. Coding Agents & How to Use AI for Coding · lines 11–11

> - **Anyone can become a "coding machine":** Previously, massive output came from rare outliers (like Bret Taylor rewriting Google Maps in a weekend); now agents let developers scale output dramatically—provided quality is protected [​[00:57](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=57)], [​[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)].

### Evidence r05

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 1. Coding Agents & How to Use AI for Coding · lines 13–13

> - **Invest in the environment before automating:** If your inner coding loop produces slop, automating it just produces slop faster at high token cost [​[15:38](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=938)]. Fix the codebase and verification loop first, then scale outer-loop automation [​[15:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=912)].

### Evidence r06

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 1. Coding Agents & How to Use AI for Coding · lines 15–15

> - **Eliminate nuance traps by design:** Things requiring high nuance often produce slop when left to agents [​[05:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=333)]. For example, banning `useEffect` in general product code (restricting it to framework internals) prevents a common class of agent misuse without needing manual code review [​[05:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=339)].

### Evidence r07

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 2. Prompting, Rules, Comments & Markdown Pitfalls · lines 20–20

> - **Prefer deterministic checks over prose rules:** When an agent makes a mistake, turning the fix into a lint rule, type constraint, or architectural boundary is far more reproducible than adding another line to `AGENTS.md` or rules files [​[03:13](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=193)].

### Evidence r08

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 2. Prompting, Rules, Comments & Markdown Pitfalls · lines 22–22

> - **Why agents misuse comments and markdown:** Agents can over-rotate on a small correction and treat it as an unbreakable dogma, or write justifications in comments/markdown/skills to rationalize shortcuts [​[07:00](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=420)].

### Evidence r09

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 2. Prompting, Rules, Comments & Markdown Pitfalls · lines 24–24

> - **Banning 99% of comments:** Because comments easily go stale, aren't enforced, and can act as an "escape hatch" for rationalizing hard work, Grokbot banned 99% of comments—using lint rules with clear error messages to push agents to fix root causes instead [​[08:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=501)], [​[09:01](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=541)].

### Evidence r10

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 3. New-Age Developers · lines 29–29

> - **Changing role of the engineer:** Being a software engineer increasingly means acting like a **gardener** and **verifier**—shaping constraints, guardrails, and verification loops so high-velocity agent output stays clean, fast, and aligned with intent [​[01:11](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=71)], [​[04:18](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=258)], [​[12:55](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=775)].

### Evidence r11

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 3. New-Age Developers · lines 31–31

> - **High velocity without chaos:** Shipping ~11,000 PRs in a month with ~227 contributors and daily client releases still yielded better startup, typing, chat-creation, and chat-switching speed in Grokbot when backed by strong guardrails and verification [​[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [​[14:39](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=879)].

### Evidence r13

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · 3. New-Age Developers · lines 36–36

> This half of the talk directly covers Lauren Tan's day-to-day rules for prompting and reviewing agent output—preferring deterministic checks over prose, banning comments as an escape hatch, eliminating nuance traps like `useEffect` misuse, and treating the engineer's role as gardener/verifier rather than line-by-line author.

### Evidence s01

[[AI Engineer - Structured/All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI|Source note]] · Overview · lines 13–13

> Introducing herself as **Potato** (also known as **Lauren Tan**), an engineer working on **Grokbot** at **SpaceXSI** (and previously involved in React/Cursor), she explains how she shipped **3,000 PRs** personally over the prior month—and how her Grokbot team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [​[00:12](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12)], [​[00:42](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=42)], [​[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [​[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. This half focuses on the concrete day-to-day habits and rules she applies when prompting and reviewing agent output.

<!-- kg-data
{
  "id": "tan-all-code-is-slop-practice-2026",
  "raw": "All Code Is Slop (Except Mine) (Developer Guide) — Lauren Tan, SpaceXSI.md",
  "title": "All Code Is Slop (Except Mine) — Developer Guide",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=O_zcc6Xl12g",
  "published": "2026-11-14",
  "entities": {},
  "claims": [
    [
      "lauren-tan",
      "proposes",
      "inverse-pyramid-harness",
      "recommendation",
      [
        "r03",
        "s01",
        "r04",
        "r13"
      ],
      {
        "condition": "Build quality gates before scaling agent generation."
      }
    ],
    [
      "inverse-pyramid-harness",
      "uses",
      "deterministic-guardrail",
      "recommendation",
      [
        "r03",
        "s01",
        "r07",
        "r05",
        "r13"
      ]
    ],
    [
      "inverse-pyramid-harness",
      "uses",
      "repository-agent-rules",
      "recommendation",
      [
        "r07"
      ],
      {
        "role": "Lighter guidance above executable constraints."
      }
    ],
    [
      "inverse-pyramid-harness",
      "requires",
      "codebase-gardening",
      "recommendation",
      [
        "r05"
      ],
      {
        "reason": "Agents copy current patterns; automation amplifies existing failures."
      }
    ],
    [
      "useeffect-product-rule",
      "mitigates",
      "nuance-trap",
      "illustration",
      [
        "r06"
      ],
      {
        "rule": "Restrict useEffect in product code to eliminate repeated misuse."
      }
    ],
    [
      "executable-constraint-adoption",
      "produces",
      "deterministic-guardrail",
      "recommendation",
      [
        "r07",
        "r05",
        "r13"
      ],
      {
        "examples": "Lint rules, type checks and architecture boundaries."
      }
    ],
    [
      "agent-comment-policy",
      "mitigates",
      "nuance-trap",
      "recommendation",
      [
        "r08",
        "r09"
      ],
      {
        "example": "Grokbot reported banning 99% of comments and using lint errors to direct fixes."
      }
    ],
    [
      "product-engineer-role",
      "performs",
      "codebase-gardening",
      "recommendation",
      [
        "r10"
      ],
      {
        "role": "Engineer shapes constraints and evidence at higher coding volume."
      }
    ],
    [
      "grokbot-output-report",
      "reported_by",
      "lauren-tan",
      "reported",
      [
        "r03",
        "s01",
        "r11"
      ]
    ],
    [
      "grokbot-output-report",
      "has_metric",
      "merged-pr-throughput",
      "reported",
      [
        "r03",
        "s01",
        "r11"
      ],
      {
        "scope": "Speaker reported daily releases and improved startup, typing and chat interaction; no isolated causal estimate."
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 3000,
        "unit": "PRs/month",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "condition": "Tan personal report"
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 11000,
        "unit": "PRs/month",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s01",
        "r11"
      ],
      {
        "condition": "Grokbot team"
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 227,
        "unit": "contributors",
        "datatype": "integer"
      },
      "reported",
      [
        "r03",
        "s01",
        "r11"
      ],
      {
        "condition": "Grokbot team"
      }
    ],
    [
      "grokbot-output-report",
      "has_value",
      {
        "value": 0.5,
        "unit": "% revert rate",
        "datatype": "decimal"
      },
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "condition": "Approximate, Grokbot team"
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Classification and source citation."
    ],
    "r02": [
      "metadata",
      "Classification and source citation."
    ],
    "r12": [
      "metadata",
      "Classification and source citation."
    ],
    "s02": [
      "navigation",
      "Section, concept, or same-talk edition link."
    ],
    "s03": [
      "navigation",
      "Section, concept, or same-talk edition link."
    ],
    "s04": [
      "navigation",
      "Section, concept, or same-talk edition link."
    ],
    "s05": [
      "navigation",
      "Section, concept, or same-talk edition link."
    ],
    "s06": [
      "navigation",
      "Section, concept, or same-talk edition link."
    ],
    "s07": [
      "navigation",
      "Section, concept, or same-talk edition link."
    ],
    "s08": [
      "navigation",
      "Section, concept, or same-talk edition link."
    ]
  },
  "raw_sha256": "c4da2b57bdefd363cbe87b926d7bdf01b8383f2584ff368493a28b49f87b0e6c",
  "summary_sha256": "c7eb833f3dd04d15a60d5a03ebd7cb11164439ac2c5e7a9d5d35efb9ae34c145"
}
-->
