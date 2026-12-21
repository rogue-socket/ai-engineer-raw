---
type: kg-entity
kg_id: llm-preference-leaderboard
entity_kind: method
aliases: ["Preference-based LLM leaderboard"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Preference-based LLM leaderboard

Rank models by aggregated pairwise preference judgments.

## Outgoing

- **has value** Arena-style comparison shows two responses to the same prompt and collects winner-loser user votes, aggregates across users and ranks models. Ratings reflect subjective preferences and are sensitive to population, prompts and vote biases. The book describes the move from sequential Elo toward Bradley–Terry statistical ranking. · description · figure = F.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-72546d4e2cfd|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/bradley-terry-model|Bradley–Terry model]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-2561d38b83ad|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/elo-rating|Elo rating system]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-9664912666f2|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-appf|Common approaches to model evaluation]] **contains** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-c5a984c0b1f1|Raschka · Common approaches to model evaluation (PDF 402–421)]]
