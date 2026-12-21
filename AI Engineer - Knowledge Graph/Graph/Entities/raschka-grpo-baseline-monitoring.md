---
type: kg-entity
kg_id: raschka-grpo-baseline-monitoring
entity_kind: experiment
aliases: ["Raschka’s GRPO monitoring runs"]
tags: ["kg/experiment", "topic/reinforcement-learning"]
---
# Raschka’s GRPO monitoring runs

Study of basic and advanced training statistics over long GRPO runs.

## Outgoing

- **has value** Download companion training scripts/CSV logs and plot selected metrics with a trailing moving average over 25% of data. Record reward, average response length, loss and periodically evaluated MATH-500 accuracy (eval_on_checkpoint 500). In the illustrated no-KL run, initial gains plateau after ~50 steps and accuracy later declines; loss alone cannot establish task progress. The author frames these as individual experimental runs requiring replication. · reported · listings = 7.1–7.2 · figures = 7.3–7.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-33a300ceb5df|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **has value** Mean advantage stays approximately 0; its early spread indicates mixed quality then declines as reward groups become homogeneous. Entropy begins low/flat and increases noticeably around step 200, potentially signaling destabilization or random generation in conjunction with worsening accuracy. Very low entropy can also indicate collapse. · observation · figure = 7.9 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-9587ddf7b587|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
