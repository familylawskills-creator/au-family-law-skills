#!/usr/bin/env python3
"""Make a pseudonymised copy of a PDF report.

Usage:
    python3 pseudonymise_pdf.py SOURCE.pdf MAP.json OUTPUT.pdf [COUNTS.json]

The map file lists every real name with its pseudonym, the identifiers to
change, and the pages to remove. See assets/map-template.json.

What it does, page by page, without moving any page or paragraph:
  1. replaces each real name with its pseudonym (whole words only);
  2. replaces listed identifiers (file numbers, ABNs and so on);
  3. replaces every email address, web link and telephone number with a tag;
  4. replaces dates that follow "DOB" or "date of birth" with "[removed]";
  5. swaps listed pages for a page that carries a short note;
  6. removes images on listed pages (signatures, logos);
  7. strips the file's metadata and saves it so the old text cannot be recovered.

It prints, and writes to COUNTS.json, how many times each item was replaced,
which pages are scans with no text (names there cannot be replaced), and
which replacements did not fit and need a look. It also reports anything
left in the copy that is shaped like a court file number and was not in the map.

Needs PyMuPDF:  pip install pymupdf
"""
import json
import re
import sys

try:
    import pymupdf as fitz
except ImportError:  # older installs
    import fitz

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
LINK = re.compile(r"(?:https?://|www\.)[^\s)>\]]+", re.I)
PHONE = re.compile(
    r"(?<![\w/])(?:\+61[\s-]?\d(?:[\s-]?\d){8}|\(0\d\)[\s-]?\d{4}[\s-]?\d{4}|"
    r"0\d(?:[\s-]?\d){8}|1[38]00[\s-]?\d{3}[\s-]?\d{3}|13[\s-]?\d{2}[\s-]?\d{2})(?![\w/])"
)
DOB = re.compile(
    r"(?:\bDOB\b|\bD\.O\.B\.?|\bdate of birth\b|\bborn(?: on)?\b)[\s:,(]*"
    r"(\d{1,2}(?:st|nd|rd|th)?[\s/.-]+(?:\d{1,2}|[A-Za-z]{3,9})[\s/.,-]+\d{2,4})",
    re.I,
)
# Anything shaped like a court file number: "ABC1234/2029", "(P)ABC 1234 of 2029", "2029/00123456".
FILE_NO = re.compile(
    r"(?<![A-Za-z0-9])(?:[A-Z]{2,4}\s?\d{1,6}\s?(?:/|of)\s?(?:19|20)\d{2}|(?:19|20)\d{2}/\d{5,8})(?![A-Za-z0-9])"
)


def parse_pages(spec, n_pages):
    """'74-75, 81' -> zero-based page indexes."""
    out = set()
    for part in str(spec).replace(" ", "").split(","):
        if not part:
            continue
        a, _, b = part.partition("-")
        a = int(a)
        b = int(b) if b else a
        out.update(range(a - 1, min(b, n_pages)))
    return sorted(out)


def name_pattern(real):
    """Whole word, any case, with an optional plural or possessive ending."""
    return re.compile(r"(?<![A-Za-z])(" + re.escape(real) + r")((?:s|'s|\u2019s)?)(?![A-Za-z])", re.I)


def build_rules(m):
    """Return (name rules, identifier rules). Longest first."""
    names = []
    for group in m.get("groups", []):
        for e in group.get("entries", []):
            for real in [e["real"]] + list(e.get("variants", [])):
                names.append((real, e["pseudo"], e["real"], bool(e.get("match_lowercase"))))
    names.sort(key=lambda r: -len(r[0]))
    name_rules = [(name_pattern(real), real, pseudo, key, low) for real, pseudo, key, low in names]
    ident = []
    for e in m.get("identifiers", []):
        ident.append((re.compile(re.escape(e["real"]), re.I), e["real"], e["pseudo"], e["real"]))
    ident.sort(key=lambda r: -len(r[1]))
    return name_rules, ident


def accept(found, real, allow_lower):
    """Replace the name as written and in capitals. A lower-case form is
    replaced only when the map says so, because some names are also words."""
    if found == real or (found.isupper() and len(found) > 1):
        return True
    if found.lower() == found:
        return allow_lower
    return True


def match_case(found, pseudo):
    if found.isupper() and len(found) > 1:
        return pseudo.upper()
    if found.islower():
        return pseudo.lower()
    return pseudo


def line_chars(line):
    chars = []
    for span in line["spans"]:
        for ch in span.get("chars", []):
            chars.append((ch["c"], fitz.Rect(ch["bbox"]), span["size"], span.get("color", 0)))
    return chars


