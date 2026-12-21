---
type: kg-entity
kg_id: grpo-format-reward
entity_kind: rule
aliases: ["Auxiliary reasoning format reward"]
tags: ["kg/rule", "topic/reinforcement-learning"]
---
# Auxiliary reasoning format reward

Reward valid reasoning delimiter use in addition to answer correctness, optionally conditioned on correctness.

## Outgoing

- **has value** r_total=r_RLVR + w_fmt r_fmt; optional conditional alternative r_total=r_RLVR + w_fmt r_fmt 𝟙[r_RLVR>0]. · description · listings = 7.13–7.14 · constraint = Prompt explicitly asks for reasoning within tags and boxed result outside. A base model may need supervised priming for unfamiliar delimiters. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-cb0779145592|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reward-format|reward_format]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-338a9c722f0e|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reward-rlvr|reward_rlvr]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-dd92207ea623|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/gdpo|Group reward component normalization (GDPO)]] **modifies** this entity · reported · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-21871547b8b4|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-conditional-format-experiment|Conditional format reward experiment]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appb#^a-04edd5d86779|Raschka · Exercise solutions (PDF 339–360)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-format-run|Raschka’s format-reward training run]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-ca4a341eda75|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-7-13|Listing 7.13 — Updating the GRPO loss function with a format reward]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch07#^a-6bf99c56ed7c|Raschka · Improving GRPO for reinforcement learning (PDF 250–291)]]
