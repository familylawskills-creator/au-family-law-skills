# User guide: Report Pseudonymiser

**Skill folder:** `report-pseudonymiser`

## What it does
Makes a copy of a report or court document with every name changed to an invented one, and a separate private key that shows which invented name stands for which real one. Page numbers and paragraph numbers stay the same, so you can still say "paragraph 41, page 12" and be right in both versions.

## When to use it
Use it when you want a copy of a report that is safer to read, mark up and work on, or to give to your own lawyer.

**Example requests:**
- "Pseudonymise this single expert report and give me the key."
- "Change all the names in this Child Impact Report. Keep the page numbers the same."
- "Make a de-identified working copy of this affidavit."

## Read this first
- **The copy is still the report.** If the court's order or the notice on the cover says the report may go only to the parties and their lawyers, that applies to the pseudonymised copy too. You need the Court's permission to give it to anyone else.
- **People who know your family may still recognise it.** Ages, jobs, dates and events are left in.
- **Do not publish it.** Section 114Q of the *Family Law Act 1975* (Cth) restricts publishing material that identifies people in family law proceedings.
- **Check before you put a court report into any AI tool.** The court has a practice direction on generative AI. If you are not sure it allows what you are doing, ask your lawyer first.

## What to give it
1. **The document** as a PDF (best), or a Word or text file.
2. **Who the copy is for** (for example "my lawyer").
3. **Any names it might miss**: nicknames, former surnames, a new partner, a child's school.

## What you get back
- **The pseudonymised copy**, named so nobody mistakes it for the original.
- **The key**, a Word file marked PRIVATE, with a table for each group of names, the numbers that were removed, the pages that were swapped for a note, and a list of what was **not** changed.
- **A short report**: how many replacements, which pages were removed, and the result of the check that no real name is left.

## How to read the results
- A page that says "[Page 12 of the original: ... Removed from this pseudonymised copy]" was a scan or a page that could not be made clean. The page count is unchanged.
- Gaps in a line are where a short invented name replaced a longer real one. That is expected.
- "[phone]", "[email]", "[link]" and "[removed]" mark where a number, address or date of birth was.

## Tips
- **Keep the key apart from the copy.** Different folder, never the same email.
- **Check the list of names before it runs.** You know names in your own matter that a reader will miss.
- **Look at the first page and the signature pages yourself.** They carry the most identifying detail.
- If the tool cannot run code, it can still build the list of names for you, but it cannot make or check the copy. It should tell you so.

## Works with
- `single-expert-report-review`: review the pseudonymised copy, then use the key to turn findings back into real names.
- `complaint-letter-format`: a complaint to a regulator normally uses real names, so work from the original for that, and check the release order first.