def process_page(page, name_rules, ident_rules, counts, problems):
    data = page.get_text("rawdict", flags=fitz.TEXT_PRESERVE_WHITESPACE)
    todo = []
    for block in data.get("blocks", []):
        for line in block.get("lines", []):
            chars = line_chars(line)
            if not chars:
                continue
            text = "".join(c[0] for c in chars)
            taken = [False] * len(text)

            def claim(start, end, new, key):
                if start >= end or any(taken[start:end]):
                    return
                for i in range(start, end):
                    taken[i] = True
                rect = fitz.Rect(chars[start][1])
                for i in range(start + 1, end):
                    rect |= chars[i][1]
                todo.append((rect, new, chars[start][2], chars[start][3]))
                counts[key] = counts.get(key, 0) + 1

            for mt in DOB.finditer(text):
                claim(mt.start(1), mt.end(1), "[removed]", "[date of birth]")
            for mt in EMAIL.finditer(text):
                claim(mt.start(), mt.end(), "[email]", "[email]")
            for mt in LINK.finditer(text):
                claim(mt.start(), mt.end(), "[link]", "[link]")
            for pat, _real, pseudo, key in ident_rules:
                for mt in pat.finditer(text):
                    claim(mt.start(), mt.end(), pseudo, key)
            for mt in PHONE.finditer(text):
                claim(mt.start(), mt.end(), "[phone]", "[phone]")
            for pat, real, pseudo, key, low in name_rules:
                for mt in pat.finditer(text):
                    if accept(mt.group(1), real, low):
                        claim(mt.start(), mt.end(), match_case(mt.group(1), pseudo) + mt.group(2), key)

    for rect, new, size, color in todo:
        width = fitz.get_text_length(new, fontname="helv", fontsize=size)
        use = size
        if width > rect.width and width > 0:
            use = max(size * 0.6, size * rect.width / width)
            if fitz.get_text_length(new, fontname="helv", fontsize=use) > rect.width * 1.02:
                problems.append({"page": page.number + 1, "text": new,
                                 "note": "replacement is wider than the space; check this page"})
        rgb = ((color >> 16) & 255, (color >> 8) & 255, color & 255)
        page.add_redact_annot(rect, text=new, fontname="helv", fontsize=use,
                              text_color=tuple(v / 255 for v in rgb),
                              fill=(1, 1, 1), align=fitz.TEXT_ALIGN_LEFT, cross_out=False)
    if todo:
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)


def note_page(doc, index, note):
    old = doc[index]
    rect = old.rect
    doc.delete_page(index)
    page = doc.new_page(index, width=rect.width, height=rect.height)
    box = fitz.Rect(rect.width * 0.12, rect.height * 0.42, rect.width * 0.88, rect.height * 0.62)
    page.insert_textbox(box, note, fontname="helv", fontsize=11, align=fitz.TEXT_ALIGN_CENTER)


def remove_images(page):
    n = 0
    for info in page.get_image_info(xrefs=True):
        page.add_redact_annot(fitz.Rect(info["bbox"]), fill=(1, 1, 1), cross_out=False)
        n += 1
    if n:
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE)
    return n


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    src, map_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    counts_path = sys.argv[4] if len(sys.argv) > 4 else None
    m = json.load(open(map_path, encoding="utf-8"))
    doc = fitz.open(src)
    n_pages = doc.page_count
    name_rules, ident_rules = build_rules(m)
    counts, problems, scans, removed, images = {}, [], [], [], 0

    remove = {}
    for item in m.get("remove_pages", []):
        for i in parse_pages(item["pages"], n_pages):
            remove[i] = item.get("note", "Removed from this pseudonymised copy.")
    image_pages = set()
    for spec in m.get("remove_images_on_pages", []):
        image_pages.update(parse_pages(spec, n_pages))

    for i in range(n_pages):
        if i in remove:
            note = "[Page %d of the original: %s]" % (i + 1, remove[i])
            note_page(doc, i, note)
            removed.append(i + 1)
            continue
        page = doc[i]
        words = len(page.get_text("words"))
        if words < 15 and page.get_image_info():
            scans.append(i + 1)
        process_page(page, name_rules, ident_rules, counts, problems)
        if i in image_pages:
            images += remove_images(doc[i])

    # Safety net: report anything that still looks like a court file number.
    left = []
    for page in doc:
        for found in FILE_NO.findall(page.get_text()):
            digits = re.sub(r"(?:19|20)\d{2}$|^(?:19|20)\d{2}/", "", re.sub(r"[^0-9/]", "", found)).strip("/")
            if digits.strip("0"):
                left.append({"page": page.number + 1, "text": found})

    title = m.get("output_title", "Report: pseudonymised copy")
    doc.set_metadata({"title": title, "author": "", "subject": "", "keywords": "",
                      "creator": "", "producer": ""})
    try:
        doc.del_xml_metadata()
    except Exception:
        pass
    doc.save(out, garbage=4, deflate=True, clean=True)

    result = {"pages": n_pages, "total_replacements": sum(counts.values()), "counts": counts,
              "pages_replaced_with_note": removed, "images_removed": images,
              "scanned_pages_with_no_text": scans, "check_these": problems,
              "possible_file_numbers_not_in_map": left}
    if counts_path:
        json.dump(result, open(counts_path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if left:
        print("\nWARNING: these look like court file numbers and were NOT in the map, so they are still "
              "in the copy: %s. Add each one to the map and run again." % left, file=sys.stderr)
    if scans:
        print("\nWARNING: pages %s are scans with no text layer. Names on them were NOT replaced. "
              "Remove those pages with a note, or run OCR first." % scans, file=sys.stderr)


if __name__ == "__main__":
    main()
