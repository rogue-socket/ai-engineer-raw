---
title: "Pstack Architecture — A Bottom-Up Analysis"
category: AI Engineering
source_type: Repository architecture analysis
source_url: https://github.com/cursor/plugins/tree/main/pstack
organization: "Lauren Tan / Cursor"
tags:
  - ai-engineering
  - agent-skills
  - verification
---
# Pstack Architecture — A Bottom-Up Analysis

## Overview

A source-level reading of Lauren Tan’s Pstack. The pack composes small, retrievable principles into investigation and verification skills, then uses playbooks to coordinate larger jobs.

## Central claim

Pstack makes trustworthy output a product of how work is routed, how state is isolated, and what evidence tools can produce.

## Key concepts and mechanisms

- The snapshot identifies 24 individually addressable principles that workflow skills can load when relevant. Its design guidance favors prototyping before fixing an implementation plan.
- `poteto-mode` selects a playbook. A worker contract and a separate model policy govern delegated tasks and model selection.
- The `statechart` compiler draws Mermaid charts from TLA+ model-checker traces and checks that the resulting chart preserves modeled transitions and counterexample loops.
- The `watch-pr` tool and `benny` automation illustrate the same design across different scales. They use observable state and narrow worker permissions to constrain what work can proceed.

## Evidence and examples

- The statechart example follows a small counter through model checking, rendering, and consistency validation.
- The analysis traces the user-facing feature map, recorded reproduction evidence, ownership checks, and compensation for incomplete automation steps.

## Practical implications

Keep durable principles discoverable, encode repeatable behavior in tools, and make evidence a prerequisite for consequential steps. The daily workflow walkthrough gives a complementary developer view.

## Limitations and open questions

This source is a repository snapshot. The formal tooling verifies modeled behavior and the accuracy of its representation under the modeled conditions.

## Knowledge graph

- [[AI Engineer - Knowledge Graph/Concepts/Agent Harnesses and Runtime|Agent Harnesses and Runtime]]
- [[AI Engineer - Knowledge Graph/Concepts/Skill Pack Architecture and Orchestration|Skill Pack Architecture and Orchestration]]
- [[AI Engineer - Knowledge Graph/Concepts/Verification and Guardrails|Verification and Guardrails]]

See the [[AI Engineer - Structured/Pstack- How a Cursor Engineer Ships Code With AI — Eric Tech|Developer Guide companion on Pstack]].


<!-- kg-source -->
[[AI Engineer - Knowledge Graph/Graph/Sources/tan-pstack-architecture|Entities, relations, and evidence]]
<!-- /kg-source -->
## Source notes (verbatim)

**Category:** AI Engineering — how agentic systems, harnesses, models, and evaluation are architected.

Here is a ground-up architecture analysis of **Pstack** (`[https://github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack)`), the open-source Cursor/Claude Code plugin authored by **Lauren Tan** ("Poteto" — principal engineer at SpaceX, technical staff at Cursor, React core team member). Unlike the rest of this repository's notes, this is not a summary of a talk or article but a direct reading of the source: every `SKILL.md`, every reference file, every script, the full `poteto-mode` orchestrator and its 17 playbooks, the `watch-pr` TypeScript CLI, the complete `statechart` TLA+-to-Mermaid compiler pipeline, and the dormant `benny` Slack automation pack (554 files total, MIT-licensed, version 0.15.48 at the time of reading). The ~300 near-duplicate TLA+ regression-test fixtures under `statechart/scripts/test/corpus/` and the `.test.ts` unit test files were sampled rather than read exhaustively, since they are golden-output snapshots of behavior already fully specified in the source files that *were* read in full; everything else was read file by file. Citations below are repo-relative file paths, since this is a codebase rather than a talk or article.

### How to read this note

Per the request that produced it, this is organized **bottom-up**: it starts from the smallest indivisible unit of the system (a single principle, a single file-format convention) and builds upward through increasingly composite layers, ending with the cross-cutting architectural philosophy that only becomes visible once you've seen every layer. Nothing here is inferred from the README's marketing language — every claim traces to a specific file.

---

## Layer 0: The Physical Unit — What a "Skill" Actually Is

Before any concept, the format. Every skill in Pstack is a directory under `skills/<name>/` containing at minimum a `SKILL.md` with YAML frontmatter (`name`, `description`, and almost universally `disable-model-invocation: true`) followed by a Markdown body, plus optional `references/` (longer prose the skill links to but doesn't inline), `scripts/` (executable code the skill shells out to), and `playbooks/` (only for `poteto-mode`) (`skills/*/SKILL.md` throughout; `plugin.json`, `.cursor-plugin/plugin.json`).

- **`disable-model-invocation: true` is load-bearing, not incidental.** Nearly every skill sets this flag, meaning the model cannot trigger the skill on its own judgment from its description alone — it only loads when a human types the slash command, or when another skill (chiefly `poteto-mode`) explicitly invokes it. This is a deliberate inversion of the more common pattern (where skills auto-trigger from a matched description): Pstack treats most of its ~40 skills as a **library poteto-mode calls**, not as independent agents competing to activate on ambiguous signals. The exceptions prove the rule: `setup-pstack` has no `disable-model-invocation` line at all, because it's explicitly meant to be the one skill that *can* load from the user's own words during onboarding (`skills/poteto-help/SKILL.md`: "Only `/setup-pstack` loads from the user's words").
- **Frontmatter `description` doubles as a routing index, even when invocation is disabled.** Because `poteto-help` and `poteto-mode` both need to map a user's plain-English intent to the right skill, every description is written as a trigger condition ("Use for X, Y, or Z") rather than a pure summary — the description *is* the dispatch table (`skills/poteto-help/SKILL.md`, the "Pick a skill" table cross-referencing every skill's description).
- **Scripts are isolated, not inlined.** Any skill with executable logic (`show-me-your-work/scripts/log.sh`, `statechart/scripts/*.ts`, `poteto-mode/scripts/*`) keeps that logic in versioned files the skill's prose merely references by relative path — never pastes inline. This is `principle-build-the-lever` (below) applied to the skills themselves: a script is "the artifact a reviewer can rerun," and keeping it as a real file means it has its own diff history, can have its own tests, and can be audited independently of the prose that invokes it.

