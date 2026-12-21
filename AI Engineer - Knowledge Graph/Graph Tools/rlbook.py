"""Preserve and audit the Sutton–Barto textbook."""

import argparse
from collections import Counter
import hashlib
import json
import logging
from pathlib import Path
import re
import shutil

import kg


PAGES = 548
FIRST_BATCH_END = 300
BLANK_PAGES = {6, 46, 68, 94, 140, 216, 362, 442, 480}
ATTACHMENTS = kg.VAULT / "AI Engineer - Attachments"
PDF = ATTACHMENTS / "RLbook2020.pdf"
LEDGER = ATTACHMENTS / "RLbook2020 pages 001–300.jsonl"
CONTINUATION = ATTACHMENTS / "RLbook2020 pages 301–548.jsonl"
BOOK = kg.GRAPH / "Books" / "Sutton and Barto — Reinforcement Learning.md"
REFERENCES = BOOK.with_name("Sutton and Barto — Page References.md")
DISPLAY_BOOKMARKS = {
    310: "The λ-return",
    314: "TD(λ)",
    317: "n-step Truncated λ-return Methods",
    319: "Redoing Updates: Online λ-return Algorithm",
    321: "True Online TD(λ)",
    325: "Sarsa(λ)",
    329: "Variable λ and γ",
    334: "Watkins’s Q(λ) to Tree Backup(λ)",
}
RANGES = [
    (1, 22, "front", "Front matter and notation"),
    (23, 44, "ch01", "Introduction"),
    (45, 68, "ch02", "Multi-armed Bandits"),
    (69, 94, "ch03", "Finite Markov Decision Processes"),
    (95, 112, "ch04", "Dynamic Programming"),
    (113, 140, "ch05", "Monte Carlo Methods"),
    (141, 162, "ch06", "Temporal-Difference Learning"),
    (163, 180, "ch07", "n-step Bootstrapping"),
    (181, 216, "ch08", "Planning and Learning with Tabular Methods"),
    (217, 264, "ch09", "On-policy Prediction with Approximation"),
    (265, 278, "ch10", "On-policy Control with Approximation"),
    (279, 300, "ch11", "Off-policy Methods with Approximation"),
    (301, 308, "ch11-cont", "Off-policy Methods with Approximation continued"),
    (309, 342, "ch12", "Eligibility Traces"),
    (343, 360, "ch13", "Policy Gradient Methods"),
    (361, 398, "ch14", "Psychology"),
    (399, 442, "ch15", "Neuroscience"),
    (443, 480, "ch16", "Applications and Case Studies"),
    (481, 502, "ch17", "Frontiers"),
    (503, 540, "references", "References"),
    (541, 546, "index", "Subject index"),
    (547, 548, "series", "Publisher series listing"),
]


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def source_id(chunk):
    return f"sutton-barto-rlbook-{chunk}"


def source_name(chunk, title):
    return f"Sutton and Barto — RLbook — {chunk.upper()} {title}.md"


def preserve(original):
    original_hash = checksum(original)
    PDF.parent.mkdir(parents=True, exist_ok=True)
    if not PDF.exists():
        partial = PDF.with_suffix(".pdf.tmp")
        shutil.copyfile(original, partial)
        if checksum(partial) != original_hash:
            raise ValueError("PDF copy failed checksum verification")
        partial.replace(PDF)
    if checksum(PDF) != original_hash:
        raise ValueError("The vault attachment differs from the supplied PDF")
    return original_hash


def bbox(coords):
    return [round(float(x), 2) for x in coords]


def page_inventory(document):
    outline = document.get_toc()
    for page in document.pages(0, PAGES):
        number = page.number + 1
        printed = str(number - 22) if number > 22 else None
        blocks = [
            {"id": f"b{i:02d}", "bbox": bbox(block[:4]), "text": block[4]}
            for i, block in enumerate(page.get_text("blocks", sort=True), 1)
            if block[6] == 0
        ]
        if number <= 22:
            for block in blocks:
                visible = re.search(r"(?m)^[ivxl]+$", block["text"].strip())
                if block["bbox"][1] < 60 and visible:
                    printed = visible[0]
                    break
        yield {
            "page": number,
            "printed": printed,
            "size": bbox(page.rect),
            "outline": [{"level": level, "title": title} for level, title, start in outline if number == start],
            "blocks": blocks,
            "images": [bbox(image["bbox"]) for image in page.get_image_info()],
            "drawing_bounds": [bbox(drawing["rect"]) for drawing in page.get_drawings()],
            "links": len(page.get_links()),
        }


def read_inventory():
    inventory = [json.loads(line) for path in (LEDGER, CONTINUATION) for line in path.read_text().splitlines()]
    if [entry["page"] for entry in inventory] != list(range(1, PAGES + 1)):
        raise ValueError("The book ledger has a missing or duplicate page")
    return inventory


