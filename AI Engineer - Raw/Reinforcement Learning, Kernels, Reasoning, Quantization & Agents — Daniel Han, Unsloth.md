**Category** — AI Engineering

**Source** — [Reinforcement Learning, Kernels, Reasoning, Quantization & Agents](https://www.youtube.com/watch?v=OkEGJ5G3foU), presented by Daniel Han (Unsloth) at AI Engineer World’s Fair 2025. AI Engineer published the workshop on 2025-07-19 (2h 42m 28s).

**Extraction basis** — [AI Engineer’s workshop transcript](https://ai.engineer/talks/OkEGJ5G3foU-rl-quantization-agents), [Unsloth’s workshop slides](https://docs.unsloth.ai/ai-engineers-2025), [Unsloth’s GRPO write-up](https://unsloth.ai/blog/r1-reasoning), and the [DeepSeek-R1 GGUF release](https://huggingface.co/unsloth/DeepSeek-R1-GGUF).

### 1. Prepare a model that can earn a reward

Han distinguishes pretraining, mid-training, and supervised fine-tuning from later preference optimization and reinforcement learning. An instruction-tuned checkpoint or a short supervised warm-up can help the model produce outputs the verifier recognizes. If every sampled answer receives the same reward, group-relative training has little signal for choosing among them. [09:47](https://youtu.be/OkEGJ5G3foU?t=587) · [36:30](https://youtu.be/OkEGJ5G3foU?t=2190)

### 2. Follow the policy-gradient progression

The REINFORCE example weights the gradient of a sampled action’s log probability by its return. PPO uses a ratio against the rollout policy and clips the objective to limit the incentive for large updates. In the illustrated GRPO setup, several answers to the same prompt form a group. Subtract the group’s mean reward and scale by its spread to estimate each answer’s advantage. This supplies a relative baseline without a separately trained value model. [51:22](https://youtu.be/OkEGJ5G3foU?t=3082) · [01:08:50](https://youtu.be/OkEGJ5G3foU?t=4130) · [01:16:29](https://youtu.be/OkEGJ5G3foU?t=4589)

### 3. Inspect reward components separately

A verifier can grade an answer directly, while other tasks may need a learned judge. Han’s math notebook uses answer parsing, numerical correctness, and smaller formatting rewards. Partial credit can help a run get started. Track correctness separately so format compliance alone cannot make the run look successful. [48:12](https://youtu.be/OkEGJ5G3foU?t=2892) · [01:30:35](https://youtu.be/OkEGJ5G3foU?t=5435) · [02:09:03](https://youtu.be/OkEGJ5G3foU?t=7743)

### 4. Account for rollout costs

The Qwen3 example uses supervised priming, LoRA, Unsloth, and vLLM. Sampling multiple completions increases the chance of finding useful alternatives and adds generation cost. Completion length, number of samples, and weight sharing affect how much fits on the available hardware. [01:23:41](https://youtu.be/OkEGJ5G3foU?t=5021) · [02:00:20](https://youtu.be/OkEGJ5G3foU?t=7220)

### 5. Preserve precision where it matters

Unsloth’s dynamic quantization compresses more tolerant weights aggressively and keeps sensitive components at higher precision. Its DeepSeek-R1 release lists a 131 GB mixed-precision GGUF marketed as 1.58-bit. Han briefly covers kernel and compiler tuning through `torch.compile`, whose results depend on the workload and configuration. [02:31:38](https://youtu.be/OkEGJ5G3foU?t=9098) · [02:36:18](https://youtu.be/OkEGJ5G3foU?t=9378) · [GGUF release](https://huggingface.co/unsloth/DeepSeek-R1-GGUF)
