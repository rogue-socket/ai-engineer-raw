---
type: kg-source
kg_id: agrawal-gepa-2026
document_key: "youtube:OA-Mc60Rboo"
raw_sha256: f5e8a4f128181908ef7a250acc7082adebf78e5aa9dff18988b1a9a253bf2031
summary_sha256: 74a4189e48df6edf770704df213636acd27d24def80376f43f52e0ba5d5daddf
source_kind: talk
tags: ["kg/source", "source/talk", "topic/prompt-optimization", "topic/evaluation"]
source_url: "https://www.youtube.com/watch?v=OA-Mc60Rboo"
published: "2026-09-26"
---
# Beating RL With Reflection

[[AI Engineer - Raw/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Raw note]] · [[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Structured note]]

[Published source](https://www.youtube.com/watch?v=OA-Mc60Rboo)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-03c753261bc7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] · description · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-2b8df199687b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-reflective-revision|GEPA reflective revision]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-a3900be61843
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] · description · [[#Evidence r05|r05]] [[#Evidence s03|s03]] ^a-37599101b874
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[#Evidence s01|s01]] ^a-013d51831266
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-0caed3637af6
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-ed6fd0362818
- [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] · definition · [[#Evidence s01|s01]] ^a-1090368c2667
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-reflective-revision|GEPA reflective revision]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-329073518f89
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-reflective-revision|GEPA reflective revision]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/reflective-prompt-revision|Reflective prompt revision]] · description · [[#Evidence r04|r04]] ^a-25339c03a9e3
- [[AI Engineer - Knowledge Graph/Graph/Entities/reflective-prompt-revision|Reflective prompt revision]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/reflection-model|Reflection model]] · description · [[#Evidence r04|r04]] [[#Evidence s01|s01]] ^a-51e80ea10015
- [[AI Engineer - Knowledge Graph/Graph/Entities/reflective-prompt-revision|Reflective prompt revision]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/execution-trace|Execution trace]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-b6636cfb1fa9
- [[AI Engineer - Knowledge Graph/Graph/Entities/reflective-prompt-revision|Reflective prompt revision]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/diagnostic-feedback|Diagnostic feedback]] · description · [[#Evidence r04|r04]] [[#Evidence s02|s02]] ^a-b225d3bc1062
- [[AI Engineer - Knowledge Graph/Graph/Entities/reflective-prompt-revision|Reflective prompt revision]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · output = Revised candidate prompt · [[#Evidence r04|r04]] ^a-cb0e5775fd54
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] · description · [[#Evidence r05|r05]] [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-cc8a639af72c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-three-example-illustration|Three-example reflection comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · illustration · [[#Evidence r04|r04]] [[#Evidence s08|s08]] ^a-f66743167619
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-three-example-illustration|Three-example reflection comparison]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · illustration · [[#Evidence r04|r04]] [[#Evidence s08|s08]] ^a-fded171cfc8a
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-three-example-illustration|Three-example reflection comparison]] **has value** 2 × baseline gain · reported · GEPA = One reflection round using three examples · baseline = GRPO after 25,000 rollouts · scope = Talk illustration · [[#Evidence r04|r04]] [[#Evidence s08|s08]] ^a-34e24dd1f7ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-six-task-comparison|GEPA versus GRPO across six tasks]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · reported · [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-0c154fb06863
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-six-task-comparison|GEPA versus GRPO across six tasks]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · reported · [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-30c677143bc6
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-six-task-comparison|GEPA versus GRPO across six tasks]] **has value** 6 percentage points · reported · metric = Average score advantage of GEPA over GRPO · task count = 6 · [[#Evidence s06|s06]] ^a-32db72d59653
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-six-task-comparison|GEPA versus GRPO across six tasks]] **has value** 35 × fewer rollouts · reported · bound = Up to · baseline = GRPO · scope = Observed rollout counts, not compute equivalence · [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-d3f0de0a11ce
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimize-anything|Optimize Anything]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · description · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-d92ef7cbba27
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimize-anything|Optimize Anything]] **optimizes** [[AI Engineer - Knowledge Graph/Graph/Entities/text-defined-artifact|Text-defined artifact]] · description · modes = Single-artifact optimization, multi-task search, and held-out generalization · [[#Evidence r06|r06]] [[#Evidence s04|s04]] ^a-2d3cfb1947eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimize-anything|Optimize Anything]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/diagnostic-feedback|Diagnostic feedback]] · description · example = Test failures · role = Guides proposed edits · [[#Evidence r06|r06]] ^a-833f0daf52b2
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimize-anything|Optimize Anything]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-score|Rollout score]] · description · role = Steers candidate selection · [[#Evidence r06|r06]] ^a-8845b0d03c9c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/gemini-3-flash|Gemini 3 Flash]] · reported · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-dd87d962371a
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-harness|Agent harness]] · reported · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-8444c8188275
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/arc-agi-v1-public-test|ARC-AGI v1 public test tasks]] · reported · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-f5ff5b17767b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · reported · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-1b1149600ae1
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **has value** 32.5 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · condition = Seed harness · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-351bc827d867
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **has value** 89.5 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · condition = Evolved harness · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-15bbce33d097
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-arc-harness-experiment|GEPA ARC-AGI harness experiment]] **has value** 2 × · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/per-task-cost|Cost per task]] · condition = Evolved harness relative to seed · approximate = True · [[#Evidence s06|s06]] ^a-8078b0f3e9e5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-bleve-skill-experiment|GEPA Bleve skill experiment]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-skill|Agent skill]] · reported · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-1a7d2aa3916b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-bleve-skill-experiment|GEPA Bleve skill experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mini-swe-agent|Mini-SWE-Agent]] · reported · model = [[AI Engineer - Knowledge Graph/Graph/Entities/gpt-5-mini|GPT-5 mini]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/bleve-test-tasks|Bleve repository test tasks]] · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-d6fc0cd60156
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-bleve-skill-experiment|GEPA Bleve skill experiment]] **has value** 24 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-resolution-rate|Task resolution rate]] · condition = Baseline without learned skill · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-fbe765998fb5
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-bleve-skill-experiment|GEPA Bleve skill experiment]] **has value** 93 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-resolution-rate|Task resolution rate]] · condition = With learned skill · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-ecc301ae4879
- [[AI Engineer - Knowledge Graph/Graph/Entities/agrawal|Lakshya A. Agrawal]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/judge-prompt-optimization|Judge prompt optimization]] · proposal · scope = Subjective tasks · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence s05|s05]] ^a-3c440a82b0d2
- [[AI Engineer - Knowledge Graph/Graph/Entities/judge-prompt-optimization|Judge prompt optimization]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/human-annotated-trace|Human-annotated trace]] · proposal · [[#Evidence r07|r07]] [[#Evidence s05|s05]] ^a-2268d1e33c15
- [[AI Engineer - Knowledge Graph/Graph/Entities/judge-prompt-optimization|Judge prompt optimization]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] · proposal · artifact = Judge prompt · [[#Evidence r07|r07]] [[#Evidence s05|s05]] ^a-cb44c6a2dfe4
- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-judge|LLM judge]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/text-defined-artifact|Text-defined artifact]] · proposal · target scope = Agent candidates in this workflow · [[#Evidence r07|r07]] [[#Evidence s05|s05]] ^a-8ccf7e5256bc
- [[AI Engineer - Knowledge Graph/Graph/Entities/optimize-anything|Optimize Anything]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/held-out-evaluation|Held-out evaluation]] · recommendation · constraint = Final test set excluded from candidate selection · [[#Evidence s07|s07]] ^a-26d86724a2a4
- [[AI Engineer - Knowledge Graph/Graph/Entities/agrawal|Lakshya A. Agrawal]] **proposes** [[AI Engineer - Knowledge Graph/Graph/Entities/prompt-weight-co-optimization|Prompt and weight co-optimization]] · proposal · [[#Evidence r02|r02]] [[#Evidence r08|r08]] ^a-1f4f8d0a99eb
- [[AI Engineer - Knowledge Graph/Graph/Entities/prompt-weight-co-optimization|Prompt and weight co-optimization]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/continual-learning|Continual learning]] · proposal · [[#Evidence r08|r08]] ^a-aa27370e29cb
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] · description · [[#Evidence s16|s16]] ^a-e169ac4afdd3
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|GEPA pool update]] · description · [[#Evidence s16|s16]] ^a-c224249c97b4
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] · description · [[#Evidence s16|s16]] ^a-d0ca16c111bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-return-candidate|GEPA final candidate selection]] · description · [[#Evidence s16|s16]] ^a-0b057e566b17
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Evaluation budget remains · [[#Evidence s16|s16]] ^a-c5e8c654e1fb
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-return-candidate|GEPA final candidate selection]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Evaluation budget exhausted · [[#Evidence s16|s16]] ^a-4e1f07ddc272
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/pareto-candidate-pool|Pareto candidate pool]] · description · [[#Evidence r05|r05]] [[#Evidence s16|s16]] ^a-15a414bdeba2
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-selection|GEPA candidate selection]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[#Evidence s16|s16]] ^a-b2dee9f9972c
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-candidate-evaluation|GEPA candidate evaluation]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-feedback-minibatch|GEPA feedback minibatch]] · description · [[#Evidence s16|s16]] ^a-3bbac526b1fd
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-reflective-revision|GEPA reflective revision]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · [[#Evidence s16|s16]] ^a-04d57ec65509
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] **consumes** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-feedback-minibatch|GEPA feedback minibatch]] · description · control = Score both candidates on the same minibatch. · [[#Evidence s16|s16]] ^a-f28cf23d79bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] **branches to** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|GEPA pool update]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child improves mean score on the feedback minibatch · [[#Evidence s16|s16]] ^a-fe9fa217806b
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|GEPA parent-child comparison]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child fails to improve mean score on the feedback minibatch · [[#Evidence s16|s16]] ^a-8a59881dd67a
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|GEPA pool update]] **modifies** [[AI Engineer - Knowledge Graph/Graph/Entities/pareto-candidate-pool|Pareto candidate pool]] · description · condition = The improved child enters the pool and is evaluated on the Pareto set. · selection = Future selection preserves candidates that excel on individual examples. · [[#Evidence r05|r05]] [[#Evidence s03|s03]] [[#Evidence s16|s16]] ^a-f154c2ce4509
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|GEPA pool update]] **repeats** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-budget-check|GEPA budget check]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] · condition = Child added and Pareto-set scores recorded · [[#Evidence s16|s16]] ^a-843ad650bc0f
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-return-candidate|GEPA final candidate selection]] **selects** [[AI Engineer - Knowledge Graph/Graph/Entities/agent-prompt|Agent prompt]] · description · criterion = The returned candidate system has the highest average score on the Pareto set. · [[#Evidence s16|s16]] ^a-0649377abe93
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-bleve-skill-experiment|GEPA Bleve skill experiment]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bleve-test-tasks|Bleve repository test tasks]] · reported · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-b3621b4898c7
- [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-bleve-skill-experiment|GEPA Bleve skill experiment]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/task-resolution-rate|Task resolution rate]] · reported · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-75f1f50cf12b

## Coverage

- r01 · Raw 1–1 · Opening · metadata · The edition category is retained by the existing article index.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-3c440a82b0d2|a-3c440a82b0d2]] [[#^a-1f4f8d0a99eb|a-1f4f8d0a99eb]]
- r03 · Raw 5–5 · Opening · metadata · Source references are retained in the raw note and in linked evidence.
- r04 · Raw 9–9 · 1. Use the trace to revise a prompt · [[#Evidence r04|evidence]] for [[#^a-03c753261bc7|a-03c753261bc7]] [[#^a-2b8df199687b|a-2b8df199687b]] [[#^a-a3900be61843|a-a3900be61843]] [[#^a-ed6fd0362818|a-ed6fd0362818]] [[#^a-329073518f89|a-329073518f89]] [[#^a-25339c03a9e3|a-25339c03a9e3]] [[#^a-51e80ea10015|a-51e80ea10015]] [[#^a-b6636cfb1fa9|a-b6636cfb1fa9]] [[#^a-b225d3bc1062|a-b225d3bc1062]] [[#^a-cb0e5775fd54|a-cb0e5775fd54]] [[#^a-f66743167619|a-f66743167619]] [[#^a-fded171cfc8a|a-fded171cfc8a]] [[#^a-34e24dd1f7ab|a-34e24dd1f7ab]]
- r05 · Raw 13–13 · 2. Preserve candidates with different strengths · [[#Evidence r05|evidence]] for [[#^a-2b8df199687b|a-2b8df199687b]] [[#^a-37599101b874|a-37599101b874]] [[#^a-0caed3637af6|a-0caed3637af6]] [[#^a-cc8a639af72c|a-cc8a639af72c]] [[#^a-15a414bdeba2|a-15a414bdeba2]] [[#^a-f154c2ce4509|a-f154c2ce4509]]
- r06 · Raw 17–17 · 3. Apply the loop to text-defined artifacts · [[#Evidence r06|evidence]] for [[#^a-cc8a639af72c|a-cc8a639af72c]] [[#^a-d92ef7cbba27|a-d92ef7cbba27]] [[#^a-2d3cfb1947eb|a-2d3cfb1947eb]] [[#^a-833f0daf52b2|a-833f0daf52b2]] [[#^a-8845b0d03c9c|a-8845b0d03c9c]]
- r07 · Raw 21–21 · 4. Search over harnesses, skills, and evaluators · [[#Evidence r07|evidence]] for [[#^a-dd87d962371a|a-dd87d962371a]] [[#^a-8444c8188275|a-8444c8188275]] [[#^a-f5ff5b17767b|a-f5ff5b17767b]] [[#^a-1b1149600ae1|a-1b1149600ae1]] [[#^a-351bc827d867|a-351bc827d867]] [[#^a-15bbce33d097|a-15bbce33d097]] [[#^a-1a7d2aa3916b|a-1a7d2aa3916b]] [[#^a-d6fc0cd60156|a-d6fc0cd60156]] [[#^a-fbe765998fb5|a-fbe765998fb5]] [[#^a-ecc301ae4879|a-ecc301ae4879]] [[#^a-3c440a82b0d2|a-3c440a82b0d2]] [[#^a-2268d1e33c15|a-2268d1e33c15]] [[#^a-cb44c6a2dfe4|a-cb44c6a2dfe4]] [[#^a-8ccf7e5256bc|a-8ccf7e5256bc]] [[#^a-b3621b4898c7|a-b3621b4898c7]] [[#^a-75f1f50cf12b|a-75f1f50cf12b]]
- r08 · Raw 25–25 · 5. Combine prompt changes with weight updates · [[#Evidence r08|evidence]] for [[#^a-1f4f8d0a99eb|a-1f4f8d0a99eb]] [[#^a-aa27370e29cb|a-aa27370e29cb]]
- s01 · Structured 22–22 · Overview · [[#Evidence s01|evidence]] for [[#^a-03c753261bc7|a-03c753261bc7]] [[#^a-2b8df199687b|a-2b8df199687b]] [[#^a-a3900be61843|a-a3900be61843]] [[#^a-013d51831266|a-013d51831266]] [[#^a-0caed3637af6|a-0caed3637af6]] [[#^a-1090368c2667|a-1090368c2667]] [[#^a-329073518f89|a-329073518f89]] [[#^a-51e80ea10015|a-51e80ea10015]]
- s02 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-ed6fd0362818|a-ed6fd0362818]] [[#^a-b6636cfb1fa9|a-b6636cfb1fa9]] [[#^a-b225d3bc1062|a-b225d3bc1062]]
- s03 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-37599101b874|a-37599101b874]] [[#^a-cc8a639af72c|a-cc8a639af72c]] [[#^a-f154c2ce4509|a-f154c2ce4509]]
- s04 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-d92ef7cbba27|a-d92ef7cbba27]] [[#^a-2d3cfb1947eb|a-2d3cfb1947eb]]
- s05 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-3c440a82b0d2|a-3c440a82b0d2]] [[#^a-2268d1e33c15|a-2268d1e33c15]] [[#^a-cb44c6a2dfe4|a-cb44c6a2dfe4]] [[#^a-8ccf7e5256bc|a-8ccf7e5256bc]]
- s06 · Structured 33–37 · Evidence and examples · [[#Evidence s06|evidence]] for [[#^a-0c154fb06863|a-0c154fb06863]] [[#^a-30c677143bc6|a-30c677143bc6]] [[#^a-32db72d59653|a-32db72d59653]] [[#^a-d3f0de0a11ce|a-d3f0de0a11ce]] [[#^a-dd87d962371a|a-dd87d962371a]] [[#^a-8444c8188275|a-8444c8188275]] [[#^a-f5ff5b17767b|a-f5ff5b17767b]] [[#^a-1b1149600ae1|a-1b1149600ae1]] [[#^a-351bc827d867|a-351bc827d867]] [[#^a-15bbce33d097|a-15bbce33d097]] [[#^a-8078b0f3e9e5|a-8078b0f3e9e5]] [[#^a-1a7d2aa3916b|a-1a7d2aa3916b]] [[#^a-d6fc0cd60156|a-d6fc0cd60156]] [[#^a-fbe765998fb5|a-fbe765998fb5]] [[#^a-ecc301ae4879|a-ecc301ae4879]] [[#^a-b3621b4898c7|a-b3621b4898c7]] [[#^a-75f1f50cf12b|a-75f1f50cf12b]]
- s07 · Structured 41–41 · Practical implications · [[#Evidence s07|evidence]] for [[#^a-26d86724a2a4|a-26d86724a2a4]]
- s08 · Structured 45–45 · Evidence limits · [[#Evidence s08|evidence]] for [[#^a-f66743167619|a-f66743167619]] [[#^a-fded171cfc8a|a-fded171cfc8a]] [[#^a-34e24dd1f7ab|a-34e24dd1f7ab]] [[#^a-0c154fb06863|a-0c154fb06863]] [[#^a-30c677143bc6|a-30c677143bc6]] [[#^a-d3f0de0a11ce|a-d3f0de0a11ce]]
- s09 · Structured 49–49 · Knowledge graph · navigation · Existing topic index link.
- s10 · Structured 50–50 · Knowledge graph · navigation · Existing topic index link.
- s11 · Structured 51–51 · Knowledge graph · navigation · Existing topic index link.
- s12 · Structured 52–52 · Knowledge graph · navigation · Cross-reference to the separately ingested GRPO workshop.
- s13 · Structured 53–53 · Knowledge graph · navigation · Cross-reference to the separately ingested post-training workshop.
- s14 · Structured 54–54 · Knowledge graph · navigation · Cross-reference to the separately ingested skills study.
- s15 · Structured 58–58 · Source · metadata · Source URL and related citations remain attached to the source edition.
- s16 · Structured 63–63 · Algorithm details from the paper · [[#Evidence s16|evidence]] for [[#^a-e169ac4afdd3|a-e169ac4afdd3]] [[#^a-c224249c97b4|a-c224249c97b4]] [[#^a-d0ca16c111bb|a-d0ca16c111bb]] [[#^a-0b057e566b17|a-0b057e566b17]] [[#^a-c5e8c654e1fb|a-c5e8c654e1fb]] [[#^a-4e1f07ddc272|a-4e1f07ddc272]] [[#^a-15a414bdeba2|a-15a414bdeba2]] [[#^a-b2dee9f9972c|a-b2dee9f9972c]] [[#^a-3bbac526b1fd|a-3bbac526b1fd]] [[#^a-04d57ec65509|a-04d57ec65509]] [[#^a-f28cf23d79bb|a-f28cf23d79bb]] [[#^a-fe9fa217806b|a-fe9fa217806b]] [[#^a-8a59881dd67a|a-8a59881dd67a]] [[#^a-f154c2ce4509|a-f154c2ce4509]] [[#^a-843ad650bc0f|a-843ad650bc0f]] [[#^a-0649377abe93|a-0649377abe93]]

### Evidence r02

[[AI Engineer - Raw/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Opening · lines 3–3

> **Source** — [Beating RL With Reflection: GEPA and Optimize Anything](https://www.youtube.com/watch?v=OA-Mc60Rboo), presented by Lakshya A. Agrawal at AI Engineer World’s Fair 2026. AI Engineer published the recording on 2026-09-26 (21m 28s).

### Evidence r04

[[AI Engineer - Raw/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · 1. Use the trace to revise a prompt · lines 9–9

> Agrawal argues that a rollout’s intermediate outputs, tool responses, and errors contain clues that a scalar score alone cannot convey. GEPA asks a model to read that diagnostic feedback and propose a targeted prompt edit. In the talk’s comparison, one reflection round using three examples yielded twice the gain shown for GRPO after 25,000 rollouts. [03:00](https://youtu.be/OA-Mc60Rboo?t=180) · [04:50](https://youtu.be/OA-Mc60Rboo?t=290)

### Evidence r05

[[AI Engineer - Raw/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · 2. Preserve candidates with different strengths · lines 13–13

> After evaluating candidate prompts, GEPA keeps alternatives that lead on particular examples. A candidate can contribute an improvement even when its average score trails the leader. Reflection can build on those alternatives instead of repeatedly revising the same prompt. [08:25](https://youtu.be/OA-Mc60Rboo?t=505) · [09:00](https://youtu.be/OA-Mc60Rboo?t=540) · [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)

### Evidence r06

[[AI Engineer - Raw/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · 3. Apply the loop to text-defined artifacts · lines 17–17

> Optimize Anything runs an evaluator on an editable artifact, such as a prompt, skill, or program. The evaluator returns a score and can provide diagnostic information such as test failures. The score steers selection and the diagnostics guide edits. Agrawal distinguishes improving one artifact, searching across related tasks, and learning an artifact for new examples. [10:35](https://youtu.be/OA-Mc60Rboo?t=635) · [16:40](https://youtu.be/OA-Mc60Rboo?t=1000) · [Optimize Anything paper](https://arxiv.org/abs/2605.19633)

### Evidence r07

[[AI Engineer - Raw/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · 4. Search over harnesses, skills, and evaluators · lines 21–21

> An evolved Gemini 3 Flash harness reached 89.5% on ARC-AGI v1 public test tasks, up from 32.5%. In a different experiment, a learned repository skill raised Mini-SWE-Agent with GPT-5 mini from 24% to 93% on Bleve tasks. For subjective tasks, Agrawal proposes tuning a judge prompt from human-annotated production traces, then using that judge to compare agent candidates. [13:35](https://youtu.be/OA-Mc60Rboo?t=815) · [15:10](https://youtu.be/OA-Mc60Rboo?t=910) · [19:10](https://youtu.be/OA-Mc60Rboo?t=1150) · [ARC-AGI experiment](https://gepa.dev/blog/2026/02/18/introducing-optimize-anything/#3-agent-architecture-discovery) · [Skill-learning study](https://gepa.dev/blog/2026/02/18/automatically-learning-skills-for-coding-agents/)

### Evidence r08

[[AI Engineer - Raw/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · 5. Combine prompt changes with weight updates · lines 25–25

> Agrawal closes by describing a research direction that uses reflective prompt and harness updates alongside slower changes to model weights for continual learning. [19:55](https://youtu.be/OA-Mc60Rboo?t=1195)

### Evidence s01

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Overview · lines 22–22

> Agrawal presents GEPA as a way to improve behavior by editing a prompt or other text-defined artifact. An evaluator scores each attempt, and a reflection model uses diagnostic feedback to propose changes. The resulting candidates can be compared with the underlying model held fixed.

### Evidence s02

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Key concepts and mechanisms · lines 26–26

> - **Reflection.** Give the proposer enough information to explain a specific failure. Useful inputs include tool results, evaluator feedback, and which stage produced the wrong output. [03:00](https://youtu.be/OA-Mc60Rboo?t=180)

### Evidence s03

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Pareto selection.** Preserve candidates that excel on individual examples or objectives. These alternatives give the search ways to improve even when the candidate with the best average stalls. [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)

### Evidence s04

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Optimization modes.** Search for one artifact, share information across related optimization tasks, or learn an artifact that will be evaluated on held-out examples. [Optimize Anything paper](https://arxiv.org/abs/2605.19633)

### Evidence s05

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Production feedback.** Annotations on real traces can help tune an LLM judge. Compare that judge with independent human judgments before letting its scores drive agent changes. [19:10](https://youtu.be/OA-Mc60Rboo?t=1150)

### Evidence s06

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Evidence and examples · lines 33–37

> | Experiment | Reported result |
> | --- | --- |
> | GEPA versus GRPO across six tasks | GEPA averaged 6 percentage points higher and used up to 35× fewer rollouts. [ICLR paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) |
> | ARC-AGI v1 public test with Gemini 3 Flash | Evolving the harness raised accuracy from 32.5% to 89.5%, with roughly twice the per-task cost in the authors’ comparison. [ARC-AGI experiment](https://gepa.dev/blog/2026/02/18/introducing-optimize-anything/#3-agent-architecture-discovery) |
> | Bleve repository tasks with GPT-5 mini | A learned skill raised Mini-SWE-Agent’s resolution rate from 24% to 93% on the test tasks. [Skill-learning study](https://gepa.dev/blog/2026/02/18/automatically-learning-skills-for-coding-agents/) |

### Evidence s07

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Practical implications · lines 41–41

> Start with a baseline artifact and an evaluator that returns both a score and useful failure details. Keep the final test set out of candidate selection. Compare task success alongside rollout count, total compute or cost, and any added inference work.

### Evidence s08

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Evidence limits · lines 45–45

> The three-example versus 25,000-rollout comparison in the talk is a specific illustration. The paper’s six-task comparison gives the broader reported evidence. Rollout counts and total compute measure different things, and generalization depends on the evaluated task and model. [04:50](https://youtu.be/OA-Mc60Rboo?t=290) · [ICLR paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)

### Evidence s16

[[AI Engineer - Structured/Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA|Source note]] · Algorithm details from the paper · lines 63–63

> Algorithm 1 selects a parent from the scored candidate pool and a prompt module to revise. It runs the parent on a feedback minibatch, records the traces, and uses reflection to propose a child with the revised module. It scores the parent and child on that same minibatch. An improved child enters the pool and receives scores on the Pareto set. The search repeats within an evaluation budget and returns the candidate with the highest average score on the Pareto set. [GEPA paper, Algorithm 1](https://arxiv.org/html/2507.19457#S3)

<!-- kg-data
{
  "id": "agrawal-gepa-2026",
  "raw": "Beating RL With Reflection- GEPA and Optimize Anything — Lakshya A. Agrawal, GEPA.md",
  "title": "Beating RL With Reflection",
  "source_kind": "talk",
  "url": "https://www.youtube.com/watch?v=OA-Mc60Rboo",
  "published": "2026-09-26",
  "entities": {
    "gepa": [
      "GEPA",
      "method",
      "Reflective evolutionary search for prompts and other text-defined artifacts.",
      [
        "Genetic-Pareto"
      ]
    ],
    "grpo": [
      "Group Relative Policy Optimization",
      "method",
      "A reinforcement learning method that estimates relative advantages from a group of samples for the same task.",
      [
        "GRPO"
      ]
    ],
    "optimize-anything": [
      "Optimize Anything",
      "implementation",
      "An evaluator-driven API for searching over text-defined artifacts."
    ],
    "agrawal": [
      "Lakshya A. Agrawal",
      "person",
      "Presenter of the AI Engineer talk on GEPA and Optimize Anything."
    ],
    "agent-prompt": [
      "Agent prompt",
      "artifact",
      "Text instructions supplied to an agent or model."
    ],
    "agent-skill": [
      "Agent skill",
      "artifact",
      "Packaged instructions and optional supporting resources for a specific workflow."
    ],
    "agent-harness": [
      "Agent harness",
      "system",
      "Software that manages model interaction, available tools, execution, and agent control flow."
    ],
    "text-defined-artifact": [
      "Text-defined artifact",
      "artifact",
      "A prompt, program, policy, skill, or configuration represented as editable text."
    ],
    "execution-trace": [
      "Execution trace",
      "artifact",
      "A record of what occurred during an attempted task, such as model outputs, tool results, and errors.",
      [
        "trajectory trace"
      ]
    ],
    "score-rollout": [
      "Score a rollout",
      "activity",
      "Use an evaluator to assign a task-dependent outcome score to an attempted trajectory."
    ],
    "rollout-score": [
      "Rollout score",
      "result",
      "An evaluator's scalar assessment of a task attempt."
    ],
    "reflective-prompt-revision": [
      "Reflective prompt revision",
      "activity",
      "Use a model and diagnostic feedback to propose a change to a prompt."
    ],
    "reflection-model": [
      "Reflection model",
      "role",
      "The model producing an explanation or revision from diagnostic evidence."
    ],
    "pareto-candidate-pool": [
      "Pareto candidate pool",
      "state",
      "Retained candidates distinguished by performance on specific examples or objectives."
    ],
    "gepa-candidate-evaluation": [
      "GEPA candidate evaluation",
      "step",
      "Evaluate a candidate and collect a score and diagnostic evidence."
    ],
    "gepa-reflective-revision": [
      "GEPA reflective revision",
      "step",
      "Reflect on the evaluated attempt and propose a revised artifact."
    ],
    "gepa-candidate-selection": [
      "GEPA candidate selection",
      "step",
      "Select a parent from the scored candidate pool and a module to revise."
    ],
    "gepa-six-task-comparison": [
      "GEPA versus GRPO across six tasks",
      "experiment",
      "The comparison reported in the GEPA paper, across six evaluated tasks."
    ],
    "gepa-three-example-illustration": [
      "Three-example reflection comparison",
      "experiment",
      "A task-specific comparison Agrawal highlights in the talk."
    ],
    "gepa-arc-harness-experiment": [
      "GEPA ARC-AGI harness experiment",
      "experiment",
      "The experiment evolving a harness while using Gemini 3 Flash as the underlying model."
    ],
    "arc-agi-v1-public-test": [
      "ARC-AGI v1 public test tasks",
      "benchmark",
      "The public test task set used for the reported ARC-AGI v1 harness comparison."
    ],
    "gemini-3-flash": [
      "Gemini 3 Flash",
      "model",
      "The Gemini model used in the cited ARC-AGI harness experiment."
    ],
    "gepa-bleve-skill-experiment": [
      "GEPA Bleve skill experiment",
      "experiment",
      "A comparison of Mini-SWE-Agent with and without an optimized Bleve repository skill."
    ],
    "bleve-test-tasks": [
      "Bleve repository test tasks",
      "benchmark",
      "The held-out repository-specific evaluation used in the GEPA skill study."
    ],
    "mini-swe-agent": [
      "Mini-SWE-Agent",
      "implementation",
      "The coding agent implementation used in the cited repository skill comparison."
    ],
    "gpt-5-mini": [
      "GPT-5 mini",
      "model",
      "The OpenAI model variant named GPT-5 mini."
    ],
    "task-accuracy": [
      "Task accuracy",
      "metric",
      "Proportion of evaluated tasks for which the output satisfies the specified correctness criterion."
    ],
    "task-resolution-rate": [
      "Task resolution rate",
      "metric",
      "Proportion of evaluated tasks or issues resolved under the specified assessment."
    ],
    "llm-judge": [
      "LLM judge",
      "role",
      "An LLM assigned to evaluate an output or trajectory under supplied criteria."
    ],
    "human-annotated-trace": [
      "Human-annotated trace",
      "artifact",
      "An execution trace with human feedback describing outcome quality or errors."
    ],
    "judge-prompt-optimization": [
      "Judge prompt optimization",
      "process",
      "Tune the instructions of an LLM evaluator to better reflect reference judgments."
    ],
    "continual-learning": [
      "Continual learning",
      "concept",
      "Adaptation over successive tasks or newly arriving experience."
    ],
    "prompt-weight-co-optimization": [
      "Prompt and weight co-optimization",
      "method",
      "Joint use of prompt or harness updates and updates to model parameters."
    ],
    "held-out-evaluation": [
      "Held-out evaluation",
      "activity",
      "Measure a system on examples excluded from optimization and candidate selection."
    ],
    "diagnostic-feedback": [
      "Diagnostic feedback",
      "artifact",
      "Task-specific evidence explaining what happened or why an attempt failed."
    ],
    "per-task-cost": [
      "Cost per task",
      "metric",
      "The total measured or estimated cost divided by the number of tasks under the stated run conditions."
    ],
    "gepa-compare-parent-child": [
      "GEPA parent-child comparison",
      "step",
      "Score the parent and child on the same feedback minibatch."
    ],
    "gepa-update-pool": [
      "GEPA pool update",
      "step",
      "Add an improved candidate and record its scores on the Pareto set."
    ],
    "gepa-budget-check": [
      "GEPA budget check",
      "step",
      "Decide whether to start another iteration or return the best candidate."
    ],
    "gepa-return-candidate": [
      "GEPA final candidate selection",
      "step",
      "Return the retained candidate with the highest average score on the Pareto set."
    ],
    "gepa-feedback-minibatch": [
      "GEPA feedback minibatch",
      "dataset",
      "A sample used to gather trace feedback and compare a parent with its proposed child."
    ]
  },
  "claims": [
    [
      "gepa",
      "optimizes",
      "agent-prompt",
      "description",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "gepa",
      "has_step",
      "gepa-candidate-evaluation",
      "description",
      [
        "r04",
        "r05",
        "s01"
      ]
    ],
    [
      "gepa",
      "has_step",
      "gepa-reflective-revision",
      "description",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "gepa",
      "has_step",
      "gepa-candidate-selection",
      "description",
      [
        "r05",
        "s03"
      ]
    ],
    [
      "gepa-candidate-evaluation",
      "invokes",
      "score-rollout",
      "description",
      [
        "s01"
      ]
    ],
    [
      "gepa-candidate-evaluation",
      "consumes",
      "agent-prompt",
      "description",
      [
        "r05",
        "s01"
      ]
    ],
    [
      "gepa-candidate-evaluation",
      "produces",
      "execution-trace",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "score-rollout",
      "produces",
      "rollout-score",
      "definition",
      [
        "s01"
      ]
    ],
    [
      "gepa-candidate-evaluation",
      "precedes",
      "gepa-reflective-revision",
      "description",
      [
        "r04",
        "s01"
      ],
      {
        "workflow": "gepa"
      }
    ],
    [
      "gepa-reflective-revision",
      "invokes",
      "reflective-prompt-revision",
      "description",
      [
        "r04"
      ]
    ],
    [
      "reflective-prompt-revision",
      "uses",
      "reflection-model",
      "description",
      [
        "r04",
        "s01"
      ]
    ],
    [
      "reflective-prompt-revision",
      "consumes",
      "execution-trace",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "reflective-prompt-revision",
      "consumes",
      "diagnostic-feedback",
      "description",
      [
        "r04",
        "s02"
      ]
    ],
    [
      "reflective-prompt-revision",
      "modifies",
      "agent-prompt",
      "description",
      [
        "r04"
      ],
      {
        "output": "Revised candidate prompt"
      }
    ],
    [
      "gepa-candidate-selection",
      "consumes",
      "rollout-score",
      "description",
      [
        "r05",
        "r06",
        "s03"
      ]
    ],
    [
      "gepa-three-example-illustration",
      "compares",
      "gepa",
      "illustration",
      [
        "r04",
        "s08"
      ]
    ],
    [
      "gepa-three-example-illustration",
      "compares",
      "grpo",
      "illustration",
      [
        "r04",
        "s08"
      ]
    ],
    [
      "gepa-three-example-illustration",
      "has_value",
      {
        "value": 2,
        "datatype": "integer",
        "unit": "× baseline gain"
      },
      "reported",
      [
        "r04",
        "s08"
      ],
      {
        "GEPA": "One reflection round using three examples",
        "baseline": "GRPO after 25,000 rollouts",
        "scope": "Talk illustration"
      }
    ],
    [
      "gepa-six-task-comparison",
      "compares",
      "gepa",
      "reported",
      [
        "s06",
        "s08"
      ]
    ],
    [
      "gepa-six-task-comparison",
      "compares",
      "grpo",
      "reported",
      [
        "s06",
        "s08"
      ]
    ],
    [
      "gepa-six-task-comparison",
      "has_value",
      {
        "value": 6,
        "datatype": "integer",
        "unit": "percentage points"
      },
      "reported",
      [
        "s06"
      ],
      {
        "metric": "Average score advantage of GEPA over GRPO",
        "task_count": 6
      }
    ],
    [
      "gepa-six-task-comparison",
      "has_value",
      {
        "value": 35,
        "datatype": "integer",
        "unit": "× fewer rollouts"
      },
      "reported",
      [
        "s06",
        "s08"
      ],
      {
        "bound": "Up to",
        "baseline": "GRPO",
        "scope": "Observed rollout counts, not compute equivalence"
      }
    ],
    [
      "optimize-anything",
      "applies",
      "gepa",
      "description",
      [
        "r06",
        "s04"
      ]
    ],
    [
      "optimize-anything",
      "optimizes",
      "text-defined-artifact",
      "description",
      [
        "r06",
        "s04"
      ],
      {
        "modes": "Single-artifact optimization, multi-task search, and held-out generalization"
      }
    ],
    [
      "optimize-anything",
      "uses",
      "diagnostic-feedback",
      "description",
      [
        "r06"
      ],
      {
        "example": "Test failures",
        "role": "Guides proposed edits"
      }
    ],
    [
      "optimize-anything",
      "uses",
      "rollout-score",
      "description",
      [
        "r06"
      ],
      {
        "role": "Steers candidate selection"
      }
    ],
    [
      "gepa-arc-harness-experiment",
      "uses",
      "gemini-3-flash",
      "reported",
      [
        "r07",
        "s06"
      ]
    ],
    [
      "gepa-arc-harness-experiment",
      "evaluates",
      "agent-harness",
      "reported",
      [
        "r07",
        "s06"
      ]
    ],
    [
      "gepa-arc-harness-experiment",
      "uses",
      "arc-agi-v1-public-test",
      "reported",
      [
        "r07",
        "s06"
      ]
    ],
    [
      "gepa-arc-harness-experiment",
      "has_metric",
      "task-accuracy",
      "reported",
      [
        "r07",
        "s06"
      ]
    ],
    [
      "gepa-arc-harness-experiment",
      "has_value",
      {
        "value": 32.5,
        "datatype": "decimal",
        "unit": "%"
      },
      "reported",
      [
        "r07",
        "s06"
      ],
      {
        "metric": "task-accuracy",
        "condition": "Seed harness"
      }
    ],
    [
      "gepa-arc-harness-experiment",
      "has_value",
      {
        "value": 89.5,
        "datatype": "decimal",
        "unit": "%"
      },
      "reported",
      [
        "r07",
        "s06"
      ],
      {
        "metric": "task-accuracy",
        "condition": "Evolved harness"
      }
    ],
    [
      "gepa-arc-harness-experiment",
      "has_value",
      {
        "value": 2,
        "datatype": "integer",
        "unit": "×"
      },
      "reported",
      [
        "s06"
      ],
      {
        "metric": "per-task-cost",
        "condition": "Evolved harness relative to seed",
        "approximate": true
      }
    ],
    [
      "gepa-bleve-skill-experiment",
      "evaluates",
      "agent-skill",
      "reported",
      [
        "r07",
        "s06"
      ]
    ],
    [
      "gepa-bleve-skill-experiment",
      "uses",
      "mini-swe-agent",
      "reported",
      [
        "r07",
        "s06"
      ],
      {
        "model": "gpt-5-mini",
        "benchmark": "bleve-test-tasks"
      }
    ],
    [
      "gepa-bleve-skill-experiment",
      "has_value",
      {
        "value": 24,
        "datatype": "integer",
        "unit": "%"
      },
      "reported",
      [
        "r07",
        "s06"
      ],
      {
        "metric": "task-resolution-rate",
        "condition": "Baseline without learned skill"
      }
    ],
    [
      "gepa-bleve-skill-experiment",
      "has_value",
      {
        "value": 93,
        "datatype": "integer",
        "unit": "%"
      },
      "reported",
      [
        "r07",
        "s06"
      ],
      {
        "metric": "task-resolution-rate",
        "condition": "With learned skill"
      }
    ],
    [
      "agrawal",
      "proposes",
      "judge-prompt-optimization",
      "proposal",
      [
        "r02",
        "r07",
        "s05"
      ],
      {
        "scope": "Subjective tasks"
      }
    ],
    [
      "judge-prompt-optimization",
      "consumes",
      "human-annotated-trace",
      "proposal",
      [
        "r07",
        "s05"
      ]
    ],
    [
      "judge-prompt-optimization",
      "modifies",
      "llm-judge",
      "proposal",
      [
        "r07",
        "s05"
      ],
      {
        "artifact": "Judge prompt"
      }
    ],
    [
      "llm-judge",
      "evaluates",
      "text-defined-artifact",
      "proposal",
      [
        "r07",
        "s05"
      ],
      {
        "target_scope": "Agent candidates in this workflow"
      }
    ],
    [
      "optimize-anything",
      "uses",
      "held-out-evaluation",
      "recommendation",
      [
        "s07"
      ],
      {
        "constraint": "Final test set excluded from candidate selection"
      }
    ],
    [
      "agrawal",
      "proposes",
      "prompt-weight-co-optimization",
      "proposal",
      [
        "r02",
        "r08"
      ]
    ],
    [
      "prompt-weight-co-optimization",
      "supports",
      "continual-learning",
      "proposal",
      [
        "r08"
      ]
    ],
    [
      "gepa",
      "has_step",
      "gepa-compare-parent-child",
      "description",
      [
        "s16"
      ]
    ],
    [
      "gepa",
      "has_step",
      "gepa-update-pool",
      "description",
      [
        "s16"
      ]
    ],
    [
      "gepa",
      "has_step",
      "gepa-budget-check",
      "description",
      [
        "s16"
      ]
    ],
    [
      "gepa",
      "has_step",
      "gepa-return-candidate",
      "description",
      [
        "s16"
      ]
    ],
    [
      "gepa-budget-check",
      "branches_to",
      "gepa-candidate-selection",
      "description",
      [
        "s16"
      ],
      {
        "workflow": "gepa",
        "condition": "Evaluation budget remains"
      }
    ],
    [
      "gepa-budget-check",
      "branches_to",
      "gepa-return-candidate",
      "description",
      [
        "s16"
      ],
      {
        "workflow": "gepa",
        "condition": "Evaluation budget exhausted"
      }
    ],
    [
      "gepa-candidate-selection",
      "consumes",
      "pareto-candidate-pool",
      "description",
      [
        "r05",
        "s16"
      ]
    ],
    [
      "gepa-candidate-selection",
      "precedes",
      "gepa-candidate-evaluation",
      "description",
      [
        "s16"
      ],
      {
        "workflow": "gepa"
      }
    ],
    [
      "gepa-candidate-evaluation",
      "consumes",
      "gepa-feedback-minibatch",
      "description",
      [
        "s16"
      ]
    ],
    [
      "gepa-reflective-revision",
      "precedes",
      "gepa-compare-parent-child",
      "description",
      [
        "s16"
      ],
      {
        "workflow": "gepa"
      }
    ],
    [
      "gepa-compare-parent-child",
      "consumes",
      "gepa-feedback-minibatch",
      "description",
      [
        "s16"
      ],
      {
        "control": "Score both candidates on the same minibatch."
      }
    ],
    [
      "gepa-compare-parent-child",
      "branches_to",
      "gepa-update-pool",
      "description",
      [
        "s16"
      ],
      {
        "workflow": "gepa",
        "condition": "Child improves mean score on the feedback minibatch"
      }
    ],
    [
      "gepa-compare-parent-child",
      "repeats",
      "gepa-budget-check",
      "description",
      [
        "s16"
      ],
      {
        "workflow": "gepa",
        "condition": "Child fails to improve mean score on the feedback minibatch"
      }
    ],
    [
      "gepa-update-pool",
      "modifies",
      "pareto-candidate-pool",
      "description",
      [
        "r05",
        "s03",
        "s16"
      ],
      {
        "condition": "The improved child enters the pool and is evaluated on the Pareto set.",
        "selection": "Future selection preserves candidates that excel on individual examples."
      }
    ],
    [
      "gepa-update-pool",
      "repeats",
      "gepa-budget-check",
      "description",
      [
        "s16"
      ],
      {
        "workflow": "gepa",
        "condition": "Child added and Pareto-set scores recorded"
      }
    ],
    [
      "gepa-return-candidate",
      "selects",
      "agent-prompt",
      "description",
      [
        "s16"
      ],
      {
        "criterion": "The returned candidate system has the highest average score on the Pareto set."
      }
    ],
    [
      "gepa-bleve-skill-experiment",
      "uses",
      "bleve-test-tasks",
      "reported",
      [
        "r07",
        "s06"
      ]
    ],
    [
      "gepa-bleve-skill-experiment",
      "has_metric",
      "task-resolution-rate",
      "reported",
      [
        "r07",
        "s06"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "The edition category is retained by the existing article index."
    ],
    "r03": [
      "metadata",
      "Source references are retained in the raw note and in linked evidence."
    ],
    "s09": [
      "navigation",
      "Existing topic index link."
    ],
    "s10": [
      "navigation",
      "Existing topic index link."
    ],
    "s11": [
      "navigation",
      "Existing topic index link."
    ],
    "s12": [
      "navigation",
      "Cross-reference to the separately ingested GRPO workshop."
    ],
    "s13": [
      "navigation",
      "Cross-reference to the separately ingested post-training workshop."
    ],
    "s14": [
      "navigation",
      "Cross-reference to the separately ingested skills study."
    ],
    "s15": [
      "metadata",
      "Source URL and related citations remain attached to the source edition."
    ]
  },
  "raw_sha256": "f5e8a4f128181908ef7a250acc7082adebf78e5aa9dff18988b1a9a253bf2031",
  "summary_sha256": "74a4189e48df6edf770704df213636acd27d24def80376f43f52e0ba5d5daddf"
}
-->
