# Extraction rules

## Sources and coverage

- Give each source edition a stable ID and retain its original link, publication date when known, content hashes, and links to the raw and structured notes. Editions that cite the same work share a document key so they can be treated as one source when comparing evidence.
- Use a raw passage as the closest available vault evidence. Use a structured passage for a distinct interpretation or result it adds, and keep that distinction explicit. Source headings, line ranges, and excerpts remain clickable in each extraction note.
- Carry headings, table headers and footnotes, figure labels, and transcript timestamps into claims when they affect meaning. Flag any unavailable or ambiguous evidence whose resolution could change a material claim.
- Review every addressed passage. Map its material content to claims or record a reason for exclusion. Metadata, navigation, restatements, out-of-scope material, and unresolved evidence each have a disposition. A passage with additional conditions, limitations, or examples needs those captured before it counts as covered.
- For PDFs, preserve the supplied file with a checksum and record the physical page range and printed labels. Keep text blocks, coordinates, and visual locations with their page links. Check equations, diagrams, and tables against the rendered original when the text layer is ambiguous. The [[Graph/Books/Sutton and Barto — Reinforcement Learning|textbook coverage index]] tracks page inventory and claim review.

## Identity and abstraction

- Assign a reusable ID, label, kind, and definition to each entity. Keep aliases on the same entity when identity is established. Use separate IDs for a method, a software implementation, a named version, and a particular experiment or run when their claims differ.
- Scope roles to the activity or relationship that assigns them. Distinguish a reusable activity from a local process step and from the event of that step executing in a particular run.
- A concept can participate in a high-level assertion and expand into an internal graph. Use `has_step` to connect a process to local steps and `invokes` to link a step to a reusable activity. For example, [[Graph/Entities/gepa|GEPA]] includes [[Graph/Entities/gepa-candidate-evaluation|candidate evaluation]], which invokes [[Graph/Entities/score-rollout|scoring a rollout]]. The [[Graph/Entities/ttt-score-game|tic-tac-toe scoring step]] invokes the same activity in a different workflow.
- Expand when internal interactions answer a question about how a concept works. Connect inputs, outputs, and state changes with typed relations. Record supported order, branching, retries, and loop conditions at the level of the local workflow.
- Give a measurement or comparison an entity when several participants or variables must stay together. Connect the methods, dataset, metric, and numbers to the experiment and record the condition for each value.

## Tags

- Use `kg/<kind>` to identify what a graph node is and `topic/<subject>` to indicate what it covers. Evidence notes also use `source/<kind>` for formats such as talks and articles.
- Maintain topic names, source assignments, and exceptions in `Graph Tools/topics.json`. The renderer uses specific entity names first and the declaring source’s main topic as a fallback. Regenerate the notes after changing the assignments.

## Claims and evidence

- Use directional predicates from [[Graph/Relation Vocabulary]]. Keep composition, membership, chronology, dependency, and causation distinct.
- Label whether a source defines, describes, observes, reports, illustrates, proposes, hypothesizes, recommends, requires, or forecasts a claim. Preserve negation, uncertainty, and conditions as qualifiers. Record explicit reasoning for an inference and its supporting evidence.
- Record who asserted a claim, including when a speaker cites a different author, experiment, or organization. Use separate fields for when a statement was published, when an event occurred, and when a claim applies if those dates differ.
- Keep reported values, units, metrics, scope, and baseline together. Retain approximations as approximations. Store missing information as unknown where it matters.
- Keep competing claims and corrections with their own evidence and scope. A consensus or contradiction requires comparing claims about the same referent under overlapping conditions.

## Verification

- Open an entity note to inspect its incoming and outgoing assertions. Follow the evidence link to the source assertion and the passage links to the evidence. The shared [[Graph/Entities/score-rollout|rollout scoring activity]] shows how to trace a mechanism across two source editions.
- The extraction note stores its data in a hidden Markdown comment. The source and entity notes are ordinary Obsidian notes. The entity views are generated from source records so the displayed relationships and their evidence stay aligned.
- The validator checks data and views. Review the evidence against the assertion to check meaning, completeness, and the level of abstraction.
- Check fidelity in both directions. Trace each claim to its evidence, then review each material passage for surviving claims, scope, and examples. Test that the top-level concept and its expanded graph answer the questions the source supports.
- Use `verify` for graph and evidence integrity and `verify --complete` for the additional check that every edition and passage has been handled.

```sh
python3 'AI Engineer - Knowledge Graph/Graph Tools/kg.py' verify
python3 'AI Engineer - Knowledge Graph/Graph Tools/kg.py' verify --complete
```
