---
type: kg-entity
kg_id: art-e-train
entity_kind: step
aliases: ["Train ART·E with GRPO"]
tags: ["kg/step", "topic/reinforcement-learning"]
---
# Train ART·E with GRPO

Tune Qwen2.5-14B on ART·E search attempts and correctness-weighted feedback.

## Outgoing

- **applies** [[AI Engineer - Knowledge Graph/Graph/Entities/grpo|Group Relative Policy Optimization]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-aab9dff0dc0a|How to Train Your Agent]]
- **has metric** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-search-turns|Email search turn count]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-872be92da13c|How to Train Your Agent]]
- **precedes** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-final-eval|Evaluate the trained ART·E agent]] · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-f9a2d5733cb9|How to Train Your Agent]]
- **produces** [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-trained-qwen|ART·E-tuned Qwen2.5-14B]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-4e4252988b77|How to Train Your Agent]]
- **supports** [[AI Engineer - Knowledge Graph/Graph/Entities/calibrated-abstention|Evidence-based abstention]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-eee5856efcbe|How to Train Your Agent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/qwen2-5-14b|Qwen2.5-14B]] · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-6f41b3a1ef94|How to Train Your Agent]]
- **uses** [[AI Engineer - Knowledge Graph/Graph/Entities/training-reward|Training reward]] · description · primary = Answer correctness · secondary = Fewer search turns and explicit abstention instead of a wrong answer. · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-2db311ff0c2f|How to Train Your Agent]]

## Incoming

- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-baseline-step|Establish prompted ART·E baseline]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-f00689e1e7b9|How to Train Your Agent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-generate-tasks|Generate tasks from email evidence]] **precedes** this entity · description · workflow = [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-f0f2f9c63638|How to Train Your Agent]]
- [[AI Engineer - Knowledge Graph/Graph/Entities/art-e-training-workflow|ART·E development and training workflow]] **has step** this entity · description · [[AI Engineer - Knowledge Graph/Graph/Sources/corbitt-art-e-2025#^a-6e9602355cf0|How to Train Your Agent]]
