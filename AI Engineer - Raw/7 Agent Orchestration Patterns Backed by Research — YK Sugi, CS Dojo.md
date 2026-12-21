**Category** — Developer Guide

**Source** — [7 Agent Orchestration Patterns Backed by Research](https://www.youtube.com/watch?v=IA6tr2Vq-3s), presented by YK Sugi and published by CS Dojo on 2026-11-30 (14m 26s).

**Extraction basis** — [Timestamped video transcript](https://www.usetranscribe.io/yt/IA6tr2Vq-3s/agent-orchestration), [Google’s companion codelab](https://codelabs.developers.google.com/agent-orchestration-patterns-antigravity), and the cited [agent-scaling study](https://arxiv.org/abs/2512.08296) and [repeated-sampling study](https://arxiv.org/abs/2407.21787).

### Seven orchestration patterns

1. **Builder and verifier.** Have one agent implement the change and a fresh, read-only agent check it against the requirements. [01:44](https://youtu.be/IA6tr2Vq-3s?t=104)
2. **Parallel lanes.** Give agents independent changes with separate file ownership. Bring the changes together and verify integration once the lanes finish. [02:32](https://youtu.be/IA6tr2Vq-3s?t=152)
3. **Best of N.** Generate independent implementations of the same task. Use tests or a repeatable score to choose among them. [03:45](https://youtu.be/IA6tr2Vq-3s?t=225)
4. **Council of models.** For design decisions with subjective trade-offs, collect independent proposals, compare them with the model labels hidden, and synthesize promising ideas. [05:06](https://youtu.be/IA6tr2Vq-3s?t=306)
5. **Specialist reviewers.** Assign independent read-only reviews of distinct concerns, then consolidate their findings. [06:57](https://youtu.be/IA6tr2Vq-3s?t=417)
6. **Pass instructions verbatim.** Include the original request when the coordinator hands off a task so the worker can see the user’s precise constraints. [10:15](https://youtu.be/IA6tr2Vq-3s?t=615)
7. **Super team loop.** Use a council for the design, a builder and verifier for implementation, and specialist reviewers for the result. Repeat the relevant stages to address findings. [11:03](https://youtu.be/IA6tr2Vq-3s?t=663)

### Coordination cost

Start with one thread for simple or tightly sequenced work. Every handoff can add delay, repeated context, and opportunities to lose intent. Sugi demonstrates the combined loop with a C++ physics, light, and sound project. The demo illustrates the workflow and has no reported control run. [08:42](https://youtu.be/IA6tr2Vq-3s?t=522) · [09:20](https://youtu.be/IA6tr2Vq-3s?t=560) · [12:13](https://youtu.be/IA6tr2Vq-3s?t=733)
