---
type: question-index
status: active
---
# Questions and Syntheses

Use this page as the question queue for the knowledge graph. Follow typed relationships to the source assertions and evidence that support an answer.

## Useful question shapes

- What do these sources agree or disagree on about a topic?
- Which practices are supported by concrete examples rather than opinion?
- What is the recommended implementation sequence for a given capability?
- Which risks, constraints, or trade-offs should shape a decision?
- How has a concept evolved across sources?

## Open questions

- How much review evidence is sufficient when the correctness signal is subjective or costly to observe?

## Completed syntheses

- **Where does rollout scoring fit in different methods?** [[AI Engineer - Knowledge Graph/Graph/Entities/score-rollout|Score a rollout]] is invoked in GEPA candidate evaluation and in tic-tac-toe game scoring. Following the invoking steps shows where their workflows use the result.
- **How does GEPA decide whether to keep a revision?** [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-compare-parent-child|Parent-child comparison]] scores both candidates on the same minibatch. The outcome determines whether control reaches [[AI Engineer - Knowledge Graph/Graph/Entities/gepa-update-pool|pool update]] or returns to the budget check.
- **Which claims refer to GEPA as a whole method?** The incoming comparisons on [[AI Engineer - Knowledge Graph/Graph/Entities/gepa|GEPA]] point to distinct experiments. The six-task study and the three-example illustration each hold their own results and sources.
- **Can both the harness and the model change agent performance?** The [[AI Engineer - Knowledge Graph/Graph/Entities/sdlc-harness-rank-case|Terminal-Bench leaderboard comparison]] and [[AI Engineer - Knowledge Graph/Graph/Entities/langchain-harness-score-case|LangChain score comparison]] held the model fixed while changing the harness. [[AI Engineer - Knowledge Graph/Graph/Entities/ronacher-pi-session-analysis|Ronacher's Pi session analysis]] tracked changing models with a largely stable core toolset in his own work. These are separate lines of evidence under different controls.
- **What makes a factory loop cheap enough to run unattended?** [[AI Engineer - Knowledge Graph/Graph/Entities/factory-verification-oracle|The verification oracle]] sets the standard. [[AI Engineer - Knowledge Graph/Graph/Entities/horthy-nightly-antipattern-fix|Horthy's nightly cleanup]] illustrates a narrow, cheaply checked change. [[AI Engineer - Knowledge Graph/Graph/Entities/zazen-factory-human-review|ZazenCodes' escalation step]] shows how a factory reserves sensitive changes for human approval.
- **Why might two automated reviewers be worth running?** In the [[AI Engineer - Knowledge Graph/Graph/Entities/four-tool-review-experiment|four-tool comparison]], 93.4% of flagged locations appeared in exactly one tool's results. That supports testing complementary reviewers on a repository. The experiment measures overlap among reported findings and has its own codebase and observation period.
- **How do skill-pack units differ?** [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-principle-catalog|Pstack exposes named principles]] that skills combine. [[AI Engineer - Knowledge Graph/Graph/Entities/osmani-lifecycle-catalog|Osmani organizes complete lifecycle workflows]] and shares reference checklists across them. [[AI Engineer - Knowledge Graph/Graph/Entities/pocock-grilling-workflow|Pocock exposes an interview loop]] that several skills invoke to settle prerequisite decisions.
- **Where can a workflow get proof of completion?** [[AI Engineer - Knowledge Graph/Graph/Entities/gsd-host-artifact-reconciliation|GSD checks worker summaries and commits]] when a host terminal signal is unreliable. [[AI Engineer - Knowledge Graph/Graph/Entities/pstack-chart-verify-regions|Pstack compares implied diagram edges to the model's own transitions]]. Each places its completion check on a persisted result or on the behavior the output claims to represent.
