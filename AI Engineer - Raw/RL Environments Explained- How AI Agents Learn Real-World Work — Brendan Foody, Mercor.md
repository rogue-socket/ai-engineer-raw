**Category** — AI Engineering

**Source** — [RL Environments Explained: How AI Agents Learn Real-World Work](https://www.youtube.com/watch?v=a00xIn5kwhM), presented by Brendan Foody (Mercor) at Sequoia Capital’s Own Your Intelligence event, published 2026-08-12 (about 26 minutes).

**Extraction basis** — [Sequoia’s transcript](https://sequoiacap.com/podcast/how-rl-environments-are-built-and-why-they-re-your-ai-moat), a [timestamped transcript](https://www.usetranscribe.io/yt/a00xIn5kwhM/rl-environments-explained) for video seek points, and [Mercor’s write-up of Applied Compute’s benchmark run](https://www.mercor.com/blog/scaling-data-apex-agents/).

### 1. What the agent trains on

Foody divides a reinforcement learning environment into three pieces. The world supplies the initial state through project artifacts such as emails, spreadsheets, and documents. The apps expose actions through realistic software replicas. Each task pairs an instruction with a verifier that scores the result. The score can measure performance in an evaluation or serve as a reward during post-training. [03:09](https://youtu.be/a00xIn5kwhM?t=189)

### 2. How Mercor checks the verifier

In the legal example, lawyers design a project scenario and outline its data room. Models help populate it, and the agent works through the resulting files in a Google Workspace replica. Mercor samples runs and reviews whether rubric scores agree with expert judgment across legitimate approaches and common errors. [07:01](https://youtu.be/a00xIn5kwhM?t=421) · [14:33](https://youtu.be/a00xIn5kwhM?t=873)

### 3. What changed in post-training

Foody reports about 1,800 training tasks and roughly $500,000 in compute for the GLM-4.7 example. Its corporate-law pass@1 rose from 4.7% to 26.6%. Mercor’s write-up identifies Applied Compute: Small as the post-trained model and reports about four times the tokens per run versus the base model. [Mercor’s benchmark write-up](https://www.mercor.com/blog/scaling-data-apex-agents/)

### 4. What Foody expects next

Foody expects training tasks to cover longer projects and to include simulated coworkers, giving agents practice with collaboration and handoffs. [19:42](https://youtu.be/a00xIn5kwhM?t=1182)
