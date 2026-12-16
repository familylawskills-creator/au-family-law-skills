# Changelog

Changes to the skills in this repository, newest first.

## 16 December 2026

### family-law-affidavit-writer (new skill)
- Drafts, restructures or checks an affidavit for the Federal Circuit and Family Court of Australia, Division 1 or Division 2, and builds a register of every affidavit already filed by both sides. Each new paragraph is classed against the register as Same, New, Updated, Corrects or Conflict, and no Conflict may remain.
- Also covers the filing forms (which documents go with which application, and how to complete each) and hearing and trial documents (outline of case, objections, chronology, tender bundle, trial plan, costs statement, subpoenas, Notice to Admit, offers, financial forms).
- Style matching: where the user supplies affidavits their own lawyer drafted, the skill writes a short style profile and drafts to it. The form is copied, never the facts, and the current rules win over the earlier style.
- Limits built in: never supplies facts the user has not given, concessions go in, no restricted or subpoenaed material, every reference checked before delivery. All examples are invented.
- Items marked "[Report]" in the skill were taken from a research report and not opened. Not tested with other users and not reviewed by a lawyer.
- README.md, GETTING-STARTED.md, USER-MANUAL.md, SCOPE.md and PROVENANCE.md now list the new skill.

### Lists
- `report-pseudonymiser` added to the skill tables in GETTING-STARTED.md, USER-MANUAL.md, SCOPE.md and PROVENANCE.md, where it was missing.

## 15 December 2026

### hostile-allegation-response-practice (new skill)
- Practice for a parent answering family violence allegations put harshly by a professional who has heard only the other parent's side: a treating practitioner, family violence worker, school, contact service, caseworker or report writer. The AI plays the professional and asks one question at a time.
- Each answer is scored out of 10 on six lines (calm, truthful and accurate, no attack, child-focused, brief, facts not opinion), with a cap of 3 for attacking the other parent, giving ground under pressure, shrinking something accepted, or going at the questioner.
- Limits built in: generic personas only, no restricted documents, no scripted answers, and the worst case level is off unless the user turns it on. All examples are invented.
- Not tested with other users and not reviewed by a lawyer or psychologist.
- README.md, GETTING-STARTED.md, USER-MANUAL.md, SCOPE.md and PROVENANCE.md now list the new skill.

## 9 December 2026

### Downloads
- The skills are now also published as a release with one file, `au-family-law-skills.zip`. The download links in README.md, GETTING-STARTED.md and USER-MANUAL.md point to the latest release. The Code button and Download ZIP still work.

### report-pseudonymiser (new skill)
- Makes a pseudonymised copy of a report or court document and a separate private key. Every person, firm, school, service and place name is replaced with a consistent invented one; dates of birth, file numbers, phone numbers, emails and links are removed; scanned pages are swapped for a note; page and paragraph numbers stay the same.
- Three scripts for PDF files: one makes the copy, one checks that no real name is left in the text, the metadata or the file contents, and one writes the key as a Word file. All examples and the map template are invented.
- The skill says plainly that a pseudonymised copy is still the document: a court's limit on who may have a report applies to the copy too.
- Safety net for case numbers: both scripts now report anything left in the copy that is shaped like a court file number and was not listed in the map. A file number is still only replaced when the map lists it.

### single-expert-report-review
- After testing Step 1D on a fictional report with three AI tools: the reading guide test is now a named section of the formal review, so it cannot be skipped without leaving a visible gap; any fact found in the part the note says can be left must be named in the Step 1D result; and the skill now says two of the three results can apply together.
- **New Step 1D: test the author's own reading guide.** Where a report tells the reader which sections to read and which section is "the data", the skill now checks that note against how the report is built: section sizes, every cross-reference, where the source material sits, whether each main opinion can be traced to its fact, and what a reader who follows the note would miss.
- Three results: the guide matches; the guide is workable as advice but wrong as a description; or a reader following it would miss something material.
- Stated limits: a method point going to weight and questions, not proof of dishonesty or bias, and not a regulator ground by itself.
- One new item in Domain 3.

## 8 December 2026

### party-solicitor-conduct-review
Lessons from a reply letter to a regulator drafted with this skill:
- **New Step 7: stress-test every ground before writing.** Five checks: who actually did the act; whether the ground survives the complainant's own concessions; whether the document says what the ground needs; the innocent explanation; and whether the dates and counts work.
- Each ground is now graded Strong, Arguable or Weak. Strong grounds lead. The skill tells the user which grounds are Weak and recommends leaving them out.
- Where the document shows another person did the act, the ground against the named solicitor becomes a supervision ground (ASCR rule 37.1) or a separate respondent.
- Four new entries under "Common failure modes to avoid".
- "Write the report" is now Step 8.