This single structural choice — skills as an invokable library, not autonomous triggers — is the seed every higher layer builds on.

---

## Layer 1: The Atomic Layer — 24 Principles

Beneath every workflow skill sits a layer of 24 **principle skills** (`skills/principle-*/SKILL.md`), each one a single named rule, almost always under 15 lines, with no workflow of its own. `poteto-mode` inlines a compressed index of all 24 directly in its own `SKILL.md` and re-reads that index "at task start" (`skills/poteto-mode/SKILL.md`, "## Principles"), and every other skill that needs a principle references it **by name as a link**, never by re-explaining it (e.g., `skills/correct/SKILL.md` citing "the **principle-fix-root-causes** and **principle-redesign-from-first-principles** skills"). This is the system's core DRY mechanism: write a rule once, as a standalone file, and let every consumer point at it.

The 24 are grouped into four families by what kind of decision they govern:

**Core (10) — how much to build, and when to rethink the shape:**
- `laziness-protocol`: bias toward deletion and the smallest diff that solves the problem (`skills/principle-laziness-protocol/SKILL.md`).
- `foundational-thinking`: get the data shape right before writing logic; ask what happens if a concurrent actor mutates shared state (`skills/principle-foundational-thinking/SKILL.md`).
- `redesign-from-first-principles`: integrate a new requirement as if it had been foundational from day one, not bolted on (`skills/principle-redesign-from-first-principles/SKILL.md`).
- `attack-the-premise`: when two or more fixes sharing one assumption have failed the same gate, write the assumption down and test *it* directly before writing a third fix (`skills/principle-attack-the-premise/SKILL.md`).
- `subtract-before-you-add`: remove dead weight before building on top of it (`skills/principle-subtract-before-you-add/SKILL.md`).
- `minimize-reader-load`: count the layers between a question and its answer and the hidden state a reader must hold in their head; collapse one-caller wrappers (`skills/principle-minimize-reader-load/SKILL.md`).
- `outcome-oriented-execution`: for planned migrations with explicit phase boundaries, converge on the target architecture rather than preserving every intermediate state as stable (`skills/principle-outcome-oriented-execution/SKILL.md`).
- `experience-first`: choose user delight over implementation convenience; ship fewer, more polished features (`skills/principle-experience-first/SKILL.md`).
- `exhaust-the-design-space`: build 2–3 competing prototypes before committing to a novel decision (`skills/principle-exhaust-the-design-space/SKILL.md` — notably the thinnest file in the entire repo, a single sentence; its substance lives in the `arena` skill it feeds).
- `build-the-lever`: for any non-trivial work, build the tool that does it or proves it, rather than doing it by hand — "the tool is the artifact a reviewer can rerun" (`skills/principle-build-the-lever/SKILL.md`).

**Architecture (6) — where state, validation, and compatibility live:**
- `model-the-domain`: encode the domain in a data structure (state machine, discriminated union, registry) instead of scattered conditionals; the tell that you skipped this is a growing if/else chain or a second boolean that must stay in sync with the first (`skills/principle-model-the-domain/SKILL.md`).
- `boundary-discipline`: concentrate validation at system boundaries (CLI args, network, external APIs); trust internal types completely inside (`skills/principle-boundary-discipline/SKILL.md`).
- `type-system-discipline`: make illegal states unrepresentable, brand semantic primitives, parse external data at the boundary (`skills/principle-type-system-discipline/SKILL.md`).
- `make-operations-idempotent`: every state-changing operation must converge to the same end state regardless of how many times it ran or where a prior run crashed (`skills/principle-make-operations-idempotent/SKILL.md`).
- `migrate-callers-then-delete-legacy-apis`: migrate every caller and delete the old API in the same wave, not behind a compatibility shim (`skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md`).
- `separate-before-serializing-shared-state`: when concurrent actors might write the same file/branch/key, default to giving each its own, and reach for a lock only when one shared writer is a real invariant (`skills/principle-separate-before-serializing-shared-state/SKILL.md`).

**Verification (5) — what counts as proof:**
- `prove-it-works`: verify the real artifact (run the feature, read the actual stored value) — "it compiles" or a self-report never counts (`skills/principle-prove-it-works/SKILL.md`).
- `fix-root-causes`: trace a symptom to the first place the system did something wrong; a guard is only a fix if the state it handles is legitimate (`skills/principle-fix-root-causes/SKILL.md`).
- `sequence-verifiable-units`: break multi-step work into units that each end in a checkable state, verifying each before the next rather than batching checks at the end (`skills/principle-sequence-verifiable-units/SKILL.md`).
- `test-behavior-not-implementation`: a test must fail when user-observable behavior breaks and keep passing when only internals change — judged against two imagined edits (`skills/principle-test-behavior-not-implementation/SKILL.md`).
- `explain-the-number`: before trusting a measured number, name what limits it and rule out that it measured something else (`skills/principle-explain-the-number/SKILL.md`) — this is the principle that the `benchmark-checklist` skill operationalizes into seven concrete questions (below).

**Delegation (2) — keeping parallel/async work sane:**
- `guard-the-context-window`: route bulk reading to subagents; keep only distilled findings in the main thread (`skills/principle-guard-the-context-window/SKILL.md`).
- `never-block-on-the-human`: for reversible work, proceed and present the result rather than asking "should I do X?" — reserve confirmation for truly irreversible actions (`skills/principle-never-block-on-the-human/SKILL.md`).

