---
type: concept
status: active
tags: ["kg/topic", "topic/search-recommendations", "topic/model-serving"]
---
# AI Search and Recommendation Systems

## Core idea

Production AI search and recommendation combines retrieval, relevance modeling, generation, and serving constraints.

## Entities and workflows

- [[AI Engineer - Knowledge Graph/Graph/Entities/netflix-discover-request-workflow|Netflix request workflow]] traces plan validation, tested fallbacks, limited member context, and page delivery.
- [[AI Engineer - Knowledge Graph/Graph/Entities/spotify-beam-workflow|Spotify personalized beam generation]] follows a user embedding into the input and generated IDs back into the catalog. [[AI Engineer - Knowledge Graph/Graph/Entities/pinterest-pin-sid|Pinterest Pin semantic IDs]] encode catalog items on the input side of journey generation.
- [[AI Engineer - Knowledge Graph/Graph/Entities/swiggy-food-dual-training|Swiggy's two-stage training]] links historical order data to domain adaptation, then curated pairs and live misses to contrastive tuning.
- [[AI Engineer - Knowledge Graph/Graph/Entities/cloudflare-zone-index-and-retrieve|Cloudflare site retrieval]] links zone provisioning and endpoint discovery to ranked excerpts from the site's index.

## Implications and trade-offs

Airbnb uses behavior-derived contrastive pairs for cold-start data; Swiggy uses small-model embeddings under a CPU latency budget; Netflix orchestrates existing recommenders; Cloudflare exposes searchable site content to agents; Spotify optimizes generative recommendation inference.

## Related concepts

- [[AI Engineer - Knowledge Graph/Concepts/Model Training Routing and Inference|Model Training Routing and Inference]]
- [[AI Engineer - Knowledge Graph/Concepts/Ontology-Based Semantic Layers|Ontology-Based Semantic Layers]]
- [[AI Engineer - Knowledge Graph/Concepts/Agent Evaluation and Observability|Agent Evaluation and Observability]]

## Sources by category

### AI Engineering

- [[AI Engineer - Structured/From Activity to Intent — Pinterest Engineering|From Activity to Intent — Pinterest Engineering]]
- [[AI Engineer - Structured/How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg|How Swiggy Uses SLMs to Improve Search — Gaurav Sen, AI Engg]]
- [[AI Engineer - Structured/Engineering AI Discover — Netflix Technology Blog|Engineering AI Discover — Netflix Technology Blog]]
- [[AI Engineer - Structured/Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering|Advancing Generative Recommendation Inference — Spotify Engineering and NVIDIA Engineering]]
- [[AI Engineer - Structured/CASTLE — Wendy Ran Wei, Airbnb|CASTLE — Wendy Ran Wei, Airbnb]]
- [[AI Engineer - Structured/Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare|Introducing Search for Agents — Celso Martinho, Gabriel Massadas, Nelson Duarte, Cloudflare]]
