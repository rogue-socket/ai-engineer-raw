---
type: kg-source
kg_id: han-rl-kernels-quantization-2025
document_key: "youtube:OkEGJ5G3foU"
raw_sha256: 12b3c492985a8775ae15807cd527118637d3db4d7cebd1b1d3b213aa45f8c602
summary_sha256: 25b00211d6dcd0bff3f0f847fa8121c4d8c1f73a5fb013133ea6678f08bb5e89
source_kind: workshop
tags: ["kg/source", "source/workshop", "topic/reinforcement-learning", "topic/post-training", "topic/model-serving"]
source_url: "https://www.youtube.com/watch?v=OkEGJ5G3foU"
published: "2025-07-19"
---
# Reinforcement Learning, Kernels, Reasoning, Quantization & Agents

[[AI Engineer - Raw/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Raw note]] · [[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Structured note]]

[Published source](https://www.youtube.com/watch?v=OkEGJ5G3foU)

## Assertions

- [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] **depends on** [[AI Engineer - Knowledge Graph/Graph/Entities/pretraining|Pretraining]] · description · [[#Evidence r04|r04]] ^a-a2452b1d655a
- [[AI Engineer - Knowledge Graph/Graph/Entities/mid-training|Mid-training]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · role = Intermediate stage distinct from later preference or reinforcement learning. · [[#Evidence r04|r04]] ^a-2bfd291cd337
- [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/instruction-tuned-checkpoint|Instruction-tuned checkpoint]] · description · [[#Evidence r04|r04]] [[#Evidence s06|s06]] ^a-3920a12994d8
- [[AI Engineer - Knowledge Graph/Graph/Entities/preference-optimization|Preference optimization]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/lifecycle-model-post-training|Model post-training]] · description · [[#Evidence r04|r04]] ^a-7212977fce2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/reinforce|REINFORCE]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · definition · signal = Multiply the log-probability gradient of a sampled action by the return. · [[#Evidence r05|r05]] [[#Evidence s01|s01]] ^a-848ec448b2d5
- [[AI Engineer - Knowledge Graph/Graph/Entities/ppo|Proximal Policy Optimization]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · definition · mechanism = Clip the objective using a likelihood ratio against the rollout policy. · [[#Evidence r05|r05]] ^a-6c5aa8c976d1
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **subtype of** [[AI Engineer - Knowledge Graph/Graph/Entities/reinforcement-learning|Reinforcement learning]] · definition · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-2d2996f187c7
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-sampling|Sample responses for GRPO]] · description · [[#Evidence r05|r05]] ^a-fa93a23dc151
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] · description · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-dc81e0d53c82
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] **has step** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-relative-advantage|Estimate relative advantage]] · description · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-096b21942fc4
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-sampling|Sample responses for GRPO]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/grouped-rollouts|Grouped rollouts]] · description · [[#Evidence r05|r05]] ^a-38f8796fef2e
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-sampling|Sample responses for GRPO]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · [[#Evidence r05|r05]] ^a-9ccdafff0f6a
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] **invokes** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] · description · [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-d098566147c5
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/verifiable-reward-function|Verifiable reward function]] · description · scope = RL with verifiable rewards; some tasks use learned judges. · [[#Evidence r06|r06]] [[#Evidence s02|s02]] ^a-f6a0bba973b5
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-response-scoring|Score GRPO samples]] **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-relative-advantage|Estimate relative advantage]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · [[#Evidence r05|r05]] ^a-6b5286ff7344
- [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-relative-advantage|Estimate relative advantage]] **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/reward-derived-advantage|Reward-derived advantage]] · description · rule = Subtract group mean reward and scale by its spread in the illustrated variant. · failure = Equal rewards provide little relative signal. · baseline = Group statistics in place of a separately trained value model. · [[#Evidence r04|r04]] [[#Evidence r05|r05]] [[#Evidence s02|s02]] ^a-021189e0c6c3
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiable-reward-function|Verifiable reward function]] **scores** [[AI Engineer - Knowledge Graph/Graph/Entities/answer-correctness|Answer correctness]] · description · [[#Evidence r06|r06]] [[#Evidence s03|s03]] ^a-cac0d78d375a
- [[AI Engineer - Knowledge Graph/Graph/Entities/verifiable-reward-function|Verifiable reward function]] **scores** [[AI Engineer - Knowledge Graph/Graph/Entities/output-format-conformance|Output format conformance]] · description · scope = Separate, lower-weight component in the math example. · [[#Evidence r06|r06]] [[#Evidence s03|s03]] [[#Evidence s06|s06]] ^a-91a646e4ee64
- [[AI Engineer - Knowledge Graph/Graph/Entities/partial-credit|Partial credit]] **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo-relative-advantage|Estimate relative advantage]] · description · mechanism = Establish signal on partially successful outputs early in a run. · [[#Evidence r06|r06]] ^a-671349b7e703
- [[AI Engineer - Knowledge Graph/Graph/Entities/answer-correctness|Answer correctness]] **validates** [[AI Engineer - Knowledge Graph/Graph/Entities/reasoning-trace-quality|Reasoning trace quality]] · description · polarity = negative · scope = A correct final answer alone does not establish validity of intermediate reasoning. · [[#Evidence s03|s03]] ^a-1dadff0a54ba
- [[AI Engineer - Knowledge Graph/Graph/Entities/held-out-evaluation|Held-out evaluation]] **scores** [[AI Engineer - Knowledge Graph/Graph/Entities/answer-correctness|Answer correctness]] · recommendation · [[#Evidence s03|s03]] [[#Evidence s07|s07]] ^a-12f9e2796306
- [[AI Engineer - Knowledge Graph/Graph/Entities/han-qwen3-math-run|Han’s Qwen3 mathematics run]] **reported by** [[AI Engineer - Knowledge Graph/Graph/Entities/daniel-han|Daniel Han]] · reported · [[#Evidence r02|r02]] [[#Evidence r07|r07]] [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-b7d5c6c3d4b8
- [[AI Engineer - Knowledge Graph/Graph/Entities/han-qwen3-math-run|Han’s Qwen3 mathematics run]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/supervised-fine-tuning|Supervised fine-tuning]] · reported · role = Prime response formatting before RL. · [[#Evidence r07|r07]] [[#Evidence s06|s06]] ^a-cc0f4287f926
- [[AI Engineer - Knowledge Graph/Graph/Entities/han-qwen3-math-run|Han’s Qwen3 mathematics run]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · reported · [[#Evidence r07|r07]] [[#Evidence s01|s01]] [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-f52dd198816f
- [[AI Engineer - Knowledge Graph/Graph/Entities/han-qwen3-math-run|Han’s Qwen3 mathematics run]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/lora|Low-rank adaptation]] · reported · role = Limit trainable parameters. · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-3e5d67b5c8a2
- [[AI Engineer - Knowledge Graph/Graph/Entities/han-qwen3-math-run|Han’s Qwen3 mathematics run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/unsloth-training-library|Unsloth training library]] · reported · [[#Evidence r07|r07]] ^a-cb7963c8470b
- [[AI Engineer - Knowledge Graph/Graph/Entities/han-qwen3-math-run|Han’s Qwen3 mathematics run]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/vllm|vLLM]] · reported · [[#Evidence r07|r07]] ^a-0559cf53ae98
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-count|Rollout count]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/generation-memory|Generation memory use]] · description · tradeoff = More alternatives, higher generation cost; inspect reward spread first. · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-b5b4e74d7b9e
- [[AI Engineer - Knowledge Graph/Graph/Entities/rollout-length|Rollout length]] **contributes to** [[AI Engineer - Knowledge Graph/Graph/Entities/generation-memory|Generation memory use]] · description · other factors = Concurrency and weight sharing. · [[#Evidence r07|r07]] [[#Evidence s04|s04]] ^a-d0b018e7090e
- [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1-1-58-gguf|Unsloth DeepSeek-R1 1.58-bit GGUF]] **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/mixed-precision-quantization|Mixed-precision quantization]] · reported · bit label = 1.58-bit mixed-precision variant, sensitive tensors retained at higher precision · [[#Evidence r08|r08]] [[#Evidence s06|s06]] [[#Evidence s08|s08]] ^a-9d2911d755c4
- [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1-1-58-gguf|Unsloth DeepSeek-R1 1.58-bit GGUF]] **implements** [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1|DeepSeek-R1]] · description · relationship = Quantized checkpoint artifact · [[#Evidence r08|r08]] [[#Evidence s08|s08]] ^a-04a91005f16e
- [[AI Engineer - Knowledge Graph/Graph/Entities/mixed-precision-quantization|Mixed-precision quantization]] **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/quantization-error|Quantization error]] · recommendation · inputs = Weight or activation error helps identify precision-sensitive tensors. · [[#Evidence r08|r08]] [[#Evidence s05|s05]] ^a-322615697dfd
- [[AI Engineer - Knowledge Graph/Graph/Entities/held-out-evaluation|Held-out evaluation]] **evaluates** [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1-1-58-gguf|Unsloth DeepSeek-R1 1.58-bit GGUF]] · recommendation · comparison = Benchmark the exact artifact against a higher-precision checkpoint on the same workloads. · [[#Evidence s05|s05]] [[#Evidence s07|s07]] [[#Evidence s08|s08]] ^a-808cda981b5c
- [[AI Engineer - Knowledge Graph/Graph/Entities/torch-compile|torch.compile]] **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/compile-performance|Compiler performance]] · description · condition = Performance depends on model, workload, configuration, and runtime. · [[#Evidence r08|r08]] [[#Evidence s08|s08]] ^a-c7ca406afd8e
- [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1-1-58-gguf|Unsloth DeepSeek-R1 1.58-bit GGUF]] **has value** 131 GB · reported · measurement = Published artifact size · scope = Size distinct from required runtime memory and benchmark accuracy · [[#Evidence r08|r08]] [[#Evidence s08|s08]] ^a-d796eaa8395a
- [[AI Engineer - Knowledge Graph/Graph/Entities/unsloth|Unsloth]] **publishes** [[AI Engineer - Knowledge Graph/Graph/Entities/deepseek-r1-1-58-gguf|Unsloth DeepSeek-R1 1.58-bit GGUF]] · reported · [[#Evidence r08|r08]] ^a-64415e9d7728

## Coverage

- r01 · Raw 1–1 · Opening · metadata · Source references or classification retained in the note.
- r02 · Raw 3–3 · Opening · [[#Evidence r02|evidence]] for [[#^a-b7d5c6c3d4b8|a-b7d5c6c3d4b8]]
- r03 · Raw 5–5 · Opening · metadata · Workshop references, documentation, and model card retained in the source.
- r04 · Raw 9–9 · 1. Prepare a model that can earn a reward · [[#Evidence r04|evidence]] for [[#^a-a2452b1d655a|a-a2452b1d655a]] [[#^a-2bfd291cd337|a-2bfd291cd337]] [[#^a-3920a12994d8|a-3920a12994d8]] [[#^a-7212977fce2e|a-7212977fce2e]] [[#^a-021189e0c6c3|a-021189e0c6c3]]
- r05 · Raw 13–13 · 2. Follow the policy-gradient progression · [[#Evidence r05|evidence]] for [[#^a-848ec448b2d5|a-848ec448b2d5]] [[#^a-6c5aa8c976d1|a-6c5aa8c976d1]] [[#^a-2d2996f187c7|a-2d2996f187c7]] [[#^a-fa93a23dc151|a-fa93a23dc151]] [[#^a-dc81e0d53c82|a-dc81e0d53c82]] [[#^a-096b21942fc4|a-096b21942fc4]] [[#^a-38f8796fef2e|a-38f8796fef2e]] [[#^a-9ccdafff0f6a|a-9ccdafff0f6a]] [[#^a-d098566147c5|a-d098566147c5]] [[#^a-6b5286ff7344|a-6b5286ff7344]] [[#^a-021189e0c6c3|a-021189e0c6c3]]
- r06 · Raw 17–17 · 3. Inspect reward components separately · [[#Evidence r06|evidence]] for [[#^a-f6a0bba973b5|a-f6a0bba973b5]] [[#^a-cac0d78d375a|a-cac0d78d375a]] [[#^a-91a646e4ee64|a-91a646e4ee64]] [[#^a-671349b7e703|a-671349b7e703]]
- r07 · Raw 21–21 · 4. Account for rollout costs · [[#Evidence r07|evidence]] for [[#^a-b7d5c6c3d4b8|a-b7d5c6c3d4b8]] [[#^a-cc0f4287f926|a-cc0f4287f926]] [[#^a-f52dd198816f|a-f52dd198816f]] [[#^a-3e5d67b5c8a2|a-3e5d67b5c8a2]] [[#^a-cb7963c8470b|a-cb7963c8470b]] [[#^a-0559cf53ae98|a-0559cf53ae98]] [[#^a-b5b4e74d7b9e|a-b5b4e74d7b9e]] [[#^a-d0b018e7090e|a-d0b018e7090e]]
- r08 · Raw 25–25 · 5. Preserve precision where it matters · [[#Evidence r08|evidence]] for [[#^a-9d2911d755c4|a-9d2911d755c4]] [[#^a-04a91005f16e|a-04a91005f16e]] [[#^a-322615697dfd|a-322615697dfd]] [[#^a-c7ca406afd8e|a-c7ca406afd8e]] [[#^a-d796eaa8395a|a-d796eaa8395a]] [[#^a-64415e9d7728|a-64415e9d7728]]
- s01 · Structured 22–22 · Overview · [[#Evidence s01|evidence]] for [[#^a-848ec448b2d5|a-848ec448b2d5]] [[#^a-f52dd198816f|a-f52dd198816f]]
- s02 · Structured 26–26 · Key concepts and mechanisms · [[#Evidence s02|evidence]] for [[#^a-2d2996f187c7|a-2d2996f187c7]] [[#^a-dc81e0d53c82|a-dc81e0d53c82]] [[#^a-096b21942fc4|a-096b21942fc4]] [[#^a-d098566147c5|a-d098566147c5]] [[#^a-f6a0bba973b5|a-f6a0bba973b5]] [[#^a-021189e0c6c3|a-021189e0c6c3]]
- s03 · Structured 27–27 · Key concepts and mechanisms · [[#Evidence s03|evidence]] for [[#^a-cac0d78d375a|a-cac0d78d375a]] [[#^a-91a646e4ee64|a-91a646e4ee64]] [[#^a-1dadff0a54ba|a-1dadff0a54ba]] [[#^a-12f9e2796306|a-12f9e2796306]]
- s04 · Structured 28–28 · Key concepts and mechanisms · [[#Evidence s04|evidence]] for [[#^a-3e5d67b5c8a2|a-3e5d67b5c8a2]] [[#^a-b5b4e74d7b9e|a-b5b4e74d7b9e]] [[#^a-d0b018e7090e|a-d0b018e7090e]]
- s05 · Structured 29–29 · Key concepts and mechanisms · [[#Evidence s05|evidence]] for [[#^a-322615697dfd|a-322615697dfd]] [[#^a-808cda981b5c|a-808cda981b5c]]
- s06 · Structured 33–33 · Evidence and examples · [[#Evidence s06|evidence]] for [[#^a-3920a12994d8|a-3920a12994d8]] [[#^a-91a646e4ee64|a-91a646e4ee64]] [[#^a-b7d5c6c3d4b8|a-b7d5c6c3d4b8]] [[#^a-cc0f4287f926|a-cc0f4287f926]] [[#^a-f52dd198816f|a-f52dd198816f]] [[#^a-9d2911d755c4|a-9d2911d755c4]]
- s07 · Structured 37–37 · Practical implications · [[#Evidence s07|evidence]] for [[#^a-12f9e2796306|a-12f9e2796306]] [[#^a-808cda981b5c|a-808cda981b5c]]
- s08 · Structured 41–41 · Evidence limits · [[#Evidence s08|evidence]] for [[#^a-b7d5c6c3d4b8|a-b7d5c6c3d4b8]] [[#^a-f52dd198816f|a-f52dd198816f]] [[#^a-9d2911d755c4|a-9d2911d755c4]] [[#^a-04a91005f16e|a-04a91005f16e]] [[#^a-808cda981b5c|a-808cda981b5c]] [[#^a-c7ca406afd8e|a-c7ca406afd8e]] [[#^a-d796eaa8395a|a-d796eaa8395a]]
- s09 · Structured 45–45 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s10 · Structured 46–46 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s11 · Structured 47–47 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s12 · Structured 48–48 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s13 · Structured 49–49 · Knowledge graph · navigation · Topical entry point or separately indexed source.
- s14 · Structured 53–53 · Source · metadata · Source references or classification retained in the note.

### Evidence r02

[[AI Engineer - Raw/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Opening · lines 3–3

> **Source** — [Reinforcement Learning, Kernels, Reasoning, Quantization & Agents](https://www.youtube.com/watch?v=OkEGJ5G3foU), presented by Daniel Han (Unsloth) at AI Engineer World’s Fair 2025. AI Engineer published the workshop on 2025-07-19 (2h 42m 28s).

### Evidence r04

[[AI Engineer - Raw/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · 1. Prepare a model that can earn a reward · lines 9–9

> Han distinguishes pretraining, mid-training, and supervised fine-tuning from later preference optimization and reinforcement learning. An instruction-tuned checkpoint or a short supervised warm-up can help the model produce outputs the verifier recognizes. If every sampled answer receives the same reward, group-relative training has little signal for choosing among them. [09:47](https://youtu.be/OkEGJ5G3foU?t=587) · [36:30](https://youtu.be/OkEGJ5G3foU?t=2190)

### Evidence r05

[[AI Engineer - Raw/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · 2. Follow the policy-gradient progression · lines 13–13

> The REINFORCE example weights the gradient of a sampled action’s log probability by its return. PPO uses a ratio against the rollout policy and clips the objective to limit the incentive for large updates. In the illustrated GRPO setup, several answers to the same prompt form a group. Subtract the group’s mean reward and scale by its spread to estimate each answer’s advantage. This supplies a relative baseline without a separately trained value model. [51:22](https://youtu.be/OkEGJ5G3foU?t=3082) · [01:08:50](https://youtu.be/OkEGJ5G3foU?t=4130) · [01:16:29](https://youtu.be/OkEGJ5G3foU?t=4589)

### Evidence r06

[[AI Engineer - Raw/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · 3. Inspect reward components separately · lines 17–17

> A verifier can grade an answer directly, while other tasks may need a learned judge. Han’s math notebook uses answer parsing, numerical correctness, and smaller formatting rewards. Partial credit can help a run get started. Track correctness separately so format compliance alone cannot make the run look successful. [48:12](https://youtu.be/OkEGJ5G3foU?t=2892) · [01:30:35](https://youtu.be/OkEGJ5G3foU?t=5435) · [02:09:03](https://youtu.be/OkEGJ5G3foU?t=7743)

### Evidence r07

[[AI Engineer - Raw/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · 4. Account for rollout costs · lines 21–21

> The Qwen3 example uses supervised priming, LoRA, Unsloth, and vLLM. Sampling multiple completions increases the chance of finding useful alternatives and adds generation cost. Completion length, number of samples, and weight sharing affect how much fits on the available hardware. [01:23:41](https://youtu.be/OkEGJ5G3foU?t=5021) · [02:00:20](https://youtu.be/OkEGJ5G3foU?t=7220)

### Evidence r08

[[AI Engineer - Raw/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · 5. Preserve precision where it matters · lines 25–25

> Unsloth’s dynamic quantization compresses more tolerant weights aggressively and keeps sensitive components at higher precision. Its DeepSeek-R1 release lists a 131 GB mixed-precision GGUF marketed as 1.58-bit. Han briefly covers kernel and compiler tuning through `torch.compile`, whose results depend on the workload and configuration. [02:31:38](https://youtu.be/OkEGJ5G3foU?t=9098) · [02:36:18](https://youtu.be/OkEGJ5G3foU?t=9378) · [GGUF release](https://huggingface.co/unsloth/DeepSeek-R1-GGUF)

### Evidence s01

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Overview · lines 22–22

> Han walks through how a language model learns from verified outcomes and how to make the training and serving runs fit available hardware. The workshop moves from policy gradients and GRPO to a Qwen3 notebook and selective quantization of DeepSeek-R1.

### Evidence s02

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Key concepts and mechanisms · lines 26–26

> - **GRPO and verifiable rewards.** GRPO estimates relative advantage from responses to the same prompt. A verifiable reward function supplies the scores. One defines the update signal, while the other defines what counts as a good answer. [Unsloth’s GRPO write-up](https://unsloth.ai/blog/r1-reasoning)

### Evidence s03

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Key concepts and mechanisms · lines 27–27

> - **Reward design.** Correctness and format can be scored independently. A format check helps the verifier read outputs, while a held-out correctness check shows whether the model has improved on the task. A correct final answer leaves the quality of intermediate reasoning unresolved. [01:30:35](https://youtu.be/OkEGJ5G3foU?t=5435)

### Evidence s04

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Key concepts and mechanisms · lines 28–28

> - **Generation and memory.** Compare the reward spread and response quality before raising the number of sampled completions. LoRA reduces trainable parameters, while rollout length and concurrency still drive memory during generation. [02:00:20](https://youtu.be/OkEGJ5G3foU?t=7220)

### Evidence s05

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Key concepts and mechanisms · lines 29–29

> - **Mixed-precision quantization.** Use weight or activation error to identify sensitive tensors, preserve their precision, and test the resulting model on workloads it needs to serve. [DeepSeek-R1 GGUF release](https://huggingface.co/unsloth/DeepSeek-R1-GGUF)

### Evidence s06

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Evidence and examples · lines 33–33

> Han uses a Qwen3 math run to show that supervised priming can make completions parseable before reinforcement learning. The notebook tracks task reward and formatting separately. Unsloth’s DeepSeek-R1 release shows a second trade-off, with several artifact sizes that use different precision allocations. [02:09:03](https://youtu.be/OkEGJ5G3foU?t=7743) · [GGUF release](https://huggingface.co/unsloth/DeepSeek-R1-GGUF)

### Evidence s07

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Practical implications · lines 37–37

> Inspect reward distributions and sample rollouts before committing compute. Treat answer correctness, output format, and runtime as distinct measurements. When compressing a checkpoint, benchmark the exact artifact against a higher-precision baseline on the same tasks.

### Evidence s08

[[AI Engineer - Structured/Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth|Source note]] · Evidence limits · lines 41–41

> The Qwen3 notebook illustrates one setup. The DeepSeek-R1 bit label describes a released mixed-precision variant. Its storage size, runtime memory, and task accuracy are separate measurements. Compiler performance and layer sensitivity depend on the model and runtime. [Workshop transcript](https://ai.engineer/talks/OkEGJ5G3foU-rl-quantization-agents) · [GGUF release](https://huggingface.co/unsloth/DeepSeek-R1-GGUF)

<!-- kg-data
{
  "id": "han-rl-kernels-quantization-2025",
  "raw": "Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han, Unsloth.md",
  "title": "Reinforcement Learning, Kernels, Reasoning, Quantization & Agents",
  "source_kind": "workshop",
  "url": "https://www.youtube.com/watch?v=OkEGJ5G3foU",
  "published": "2025-07-19",
  "entities": {
    "daniel-han": [
      "Daniel Han",
      "person",
      "Unsloth speaker teaching reward design, model training, and quantization."
    ],
    "unsloth": [
      "Unsloth",
      "organization",
      "Developer of model training optimizations and quantization releases."
    ],
    "unsloth-training-library": [
      "Unsloth training library",
      "implementation",
      "Tooling demonstrated for efficient model fine-tuning."
    ],
    "instruction-tuned-checkpoint": [
      "Instruction-tuned checkpoint",
      "artifact",
      "A model checkpoint already adapted to follow instructions and expected response formats."
    ],
    "pretraining": [
      "Pretraining",
      "process",
      "Initial training for broad modeling capability before later adaptation."
    ],
    "mid-training": [
      "Mid-training",
      "process",
      "Intermediate training on targeted data or capabilities before later alignment stages."
    ],
    "preference-optimization": [
      "Preference optimization",
      "method",
      "Adapt behavior using preferences between possible outputs."
    ],
    "reinforce": [
      "REINFORCE",
      "method",
      "Monte Carlo policy-gradient method weighting a sampled action log-probability gradient by its return."
    ],
    "ppo": [
      "Proximal Policy Optimization",
      "method",
      "A policy-gradient method using a clipped objective to control updates relative to the behavior policy."
    ],
    "grpo-response-sampling": [
      "Sample responses for GRPO",
      "step",
      "Collect independent answers to the same prompt using the rollout policy."
    ],
    "grpo-response-scoring": [
      "Score GRPO samples",
      "step",
      "Evaluate the grouped responses with their specified reward functions."
    ],
    "grpo-relative-advantage": [
      "Estimate relative advantage",
      "step",
      "Compute each response’s advantage relative to statistics for its prompt group."
    ],
    "verifiable-reward-function": [
      "Verifiable reward function",
      "rule",
      "A direct check that scores an attempt against an assessable outcome."
    ],
    "answer-correctness": [
      "Answer correctness",
      "metric",
      "Whether a predicted answer satisfies the substantive reference criterion."
    ],
    "output-format-conformance": [
      "Output format conformance",
      "metric",
      "Whether an output can be parsed according to the expected representation."
    ],
    "reasoning-trace-quality": [
      "Reasoning trace quality",
      "metric",
      "Whether the intermediate reasoning follows valid supporting steps."
    ],
    "partial-credit": [
      "Partial credit",
      "rule",
      "Award a nonzero score for meeting some requirements even when the full criterion is unmet."
    ],
    "han-qwen3-math-run": [
      "Han’s Qwen3 mathematics run",
      "experiment",
      "The supervised priming and GRPO example shown in the Unsloth workshop."
    ],
    "lora": [
      "Low-rank adaptation",
      "method",
      "Fine-tune a model by training low-rank parameter updates while preserving most original weights."
    ],
    "vllm": [
      "vLLM",
      "implementation",
      "Inference runtime used to generate completions in the Qwen3 example."
    ],
    "rollout-length": [
      "Rollout length",
      "metric",
      "Number of tokens or steps in an attempt, with the unit recorded in context."
    ],
    "rollout-count": [
      "Rollout count",
      "metric",
      "Number of generated attempts in a specified unit of work."
    ],
    "generation-memory": [
      "Generation memory use",
      "metric",
      "Runtime memory occupied while generating response sequences."
    ],
    "mixed-precision-quantization": [
      "Mixed-precision quantization",
      "method",
      "Use different numeric precision for different model tensors."
    ],
    "quantization-error": [
      "Quantization error",
      "metric",
      "Error introduced by compressing model weights or activations to lower precision."
    ],
    "deepseek-r1": [
      "DeepSeek-R1",
      "model",
      "The DeepSeek model used in the Unsloth mixed-precision example."
    ],
    "deepseek-r1-1-58-gguf": [
      "Unsloth DeepSeek-R1 1.58-bit GGUF",
      "artifact",
      "The specific mixed-precision DeepSeek-R1 variant sold or described under the 1.58-bit label."
    ],
    "torch-compile": [
      "torch.compile",
      "implementation",
      "PyTorch compilation facility for optimizing execution based on backend and workload."
    ],
    "compile-performance": [
      "Compiler performance",
      "metric",
      "Time or memory behavior of a particular compiled model and backend configuration."
    ]
  },
  "claims": [
    [
      "lifecycle-model-post-training",
      "depends_on",
      "pretraining",
      "description",
      [
        "r04"
      ]
    ],
    [
      "mid-training",
      "supports",
      "lifecycle-model-post-training",
      "description",
      [
        "r04"
      ],
      {
        "role": "Intermediate stage distinct from later preference or reinforcement learning."
      }
    ],
    [
      "supervised-fine-tuning",
      "produces",
      "instruction-tuned-checkpoint",
      "description",
      [
        "r04",
        "s06"
      ]
    ],
    [
      "preference-optimization",
      "supports",
      "lifecycle-model-post-training",
      "description",
      [
        "r04"
      ]
    ],
    [
      "reinforce",
      "subtype_of",
      "reinforcement-learning",
      "definition",
      [
        "r05",
        "s01"
      ],
      {
        "signal": "Multiply the log-probability gradient of a sampled action by the return."
      }
    ],
    [
      "ppo",
      "subtype_of",
      "reinforcement-learning",
      "definition",
      [
        "r05"
      ],
      {
        "mechanism": "Clip the objective using a likelihood ratio against the rollout policy."
      }
    ],
    [
      "grpo",
      "subtype_of",
      "reinforcement-learning",
      "definition",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "grpo",
      "has_step",
      "grpo-response-sampling",
      "description",
      [
        "r05"
      ]
    ],
    [
      "grpo",
      "has_step",
      "grpo-response-scoring",
      "description",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "grpo",
      "has_step",
      "grpo-relative-advantage",
      "description",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "grpo-response-sampling",
      "produces",
      "grouped-rollouts",
      "description",
      [
        "r05"
      ]
    ],
    [
      "grpo-response-sampling",
      "precedes",
      "grpo-response-scoring",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "grpo"
      }
    ],
    [
      "grpo-response-scoring",
      "invokes",
      "score-rollout",
      "description",
      [
        "r05",
        "s02"
      ]
    ],
    [
      "grpo-response-scoring",
      "uses",
      "verifiable-reward-function",
      "description",
      [
        "r06",
        "s02"
      ],
      {
        "scope": "RL with verifiable rewards; some tasks use learned judges."
      }
    ],
    [
      "grpo-response-scoring",
      "precedes",
      "grpo-relative-advantage",
      "description",
      [
        "r05"
      ],
      {
        "workflow": "grpo"
      }
    ],
    [
      "grpo-relative-advantage",
      "produces",
      "reward-derived-advantage",
      "description",
      [
        "r04",
        "r05",
        "s02"
      ],
      {
        "rule": "Subtract group mean reward and scale by its spread in the illustrated variant.",
        "failure": "Equal rewards provide little relative signal.",
        "baseline": "Group statistics in place of a separately trained value model."
      }
    ],
    [
      "verifiable-reward-function",
      "scores",
      "answer-correctness",
      "description",
      [
        "r06",
        "s03"
      ]
    ],
    [
      "verifiable-reward-function",
      "scores",
      "output-format-conformance",
      "description",
      [
        "r06",
        "s03",
        "s06"
      ],
      {
        "scope": "Separate, lower-weight component in the math example."
      }
    ],
    [
      "partial-credit",
      "supports",
      "grpo-relative-advantage",
      "description",
      [
        "r06"
      ],
      {
        "mechanism": "Establish signal on partially successful outputs early in a run."
      }
    ],
    [
      "answer-correctness",
      "validates",
      "reasoning-trace-quality",
      "description",
      [
        "s03"
      ],
      {
        "polarity": "negative",
        "scope": "A correct final answer alone does not establish validity of intermediate reasoning."
      }
    ],
    [
      "held-out-evaluation",
      "scores",
      "answer-correctness",
      "recommendation",
      [
        "s03",
        "s07"
      ]
    ],
    [
      "han-qwen3-math-run",
      "reported_by",
      "daniel-han",
      "reported",
      [
        "r02",
        "r07",
        "s06",
        "s08"
      ]
    ],
    [
      "han-qwen3-math-run",
      "applies",
      "supervised-fine-tuning",
      "reported",
      [
        "r07",
        "s06"
      ],
      {
        "role": "Prime response formatting before RL."
      }
    ],
    [
      "han-qwen3-math-run",
      "applies",
      "grpo",
      "reported",
      [
        "r07",
        "s01",
        "s06",
        "s08"
      ]
    ],
    [
      "han-qwen3-math-run",
      "applies",
      "lora",
      "reported",
      [
        "r07",
        "s04"
      ],
      {
        "role": "Limit trainable parameters."
      }
    ],
    [
      "han-qwen3-math-run",
      "uses",
      "unsloth-training-library",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "han-qwen3-math-run",
      "uses",
      "vllm",
      "reported",
      [
        "r07"
      ]
    ],
    [
      "rollout-count",
      "contributes_to",
      "generation-memory",
      "description",
      [
        "r07",
        "s04"
      ],
      {
        "tradeoff": "More alternatives, higher generation cost; inspect reward spread first."
      }
    ],
    [
      "rollout-length",
      "contributes_to",
      "generation-memory",
      "description",
      [
        "r07",
        "s04"
      ],
      {
        "other_factors": "Concurrency and weight sharing."
      }
    ],
    [
      "deepseek-r1-1-58-gguf",
      "applies",
      "mixed-precision-quantization",
      "reported",
      [
        "r08",
        "s06",
        "s08"
      ],
      {
        "bit_label": "1.58-bit mixed-precision variant, sensitive tensors retained at higher precision"
      }
    ],
    [
      "deepseek-r1-1-58-gguf",
      "implements",
      "deepseek-r1",
      "description",
      [
        "r08",
        "s08"
      ],
      {
        "relationship": "Quantized checkpoint artifact"
      }
    ],
    [
      "mixed-precision-quantization",
      "uses",
      "quantization-error",
      "recommendation",
      [
        "r08",
        "s05"
      ],
      {
        "inputs": "Weight or activation error helps identify precision-sensitive tensors."
      }
    ],
    [
      "held-out-evaluation",
      "evaluates",
      "deepseek-r1-1-58-gguf",
      "recommendation",
      [
        "s05",
        "s07",
        "s08"
      ],
      {
        "comparison": "Benchmark the exact artifact against a higher-precision checkpoint on the same workloads."
      }
    ],
    [
      "torch-compile",
      "has_metric",
      "compile-performance",
      "description",
      [
        "r08",
        "s08"
      ],
      {
        "condition": "Performance depends on model, workload, configuration, and runtime."
      }
    ],
    [
      "deepseek-r1-1-58-gguf",
      "has_value",
      {
        "value": 131,
        "unit": "GB",
        "datatype": "integer"
      },
      "reported",
      [
        "r08",
        "s08"
      ],
      {
        "measurement": "Published artifact size",
        "scope": "Size distinct from required runtime memory and benchmark accuracy"
      }
    ],
    [
      "unsloth",
      "publishes",
      "deepseek-r1-1-58-gguf",
      "reported",
      [
        "r08"
      ]
    ]
  ],
  "dispositions": {
    "r01": [
      "metadata",
      "Source references or classification retained in the note."
    ],
    "s14": [
      "metadata",
      "Source references or classification retained in the note."
    ],
    "s09": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s10": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s11": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s12": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "s13": [
      "navigation",
      "Topical entry point or separately indexed source."
    ],
    "r03": [
      "metadata",
      "Workshop references, documentation, and model card retained in the source."
    ]
  },
  "raw_sha256": "12b3c492985a8775ae15807cd527118637d3db4d7cebd1b1d3b213aa45f8c602",
  "summary_sha256": "25b00211d6dcd0bff3f0f847fa8121c4d8c1f73a5fb013133ea6678f08bb5e89"
}
-->