## 1 December 2026

### icl-transcript-review
- **Corrected the Guidelines paragraph numbers.** The paragraph finder (`references/icl_guidelines_2024_key_paras.md`) was rebuilt from the published Guidelines for Independent Children's Lawyers (updated 2024). The earlier file used numbers that did not match the published text. About thirty citations in the compliance framework, the skill file, the report template and the case notes were corrected to match. Examples: family violence and risk is 5.3 and 5.6 (was 7.5); the s 102NA duty is 5.7 (was 7.5.3); discharge is 7.7.1 (was 7.14); cross-examination is 7.12.8 (was 7.9.2); consent orders are 7.11.4 and 7.12.10 (was 7.12.2).
- Costs: s 117 replaced with s 114UC (costs of the independent children's lawyer) and s 114UB (costs generally) for 10 June 2025 onward.
- Added notes that the Guidelines still say "Division 12A" and "Regulation 7 Family Consultant", with the current names.
- If you used this skill before 1 December 2026, re-check any Guidelines paragraph number in the result.

### party-solicitor-conduct-review
- New step: check the solicitor's status on the register and identify the supervising principal (Uniform Law ss 34, 35, 49).
- New costs rows and table entries: ss 173, 175, 177, 187, 188, 190, 191, 193, 194, 207.
- Corrected Uniform Law citations: itemised bills are s 187 (was s 194); non-compliance with a notice is s 298(h) (was s 298(f)); trust money sections restated; s 468 removed as a confidentiality source.
- New section on how a complaint moves through Chapter 5, from making to internal review (ss 265 to 321).
- New sections "Naming every respondent" and "Prospects: the other side's lawyer", with a plain statement of when such a complaint is likely to be closed without investigation.
- Sections 71B and 90RI (statutory disclosure duty) now stated to apply only to proceedings instituted on or after 10 June 2025.
- Time limits expanded: costs disputes, itemised bills, costs assessment, internal review.

### family-orders-compliance-check
- Added s 70NADA (burden of proof for reasonable excuse) and s 70NAE (standard of proof).
- Costs reference updated: s 117 became s 114UB on 10 June 2025.

## 27 November 2026

**single-expert-report-review**

Lessons from running the skill on a family consultant's report (Track A):

- New Step 1C: reconcile the date of every alleged incident in the report against the filed documents, including the year.
- Children: read the sentences that record what the child said word by word, and record any that stop part way.
- Order, scope and form: compare the tick boxes on the report's information-sources page with what the body says was done and read.
- Step 1B: record the material cut-off (last filed document supplied, interview dates, report date) and mark the gap "Not assessable".
- Step 1: scanned court forms and affidavits need OCR, and quotations taken from OCR text must be checked against the page.
- Currency: score against the law in force when the report was written, and say where only the current text was checked.
- Errors in the court's order go in a separate note and are not scored against the author.
- New output section: "What the report did properly".
- If final orders have been made, say the within-proceedings routes are spent and list what remains.
- "Not assessable" items are counted separately, outside the severity totals.

Earlier the same day:

- New Step 1B: sort every document supplied into four groups by whether the author had it.
- New rule "Confirm every number": check every section and rule number in the output against the live law before delivering.

**Whole repository**

- Free use widened to anyone involved in family law proceedings, including lawyers and other professionals. Every user is responsible for checking the law a skill cites. See `LICENSE.md` and `DISCLAIMER.md`.
- New illustrated `USER-MANUAL.md`, and instructions for using the skills on other AI tools.

## 26 November 2026

**single-expert-report-review**

- Now covers court report writers as well as psychiatrist single experts: three tracks (family consultants under s 62G and r 8.11; private psychologists and social workers as single experts; other private reports), with a Track A checklist (Domains F1 to F6), severity list and challenge routes.
- New gate check 4: release restriction. A court order limiting who may see a report comes before s 114S(2)(d).
- New Step 1A: reconcile what the expert says was received against the record of what was sent.
- Each defect is counted once. Pinpoints are checked before delivery. No citations beyond those the skill names.
- Part 7.1 of the Rules and rule 8.11 checked against Compilation No. 4. Three wording corrections.
- Family Law Act sections checked. Section 69ZT corrected to section 102NL (in force from 10 June 2025). Three wording corrections.

**Whole repository**

- First public release: five skills, with a disclaimer, licence, scope and provenance files.
