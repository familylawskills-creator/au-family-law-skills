#!/usr/bin/env python3
"""Write the private key to a pseudonymised report as a Word file.

Usage:
    python3 make_key.py MAP.json COUNTS.json KEY.docx

MAP.json is the same map used to make the copy. COUNTS.json is the file
written by pseudonymise_pdf.py. The key lists every real name beside its
pseudonym with the number of times it was replaced, then the identifiers
changed, the pages removed, and what was left unchanged.

Needs python-docx:  pip install python-docx
"""
import json
import sys

from docx import Document
from docx.shared import Pt


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    m = json.load(open(sys.argv[1], encoding="utf-8"))
    c = json.load(open(sys.argv[2], encoding="utf-8"))
    counts = c.get("counts", {})
    d = Document()
    d.styles["Normal"].font.size = Pt(11)
    d.add_heading("KEY to the pseudonymised copy of the %s" % m.get("report_kind", "report"), 1)
    d.add_paragraph("PRIVATE. Keep this key separate from the pseudonymised copy. Prepared %s for %s."
                    % (m.get("prepared_date", "[date]"), m.get("prepared_for", "[name]")))
    d.add_paragraph("Source: %s (%s pages). Page and paragraph numbers in the pseudonymised copy "
                    "are the same as in the original." % (m.get("source_description", "[source]"), c.get("pages", "?")))
    for g in m.get("groups", []):
        d.add_heading(g["title"], 2)
        t = d.add_table(rows=1, cols=3)
        t.style = "Table Grid"
        for cell, head in zip(t.rows[0].cells, ("Real name in the report", "Pseudonym used", "Times replaced")):
            cell.text = head
        for e in g.get("entries", []):
            row = t.add_row().cells
            real = e["real"]
            if e.get("variants"):
                real += " (also spelt: %s)" % ", ".join(e["variants"])
            row[0].text, row[1].text, row[2].text = real, e["pseudo"], str(counts.get(e["real"], 0))
    d.add_heading("Identifiers removed or changed", 2)
    for e in m.get("identifiers", []):
        d.add_paragraph("%s shown as %s (%d)." % (e.get("label", e["real"]), e["pseudo"], counts.get(e["real"], 0)),
                        style="List Bullet")
    for tag, label in (("[date of birth]", "Dates of birth shown as “[removed]”"),
                       ("[email]", "Email addresses shown as “[email]”"),
                       ("[link]", "Web addresses and sharing links shown as “[link]”"),
                       ("[phone]", "Telephone numbers shown as “[phone]”")):
        d.add_paragraph("%s (%d)." % (label, counts.get(tag, 0)), style="List Bullet")
    for line in m.get("identifier_notes", []):
        d.add_paragraph(line, style="List Bullet")
    d.add_heading("Pages removed and replaced with a note", 2)
    if m.get("remove_pages"):
        for item in m["remove_pages"]:
            d.add_paragraph("Pages %s: %s" % (item["pages"], item.get("reason", item.get("note", ""))), style="List Bullet")
    else:
        d.add_paragraph("None.", style="List Bullet")
    if m.get("remove_images_on_pages"):
        d.add_paragraph("Images (signatures, logos) removed on pages %s." % ", ".join(map(str, m["remove_images_on_pages"])),
                        style="List Bullet")
    d.add_heading("Not changed (these can still identify the family)", 2)
    for line in m.get("not_changed", ["[List what was left: ages, occupations, dates of events, countries and so on.]"]):
        d.add_paragraph(line, style="List Bullet")
    d.add_heading("Technical note", 2)
    d.add_paragraph("%d replacements in total." % c.get("total_replacements", 0), style="List Bullet")
    if c.get("scanned_pages_with_no_text"):
        d.add_paragraph("Pages that are pictures and could not be searched: %s." % c["scanned_pages_with_no_text"],
                        style="List Bullet")
    for line in m.get("technical_notes", []):
        d.add_paragraph(line, style="List Bullet")
    d.add_paragraph("The original names are removed from the file, not just covered. Record here the result of "
                    "verify_clean.py.", style="List Bullet")
    d.save(sys.argv[3])
    print("Key written to", sys.argv[3])


if __name__ == "__main__":
    main()
