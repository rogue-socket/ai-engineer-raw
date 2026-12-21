---
type: kg-source
kg_id: doordash-self-distillation-grpo-2026
document_key: "careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo"
raw_sha256: 29efca80d1985fb366643b320e98e5dea2b5d85c8d67aa0f7135104ccaf92717
summary_sha256: 2cb0ff6263e6de0f4e81157af469455ee4ee8f5aa114c073cc28f44191080511
source_kind: article
tags: ["kg/source", "source/article", "topic/post-training", "topic/reinforcement-learning", "topic/evaluation"]
source_url: "https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/"
published: "2026-11-02"
---
# Learning New Skills Without Forgetting

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Raw note]] · [[AI Engineer - Structured/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Structured note]]

[Published source](https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/chaitanya-ahuja|Chaitanya Ahuja]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-dd175bba07de
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/sebastian-zuba|Sebastian Zuba]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-8cf2ed131407
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash|DoorDash]] **performs** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] · reported · [[#Evidence r02|r02]] [[#Evidence r03|r03]] ^a-569d91d6147e
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/nemotron-nano-9b|Nemotron Nano 9B]] · reported · [[#Evidence r03|r03]] [[#Evidence r18|r18]] [[#Evidence s01|s01]] ^a-1d3744809835
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · reported · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-a8e7b9118fa2
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **compares** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · reported · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-4ac5ee151fe8
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-sequential-curriculum|DoorDash sequential curriculum]] · reported · [[#Evidence r03|r03]] ^a-975b221e0208
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-benchmarks|DoorDash retention benchmarks]] · reported · benchmark count = 20 · [[#Evidence r03|r03]] [[#Evidence s01|s01]] ^a-3cbd7b2c7065
- [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-distillation|On-policy distillation]] · definition · [[#Evidence r03|r03]] [[#Evidence r05|r05]] ^a-c4718a48d39d
- [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/demonstration-conditioned-teacher|Demonstration-conditioned teacher]] · description · signal = Token-level KL objective; student samples its own answer. · [[#Evidence r05|r05]] ^a-0f82773eb245
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **requires** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · description · [[#Evidence r04|r04]] ^a-625e49ed001e
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/catastrophic-forgetting|Catastrophic forgetting]] · hypothesis · scope = Authors motivate on-policy training with smaller changes to the output distribution. · [[#Evidence r04|r04]] [[#Evidence r14|r14]] ^a-43ec11ab8f11
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-sequential-curriculum|DoorDash sequential curriculum]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-tool-use-stage|Tool-use training stage]] · reported · [[#Evidence r03|r03]] ^a-e99acb041834
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-sequential-curriculum|DoorDash sequential curriculum]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-science-stage|Science training stage]] · reported · [[#Evidence r03|r03]] ^a-201f346ac747
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-sequential-curriculum|DoorDash sequential curriculum]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-logic-stage|Logic training stage]] · reported · [[#Evidence r03|r03]] ^a-77273bbbbf63
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-tool-use-stage|Tool-use training stage]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-science-stage|Science training stage]] · reported · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-sequential-curriculum|DoorDash sequential curriculum]] · [[#Evidence r03|r03]] ^a-5d855efa7eee
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-science-stage|Science training stage]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-logic-stage|Logic training stage]] · reported · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-sequential-curriculum|DoorDash sequential curriculum]] · [[#Evidence r03|r03]] ^a-770e43b89756
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-logic-stage|Logic training stage]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/knights-and-knaves|Knights & Knaves]] · reported · [[#Evidence r03|r03]] [[#Evidence r06|r06]] ^a-218c7966c5bd
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-benchmarks|DoorDash retention benchmarks]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/knowledge-evaluation-theme|Knowledge benchmark theme]] · reported · [[#Evidence r03|r03]] [[#Evidence r08|r08]] ^a-8b2afdc8e59e
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-benchmarks|DoorDash retention benchmarks]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/math-evaluation-theme|Math benchmark theme]] · reported · [[#Evidence r03|r03]] [[#Evidence r07|r07]] ^a-ffa0c8601b19
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-benchmarks|DoorDash retention benchmarks]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/logic-evaluation-theme|Logic benchmark theme]] · reported · [[#Evidence r03|r03]] [[#Evidence r07|r07]] ^a-20e1b0d56303
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-benchmarks|DoorDash retention benchmarks]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-following-evaluation-theme|Instruction-following benchmark theme]] · reported · [[#Evidence r03|r03]] [[#Evidence r07|r07]] ^a-f002f44ccce7
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-benchmarks|DoorDash retention benchmarks]] **contains** [[AI Engineer - Knowledge Graph/Graph/Entities/code-evaluation-theme|Coding benchmark theme]] · reported · [[#Evidence r03|r03]] ^a-bc59869ce7df
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-collapse|Reasoning collapse]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] · reported · condition = Self-distillation arm · [[#Evidence r03|r03]] [[#Evidence r09|r09]] [[#Evidence r10|r10]] [[#Evidence r18|r18]] ^a-04a9d4323454
- [[AI Engineer - Knowledge Graph/Graph/Entities/demonstration-leakage-behavior|Unfounded references to teacher demonstrations]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/cube-sum-trace-probe|DoorDash cube-sum trace probe]] · reported · example = Student abandoned correct derivation for an unseen example's fabricated answer. · [[#Evidence r09|r09]] [[#Evidence r15|r15]] ^a-992d8556ffa3
- [[AI Engineer - Knowledge Graph/Graph/Entities/format-drift|Output format drift]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] · reported · condition = Sequential self-distillation; applying latest dataset's format to unrelated tasks. · [[#Evidence r11|r11]] [[#Evidence r15|r15]] ^a-cc64837e6b18
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · reported · [[#Evidence r12|r12]] [[#Evidence r16|r16]] ^a-37ff7997db70
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **mitigates** [[AI Engineer - Knowledge Graph/Graph/Entities/catastrophic-forgetting|Catastrophic forgetting]] · reported · baseline = Sequential self-distillation on the same three skill datasets. · [[#Evidence r12|r12]] [[#Evidence r16|r16]] ^a-3cf5c031ecc7
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · reported · [[#Evidence r13|r13]] ^a-956e95e6669d
- [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-collapse|Reasoning collapse]] **observed in** [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] · reported · qualifier = Shorter traces correlated with hallucinated demonstration access and premature stopping. · [[#Evidence r13|r13]] ^a-09673a0b8ccc
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 8 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · metric = New tool-use performance change · [[#Evidence r06|r06]] ^a-54031b2801f7
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 33 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · metric = New science performance change · [[#Evidence r06|r06]] ^a-d78b515a7248
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 31.6 % · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/knights-and-knaves|Knights & Knaves]] · [[#Evidence r06|r06]] ^a-3e871e6e2017
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 20 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · metric = New tool-use performance change · [[#Evidence r06|r06]] ^a-83c85e52ede7
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 29 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · metric = New science performance change · [[#Evidence r06|r06]] ^a-f6e6bfd4da4e
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 95.9 % · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/knights-and-knaves|Knights & Knaves]] · [[#Evidence r06|r06]] ^a-5e5f85e3ed7b
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 47.7 % · reported · method = Base checkpoint · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/knights-and-knaves|Knights & Knaves]] · [[#Evidence r06|r06]] ^a-64c31d4b68dc
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** -30 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/logic-evaluation-theme|Logic benchmark theme]] · condition = End of sequential training · [[#Evidence r07|r07]] [[#Evidence r12|r12]] ^a-614a462d907e
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **has value** -4 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/logic-evaluation-theme|Logic benchmark theme]] · condition = After combined training · [[#Evidence r12|r12]] [[#Evidence r16|r16]] ^a-ed25dfbac621
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** -21 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-following-evaluation-theme|Instruction-following benchmark theme]] · condition = End of sequential training · [[#Evidence r07|r07]] [[#Evidence r12|r12]] ^a-d34b98818bb9
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **has value** -6 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-following-evaluation-theme|Instruction-following benchmark theme]] · condition = After combined training · [[#Evidence r12|r12]] [[#Evidence r16|r16]] ^a-6a6d011802a9
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** -15 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/math-evaluation-theme|Math benchmark theme]] · condition = End of sequential training · [[#Evidence r07|r07]] [[#Evidence r12|r12]] ^a-dfea21e5042c
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **has value** -8 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/math-evaluation-theme|Math benchmark theme]] · condition = After combined training · [[#Evidence r12|r12]] [[#Evidence r16|r16]] ^a-6211289b557d
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 0.2 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · measurement = Maximum loss across existing capability themes at any stage · [[#Evidence r07|r07]] [[#Evidence r14|r14]] ^a-27a9e7436e43
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 7 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/math-evaluation-theme|Math benchmark theme]] · measurement = Ending gain · [[#Evidence r07|r07]] [[#Evidence r14|r14]] ^a-614c02a837c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 4 percentage points · reported · theme = [[AI Engineer - Knowledge Graph/Graph/Entities/knowledge-evaluation-theme|Knowledge benchmark theme]] · measurement = Upper bound on theme change under both methods · [[#Evidence r08|r08]] [[#Evidence r15|r15]] ^a-33335fcfd296
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 62.9 % · reported · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/mmlu-pro|MMLU-Pro]] · condition = Base · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · interpretation = Source suggests sensitivity to expected reasoning format. · [[#Evidence r08|r08]] ^a-75c52354e15a
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 54 % · reported · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/mmlu-pro|MMLU-Pro]] · condition = Self-distillation · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · interpretation = Source suggests sensitivity to expected reasoning format. · [[#Evidence r08|r08]] ^a-876f75fedf34
- [[AI Engineer - Knowledge Graph/Graph/Entities/cube-sum-trace-probe|DoorDash cube-sum trace probe]] **has value** 2 correct of 8 · reported · condition = Self-distillation · [[#Evidence r09|r09]] ^a-6bf591aa19e7
- [[AI Engineer - Knowledge Graph/Graph/Entities/cube-sum-trace-probe|DoorDash cube-sum trace probe]] **has value** 8 correct of 8 · reported · condition = Base · [[#Evidence r09|r09]] ^a-4673eaadc735
- [[AI Engineer - Knowledge Graph/Graph/Entities/cube-sum-trace-probe|DoorDash cube-sum trace probe]] **has value** 8 correct of 8 · reported · condition = GRPO · [[#Evidence r09|r09]] ^a-99dbb86747e8
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 896 tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/mean-answer-length|Mean answer length]] · condition = Base · workload = MATH-500, AIME 2024, AIME 2025, and AMC 2023 · [[#Evidence r10|r10]] ^a-340554cb7e85
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 606 tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/mean-answer-length|Mean answer length]] · condition = Self-distillation · workload = MATH-500, AIME 2024, AIME 2025, and AMC 2023 · [[#Evidence r10|r10]] ^a-408b823e81ea
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 1522 tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/mean-answer-length|Mean answer length]] · condition = GRPO · workload = MATH-500, AIME 2024, AIME 2025, and AMC 2023 · [[#Evidence r10|r10]] ^a-7dfe97886003
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 1 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/self-check-rate|Explicit self-check rate]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · condition = Base · [[#Evidence r10|r10]] ^a-d8b6aca177bb
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 4 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/self-check-rate|Explicit self-check rate]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · condition = Self-distillation · [[#Evidence r10|r10]] ^a-f87a9cddf59e
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 22 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/self-check-rate|Explicit self-check rate]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · condition = GRPO · [[#Evidence r10|r10]] ^a-3d50b6bfe432
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** -57 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/bbh-logic|BBH logic benchmark]] · condition = Default format-sensitive grading · [[#Evidence r11|r11]] ^a-6e09abb3b7f4
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** -37 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/bbh-logic|BBH logic benchmark]] · condition = Grading ignoring answer format · [[#Evidence r11|r11]] ^a-63e031d738cf
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** -12 percentage points · reported · method = [[AI Engineer - Knowledge Graph/Graph/Entities/on-policy-self-distillation|On-policy self-distillation]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/ifbench|IFBench]] · condition = End of sequential training · [[#Evidence r11|r11]] ^a-e89511d0a1ed
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **has value** 495 tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/median-reasoning-length|Median reasoning length]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · [[#Evidence r12|r12]] ^a-cd40185e0f67
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-mixed-curriculum|DoorDash mixed curriculum]] **has value** 2 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/self-check-rate|Explicit self-check rate]] · benchmark = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · [[#Evidence r12|r12]] ^a-5de5587d75f9
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 53.6 % · reported · metric = Tool-use accuracy · context = tool use · condition = Earlier baseline · [[#Evidence r13|r13]] ^a-24efabff4dce
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 62.9 % · reported · metric = Tool-use accuracy · context = tool use · condition = After subsequent training · [[#Evidence r13|r13]] ^a-c738701a725b
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 21.9 % · reported · metric = Science accuracy · context = science · condition = Earlier baseline · [[#Evidence r13|r13]] ^a-7b134d2a9102
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 72.2 % · reported · metric = Science accuracy · context = science · condition = After subsequent training · [[#Evidence r13|r13]] ^a-1ded2a34e46b
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 89.3 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · context = [[AI Engineer - Knowledge Graph/Graph/Entities/knights-and-knaves|Knights & Knaves]] · condition = Earlier baseline · [[#Evidence r13|r13]] ^a-5a864d20628e
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 66.4 % · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/task-accuracy|Task accuracy]] · context = [[AI Engineer - Knowledge Graph/Graph/Entities/knights-and-knaves|Knights & Knaves]] · condition = After subsequent training · [[#Evidence r13|r13]] ^a-b320958fa574
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 10092 tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/median-reasoning-length|Median reasoning length]] · context = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · condition = Earlier baseline · [[#Evidence r13|r13]] ^a-00b7e9862dce
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has value** 4768 tokens · reported · metric = [[AI Engineer - Knowledge Graph/Graph/Entities/median-reasoning-length|Median reasoning length]] · context = [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · condition = After subsequent training · [[#Evidence r13|r13]] ^a-3ca7b693b1f5
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has value** 5 × SFT compute or time · reported · condition = Article describes on-policy RL cost relative to SFT in its motivation · lower bound = True · [[#Evidence r04|r04]] ^a-2dba75dd93ab
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has outcome** [[AI Engineer - Knowledge Graph/Graph/Entities/catastrophic-forgetting|Catastrophic forgetting]] · reported · condition = Observed most strongly in the sequential self-distillation arm. · [[#Evidence r03|r03]] [[#Evidence r07|r07]] [[#Evidence r18|r18]] [[#Evidence s01|s01]] ^a-641c4ff86f18
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/aime-2025|AIME 2025]] · reported · [[#Evidence r10|r10]] ^a-e007cd8eb3b1
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bbh-logic|BBH logic benchmark]] · reported · [[#Evidence r11|r11]] ^a-f1336945af4b
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/ifbench|IFBench]] · reported · [[#Evidence r11|r11]] ^a-504d788ba204
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/mmlu-pro|MMLU-Pro]] · reported · [[#Evidence r08|r08]] ^a-e915226d2f01
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/mean-answer-length|Mean answer length]] · reported · [[#Evidence r10|r10]] ^a-443a5ca6cd96
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-thinking-mode|DoorDash thinking-mode comparison]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/median-reasoning-length|Median reasoning length]] · reported · [[#Evidence r13|r13]] ^a-f75735bc0e32
- [[AI Engineer - Knowledge Graph/Graph/Entities/doordash-retention-study|DoorDash continual post-training study]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/self-check-rate|Explicit self-check rate]] · reported · [[#Evidence r10|r10]] ^a-0fb2e05edc2b

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Publication information or citation retained in the source.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-dd175bba07de|a-dd175bba07de]] [[#^a-8cf2ed131407|a-8cf2ed131407]] [[#^a-569d91d6147e|a-569d91d6147e]]
- r03 · Raw 7–7 · High-Level Overview · [[#Evidence r03|evidence]] for [[#^a-dd175bba07de|a-dd175bba07de]] [[#^a-8cf2ed131407|a-8cf2ed131407]] [[#^a-569d91d6147e|a-569d91d6147e]] [[#^a-1d3744809835|a-1d3744809835]] [[#^a-a8e7b9118fa2|a-a8e7b9118fa2]] [[#^a-4ac5ee151fe8|a-4ac5ee151fe8]] [[#^a-975b221e0208|a-975b221e0208]] [[#^a-3cbd7b2c7065|a-3cbd7b2c7065]] [[#^a-c4718a48d39d|a-c4718a48d39d]] [[#^a-e99acb041834|a-e99acb041834]] [[#^a-201f346ac747|a-201f346ac747]] [[#^a-77273bbbbf63|a-77273bbbbf63]] [[#^a-5d855efa7eee|a-5d855efa7eee]] [[#^a-770e43b89756|a-770e43b89756]] [[#^a-218c7966c5bd|a-218c7966c5bd]] [[#^a-8b2afdc8e59e|a-8b2afdc8e59e]] [[#^a-ffa0c8601b19|a-ffa0c8601b19]] [[#^a-20e1b0d56303|a-20e1b0d56303]] [[#^a-f002f44ccce7|a-f002f44ccce7]] [[#^a-bc59869ce7df|a-bc59869ce7df]] [[#^a-04a9d4323454|a-04a9d4323454]] [[#^a-641c4ff86f18|a-641c4ff86f18]]
- r04 · Raw 11–11 · 1. Why This Matters for Production Agents · [[#Evidence r04|evidence]] for [[#^a-625e49ed001e|a-625e49ed001e]] [[#^a-43ec11ab8f11|a-43ec11ab8f11]] [[#^a-2dba75dd93ab|a-2dba75dd93ab]]
- r05 · Raw 13–13 · 1. Why This Matters for Production Agents · [[#Evidence r05|evidence]] for [[#^a-c4718a48d39d|a-c4718a48d39d]] [[#^a-0f82773eb245|a-0f82773eb245]]
- r06 · Raw 18–18 · 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't · [[#Evidence r06|evidence]] for [[#^a-218c7966c5bd|a-218c7966c5bd]] [[#^a-54031b2801f7|a-54031b2801f7]] [[#^a-d78b515a7248|a-d78b515a7248]] [[#^a-3e871e6e2017|a-3e871e6e2017]] [[#^a-83c85e52ede7|a-83c85e52ede7]] [[#^a-f6e6bfd4da4e|a-f6e6bfd4da4e]] [[#^a-5e5f85e3ed7b|a-5e5f85e3ed7b]] [[#^a-64c31d4b68dc|a-64c31d4b68dc]]
- r07 · Raw 20–20 · 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't · [[#Evidence r07|evidence]] for [[#^a-ffa0c8601b19|a-ffa0c8601b19]] [[#^a-20e1b0d56303|a-20e1b0d56303]] [[#^a-f002f44ccce7|a-f002f44ccce7]] [[#^a-614a462d907e|a-614a462d907e]] [[#^a-d34b98818bb9|a-d34b98818bb9]] [[#^a-dfea21e5042c|a-dfea21e5042c]] [[#^a-27a9e7436e43|a-27a9e7436e43]] [[#^a-614c02a837c4|a-614c02a837c4]] [[#^a-641c4ff86f18|a-641c4ff86f18]]
- r08 · Raw 22–22 · 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't · [[#Evidence r08|evidence]] for [[#^a-8b2afdc8e59e|a-8b2afdc8e59e]] [[#^a-33335fcfd296|a-33335fcfd296]] [[#^a-75c52354e15a|a-75c52354e15a]] [[#^a-876f75fedf34|a-876f75fedf34]] [[#^a-e915226d2f01|a-e915226d2f01]]
- r09 · Raw 27–27 · 3. Mechanism: Why Self-Distillation Forgets · [[#Evidence r09|evidence]] for [[#^a-04a9d4323454|a-04a9d4323454]] [[#^a-992d8556ffa3|a-992d8556ffa3]] [[#^a-6bf591aa19e7|a-6bf591aa19e7]] [[#^a-4673eaadc735|a-4673eaadc735]] [[#^a-99dbb86747e8|a-99dbb86747e8]]
- r10 · Raw 29–29 · 3. Mechanism: Why Self-Distillation Forgets · [[#Evidence r10|evidence]] for [[#^a-04a9d4323454|a-04a9d4323454]] [[#^a-340554cb7e85|a-340554cb7e85]] [[#^a-408b823e81ea|a-408b823e81ea]] [[#^a-7dfe97886003|a-7dfe97886003]] [[#^a-d8b6aca177bb|a-d8b6aca177bb]] [[#^a-f87a9cddf59e|a-f87a9cddf59e]] [[#^a-3d50b6bfe432|a-3d50b6bfe432]] [[#^a-e007cd8eb3b1|a-e007cd8eb3b1]] [[#^a-443a5ca6cd96|a-443a5ca6cd96]] [[#^a-0fb2e05edc2b|a-0fb2e05edc2b]]
- r11 · Raw 31–31 · 3. Mechanism: Why Self-Distillation Forgets · [[#Evidence r11|evidence]] for [[#^a-cc64837e6b18|a-cc64837e6b18]] [[#^a-6e09abb3b7f4|a-6e09abb3b7f4]] [[#^a-63e031d738cf|a-63e031d738cf]] [[#^a-e89511d0a1ed|a-e89511d0a1ed]] [[#^a-f1336945af4b|a-f1336945af4b]] [[#^a-504d788ba204|a-504d788ba204]]
- r12 · Raw 33–33 · 3. Mechanism: Why Self-Distillation Forgets · [[#Evidence r12|evidence]] for [[#^a-37ff7997db70|a-37ff7997db70]] [[#^a-3cf5c031ecc7|a-3cf5c031ecc7]] [[#^a-614a462d907e|a-614a462d907e]] [[#^a-ed25dfbac621|a-ed25dfbac621]] [[#^a-d34b98818bb9|a-d34b98818bb9]] [[#^a-6a6d011802a9|a-6a6d011802a9]] [[#^a-dfea21e5042c|a-dfea21e5042c]] [[#^a-6211289b557d|a-6211289b557d]] [[#^a-cd40185e0f67|a-cd40185e0f67]] [[#^a-5de5587d75f9|a-5de5587d75f9]]
- r13 · Raw 35–35 · 3. Mechanism: Why Self-Distillation Forgets · [[#Evidence r13|evidence]] for [[#^a-956e95e6669d|a-956e95e6669d]] [[#^a-09673a0b8ccc|a-09673a0b8ccc]] [[#^a-24efabff4dce|a-24efabff4dce]] [[#^a-c738701a725b|a-c738701a725b]] [[#^a-7b134d2a9102|a-7b134d2a9102]] [[#^a-1ded2a34e46b|a-1ded2a34e46b]] [[#^a-5a864d20628e|a-5a864d20628e]] [[#^a-b320958fa574|a-b320958fa574]] [[#^a-00b7e9862dce|a-00b7e9862dce]] [[#^a-3ca7b693b1f5|a-3ca7b693b1f5]] [[#^a-f75735bc0e32|a-f75735bc0e32]]
- r14 · Raw 40–40 · 4. Conclusions for Post-Training Strategy · [[#Evidence r14|evidence]] for [[#^a-43ec11ab8f11|a-43ec11ab8f11]] [[#^a-27a9e7436e43|a-27a9e7436e43]] [[#^a-614c02a837c4|a-614c02a837c4]]
- r15 · Raw 42–42 · 4. Conclusions for Post-Training Strategy · [[#Evidence r15|evidence]] for [[#^a-992d8556ffa3|a-992d8556ffa3]] [[#^a-cc64837e6b18|a-cc64837e6b18]] [[#^a-33335fcfd296|a-33335fcfd296]]
- r16 · Raw 44–44 · 4. Conclusions for Post-Training Strategy · [[#Evidence r16|evidence]] for [[#^a-37ff7997db70|a-37ff7997db70]] [[#^a-3cf5c031ecc7|a-3cf5c031ecc7]] [[#^a-ed25dfbac621|a-ed25dfbac621]] [[#^a-6a6d011802a9|a-6a6d011802a9]] [[#^a-6211289b557d|a-6211289b557d]]
- r17 · Raw 47–47 · 4. Conclusions for Post-Training Strategy · metadata · Publication information or citation retained in the source.
- r18 · Raw 49–49 · 4. Conclusions for Post-Training Strategy · [[#Evidence r18|evidence]] for [[#^a-1d3744809835|a-1d3744809835]] [[#^a-04a9d4323454|a-04a9d4323454]] [[#^a-641c4ff86f18|a-641c4ff86f18]]
- s01 · Structured 14–14 · Overview · [[#Evidence s01|evidence]] for [[#^a-1d3744809835|a-1d3744809835]] [[#^a-a8e7b9118fa2|a-a8e7b9118fa2]] [[#^a-4ac5ee151fe8|a-4ac5ee151fe8]] [[#^a-3cbd7b2c7065|a-3cbd7b2c7065]] [[#^a-641c4ff86f18|a-641c4ff86f18]]
- s02 · Structured 18–18 · Topics covered · navigation · Section heading or topical index entry.
- s03 · Structured 19–19 · Topics covered · navigation · Section heading or topical index entry.
- s04 · Structured 20–20 · Topics covered · navigation · Section heading or topical index entry.
- s05 · Structured 21–21 · Topics covered · navigation · Section heading or topical index entry.
- s06 · Structured 25–25 · Knowledge graph · navigation · Section heading or topical index entry.

### Evidence r02

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · Opening · lines 3–3

> Here is a detailed breakdown of **Learning new skills without forgetting: Self-Distillation vs GRPO** (`[https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/](https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/)`), written by **Chaitanya Ahuja** and **Sebastian Zuba** (DoorDash AI Research), published on **2026-11-02** on the DoorDash Engineering blog, focusing on post-training methodology, model/harness evaluation, and avoiding catastrophic forgetting in production agents.

### Evidence r03

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · High-Level Overview · lines 7–7

> DoorDash compares **Self-Distillation** (an on-policy distillation method, OPSD and variants) against **GRPO** (reward-based reinforcement learning) as two ways to teach a production model (Nemotron Nano 9B) new skills sequentially—tool-use, then science, then logic puzzles (Knights & Knaves)—while measuring how much each method degrades the model's existing capabilities across 20 benchmarks spanning five themes (instruction following, code, math, logic, knowledge). The headline finding: GRPO learns comparably or better on new tasks and barely forgets anything, while Self-Distillation learns the new skills but suffers severe, compounding forgetting and shows concrete signs of "reasoning collapse."

### Evidence r04

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 1. Why This Matters for Production Agents · lines 11–11

> - **Deployed models keep expanding scope, and each round can't cost existing capability:** New tools, domains, and tasks keep expanding what DoorDash's agents need to cover, and each post-training round has to add capability without degrading what's already live. Supervised/continual fine-tuning (SFT/CPT) tends to come at this cost, while on-policy RL is believed to reduce catastrophic forgetting by making less aggressive changes to the model's output distribution—at the cost of requiring a usable reward signal and 5x+ the compute/training time of SFT (*"Why look at this"*).

### Evidence r05

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 1. Why This Matters for Production Agents · lines 13–13

> - **What Self-Distillation is trying to buy:** It aims to combine learning-from-demonstrations with the retention benefits of on-policy training—the student samples its own response to a question while a teacher copy (which also sees a worked demonstration) guides it via token-level KL divergence minimization, letting the student learn from the demonstration while training on its own outputs (*"Why look at this"*).

### Evidence r06

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't · lines 18–18

> - **Both learn tool-use and science comparably; GRPO wins decisively on logic:** Tool-use rose 8 points (Self-Distillation) vs. 20 (GRPO); science rose 33 vs. 29. On Knights & Knaves, GRPO reached **95.9%** vs. Self-Distillation's **31.6%**, which actually ended *below* the base model's 47.7% (*TL;DR, "Results"*).

### Evidence r07

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't · lines 20–20

> - **Self-Distillation's forgetting compounds across sequential stages:** After training on all three tasks in sequence, self-distilled Nemotron lost 30 points on logic, 21 on instruction following, and 15 on math. GRPO never lost more than a fifth of a point on any theme at any stage, and ended **7 points up** on math (*TL;DR, "Results"*).

### Evidence r08

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 2. The Core Result: GRPO Learns Without Forgetting; Self-Distillation Doesn't · lines 22–22

> - **Knowledge is the outlier that barely moves either way:** Neither method shifted the knowledge theme by more than 4 points; the largest single drop was MMLU-Pro under Self-Distillation (62.9%→54.0%), likely from an expected reasoning chain before the answer (*"Results"*).

### Evidence r09

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 3. Mechanism: Why Self-Distillation Forgets · lines 27–27

> - **The student learns to cite a demonstration it never actually saw:** Self-Distillation's answers explicitly reference "the example response" that only the teacher was shown. A concrete example: solving a cube-sum problem correctly step by step, then abandoning its own correct math to match a fabricated "example" answer of 270 instead of the correct 3159—getting 2/8 samples right versus the base model and GRPO's 8/8 (*TL;DR, "Example Traces"*).

### Evidence r10

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 3. Mechanism: Why Self-Distillation Forgets · lines 29–29

> - **Reasoning collapse, measured directly:** Self-Distillation's math answers shrank by a third on average (896→606 tokens across MATH-500/AIME 2024/AIME 2025/AMC 2023), while GRPO's answers grew to 1,522 tokens on average. GRPO also learns to self-check: the share of AIME 2025 answers containing an explicit self-check rose from 1% to 22%, versus only 4% under Self-Distillation (*TL;DR, "Impact on length of answers and self-checks"*).

### Evidence r11

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 3. Mechanism: Why Self-Distillation Forgets · lines 31–31

> - **Format drift is part of the loss, but not all of it:** A third of Self-Distillation's lost BBH logic questions were actually correct, just in the wrong format—ignoring formatting cuts the loss from 57 points to 37, but it still ends 37 points below base on BBH logic and 12 below on IFBench, while GRPO ends *above* base on both (*"Impact of Formatting and Grading"*).

### Evidence r12

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 3. Mechanism: Why Self-Distillation Forgets · lines 33–33

> - **Training skills together instead of sequentially softens (but doesn't eliminate) the damage:** Shuffling all three datasets into one Self-Distillation run cut logic loss from 30 points to 4, instruction-following from 21 to 6, and math from 15 to 8 — but it doesn't restore the long, self-checking answers (AIME 2025 median stayed at 495 tokens, only 2% self-checked), suggesting sequential training specifically is what drives the worst degradation, not Self-Distillation per se (*"What if the skills are learned together?"*).

### Evidence r13

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 3. Mechanism: Why Self-Distillation Forgets · lines 35–35

> - **Thinking mode doesn't rescue Self-Distillation:** With thinking enabled, the three-stage chain still learns new skills (tool-use 53.6%→62.9%, science 21.9%→72.2%) but median AIME 2025 reasoning length collapses from 10,092 to 4,768 tokens, Knights & Knaves accuracy falls from 89.3% to 66.4% across stages, and shorter answers correlate with the model hallucinating that it already knows the answer from the teacher's demonstration and prematurely stopping its own search (*"Impact of Thinking Mode"*).

### Evidence r14

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 4. Conclusions for Post-Training Strategy · lines 40–40

> - **GRPO stays close to the base model while gaining capability:** It never dropped more than 0.2 points on any theme and gained on math and logic—consistent with on-policy RL making smaller, closer-to-original-distribution updates (*"Conclusions"*).

### Evidence r15

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 4. Conclusions for Post-Training Strategy · lines 42–42

> - **Self-Distillation indexes too strongly on the teacher's demonstration:** It learns to defer to answers it never derived and to copy the most recent dataset's answer format onto unrelated tasks—facts survive (knowledge barely moves), but procedures and output formats do not (*"Conclusions"*).

### Evidence r16

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 4. Conclusions for Post-Training Strategy · lines 44–44

> - **Sequencing matters as much as the method:** Mixing the training data instead of running stages sequentially meaningfully reduced Self-Distillation's forgetting, pointing to curriculum design as a lever independent of the learning algorithm itself (*"Conclusions"*).

### Evidence r18

[[AI Engineer - Raw/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · 4. Conclusions for Post-Training Strategy · lines 49–49

> This article directly covers DoorDash AI Research's controlled benchmark comparing Self-Distillation and GRPO as post-training methods for teaching a production model (Nemotron Nano 9B) new skills sequentially, with concrete evidence (token-length collapse, fabricated-citation failures, format drift) showing GRPO avoids catastrophic forgetting where Self-Distillation suffers it.

### Evidence s01

[[AI Engineer - Structured/Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash|Source note]] · Overview · lines 14–14

> DoorDash compares **Self-Distillation** (an on-policy distillation method, OPSD and variants) against **GRPO** (reward-based reinforcement learning) as two ways to teach a production model (Nemotron Nano 9B) new skills sequentially—tool-use, then science, then logic puzzles (Knights & Knaves)—while measuring how much each method degrades the model's existing capabilities across 20 benchmarks spanning five themes (instruction following, code, math, logic, knowledge). The headline finding: GRPO learns comparably or better on new tasks and barely forgets anything, while Self-Distillation learns the new skills but suffers severe, compounding forgetting and shows concrete signs of "reasoning collapse."

<!-- kg-data
{
  "id": "doordash-self-distillation-grpo-2026",
  "raw": "Learning New Skills Without Forgetting - Self-Distillation vs GRPO — Chaitanya Ahuja, Sebastian Zuba, DoorDash.md",
  "title": "Learning New Skills Without Forgetting",
  "source_kind": "article",
  "url": "https://careersatdoordash.com/blog/learning-new-skills-without-forgetting-self-distillation-vs-grpo/",
  "published": "2026-11-02",
  "entities": {
    "doordash": [
      "DoorDash",
      "organization",
      "Organization reporting the continual post-training comparison."
    ],
    "chaitanya-ahuja": [
      "Chaitanya Ahuja",
      "person",
      "Co-author of the DoorDash post-training comparison."
    ],
    "sebastian-zuba": [
      "Sebastian Zuba",
      "person",
      "Co-author of the DoorDash post-training comparison."
    ],
    "doordash-retention-study": [
      "DoorDash continual post-training study",
      "experiment",
      "Comparison of self-distillation and GRPO on new-task learning and retention in Nemotron Nano 9B."
    ],
    "nemotron-nano-9b": [
      "Nemotron Nano 9B",
      "model",
      "Base model for the reported DoorDash post-training study."
    ],
    "on-policy-self-distillation": [
      "On-policy self-distillation",
      "method",
      "Distillation where a student generates outputs and a demonstration-conditioned copy provides token-level supervision."
    ],
    "demonstration-conditioned-teacher": [
      "Demonstration-conditioned teacher",
      "role",
      "Teacher version receiving a worked example that is unavailable to the student during generation."
    ],
    "doordash-sequential-curriculum": [
      "DoorDash sequential curriculum",
      "process",
      "Learn tool use, science, and Knights & Knaves in sequence."
    ],
    "doordash-tool-use-stage": [
      "Tool-use training stage",
      "step",
      "First stage in the DoorDash sequential curriculum."
    ],
    "doordash-science-stage": [
      "Science training stage",
      "step",
      "Second stage in the DoorDash sequential curriculum."
    ],
    "doordash-logic-stage": [
      "Logic training stage",
      "step",
      "Knights & Knaves training in the third stage."
    ],
    "doordash-mixed-curriculum": [
      "DoorDash mixed curriculum",
      "experiment",
      "Self-distillation with the three training datasets interleaved in a single run."
    ],
    "doordash-thinking-mode": [
      "DoorDash thinking-mode comparison",
      "experiment",
      "Sequential self-distillation with model thinking mode enabled."
    ],
    "catastrophic-forgetting": [
      "Catastrophic forgetting",
      "problem",
      "Loss of previously learned performance following training on new tasks."
    ],
    "doordash-retention-benchmarks": [
      "DoorDash retention benchmarks",
      "benchmark",
      "Twenty benchmarks across instruction following, code, math, logic, and knowledge."
    ],
    "knights-and-knaves": [
      "Knights & Knaves",
      "benchmark",
      "The logic puzzle task used for new-skill learning in the third training stage."
    ],
    "knowledge-evaluation-theme": [
      "Knowledge benchmark theme",
      "concept",
      "Evaluations grouped as knowledge recall in the DoorDash study."
    ],
    "math-evaluation-theme": [
      "Math benchmark theme",
      "concept",
      "Evaluations grouped as mathematics in the DoorDash study."
    ],
    "logic-evaluation-theme": [
      "Logic benchmark theme",
      "concept",
      "Evaluations grouped as logic in the DoorDash study."
    ],
    "instruction-following-evaluation-theme": [
      "Instruction-following benchmark theme",
      "concept",
      "Evaluations grouped as following instructions in the DoorDash study."
    ],
    "code-evaluation-theme": [
      "Coding benchmark theme",
      "concept",
      "Evaluations grouped as code in the DoorDash study."
    ],
    "reasoning-collapse": [
      "Reasoning collapse",
      "problem",
      "Shortening or premature abandonment of reasoning observed in some self-distilled answers."
    ],
    "demonstration-leakage-behavior": [
      "Unfounded references to teacher demonstrations",
      "problem",
      "A student refers to a teacher-only demonstration or imitates its answer without seeing it."
    ],
    "format-drift": [
      "Output format drift",
      "problem",
      "Applying learned answer formatting to unrelated tasks whose grading expects a different format."
    ],
    "mmlu-pro": [
      "MMLU-Pro",
      "benchmark",
      "Knowledge benchmark named in the DoorDash retention study."
    ],
    "bbh-logic": [
      "BBH logic benchmark",
      "benchmark",
      "Logic evaluation used to test effects of formatting versus answer substance."
    ],
    "ifbench": [
      "IFBench",
      "benchmark",
      "Instruction-following benchmark reported in the format analysis."
    ],
    "aime-2025": [
      "AIME 2025",
      "benchmark",
      "A mathematics benchmark used to measure answers and reasoning traces."
    ],
    "self-check-rate": [
      "Explicit self-check rate",
      "metric",
      "Share of generated answers containing an explicit verification of their own solution."
    ],
    "mean-answer-length": [
      "Mean answer length",
      "metric",
      "Arithmetic average number of output tokens over a workload."
    ],
    "median-reasoning-length": [
      "Median reasoning length",
      "metric",
      "Median number of reasoning tokens over a stated evaluation workload."
    ],
    "cube-sum-trace-probe": [
      "DoorDash cube-sum trace probe",
      "experiment",
      "Worked example compared across base, GRPO, and self-distilled model samples."
    ]
  },
  "claims": [
    [
      "doordash-retention-study",
      "reported_by",
      "chaitanya-ahuja",
      "reported",
      [
        "r02",
        "r03"
      ]
    ],
    [
      "doordash-retention-study",
      "reported_by",
      "sebastian-zuba",
      "reported",
      [
        "r02",
        "r03"
      ]
    ],
    [
      "doordash",
      "performs",
      "doordash-retention-study",
      "reported",
      [
        "r02",
        "r03"
      ]
    ],
    [
      "doordash-retention-study",
      "uses",
      "nemotron-nano-9b",
      "reported",
      [
        "r03",
        "r18",
        "s01"
      ]
    ],
    [
      "doordash-retention-study",
      "compares",
      "on-policy-self-distillation",
      "reported",
      [
        "r03",
        "s01"
      ]
    ],
    [
      "doordash-retention-study",
      "compares",
      "grpo",
      "reported",
      [
        "r03",
        "s01"
      ]
    ],
    [
      "doordash-retention-study",
      "uses",
      "doordash-sequential-curriculum",
      "reported",
      [
        "r03"
      ]
    ],
    [
      "doordash-retention-study",
      "uses",
      "doordash-retention-benchmarks",
      "reported",
      [
        "r03",
        "s01"
      ],
      {
        "benchmark_count": 20
      }
    ],
    [
      "on-policy-self-distillation",
      "subtype_of",
      "on-policy-distillation",
      "definition",
      [
        "r03",
        "r05"
      ]
    ],
    [
      "on-policy-self-distillation",
      "uses",
      "demonstration-conditioned-teacher",
      "description",
      [
        "r05"
      ],
      {
        "signal": "Token-level KL objective; student samples its own answer."
      }
    ],
    [
      "reinforcement-learning",
      "requires",
      "training-reward",
      "description",
      [
        "r04"
      ]
    ],
    [
      "reinforcement-learning",
      "mitigates",
      "catastrophic-forgetting",
      "hypothesis",
      [
        "r04",
        "r14"
      ],
      {
        "scope": "Authors motivate on-policy training with smaller changes to the output distribution."
      }
    ],
    [
      "doordash-sequential-curriculum",
      "has_step",
      "doordash-tool-use-stage",
      "reported",
      [
        "r03"
      ]
    ],
    [
      "doordash-sequential-curriculum",
      "has_step",
      "doordash-science-stage",
      "reported",
      [
        "r03"
      ]
    ],
    [
      "doordash-sequential-curriculum",
      "has_step",
      "doordash-logic-stage",
      "reported",
      [
        "r03"
      ]
    ],
    [
      "doordash-tool-use-stage",
      "precedes",
      "doordash-science-stage",
      "reported",
      [
        "r03"
      ],
      {
        "workflow": "doordash-sequential-curriculum"
      }
    ],
    [
      "doordash-science-stage",
      "precedes",
      "doordash-logic-stage",
      "reported",
      [
        "r03"
      ],
      {
        "workflow": "doordash-sequential-curriculum"
      }
    ],
    [
      "doordash-logic-stage",
      "uses",
      "knights-and-knaves",
      "reported",
      [
        "r03",
        "r06"
      ]
    ],
    [
      "doordash-retention-benchmarks",
      "contains",
      "knowledge-evaluation-theme",
      "reported",
      [
        "r03",
        "r08"
      ]
    ],
    [
      "doordash-retention-benchmarks",
      "contains",
      "math-evaluation-theme",
      "reported",
      [
        "r03",
        "r07"
      ]
    ],
    [
      "doordash-retention-benchmarks",
      "contains",
      "logic-evaluation-theme",
      "reported",
      [
        "r03",
        "r07"
      ]
    ],
    [
      "doordash-retention-benchmarks",
      "contains",
      "instruction-following-evaluation-theme",
      "reported",
      [
        "r03",
        "r07"
      ]
    ],
    [
      "doordash-retention-benchmarks",
      "contains",
      "code-evaluation-theme",
      "reported",
      [
        "r03"
      ]
    ],
    [
      "reasoning-collapse",
      "observed_in",
      "doordash-retention-study",
      "reported",
      [
        "r03",
        "r09",
        "r10",
        "r18"
      ],
      {
        "condition": "Self-distillation arm"
      }
    ],
    [
      "demonstration-leakage-behavior",
      "observed_in",
      "cube-sum-trace-probe",
      "reported",
      [
        "r09",
        "r15"
      ],
      {
        "example": "Student abandoned correct derivation for an unseen example's fabricated answer."
      }
    ],
    [
      "format-drift",
      "observed_in",
      "doordash-retention-study",
      "reported",
      [
        "r11",
        "r15"
      ],
      {
        "condition": "Sequential self-distillation; applying latest dataset's format to unrelated tasks."
      }
    ],
    [
      "doordash-mixed-curriculum",
      "applies",
      "on-policy-self-distillation",
      "reported",
      [
        "r12",
        "r16"
      ]
    ],
    [
      "doordash-mixed-curriculum",
      "mitigates",
      "catastrophic-forgetting",
      "reported",
      [
        "r12",
        "r16"
      ],
      {
        "baseline": "Sequential self-distillation on the same three skill datasets."
      }
    ],
    [
      "doordash-thinking-mode",
      "applies",
      "on-policy-self-distillation",
      "reported",
      [
        "r13"
      ]
    ],
    [
      "reasoning-collapse",
      "observed_in",
      "doordash-thinking-mode",
      "reported",
      [
        "r13"
      ],
      {
        "qualifier": "Shorter traces correlated with hallucinated demonstration access and premature stopping."
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 8,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "method": "on-policy-self-distillation",
        "metric": "New tool-use performance change"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 33,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "method": "on-policy-self-distillation",
        "metric": "New science performance change"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 31.6,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r06"
      ],
      {
        "method": "on-policy-self-distillation",
        "metric": "task-accuracy",
        "benchmark": "knights-and-knaves"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 20,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "method": "grpo",
        "metric": "New tool-use performance change"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 29,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r06"
      ],
      {
        "method": "grpo",
        "metric": "New science performance change"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 95.9,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r06"
      ],
      {
        "method": "grpo",
        "metric": "task-accuracy",
        "benchmark": "knights-and-knaves"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 47.7,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r06"
      ],
      {
        "method": "Base checkpoint",
        "metric": "task-accuracy",
        "benchmark": "knights-and-knaves"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": -30,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r07",
        "r12"
      ],
      {
        "method": "on-policy-self-distillation",
        "theme": "logic-evaluation-theme",
        "condition": "End of sequential training"
      }
    ],
    [
      "doordash-mixed-curriculum",
      "has_value",
      {
        "value": -4,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r12",
        "r16"
      ],
      {
        "method": "on-policy-self-distillation",
        "theme": "logic-evaluation-theme",
        "condition": "After combined training"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": -21,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r07",
        "r12"
      ],
      {
        "method": "on-policy-self-distillation",
        "theme": "instruction-following-evaluation-theme",
        "condition": "End of sequential training"
      }
    ],
    [
      "doordash-mixed-curriculum",
      "has_value",
      {
        "value": -6,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r12",
        "r16"
      ],
      {
        "method": "on-policy-self-distillation",
        "theme": "instruction-following-evaluation-theme",
        "condition": "After combined training"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": -15,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r07",
        "r12"
      ],
      {
        "method": "on-policy-self-distillation",
        "theme": "math-evaluation-theme",
        "condition": "End of sequential training"
      }
    ],
    [
      "doordash-mixed-curriculum",
      "has_value",
      {
        "value": -8,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r12",
        "r16"
      ],
      {
        "method": "on-policy-self-distillation",
        "theme": "math-evaluation-theme",
        "condition": "After combined training"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 0.2,
        "unit": "percentage points",
        "datatype": "decimal"
      },
      "reported",
      [
        "r07",
        "r14"
      ],
      {
        "method": "grpo",
        "measurement": "Maximum loss across existing capability themes at any stage"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 7,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r07",
        "r14"
      ],
      {
        "method": "grpo",
        "theme": "math-evaluation-theme",
        "measurement": "Ending gain"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 4,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r08",
        "r15"
      ],
      {
        "theme": "knowledge-evaluation-theme",
        "measurement": "Upper bound on theme change under both methods"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 62.9,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r08"
      ],
      {
        "benchmark": "mmlu-pro",
        "condition": "Base",
        "metric": "task-accuracy",
        "interpretation": "Source suggests sensitivity to expected reasoning format."
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 54,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r08"
      ],
      {
        "benchmark": "mmlu-pro",
        "condition": "Self-distillation",
        "metric": "task-accuracy",
        "interpretation": "Source suggests sensitivity to expected reasoning format."
      }
    ],
    [
      "cube-sum-trace-probe",
      "has_value",
      {
        "value": 2,
        "unit": "correct of 8",
        "datatype": "integer"
      },
      "reported",
      [
        "r09"
      ],
      {
        "condition": "Self-distillation"
      }
    ],
    [
      "cube-sum-trace-probe",
      "has_value",
      {
        "value": 8,
        "unit": "correct of 8",
        "datatype": "integer"
      },
      "reported",
      [
        "r09"
      ],
      {
        "condition": "Base"
      }
    ],
    [
      "cube-sum-trace-probe",
      "has_value",
      {
        "value": 8,
        "unit": "correct of 8",
        "datatype": "integer"
      },
      "reported",
      [
        "r09"
      ],
      {
        "condition": "GRPO"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 896,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "mean-answer-length",
        "condition": "Base",
        "workload": "MATH-500, AIME 2024, AIME 2025, and AMC 2023"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 606,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "mean-answer-length",
        "condition": "Self-distillation",
        "workload": "MATH-500, AIME 2024, AIME 2025, and AMC 2023"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 1522,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "mean-answer-length",
        "condition": "GRPO",
        "workload": "MATH-500, AIME 2024, AIME 2025, and AMC 2023"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 1,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "self-check-rate",
        "benchmark": "aime-2025",
        "condition": "Base"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 4,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "self-check-rate",
        "benchmark": "aime-2025",
        "condition": "Self-distillation"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 22,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r10"
      ],
      {
        "metric": "self-check-rate",
        "benchmark": "aime-2025",
        "condition": "GRPO"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": -57,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "method": "on-policy-self-distillation",
        "benchmark": "bbh-logic",
        "condition": "Default format-sensitive grading"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": -37,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "method": "on-policy-self-distillation",
        "benchmark": "bbh-logic",
        "condition": "Grading ignoring answer format"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": -12,
        "unit": "percentage points",
        "datatype": "integer"
      },
      "reported",
      [
        "r11"
      ],
      {
        "method": "on-policy-self-distillation",
        "benchmark": "ifbench",
        "condition": "End of sequential training"
      }
    ],
    [
      "doordash-mixed-curriculum",
      "has_value",
      {
        "value": 495,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "median-reasoning-length",
        "benchmark": "aime-2025"
      }
    ],
    [
      "doordash-mixed-curriculum",
      "has_value",
      {
        "value": 2,
        "unit": "%",
        "datatype": "integer"
      },
      "reported",
      [
        "r12"
      ],
      {
        "metric": "self-check-rate",
        "benchmark": "aime-2025"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 53.6,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "Tool-use accuracy",
        "context": "tool use",
        "condition": "Earlier baseline"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 62.9,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "Tool-use accuracy",
        "context": "tool use",
        "condition": "After subsequent training"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 21.9,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "Science accuracy",
        "context": "science",
        "condition": "Earlier baseline"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 72.2,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "Science accuracy",
        "context": "science",
        "condition": "After subsequent training"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 89.3,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "task-accuracy",
        "context": "knights-and-knaves",
        "condition": "Earlier baseline"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 66.4,
        "unit": "%",
        "datatype": "decimal"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "task-accuracy",
        "context": "knights-and-knaves",
        "condition": "After subsequent training"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 10092,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "median-reasoning-length",
        "context": "aime-2025",
        "condition": "Earlier baseline"
      }
    ],
    [
      "doordash-thinking-mode",
      "has_value",
      {
        "value": 4768,
        "unit": "tokens",
        "datatype": "integer"
      },
      "reported",
      [
        "r13"
      ],
      {
        "metric": "median-reasoning-length",
        "context": "aime-2025",
        "condition": "After subsequent training"
      }
    ],
    [
      "doordash-retention-study",
      "has_value",
      {
        "value": 5,
        "unit": "× SFT compute or time",
        "datatype": "integer"
      },
      "reported",
      [
        "r04"
      ],
      {
        "condition": "Article describes on-policy RL cost relative to SFT in its motivation",
        "lower_bound": true
      }
    ],
    [
      "doordash-retention-study",
      "has_outcome",
      "catastrophic-forgetting",
      "reported",
      [
        "r03",
        "r07",
        "r18",
        "s01"
      ],
      {
        "condition": "Observed most strongly in the sequential self-distillation arm."
      }
    ],
    [
      "doordash-retention-study",
      "uses",
      "aime-2025",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "doordash-retention-study",
      "uses",
      "bbh-logic",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "doordash-retention-study",
      "uses",
      "ifbench",
      "reported",
      [
        "r11"
      ]
    ],
    [
      "doordash-retention-study",
      "uses",
      "mmlu-pro",
      "reported",
      [
        "r08"
      ]
    ],
    [
      "doordash-retention-study",
      "has_metric",
      "mean-answer-length",
      "reported",
      [
        "r10"
      ]
    ],
    [
      "doordash-thinking-mode",
      "has_metric",
      "median-reasoning-length",
      "reported",
      [
        "r13"
      ]
    ],
    [
      "doordash-retention-study",
      "has_metric",
      "self-check-rate",
      "reported",
      [
        "r10"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Publication information or citation retained in the source."
    ],
    "r17": [
      "metadata",
      "Publication information or citation retained in the source."
    ],
    "s02": [
      "navigation",
      "Section heading or topical index entry."
    ],
    "s03": [
      "navigation",
      "Section heading or topical index entry."
    ],
    "s04": [
      "navigation",
      "Section heading or topical index entry."
    ],
    "s05": [
      "navigation",
      "Section heading or topical index entry."
    ],
    "s06": [
      "navigation",
      "Section heading or topical index entry."
    ]
  },
  "raw_sha256": "29efca80d1985fb366643b320e98e5dea2b5d85c8d67aa0f7135104ccaf92717",
  "summary_sha256": "2cb0ff6263e6de0f4e81157af469455ee4ee8f5aa114c073cc28f44191080511"
}
-->
