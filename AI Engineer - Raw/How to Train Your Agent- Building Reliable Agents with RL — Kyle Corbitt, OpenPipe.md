**Category** — AI Engineering

**Source** — [How to Train Your Agent: Building Reliable Agents with RL](https://www.youtube.com/watch?v=gEDl9C8s_-4), presented by Kyle Corbitt (OpenPipe) at AI Engineer World’s Fair 2025. AI Engineer published the recording on 2025-07-19 (19m 48s).

**Extraction basis** — [Timestamped talk transcript](https://lawwu.github.io/transcripts/gEDl9C8s_-4.html), [OpenPipe’s ART·E repository](https://github.com/OpenPipe/email-deep-research), and the [released model card](https://huggingface.co/OpenPipe/art-e-008).

### 1. Establish a prompted baseline

ART·E answers questions by searching an inbox and reading messages. Corbitt starts with prompted general-purpose models to check the harness, catch tool failures, and measure the accuracy and cost that post-training would have to beat. [02:19](https://youtu.be/gEDl9C8s_-4?t=139)

### 2. Generate questions from known evidence

OpenPipe used public Enron inboxes. A model proposed questions, reference answers, and the supporting emails. A filtering pass removed implausible questions. A calibrated model judge compared agent answers with the references after each search attempt. [10:51](https://youtu.be/gEDl9C8s_-4?t=651) · [Project repository](https://github.com/OpenPipe/email-deep-research)

### 3. Reward accuracy, then efficiency and abstention

ART·E used group relative policy optimization (GRPO) to train Qwen2.5-14B. The main reward was answer correctness, with smaller incentives for fewer search turns and for admitting uncertainty instead of giving a wrong answer. Corbitt reports 96% accuracy versus 90% for prompted o3 on this evaluation. He also reports about $80 in GPU time and about a week of experienced engineering work for the project. [04:34](https://youtu.be/gEDl9C8s_-4?t=274) · [07:17](https://youtu.be/gEDl9C8s_-4?t=437) · [13:13](https://youtu.be/gEDl9C8s_-4?t=793)

### 4. Inspect surprising changes in reward

Corbitt illustrates how a rising reward curve can hide behavior that fails the task. Examining the actual rollouts lets the team identify missing constraints and repair the scoring rule. [15:25](https://youtu.be/gEDl9C8s_-4?t=925)
