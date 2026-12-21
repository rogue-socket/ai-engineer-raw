"""Import reviewed textbook claims with PDF-page and text-block references."""

import argparse
import json
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import kg
import rlbook


BLOCK = re.compile(r"^PDF page (\d+) · book page (.*?) · (b\d+|visual evidence)$")


def chapter_record(draft, rows, pdf_hash, previous=None):
    chunk = draft["chunk"]
    first, last, _, title = next(scope for scope in rlbook.RANGES if scope[2] == chunk)
    raw = rlbook.source_name(chunk, title)
    spans = kg.source_spans(kg.RAW / raw)
    anchors = {}
    for ref, (heading, _, _, _) in spans.items():
        if ref.startswith("r") and (match := BLOCK.fullmatch(heading)):
            block = "visual" if match[3] == "visual evidence" else match[3]
            anchors[f"{match[1]}.{block}"] = ref
    assertions = previous["claims"].copy() if previous else []
    by_identity = {
        kg.encoded([*row[:4], row[5] if len(row) == 6 else {}]): index
        for index, row in enumerate(assertions)
    }
    for subject, relation, target, status, evidence, *qualifiers in draft["claims"]:
        refs = list(dict.fromkeys(anchors[key] for key in evidence.split()))
        assertion = [subject, relation, target, status, refs, *qualifiers]
        identity = kg.encoded([*assertion[:4], qualifiers[0] if qualifiers else {}])
        if identity in by_identity:
            index = by_identity[identity]
            row = assertions[index]
            assertions[index] = [*row[:4], list(dict.fromkeys(row[4] + refs)), *row[5:]]
        else:
            by_identity[identity] = len(assertions)
            assertions.append(assertion)
    claimed = {ref for assertion in assertions for ref in assertion[4]}
    block_heights = {
        f"{entry['page']}.{block['id']}": block["bbox"][1]
        for entry in rows[first - 1:last] for block in entry["blocks"]
    }
    unresolved = ("unresolved", "Original evidence preserved. Semantic coverage is awaiting review.")
    dispositions = {}
    for anchor, ref in anchors.items():
        if ref in claimed:
            continue
        page = int(anchor.split(".")[0])
        if page in rlbook.BLANK_PAGES:
            dispositions[ref] = ("metadata", "The original rendered page was visually verified as blank.")
        elif page <= 12:
            dispositions[ref] = ("metadata", "Front-matter publication, dedication or contents evidence preserved.")
        elif block_heights.get(anchor, 100) < 60:
            dispositions[ref] = ("navigation", "Running heading or folio retained at its original page.")
        else:
            prior = previous["dispositions"].get(ref, unresolved) if previous else unresolved
            dispositions[ref] = draft.get("dispositions", {}).get(anchor, prior)
    for ref in spans:
        if ref.startswith("s"):
            dispositions[ref] = ("navigation", "Book index or original PDF link.")
    return {
        "id": rlbook.source_id(chunk),
        "raw": raw,
        "title": f"Sutton and Barto · {title} (PDF {first}–{last})",
        "pdf": {"path": rlbook.PDF.relative_to(kg.VAULT).as_posix(), "sha256": pdf_hash, "first": first, "last": last},
        "source_kind": "book",
        "published": "2018",
        "entities": (previous["entities"] if previous else {}) | draft["entities"],
        "claims": assertions,
        "dispositions": dispositions,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extend", action="store_true", help="Add claims to the existing chapter extractions")
    args = parser.parse_args()
    drafts = json.load(sys.stdin)
    records = kg.read_extractions()
    rows = rlbook.read_inventory()
    pdf_hash = rlbook.checksum(rlbook.PDF)
    with TemporaryDirectory(prefix="rlbook-graph-import-") as temp:
        incoming = Path(temp) / "records.json"
        updated = [
            chapter_record(draft, rows, pdf_hash, records.get(rlbook.source_id(draft["chunk"])) if args.extend else None)
            for draft in drafts
        ]
        incoming.write_text(json.dumps(updated, ensure_ascii=False))
        kg.add_extractions(records, incoming)
    rlbook.index()


if __name__ == "__main__":
    main()