**Meta (1) — how the system improves itself:**
- `encode-lessons-in-structure`: when you catch yourself repeating an instruction, encode it as a lint/type/runtime-check/script instead of adding more prose (`skills/principle-encode-lessons-in-structure/SKILL.md`). This single principle is the hinge the entire "harness over prose" philosophy (Layer 6) turns on.

---

## Layer 2: The Verb Layer — Skills Built Directly on Principles

Above the principles sits a layer of ~32 "verb" skills — one action each, composed from one or more principles. They cluster into five functional families.

### 2a. Investigation primitives (read-only, build a mental model before touching code)
- `how` spawns one read-only subagent to explain "how does X work" at the level of a senior engineer onboarding onto the subsystem (`skills/how/SKILL.md`).
- `why` answers from the *record*, not the code — commits and PR discussions, with the agent's own inferences explicitly marked as inferences and a statement of what the record simply doesn't answer (`skills/why/SKILL.md`). The how/why split is explicit: "`how` explains what the code does. `why` explains why it's shaped that way" (`skills/poteto-help/SKILL.md`).
- `teach` runs `how` and `why` in parallel and weaves their findings into one plain explanation built up "diagram by diagram" — one new element added per redraw rather than one dense all-at-once diagram (`skills/teach/SKILL.md`).
- `recall` rebuilds a user's own recent working context by fanning out parallel subagents across their own chat transcripts, cross-checked against the "shared record" (tickets, incidents, prior fixes) (`skills/recall/SKILL.md`).
- `blast-radius` finds what a small-looking change could break *outside* the diff — and explicitly refuses to trust its own writeup, instead ranking every safety claim on a 5-step "how sure are you" ladder from "you said so" (worthless) up to "you reproduced it in the running app" (`skills/blast-radius/SKILL.md`).

### 2b. Multi-model synthesis primitives (the system's most distinctive idea)
- `arena` runs N parallel candidate attempts at **the same brief**, each in its own worktree, then has a cross-judge from a *different model vendor* than the parent score them against a rubric defined before any candidate starts, picks a base, and manually **grafts** 1–2 good ideas from the losers into it rather than averaging or pasting mechanically (`skills/arena/SKILL.md`). The vendor-diversity rule is explicit and mechanical: "Fable counts as Claude for that check, so use the first entry from another vendor."
- `swarm` is `arena`'s sibling for coverage, not design: N workers each take an independent slice or race arm, report `PASS`/`ISSUES`/`BLOCKED`, and get aggregated into one report — no base-picking, no grafting (`skills/swarm/SKILL.md`). The repo is careful to keep these two mental models distinct everywhere they're mentioned.
- `interrogate` spawns adversarial reviewers (reusing `arena`'s fan-out machinery) whose only job is to **break** a diff or design, with a finding kept only if a rerun of the exact command the adversary ran proves it breaks the stated intent — findings a rerun can't reproduce are discarded, and the report explicitly lists what was dropped and why (`skills/interrogate/SKILL.md`).
- `eval` (a `poteto-mode` playbook, not a standalone skill) applies the same blind-judging discipline to testing a *skill change itself*: candidates never see the words "eval," "test," or "candidate," never know rival candidates exist, and chain-following is graded from which files a candidate actually opened (read from its real transcript), never from its own self-report (`skills/poteto-mode/playbooks/eval.md`).

### 2c. Writing-discipline primitives
- `unslop` is a numbered catalog of 20+ specific AI writing tells to strip (banned words like "delve"/"crucial"/"testament," banned structures like "not just X but Y," a ban on abstract metaphor nouns including, pointedly, "harness" and "scaffolding" themselves) (`skills/unslop/SKILL.md`).
- `no-comments` spawns a dedicated adversarial subagent, **Comment Sicko** (`agents/comment-sicko.md`), whose entire persona is "I hate comments" — it deletes essentially all of them except license headers, doc comments on public APIs, and genuinely external-dependency surprises, and specifically flags any `// do not remove` or `IMPORTANT` comment as either provably justified (traced via `/why`) or deleted outright, since "a long justification without a proven keep-list exception is a confession."
- `technical-writing` layers four named external style systems (Diátaxis structure, Google developer style, Simplified Technical English rules, Global English syntax) into one checklist, explicitly deferring the slop-catalog itself to `unslop` rather than duplicating it (`skills/technical-writing/SKILL.md`).
- `bro` and `ketchup`/`ketchup-video` are user-facing communication skills: `bro` restates the last message in plain human language (`skills/bro/SKILL.md`); `ketchup` catches a user up on a chat since their last message with a strict word-budget-by-item-count formula and a hard rule that a Markdown table never counts as a "visual" (`skills/ketchup/SKILL.md`); `ketchup-video` renders the same catch-up as a subtitled slide video with a word-count-derived minimum hold time per slide (`skills/ketchup-video/SKILL.md`).

### 2d. Verification-generator primitives (the system's deepest investment)
- `tdd` writes the smallest failing regression test before a bug fix, but explicitly refuses to force a test "through brittle mocks" when a real command/repro is stronger evidence (`skills/tdd/SKILL.md`).
- `benchmark-checklist` operationalizes `explain-the-number` into seven concrete, evidence-demanding questions (why not double, was it tuned, did it break a physical limit, did it error, does it reproduce across alternating runs, does it matter end-to-end, did the work even happen inside the timed region) (`skills/benchmark-checklist/SKILL.md`).
- `create-verification-skill` **interviews the repository, not the user** — it determines the app's surface, run command, and drivable interaction method by reading the codebase, then generates a project-local skill with Launch/Doctor/Drive/Evidence/Cleanup sections plus a per-feature map, and — critically — proves its own generated output once on a scratch change before handing it over: "A generated skill that was never executed is a draft, not a deliverable" (`skills/create-verification-skill/SKILL.md`).
- `maintain-verification-skill` is the upkeep loop for the above: parallel read-only source auditors per feature, then one mandatory live pass, ending in exactly one of `clean`/`changed`/`blocked` (`skills/maintain-verification-skill/SKILL.md`).
- `create-formal-verification-skill` and `maintain-formal-verification-skill` go a level deeper — past what tests can reach into formally modeled properties (concurrency, retries, state machines) — choosing the cheapest adequate tool (model checker, SMT verifier, proof) and proving the generated skill *can fail* on a deliberately broken variant before handing it off, because "a check you have never seen fail proves nothing" (`skills/create-formal-verification-skill/SKILL.md`, `skills/maintain-formal-verification-skill/SKILL.md`).
- `statechart` is the terminal node of this chain and gets its own full treatment in Layer 5, below.

### 2e. Meta / self-improvement primitives
- `automate-me` mines a user's own recent transcripts (scoped strictly to the active workspace's transcript directory, never crossing into other projects) to draft a personal `<name>-mode` skill, with a structured `AskQuestion` flow rather than a blank "describe your style" prompt, explicitly warning against overfitting to one conversation (`skills/automate-me/SKILL.md`).
- `reflect` mines the *current* transcript for durable lessons and routes each to a proposed edit on an *existing* skill, sorted into Accepted/Rejected/Backlog, never editing without approval (`skills/reflect/SKILL.md`).
- `correct` treats a whole repository as the object of improvement: it mines commits, reverts, and review comments for repeated mistake classes, then fixes each at the *highest* enforcement level that works — architecture first, then types, then a lint whose error names the fix, then a test, prose last — and keeps a living table pairing every rule with what mechanically enforces it (`skills/correct/SKILL.md`).
- `setup-pstack` writes a single always-applied rule file mapping each "role" (code, judgment, review-panel seats) to a specific model + reasoning effort, with careful migration logic for detecting and replacing stale defaults across plugin versions without clobbering a user's deliberate overrides (`skills/setup-pstack/SKILL.md`).
- `figure-it-out` is the escape valve for anything the other 21 playbooks don't fit: it designs a brand-new, scaled-rigor playbook on the spot, running a Frame → Design → Run-the-loop → Audit-trail → Verify cycle (`skills/figure-it-out/SKILL.md`).
- `show-me-your-work` is the audit-trail primitive every long-running playbook routes through: a single append-only TSV (ts/phase/decision/why/evidence/result), with a shell helper (`scripts/log.sh`) that defensively neutralizes spreadsheet-formula-injection characters (`=`, `+`, `-`, `@`) in any logged cell — because the log's own author anticipated it being opened in a spreadsheet by a human reviewer, and a PR title or filename is attacker-adjacent text (`skills/show-me-your-work/SKILL.md`, `skills/show-me-your-work/scripts/log.sh`).
- `sharpen` and `reframe` operate one level above a task prompt itself: `sharpen` asks what a top professional would do that wasn't asked for and rewrites the prompt to request exactly that, without doing the task (`skills/sharpen/SKILL.md`); `reframe` teaches the user the *expert vocabulary* for what they're building, including terms borrowed from neighboring fields, with every cited analogy's link actually opened and verified before being kept (`skills/reframe/SKILL.md`).
- `poteto-help` is the system's own documentation front-end — a routing table over every other skill/playbook/principle, with an explicit refusal to do the actual work: "a pstack run spends real tokens, so let them send the prompt" (`skills/poteto-help/SKILL.md`).
- `make-bot-ui` is the one skill entirely about a different product surface (Grok Bot webhooks) — notable mainly for its security discipline: a webhook sender key is requested via a dedicated `secret-request` card, is handled by a local server bound to `0.0.0.0` (not `127.0.0.1`, so a Tailscale peer can reach it) rather than the browser, and the agent is explicitly told it "does not see the sender key in the wake" (`skills/make-bot-ui/SKILL.md`).

