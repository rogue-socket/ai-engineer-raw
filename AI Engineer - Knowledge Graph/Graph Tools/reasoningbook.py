"""Preserve and index Sebastian Raschka's Build a Reasoning Model (From Scratch)."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import shutil
import sys
from tempfile import TemporaryDirectory

import kg
from rlbook import bbox, checksum


TITLE = "Build a Reasoning Model (From Scratch)"
AUTHOR = "Sebastian Raschka"
PREFIX = "raschka-reasoningbook"
PDF = kg.VAULT / "AI Engineer - Attachments" / f"{TITLE}.pdf"
LEDGER = PDF.with_suffix(".pages.jsonl")
BOOK = kg.GRAPH / "Books" / "Raschka — Build a Reasoning Model.md"
PAGES = 440
RANGES = [
    (1, 25, "front", "Front matter"),
    (26, 42, "ch01", "Understanding reasoning models"),
    (43, 81, "ch02", "Generating text with a pretrained LLM"),
    (82, 118, "ch03", "Evaluating reasoning models"),
    (119, 160, "ch04", "Improving reasoning with inference-time scaling"),
    (161, 203, "ch05", "Inference-time scaling via self-refinement"),
    (204, 249, "ch06", "Training reasoning models with reinforcement learning"),
    (250, 291, "ch07", "Improving GRPO for reinforcement learning"),
    (292, 329, "ch08", "Distilling reasoning models for efficient reasoning"),
    (330, 338, "appa", "References and further reading"),
    (339, 360, "appb", "Exercise solutions"),
    (361, 382, "appc", "Qwen3 LLM source code"),
    (383, 389, "appd", "Using larger LLMs"),
    (390, 401, "appe", "Batching and throughput-oriented execution"),
    (402, 421, "appf", "Common approaches to model evaluation"),
    (422, 433, "appg", "Building a chat interface"),
    (434, 440, "index", "Index and back cover"),
]
ANCHOR = re.compile(r"PDF page (\d+) · printed page .+ · (b\d+|visual evidence)$")


def source_id(chunk):
    return f"{PREFIX}-{chunk}"


def source_name(chunk, title):
    return f"Raschka — Reasoning Model — {chunk.upper()} {title}.md"


def pdf_link(page, label):
    return f"[[{PDF.relative_to(kg.VAULT).as_posix()}#page={page}|{label}]]"


def inventory(document):
    outline = document.get_toc()
    for page in document:
        number = page.number + 1
        blocks = [
            {"id": f"b{i:02d}", "bbox": bbox(block[:4]), "text": block[4]}
            for i, block in enumerate(page.get_text("blocks", sort=True), 1)
            if block[6] == 0
        ]
        printed = str(number - 25) if 26 <= number <= 439 and blocks else None
        if number < 26:
            for block in blocks:
                text = " ".join(block["text"].split())
                if block["bbox"][1] > page.rect.height * 0.86 and re.fullmatch(r"[ivxl]+", text):
                    printed = text
                elif block["bbox"][1] < 40 and (match := re.match(r"^([ivxl]+)\s+.+\s+\1$", text)):
                    printed = match[1]
        yield {
            "page": number, "printed": printed, "pdf_label": page.get_label(),
            "size": bbox(page.rect), "blocks": blocks,
            "outline": [{"level": level, "title": title.strip(), "page": start} for level, title, start in outline if start == number],
            "images": [bbox(image["bbox"]) for image in page.get_image_info()],
            "drawing_bounds": [bbox(drawing["rect"]) for drawing in page.get_drawings()],
            "links": len(page.get_links()),
        }


def read_inventory():
    rows = [json.loads(line) for line in LEDGER.read_text().splitlines()]
    if [row["page"] for row in rows] != list(range(1, PAGES + 1)):
        raise ValueError("Missing or duplicate PDF pages")
    return rows


def raw_markdown(rows, title):
    lines = [f"# {title}", ""]
    for row in rows:
        page = row["page"]
        leaf = f"PDF page {page} · printed page {row['printed'] or 'unmarked'}"
        for block in row["blocks"]:
            content = block["text"].rstrip("\n").replace("\0", "\\u0000")
            fence = "~~~~" if re.search(r"(?m)^\s*```", content) else "````"
            lines.extend([f"### {leaf} · {block['id']}", "", f"{fence}text", content, fence, ""])
        if row["images"] or row["drawing_bounds"] or not row["blocks"]:
            lines.extend([f"### {leaf} · visual evidence", "", f"Page inventory records {len(row['images'])} embedded image placements and {len(row['drawing_bounds'])} vector paths. {pdf_link(page, 'View original page')}", ""])
    return "\n".join(lines)


def prepare(original):
    import pymupdf

    digest = checksum(original)
    if not PDF.exists():
        temporary = PDF.with_suffix(".pdf.tmp")
        shutil.copyfile(original, temporary)
        if checksum(temporary) != digest:
            raise ValueError("PDF copy checksum mismatch")
        temporary.replace(PDF)
    if checksum(PDF) != digest:
        raise ValueError("Vault PDF differs from original")
    with pymupdf.open(PDF) as document:
        if document.needs_pass or len(document) != PAGES:
            raise ValueError("Unexpected PDF page count or encryption")
        rows = list(inventory(document))
    kg.write(LEDGER, "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n")
    for first, last, chunk, title in RANGES:
        raw = raw_markdown(rows[first-1:last], title)
        name = source_name(chunk, title)
        target = kg.RAW / name
        if target.exists() and target.read_text() != raw:
            raise ValueError(f"Changed source snapshot: {name}")
        kg.write(target, raw)
        structured = kg.STRUCTURED / name
        if not structured.exists():
            summary = f"# {title}\n\n{kg.markdown_link(BOOK, 'Book and coverage index')}\n\n{pdf_link(first, f'Original PDF pages {first}–{last}')}\n"
            kg.write(structured, summary + "\n" + kg.MARKER + "\n\n" + raw)
    print(f"Preserved {PAGES} pages with SHA-256 {digest}.")


def chapter_record(draft, previous, digest):
    chunk = draft["chunk"]
    first, last, _, title = next(item for item in RANGES if item[2] == chunk)
    name = source_name(chunk, title)
    spans = kg.source_spans(kg.RAW / name)
    anchors = {}
    for ref, (heading, _, _, _) in spans.items():
        if ref.startswith("r") and (match := ANCHOR.fullmatch(heading)):
            block = "visual" if match[2] == "visual evidence" else match[2]
            anchors[f"{match[1]}.{block}"] = ref
    entities = dict(previous["entities"]) if previous else {}
    entities.update(draft.get("entities", {}))
    assertions = list(previous["claims"]) if previous else []
    identities = {kg.encoded([*claim[:4], claim[5] if len(claim) > 5 else {}]): i for i, claim in enumerate(assertions)}
    for subject, relation, target, status, refs, *qualifiers in draft.get("claims", []):
        assertion = [subject, relation, target, status, list(dict.fromkeys(anchors[anchor] for anchor in refs.split())), *qualifiers]
        identity = kg.encoded([*assertion[:4], qualifiers[0] if qualifiers else {}])
        if identity in identities:
            i = identities[identity]
            old = assertions[i]
            assertions[i] = [*old[:4], list(dict.fromkeys(old[4] + assertion[4])), *old[5:]]
        else:
            identities[identity] = len(assertions)
            assertions.append(assertion)
    covered = {ref for claim in assertions for ref in claim[4]}
    dispositions = {ref: ["unresolved", "Source evidence preserved. Semantic review remains pending."] for ref in spans if ref not in covered}
    if previous:
        dispositions.update({ref: reason for ref, reason in previous["dispositions"].items() if ref not in covered})
    for anchor, reason in draft.get("dispositions", {}).items():
        ref = anchors[anchor]
        if ref not in covered:
            dispositions[ref] = reason
    for ref in spans:
        if ref.startswith("s") and ref not in covered:
            dispositions[ref] = ["navigation", "Book index and original PDF link."]
    return {"id": source_id(chunk), "raw": name, "title": f"Raschka · {title} (PDF {first}–{last})", "source_kind": "book", "published": "2026", "pdf": {"path": PDF.relative_to(kg.VAULT).as_posix(), "sha256": digest, "first": first, "last": last}, "entities": entities, "claims": assertions, "dispositions": dispositions}


def add(drafts):
    records = kg.read_extractions()
    digest = checksum(PDF)
    incoming = [chapter_record(draft, records.get(source_id(draft["chunk"])), digest) for draft in drafts]
    with TemporaryDirectory(prefix="reasoningbook-") as folder:
        path = Path(folder) / "records.json"
        path.write_text(json.dumps(incoming, ensure_ascii=False))
        kg.add_extractions(records, path)
    index()


def index():
    records = kg.read_extractions()
    rows = read_inventory()
    counts = Counter()
    page_counts = Counter()
    lines = ["---", "type: kg-book", 'tags: ["kg/source", "source/book", "topic/reasoning-models"]', "---", f"# {TITLE}", "", f"{AUTHOR} · Manning, 2026 · {len(rows)} physical PDF pages", "", f"{pdf_link(1, 'Open the preserved PDF')} · SHA-256 `{checksum(PDF)}`", "", "Page numbers refer to the supplied PDF. Printed numbers are included in the page inventory and raw evidence headings. Code, text, diagrams and the original layout are available through the preserved file and chapter snapshots.", "", "## Chapters and coverage", "", "| Chapter or appendix | PDF pages | Assertions | Linked passages | Awaiting review |", "| --- | --- | ---: | ---: | ---: |"]
    for first, last, chunk, title in RANGES:
        raw = kg.RAW / source_name(chunk, title)
        if raw.read_text() != raw_markdown(rows[first-1:last], title):
            raise ValueError(f"Raw snapshot differs from inventory: {chunk}")
        record = records.get(source_id(chunk))
        covered = {ref for claim in record["claims"] for ref in claim[4]} if record else set()
        dispositions = record["dispositions"] if record else {}
        total = Counter()
        for ref, (heading, _, _, _) in kg.source_spans(raw).items():
            if ref.startswith("r") and (match := ANCHOR.fullmatch(heading)):
                disposition = "linked" if ref in covered else dispositions.get(ref, ["unresolved"])[0]
                total[disposition] += 1
                page_counts[int(match[1]), disposition] += 1
        total["assertions"] = len(record["claims"]) if record else 0
        counts.update(total)
        target = kg.SOURCES / (record["id"] + ".md") if record else raw
        name = kg.markdown_link(target, title).replace("|", "\\|")
        link = pdf_link(first, f"{first}–{last}").replace("|", "\\|")
        lines.append(f"| {name} | {link} | {total['assertions']} | {total['linked']} | {total['unresolved']} |")
    lines.extend(["", f"**{len(rows)}/{PAGES} pages preserved**, **{counts['assertions']} typed assertions**, **{counts['linked']} claim-linked passages**, **{counts['unresolved']} passages awaiting semantic review**.", "", "## Bookmarks", ""])
    for row in rows:
        for bookmark in row["outline"]:
            lines.append(f"{'  ' * (bookmark['level']-1)}- {pdf_link(row['page'], bookmark['title'])}")
    references = {kind: [] for kind in ("Figure", "Table", "Listing", "Exercise")}
    for first, last, chunk, title in RANGES:
        raw = kg.RAW / source_name(chunk, title)
        for row in rows[first-1:last]:
            page = row["page"]
            for block in row["blocks"]:
                caption = " ".join(block["text"].split())
                match = re.match(r"^(Figure|Table|Listing|Exercise)\s+([A-G\d]+\.\d+)\b", caption)
                if match:
                    heading = f"PDF page {page} · printed page {row['printed'] or 'unmarked'} · {block['id']}"
                    label = f"{match[1]} {match[2]} · PDF {page}"
                    references[match[1]].append(f"- {pdf_link(page, label)} · {kg.markdown_link(raw, 'Source block', '#' + heading)}")
    lines.extend(["", "## Numbered references", "", "Labels come from the supplied PDF text layer. Each entry links to the original page and the corresponding text block."])
    for kind, entries in references.items():
        lines.extend(["", f"### {kind}s", "", *entries])
    lines.extend(["", "## Page audit", "", "| PDF page | Printed page | Text blocks | Images / vector paths | Linked | Awaiting review |", "| --- | --- | ---: | ---: | ---: | ---: |"])
    for row in rows:
        page = row["page"]
        link = pdf_link(page, str(page)).replace("|", "\\|")
        lines.append(f"| {link} | {row['printed'] or '—'} | {len(row['blocks'])} | {len(row['images'])} / {len(row['drawing_bounds'])} | {page_counts[page, 'linked']} | {page_counts[page, 'unresolved']} |")
    kg.write(BOOK, "\n".join(lines) + "\n")
    print(f"Verified {len(rows)} page snapshots, {counts['assertions']} assertions, {counts['linked']} linked passages, {counts['unresolved']} awaiting review.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_command = commands.add_parser("prepare")
    prepare_command.add_argument("original", type=Path)
    commands.add_parser("add")
    commands.add_parser("index")
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.original)
        index()
    elif args.command == "add":
        add(json.load(sys.stdin))
    else:
        index()


if __name__ == "__main__":
    main()
