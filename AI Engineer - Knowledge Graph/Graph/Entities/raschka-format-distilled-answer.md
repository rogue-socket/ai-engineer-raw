---
type: kg-entity
kg_id: raschka-format-distilled-answer
entity_kind: implementation
aliases: ["format_distilled_answer"]
tags: ["kg/implementation", "topic/post-training"]
---
# format_distilled_answer

Combine teacher thinking trace in delimiter tags with final response.

## Outgoing

- **has value** Require nonempty stripped message_content; strip teacher message_thinking and concatenate <think>trace</think>, blank line and content. Delimiters are optional for training and help interfaces separate reasoning from final response. · description · listing = 8.2 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-5fb6cae2c0fb|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-build-distill-examples|build_examples]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-520659e915f2|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-8-2|Listing 8.2 — Formatting teacher responses for distillation]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-5a08811a1b24|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
