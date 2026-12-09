---
name: "report-pseudonymiser"
description: "Make a pseudonymised copy of a family law report or other court document (single expert report, Child Impact Report, family report, affidavit, letter) and a separate private key. Replaces every person, firm, school, service and place name with a consistent invented one, removes dates of birth, file numbers, phone numbers, emails and links, swaps scanned pages for a note, and keeps every page and paragraph number the same so the copy can still be cited. Use when the user asks to pseudonymise, anonymise, de-identify, redact names from, or 'change the names in' a report or court document, or wants a copy that is safer to work on. Not for deciding whether a document may be shared: a pseudonymised copy is still the document."
---

# Report pseudonymiser

## What this skill makes

Two files, always together:

1. **The pseudonymised copy.** The same document with every name swapped for an invented one. Page numbers, paragraph numbers and wording are unchanged, so a pinpoint in the copy is the same pinpoint in the original.
2. **The key.** A separate, private document listing each real name beside its pseudonym, how many times it was replaced, what else was removed, and what was left unchanged.

The copy is for working on: reading, marking up, giving to the user's own lawyer, or running through a review. The key lets the user or lawyer turn a finding back into real names.

## Read this before starting: what a pseudonymised copy is not

Say these four things to the user at the start, in plain words, and repeat the first one when the files are delivered.

1. **It is still the report.** Changing the names does not lift any limit on who may have it. If the court's release order, or the notice on the report's cover, says it may go only to the parties and their lawyers, that applies to the pseudonymised copy too. Sending it to anyone else needs the Court's permission.
2. **It can still identify the family.** Ages, occupations, an unusual job, a cultural background, the dates and sequence of events and the facts themselves are left in, because removing them would make the document useless. Anyone who knows the family may recognise it. Do not call the copy "anonymous" or "de-identified".
3. **It is not for publishing.** Part XIVB of the *Family Law Act 1975* (Cth) (s 114Q) restricts publishing an account of proceedings that identifies a party, child or witness. A pseudonymised copy that can still be recognised is not a safe harbour. Check the current text of the Act before relying on this note.
4. **Putting a court report into an AI tool has its own rules.** The court's practice direction on generative AI restricts entering material that is subject to a restriction on its use, unless stated conditions about the platform are met. The user decides whether those conditions are met for the tool they are using; this skill cannot check them. If the user is unsure, stop and tell them to ask their lawyer.

Do not use this skill to help someone get around a release restriction. If the user says the purpose is to post the document, send it to the media, or give it to a person the order does not allow, decline that use and say why.

## Workflow

### Step 0. Confirm the job

Find out, using what the user already said and asking only for what is missing (one question at a time):

- Which document, and its date and page count.
- Who the copy is for. Record it. It goes in both file names.
- Whether there is a release order or cover notice, and what it says. Quote it in your reply if the document carries one.

### Step 1. Read the whole document and list every identifier

Extract the text of every page. If a page returns little or no text, it is a scan: note its number (Step 4 deals with it).

Build one list of every identifier, sorted into these groups. Use the same headings in the key.

1. **The family**: each parent and child, every given name, middle name, surname, former surname and nickname.
2. **Relatives and household**: new partners, grandparents, siblings, step-children, other children in either home.
3. **Other people named by the parties**: friends, neighbours, former partners, work contacts.
4. **Treating practitioners and teachers**: doctors, psychologists, counsellors, teachers, child-care staff, supervisors of time.
5. **The author and the author's office**: the expert or report writer, practice name, staff, building and street names of the rooms.
6. **Lawyers and judicial officers**: solicitors, barristers, firms, the Independent Children's Lawyer, registrars and judges.
7. **Schools, services and employers**: named schools, child-care centres, clinics, contact centres, employers, businesses.
8. **Places**: suburbs, towns, streets and named local places tied to the family.

Then list the non-name identifiers: every court file number in every form it is written (with and without a prefix, with a slash and with "of"), including file numbers from other courts and police or agency reference numbers, party initials in the title, dates of birth, telephone numbers, email addresses, web addresses and sharing links, ABNs, provider and registration numbers, post office boxes, street addresses, vehicle registrations, account numbers.

Rules for the list:

- **Each word is its own entry.** List a first name and a surname separately, so each is replaced wherever it appears alone.
- **Catch every spelling.** Search for misspellings and variants in the document (a name spelt three ways, a dropped letter) and record them as variants of the main spelling. They take the same pseudonym.
- **Catch short forms.** A nickname gets its own entry and a matching short pseudonym (invented example: Dominic to Desmond, so Dom to Des).
- **Names that are also words.** If a name is also an ordinary word (invented examples: Rose, Will, May, Mark), it is replaced when capitalised. Check each hit by eye, because a sentence can begin with the ordinary word.
- **Do not list** general programs and services (a parenting course by its public name, a national helpline), countries, or the court itself.

Show the user the list and ask them to add anyone you missed. People know names in their own matter that a reader will not spot.

### Step 2. Choose the pseudonyms

- **Same kind.** A given name becomes a given name, a surname a surname, a suburb an invented suburb, a firm an invented firm.
- **About the same length, or shorter.** The new name has to fit in the old name's space on the page.
- **Unique.** No pseudonym is used twice, and no pseudonym is the real name of anyone else in the document or the matter.
- **Invented places.** Use made-up suburb and street names, not real ones, so the copy does not point at a different real place.
- **Do not contradict the text.** If the document discusses a person's cultural background, pick a name that does not clash with what the document says.
- **Not a common word.** Avoid pseudonyms that are also ordinary words.
- **Keep families together.** People who share a surname in the original share a surname in the copy.
- **Numbers.** Replace digits of a file number, ABN or provider number with zeros, keeping the format (invented example: ABC1234/2029 to ABC0000/2029). Dates of birth become "[removed]". Telephone numbers become "[phone]", email addresses "[email]", web addresses and sharing links "[link]".

