---
type: kg-entity
kg_id: elo-rating
entity_kind: method
aliases: ["Elo rating system"]
tags: ["kg/method", "topic/reasoning-models"]
---
# Elo rating system

Sequential rating updates based on comparison outcomes and expected scores.

## Outgoing

- **has value** P(w beats l)=1/(1+10^((R_l−R_w)/400)); R′_w=R_w+K(1−P), R′_l=R_l−K(1−P). · description · listing = F.4 · defaults = K=32, initial=1000. Equal ratings shift ±16. Example simulated results GPT-5 1043.7, Claude-3 1015.2, Llama-4 1000.7, Llama-3 940.4. Vote order affects sequential ratings; shuffle and average runs. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-716c982af9eb|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/llm-preference-leaderboard|Preference-based LLM leaderboard]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-9664912666f2|Raschka · Common approaches to model evaluation (PDF 402–421)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-elo-ratings|elo_ratings]] **implements** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-18f2c2a64aa3|Raschka · Common approaches to model evaluation (PDF 402–421)]]
