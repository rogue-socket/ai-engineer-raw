"""Build and verify the Obsidian graph from source extraction notes."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import parse_qs, urlsplit


VAULT = Path(__file__).resolve().parents[2]
RAW = VAULT / "AI Engineer - Raw"
STRUCTURED = VAULT / "AI Engineer - Structured"
GRAPH = VAULT / "AI Engineer - Knowledge Graph" / "Graph"
SOURCES = GRAPH / "Sources"
ENTITIES = GRAPH / "Entities"
TOPICS = Path(__file__).with_name("topics.json")
MARKER = "## Source notes (verbatim)"
PAYLOAD = re.compile(r"<!-- kg-data\n(.*?)\n-->", re.S)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
PDF_PAGE = re.compile(r"^PDF page ([1-9][0-9]*)\b")

KINDS = {
    "activity", "agent", "artifact", "benchmark", "concept", "dataset",
    "environment", "event", "experiment", "implementation", "method", "metric",
    "model", "organization", "outcome", "person", "problem", "process", "result",
    "role", "rule", "state", "step", "system", "task", "technology",
}

STATUSES = {
    "definition", "description", "forecast", "hypothesis", "illustration",
    "inferred", "observation", "proposal", "recommendation", "reported",
    "requirement", "uncertain",
}

RELATIONS = {
    "addresses": "The subject addresses the object problem, task, or requirement.",
    "affiliated_with": "The subject has a documented affiliation with the object organization in the stated context.",
    "applies": "The subject applies the object method or rule.",
    "author_of": "The person authored the work.",
    "benchmarked_against": "A comparison evaluated the subject against the object.",
    "branches_to": "A workflow step can transfer control to the object step under the stated condition.",
    "causes": "The source supports a causal effect of the subject on the object.",
    "collaborates_with": "The subject and object work together on the stated project or task.",
    "compares": "A study or comparison includes the object method, artifact, or condition.",
    "consumes": "The subject uses the object as an input.",
    "contains": "The subject includes the object as content or a member.",
    "contradicts": "The subject conflicts with the object under overlapping conditions.",
    "contributes_to": "The subject is reported to contribute to the object outcome.",
    "depends_on": "The subject relies on the object to work or complete.",
    "enforces": "The subject operationally checks or imposes the object rule.",
    "evaluates": "The subject assesses the object.",
    "exposes": "The subject makes the object available through an interface.",
    "has_constraint": "The object limits or conditions the subject.",
    "has_metric": "The subject measures the object metric.",
    "has_outcome": "The subject yields the object observable outcome.",
    "has_part": "The object is a structural component of the subject.",
    "has_role": "The subject has the object role in the qualified context.",
    "has_step": "The subject process defines the object local step.",
    "has_value": "The subject has the object typed measurement under the stated conditions.",
    "implements": "The subject realizes the object method, contract, or design.",
    "instance_of": "The subject is a particular occurrence or member of the object type.",
    "invokes": "The step or system calls the object operation or agent.",
    "mitigates": "The subject reduces exposure to the object failure or risk.",
    "modifies": "The subject changes the object.",
    "observed_in": "The result or behavior was observed in the object experiment or setting.",
    "optimizes": "The subject seeks to improve the object artifact or objective.",
    "performs": "The actor or system carries out the object work.",
    "precedes": "The object step follows the subject step in the named workflow.",
    "produces": "The subject generates the object output.",
    "proposes": "The subject proposes the object artifact, approach, or change.",
    "publishes": "The organization publishes the object work.",
    "records": "The subject captures the object as retained data.",
    "repeats": "The subject transfers control back to the object local step under the stated condition.",
    "reported_by": "The object actor reports the subject result or claim.",
    "requires": "The object is a stated prerequisite or necessary input of the subject.",
    "runs_in": "The subject executes in the object environment.",
    "scores": "The subject assigns a score to the object.",
    "selects": "The subject chooses the object from available alternatives.",
    "subtype_of": "The subject is a more specific form of the object.",
    "supports": "The subject makes the object capability or practice possible.",
    "triggers": "The subject starts the object work under the stated condition.",
    "uses": "The subject operationally uses the object.",
    "validates": "The subject checks the object against a specified criterion.",
    "warns_about": "The subject advises care about the object failure mode or limitation.",
}

DISPOSITIONS = {"metadata", "navigation", "out_of_scope", "restatement", "unresolved"}


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def markdown_link(path, label=None, fragment=""):
    target = path.relative_to(VAULT).with_suffix("").as_posix()
    return f"[[{target}{fragment}|{label}]]" if label else f"[[{target}{fragment}]]"


def write(path, content):
    if path.exists() and path.read_text() == content:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(content)
    temporary.replace(path)


def source_path(name):
    path = RAW / (name if name.endswith(".md") else name + ".md")
    if path.parent == RAW and path.is_file():
        return path
    matches = sorted(p for p in RAW.glob("*.md") if name.casefold() in p.stem.casefold())
    if len(matches) != 1:
        raise ValueError(f"Expected one raw note for {name!r}, found {[p.stem for p in matches]}")
    return matches[0]


def source_parts(raw):
    structured = STRUCTURED / raw.name
    summary, marker, copied = structured.read_text().partition(MARKER)
    if not marker or copied.strip() != raw.read_text().strip():
        raise ValueError(f"Raw and embedded source differ for {raw.name}")
    # Ignore the generated link and its adjacent blank line when assigning locators.
    summary = re.sub(r"\n<!-- kg-source -->\n[^\n]*\n<!-- /kg-source -->\n", "", summary)
    return raw.read_text(), summary, structured


def spans(text, prefix):
    """Address Markdown paragraphs, list items, and contiguous table/code blocks."""
    result = {}
    heading = "Opening"
    buffer = []
    start = 1
    fence = None
    frontmatter = False

    def flush():
        if buffer:
            key = f"{prefix}{len(result) + 1:02}"
            result[key] = (heading, start, start + len(buffer) - 1, "\n".join(buffer))
            buffer.clear()

    for line_number, line in enumerate(text.splitlines(), 1):
        plain = line.strip()
        if prefix == "s" and plain == "---" and (line_number == 1 or frontmatter):
            frontmatter = not frontmatter
            continue
        if frontmatter:
            continue
        if fence:
            buffer.append(line)
            if plain.startswith(fence):
                fence = None
                flush()
            continue
        if plain.startswith(("```", "~~~")):
            flush()
            fence = plain[:3]
            start = line_number
            buffer.append(line)
            continue
        match = re.match(r"^#{1,6}\s+(.+)", plain)
        if match:
            flush()
            heading = match[1]
            continue
        if not plain or plain == "---":
            flush()
            continue
        if re.match(r"^(?:[-+*]|\d+[.)])\s", plain):
            flush()
        if not buffer:
            start = line_number
        buffer.append(line)
    flush()
    return result


def source_spans(raw):
    raw_text, summary, _ = source_parts(raw)
    return spans(raw_text, "r") | spans(summary, "s")


def inspect_source(name, start, count, layer):
    raw = source_path(name)
    print(raw.name)
    selected = [(key, span) for key, span in source_spans(raw).items() if layer == "both" or key.startswith(layer)]
    for key, (heading, first, last, text) in selected[start - 1:start - 1 + count]:
        print(f"\n{key} [{first}–{last}] {heading}\n{text}")
    print(f"\n{len(selected)} spans in {layer}")


def source_key(url, source_id):
    if not url:
        return source_id
    parsed = urlsplit(url)
    host = (parsed.hostname or "").removeprefix("www.")
    if host == "youtu.be":
        return f"youtube:{parsed.path.strip('/')}"
    if host == "youtube.com" and parse_qs(parsed.query).get("v"):
        return f"youtube:{parse_qs(parsed.query)['v'][0]}"
    return host + parsed.path.rstrip("/")


def document_key(record):
    if "pdf" in record:
        return "pdf:" + record["pdf"]["sha256"]
    return source_key(record.get("url"), record["id"])


def encoded(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True)


def read_extractions():
    records = {}
    for path in sorted(SOURCES.glob("*.md")):
        match = PAYLOAD.search(path.read_text())
        if not match:
            raise ValueError(f"Missing extraction data in {path.name}")
        record = json.loads(match[1])
        if path.stem != record["id"]:
            raise ValueError(f"Mismatched source ID in {path.name}")
        records[path.stem] = record
    return records


def entity_registry(records):
    entities = {}
    for record in records.values():
        for identifier, definition in record["entities"].items():
            if not SLUG.fullmatch(identifier) or not 3 <= len(definition) <= 4:
                raise ValueError(f"Invalid entity declaration {identifier}: {definition}")
            label, kind, description = definition[:3]
            if kind not in KINDS or not label.strip() or not description.strip():
                raise ValueError(f"Invalid entity kind or label for {identifier}")
            if identifier in entities and entities[identifier] != definition:
                raise ValueError(f"Conflicting declarations for {identifier}")
            entities[identifier] = definition
    return entities


def topic_tags(records, entities):
    catalog = json.loads(TOPICS.read_text())
    patterns = {topic: re.compile(pattern) for topic, pattern in catalog["patterns"].items()}

    def matching_topics(identifier, label):
        words = " ".join(re.findall(r"[a-z0-9]+", f"{identifier} {label}".lower()))
        return [topic for topic, pattern in patterns.items() if pattern.search(words)][:3]

    def prefix(topics):
        return [f"topic/{topic}" for topic in topics]

    for group in ("sources", "entities"):
        for identifier, topics in catalog[group].items():
            if not topics or len(topics) != len(set(topics)) or set(topics) - patterns.keys():
                raise ValueError(f"Invalid topic tags for {identifier}: {topics}")
    source_topics = {}
    origin_topics = {}
    for identifier, record in sorted(records.items()):
        topics = catalog["sources"].get(identifier) or matching_topics(identifier, record["title"])
        source_topics[identifier] = prefix(topics)
        if topics:
            for entity in record["entities"]:
                origin_topics.setdefault(entity, topics[:1])
    entity_topics = {}
    for identifier, definition in entities.items():
        topics = catalog["entities"].get(identifier) or matching_topics(identifier, definition[0])
        entity_topics[identifier] = prefix(topics or origin_topics.get(identifier, []))
    return source_topics, entity_topics


def claims(record):
    for row in record["claims"]:
        if len(row) not in (5, 6):
            raise ValueError(f"Malformed claim in {record['id']}: {row}")
        subject, relation, target, status, evidence = row[:5]
        qualifiers = row[5] if len(row) == 6 else {}
        identity = digest(encoded([record["id"], subject, relation, target, status, qualifiers]))[:12]
        yield f"a-{identity}", subject, relation, target, status, evidence, qualifiers


def validate_record(record, entities):
    identifier = record["id"]
    if not SLUG.fullmatch(identifier):
        raise ValueError(f"Invalid source ID {identifier}")
    raw = source_path(record["raw"])
    if raw.name != record["raw"]:
        raise ValueError(f"Use the exact raw filename for {identifier}")
    raw_text, summary, _ = source_parts(raw)
    if record["raw_sha256"] != digest(raw_text) or record["summary_sha256"] != digest(summary):
        raise ValueError(f"Source version changed for {identifier}")
    if not record["title"].strip() or record["source_kind"] not in {"article", "talk", "workshop", "analysis", "synthesis", "book"}:
        raise ValueError(f"Invalid source metadata for {identifier}")
    if record.get("url") and urlsplit(record["url"]).scheme not in {"https", "http"}:
        raise ValueError(f"Invalid source URL for {identifier}")
    for related in record.get("related_sources", []):
        if not related["title"] or urlsplit(related["url"]).scheme not in {"https", "http"}:
            raise ValueError(f"Invalid related source for {identifier}")
    span_map = source_spans(raw)
    coverage = defaultdict(list)
    seen = set()
    for claim_id, subject, relation, target, status, evidence, qualifiers in claims(record):
        if claim_id in seen:
            raise ValueError(f"Duplicate assertion {claim_id} in {identifier}")
        seen.add(claim_id)
        if not isinstance(qualifiers, dict) or relation not in RELATIONS or status not in STATUSES:
            raise ValueError(f"Invalid assertion structure {claim_id} in {identifier}")
        if subject not in entities:
            raise ValueError(f"Unknown subject {subject} in {identifier}")
        if isinstance(target, str):
            if target not in entities:
                raise ValueError(f"Unknown object {target} in {identifier}")
        elif not isinstance(target, dict) or set(target) - {"value", "datatype", "unit", "original"} or not {"value", "datatype"} <= target.keys():
            raise ValueError(f"Invalid typed value {target} in {identifier}")
        if not evidence or len(evidence) != len(set(evidence)):
            raise ValueError(f"Missing or repeated evidence for {claim_id} in {identifier}")
        for key in evidence:
            if key not in span_map:
                raise ValueError(f"Unknown evidence {key} in {identifier}")
            coverage[key].append(claim_id)
        if status == "inferred" and not qualifiers.get("reasoning"):
            raise ValueError(f"Inference without reasoning in {identifier}: {claim_id}")
        if relation == "has_step" and (not isinstance(target, str) or entities[target][1] != "step"):
            raise ValueError(f"Process step must identify a local step in {identifier}: {claim_id}")
        if relation in {"precedes", "branches_to", "repeats"}:
            if not qualifiers.get("workflow") or qualifiers["workflow"] not in entities:
                raise ValueError(f"Order and control-flow edges must name a known workflow in {identifier}")
            if not isinstance(target, str) or any(entities[x][1] != "step" for x in (subject, target)):
                raise ValueError(f"Control-flow endpoints must be local steps in {identifier}")
            if relation != "precedes" and not qualifiers.get("condition"):
                raise ValueError(f"Conditional control flow without a condition in {identifier}")
    dispositions = record.get("dispositions", {})
    for key, details in dispositions.items():
        if key not in span_map or key in coverage:
            raise ValueError(f"Invalid or duplicate coverage disposition {key} in {identifier}")
        if len(details) != 2 or details[0] not in DISPOSITIONS or not details[1].strip():
            raise ValueError(f"Unexplained disposition {key} in {identifier}")
    missing = set(span_map) - coverage.keys() - dispositions.keys()
    if missing:
        raise ValueError(f"Unreviewed spans in {identifier}: {', '.join(sorted(missing))}")
    if not seen:
        raise ValueError(f"No assertions in {identifier}")
    return span_map, coverage


def entity_link(identifier, entities):
    return markdown_link(ENTITIES / f"{identifier}.md", entities[identifier][0])


def object_label(target, entities):
    if isinstance(target, str):
        return entity_link(target, entities)
    value = str(target["value"])
    return f"{value} {target['unit']}" if target.get("unit") else value


def qualifier_text(qualifiers, entities):
    return " · ".join(
        f"{key.replace('_', ' ')} = {entity_link(value, entities) if isinstance(value, str) and value in entities else value}"
        for key, value in qualifiers.items()
    )


def render_source(record, entities, topics):
    span_map, coverage = validate_record(record, entities)
    raw = source_path(record["raw"])
    structured = STRUCTURED / raw.name
    pdf = record.get("pdf")
    lines = [
        "---",
        "type: kg-source",
        f"kg_id: {record['id']}",
        f"document_key: {encoded(document_key(record))}",
        f"raw_sha256: {record['raw_sha256']}",
        f"summary_sha256: {record['summary_sha256']}",
        f"source_kind: {record['source_kind']}",
        f"tags: {encoded(['kg/source', 'source/' + record['source_kind'], *topics])}",
        f"source_url: {encoded(record.get('url'))}",
        f"published: {encoded(record.get('published'))}",
        "---",
        f"# {record['title']}",
        "",
        f"{markdown_link(raw, 'Raw note')} · {markdown_link(structured, 'Structured note')}",
        "",
        *([f"[[{pdf['path']}#page={pdf['first']}|PDF pages {pdf['first']}–{pdf['last']}]]", ""] if pdf else []),
        *([f"[Published source]({record['url']})", ""] if record.get("url") else []),
        *[f"- [{source['title']}]({source['url']})" for source in record.get("related_sources", [])],
        *([""] if record.get("related_sources") else []),
        "## Assertions",
        "",
    ]
    for identity, subject, relation, target, status, evidence, qualifiers in claims(record):
        refs = " ".join(f"[[#Evidence {key}|{key}]]" for key in evidence)
        context = f" · {qualifier_text(qualifiers, entities)}" if qualifiers else ""
        lines.append(
            f"- {entity_link(subject, entities)} **{relation.replace('_', ' ')}** "
            f"{object_label(target, entities)} · {status}{context} · {refs} ^{identity}"
        )
    lines.extend(["", "## Coverage", ""])
    for key, (heading, first, last, _) in span_map.items():
        level = "Raw" if key.startswith("r") else "Structured"
        if key in coverage:
            refs = " ".join(f"[[#^{identity}|{identity}]]" for identity in coverage[key])
            disposition = f"[[#Evidence {key}|evidence]] for {refs}"
        else:
            state, why = record["dispositions"][key]
            disposition = f"{state.replace('_', ' ')} · {why}"
        lines.append(f"- {key} · {level} {first}–{last} · {heading} · {disposition}")
    for key, (heading, first, last, passage) in span_map.items():
        if key not in coverage:
            continue
        origin = raw if key.startswith("r") else structured
        excerpt = passage.replace("[[", "[\u200b[")
        locator = PDF_PAGE.match(heading) if pdf and key.startswith("r") else None
        page_link = f" · [[{pdf['path']}#page={locator[1]}|PDF page {locator[1]}]]" if locator else ""
        lines.extend([
            "", f"### Evidence {key}", "",
            f"{markdown_link(origin, 'Source note')} · {heading} · lines {first}–{last}{page_link}", "",
            *[f"> {line}" if line else ">" for line in excerpt.splitlines()],
        ])
    lines.extend(["", "<!-- kg-data", json.dumps(record, ensure_ascii=False, indent=2).replace("-->", "--\\u003e"), "-->", ""])
    return "\n".join(lines)


def entity_views(records, entities, topics):
    edges = defaultdict(dict)
    for source_id, record in records.items():
        path = SOURCES / f"{source_id}.md"
        work = document_key(record)
        for claim in claims(record):
            identity, subject, relation, target, status, _, qualifiers = claim
            citation = markdown_link(path, record["title"], f"#^{identity}")
            context = f" · {qualifier_text(qualifiers, entities)}" if qualifiers else ""
            outgoing = (
                f"- **{relation.replace('_', ' ')}** {object_label(target, entities)} · {status}{context} · {citation}"
            )
            # Matching assertions in editions of the same work share a line and retain each locator.
            signature = encoded([work, subject, relation, target, status, qualifiers])
            group = edges[subject, "Outgoing"]
            group[signature] = group[signature] + " · " + citation if signature in group else outgoing
            if isinstance(target, str):
                incoming = (
                    f"- {entity_link(subject, entities)} **{relation.replace('_', ' ')}** this entity · {status}{context} · {citation}"
                )
                group = edges[target, "Incoming"]
                group[signature] = group[signature] + " · " + citation if signature in group else incoming
    for identifier, definition in sorted(entities.items()):
        label, kind, description = definition[:3]
        aliases = [label, *(definition[3] if len(definition) == 4 else [])]
        lines = [
            "---", "type: kg-entity", f"kg_id: {identifier}", f"entity_kind: {kind}",
            f"aliases: {encoded(list(dict.fromkeys(aliases)))}",
            f"tags: {encoded(['kg/' + kind, *topics[identifier]])}", "---",
            f"# {label}", "", description,
        ]
        for direction in ("Outgoing", "Incoming"):
            if edges[identifier, direction]:
                lines.extend(["", f"## {direction}", "", *sorted(edges[identifier, direction].values())])
        yield ENTITIES / f"{identifier}.md", "\n".join(lines) + "\n"


def source_index(records, entities, topics):
    extracted = {record["raw"] for record in records.values()}
    pending = sorted(p for p in RAW.glob("*.md") if p.name not in extracted)
    lines = [
        "# Source extractions", "",
        f"{len(extracted)} source-note editions extracted. {len(pending)} pending.", "",
        "## Browse by topic tag", "",
        "Click a topic tag to find related notes. Counts below are for entity notes.", "",
    ]
    counts = Counter(tag for group in topics.values() for tag in group)
    lines += [f"- #{tag} · {count} entities" for tag, count in sorted(counts.items())]
    lines.extend(["", "## Extracted sources", ""])
    for record in sorted(records.values(), key=lambda item: item["title"].casefold()):
        link = markdown_link(SOURCES / f"{record['id']}.md", record["title"])
        unresolved = sum(state == "unresolved" for state, _ in record["dispositions"].values())
        status = f" · {unresolved} passages awaiting review" if unresolved else ""
        lines.append(f"- {link} · {len(record['claims'])} assertions{status}")
    if pending:
        lines.extend(["", "## Pending", "", *[f"- {markdown_link(p)}" for p in pending]])
    lines.extend(["", "## Entity directory", ""])
    for kind in sorted({definition[1] for definition in entities.values()}):
        group = [identifier for identifier, definition in entities.items() if definition[1] == kind]
        lines.extend([f"### {kind.title()}", ""])
        lines.extend(f"- {entity_link(identifier, entities)}" for identifier in sorted(group))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def relation_reference():
    lines = ["# Relation vocabulary", ""]
    lines.extend(f"- `{key}` · {description}" for key, description in sorted(RELATIONS.items()))
    return "\n".join(lines) + "\n"


def structured_link(record):
    path = STRUCTURED / record["raw"]
    _, summary, _ = source_parts(RAW / record["raw"])
    _, _, copied = path.read_text().partition(MARKER)
    link = markdown_link(SOURCES / f"{record['id']}.md", "Entities, relations, and evidence")
    return path, f"{summary}\n<!-- kg-source -->\n{link}\n<!-- /kg-source -->\n{MARKER}{copied}"


def rendered(records, entities):
    source_topics, entity_topics = topic_tags(records, entities)
    yield GRAPH / "Source Extractions.md", source_index(records, entities, entity_topics)
    yield GRAPH / "Relation Vocabulary.md", relation_reference()
    yield from entity_views(records, entities, entity_topics)
    for record in records.values():
        yield SOURCES / f"{record['id']}.md", render_source(record, entities, source_topics[record["id"]])
        yield structured_link(record)


def add_extractions(records, path):
    incoming = json.loads(path.read_text())
    if isinstance(incoming, dict):
        incoming = [incoming]
    for record in incoming:
        raw_text, summary, _ = source_parts(source_path(record["raw"]))
        record["raw_sha256"] = digest(raw_text)
        record["summary_sha256"] = digest(summary)
        records[record["id"]] = record
    validate_collection(records)
    for destination, content in rendered(records, entity_registry(records)):
        write(destination, content)
    print(f"Saved {len(incoming)} extraction(s). Total {len(records)}.")


def validate_collection(records):
    entities = entity_registry(records)
    raw_names = set()
    membership = defaultdict(set)
    flows = defaultdict(list)
    pdf_hashes = {}
    for record in records.values():
        if record["raw"] in raw_names:
            raise ValueError(f"Multiple extractions for {record['raw']}")
        raw_names.add(record["raw"])
        span_map, _ = validate_record(record, entities)
        if pdf := record.get("pdf"):
            path = VAULT / pdf["path"]
            if not path.resolve().is_relative_to(VAULT) or path.suffix.lower() != ".pdf":
                raise ValueError(f"Use a vault PDF attachment in {record['id']}")
            if path not in pdf_hashes:
                with path.open("rb") as original:
                    pdf_hashes[path] = hashlib.file_digest(original, "sha256").hexdigest()
            if pdf_hashes[path] != pdf["sha256"]:
                raise ValueError(f"PDF checksum differs in {record['id']}")
            pages = {int(match[1]) for ref, span in span_map.items()
                     if ref.startswith("r") and (match := PDF_PAGE.match(span[0]))}
            if pages != set(range(pdf["first"], pdf["last"] + 1)) or not pages:
                raise ValueError(f"PDF evidence pages differ from the declared range in {record['id']}")
        for _, subject, relation, target, _, _, qualifiers in claims(record):
            if relation == "has_step":
                membership[subject].add(target)
            if relation in {"precedes", "branches_to", "repeats"}:
                flows[qualifiers["workflow"]].append((subject, relation, target))
    for workflow, edges in flows.items():
        ordered = defaultdict(set)
        for first, relation, second in edges:
            if not {first, second} <= membership[workflow]:
                raise ValueError(f"Control flow crosses a workflow boundary: {workflow}, {first}, {second}")
            if relation == "precedes":
                ordered[first].add(second)
        for first in ordered:
            seen = set()
            next_steps = list(ordered[first])
            while next_steps:
                step = next_steps.pop()
                if step == first:
                    raise ValueError(f"Precedence cycle in {workflow}; use an explicit repeat edge")
                if step not in seen:
                    seen.add(step)
                    next_steps.extend(ordered.get(step, ()))
    return entities, raw_names


def verify(records, complete):
    entities, raw_names = validate_collection(records)
    linked_entities = set()
    for record in records.values():
        for _, subject, _, target, _, _, _ in claims(record):
            linked_entities.add(subject)
            if isinstance(target, str):
                linked_entities.add(target)
    if unlinked := entities.keys() - linked_entities:
        raise ValueError(f"Entities without typed relationships: {', '.join(sorted(unlinked))}")
    for path, content in rendered(records, entities):
        if not path.is_file() or path.read_text() != content:
            raise ValueError(f"Stale or missing graph view: {path.relative_to(VAULT)}")
    for directory, expected in ((SOURCES, records), (ENTITIES, entities)):
        extras = {path.stem for path in directory.glob("*.md")} - expected.keys()
        if extras:
            raise ValueError(f"Unregistered notes in {directory.name}: {sorted(extras)}")
    raw_files = {p.name for p in RAW.glob("*.md")}
    structured_files = {p.name for p in STRUCTURED.glob("*.md")}
    if raw_files != structured_files:
        raise ValueError(f"Unpaired source notes: {sorted(raw_files ^ structured_files)}")
    pending = raw_files - raw_names
    if complete and pending:
        raise ValueError(f"{len(pending)} source editions still pending")
    if complete:
        unresolved = sum(
            state == "unresolved"
            for record in records.values()
            for state, _ in record["dispositions"].values()
        )
        if unresolved:
            raise ValueError(f"{unresolved} source passages awaiting review")
    total_claims = sum(len(record["claims"]) for record in records.values())
    print(f"Verified {len(raw_names)}/{len(raw_files)} editions, {len(entities)} entities, {total_claims} assertions.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    inspect = commands.add_parser("inspect", help="Show evidence spans for a source edition")
    inspect.add_argument("name")
    inspect.add_argument("--layer", choices=["r", "s", "both"], default="r")
    inspect.add_argument("--start", type=int, default=1)
    inspect.add_argument("--count", type=int, default=12)
    add = commands.add_parser("add", help="Import source extraction records from a JSON array")
    add.add_argument("path", type=Path)
    check = commands.add_parser("verify", help="Check source coverage and rendered graph integrity")
    check.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    if args.command == "inspect":
        inspect_source(args.name, args.start, args.count, args.layer)
    elif args.command == "add":
        add_extractions(read_extractions(), args.path)
    else:
        verify(read_extractions(), args.complete)


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError) as error:
        raise SystemExit(str(error))
