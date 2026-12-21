---
type: kg-source
kg_id: tan-all-code-is-slop-architecture-2026
document_key: "youtube:O_zcc6Xl12g"
raw_sha256: a9fd016845bd53abd1dade324ba22185c60d996479ec8ef7d33b23886d7da79d
summary_sha256: 02c90e7f8567f8b0b833c57d8c6b4cf42f9ccb65b51281b15a18a76b06f36baf
source_kind: talk
tags: ["kg/source", "source/talk", "topic/verification", "topic/software-design", "topic/software-factories"]
source_url: "https://www.youtube.com/watch?v=O_zcc6Xl12g"
published: "2026-11-14"
---
# All Code Is Slop (Except Mine) — AI Engineering

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Raw note]] · [[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Structured note]]

[Published source](https://www.youtube.com/watch?v=O_zcc6Xl12g)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] · recommendation · condition = Build quality gates before scaling agent generation. · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r08|r08]] [[#Evidence r14|r14]] ^a-5445fefbba5c
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/deterministic-guardrail|Deterministic guardrail]] · recommendation · [[#Evidence r03|r03]] [[#Evidence s01|s01]] [[#Evidence r08|r08]] ^a-60677049f04d
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/repository-agent-rules|Repository agent rules]] · recommendation · role = Lighter guidance above executable constraints. · [[#Evidence r08|r08]] ^a-cda81b201784
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/codebase-gardening|Codebase gardening]] · recommendation · reason = Agents copy current patterns; automation amplifies existing failures. · [[#Evidence r04|r04]] [[#Evidence r14|r14]] ^a-ca1d944518ad
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot|Grokbot]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/dune-framework|Dune]] · reported · [[#Evidence r05|r05]] ^a-7288688d65cc
- [[AI Engineer - Knowledge Graph/Graph/Entities/dune-framework|Dune]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/electron|Electron]] · description · [[#Evidence r05|r05]] ^a-09ead518998b
- [[AI Engineer - Knowledge Graph/Graph/Entities/dune-framework|Dune]] **enforces** [[AI Engineer - Knowledge Graph/Graph/Entities/architecture-boundary|Architecture boundary]] · reported · example = Separate main/renderer directories and block cross-imports with dependency and lint checks. · [[#Evidence r05|r05]] ^a-4bacbeb465d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/react-electron-architecture-mismatch|React–Electron architecture mismatch]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/feedback-cycle-time|Feedback cycle time]] · illustration · scope = Agent timer workarounds contributed to garbage collection and application lag in the cited example. · [[#Evidence r06|r06]] ^a-b3ce4ae22157
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime-verification|Application runtime verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/app-feature-map|Application feature map]] · recommendation · [[#Evidence r10|r10]] [[#Evidence r11|r11]] ^a-f92f86a36d14
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-runtime-verification|Application runtime verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reusable-agent-cli|Reusable agent CLI]] · recommendation · reason = Testable runtime checks with lower token overhead. · [[#Evidence r10|r10]] [[#Evidence r11|r11]] ^a-3da9e455532f
- [[AI Engineer - Knowledge Graph/Graph/Entities/formal-verification|Formal verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/tla-plus|TLA+]] · illustration · scope = Multi-platform behavior such as notifications. · [[#Evidence r11|r11]] ^a-f3508d33b4c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/formal-verification|Formal verification]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/lean|Lean]] · illustration · scope = Properties such as virtualization jitter. · [[#Evidence r11|r11]] ^a-5d79c94b7f92
- [[AI Engineer - Knowledge Graph/Graph/Entities/property-based-ui-testing|Property-based UI testing]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bombadil|Bombadil]] · illustration · [[#Evidence r11|r11]] ^a-69b8902d9de1
- [[AI Engineer - Knowledge Graph/Graph/Entities/pstack|Pstack]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/state-chart|State chart]] · illustration · scope = State-chart skill in the plugin. · [[#Evidence r12|r12]] ^a-f4070d4e1540
- [[AI Engineer - Knowledge Graph/Graph/Entities/artifact-based-review|Artifact-based review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/state-chart|State chart]] · recommendation · [[#Evidence r12|r12]] ^a-546f88f0420a
- [[AI Engineer - Knowledge Graph/Graph/Entities/artifact-based-review|Artifact-based review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verification-recording|Verification recording]] · recommendation · [[#Evidence r12|r12]] ^a-ce7e7807b8f1
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot|Grokbot]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] · reported · [[#Evidence r07|r07]] ^a-2eab9261dc65
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-fuzz-build|Exercise released build]] · description · [[#Evidence r07|r07]] ^a-d4ab9d82c92a
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] · description · [[#Evidence r07|r07]] ^a-be67b78558bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-ship-repair|Merge checked repair]] · description · [[#Evidence r07|r07]] ^a-5c501a65d6d6
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-fuzz-build|Exercise released build]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] · condition = A post-release exercise finds a bug. · [[#Evidence r07|r07]] ^a-610fb1e5407a
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/github-pull-request|GitHub pull request]] · description · [[#Evidence r07|r07]] ^a-e278e87b33f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-propose-fix|Submit a repair PR]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-ship-repair|Merge checked repair]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-release-fuzzing|Grokbot post-release fuzzing loop]] · condition = Underlying foundation and verification sufficiently strong. · [[#Evidence r07|r07]] ^a-6d792ff00711
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/lauren-tan|Lauren Tan]] · reported · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-ab19e3c25e5c
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/merged-pr-throughput|Merged PR throughput]] · reported · scope = Speaker reported daily releases and improved startup, typing and chat interaction; no isolated causal estimate. · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-b8b30758ffbe
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 11000 PRs/month · reported · condition = Grokbot team · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-4ee3e47db523
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 227 contributors · reported · condition = Grokbot team · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-55849e6c98ec
- [[AI Engineer - Knowledge Graph/Graph/Entities/grokbot-output-report|Grokbot high-volume shipping report]] **has value** 0.5 % revert rate · reported · condition = Approximate, Grokbot team · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-5ba7d9887ce6
- [[AI Engineer - Knowledge Graph/Graph/Entities/inverse-pyramid-harness|Grokbot inverse-pyramid harness]] **has value** 70 % of daily tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/verification-token-budget|Verification token budget]] · condition = Approximate peer report after six months. · [[#Evidence r09|r09]] ^a-772e60d193ad

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Classification and source citation.
- r02 · Raw 3–3 · Opening · metadata · Classification and source citation.
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-5445fefbba5c|a-5445fefbba5c]] [[#^a-60677049f04d|a-60677049f04d]] [[#^a-ab19e3c25e5c|a-ab19e3c25e5c]] [[#^a-b8b30758ffbe|a-b8b30758ffbe]] [[#^a-4ee3e47db523|a-4ee3e47db523]] [[#^a-55849e6c98ec|a-55849e6c98ec]] [[#^a-5ba7d9887ce6|a-5ba7d9887ce6]]
- r04 · Raw 11–11 · 1. Engineering Setups & Codebase Architecture ("Gardening") · [[#Evidence r04|evidence]] for [[#^a-ca1d944518ad|a-ca1d944518ad]]
- r05 · Raw 13–13 · 1. Engineering Setups & Codebase Architecture ("Gardening") · [[#Evidence r05|evidence]] for [[#^a-7288688d65cc|a-7288688d65cc]] [[#^a-09ead518998b|a-09ead518998b]] [[#^a-4bacbeb465d5|a-4bacbeb465d5]]
- r06 · Raw 15–15 · 1. Engineering Setups & Codebase Architecture ("Gardening") · [[#Evidence r06|evidence]] for [[#^a-b3ce4ae22157|a-b3ce4ae22157]]
- r07 · Raw 17–17 · 1. Engineering Setups & Codebase Architecture ("Gardening") · [[#Evidence r07|evidence]] for [[#^a-2eab9261dc65|a-2eab9261dc65]] [[#^a-d4ab9d82c92a|a-d4ab9d82c92a]] [[#^a-be67b78558bd|a-be67b78558bd]] [[#^a-5c501a65d6d6|a-5c501a65d6d6]] [[#^a-610fb1e5407a|a-610fb1e5407a]] [[#^a-e278e87b33f7|a-e278e87b33f7]] [[#^a-6d792ff00711|a-6d792ff00711]]
- r08 · Raw 22–22 · 2. Harnesses, Scaffolding & Verification Loops · [[#Evidence r08|evidence]] for [[#^a-5445fefbba5c|a-5445fefbba5c]] [[#^a-60677049f04d|a-60677049f04d]] [[#^a-cda81b201784|a-cda81b201784]]
- r09 · Raw 24–24 · 2. Harnesses, Scaffolding & Verification Loops · [[#Evidence r09|evidence]] for [[#^a-772e60d193ad|a-772e60d193ad]]
- r10 · Raw 26–26 · 2. Harnesses, Scaffolding & Verification Loops · [[#Evidence r10|evidence]] for [[#^a-f92f86a36d14|a-f92f86a36d14]] [[#^a-3da9e455532f|a-3da9e455532f]]
- r11 · Raw 28–28 · 2. Harnesses, Scaffolding & Verification Loops · [[#Evidence r11|evidence]] for [[#^a-f92f86a36d14|a-f92f86a36d14]] [[#^a-3da9e455532f|a-3da9e455532f]] [[#^a-f3508d33b4c4|a-f3508d33b4c4]] [[#^a-5d79c94b7f92|a-5d79c94b7f92]] [[#^a-69b8902d9de1|a-69b8902d9de1]]
- r12 · Raw 30–30 · 2. Harnesses, Scaffolding & Verification Loops · [[#Evidence r12|evidence]] for [[#^a-f4070d4e1540|a-f4070d4e1540]] [[#^a-546f88f0420a|a-546f88f0420a]] [[#^a-ce7e7807b8f1|a-ce7e7807b8f1]]
- r13 · Raw 33–33 · 2. Harnesses, Scaffolding & Verification Loops · metadata · Classification and source citation.
- r14 · Raw 35–35 · 2. Harnesses, Scaffolding & Verification Loops · [[#Evidence r14|evidence]] for [[#^a-5445fefbba5c|a-5445fefbba5c]] [[#^a-ca1d944518ad|a-ca1d944518ad]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-5445fefbba5c|a-5445fefbba5c]] [[#^a-60677049f04d|a-60677049f04d]] [[#^a-ab19e3c25e5c|a-ab19e3c25e5c]] [[#^a-b8b30758ffbe|a-b8b30758ffbe]] [[#^a-4ee3e47db523|a-4ee3e47db523]] [[#^a-55849e6c98ec|a-55849e6c98ec]] [[#^a-5ba7d9887ce6|a-5ba7d9887ce6]]
- s02 · Structured 17–17 · Topics covered · navigation · Section, concept, or same-talk edition link.
- s03 · Structured 18–18 · Topics covered · navigation · Section, concept, or same-talk edition link.
- s04 · Structured 22–22 · Knowledge graph · navigation · Section, concept, or same-talk edition link.
- s05 · Structured 23–23 · Knowledge graph · navigation · Section, concept, or same-talk edition link.
- s06 · Structured 24–24 · Knowledge graph · navigation · Section, concept, or same-talk edition link.
- s07 · Structured 26–26 · Knowledge graph · navigation · Section, concept, or same-talk edition link.
- s08 · Structured 28–28 · Knowledge graph · navigation · Section, concept, or same-talk edition link.

### Evidence r03

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · High-Level Overview · lines 7–7

> Lauren Tan ("Potato"), an engineer on **Grokbot** at **SpaceXSI**, explains how her team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [​[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [​[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. Her core thesis is that high-volume AI coding succeeds not through "blind trust," but by investing in **earned trust** via deterministic code constraints, strong verification, and clean architecture so agents turn "slop" into reliable software [​[01:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=85)], [​[16:59](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1019)]. This half covers the specific codebase architecture and verification infrastructure that makes that possible.

### Evidence r04

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 1. Engineering Setups & Codebase Architecture ("Gardening") · lines 11–11

> - **Codebase as a garden, not static monuments:** Code used to arrive a few PRs at a time; now hundreds of PRs arrive and agents treat the existing codebase as their biggest input [​[03:33](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=213)], [​[04:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=265)]. If workarounds, anti-patterns, or deprecated code sit in the repo, agents will copy them like weeds [​[04:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=274)].

### Evidence r05

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 1. Engineering Setups & Codebase Architecture ("Gardening") · lines 13–13

> - **Dune framework & directory-enforced boundaries:** Tan built **Dune** (described as roughly like Next.js for Electron apps) for Grokbot [​[05:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=304)]. To stop Electron agents from accidentally importing main-thread code into the renderer thread (causing jank/long tasks), they separate `electron-renderer` and `electron-main` directories and block cross-imports with dependency graph checks and lint rules [​[06:15](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=375)].

### Evidence r06

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 1. Engineering Setups & Codebase Architecture ("Gardening") · lines 15–15

> - **Avoiding architecture mismatches:** She points to Cursor's Electron/VS Code vs. React architecture clash, where agents reached for imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as patches—causing heavy garbage collection and lag [​[07:28](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=448)].

### Evidence r07

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 1. Engineering Setups & Codebase Architecture ("Gardening") · lines 17–17

> - **Outer-loop fuzzing & auto-fix PRs:** On new releases, Grokbot spins up a **Cursor** project to fuzz the build like a real user, open fix PRs for bugs found, and auto-merge them when the underlying codebase foundation is strong enough [​[16:21](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=981)].

### Evidence r08

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 2. Harnesses, Scaffolding & Verification Loops · lines 22–22

> Tan outlines an **inverse pyramid** for agent environments: prioritize **deterministic code/architecture constraints** and **verification** first, with **prose (rules, skills, `AGENTS.md`)** as a lighter layer on top [​[02:04](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=124)].

### Evidence r09

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 2. Harnesses, Scaffolding & Verification Loops · lines 24–24

> - **High token share on verification:** Citing a peer ("Cindy") whose verification spend rose to ~70% of daily tokens over six months, Tan notes that most of her own token usage goes to verification—and that agents make formerly expensive verification techniques practical [​[11:51](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=711)], [​[12:10](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=730)], [​[12:45](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=765)].

### Evidence r10

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 2. Harnesses, Scaffolding & Verification Loops · lines 26–26

> - **Runtime verification, feature maps & custom CLIs:** Give agents ways to run and inspect the app themselves (such as Chrome DevTools protocol), paired with a **feature map** (shared user-facing vocabulary for UI elements) and reusable **custom CLIs** inside skills to cut token costs and stay testable [​[10:02](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=602)], [​[10:19](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=619)], [​[10:37](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=637)].

### Evidence r11

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 2. Harnesses, Scaffolding & Verification Loops · lines 28–28

> - **Formal verification & property-based UI testing:** Grokbot uses **TLA+** to model-check multi-device/platform flows (like notifications), **Lean** to check properties/algorithms (such as avoiding jitter/flicker in a custom virtualization library), and **Bombadil** for property-based UI testing [​[10:52](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=652)], [​[11:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=665)], [​[11:40](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=700)].

### Evidence r12

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 2. Harnesses, Scaffolding & Verification Loops · lines 30–30

> - **Reviewing artifacts instead of raw diffs:** With a **state chart** skill in her **pstack** plugin alongside screenshots, videos, and diagrams, code review shifts toward verifying behavior and state machines rather than manually inspecting every line of generated code [​[09:50](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=590)], [​[13:05](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=785)].

### Evidence r14

[[AI Engineer - Raw/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · 2. Harnesses, Scaffolding & Verification Loops · lines 35–35

> This half of the talk directly covers the infrastructure behind Grokbot's high-volume agentic shipping: the Dune framework's directory-enforced architectural boundaries, an inverse-pyramid harness prioritizing deterministic constraints over prose, and formal/property-based verification tooling (TLA+, Lean, Bombadil) that lets code review shift from raw diffs to verified artifacts.

### Evidence s01

[[AI Engineer - Structured/All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI|Source note]] · Overview · lines 13–13

> Lauren Tan ("Potato"), an engineer on **Grokbot** at **SpaceXSI**, explains how her team shipped **11,000 PRs** in a month across **227 contributors** while keeping revert rates low (~0.5%) and app performance improving [​[13:34](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=814)], [​[14:24](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=864)]. Her core thesis is that high-volume AI coding succeeds not through "blind trust," but by investing in **earned trust** via deterministic code constraints, strong verification, and clean architecture so agents turn "slop" into reliable software [​[01:25](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=85)], [​[16:59](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=1019)]. This half covers the specific codebase architecture and verification infrastructure that makes that possible.

<!-- kg-data
{
  "id": "tan-all-code-is-slop-architecture-2026",
  "raw": "All Code Is Slop (Except Mine) (AI Engineering) — Lauren Tan, SpaceXSI.md",
  "title": "All Code Is Slop (Except Mine) — AI Engineering",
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
        "r08",
        "r14"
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
        "r08"
      ]
    ],
    [
      "inverse-pyramid-harness",
      "uses",
      "repository-agent-rules",
      "recommendation",
      [
        "r08"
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
        "r04",
        "r14"
      ],
      {
        "reason": "Agents copy current patterns; automation amplifies existing failures."
      }
    ],
    [
      "grokbot",
      "uses",
      "dune-framework",
      "reported",
      [
        "r05"
      ]
    ],
    [
      "dune-framework",
      "uses",
      "electron",
      "description",
      [
        "r05"
      ]
    ],
    [
      "dune-framework",
      "enforces",
      "architecture-boundary",
      "reported",
      [
        "r05"
      ],
      {
        "example": "Separate main/renderer directories and block cross-imports with dependency and lint checks."
      }
    ],
    [
      "react-electron-architecture-mismatch",
      "contributes_to",
      "feedback-cycle-time",
      "illustration",
      [
        "r06"
      ],
      {
        "scope": "Agent timer workarounds contributed to garbage collection and application lag in the cited example."
      }
    ],
    [
      "agent-runtime-verification",
      "uses",
      "app-feature-map",
      "recommendation",
      [
        "r10",
        "r11"
      ]
    ],
    [
      "agent-runtime-verification",
      "uses",
      "reusable-agent-cli",
      "recommendation",
      [
        "r10",
        "r11"
      ],
      {
        "reason": "Testable runtime checks with lower token overhead."
      }
    ],
    [
      "formal-verification",
      "uses",
      "tla-plus",
      "illustration",
      [
        "r11"
      ],
      {
        "scope": "Multi-platform behavior such as notifications."
      }
    ],
    [
      "formal-verification",
      "uses",
      "lean",
      "illustration",
      [
        "r11"
      ],
      {
        "scope": "Properties such as virtualization jitter."
      }
    ],
    [
      "property-based-ui-testing",
      "uses",
      "bombadil",
      "illustration",
      [
        "r11"
      ]
    ],
    [
      "pstack",
      "produces",
      "state-chart",
      "illustration",
      [
        "r12"
      ],
      {
        "scope": "State-chart skill in the plugin."
      }
    ],
    [
      "artifact-based-review",
      "uses",
      "state-chart",
      "recommendation",
      [
        "r12"
      ]
    ],
    [
      "artifact-based-review",
      "uses",
      "verification-recording",
      "recommendation",
      [
        "r12"
      ]
    ],
    [
      "grokbot",
      "uses",
      "grokbot-release-fuzzing",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "grokbot-release-fuzzing",
      "has_step",
      "grokbot-fuzz-build",
      "description",
      [
        "r07"
      ]
    ],
    [
      "grokbot-release-fuzzing",
      "has_step",
      "grokbot-propose-fix",
      "description",
      [
        "r07"
      ]
    ],
    [
      "grokbot-release-fuzzing",
      "has_step",
      "grokbot-ship-repair",
      "description",
      [
        "r07"
      ]
    ],
    [
      "grokbot-fuzz-build",
      "branches_to",
      "grokbot-propose-fix",
      "description",
      [
        "r07"
      ],
      {
        "workflow": "grokbot-release-fuzzing",
        "condition": "A post-release exercise finds a bug."
      }
    ],
    [
      "grokbot-propose-fix",
      "produces",
      "github-pull-request",
      "description",
      [
        "r07"
      ]
    ],
    [
      "grokbot-propose-fix",
      "branches_to",
      "grokbot-ship-repair",
      "description",
      [
        "r07"
      ],
      {
        "workflow": "grokbot-release-fuzzing",
        "condition": "Underlying foundation and verification sufficiently strong."
      }
    ],
    [
      "grokbot-output-report",
      "reported_by",
      "lauren-tan",
      "reported",
      [
        "r03",
        "s01"
      ]
    ],
    [
      "grokbot-output-report",
      "has_metric",
      "merged-pr-throughput",
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "scope": "Speaker reported daily releases and improved startup, typing and chat interaction; no isolated causal estimate."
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
        "s01"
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
        "s01"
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
    ],
    [
      "inverse-pyramid-harness",
      "has_value",
      {
        "value": 70,
        "unit": "% of daily tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r09"
      ],
      {
        "metric": "verification-token-budget",
        "condition": "Approximate peer report after six months."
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
    "r13": [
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
  "raw_sha256": "a9fd016845bd53abd1dade324ba22185c60d996479ec8ef7d33b23886d7da79d",
  "summary_sha256": "02c90e7f8567f8b0b833c57d8c6b4cf42f9ccb65b51281b15a18a76b06f36baf"
}
-->
