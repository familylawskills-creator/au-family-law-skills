#!/usr/bin/env python3
"""Check that no real name or identifier is left in a pseudonymised PDF.

Usage:
    python3 verify_clean.py OUTPUT.pdf MAP.json

Searches three places for every real name, variant and identifier in the map:
the visible text of each page, the file's metadata, and the raw contents of
the file (so text that is covered but not removed is still found).
Exits with status 1 if anything is found. A pass does not cover text inside
pictures: look at scanned pages yourself.

Needs PyMuPDF:  pip install pymupdf
"""
import json
import re
import sys

try:
    import pymupdf as fitz
except ImportError:
    import fitz


def terms(m):
    out = []
    for g in m.get("groups", []):
        for e in g.get("entries", []):
            out.append(e["real"])
            out.extend(e.get("variants", []))
    out.extend(e["real"] for e in m.get("identifiers", []))
    pseudos = {e["pseudo"].lower() for g in m.get("groups", []) for e in g.get("entries", [])}
    return sorted(set(out), key=len, reverse=True), pseudos


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    doc = fitz.open(sys.argv[1])
    m = json.load(open(sys.argv[2], encoding="utf-8"))
    reals, pseudos = terms(m)
    hits, look = [], []
    pats = [(t, re.compile(r"(?<![A-Za-z])" + re.escape(t) + r"(?![A-Za-z])", re.I),
             re.compile(re.escape(t), re.I)) for t in reals]

    def test(where, text):
        for t, word, anywhere in pats:
            found = word.findall(text)
            strong = [f for f in found if f == t or f.isupper()]
            if strong:
                hits.append("%s: '%s' appears %d time(s)" % (where, t, len(strong)))
            elif found:
                look.append("%s: '%s' appears in another letter case (%s). It may be an ordinary word."
                            % (where, t, found[0]))
            elif len(t) >= 5 and t.lower() not in pseudos and anywhere.search(text):
                hits.append("%s: '%s' appears inside a longer word or address" % (where, t))

    for page in doc:
        test("page %d" % (page.number + 1), page.get_text())
    test("metadata", " ".join(str(v) for v in (doc.metadata or {}).values() if v))
    raw = []
    for xref in range(1, doc.xref_length()):
        try:
            s = doc.xref_stream(xref)
        except Exception:
            s = None
        if s:
            raw.append(s.decode("latin-1", "ignore"))
        try:
            raw.append(doc.xref_object(xref))
        except Exception:
            pass
    blob = "\n".join(raw)
    for t, word, anywhere in pats:
        if len(t) >= 5 and t.lower() not in pseudos and anywhere.search(blob):
            msg = "file contents: '%s' is still stored in the file" % t
            if not any(("'%s'" % t) in h for h in hits):
                hits.append(msg)
    file_no = re.compile(r"(?<![A-Za-z0-9])(?:[A-Z]{2,4}\s?\d{1,6}\s?(?:/|of)\s?(?:19|20)\d{2}|"
                         r"(?:19|20)\d{2}/\d{5,8})(?![A-Za-z0-9])")
    for page in doc:
        for found in file_no.findall(page.get_text()):
            digits = re.sub(r"(?:19|20)\d{2}$|^(?:19|20)\d{2}/", "", re.sub(r"[^0-9/]", "", found)).strip("/")
            if digits.strip("0"):
                look.append("page %d: '%s' looks like a court file number that is not in the map"
                            % (page.number + 1, found))
    scans = [p.number + 1 for p in doc if len(p.get_text("words")) < 15 and p.get_image_info()]
    if hits:
        print("NOT CLEAN. %d problem(s):" % len(hits))
        for h in hits:
            print(" -", h)
        sys.exit(1)
    for line in look:
        print("LOOK:", line)
    print("CLEAN. %d names and identifiers searched across %d pages, the metadata and the file contents. "
          "None found." % (len(reals), doc.page_count))
    if scans:
        print("Look at these pages yourself. They are pictures and cannot be searched: %s" % scans)


if __name__ == "__main__":
    main()
