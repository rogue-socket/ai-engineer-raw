---
type: kg-entity
kg_id: ollama
entity_kind: technology
aliases: ["Ollama"]
tags: ["kg/technology", "topic/reasoning-models"]
---
# Ollama

Local LLM execution and REST API service.

## Outgoing

- **has value** The example runs gpt-oss:20b locally with Ollama/llama.cpp, approximately 14 GB storage and 13 GB RAM reported; a larger 120B variant needs more resources. Start Ollama application or ollama serve, normally on localhost:11434; check process via psutil and use alternate port if occupied. · description · listing = F.5 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-ffce0c54ad5b|Raschka · Common approaches to model evaluation (PDF 402–421)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-query-ollama|query_model]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-appf#^a-a09ece597a64|Raschka · Common approaches to model evaluation (PDF 402–421)]]
