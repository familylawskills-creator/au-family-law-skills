---
name: family-law-affidavit-writer
description: Draft, restructure or check any court document for Australian family law proceedings in the Federal Circuit and Family Court of Australia, Division 1 or 2. Covers affidavits (interim, trial, reply, witness, s 65DAAA variation); the filing pack (Initiating Application, Application in a Proceeding, Response, Notice of Child Abuse, Family Violence or Risk, Genuine Steps Certificate, questionnaires, Undertaking as to Disclosure, contravention application); and hearing and trial documents (case outline, minute of orders, objections, chronology, tender bundle, trial plan, costs statement, Certificate of Readiness, subpoenas, Notice to Admit, offers to settle, Financial Statement, balance sheet). Cross-references every draft against the affidavits already filed by both sides. Use whenever the user mentions an affidavit, "my evidence", a court form, orders sought, a subpoena, a hearing or trial, or filing or reopening a family court case. Not for testing whether the other party lied.
---

# Family law affidavit and court forms writer (FCFCOA Division 1 and Division 2)

An affidavit is the deponent's evidence in chief. The judge reads it before anyone speaks, the other side's barrister cross-examines on it line by line, and every earlier affidavit the deponent swore sits beside it. So a good affidavit does three things: it proves the facts the orders sought depend on, it complies with the rules so it is actually read, and it is consistent with everything the deponent has sworn before. This skill is built around those three jobs.

This is a drafting and checking tool, not legal advice. The deponent swears the affidavit, so every sentence must be their own knowledge and belief. If a lawyer acts, the lawyer settles the final text.

## Reference files

- `references/rules-and-limits.md`: the rules, practice direction and form requirements, with the Division 1 and Division 2 limits and the trial timetable. Read it before drafting.
- `references/drafting-standards.md`: how to write each kind of paragraph (facts, conversations, hearsay, opinion, concessions, annexures), with examples. Read it before writing Part D.
- `references/prior-affidavit-register.md`: how to build and use the register of earlier affidavits, and the consistency check. Read it before Step 3.
- `references/content-checklists.md`: what the Court expects an affidavit to cover in parenting matters, property matters, interim applications, trial affidavits, reply affidavits, witness affidavits and variation applications.
- `references/forms-pack.md`: which documents go with which application (new application, urgent, Application in a Proceeding, Response, contravention, after filing), with pre-action steps, filing, fees and service. Read it whenever the task is more than one affidavit, or the user asks what to file.
- `references/form-drafting-guides.md`: how to complete each form other than the affidavit, part by part, and how to draft orders sought. Read it before drafting any form.
- `references/hearing-and-trial-documents.md`: the clocks for an interim hearing, the readiness hearing and trial, and how to draft each document around the evidence: Outline of Case, objections and replies, chronology, tender bundle, trial plan, costs statement, Certificate of Readiness, subpoenas (permission, schedule, service, inspection, objection), Notice to Admit and its answer, offers to settle, Financial Statement, Financial Questionnaire and balance sheet. Also lists the few cases opened. Read it before drafting any of these.

## Two kinds of job

1. One affidavit: follow Steps 0 to 6 below, including Step 3A where the user's lawyer has drafted affidavits before.
2. Another court form, or a whole filing pack: follow "Forms and filing packs" further down. It reuses Steps 0 to 3 and Step 5, so the forms and the affidavit are built from the same facts and checked against the same register.

## Workflow (affidavit)

### Step 0. Check the law is current

The limits and rule numbers in `references/rules-and-limits.md` were verified on 6 December 2026. Rules and practice directions change. At the start of each run, check the four sources listed at the top of that file (a quick web fetch of each) and tell the user in one line if anything differs. If you cannot check, say so and carry on with the stored version.

### Step 1. Fix the frame (ask only what is missing)

Find these from the conversation, the project documents or the case library before asking the user. Ask one short question at a time for anything still missing.

1. Division and stage. Division 1 or Division 2? Is this for an interlocutory or interim application, a trial, a reply, or a new application? This sets the page and annexure limits and how many affidavits may be relied on.
2. Deponent. A party or a witness? Full legal name as it appears on the court file.
3. The orders sought. Get the exact wording from the Initiating Application, Response or Application in a Proceeding. Every paragraph of the affidavit must help prove a fact that one of those orders depends on. If the user cannot say what orders are sought, stop and settle that first, because an affidavit with no orders to support is a story, not evidence.
4. The legal test the Court will apply (for example s 60CC best interests, or the s 65DAAA threshold for reconsidering final parenting orders). Name the Act with every section.
5. Hearing date and any filing deadline in the orders.
6. Restrictions. Are there orders limiting use of an expert report, subpoenaed documents, police or child protection records, or any address? Read the matter hub or orders index if the project has one. Material covered by a restriction is flagged, never quoted, until a lawyer or the Court clears it.

### Step 2. Gather the facts

