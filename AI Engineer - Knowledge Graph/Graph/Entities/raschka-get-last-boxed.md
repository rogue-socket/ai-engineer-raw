---
type: kg-entity
kg_id: raschka-get-last-boxed
entity_kind: implementation
aliases: ["get_last_boxed"]
tags: ["kg/implementation", "topic/reasoning-models"]
---
# get_last_boxed

Find the last LaTeX boxed expression, handling nested braces.

## Outgoing

- **has value** Find the last occurrence of the literal \boxed, skip whitespace, require an opening brace, scan with a nesting depth counter until the matching closing brace, and return the interior or None. The raw-string example keeps LaTeX backslashes literal and extracts \dfrac{14}{3}. · description · listing = 3.4 · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-7c4abbd59326|Raschka · Evaluating reasoning models (PDF 82–118)]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-extract-final-candidate|extract_final_candidate]] **uses** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-6cdd015f544c|Raschka · Evaluating reasoning models (PDF 82–118)]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/raschka-reasoningbook-listing-3-4|Listing 3.4 — Extracting answer boxes]] **contains** this entity · description · scope = Printed implementation or calculation in the listing. · [[AI Engineer - Knowledge Graph/Graph/Sources/raschka-reasoningbook-ch03#^a-8b8ba53c5d87|Raschka · Evaluating reasoning models (PDF 82–118)]]
