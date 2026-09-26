"""Check captured briefing HTML against a Chrome PDF.

Usage: python scripts/verify_briefing_pdf.py report.html report.pdf
QA dependencies: PyMuPDF and beautifulsoup4. No service or production access.
"""

import argparse
import json
import re
import unicodedata
from pathlib import Path

import fitz
from bs4 import BeautifulSoup


def normalize(text):
    text = unicodedata.normalize("NFKC", text)
    return re.sub(r"[\s\u200b\u00ad]+", "", text).casefold()


def verify(html_path, pdf_path):
    soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "html.parser")
    sheet = soup.select_one("#briefingSheet")
    if sheet is None:
        raise ValueError("Missing briefing sheet in captured HTML")
    document = fitz.open(pdf_path)
    pages = [normalize(page.get_text()) for page in document]
    failures = []
    checks = []

    def page_numbers(text):
        value = normalize(text)
        return [index + 1 for index, page in enumerate(pages) if value and value in page]

    def check(condition, label):
        checks.append({"check": label, "passed": bool(condition)})
        if not condition:
            failures.append(label)

    footer = sheet.select_one(".report-page-footer")
    for index, page in enumerate(document, 1):
        check(abs(page.rect.width - 595.28) < 1 and abs(page.rect.height - 841.89) < 1,
              f"page {index}: A4 portrait")
        if footer:
            check(index in page_numbers(footer.get_text()), f"page {index}: complete branded footer")
        check(normalize(f"{index} / {len(document)}") in pages[index - 1],
              f"page {index}: page counter")
        spans = [span for block in page.get_text("dict")["blocks"] if "lines" in block
                 for line in block["lines"] for span in line["spans"] if span["text"].strip()]
        check(all(0 <= span["bbox"][0] <= span["bbox"][2] <= page.rect.width + 1 and
                  0 <= span["bbox"][1] <= span["bbox"][3] <= page.rect.height + 1
                  for span in spans), f"page {index}: text inside page bounds")

    tables = []
    for index, table in enumerate(sheet.select(".report-table"), 1):
        rows = table.select("tbody tr")
        row_pages = [page_numbers(row.get_text()) for row in rows]
        for row_index, found in enumerate(row_pages, 1):
            check(bool(found), f"table {index}, row {row_index}: complete row on one page")
        used_pages = sorted({number for found in row_pages for number in found})
        headings = table.select_one("thead")
        if headings:
            header_pages = page_numbers(headings.get_text())
            check(all(number in header_pages for number in used_pages),
                  f"table {index}: header repeats on every table page")
        note = table.find_next_sibling(class_="report-table-note")
        if note and row_pages:
            check(bool(set(row_pages[-1]) & set(page_numbers(note.get_text()))),
                  f"table {index}: note stays with last row")
        tables.append({"table": index, "rows": len(rows), "pages": used_pages})

    for section in sheet.select(".report-section"):
        heading = section.select_one(".report-h2")
        if heading is None:
            continue
        label = heading.get_text()
        candidates = set(page_numbers(label))
        intro = section.select_one(".report-section-intro")
        first_row = section.select_one("tbody tr")
        opening = first_row or section.select_one(".report-gap-number, .report-empty")
        for element in (intro, opening):
            if element:
                candidates &= set(page_numbers(element.get_text()))
        check(bool(candidates), f"section {label}: heading and opening content stay together")
        if "report-section-compact" in section.get("class", []):
            check(bool(page_numbers(section.get_text())), f"section {label}: compact section stays together")

    for heading in sheet.select(".report-h3"):
        following = heading.find_next_sibling()
        if following:
            opening = following.select_one("tbody tr") or following
            check(bool(set(page_numbers(heading.get_text())) & set(page_numbers(opening.get_text()))),
                  f"subheading {heading.get_text()}: opening content on same page")

    notes = sheet.select_one(".report-notes")
    if notes:
        check(bool(page_numbers(notes.get_text())), "notes: complete section on one page")
    links = [link.get("uri", "") for page in document for link in page.get_links()]
    check("https://hygoat.in/workforce-atlas/methodology/" in links, "clickable methodology link")
    fonts = sorted({font[3] for page in document for font in page.get_fonts() if font[3]})
    check(any("Mukta" in font for font in fonts), "Mukta embedded")
    check(any("JetBrains" in font for font in fonts), "JetBrains Mono embedded")
    return {"pdf": pdf_path.name, "producer": document.metadata.get("producer"),
            "pages": len(document), "fonts": fonts, "tables": tables,
            "checks": checks, "failures": failures, "passed": not failures}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    result = verify(arguments.html, arguments.pdf)
    content = json.dumps(result, indent=2, ensure_ascii=True) + "\n"
    if arguments.output:
        arguments.output.write_text(content, encoding="utf-8")
    print(content)
    raise SystemExit(0 if result["passed"] else 1)