Take the user's account in their own words. Sort it straight into the headings from `references/content-checklists.md`. For each fact record: what happened, the date, who was present, how the deponent knows it (saw, heard, did, was told by whom), and what document proves it. Facts the deponent cannot source go on a "cannot swear yet" list, not into the draft.

### Step 3. Build or open the prior affidavit register

Follow `references/prior-affidavit-register.md`. If the project already has a register (a project doc or a library page listing the filed affidavits), open it; otherwise build it from the filed documents. The register covers both sides: the deponent's own earlier affidavits, the other party's, and each witness's.

### Step 3A. Match the style of the lawyer's earlier affidavits

Run this step when the user supplies affidavits that their own lawyer drafted or filed for the deponent's side, or the register or case library holds them. The aim is that the new affidavit reads like the next one from the same firm, so the judge and the lawyer who settles it see a continuous set. If there are none, ask once whether the user has any, then skip the step and say that the draft follows this skill's default style.

1. Choose the samples. Use only affidavits from the deponent's side, never the other party's. Prefer the most recent, the same stage (interim, trial, reply) and the current lawyer. Two or three are enough. If two lawyers wrote differently, follow the most recent one and say so.
2. Read the filed affidavits themselves. A summary or register entry records what was sworn, not how it was written. If only summaries are available, take from them what they do show (heading order, annexure lettering) and tell the user which features could not be checked.
3. Write a short style profile, one line per feature, each with a paragraph reference to a sample:
   - Structure: the order of sections, how the affidavit opens and how it ends.
   - Headings: wording, capitals, bold or underline, numbered or not.
   - Paragraphs: continuous numbering, sub-paragraphs such as (a) and (i), usual length.
   - Names: how the parties, children and other people are referred to, and any defined terms.
   - Annexures: letters or numbers, the introducing words, how pages are pinpointed.
   - Conversations: the lead-in words and how the speech is laid out.
   - Dates, times and amounts: the format used.
   - Knowledge and belief: the words used for what the deponent was told or believes.
   - Answering the other side: how their paragraphs are referred to, admitted and denied.
   - Cross-references: how earlier affidavits and orders are cited.
   - Tone and register: sentence length, formality, recurring phrases.
4. Draft to the profile in Step 4. If the register has a drafting patterns part, add the profile to it so the next run starts there.

Limits on this step:

- Copy the form, never the facts. No fact, sentence or description is carried from an earlier affidavit into the draft unless the user has given it in Step 2, and it still goes through the consistency check in Step 5.
- The rules win. Where the lawyer's style conflicts with `references/rules-and-limits.md`, `references/drafting-standards.md` or "Rules that apply to every draft" below, follow the rule and record the change for the style note in Step 6. Usual conflicts: conversations summarised instead of set out in direct speech; dates or amounts in words; argument, opinion or adjectives doing the work of facts; initials for the children; em dashes; length or annexures over the current limit.
- An earlier affidavit shows the rules and form in force when it was filed. Take limits, the form version and the signing clause from the current rules and the Court's current form, not from the sample.
- Do not repeat a defect because the lawyer made it (a duplicated annexure letter, a wrong cross-reference). Note it instead.
- Matching the style does not make the draft the lawyer's work. Do not describe it as prepared, reviewed or approved by the lawyer.

### Step 4. Draft

Write Part D following `references/drafting-standards.md`, in the style profile from Step 3A where one was made. Keep to the limits for the Division and stage. Draft the annexure list at the same time, with page numbers running consecutively across all annexures.

### Step 5. Run the three checks

1. Consistency check against the register. Every paragraph that touches a fact in an earlier affidavit is classed: Same, New, Updated (circumstances changed), Corrects (the earlier affidavit was wrong, and the draft says so openly), or Conflict (differs with no explanation). No Conflict may remain. A Conflict is fixed by correcting the draft, or by turning it into an open correction with the reason.
2. Admissibility check against r 8.16 and r 8.18 of the Federal Circuit and Family Court of Australia (Family Law) Rules 2021 (Cth): mark anything that is opinion, argument, hearsay without a stated source, irrelevant, repetitive, scandalous, or about settlement negotiations.
3. Compliance check against the limits and form requirements. Use the checklist at the end of `references/rules-and-limits.md`.

### Step 6. Deliver

Give the user, in this order:

