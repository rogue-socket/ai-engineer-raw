---
type: kg-entity
kg_id: raschka-render-math-prompt
entity_kind: implementation
aliases: ["render_prompt"]
tags: ["kg/implementation", "topic/context-engineering"]
---
# render_prompt

Format a math problem with a final boxed-answer instruction.

## Outgoing

- **has value** Wrap the problem with a request to put the final result on a separate line as \boxed{ANSWER}. The example returns 10 instead of the correct 14/3 when the base model is prompted in this format. Removing the template reportedly boosts base accuracy by 50% and reduces reasoning variant accuracy by 40%; the book discusses sensitivity to small changes and the possibility of true model errors despite successful parsing. · description · listing = 3.13 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-5fc623c866c3|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-build-distill-examples|build_examples]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch08#^a-c06fe0b47cc4|Raschka · Distilling reasoning models for efficient reasoning (PDF 292–329)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-13|Listing 3.13 — Function to render a prompt template for math evaluation]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-cd933c3c0d01|Raschka · Evaluating reasoning models (PDF 82–118)]]
