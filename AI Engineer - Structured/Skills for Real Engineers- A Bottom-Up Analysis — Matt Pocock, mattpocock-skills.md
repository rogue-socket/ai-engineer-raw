---
title: "Skills for Real Engineers — A Bottom-Up Analysis"
category: AI Engineering
source_type: Repository architecture analysis
source_url: https://github.com/mattpocock/skills
organization: "Matt Pocock"
tags:
  - ai-engineering
  - agent-skills
  - specification
---
# Skills for Real Engineers — A Bottom-Up Analysis

## Overview

A source-level reading of Matt Pocock’s skill pack. Its core is a small set of composable skills that make decisions explicit and carry those decisions through specs, tickets, tests, and handoffs.

## Central claim

The reusable unit is often an unresolved decision. The pack makes decisions easier to discuss, store, and hand off before more execution is delegated.

## Key concepts and mechanisms

- `grilling` works through the dependencies between open questions. `grill-with-docs` combines that investigation with shared vocabulary and durable design decisions.
- `ask-matt` maps workflow steps without executing them. Its phase-boundary guide helps choose whether to continue, clear context, hand off, delegate, or compact.
- `wayfinder` indexes sharp decisions as linked tracker tickets. Explicit dependencies identify the next open decisions, claims support coordination across sessions, and less-defined questions stay out of the ticket queue.
- Release allowlists and staged skill promotion control what ships. The project’s triage rules and scope records apply the same decision discipline to changes to the pack itself.

## Evidence and examples

- The source traces the build chain from shared understanding through tracer-bullet tickets, implementation, tests, and review.
- The generated wizard templates encode safety behavior in reusable helpers. The changelog shows how specific failures led to changes in those helpers and in the pack’s routing and issue-tracking guidance.

## Practical implications

Record decisions and behavioral contracts in durable artifacts that fresh sessions can use. Add a skill when its behavior cannot already be composed from existing skills.

## Limitations and open questions