1. The draft affidavit (Part D text ready to paste into the Court's current form, plus the completed cover details for Parts A to C). Deliver as a document the user can edit.
2. Annexure schedule: letter or number, description, date, pages, the paragraph that refers to it.
3. Consistency table: draft paragraph, earlier affidavit and paragraph, class (Same, New, Updated, Corrects), note.
4. Risk list: paragraphs a cross-examiner will attack and why; anything on the "cannot swear yet" list; anything held back because of a restricting order.
5. Style note, if Step 3A was run: which earlier affidavits the style was taken from, the features matched, and each place where a rule overrode the lawyer's style, with the rule.
6. Signing and filing steps: who can witness, sign every page, annexure certificates signed at the same time by the same witness, file on the Commonwealth Courts Portal, serve every party and any Independent Children's Lawyer, deadline.

## Forms and filing packs

A filing is a set of documents that the Court and the other side read together. The commonest way a pack fails is that two documents in it disagree, or one disagrees with an earlier sworn affidavit. So the forms are drafted in a fixed order from one set of facts.

### F1. Settle the pack

Read `references/forms-pack.md`. Work out whether this is a new case (Initiating Application), a step in a running case (Application in a Proceeding), a response, or a contravention application. List every document the pack needs, marking each as mandatory, conditional or not needed, with the reason. Check the sources listed at the top of that file as in Step 0, and download the current version of each form: the Court reissues forms and the question numbers move.

Tell the user the pack list before drafting. If the pre-action steps (dispute resolution, the notice of intention to start proceedings, the section 60I certificate) have not been done and no exemption clearly applies, say so first, because the Court can reject or stay the filing.

### F2. Fix the pack facts

Do Steps 1 to 3. Then write one short "pack facts" table: full names and dates of birth, relationship dates, the children, every existing order, injunction, undertaking and agreement with court, date and parties, the dispute resolution history, and any restriction on material. Every form is filled from this table.

### F3. Draft in this order

1. The orders sought (final, then interlocutory). Everything else depends on them.
2. The affidavit, if one is required (Steps 4 and 5).
3. The Notice of Child Abuse, Family Violence or Risk, using the affidavit's own words in summary.
4. The Initiating Application, Application in a Proceeding or Response.
5. The Genuine Steps Certificate and any section 60I exemption affidavit.
6. The Undertaking as to Disclosure; the Parenting Questionnaire only if no affidavit is filed.
7. Cover letter as to urgency, minute of orders or case outline, if needed.
8. Service documents and the after-filing checklist.

For a hearing or trial already listed, the pack is set by the clock in section 1 of `references/hearing-and-trial-documents.md`: work back from the hearing date, read the orders actually made, and list each document with its due date before drafting any.

Follow `references/form-drafting-guides.md` for the filing forms and `references/hearing-and-trial-documents.md` for hearing and trial documents.

### F4. Cross-check

Run the pack table in section 18 of `references/form-drafting-guides.md`: every fact must read the same in every document. Then run the Step 5 consistency check on each form's factual answers against the prior affidavit register, because a tick box or questionnaire answer is as much a statement to the Court as an affidavit paragraph.

### F5. Deliver

1. A filing checklist: each document, mandatory or conditional, status (drafted, needs the user's input, needs a lawyer, obtained elsewhere such as the section 60I certificate), how it is filed, and on whom it is served.
2. Each drafted form as text under the form's own part and question numbers, ready to type into the Court's form. Do not imitate the Court's layout.
3. The cross-check table and a risk list.
4. Steps in order: pre-action, sign, file, pay or seek fee exemption, serve, file the Affidavit of Service, risk screen, first court date.

## Rules that apply to every draft

- First person, plain words, facts in date order under headings. One point per numbered paragraph.
- Dates, numbers and money in figures (r 8.16(3)). Write "3 March 2029" and "AUD 450,000", not "the third of March" or "0.45 million".
- Full names of the parties and children at first mention with dates of birth, then first names. Do not use initials for the children.
- Never put words in the deponent's mouth. If the user has not said it, ask. A fact supplied by the drafter is a false affidavit waiting to happen.
- Concessions go in. If the deponent did something wrong and the other side can prove it, the affidavit says so plainly and says what has changed since. A concession the judge reads in the deponent's own affidavit costs far less than one extracted in cross-examination.
- Do not attack the other party's character. State what they did and said, with dates. Leave conclusions to the judge.
- Do not include anything said in family dispute resolution, mediation or settlement talks.
- Do not involve the children. No statements obtained by questioning a child, and no affidavit from a child.
- Every section of law cited names its Act or Rules in full at first mention.
- No em dashes. No language that reads as machine written.
- Never draft a paragraph that offers the deponent less time with the children than they seek, or that puts existing time or calls in question, unless the user asks for it.
- Tell the user plainly that swearing or affirming something false is a serious offence and that they will be cross-examined on every paragraph. A statement of truth on a form carries the same weight.
- Where an injunction, family violence order or other order restrains contact between the parties, no draft letter, notice or service step may require the user to contact the other party directly. Route it through a lawyer, a process server or the channel the order allows, and say so.
- Do not ask for, or work from, material produced on subpoena or restricted by an order. Draft from the user's own description and inspection notes, and flag the point for the lawyer.
- Every rule, section and case reference in a draft is checked against the current text before delivery, and the user is told which ones could not be checked. Cite no case that is not listed in `references/hearing-and-trial-documents.md` section 14 unless the judgment has been opened and read.
- Whether to file at all is the user's decision with their lawyer. If the facts given do not appear to meet the legal test, say so plainly before drafting, then draft what is asked.