def pdf_link(page, label):
    return f"[[{PDF.relative_to(kg.VAULT).as_posix()}#page={page}|{label}]]"


def page_heading(entry):
    return f"PDF page {entry['page']} · book page {entry['printed'] or 'unmarked'}"


def raw_markdown(pages, title):
    lines = [f"# {title}", ""]
    for entry in pages:
        page = entry["page"]
        leaf = page_heading(entry)
        for block in entry["blocks"]:
            block_text = block["text"].rstrip("\n").replace("\0", "\\u0000")
            lines.extend([f"### {leaf} · {block['id']}", "", "````text", block_text, "````", ""])
        images, paths = len(entry["images"]), len(entry["drawing_bounds"])
        if images or paths or not entry["blocks"]:
            visual = f"Page inventory records {images} embedded image placements and {paths} vector paths."
            lines.extend([f"### {leaf} · visual evidence", "", f"{visual} {pdf_link(page, 'View original page')}", ""])
    return "\n".join(lines)


def reference_index(inventory):
    patterns = {
        "Figures": re.compile(r"(?m)^ *Figure (\d+\.\d+):"),
        "Tables": re.compile(r"(?m)^ *Table (\d+\.\d+):"),
        "Examples": re.compile(r"(?m)^ *Example (\d+\.\d+)(?=[:\s]|$)"),
        "Exercises": re.compile(r"(?m)^ *Exercise (\d+\.\d+)\b"),
        "Equations": re.compile(r"(?m)^ *\((\d+\.\d+)\) *$"),
    }
    links = {kind: {} for kind in patterns}
    lines = [
        "---", "type: kg-book-index", 'tags: ["kg/reference", "source/book", "topic/reinforcement-learning"]', "---",
        "# Sutton and Barto page references", "",
        kg.markdown_link(BOOK, "Book and coverage index"), "",
        "The outline comes from the original bookmarks. Numbered references come from labels detected in the PDF text layer. Each entry points to its printed page and, when available, the block bearing the label.", "",
        "## Outline", "",
    ]
    for entry in inventory:
        page = entry["page"]
        for bookmark in entry["outline"]:
            label = f"{DISPLAY_BOOKMARKS.get(page, bookmark['title'])} · PDF {page}"
            lines.append(f"{'  ' * (bookmark['level'] - 1)}- {pdf_link(page, label)}")
        if page <= RANGES[0][1]:
            continue
        _, _, chunk, title = next(scope for scope in RANGES if scope[0] <= page <= scope[1])
        raw = kg.RAW / source_name(chunk, title)
        for block in entry["blocks"]:
            for kind, pattern in patterns.items():
                if kind == "Equations" and block["bbox"][2] < entry["size"][2] * 0.8:
                    continue
                for match in pattern.finditer(block["text"]):
                    label = match[1]
                    evidence = kg.markdown_link(raw, "Text block", f"#{page_heading(entry)} · {block['id']}")
                    links[kind].setdefault(label, (page, evidence))
    for kind, items in links.items():
        lines.extend(["", f"## {kind}", ""])
        for label, (page, evidence) in items.items():
            lines.append(f"- {pdf_link(page, f'{label} · PDF {page}')} · {evidence}")
    kg.write(REFERENCES, "\n".join(lines) + "\n")


def prepare(original):
    import pymupdf

    pdf_hash = preserve(original)
    with pymupdf.open(PDF) as document:
        if len(document) != PAGES or document.needs_pass:
            raise ValueError(f"The PDF does not have {PAGES} readable pages")
        inventory = list(page_inventory(document))
    snapshots = []
    for first, last, chunk, title in RANGES:
        name = source_name(chunk, title)
        raw = raw_markdown(inventory[first - 1:last], title)
        destination = kg.RAW / name
        if destination.exists() and destination.read_text() != raw:
            raise ValueError(f"Refusing to replace changed evidence in {name}")
        snapshots.append((name, raw, first, last, title))
    for path, rows in ((LEDGER, inventory[:FIRST_BATCH_END]), (CONTINUATION, inventory[FIRST_BATCH_END:])):
        kg.write(path, "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n")
    for name, raw, first, last, title in snapshots:
        planned_summary = (
            f"# {title}\n\n"
            f"[[{BOOK.relative_to(kg.VAULT).with_suffix('').as_posix()}|Book and coverage index]]\n\n"
            f"{pdf_link(first, f'Original PDF pages {first}–{last}')}\n\n"
        )
        kg.write(kg.RAW / name, raw)
        if not (kg.STRUCTURED / name).exists():
            kg.write(kg.STRUCTURED / name, planned_summary + kg.MARKER + "\n\n" + raw)
    print(f"Preserved original with SHA-256 {pdf_hash}. Inventoried {len(inventory)} pages.")
    index()


