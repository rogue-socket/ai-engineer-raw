**Category** — AI Engineering

**Source** — [Beating RL With Reflection: GEPA and Optimize Anything](https://www.youtube.com/watch?v=OA-Mc60Rboo), presented by Lakshya A. Agrawal at AI Engineer World’s Fair 2026. AI Engineer published the recording on 2026-09-26 (21m 28s).

**Extraction basis** — [Conference transcript](https://ai.engineer/talks/OA-Mc60Rboo-beating-rl-reflection-gepa-optimize-anything), the [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html), the [Optimize Anything paper](https://arxiv.org/abs/2605.19633), and the [repository-skill study](https://gepa.dev/blog/2026/02/18/automatically-learning-skills-for-coding-agents/).

### 1. Use the trace to revise a prompt

Agrawal argues that a rollout’s intermediate outputs, tool responses, and errors contain clues that a scalar score alone cannot convey. GEPA asks a model to read that diagnostic feedback and propose a targeted prompt edit. In the talk’s comparison, one reflection round using three examples yielded twice the gain shown for GRPO after 25,000 rollouts. [03:00](https://youtu.be/OA-Mc60Rboo?t=180) · [04:50](https://youtu.be/OA-Mc60Rboo?t=290)

### 2. Preserve candidates with different strengths

After evaluating candidate prompts, GEPA keeps alternatives that lead on particular examples. A candidate can contribute an improvement even when its average score trails the leader. Reflection can build on those alternatives instead of repeatedly revising the same prompt. [08:25](https://youtu.be/OA-Mc60Rboo?t=505) · [09:00](https://youtu.be/OA-Mc60Rboo?t=540) · [GEPA paper](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)

### 3. Apply the loop to text-defined artifacts

Optimize Anything runs an evaluator on an editable artifact, such as a prompt, skill, or program. The evaluator returns a score and can provide diagnostic information such as test failures. The score steers selection and the diagnostics guide edits. Agrawal distinguishes improving one artifact, searching across related tasks, and learning an artifact for new examples. [10:35](https://youtu.be/OA-Mc60Rboo?t=635) · [16:40](https://youtu.be/OA-Mc60Rboo?t=1000) · [Optimize Anything paper](https://arxiv.org/abs/2605.19633)

### 4. Search over harnesses, skills, and evaluators

An evolved Gemini 3 Flash harness reached 89.5% on ARC-AGI v1 public test tasks, up from 32.5%. In a different experiment, a learned repository skill raised Mini-SWE-Agent with GPT-5 mini from 24% to 93% on Bleve tasks. For subjective tasks, Agrawal proposes tuning a judge prompt from human-annotated production traces, then using that judge to compare agent candidates. [13:35](https://youtu.be/OA-Mc60Rboo?t=815) · [15:10](https://youtu.be/OA-Mc60Rboo?t=910) · [19:10](https://youtu.be/OA-Mc60Rboo?t=1150) · [ARC-AGI experiment](https://gepa.dev/blog/2026/02/18/introducing-optimize-anything/#3-agent-architecture-discovery) · [Skill-learning study](https://gepa.dev/blog/2026/02/18/automatically-learning-skills-for-coding-agents/)

### 5. Combine prompt changes with weight updates

Agrawal closes by describing a research direction that uses reflective prompt and harness updates alongside slower changes to model weights for continual learning. [19:55](https://youtu.be/OA-Mc60Rboo?t=1195)