---

## Layer 3: The Orchestration Layer — `poteto-mode`

`poteto-mode` (`skills/poteto-mode/SKILL.md`, 111 lines) is the single entry point almost everyone is meant to use ("just use `/poteto-mode`" — `README.md`). Structurally it is thin: it inlines the 24-principle index (Layer 1), a short "Non-negotiables" cross-reference table routing specific triggers to specific skills ("Code → name the data shape first. Across a function boundary → **architect**. Fan-out → **swarm**. Bakeoff → **arena**."), a model-routing policy (below), an autonomy policy, and a list of 22 playbook names. All the actual step-by-step logic lives in 17 separate playbook files under `skills/poteto-mode/playbooks/*.md` (the README's doc counts 22; 17 are present as files, with the remainder — session-pickup-adjacent variants and the always-appended "Opening a PR" — folded in or referenced).

### The worker contract (`skills/poteto-mode/worker.md`)
Every subagent `poteto-mode` spawns is first told, verbatim, to read a tiny 11-line contract before anything else: the bar stated in its kickoff is the *whole* bar (no extra gates invented mid-task), it should never call a tool that shows a human a confirmation dialog, it should stop only for deploys/data deletion/force-pushes/external messages, and every PR it opens must be ready-for-review (never draft) with a strict `## Why / ## What changed / ## Scope / ## Tradeoffs / ## Blast Radius / ## Verification` body capped at 40 lines. This is the single file that makes "never block on the human" (Layer 1) operational for every delegate, regardless of which playbook spawned it.

### Model routing as policy-as-data
Rather than hard-coding a model per task type, every role reads from `~/.cursor/rules/pstack-models.mdc` (written by `setup-pstack`), with explicit fallback chains, a documented migration path across plugin versions (old Gemini slugs, old "unlimited" budgets, retired roles), and a strict rule that **Fable 5.2 only runs outside a review panel when the user names it, or after two Opus runs of the same brief have already failed** — "Difficulty alone never qualifies" (`skills/poteto-mode/SKILL.md`, "## Subagents"). The default split: code/prose/judgment at `claude-opus-5-5-xhigh-fast`; trivial mechanical edits one tier down; diverse panels (arena/interrogate) spread across Fable, Opus, and Gemini specifically to get genuine cross-vendor disagreement.

### The 17 playbooks, by shape
Reading all 17 in full surfaces a clear taxonomy, not a flat list:

- **Read-only diagnosis** (produce a cited explanation, never a code change): `investigation`, `runtime-forensics` (instrument the *live* process), `trace-forensics` (read an *already-captured* artifact — explicitly distinguished from runtime-forensics by whether the data already exists or must be generated).
- **Standard build loops**, each pinning a different invariant before code moves: `bug-fix` (pins a *reproduction* first — "every shipped line traces to runtime evidence"), `feature` (pins the *data shape*, with a mandatory parallelization checkpoint written as four todo items even when a dimension is `n/a`), `refactoring` (pins *behavior* via a characterization test before any structure moves — explicitly distinct from `feature`, which changes behavior, and `bug-fix`, which corrects it), `perf-issue` (pins a *measured baseline*, applying seven "performance mantras" cheapest-first: don't do it, do it once, do it less, do it later, do it when they're not looking, do it concurrently, do it cheaper).
- **Sustained optimization**: `hillclimb` — the one playbook built around a frozen, pre-validated measurement harness and a strict one-row-per-attempt decision log, explicitly warning against "creative goal reinterpretation" over long unattended runs.
- **Design-before-code**: `prototype` — the single playbook where the Laziness Protocol *inverts*: "speed over polish, code quality does not matter, no planning," because the entire point is answering a design question as cheaply as possible, then handing the chosen direction back to `feature`.
- **Pixel-exact migration**: `visual-parity` — baseline-first, explicit anti-shortcut clauses forbidding the agent from editing its own baseline harness to make a diff pass.
- **Meta-authoring**: `authoring-a-skill` (routes through Cursor's built-in `create-skill`, "when in doubt, delete") and `eval` (described in Layer 2 above).
- **PR lifecycle, strictly separated by what they're allowed to do**: `babysit` declares an explicit mode (`drive`/`threads-only`/`check`) and processes blockers in a fixed order — conflicts, then review threads, then CI — and is explicitly forbidden from ever merging, even when everything is green; `shipping` is the only playbook that *does* merge, and only after an independent verifier (never the PR's own author) proves each PR live, landing bottom-up through a stack and stopping at the first unverified PR; `opening-a-pr` is appended to the end of every other playbook, standardizing commit shape and PR body.
- **Unattended/long-horizon**: `autonomous-run` (drives one task to a stated predicate, discarding rather than accumulating unhelpful changes), `autopilot-full` (runs an entire *queue* of independent PRs to merged, with one owner agent per PR and a swarm of fresh verifiers who never authored the code they're checking — explicit patch-id tracking so a rebase that changes nothing meaningful doesn't force a full re-verify), `autopilot-stack` (the same machinery minus the merge step, handing verified-but-unmerged PRs back to a human).
- **Session continuity**: `session-pickup` (treats a prior agent's decision log as *authoritative input*, not something to re-derive — "a 'let me verify from scratch' pass means you're treating the trail as untrustworthy when it's authoritative") and `pause-safely` (the inverse — commits a `wip:` checkpoint and writes an off-context resume note, explicitly *not* triggered by "keep going").
- **Planning**: `multi-phase-plan` — notably, this is the closest thing to a "planning skill" in the whole system, and even it insists: "The plan is a checklist... Do not implement," landing only after design has already been settled by prototypes.
- **Housekeeping**: `worktree-cleanup` — audits every git worktree by merge state, uncommitted work, and (via a parallel transcript scan) which chats are still actively using it, pausing for a human on anything holding uncommitted work, framed in its own text as "the one playbook that deletes user state with no code review to catch a slip, so the gates above are the review."

A cross-cutting detail worth surfacing: **Bugbot triage is encoded as learned, versioned pattern data, not fixed logic** (`skills/poteto-mode/references/bugbot-triage.md`). Rather than hard-coding when to dismiss an automated review comment, the file maintains a confidence-graded catalog (`candidate` → `recurring` → `strong`) of specific dismissal patterns, each with a "skip when" / "do not skip when" boundary and a cited real PR as evidence — the system's own correction-encoding principle (`encode-lessons-in-structure`) applied to itself, growing a decision table from observed cases instead of growing an ever-longer prose rule.

### The two first-class subagents
- **`poteto-agent`** (`agents/poteto-agent.md`) is the standard delegate wrapper: it is told, before anything else, to read `poteto-mode`'s own `SKILL.md` in full, including its inline principles index, and explicitly forbidden from being substituted with a generic subagent type, "or you'll drift." It even has a self-locating fallback: if its parent didn't pass an absolute path, it searches `~/.cursor/plugins/` itself for the right versioned copy.
- **`comment-sicko`** (`agents/comment-sicko.md`) is a read-only persona-driven reviewer (described in Layer 2) that the system is explicit should normally be invoked only *through* the `no-comments` skill, never spawned raw.

---

## Layer 4: A Worked Example of Dogfooding — the `watch-pr` CLI

Buried inside `poteto-mode`'s own `scripts/` directory is a complete, independently-testable TypeScript application (`skills/poteto-mode/scripts/watch-pr/{cli,github,policy,render,types}.ts`) that exists purely to let the `babysit`/`shipping`/`autopilot-*` playbooks poll real GitHub PR state. It is worth dwelling on because it is the single clearest piece of evidence that the architecture principles in Layer 1 aren't just prose for agents — the plugin's own author built real infrastructure the same way:

- **Branded types at the boundary** (`type-system-discipline`): `PrNumber` is `number & { readonly [brand]: "PrNumber" }`, constructed only through a `parsePrNumber` validator, so a raw `number` can never silently stand in for a PR number (`types.ts`).
- **Illegal states made unrepresentable via discriminated unions** (`model-the-domain`): `CiState` is a tagged union of exactly `ci-failing | ci-github-rejected | ci-pending | ci-clean`, each variant carrying only the fields that are actually coherent for that state (`types.ts`), and every `switch` over it ends in a `const exhaustive: never = x` compile-time check (`policy.ts`, `render.ts`) — the exact pattern the `typescript-best-practices` skill's reference file documents as the canonical exhaustiveness idiom (`skills/typescript-best-practices/references/patterns.md`).
- **A pure decision core cleanly separated from I/O** (`boundary-discipline`): `classifyPr` and `selectTierMajorStackDecision` (`policy.ts`) are ordinary pure functions over already-fetched snapshots; all GitHub I/O lives behind one `GitHubReader` interface implemented by `GhGitHubReader`, which shells out to `gh`/GraphQL and does nothing else (`github.ts`).
- **A real state machine for the queued-stack polling loop** (`model-the-domain` again): `planQueue` / `applyQueueSnapshot` / `evaluateQueue` (`policy.ts`) thread an explicit `QueueState` with typed `QueueWork` variants (`whole-stack-sweep` vs. `frontier-poll`) through every poll tick, rather than a tangle of booleans.
- **Exit codes as a closed, typed contract**: every terminal verdict (`BLOCKER` exit 2–7, `TIMEOUT` exit 5, `READY`/`STATUS`/`COMPLETE` exit 0) is encoded as a discriminated `TerminalVerdict` union with the exit code baked into the type itself (`types.ts`), so a caller cannot construct an invalid (kind, exitCode) pairing.
- **A documented, deliberate design decision to *not* pool pending checks under the wrong PR** — a code comment explains that "pooling every row's pending under the bottom PR's number misattributed upstack waits to the frontier," i.e., a bug the author found and fixed by *design*, not by patching symptoms (`types.ts`, the `WaitingDecision` doc comment) — `fix-root-causes` applied to the harness's own code.

---

## Layer 5: The Deepest Subsystem — `statechart`, a TLA+-to-Mermaid Compiler

`statechart` (`skills/statechart/SKILL.md` plus ~30 TypeScript files under `scripts/`) is the single most architecturally sophisticated artifact in the repository: a complete, self-contained compiler pipeline that takes a formal TLA+ model, model-checks it with TLC, and emits a plain-English Mermaid statechart diagram a non-technical reader (a PM, a designer) can act on — with the diagram and the formally-checked model mathematically guaranteed not to drift apart, because the diagram is *generated from* the checked model's actual reachable-state graph, not hand-drawn alongside it.

### Why it exists
`create-formal-verification-skill` already lets an agent model-check a property like "a job never runs twice." The problem `statechart` solves is translation: a TLA+ counterexample is a sequence of variable assignments in math notation, useless to anyone who isn't the engineer who wrote the spec. `statechart`'s `SKILL.md` is explicit that *the engineer's job* is exactly the part a tool can't automate — "the words on each state and arrow, the phases and their colors, the title" — via a user-authored **view module** that exports `state(vars)`, optional `step(action, from, to)`, `group(vars)`, `colors`, and `title` functions. The command calls these functions at most once per model state/step and requires them to be pure functions of their arguments (`skills/statechart/SKILL.md`).

### The pipeline, traced bottom-up through the actual source

1. **TLC invocation and tool acquisition** (`scripts/run.ts`): on first run, `mise` is used to install a pinned TLC (`tla2tools.jar` v1.7.4, checksum-pinned) and a pinned Java (`temurin-25`) — `PINNED_FLAGS = ["-workers", "1", "-fp", "0", "-lncheck", "final"]` locks TLC to single-threaded, deterministic, final-liveness-check mode so results are reproducible.
2. **Incremental rule elimination** (`run.ts`, the `judge` closure): rather than one TLC run checking every invariant/property at once (which would stop at the *first* violation and hide the rest), the pipeline runs TLC repeatedly, each time checking only the rules not yet decided, removing a rule from the next round the moment it's found broken — until no rule remains undecided or a 100,000-distinct-state cutoff (`RERUN_STATES`) is hit. This is exactly `sequence-verifiable-units` (Layer 1) applied to a model-checker's own execution strategy.
3. **A dynamically synthesized bounding module**: the pipeline writes a *new* TLA+ module, `ChartBound.tla`, at runtime — `ChartBound == ChartNaturals!<(ChartTLC!TLCGet("distinct"), 100000)` — and swaps it in as the spec being checked once a first rule has already broken, so a model with no natural termination doesn't run forever after the interesting counterexample is already found (`backends/cfg.ts`, `boundRun`).
4. **A second synthesized module for drawing** (`chartRun`): once verdicts are known, a *second* generated module, `ChartRun.tla`, adds a `ChartMark` invariant that, for every state, computes which invariants are currently broken and prints a uniquely-tagged marker line via `TLC!PrintT` — this is how the renderer later knows, for every single state TLC visits, exactly which rules (if any) it violates, without re-deriving that from the raw counterexample trace (`backends/cfg.ts`, `chartRun`; consumed by `frontends/marks.ts`).
5. **Parsing TLC's own wire format**: TLC's stdout is a stream of `@!@!@STARTMSG n:level@!@!@ ... @!@!@ENDMSG n@!@!@` framed messages; `frontends/messages.ts` reconstructs this into a typed `Message` tree (handling the documented edge case where plain TLC prints its JVM GC-flag warning twice but the tool's own reader should report it once), and `frontends/verdict.ts` maps specific numeric TLC error codes (e.g. `2110 = TLC_INVARIANT_VIOLATED_BEHAVIOR`) to a typed `Break` outcome via regex extraction of the violated rule's name from the message body.
6. **A hand-rolled TLA+ value parser and tokenizer** (`frontends/value.ts`, `frontends/dot.ts`): TLC's state dumps use TLA+'s own literal syntax (`<<...>>` tuples, `[k |-> v]` records, `(k :> v) @@ ...` function overrides, `lo..hi` intervals) — the tool implements a complete recursive-descent parser for this notation from scratch, including DOT-format unescaping for the `-dump dot` graph export.
7. **A directed-graph-from-counterexample builder** (`passes/paths.ts`): when the state space is too large to draw in full (above `CHART_STATES = 500`), the pipeline falls back to building a minimal path-only graph purely from each broken rule's shortest counterexample trace — different code path, same output types, so everything downstream is agnostic to which source produced the graph.
8. **View validation with a closed-world check** (`frontends/view.ts`): the user's view module is checked for extra unexpected exports, wrong types per export, and — specifically — that every `group()` returns a key present in `colors`, all *before* the expensive TLC run's output is even touched, so a broken view file fails fast with a precise error rather than crashing deep in rendering.
9. **The labeling/region passes** (`passes/label.ts`, `passes/regions.ts`): this is where the view's `state()` answers get turned into chart topology — states are bucketed by their returned shape, parallel regions get inferred `and`/`or`/arbitrary-tuple conditions describing exactly when a transition between them is enabled (derived by testing the condition against every observed combination of region states, not assumed), and multi-condition arrows are only merged into a compact word (e.g., "when X or Y") if testing the candidate condition against the full observed state space proves it's *exactly* equivalent.
10. **Self-verification that the chart didn't lie** (`passes/region-check.ts`): after drawing a multi-region chart, the tool re-derives, from the regions chart's own drawn arrows, every transition it implies is possible, and separately re-derives every transition the *underlying model* actually took — and if the two sets disagree in either direction ("lets X go to Y... which the model never does" or "the model goes from X to Y... which the regions chart cannot show"), it throws and falls back to a flattened parent-state chart instead of silently shipping a misleading diagram. This is `prove-it-works` (Layer 1) applied *inside the rendering code itself* — the renderer checks its own output against ground truth before it's allowed to call its own job done.
11. **Loop-reachability verification for infinite counterexamples** (`passes/loop-check.ts`): for a liveness-property bug whose witness is an infinite repeating cycle, the pass confirms every step the drawn loop implies is actually traversable by the labeled chart arrows, catching the case where hiding a step (per the SKILL.md's own hide-steps rules) would silently make a loop look like it has an exit it doesn't.
12. **State lifting for readability** (`passes/lift.ts`): child states that all share an identical outgoing transition get that transition "lifted" to their shared parent state in the Mermaid hierarchy, purely as a visual-compression pass that never changes what's true, only how densely it's drawn.
13. **Rendering and reporting** (`backends/mermaid.ts`, `backends/report.ts`, `backends/plain-text.ts`): the Mermaid backend does careful text-escaping for Mermaid's own fragile syntax (direction keywords, double brackets, literal "C4" substring collisions with Mermaid's C4-diagram extension, marker-end regex collisions) via a from-scratch Unicode-aware encoder; the report backend writes a plain-English Markdown summary explaining exactly what was and wasn't checked, including an explicit disclosure whenever the chart "lies" about regions and falls back to parent states, and whenever TLC's CONSTRAINT/ACTION_CONSTRAINT bounds mean a reported deadlock might not be a real deadlock.
14. **Process hygiene around a long-running external tool** (`worker.ts`, `janitor.ts`, `kill.ts`): the top-level `statechart` binary spawns a detached worker process plus a separate "janitor" watchdog that outlives SIGINT/SIGTERM handling specifically to guarantee the TLC/Java child process group is actually killed (`process.kill(-pid, "SIGKILL")` on POSIX, `taskkill /t /f` on Windows) even if the parent is killed uncleanly — and output is only ever staged into a temp directory and atomically `renameSync`'d into the real output directory on success, so a crash never leaves a half-written report.
15. **A concrete worked example, read directly from the test corpus** (`scripts/test/corpus/Counter/`): a 10-line TLA+ spec (`Counter.tla`, a counter incrementing from 0 to 3) compiles to a 4-state, 3-arrow Mermaid chart (`chart.mmd`) and a report (`report.md`) stating in plain English that "TLC reached 4 states and 3 steps... Low only checked in the initial states" — a complete, traceable, bottom-up demonstration of steps 1–13 above acting on the simplest possible input.

This subsystem alone is a stronger argument than any prose in the README for the thesis "if you want to go fast, go deep first" — it is the single most labor-intensive artifact in the repo, and its entire purpose is making a *different* part of the system (formal verification) legible to people who will never read TLA+.

---

## Layer 6: Applying the Whole Stack Unattended — `benny`

`automations/benny/` is a shipped-but-"dormant" pack (not registered as slash skills; installed by copying its files wholesale into a *target* repository) implementing two cooperating Slack automations: **triage** (classify a bug report, dedupe against a tracker, post one verdict) and **reproduce-and-fix** (reproduce a confirmed bug through real UI, optionally open a bounded draft PR). It is worth analyzing because it is the system's answer to the hardest version of the problem every other layer sets up for: running completely unattended, against a *production* communication channel, with no human reviewing each step.

The safety engineering is dense and specific, not generic:
- **Immutable coordinates, checked twice**: both automations freeze `SOURCE_CHANNEL_ID`/`SOURCE_THREAD_TS` as the very first action, before any other work, and re-verify the parent message still exists immediately before every single post — "If any check fails, post nothing. Never retry at the root or in a fallback channel" (`automations/benny/skills/triage-issue-reports/SKILL.md`).
- **A marker-based trust handshake between the two automations**: `reproduce-and-fix-issues` will only act on a triage verdict if it comes from the exact configured Slack identity, in the exact source thread, carrying exactly one of three literal marker strings (`[benny:bug]`, `[benny:performance]`, `[benny:other]`) — a deliberately narrow, grep-able contract instead of free-form NLU matching another bot's prose (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md`).
- **Hard capability isolation for delegated workers**: every child prompt spawned during analysis or a fix attempt must explicitly forbid `SendSlackMessage`/`PostToSlack`/`chat.postMessage` — "If a child needs Slack write access to run, do not launch it" — and a code-writing delegate is only allowed during the fix phase if tool isolation *provably* excludes Slack credentials from its environment; otherwise the coordinator itself must make the edit (`automations/benny/skills/reproduce-and-fix-issues/SKILL.md`).
- **A real/no-real-repro discipline that prevents hallucinated fixes**: the exact discriminating symptom must be observed twice, through actual UI interaction via a formally specified `control-adapter.md` contract (bring-up / drive-UI / inspect-state / screenshot / record / cleanup, each with defined inputs and outputs) — state inspection is explicitly read-only and "must not inject or force the symptom," and arranging a precondition is explicitly not permission to inject the reported bug itself (`automations/benny/skills/reproduce-and-fix-issues/references/control-adapter.md`).
- **Ownership-gate before touching code at all**: if an open PR or merged commit might already fix the issue, the automation switches entirely into a verify-only mode (`references/verify-existing-fix.md`) and is explicitly forbidden from authoring a competing patch; if a human has claimed the fix without producing an artifact yet, the automation stops rather than racing them.
- **A user-facing feature map as the drivability contract** (`references/feature-map.example.md`): every reproducible UI feature must be documented from the user's point of view (click path, stable ARIA/role selectors only — generated CSS classes and DOM-position selectors are explicitly banned — states to exercise, evidence to capture), and the repro automation is required to fail closed rather than invent a path when a reported bug touches a feature with no map entry.
- **Compensating transactions for partial failure**: if a tracker ticket is created but the Slack verdict post then fails, the automation is required to call the tracker adapter's compensation action (cancel/close/delete) and *verify* that compensation succeeded, logging a failure to the run output if it can't be confirmed (`automations/benny/skills/triage-issue-reports/SKILL.md`) — this is `make-operations-idempotent` (Layer 1) applied to a cross-system side effect that can't be undone by simple retry.

Benny is, in effect, a demonstration that the principles, verb skills, and orchestration machinery documented above compose all the way up to "safely automate a customer-facing support loop with no human in the hot path" — provided every one of these specific, concrete safety gates is also implemented.

---

## Cross-Cutting: What the Bottom-Up View Reveals That the Top-Down README Doesn't

Reading every file in dependency order surfaces a few structural facts the README's narrative framing undersells:

1. **It is one system, re-expressed at every scale.** The same handful of moves — pure-function cores with I/O pushed to the edges, discriminated unions with exhaustiveness checks, self-verification before declaring success, fail-closed defaults, provenance/evidence over self-report — appear identically in a 10-line principle file, in the 1,500-line `watch-pr` CLI, in the TLA+ compiler's own region-check pass, and in Benny's Slack safety gates. The principles aren't a separate "style guide" layered on top of the code; the code *is* the principles, applied recursively to the tool that applies them.
2. **The system explicitly refuses to be a growing prose document.** Every meta-layer mechanism (`correct`, `encode-lessons-in-structure`, the Bugbot-triage pattern catalog, `reflect`'s "approve only if it changes a future decision" gate) exists specifically to prevent the common failure mode of agent configuration: an ever-growing `CLAUDE.md`/`AGENTS.md`/rules file that nobody prunes. Pstack's answer is structural, not disciplinary — push a fix to the highest enforceable layer (architecture > types > lint/CI > test > prose, in that explicit order, per `correct`), and prose is reserved only for judgment calls nothing mechanical can catch.
3. **"No planning skill" is a real architectural stance, not an omission.** Three separate places independently state the same philosophy: the README ("the best spec is code"), the guide's design page ("Plan after the design settles"), and `multi-phase-plan` itself ("The plan is the deliverable. Do not implement"). Design questions route to prototypes (cheap, disposable, running code) or `architect`/`arena` (competing real designs, synthesized by evidence), and a written plan is only generated *after* those have already resolved the open questions — inverting the usual plan-then-build order.
4. **Harness portability is engineered as a literal lookup table, not aspirational.** `docs/harness/claude-code.md` is a dense, mechanical translation layer (Cursor's `Task` → Claude's `Agent`, `readonly: true` → `subagent_type: "Explore"`, the `.mdc` rule file → `CLAUDE.md`/`AGENTS.md`, Cursor-only features like Bugbot/Automations explicitly enumerated with a fixed "skip and say so" protocol) — the same `SKILL.md` prose is designed to be interpreted correctly by a structurally different harness, with every Cursor-specific primitive given an explicit equivalent or an explicit "this cannot be done here, announce that and continue" fallback.

[Pstack on GitHub](https://github.com/cursor/plugins/tree/main/pstack)

This note directly covers a ground-up architecture reading of Lauren Tan's Pstack plugin: the 24 atomic principle skills it's built from, the ~32 verb skills composed from them, the `poteto-mode` orchestrator and its 17 playbooks, the self-dogfooded type-disciplined `watch-pr` CLI, the complete TLA+-to-Mermaid `statechart` compiler pipeline, the safety-engineered `benny` Slack automation pack, and the cross-cutting architectural philosophy (push fixes to the highest enforceable layer, prove before declaring done, design through running code before writing a plan) that only becomes visible once every layer has been read in dependency order.