This is an architecture snapshot. Its workflow presumes that people and agents can use shared documents or a tracker as the project’s source of decisions.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Configuration and Skill Lifecycle|Agent Configuration and Skill Lifecycle]]
- [[AI Engineer - Knowledge Graph/Concepts/Human Role and Specification Layers|Human Role and Specification Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/pocock-skills-repository-architecture|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a ground-up architecture analysis of **mattpocock/skills** (`https://github.com/mattpocock/skills`), Matt Pocock's agent-skill pack for Claude Code, Codex, Copilot, Gemini CLI and any Agent-Skills-compatible harness. Unlike the rest of this repository's notes, this is not a summary of a talk or article but a direct reading of the source: every `SKILL.md` and its supporting reference files across all five lifecycle buckets (`engineering/`, `productivity/`, `misc/`, `in-progress/`, `deprecated/`), the repo's meta-governance layer (`SCOPE.md`, `.out-of-scope/`, `.agents/adr/`), its docs-generation convention (`docs/engineering/`, `docs/productivity/`), its plugin-packaging machinery (`.claude-plugin/`, `scripts/*.mjs`), and its changelog/changeset history as evidence of how the design actually evolved under real usage (190 files total, MIT-licensed, version 1.3.2 at the time of reading). Near-duplicate `agents/openai.yaml` sidecar files (one per skill, ~40 of them, each a thin 2-4 line Codex-UI shim) were sampled rather than read exhaustively once their format was established; every `SKILL.md` and every prose reference file was read in full. Citations below are repo-relative file paths.

### How to read this note

Per the request that produced it, this is organized **bottom-up**: starting from the smallest indivisible unit of the system and building upward through increasingly composite layers, ending with the cross-cutting philosophy that only becomes visible once every layer has been read in order. Two existing notes in this repository — "Full Walkthrough Workflow for AI Coding — Matt Pocock" and "Pocock vs Pstack vs Osmani Which Skill Pack Wins?" — already cover Matt Pocock's day-to-day *workflow* and a third party's high-level *comparison* of this pack against others. This note does neither: it is the first direct reading of the skill pack's actual source, and goes under both of those for evidence rather than repeating their conclusions.

---

## Layer 0: The Physical Unit, and a Repo That Enforces Its Own Format

A skill here is the same shape as in any Agent-Skills-compatible repo: a directory under `skills/<bucket>/<name>/` with a `SKILL.md` (YAML frontmatter + Markdown body), optional reference files the body links to, and optional scripts. Two conventions make this repo's physical layer stricter than the bare format requires.

- **Every skill carries a second, parallel frontmatter file: `agents/openai.yaml`.** This is Codex-specific UI metadata (`interface.display_name`, `interface.short_description`, and for user-invoked skills, `policy.allow_implicit_invocation: false`) that must be kept in sync with the `SKILL.md`'s own `disable-model-invocation` flag (`.agents/invocation.md`: "Keep the two in sync: a skill is user-invoked in both harnesses or neither"). This is the repo's answer to multi-harness portability at the frontmatter level — not a translation doc read on demand (as Pstack's `docs/harness/claude-code.md` is), but a file that must physically exist and agree, checked nowhere automatically; it is a convention enforced by review discipline, not tooling.
- **`scripts/check-frontmatter.mjs` is the one piece of enforced structure.** It walks every `SKILL.md`, parses the frontmatter block with the same YAML parser the `skills` installer uses, and fails the build if `name`/`description` are missing or the YAML doesn't parse "strict" — explicitly so a skill that would silently be skipped on install fails in CI first (`scripts/check-frontmatter.mjs:1-2`). This is the repo's only automated check; everything else (bucket membership, docs-page existence, invocation-flag agreement) is enforced by `CLAUDE.md`'s prose rules and the maintainer's own review, not code.
- **Five lifecycle buckets replace Pstack's flat skill directory.** `engineering/` and `productivity/` are *promoted* (shipped in the plugin, get a docs page, are indexed in the top-level README); `misc/` is frozen and unmaintained; `in-progress/` is public beta, explicitly excluded from the plugin; `deprecated/` is retired skills, currently empty by policy ("a retired skill is deleted, and the changeset that removes it names whatever replaced it" — `skills/deprecated/README.md`). `CLAUDE.md` states the invariant directly: "Every skill in `engineering/` or `productivity/` ... must have a reference in the top-level `README.md` and an entry in `.claude-plugin/plugin.json`'s `skills` array ... Skills in `misc/`, `in-progress/`, and `deprecated/` must not appear in either." Pstack has no equivalent staging concept — every skill there ships; here, shipping is a promotion a skill has to earn.
- **`.claude-plugin/plugin.json`'s `skills` array is an explicit allowlist of paths, not a directory scan**, specifically because Codex's plugin manifest can only take one path string and would otherwise either ship the non-promoted buckets wholesale or require symlinks Codex strips on install (`.agents/adr/0002-ship-as-a-claude-code-plugin.md`). The ADR records two rejected escape hatches (pointing at `./skills/` wholesale; committing duplicate flat copies) before settling on "ship Claude Code now, defer Codex" — and a later dated update in the same file shows Codex's own constraint changing underneath the decision (`main` later accepted a `skills` string array) without the repo ever having to revisit the choice, because the explicit-array approach already worked for both.

The seed every higher layer builds on: this repo treats "is this skill allowed to exist in the shipped set" as a first-class, auditable question — a concern Pstack's single-tier skill library never has to answer.

---

## Layer 1: The Atomic Layer — One Interview Primitive, One Meta-Theory of Writing for Agents

Where Pstack has 24 named `principle-*` skills as its atomic layer, this repo's bottom is narrower and denser: one behavioral primitive, and one long reference document that is the theory *behind* every other skill in the repo, including itself.

**The behavioral primitive is `grilling`** (`skills/productivity/grilling/SKILL.md`), 26 lines, model-invoked. It defines a **design tree** (every decision branches into the decisions hanging off it), worked in **rounds** against the **frontier** (every decision whose prerequisites are already settled — "the questions you can ask *now* without guessing at answers you haven't heard yet"). Each round is numbered, carries the model's own recommended answer so "yes" accepts it (a specific, changelog-documented fix — `CHANGELOG.md` 1.3.2: "so agreeing never means answering 'no'", issue #706), and facts the agent could look up itself are explicitly never the user's job to supply ("dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself"). Nine user-invoked skills are one-line wrappers that call this single primitive: `grill-me` is literally `Call the Skill tool with "grilling"` and nothing else (`skills/productivity/grill-me/SKILL.md:7`). This is the repo's DRY mechanism, and it is sharper than Pstack's "principle skills referenced by name": here the *entire behavior* of several user-facing commands is this one file, invoked, not merely a cited rule.

**The theory document is `writing-for-agents`** (`skills/productivity/writing-for-agents/SKILL.md` + `SKILL-MECHANICS.md`), and it is the single densest file in the repository. It defines, with working vocabulary used nowhere else in this analysis but load-bearing everywhere in the repo's own design:

- **Context pointer**: a reference held in context that names out-of-context material and encodes the condition for reaching it — a skill's `description` field is one; a line in `CLAUDE.md` naming a doc is the same object.
- **Two loads**: **context load** (the cost of always-loaded material, paid every turn whether or not it fires) versus **cognitive load** (the cost on the human of remembering which documents exist and when to reach for each) — the user-invoked/model-invoked split in `.agents/invocation.md` is this trade-off made concrete: a user-invoked skill pays zero context load and all cognitive load; a model-invoked one inverts the trade.
- **The information hierarchy**: in-file step → in-file reference → disclosed reference, with **progressive disclosure** as the move down the ladder and **co-location** as its within-file companion.
- **Leading words**: a compact, pretrained concept (*tracer bullet*, *fog of war*, *frontier*) repeated as a token rather than restated as a sentence, which "anchors a whole region of behaviour in the fewest tokens, by recruiting priors the model already holds" — and the explicit warning that **negation** ("don't do X") drags the forbidden behavior into context and makes it more available, not less, so every hard guardrail should be paired with its positive restatement.
- **No-ops**: an instruction the model already obeys by default, detected by a model-relative test (does it change behavior versus the default?) rather than a reader-relative one, with the fix for a no-op leading word being a *stronger* word, not deletion of the technique.

This single document is then used, not just stated: `retro` calls it on every run specifically to judge steering files against its own definitions (and a prior issue asking to defer that load until the skill *writes* something was explicitly rejected — `.out-of-scope/lazy-load-writing-for-agents.md` — because a retro that only reads still needs the yardstick). The repo's entire vocabulary of "model-invoked vs. user-invoked," "router skill," "disclosed reference" is this one file's terms used consistently everywhere else, the same way Pstack's `codebase-design`-equivalent terms (module, seam, adapter) recur everywhere once named. The difference in kind: Pstack's atomic layer is 24 *behavioral rules*; this repo's is one *interview engine* plus one *theory of how to write every other file in the repo*, including the files that constitute the interview engine itself.

---

## Layer 2: The Verb Layer — Stateful Wrappers, Domain Modeling, and Deep-Module Vocabulary

Above the primitive sit skills that either add state to `grilling` or define a second, independent vocabulary layer other skills consume.

- **`grill-with-docs`** is a two-line skill: `Call the Skill tool twice, for "grilling" and "domain-modeling"` (`skills/engineering/grill-with-docs/SKILL.md:7`). `domain-modeling` (`skills/engineering/domain-modeling/SKILL.md`) is the *active* discipline of challenging fuzzy terms against `GLOSSARY.md`, stress-testing domain relationships with scenarios, and writing ADRs — explicitly distinguished from merely *reading* the glossary ("a one-line habit any skill can do"). The ADR-worthiness test it defines (hard to reverse, surprising without context, the result of a real trade-off — all three required) is reused verbatim by `improve-codebase-architecture` when deciding whether a rejected deepening candidate earns a permanent record.
- **`codebase-design`** (`skills/engineering/codebase-design/SKILL.md` + `DEEPENING.md` + `DESIGN-IT-TWICE.md`) is a second, independent glossary — **module, interface, depth, seam, adapter, leverage, locality** — explicitly rejecting Ousterhout's own "depth as a ratio of implementation-lines to interface-lines" metric in favor of "depth-as-leverage," because a ratio metric "rewards padding the implementation." `DEEPENING.md` classifies a dependency by four categories (in-process, local-substitutable, remote-but-owned via ports & adapters, true-external via mock) to decide how a deepened module should be tested across its seam, and states the discipline's load-bearing rule twice over: "one adapter means a hypothetical seam, two adapters means a real one." `DESIGN-IT-TWICE.md` operationalizes Ousterhout's "Design It Twice" as a literal parallel-subagent pattern: 3+ fresh-context agents, each given a *different* design constraint (minimize interface, maximize flexibility, optimize the common case), producing genuinely different artifacts to compare rather than one agent asked to "consider alternatives."
- **`teach`** is the one skill in this layer with no connection to `grilling` at all — a fully separate stateful system (`MISSION.md`, `GLOSSARY.md`, `learning-records/`, `lessons/*.html`) built around the pedagogy distinction between **fluency strength** (in-the-moment retrieval) and **storage strength** (long-term retention), explicitly warning that fluency "can give the user an illusory sense of mastery" while only storage strength is the real goal — a domain-modeling vocabulary borrowed from spaced-repetition research and applied to an agent's own teaching loop, parallel in shape to (but independent of) the `GLOSSARY.md`/ADR convention used everywhere else in the repo.
- **`to-questionnaire`** inverts `grilling`'s direction: instead of interviewing the user about a subject, it interviews the user about **the send** — who the questionnaire is for, what they need back — and aims the generated questions at the gap between what the recipient knows and what the user needs. It is explicitly the mirror image of `grill-me`, built from the same interview instinct pointed outward instead of inward.

---

## Layer 3: The Orchestration Layer — `ask-matt`'s Flow Map and the Build Chain It Routes

`ask-matt` (`skills/engineering/ask-matt/SKILL.md` + `PHASE-BOUNDARIES.md`) is this repo's `poteto-mode` equivalent, but it is explicitly **not** an executor — it is a pure router that never invokes anything itself, stating up front: "Before stating what a skill does or recommending a step be skipped, read that skill's `SKILL.md`: the summaries here are for orientation only." It defines one **main flow** (idea → ship), two **on-ramps** that merge onto it, several **standalone** skills off the flow entirely, and a **phase boundary** decision tree that is itself a second, self-contained reference.

The main flow: `grill-with-docs` (sharpen the idea, stateful) → optional prototype detour bridged by `handoff` → branch on multi-session scope → `to-spec`/`to-tickets` (spec and tracer-bullet tickets with explicit **blocking edges**) → `implement` per ticket *or* `implement-spec` for the whole task graph in parallel subagents on one integration branch → `tdd` driving every red-green cycle → `code-review` (two parallel sub-agents, Standards and Spec axes, deliberately never merged into one ranked list so one axis can't mask the other) → `pr` (shapes the body) → `retro` (closes the loop by proposing environment changes, not code changes). Two on-ramps feed this chain from outside: `triage` for issues "you didn't create," and `diagnosing-bugs` for hard bugs, which hands its own post-mortem to `retro` rather than directly to `improve-codebase-architecture` (a routing mistake the changelog records being fixed in 1.3.1 after a user, `@Ygilany`, reported the stale hand-off).

**`PHASE-BOUNDARIES.md` formalizes something Pstack never names explicitly**: the five-option decision (Continue / `/clear` / `/handoff` / subagent / `/compact`) at the boundary between chunks of work inside a session, worked as an ordered tree where "the first yes wins," with `/compact` deliberately placed at the *bottom* of the tree ("the default, not the first reach") because every option above it is cheaper or more precise, and the whole tree is justified by one abstraction — a **primary source** (the session as it happened, full information, little room to move) degrading into a **secondary source** (a summary, lossy, but roomier) at every option except Continue. This is meta-engineering of the agent's own context economy, documented as carefully as any feature skill.

---

## Layer 4: A Worked Example of Dogfooding — the Wizard Template and Its Own Safety Gates

`skills/engineering/wizard/template.sh` is this repo's clearest instance of "the skill writes the artifact, and the artifact enforces its own discipline" — the same move Pstack's `watch-pr` CLI makes, at much smaller scale. The `wizard` skill's job is to scope a human-only procedure (provisioning infrastructure, copying API keys) and generate a bash script from a fixed, never-hand-edited library (everything above a literal `STAGES` marker in the file) plus an author-written stage sequence below it.

The library encodes several non-obvious safety properties directly in its helper functions, not in prose the author has to remember to apply:

- `write_env` is idempotent (upserts a key rather than appending duplicates), creates the file at mode `0600`, and writes through an existing symlink while preserving its mode — three separate bugs the changelog shows were reported and fixed one at a time across versions (`CHANGELOG.md` 1.3.2, issue #811: "writes through a symlinked `.env` and keeps an existing file's mode").
- `ask_secret` hides input and, on re-run, offers the existing value as a default without ever displaying it — a UX detail (Enter-keeps-current) whose *decoding* of a double-quoted `.env` value was itself a separately reported and fixed bug (issue #1220), visible proof the template is maintained against real failures, not written once and left alone.
- `set_secret`/`set_var` fail soft: if `gh` is missing or unauthenticated, they record the gap in a `SKIPPED` array and print a one-line manual fallback, rather than aborting the whole wizard over one unreachable integration.
- Every `stage` call clears the screen first, specifically so "only the current step is visible" and nothing the human needs scrolls away — a deliberate constraint on how much the generated script is allowed to show at once, independent of what any individual wizard author writes.

The `wizard` skill's own completion criterion is adversarial toward its own output: step 4 requires the author to "trace it statically... every value from step 1 is captured and lands where step 1 said, and every `set_secret` name exactly matches a `secrets.*` reference in CI" — and explicitly forbids running the generated script end-to-end, since it blocks on human input by design. The skill that writes automation is barred from testing that automation by running it.

---

## Layer 5: The Deepest Subsystem — `wayfinder`, a Fog-of-War State Machine for Planning Oversized Work

If Pstack's deepest subsystem is a compiler, this repo's is a **state machine for planning**, and it is the single most structurally dense skill in the pack (`skills/engineering/wayfinder/SKILL.md`, 129 lines, denser per-line than anything else read). `wayfinder` exists for the one case every other skill here explicitly refuses to handle: an effort "too big for one session," where "the way from here to the destination isn't visible yet."

Its vocabulary, worked out precisely enough to be mechanically implementable against three different issue-tracker backends (GitHub native blocking, GitLab, local Markdown — each given its own tracker-specific "Wayfinding operations" section in `setup-matt-pocock-skills`'s seed templates):

- **The map** is a single issue (`wayfinder:map` label) whose body is deliberately an **index, not a store**: "a decision lives in exactly one place, its ticket... the map never restates it, only gists it and links." This is the same no-duplication discipline `writing-for-agents` names generally, applied to a tracker's own data model.
- **Tickets** are child issues, each sized to one 100K-token session, each carrying exactly one `wayfinder:<type>` label — never a triage label, because "they are decisions, not implementation work." Four types, split along a second axis the skill names explicitly: **HITL** (human in the loop, resolved only through a live exchange — "a grilling agent that answers its own questions has broken this") versus **AFK** (agent alone). Research is AFK; Prototype and Grilling are HITL; Task can be either, and is the one type that *does* rather than decides.
- **The frontier** is the open, unblocked, unclaimed children — the same frontier concept `grilling` defines for decision trees, reused here for a tracker's dependency graph, and a session **claims** a ticket by assigning it to itself *before any work*, so the assignment itself is the concurrency primitive across sessions working the same map in parallel.
- **Fog of war** is the deliberately incomplete remainder: "don't chart what you can't yet see." The test for whether something is a ticket or still fog is sharpness, not actionability — "**Ticket when** the question is already sharp, even if it's blocked... **Not yet specified when** you can't yet phrase it that sharply" — and fog only ever graduates toward the destination, never backward.
- **Out of scope** is a third bucket, distinct from both: work ruled beyond the destination gets closed with one line and never re-enters the fog, because "out-of-scope work never graduates... and then as a fresh effort, not a resumption."

The invocation protocol enforces its own patience: "never resolve more than one ticket per session, with the exception of research tickets," and when the map finally clears, it explicitly refuses to hand straight to `implement` — "it hands off, it doesn't build: merge onto the main flow at `to-spec`... Looping the map straight into `implement` skips that collapse and throws the linked detail away." A planning system this carefully specified, cross-referenced against three tracker backends in the companion setup skill, with its own vocabulary that nothing else in the repo reuses wholesale (only `frontier` crosses over from `grilling`), is the clearest single piece of evidence that this repo treats "planning at a scale no single context window can hold" as its hardest design problem — harder, by the density of the prose alone, than any feature-building skill in the main chain.

---

## Layer 6: Applying the Whole Stack to the Repo's Own Governance — `triage`, `SCOPE.md`, and `.out-of-scope/`

Where Pstack's Layer 6 is `benny`, a Slack automation applied to a production support channel, this repo's unattended-automation analog is turned on itself: the `triage` skill, run against this repo's own live GitHub issues and PRs, posting AI-authored comments to a public audience with no human review in the loop for each individual comment.

The safety engineering here is institutional rather than cryptographic, but just as deliberate:

- **A mandatory disclaimer on every post**: "Every comment or issue posted to the issue tracker during triage **must** start with this disclaimer: `> *This was generated by AI during triage.*`" (`skills/engineering/triage/SKILL.md`) — provenance stated up front rather than left for a reader to infer, the same instinct as Pstack's evidence-over-self-report principle, applied to public-facing output instead of internal verification.
- **A verification step before any grilling or labeling**: for a bug, reproduce it from the reporter's own steps; for a PR, check out the diff and run the actual tests or commands it claims pass — "report what happened: confirmed (with code path), failed, or insufficient detail." The skill refuses to triage on the reporter's or contributor's word alone.
- **A durable, structured rejection memory** (`.out-of-scope/`, `OUT-OF-SCOPE.md`): one file per *concept*, not per issue, written "in a relaxed, readable style, more like a short design document than a database entry," explicitly distinguishing rejection (a feature the maintainer doesn't want — written here) from closure-as-already-implemented (a feature that already exists — pointed to in a comment, never recorded here, because "recording it would poison the dedup checks with false rejections"). Nine of these files already exist for the pack's own meta-decisions — frozen `misc/` skills, no new skills accepted even with a ready branch, no hard limit on grilling questions, no verify mode for setup, no guards against subagent recursion — each closing with a dated `## Prior requests` list of the actual issue numbers that asked and were told no, which is both institutional memory and a literal audit trail of the maintainer's own design taste holding firm under repeated pressure.
- **`SCOPE.md`'s two-part bar**, checked before anything else: an idea must describe an *observed failure* ("a hypothetical improvement ... does not clear this part") **and** fit the philosophy (not already rejected in `.out-of-scope/`, not a config option, not a harness-specific branch). Both parts have to clear; size is explicitly irrelevant ("a one-word fix and a rewrite face the same bar").
- **AGENT-BRIEF.md's durability-over-precision discipline**: a brief posted when an issue moves to `ready-for-agent` must describe interfaces and behavioral contracts, never file paths or line numbers, because the issue "may sit in `ready-for-agent` for days or weeks" while the codebase changes underneath it — the brief has to survive refactors it can't see coming, the same way `to-spec`'s and `to-tickets`' templates independently ban file paths and line numbers for the same stated reason ("they go stale").

The whole chain — verify, check `.out-of-scope/`, disclaim provenance, write a durable brief that assumes the codebase will have moved by the time anyone reads it — is this repo's version of fail-closed, evidence-based automation applied to the one surface where a mistake is maximally visible: a public open-source repo's own issue tracker.

---

## Cross-Cutting: What the Bottom-Up View Reveals That the README's Feature List Doesn't

1. **The repo is a working demonstration of its own `writing-for-agents` theory, not a theory kept separate from the skills it governs.** Every structural choice documented in Layers 0-6 — bucket staging as context-load triage, `grilling`'s frontier as a literal implementation of the information hierarchy, `wayfinder`'s "ticket vs. fog" test as a sharpness-not-actionability distinction, the leading-word discipline visible in every skill's chosen vocabulary (seam, frontier, tracer bullet, fog of war, blast radius) — is an instance of a rule `writing-for-agents` states once, abstractly, for any document an agent consumes. Pstack's principles are a style guide layered on top of code that happens to follow it; here the theory document and the skills that follow it are drawn from the same well, and the theory is explicit about being that well.
2. **The CHANGELOG and `.changeset/` history are themselves primary architectural evidence, not just release notes.** Nearly every fix recorded there traces back to a specific, numbered GitHub issue from a real user hitting a real failure mode (`wizard`'s `.env`-symlink bug, `to-tickets`' sub-issue wiring, `ask-matt`'s stale routing advice) — this repo's design has visibly been shaped by adversarial field use at a scale Pstack's note has no equivalent record of, because the docs pages' own "Common questions" sections are explicitly required to be sourced from "the wiki," "this repo's issues," and "`CHANGELOG.md`," never invented ("the count stays honest to the evidence... an invented question teaches the reader nothing" — `.agents/writing-docs.md`).
3. **"No new skills" is this repo's version of Pstack's "no planning skill" stance: a philosophy enforced structurally, not aspirationally.** `.out-of-scope/new-skills.md` states the rule that governs the whole pack's size: "if you can compose the behaviour from existing skills, it doesn't get a new skill." This is why `grill-me`, `grill-with-docs`, and `to-questionnaire` are all thin wrappers over `grilling` rather than three independent interview implementations, and why a repo with 190 files only ships 27 promoted skills from two buckets — composition over proliferation is a closed door (nine rejected proposals cited by number, including one that arrived with a ready branch), not a preference stated once and left unenforced.
4. **Harness portability here is a naming discipline, not a translation document.** Pstack solves multi-harness support with a dense lookup table (`docs/harness/claude-code.md`) translating one harness's primitives into another's. This repo solves the same problem one level earlier, by never writing a harness-specific instruction in the first place: skills name the Skill tool rather than a `/slash`-style mention ("Naming the tool is what gets it fired... spelling that out gets a higher hit rate"), fresh-context-window instructions are stated explicitly because "some harnesses (Codex, for one) fork the parent conversation by default" (a fix the changelog shows landing across eight skills in a single PR, #1341, once the gap was spotted), and skill names are never renamed to dodge a harness's own built-in command of the same name — `.out-of-scope/harness-name-collisions.md` puts the burden of resolving a name clash on the harness's own namespacing, not on this repo chasing a moving target across five different products.

[mattpocock/skills on GitHub](https://github.com/mattpocock/skills)

This note directly covers a ground-up architecture reading of Matt Pocock's skill pack: the `grilling` interview primitive and the `writing-for-agents` meta-theory that both defines and is demonstrated by every other skill in the repo, the domain-modeling and deep-module vocabulary layers, the `ask-matt` router and the main build chain it maps, the self-enforcing `wizard` template, the `wayfinder` fog-of-war planning state machine, and the `triage`/`SCOPE.md`/`.out-of-scope/` governance layer the pack applies to its own public issue tracker — plus the cross-cutting evidence, drawn from the repo's own changelog, that this design has been shaped by real field failures rather than written once and left untested.