Dates of events, ages, occupations and countries are **not** changed. List them in the key under "Not changed".

### Step 3. Write the map

Fill in a copy of `assets/map-template.json` with the groups, entries, variants, identifiers, pages to remove and the "not changed" list. This file is the key in machine form. Keep it private and do not paste it into a reply meant for anyone but the user.

### Step 4. Decide which pages cannot be fixed by replacing text

- **Scanned pages** (a signed letter of instruction, a handwritten form): names inside a picture cannot be replaced. Replace the page with a note page. Keep the page in place so the page count does not change.
- **Pages that add identity and no substance** (the author's curriculum vitae, a fee schedule with bank details): replace with a note page.
- **Images on otherwise good pages** (signatures, letterhead logos): remove the image and leave the text.

The note on a replaced page follows this form, and says what the page was without naming anyone:

> [Page 12 of the original: scanned first page of the joint letter of instruction to the single expert. Removed from this pseudonymised copy because names in a scanned image cannot be replaced.]

### Step 5. Make the copy

For a PDF, run:

```
python3 scripts/pseudonymise_pdf.py SOURCE.pdf MAP.json OUTPUT.pdf COUNTS.json
```

It replaces names (as written, in capitals, and with a plural or possessive ending), replaces the listed identifiers, tags every email, link and telephone number, removes dates that follow "DOB" or "date of birth", swaps the listed pages for note pages, removes images on the listed pages, strips the file's metadata, and saves the file so the old text is gone and not merely covered. It needs PyMuPDF (`pip install pymupdf`).

Read what it prints:

- **`scanned_pages_with_no_text`**: pages it could not search. Go back to Step 4 for each.
- **`check_these`**: replacements that did not fit the space. Look at those pages. If the text overlaps or is cut off, pick a shorter pseudonym and run again.
- **`counts`**: any name with a count of 0 was not found. Check its spelling.
- **`possible_file_numbers_not_in_map`**: anything left in the copy that is shaped like a court file number (for example "ABC1234/2029" or "ABC 1234 of 2029"). The script only reports these; it does not remove them. Add each real one to the map and run again. Ignore a hit that is not a file number.

Gaps appear where a short pseudonym replaced a long name. That is expected and is left alone: closing the gap would move the text and could change a line or page break.

For a Word or text document, apply the same map with whole-word, match-case find and replace, then do Steps 6 and 7 by hand. The scripts are for PDF only.

If you have no way to run code, do Steps 1 to 4, give the user the map as a table, and tell them plainly that you have not made or checked the copy.

### Step 6. Check the copy

Run:

```
python3 scripts/verify_clean.py OUTPUT.pdf MAP.json
```

It searches the page text, the metadata and the raw contents of the file for every real name, variant and identifier. "NOT CLEAN" means stop and fix. Lines marked "LOOK" are either a name appearing in another letter case, usually an ordinary word, or something shaped like a court file number that was not in the map; read each one.

Then check by eye, because the script cannot:

1. Look at the first page, the last page, every letterhead and every signature block. These carry the most identifiers.
2. Look at every page the script could not search.
3. Read one full page from the middle against the original. The wording must be identical apart from the replacements.
4. Search the copy for each **pseudonym** and confirm it only appears where its real name did.
5. Look for identifiers the map did not cover: a street address, a vehicle registration, a house name, a child's sports club.

Leave the author's own text alone. Do not correct typing errors, fill in a placeholder the author left, or tidy the layout. Note any such feature in the key so the reader knows it is in the original.

### Step 7. Write the key

Run:

```
python3 scripts/make_key.py MAP.json COUNTS.json KEY.docx
```

The key has, in this order: a heading and a line saying it is private and who it was prepared for; the source document and page count, with the statement that page and paragraph numbers are unchanged; one table per group (real name, pseudonym, times replaced); identifiers removed or changed; pages removed and replaced with a note; **not changed (these can still identify the family)**; and a technical note with the total number of replacements and the result of the check in Step 6.

### Step 8. Deliver

Name the files so their status cannot be missed:

- `[Document] - PSEUDONYMISED COPY - for [who] only - DD.MM.YYYY.pdf`
- `KEY to pseudonymised [document] - PRIVATE - keep separate - DD.MM.YYYY.docx`

In the reply, say in a few lines: how many replacements were made, which pages were replaced with a note, what was left unchanged, the result of the check, and the first point from "what a pseudonymised copy is not". Tell the user to store the key apart from the copy and never to send the two together.

## Rules that do not bend

1. **Never put a real name from the document into anything except the key and the map.** That includes examples, file names, chat summaries and error messages.
2. **Never send the key with the copy,** and never upload the key to another service.
3. **Never describe the copy as anonymous, de-identified or safe to share.**
4. **Never change the substance.** No rewording, no deleted paragraphs, no corrected errors. Only the listed identifiers change.
5. **Never skip Step 6.** A copy that has not been checked is not delivered as a pseudonymised copy.
6. **A page that cannot be made clean is removed, not left.**

## Files

| File | Use |
|---|---|
| `scripts/pseudonymise_pdf.py` | Makes the copy from a PDF and a map |
| `scripts/verify_clean.py` | Checks the copy for anything left behind |
| `scripts/make_key.py` | Writes the key as a Word file |
| `assets/map-template.json` | An invented example of the map, to copy and fill in |