def index():
    records = kg.read_extractions()
    inventory = read_inventory()
    pdf_hash = checksum(PDF)
    lines = [
        "---", "type: kg-book", 'tags: ["kg/source", "source/book", "topic/reinforcement-learning"]', "---",
        "# Reinforcement Learning: An Introduction", "",
        f"Richard S. Sutton and Andrew G. Barto · Second edition · PDF pages 1–{PAGES}", "",
        f"{pdf_link(1, 'Open the preserved PDF')} · SHA-256 `{pdf_hash}`", "",
        "The page inventory preserves reading-order text blocks and their coordinates, outlines, and image and vector locations. Open the original page for exact symbols, geometry, and layout.", "",
        "The second batch starts at PDF page 301 (printed page 279) within §11.7, Gradient-TD Methods. PDF page 548 is the final publisher catalog page.", "",
        kg.markdown_link(REFERENCES, "Browse bookmarks and numbered references"), "",
        "## Sections and claim coverage", "",
        "| Section | PDF pages | Material passages linked to claims | Passages awaiting review |", "| --- | --- | ---: | ---: |"
    ]
    page_status = Counter()
    totals = Counter()
    batches = {1: Counter(), FIRST_BATCH_END + 1: Counter()}
    assertion_total = 0
    for first, last, chunk, title in RANGES:
        name = source_name(chunk, title)
        raw = kg.RAW / name
        page_slice = inventory[first - 1:last]
        if raw.read_text() != raw_markdown(page_slice, title):
            raise ValueError(f"Raw snapshot differs from the block inventory for {chunk}")
        record = records.get(source_id(chunk))
        mapped = {ref for assertion in record["claims"] for ref in assertion[4]} if record else set()
        assertions = len(record["claims"]) if record else 0
        assertion_total += assertions
        dispositions = record["dispositions"] if record else {}
        count = Counter()
        for ref, (heading, _, _, _) in kg.source_spans(raw).items():
            match = kg.PDF_PAGE.match(heading) if ref.startswith("r") else None
            if not match:
                continue
            state = "linked" if ref in mapped else dispositions.get(ref, ["unresolved"])[0]
            count[state] += 1
            page_status[int(match[1]), state] += 1
        totals.update(count)
        batch = batches[1 if first <= FIRST_BATCH_END else FIRST_BATCH_END + 1]
        batch.update(count)
        batch["assertions"] += assertions
        target = kg.SOURCES / (record["id"] + ".md") if record else raw
        link = kg.markdown_link(target, title)
        scope = pdf_link(first, f"{first}–{last}").replace("|", "\\|")
        lines.append(f"| {link.replace('|', chr(92) + '|')} | {scope} | {count['linked']} | {count['unresolved']} |")
    lines += [
        "", f"The inventory covers **{len(inventory)}/{PAGES} pages**. The graph contains **{assertion_total} textbook assertions** linked to **{totals['linked']} passages**.",
        "", f"**{totals['unresolved']} passages await semantic review.** The PDF and passage evidence remain accessible throughout the review.",
        "", "| PDF pages | Typed assertions | Claim-linked passages | Passages awaiting review |", "| --- | ---: | ---: | ---: |",
        *[f"| {start}–{end} | {batches[start]['assertions']} | {batches[start]['linked']} | {batches[start]['unresolved']} |"
          for start, end in ((1, FIRST_BATCH_END), (FIRST_BATCH_END + 1, PAGES))],
        "", "## Page audit", "",
        "| PDF page | Printed page | Text blocks | Images / vector paths | Claim-linked passages | Awaiting review |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for entry in inventory:
        page = entry["page"]
        link = pdf_link(page, str(page)).replace("|", "\\|")
        lines.append(
            f"| {link} | {entry['printed'] or '—'} | {len(entry['blocks'])} | "
            f"{len(entry['images'])} / {len(entry['drawing_bounds'])} | "
            f"{page_status[page, 'linked']} | {page_status[page, 'unresolved']} |"
        )
    reference_index(inventory)
    kg.write(BOOK, "\n".join(lines) + "\n")
    print(f"Verified {len(inventory)} page snapshots, {totals['linked']} claim-linked passages, {totals['unresolved']} awaiting review.")


def main():
    logging.getLogger("pymupdf").setLevel(logging.ERROR)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", type=Path, help="Preserve the supplied PDF and create the evidence notes")
    args = parser.parse_args()
    if args.prepare:
        prepare(args.prepare)
    else:
        index()


if __name__ == "__main__":
    main()
