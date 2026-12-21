"""Read-only entity, assertion, and evidence retrieval for graph conversations."""

import argparse
import json
import re

import kg


STOP_WORDS = set("a an and are as be by can does for from how i in is it of on or that the to what when which who why with".split())


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.casefold())) - STOP_WORDS


def page(items, args):
    end = args.offset + args.limit
    return {"total": len(items), "next_offset": end if end < len(items) else None,
            "results": items[args.offset:end]}


def entity(identifier, entities):
    label, kind, description, *aliases = entities[identifier]
    return {"id": identifier, "label": label, "kind": kind, "definition": description,
            "aliases": aliases[0] if aliases else []}


def assertion(record, claim, entities):
    identity, subject, relation, target, status, refs, qualifiers = claim
    return {"id": identity, "source": record["id"], "title": record["title"],
            "subject": subject, "subject_label": entities[subject][0], "relation": relation,
            "target": target, "target_label": entities[target][0] if isinstance(target, str) else None,
            "status": status, "qualifiers": qualifiers, "evidence_refs": refs}


def search(args, records, entities):
    query = words(args.query)
    matches = []
    if args.claims:
        for record in records.values():
            for claim in kg.claims(record):
                item = assertion(record, claim, entities)
                score = len(query & words(json.dumps(item, ensure_ascii=False)))
                if score:
                    matches.append((score, item))
    else:
        for identifier in entities:
            item = entity(identifier, entities)
            names = [identifier, item["label"], *item["aliases"]]
            name_words = set().union(*(words(name) for name in names))
            exact = any(query == words(name) for name in names)
            score = 100 * exact + 5 * len(query & name_words) + len(query & words(item["definition"]))
            if score:
                matches.append((score, item))
    matches.sort(key=lambda match: (-match[0], match[1]["id"]))
    return page([item for _, item in matches], args)


def expand(args, records, entities):
    unknown = set(args.entities) - entities.keys()
    if unknown:
        raise ValueError(f"Unknown entities: {', '.join(sorted(unknown))}")
    if args.source and args.source not in records:
        raise ValueError(f"Unknown source: {args.source}")
    edges = []
    for record in records.values():
        if args.source and record["id"] != args.source:
            continue
        for claim in kg.claims(record):
            _, subject, relation, target, *_ = claim
            outgoing = subject in args.entities and args.direction in ("out", "both")
            incoming = isinstance(target, str) and target in args.entities and args.direction in ("in", "both")
            if (outgoing or incoming) and (not args.relation or relation in args.relation):
                edges.append(assertion(record, claim, entities))
    return {"entities": [entity(identifier, entities) for identifier in args.entities],
            **page(edges, args)}


def evidence(args, records, entities):
    if args.source not in records:
        raise ValueError(f"Unknown source: {args.source}")
    record = records[args.source]
    claim = next((claim for claim in kg.claims(record) if claim[0] == args.assertion), None)
    if claim is None:
        raise ValueError(f"Unknown assertion in {args.source}: {args.assertion}")
    raw = kg.source_path(record["raw"])
    raw_text, summary, _ = kg.source_parts(raw)
    if record["raw_sha256"] != kg.digest(raw_text) or record["summary_sha256"] != kg.digest(summary):
        raise ValueError(f"Source version changed for {args.source}")
    spans = kg.spans(raw_text, "r") | kg.spans(summary, "s")
    refs = args.ref or claim[5]
    if set(refs) - set(claim[5]):
        raise ValueError("Requested references are not attached to this assertion")
    source_note = kg.SOURCES / f"{args.source}.md"
    lines = source_note.read_text().splitlines()
    assertion_line = next(i for i, line in enumerate(lines, 1) if line.endswith(f"^{claim[0]}"))
    locations = {line.removeprefix("### Evidence "): i for i, line in enumerate(lines, 1)
                 if line.startswith("### Evidence ")}
    passages = []
    for ref in refs:
        heading, first, last, passage = spans[ref]
        item = {"ref": ref, "heading": heading, "source_lines": [first, last],
                "layer": "raw" if ref.startswith("r") else "structured",
                "citation_line": locations[ref], "text": passage}
        locator = kg.PDF_PAGE.match(heading) if record.get("pdf") and ref.startswith("r") else None
        if locator:
            item["pdf"] = {"path": record["pdf"]["path"], "page": int(locator[1])}
        passages.append(item)
    if args.query:
        terms = words(args.query)
        passages.sort(key=lambda item: -len(terms & words(item["text"])))
    return {"assertion": assertion(record, claim, entities), "citation_path": str(source_note),
            "assertion_line": assertion_line, **page(passages, args)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    seeds = commands.add_parser("search", help="Rank entity names, aliases, or assertion text")
    seeds.add_argument("query")
    seeds.add_argument("--claims", action="store_true")
    neighbors = commands.add_parser("expand", help="Traverse typed incoming and outgoing edges")
    neighbors.add_argument("entities", nargs="+")
    neighbors.add_argument("--direction", choices=["in", "out", "both"], default="both")
    neighbors.add_argument("--relation", choices=sorted(kg.RELATIONS), action="append")
    neighbors.add_argument("--source")
    support = commands.add_parser("evidence", help="Read original passages linked to an assertion")
    support.add_argument("source")
    support.add_argument("assertion")
    support.add_argument("--ref", action="append")
    support.add_argument("--query", help="Rank attached passages by matching terms")
    for command, limit in ((seeds, 8), (neighbors, 8), (support, 3)):
        command.add_argument("--limit", type=int, default=limit)
        command.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()
    if args.limit < 1 or args.offset < 0:
        parser.error("limit must be positive and offset nonnegative")
    try:
        records = kg.read_extractions()
        entities = kg.entity_registry(records)
        handler = {"search": search, "expand": expand, "evidence": evidence}[args.command]
        print(json.dumps(handler(args, records, entities), ensure_ascii=False, indent=2))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
