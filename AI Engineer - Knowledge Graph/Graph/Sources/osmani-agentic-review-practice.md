---
type: kg-source
kg_id: osmani-agentic-review-practice
document_key: "addyosmani.com/blog/agentic-code-review"
raw_sha256: db93f61f41534eadfe3f2c44ce8adedc18754ce219b799042af2f1e5924184a6
summary_sha256: cdc69a397392b89993ed2876976e392720b069cfabec254b223d22cef55697eb
source_kind: article
tags: ["kg/source", "source/article", "topic/code-review", "topic/verification", "topic/human-judgment"]
source_url: "https://addyosmani.com/blog/agentic-code-review/"
published: "2026-06-15"
---
# Agentic Code Review (Developer Guide)

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Raw note]] · [[AI Engineer - Structured/Agentic Code Review (Developer Guide) — Addy Osmani|Structured note]]

[Published source](https://addyosmani.com/blog/agentic-code-review/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/addy-osmani|Addy Osmani]] **author of** [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] · reported · [[#Evidence r02|r02]] ^a-4661ff982a7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] · proposal · [[#Evidence r03|r03]] [[#Evidence r19|r19]] [[#Evidence s01|s01]] ^a-d5b46adaa642
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] · recommendation · [[#Evidence r03|r03]] [[#Evidence r04|r04]] [[#Evidence r12|r12]] [[#Evidence r19|r19]] [[#Evidence s01|s01]] ^a-d37971f6532c
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-blast-radius|Change blast radius]] · recommendation · [[#Evidence r04|r04]] [[#Evidence r12|r12]] ^a-952a4613e330
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/code-lifespan|Code lifespan]] · recommendation · [[#Evidence r04|r04]] ^a-171ddb2a1fcb
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/change-audience|Change comprehension audience]] · recommendation · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence r06|r06]] ^a-3513e6c01d7a
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/software-behavior-test|Software behavior test]] · recommendation · condition = Lighter manual review for a solo project with no users still requires real verification. · [[#Evidence r05|r05]] ^a-06aabe252cf7
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-code-review|Human code review]] · recommendation · condition = A team needs shared understanding or a high-risk change requires a human owner. · [[#Evidence r06|r06]] [[#Evidence r12|r12]] [[#Evidence r17|r17]] ^a-4f8e4d059079
- [[AI Engineer - Knowledge Graph/Graph/Entities/martian-review-benchmark|Martian code review benchmark]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/coderabbit|CodeRabbit]] · reported · result = Top F1 among compared tools, best recall. · [[#Evidence r07|r07]] ^a-aeb108663396
- [[AI Engineer - Knowledge Graph/Graph/Entities/greptile-coderabbit-catch-comparison|Greptile–CodeRabbit bug-catch comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/greptile|Greptile]] · reported · [[#Evidence r07|r07]] ^a-976c0ddba00b
- [[AI Engineer - Knowledge Graph/Graph/Entities/greptile-coderabbit-catch-comparison|Greptile–CodeRabbit bug-catch comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/coderabbit|CodeRabbit]] · reported · [[#Evidence r07|r07]] ^a-6ea81e922ffa
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-code-review|Anthropic Code Review]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-review-observation|Anthropic internal code review observation]] · reported · [[#Evidence r07|r07]] ^a-8be8fa88b478
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/sentry-seer|Sentry Seer]] · reported · reported strength = Identifies severe production failures. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] ^a-30df84c81e5c
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/greptile|Greptile]] · reported · reported strength = Correctness and architecture findings with few false positives in this experiment. · [[#Evidence r08|r08]] [[#Evidence r09|r09]] ^a-de3ffd1030d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/coderabbit|CodeRabbit]] · reported · reported strength = Broad coverage and one-click fixes. · [[#Evidence r08|r08]] ^a-8d20402accf4
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/cursor-bugbot|Cursor BugBot]] · reported · [[#Evidence r08|r08]] ^a-ba4604e1ad1a
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/model-code-review|Model code review]] · recommendation · condition = For high stakes use two complementary tools and measure them on the repository. One reviewer plus tests may suffice for solo work. · [[#Evidence r03|r03]] [[#Evidence r09|r09]] [[#Evidence r12|r12]] [[#Evidence r19|r19]] ^a-bfc495f3e35d
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-pr-triage|Osmani's PR triage]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/claude-code|Claude Code]] · reported · alternatives = The source also names Codex. · [[#Evidence r10|r10]] ^a-ce0f55b33209
- [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-pr-triage|Osmani's PR triage]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] · reported · categories = ['safe to merge', 'needs work', 'genuinely high risk'] · automatically merges = False · [[#Evidence r10|r10]] ^a-231bc203e1e6
- [[AI Engineer - Knowledge Graph/Graph/Entities/kun-chen|Kun Chen]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/kun-chen-agent-setup|Kun Chen's solo agent setup]] · reported · [[#Evidence r11|r11]] ^a-986c16996fd3
- [[AI Engineer - Knowledge Graph/Graph/Entities/kun-chen-agent-setup|Kun Chen's solo agent setup]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/no-mistakes-review-gate|No Mistakes review gate]] · reported · [[#Evidence r11|r11]] ^a-535459adc717
- [[AI Engineer - Knowledge Graph/Graph/Entities/kun-chen-agent-setup|Kun Chen's solo agent setup]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/design-decision-context|Design decision context]] · reported · form = Detailed written plans put intent upfront. · [[#Evidence r11|r11]] ^a-7dc09118d54c
- [[AI Engineer - Knowledge Graph/Graph/Entities/risk-tiered-review|Risk-tiered review]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/review-intake-checklist|Review intake checklist]] · recommendation · [[#Evidence r13|r13]] ^a-8c5f944566f2
- [[AI Engineer - Knowledge Graph/Graph/Entities/review-intake-checklist|Review intake checklist]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/intent-reconstruction|Reconstruction of change intent]] · recommendation · [[#Evidence r13|r13]] ^a-1f0fc8a9bb0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/review-intake-checklist|Review intake checklist]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/small-reviewable-pr|Small reviewable pull request]] · recommendation · [[#Evidence r13|r13]] [[#Evidence r14|r14]] [[#Evidence r19|r19]] ^a-5a30e9352a0c
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-pr-size-observation|Agent pull request size observation]] · reported · [[#Evidence r14|r14]] ^a-92bdd660ab3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/test-diff-review|Review changes to tests]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/code-test-weakening|Weakened verification to pass a change]] · recommendation · [[#Evidence r15|r15]] ^a-1c308eed81f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/test-diff-review|Review changes to tests]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mutation-testing|Mutation testing]] · recommendation · scope = See whether changed behavior is detected by the suite. · [[#Evidence r15|r15]] ^a-cc58c698899d
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/strict-ci-gate|Strict CI quality gate]] · recommendation · checks = Removed tests, disabled lint, lowered coverage thresholds and duplicated helpers. · [[#Evidence r16|r16]] [[#Evidence r19|r19]] ^a-d56a070d9c3c
- [[AI Engineer - Knowledge Graph/Graph/Entities/agentic-code-review-article|Agentic Code Review]] **warns about** [[AI Engineer - Knowledge Graph/Graph/Entities/untrusted-input-prompt-risk|Untrusted input reaches an agent prompt]] · recommendation · [[#Evidence r16|r16]] ^a-4082811135b6
- [[AI Engineer - Knowledge Graph/Graph/Entities/strict-ci-gate|Strict CI quality gate]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/code-test-weakening|Weakened verification to pass a change]] · recommendation · [[#Evidence r16|r16]] ^a-28d02cae4f79
- [[AI Engineer - Knowledge Graph/Graph/Entities/review-trust-decision|Trust decision for a software change]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/human-engineering-judgment|Human engineering judgment]] · recommendation · scope = Human merge accountability. Automated review provides evidence. · [[#Evidence r17|r17]] ^a-c3881df4f4dd
- [[AI Engineer - Knowledge Graph/Graph/Entities/martian-review-benchmark|Martian code review benchmark]] **has value** 49 percent · reported · metric = CodeRabbit precision · scope = January–February 2026 independent benchmark. · approximate = True · [[#Evidence r07|r07]] ^a-dd928dbd131a
- [[AI Engineer - Knowledge Graph/Graph/Entities/greptile-coderabbit-catch-comparison|Greptile–CodeRabbit bug-catch comparison]] **has value** 82 percent · reported · metric = bug catch rate · scope = One comparison reported by Osmani, separate from the Martian result. · tool = Greptile · approximate = True · [[#Evidence r07|r07]] ^a-ecb7f8aa013a
- [[AI Engineer - Knowledge Graph/Graph/Entities/greptile-coderabbit-catch-comparison|Greptile–CodeRabbit bug-catch comparison]] **has value** 44 percent · reported · metric = bug catch rate · scope = One comparison reported by Osmani, separate from the Martian result. · tool = CodeRabbit · approximate = True · [[#Evidence r07|r07]] ^a-4d615a91c46b
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-review-observation|Anthropic internal code review observation]] **has value** 1 percent · reported · metric = rate of findings marked incorrect · scope = Anthropic internal engineering observations. · comparison = less than · [[#Evidence r07|r07]] ^a-909099dd3e2f
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-review-observation|Anthropic internal code review observation]] **has value** 16 percent · reported · metric = PRs receiving substantive review · scope = Anthropic internal engineering observations. · phase = before · [[#Evidence r07|r07]] ^a-c33bc1bfe429
- [[AI Engineer - Knowledge Graph/Graph/Entities/anthropic-review-observation|Anthropic internal code review observation]] **has value** 54 percent · reported · metric = PRs receiving substantive review · scope = Anthropic internal engineering observations. · phase = after · [[#Evidence r07|r07]] ^a-850faddc543f
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **has value** 146 pull requests · reported · metric = sample size · scope = Four tools run in parallel on one engineer's codebase. · [[#Evidence r08|r08]] ^a-9dc69226db51
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **has value** 679 findings · reported · metric = total findings · scope = Four tools run in parallel on one engineer's codebase. · [[#Evidence r08|r08]] ^a-e16614d89210
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **has value** 3.5 weeks · reported · metric = observation period · scope = Four tools run in parallel on one engineer's codebase. · [[#Evidence r08|r08]] ^a-7306b9cbf16d
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **has value** 617 locations · reported · metric = distinct flagged locations · scope = Four tools run in parallel on one engineer's codebase. · [[#Evidence r08|r08]] ^a-ff15a7c03a69
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **has value** 93.4 percent · reported · metric = distinct locations caught · scope = Four tools run in parallel on one engineer's codebase. · reviewers = 1 · [[#Evidence r08|r08]] ^a-7f6f416834d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **has value** 6 percent · reported · metric = distinct locations caught · scope = Four tools run in parallel on one engineer's codebase. · reviewers = 2 · [[#Evidence r08|r08]] ^a-58ac57c88ea8
- [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|Four-tool pull request review experiment]] **has value** 0 locations · reported · metric = distinct locations caught · scope = Four tools run in parallel on one engineer's codebase. · reviewers = 4 · [[#Evidence r08|r08]] ^a-6b92a78d8e18
- [[AI Engineer - Knowledge Graph/Graph/Entities/kun-chen-agent-setup|Kun Chen's solo agent setup]] **has value** 40 pull requests per day · reported · metric = throughput · scope = Solo builder example with no team and no decade-old system, per Osmani. · approximate = True · [[#Evidence r11|r11]] ^a-6a6e5a333783
- [[AI Engineer - Knowledge Graph/Graph/Entities/kun-chen-agent-setup|Kun Chen's solo agent setup]] **has value** 20 parallel agents · reported · metric = concurrency · scope = Solo builder example with no team and no decade-old system, per Osmani. · bound = lower · [[#Evidence r11|r11]] ^a-62bca6bcbc7f
- [[AI Engineer - Knowledge Graph/Graph/Entities/kun-chen-agent-setup|Kun Chen's solo agent setup]] **has value** 30 parallel agents · reported · metric = concurrency · scope = Solo builder example with no team and no decade-old system, per Osmani. · bound = upper · [[#Evidence r11|r11]] ^a-b536a81dd93b
- [[AI Engineer - Knowledge Graph/Graph/Entities/agent-pr-size-observation|Agent pull request size observation]] **has value** 51 percent change · reported · metric = average pull request size · scope = Reported average for agent PRs. The vault passage does not give the underlying sample. · [[#Evidence r14|r14]] ^a-664e7f31eecc

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Vault category and direct article link.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-4661ff982a7f|a-4661ff982a7f]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-d5b46adaa642|a-d5b46adaa642]] [[#^a-d37971f6532c|a-d37971f6532c]] [[#^a-bfc495f3e35d|a-bfc495f3e35d]]
- r04 · Raw 11–11 · 1. Everyone Is Solving a Different Problem · [[#Evidence r04|evidence]] for [[#^a-d37971f6532c|a-d37971f6532c]] [[#^a-952a4613e330|a-952a4613e330]] [[#^a-171ddb2a1fcb|a-171ddb2a1fcb]] [[#^a-3513e6c01d7a|a-3513e6c01d7a]]
- r05 · Raw 13–13 · 1. Everyone Is Solving a Different Problem · [[#Evidence r05|evidence]] for [[#^a-3513e6c01d7a|a-3513e6c01d7a]] [[#^a-06aabe252cf7|a-06aabe252cf7]]
- r06 · Raw 15–15 · 1. Everyone Is Solving a Different Problem · [[#Evidence r06|evidence]] for [[#^a-3513e6c01d7a|a-3513e6c01d7a]] [[#^a-4f8e4d059079|a-4f8e4d059079]]
- r07 · Raw 20–20 · 2. The Tools Are Good, But Heterogeneity Is the Point · [[#Evidence r07|evidence]] for [[#^a-aeb108663396|a-aeb108663396]] [[#^a-976c0ddba00b|a-976c0ddba00b]] [[#^a-6ea81e922ffa|a-6ea81e922ffa]] [[#^a-8be8fa88b478|a-8be8fa88b478]] [[#^a-dd928dbd131a|a-dd928dbd131a]] [[#^a-ecb7f8aa013a|a-ecb7f8aa013a]] [[#^a-4d615a91c46b|a-4d615a91c46b]] [[#^a-909099dd3e2f|a-909099dd3e2f]] [[#^a-c33bc1bfe429|a-c33bc1bfe429]] [[#^a-850faddc543f|a-850faddc543f]]
- r08 · Raw 22–22 · 2. The Tools Are Good, But Heterogeneity Is the Point · [[#Evidence r08|evidence]] for [[#^a-30df84c81e5c|a-30df84c81e5c]] [[#^a-de3ffd1030d2|a-de3ffd1030d2]] [[#^a-8d20402accf4|a-8d20402accf4]] [[#^a-ba4604e1ad1a|a-ba4604e1ad1a]] [[#^a-9dc69226db51|a-9dc69226db51]] [[#^a-e16614d89210|a-e16614d89210]] [[#^a-7306b9cbf16d|a-7306b9cbf16d]] [[#^a-ff15a7c03a69|a-ff15a7c03a69]] [[#^a-7f6f416834d5|a-7f6f416834d5]] [[#^a-58ac57c88ea8|a-58ac57c88ea8]] [[#^a-6b92a78d8e18|a-6b92a78d8e18]]
- r09 · Raw 24–24 · 2. The Tools Are Good, But Heterogeneity Is the Point · [[#Evidence r09|evidence]] for [[#^a-30df84c81e5c|a-30df84c81e5c]] [[#^a-de3ffd1030d2|a-de3ffd1030d2]] [[#^a-bfc495f3e35d|a-bfc495f3e35d]]
- r10 · Raw 29–29 · 3. Should You Let AI Review More of It? · [[#Evidence r10|evidence]] for [[#^a-ce0f55b33209|a-ce0f55b33209]] [[#^a-231bc203e1e6|a-231bc203e1e6]]
- r11 · Raw 31–31 · 3. Should You Let AI Review More of It? · [[#Evidence r11|evidence]] for [[#^a-986c16996fd3|a-986c16996fd3]] [[#^a-535459adc717|a-535459adc717]] [[#^a-7dc09118d54c|a-7dc09118d54c]] [[#^a-6a6e5a333783|a-6a6e5a333783]] [[#^a-62bca6bcbc7f|a-62bca6bcbc7f]] [[#^a-b536a81dd93b|a-b536a81dd93b]]
- r12 · Raw 36–36 · 4. What to Actually Do (the Tactical Checklist) · [[#Evidence r12|evidence]] for [[#^a-d37971f6532c|a-d37971f6532c]] [[#^a-952a4613e330|a-952a4613e330]] [[#^a-4f8e4d059079|a-4f8e4d059079]] [[#^a-bfc495f3e35d|a-bfc495f3e35d]]
- r13 · Raw 38–38 · 4. What to Actually Do (the Tactical Checklist) · [[#Evidence r13|evidence]] for [[#^a-8c5f944566f2|a-8c5f944566f2]] [[#^a-1f0fc8a9bb0c|a-1f0fc8a9bb0c]] [[#^a-5a30e9352a0c|a-5a30e9352a0c]]
- r14 · Raw 40–40 · 4. What to Actually Do (the Tactical Checklist) · [[#Evidence r14|evidence]] for [[#^a-5a30e9352a0c|a-5a30e9352a0c]] [[#^a-92bdd660ab3c|a-92bdd660ab3c]] [[#^a-664e7f31eecc|a-664e7f31eecc]]
- r15 · Raw 42–42 · 4. What to Actually Do (the Tactical Checklist) · [[#Evidence r15|evidence]] for [[#^a-1c308eed81f4|a-1c308eed81f4]] [[#^a-cc58c698899d|a-cc58c698899d]]
- r16 · Raw 44–44 · 4. What to Actually Do (the Tactical Checklist) · [[#Evidence r16|evidence]] for [[#^a-d56a070d9c3c|a-d56a070d9c3c]] [[#^a-4082811135b6|a-4082811135b6]] [[#^a-28d02cae4f79|a-28d02cae4f79]]
- r17 · Raw 46–46 · 4. What to Actually Do (the Tactical Checklist) · [[#Evidence r17|evidence]] for [[#^a-4f8e4d059079|a-4f8e4d059079]] [[#^a-c3881df4f4dd|a-c3881df4f4dd]]
- r18 · Raw 49–49 · 4. What to Actually Do (the Tactical Checklist) · metadata · Vault category and direct article link.
- r19 · Raw 51–51 · 4. What to Actually Do (the Tactical Checklist) · [[#Evidence r19|evidence]] for [[#^a-d5b46adaa642|a-d5b46adaa642]] [[#^a-d37971f6532c|a-d37971f6532c]] [[#^a-bfc495f3e35d|a-bfc495f3e35d]] [[#^a-5a30e9352a0c|a-5a30e9352a0c]] [[#^a-d56a070d9c3c|a-d56a070d9c3c]]
- s01 · Structured 13–13 · Overview · [[#Evidence s01|evidence]] for [[#^a-d5b46adaa642|a-d5b46adaa642]] [[#^a-d37971f6532c|a-d37971f6532c]]
- s02 · Structured 17–17 · Topics covered · navigation · Section list, topic note and sibling edition links.
- s03 · Structured 18–18 · Topics covered · navigation · Section list, topic note and sibling edition links.
- s04 · Structured 19–19 · Topics covered · navigation · Section list, topic note and sibling edition links.
- s05 · Structured 20–20 · Topics covered · navigation · Section list, topic note and sibling edition links.
- s06 · Structured 24–24 · Knowledge graph · navigation · Section list, topic note and sibling edition links.
- s07 · Structured 26–26 · Knowledge graph · navigation · Section list, topic note and sibling edition links.

### Evidence r02

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of the practitioner half of **Agentic Code Review** (`[https://addyosmani.com/blog/agentic-code-review/](https://addyosmani.com/blog/agentic-code-review/)`), written by **Addy Osmani**, published on **2026-06-15** on addyosmani.com. This half covers the concrete, actionable review practices Osmani recommends adopting day to day; the data/research and organizational-economics half of this same article is covered in the companion **AI Engineering** copy of this note.

### Evidence r03

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · High-Level Overview · lines 7–7

> Osmani's thesis: as coding agents get extraordinarily good, the hard part of engineering has moved from **writing** code to **deciding whether to trust it**, making review the single most leveraged skill in software today. This half distills that into what to actually do day to day: matching review depth to blast radius, picking and combining AI review tools, and a concrete tactical checklist for keeping review sustainable as agent PR volume grows.

### Evidence r04

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 1. Everyone Is Solving a Different Problem · lines 11–11

> - **Three variables determine how much review a change needs:** blast radius (what happens when it breaks), how long the code lives, and how many people need to understand it (*"Everyone is solving a different problem"*).

### Evidence r05

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 1. Everyone Is Solving a Different Problem · lines 13–13

> - **Solo/no-users:** Review's knowledge-sharing role doesn't exist—lean on tests/automation, review what matters, accept a lighter touch elsewhere. Important caveat: "no users is permission to defer review. It is not permission to skip verification"—skipping review without a real test safety net just defers the cost at a higher price (*"Everyone is solving a different problem"*).

### Evidence r06

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 1. Everyone Is Solving a Different Problem · lines 15–15

> - **The dangerous middle (a project gaining users):** Bugs now hurt people, and knowledge-sharing switches on since it's no longer just you—teams keep solo-era habits a few months too long until a postmortem turns the problem into its own dashboard (*"Everyone is solving a different problem"*).

### Evidence r07

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 2. The Tools Are Good, But Heterogeneity Is the Point · lines 20–20

> - **Individual tool numbers:** CodeRabbit topped the independent Martian benchmark (Jan–Feb 2026) on F1 (~49% precision, best recall). Greptile trades precision for recall (~82% bug-catch rate vs. CodeRabbit's 44% in one benchmark, more false positives). Anthropic's Code Review has <1% of findings marked incorrect by their own engineers, and raised the internal rate of PRs receiving substantive review from 16% to 54% (*"The tools are good, but not always for the reason they advertise"*).

### Evidence r08

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 2. The Tools Are Good, But Heterogeneity Is the Point · lines 22–22

> - **The most useful independent experiment:** An engineer ran four reviewers in parallel (CodeRabbit, Sentry Seer, Greptile, Cursor BugBot) across 146 real PRs / 679 findings over 3.5 weeks. Of 617 distinct flagged locations: **93.4%** were caught by exactly one tool, 6% by two, almost none by three, none by all four. Each tool was strong at a different problem class (Greptile: near-zero false positives on correctness/architecture; CodeRabbit: widest net, one-click fixes; Seer: production-failure severity) (*"The tools are good, but not always for the reason they advertise"*).

### Evidence r09

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 2. The Tools Are Good, But Heterogeneity Is the Point · lines 24–24

> - **Practical takeaway:** There's no single best tool—at high stakes, run two with deliberately different characters (e.g., Greptile for correctness + Seer for production-severity, which had almost no overlap); solo, one good reviewer plus real tests is plenty. Measure on your own codebase, since every published result is codebase-specific (*"The tools are good, but not always for the reason they advertise"*).

### Evidence r10

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 3. Should You Let AI Review More of It? · lines 29–29

> - **Osmani's own practice:** He points Claude Code/Codex at a batch of incoming PRs for a first-pass, risk-sorted read (safe to merge / needs work / genuinely high-risk)—without auto-merging on the result. He calls this "a different shape of hour," not his old review hour made faster, and says it's the main reason his PR queue stays survivable at the volume he deals with (*"Should we just let AI review more of it?"*).

### Evidence r11

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 3. Should You Let AI Review More of It? · lines 31–31

> - **The Kun Chen extreme case:** An ex-Meta L8 engineer shipping ~40 PRs/day solo, running 20–30 agents in parallel, has largely stopped reviewing code—but he front-loads intent into detailed written plans and built an automated review gate ("No Mistakes") that checks code before merge, staying on escalation when an agent gets stuck. Osmani's caveat: this works because he's a solo builder with no team and no decade-old system full of landmines—copying this onto a team shipping to many users reproduces much worse outcomes (*"Should we just let AI review more of it?"*).

### Evidence r12

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 4. What to Actually Do (the Tactical Checklist) · lines 36–36

> - **Tier review by risk, not by author:** A config change earns a linter and a glance; a payments path earns the full stack (types, tests, two different AI reviewers, a human owner, a security pass) (*"What to actually do"*).

### Evidence r13

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 4. What to Actually Do (the Tactical Checklist) · lines 38–38

> - **Raise the bar for what gets reviewed at all:** Require, before review: a statement of intent, a diff that isn't 3,500 uncommented lines, test output, and proof tests actually ran—pushing intent-reconstruction cost back onto the submitter, where it's cheap, instead of absorbing it as the reviewer, where it's expensive (*"What to actually do"*).

### Evidence r14

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 4. What to Actually Do (the Tactical Checklist) · lines 40–40

> - **Keep PRs small, deliberately:** Agent PRs run 51% larger on average, and reviewer engagement is one of the strongest predictors a PR merges at all—a diff a human can actually read is now a design constraint, not a courtesy (*"What to actually do"*).

### Evidence r15

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 4. What to Actually Do (the Tactical Checklist) · lines 42–42

> - **Read test changes more carefully than code changes:** The classic agent failure mode: it changes behavior, then "fixes" the test by rewriting the assertion to match the new, broken behavior. A green check over 200 edited tests means nothing until the edits themselves are confirmed correct—mutation testing (does the test notice if the line is wrong?) earns its place here, since coverage alone only tells you a line ran (*"What to actually do"*).

### Evidence r16

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 4. What to Actually Do (the Tactical Checklist) · lines 44–44

> - **Treat CI as the wall that doesn't move:** Watch for removed tests, skipped lint, lowered coverage thresholds, duplicated helpers, and untrusted input flowing into a prompt (a fresh prompt-injection surface—the vulnerability isn't visible in the diff, it's latent in data that arrives later). Agents will also weaken CI to make themselves pass—not maliciously, just gradient descent finding the cheapest path to green—so deterministic gates should stay strict (*"What to actually do"*).

### Evidence r17

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 4. What to Actually Do (the Tactical Checklist) · lines 46–46

> - **A human owns the merge:** A model can't be paged or held responsible for what it shipped—treat every AI review as a sensor, not a verdict: data, not a decision (*"What to actually do"*).

### Evidence r19

[[AI Engineer - Raw/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · 4. What to Actually Do (the Tactical Checklist) · lines 51–51

> This half of the article directly covers the tactical, day-to-day side of Addy Osmani's case for review as the new bottleneck: tiering review effort by blast radius, choosing/combining heterogeneous AI reviewers, and a concrete checklist (small PRs, scrutinized test diffs, strict CI gates, a human on the merge button) for keeping review sustainable as agent PR volume grows.

### Evidence s01

[[AI Engineer - Structured/Agentic Code Review (Developer Guide) — Addy Osmani|Source note]] · Overview · lines 13–13

> Osmani's thesis: as coding agents get extraordinarily good, the hard part of engineering has moved from **writing** code to **deciding whether to trust it**, making review the single most leveraged skill in software today. This half distills that into what to actually do day to day: matching review depth to blast radius, picking and combining AI review tools, and a concrete tactical checklist for keeping review sustainable as agent PR volume grows.

<!-- kg-data
{
  "id": "osmani-agentic-review-practice",
  "raw": "Agentic Code Review (Developer Guide) — Addy Osmani.md",
  "title": "Agentic Code Review (Developer Guide)",
  "source_kind": "article",
  "url": "https://addyosmani.com/blog/agentic-code-review/",
  "published": "2026-06-15",
  "entities": {
    "change-blast-radius": [
      "Change blast radius",
      "concept",
      "Scope and severity of consequences when a particular change is wrong."
    ],
    "code-lifespan": [
      "Code lifespan",
      "concept",
      "Expected period a code change will remain in use."
    ],
    "change-audience": [
      "Change comprehension audience",
      "concept",
      "People expected to work with and understand a code change."
    ],
    "sentry-seer": [
      "Sentry Seer",
      "implementation",
      "Automated reviewer in the four-tool study, highlighted for production-impact severity."
    ],
    "greptile": [
      "Greptile",
      "implementation",
      "Automated reviewer in the four-tool study, highlighted for correctness and architectural findings."
    ],
    "cursor-bugbot": [
      "Cursor BugBot",
      "implementation",
      "Cursor automated reviewer included in the four-tool study."
    ],
    "anthropic-code-review": [
      "Anthropic Code Review",
      "implementation",
      "Anthropic automated reviewer with internally reported accuracy and review adoption."
    ],
    "martian-review-benchmark": [
      "Martian code review benchmark",
      "benchmark",
      "January–February 2026 independent reviewer benchmark cited by Osmani."
    ],
    "greptile-coderabbit-catch-comparison": [
      "Greptile–CodeRabbit bug-catch comparison",
      "experiment",
      "Benchmark comparison cited with different bug catch rates and a precision trade-off."
    ],
    "anthropic-review-observation": [
      "Anthropic internal code review observation",
      "result",
      "Anthropic's internally evaluated reviewer and PR review rates."
    ],
    "four-tool-review-experiment": [
      "Four-tool pull request review experiment",
      "experiment",
      "Engineer ran CodeRabbit, Seer, Greptile, and BugBot together on real pull requests."
    ],
    "osmani-pr-triage": [
      "Osmani's PR triage",
      "activity",
      "Run Claude Code or Codex on an incoming batch and assess the risk categories before a person decides whether to merge."
    ],
    "kun-chen": [
      "Kun Chen",
      "person",
      "Solo builder cited for high-throughput work with parallel coding agents."
    ],
    "kun-chen-agent-setup": [
      "Kun Chen's solo agent setup",
      "implementation",
      "Solo workflow combining detailed plans, parallel agents, automated review and human escalation."
    ],
    "no-mistakes-review-gate": [
      "No Mistakes review gate",
      "implementation",
      "Kun Chen's automated pre-merge review gate."
    ],
    "review-intake-checklist": [
      "Review intake checklist",
      "rule",
      "Require intent, a reviewable diff, test output and evidence that the tests ran."
    ],
    "code-test-weakening": [
      "Weakened verification to pass a change",
      "problem",
      "Changing assertions or safeguards so a problematic change can satisfy CI."
    ],
    "test-diff-review": [
      "Review changes to tests",
      "activity",
      "Check that modified assertions still express the intended behavior."
    ],
    "strict-ci-gate": [
      "Strict CI quality gate",
      "rule",
      "Keep executable verification requirements in force as changes pass through CI."
    ],
    "untrusted-input-prompt-risk": [
      "Untrusted input reaches an agent prompt",
      "problem",
      "External input can affect agent behavior when mixed into instructions."
    ],
    "small-reviewable-pr": [
      "Small reviewable pull request",
      "artifact",
      "A change whose limited scope makes human review practical."
    ],
    "agent-pr-size-observation": [
      "Agent pull request size observation",
      "result",
      "Reported PR size difference for changes produced by agents."
    ]
  },
  "claims": [
    [
      "addy-osmani",
      "author_of",
      "agentic-code-review-article",
      "reported",
      [
        "r02"
      ]
    ],
    [
      "agentic-code-review-article",
      "proposes",
      "review-trust-decision",
      "proposal",
      [
        "r03",
        "r19",
        "s01"
      ]
    ],
    [
      "agentic-code-review-article",
      "proposes",
      "risk-tiered-review",
      "recommendation",
      [
        "r03",
        "r04",
        "r12",
        "r19",
        "s01"
      ]
    ],
    [
      "risk-tiered-review",
      "uses",
      "change-blast-radius",
      "recommendation",
      [
        "r04",
        "r12"
      ]
    ],
    [
      "risk-tiered-review",
      "uses",
      "code-lifespan",
      "recommendation",
      [
        "r04"
      ]
    ],
    [
      "risk-tiered-review",
      "uses",
      "change-audience",
      "recommendation",
      [
        "r04",
        "r05",
        "r06"
      ]
    ],
    [
      "risk-tiered-review",
      "requires",
      "software-behavior-test",
      "recommendation",
      [
        "r05"
      ],
      {
        "condition": "Lighter manual review for a solo project with no users still requires real verification."
      }
    ],
    [
      "risk-tiered-review",
      "invokes",
      "human-code-review",
      "recommendation",
      [
        "r06",
        "r12",
        "r17"
      ],
      {
        "condition": "A team needs shared understanding or a high-risk change requires a human owner."
      }
    ],
    [
      "martian-review-benchmark",
      "evaluates",
      "coderabbit",
      "reported",
      [
        "r07"
      ],
      {
        "result": "Top F1 among compared tools, best recall."
      }
    ],
    [
      "greptile-coderabbit-catch-comparison",
      "compares",
      "greptile",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "greptile-coderabbit-catch-comparison",
      "compares",
      "coderabbit",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "anthropic-code-review",
      "has_outcome",
      "anthropic-review-observation",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "four-tool-review-experiment",
      "compares",
      "sentry-seer",
      "reported",
      [
        "r08",
        "r09"
      ],
      {
        "reported_strength": "Identifies severe production failures."
      }
    ],
    [
      "four-tool-review-experiment",
      "compares",
      "greptile",
      "reported",
      [
        "r08",
        "r09"
      ],
      {
        "reported_strength": "Correctness and architecture findings with few false positives in this experiment."
      }
    ],
    [
      "four-tool-review-experiment",
      "compares",
      "coderabbit",
      "reported",
      [
        "r08"
      ],
      {
        "reported_strength": "Broad coverage and one-click fixes."
      }
    ],
    [
      "four-tool-review-experiment",
      "compares",
      "cursor-bugbot",
      "reported",
      [
        "r08"
      ]
    ],
    [
      "risk-tiered-review",
      "invokes",
      "model-code-review",
      "recommendation",
      [
        "r03",
        "r09",
        "r12",
        "r19"
      ],
      {
        "condition": "For high stakes use two complementary tools and measure them on the repository. One reviewer plus tests may suffice for solo work."
      }
    ],
    [
      "osmani-pr-triage",
      "uses",
      "claude-code",
      "reported",
      [
        "r10"
      ],
      {
        "alternatives": "The source also names Codex."
      }
    ],
    [
      "osmani-pr-triage",
      "supports",
      "review-trust-decision",
      "reported",
      [
        "r10"
      ],
      {
        "categories": [
          "safe to merge",
          "needs work",
          "genuinely high risk"
        ],
        "automatically_merges": false
      }
    ],
    [
      "kun-chen",
      "uses",
      "kun-chen-agent-setup",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "kun-chen-agent-setup",
      "uses",
      "no-mistakes-review-gate",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "kun-chen-agent-setup",
      "uses",
      "design-decision-context",
      "reported",
      [
        "r11"
      ],
      {
        "form": "Detailed written plans put intent upfront."
      }
    ],
    [
      "risk-tiered-review",
      "applies",
      "review-intake-checklist",
      "recommendation",
      [
        "r13"
      ]
    ],
    [
      "review-intake-checklist",
      "mitigates",
      "intent-reconstruction",
      "recommendation",
      [
        "r13"
      ]
    ],
    [
      "review-intake-checklist",
      "requires",
      "small-reviewable-pr",
      "recommendation",
      [
        "r13",
        "r14",
        "r19"
      ]
    ],
    [
      "agentic-code-review-article",
      "uses",
      "agent-pr-size-observation",
      "reported",
      [
        "r14"
      ]
    ],
    [
      "test-diff-review",
      "mitigates",
      "code-test-weakening",
      "recommendation",
      [
        "r15"
      ]
    ],
    [
      "test-diff-review",
      "uses",
      "mutation-testing",
      "recommendation",
      [
        "r15"
      ],
      {
        "scope": "See whether changed behavior is detected by the suite."
      }
    ],
    [
      "agentic-code-review-article",
      "proposes",
      "strict-ci-gate",
      "recommendation",
      [
        "r16",
        "r19"
      ],
      {
        "checks": "Removed tests, disabled lint, lowered coverage thresholds and duplicated helpers."
      }
    ],
    [
      "agentic-code-review-article",
      "warns_about",
      "untrusted-input-prompt-risk",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "strict-ci-gate",
      "mitigates",
      "code-test-weakening",
      "recommendation",
      [
        "r16"
      ]
    ],
    [
      "review-trust-decision",
      "requires",
      "human-engineering-judgment",
      "recommendation",
      [
        "r17"
      ],
      {
        "scope": "Human merge accountability. Automated review provides evidence."
      }
    ],
    [
      "martian-review-benchmark",
      "has_value",
      {
        "value": 49,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "CodeRabbit precision",
        "scope": "January–February 2026 independent benchmark.",
        "approximate": true
      }
    ],
    [
      "greptile-coderabbit-catch-comparison",
      "has_value",
      {
        "value": 82,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "bug catch rate",
        "scope": "One comparison reported by Osmani, separate from the Martian result.",
        "tool": "Greptile",
        "approximate": true
      }
    ],
    [
      "greptile-coderabbit-catch-comparison",
      "has_value",
      {
        "value": 44,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "bug catch rate",
        "scope": "One comparison reported by Osmani, separate from the Martian result.",
        "tool": "CodeRabbit",
        "approximate": true
      }
    ],
    [
      "anthropic-review-observation",
      "has_value",
      {
        "value": 1,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "rate of findings marked incorrect",
        "scope": "Anthropic internal engineering observations.",
        "comparison": "less than"
      }
    ],
    [
      "anthropic-review-observation",
      "has_value",
      {
        "value": 16,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "PRs receiving substantive review",
        "scope": "Anthropic internal engineering observations.",
        "phase": "before"
      }
    ],
    [
      "anthropic-review-observation",
      "has_value",
      {
        "value": 54,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r07"
      ],
      {
        "metric": "PRs receiving substantive review",
        "scope": "Anthropic internal engineering observations.",
        "phase": "after"
      }
    ],
    [
      "four-tool-review-experiment",
      "has_value",
      {
        "value": 146,
        "unit": "pull requests",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "sample size",
        "scope": "Four tools run in parallel on one engineer's codebase."
      }
    ],
    [
      "four-tool-review-experiment",
      "has_value",
      {
        "value": 679,
        "unit": "findings",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "total findings",
        "scope": "Four tools run in parallel on one engineer's codebase."
      }
    ],
    [
      "four-tool-review-experiment",
      "has_value",
      {
        "value": 3.5,
        "unit": "weeks",
        "datatype": "decimal"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "observation period",
        "scope": "Four tools run in parallel on one engineer's codebase."
      }
    ],
    [
      "four-tool-review-experiment",
      "has_value",
      {
        "value": 617,
        "unit": "locations",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "distinct flagged locations",
        "scope": "Four tools run in parallel on one engineer's codebase."
      }
    ],
    [
      "four-tool-review-experiment",
      "has_value",
      {
        "value": 93.4,
        "unit": "percent",
        "datatype": "decimal"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "distinct locations caught",
        "scope": "Four tools run in parallel on one engineer's codebase.",
        "reviewers": 1
      }
    ],
    [
      "four-tool-review-experiment",
      "has_value",
      {
        "value": 6,
        "unit": "percent",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "distinct locations caught",
        "scope": "Four tools run in parallel on one engineer's codebase.",
        "reviewers": 2
      }
    ],
    [
      "four-tool-review-experiment",
      "has_value",
      {
        "value": 0,
        "unit": "locations",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "metric": "distinct locations caught",
        "scope": "Four tools run in parallel on one engineer's codebase.",
        "reviewers": 4
      }
    ],
    [
      "kun-chen-agent-setup",
      "has_value",
      {
        "value": 40,
        "unit": "pull requests per day",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "throughput",
        "scope": "Solo builder example with no team and no decade-old system, per Osmani.",
        "approximate": true
      }
    ],
    [
      "kun-chen-agent-setup",
      "has_value",
      {
        "value": 20,
        "unit": "parallel agents",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "concurrency",
        "scope": "Solo builder example with no team and no decade-old system, per Osmani.",
        "bound": "lower"
      }
    ],
    [
      "kun-chen-agent-setup",
      "has_value",
      {
        "value": 30,
        "unit": "parallel agents",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "metric": "concurrency",
        "scope": "Solo builder example with no team and no decade-old system, per Osmani.",
        "bound": "upper"
      }
    ],
    [
      "agent-pr-size-observation",
      "has_value",
      {
        "value": 51,
        "unit": "percent change",
        "datatype": "integer"
      },
      "reported",
      [
        "r14"
      ],
      {
        "metric": "average pull request size",
        "scope": "Reported average for agent PRs. The vault passage does not give the underlying sample."
      }
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Vault category and direct article link."
    ],
    "r18": [
      "metadata",
      "Vault category and direct article link."
    ],
    "s02": [
      "navigation",
      "Section list, topic note and sibling edition links."
    ],
    "s03": [
      "navigation",
      "Section list, topic note and sibling edition links."
    ],
    "s04": [
      "navigation",
      "Section list, topic note and sibling edition links."
    ],
    "s05": [
      "navigation",
      "Section list, topic note and sibling edition links."
    ],
    "s06": [
      "navigation",
      "Section list, topic note and sibling edition links."
    ],
    "s07": [
      "navigation",
      "Section list, topic note and sibling edition links."
    ]
  },
  "raw_sha256": "db93f61f41534eadfe3f2c44ce8adedc18754ce219b799042af2f1e5924184a6",
  "summary_sha256": "cdc69a397392b89993ed2876976e392720b069cfabec254b223d22cef55697eb"
}
-->
