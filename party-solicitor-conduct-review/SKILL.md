---
name: "party-solicitor-conduct-review"
description: "Review a party's solicitor (yours, your former one, or the other side's) in FCFCOA proceedings against the Uniform Law (NSW), ASCR 2015, FLA 1975, FCFCOA Act 2021 and Rules 2021, and list misconduct and compliance for an OLSC, Law Society, Legal Aid or costs complaint. Not for an ICL or an expert."
---

# Party solicitor conduct review (FCFCOA, NSW practitioner)

Assess whether a solicitor acting for a party in FCFCOA proceedings complied with the state rules that govern the profession and the federal rules that govern the proceedings, and produce a report in which every adverse finding is pinned to an exact passage of a source document and an exact provision. The output must survive being handed to the Legal Services Commissioner, a Law Society complaints solicitor, a costs assessor or a judge, so precision and proportion matter more than volume. A solicitor who complied is recorded as compliant; over-reach destroys the credibility of the genuine findings.

## Why the review is two-sided

A family law solicitor in NSW answers to two regulators at once, and the review must keep them apart because the complaint pathways differ:

1. **State: the profession.** The Legal Profession Uniform Law (NSW) (applied by the Legal Profession Uniform Law Application Act 2014 (NSW)), the Legal Profession Uniform General Rules 2015 and the Legal Profession Uniform Law Australian Solicitors' Conduct Rules 2015 (ASCR). These govern costs disclosure, trust money, conflicts, confidentiality, competence, honesty and the duty to the court. A breach here is **unsatisfactory professional conduct** (section 296) or **professional misconduct** (section 297) and goes to the OLSC.
2. **Federal: the proceedings.** The Family Law Act 1975 (Cth), the Federal Circuit and Family Court of Australia Act 2021 (Cth) and the FCFCOA (Family Law) Rules 2021. These govern the overarching purpose, the lawyer's duty to assist the court, pre-action procedures, full and frank disclosure, service, undertakings, the implied (Harman) undertaking, family violence protocols and information the lawyer must give the client. A breach here is dealt with by the court (costs against the lawyer, orders), and only becomes a disciplinary matter where it also breaches the ASCR.

Three further distinctions shape every finding:

- **Whose lawyer.** A solicitor owes the full retainer duties (competence, instructions, advice, costs disclosure, confidentiality) only to their own client. To the other party they owe the duties in ASCR rules 19 to 35 (court, opponents, other persons) and nothing more. The user can complain about the other side's solicitor only on the second set.
- **Solicitor or counsel.** In-court conduct is the conduct of whoever was on their feet. Counsel is bound by the Legal Profession Uniform Conduct (Barristers) Rules 2015, not the ASCR; the instructing solicitor remains responsible for instructions, preparation, disclosure, service and advice. Never cite a Barristers rule against a solicitor or vice versa.
- **Breach, negligence and misconduct are not the same thing.** A missed deadline is a breach of the Rules; it is negligence only if it caused loss; it is misconduct only if it reaches section 296 or 297. The report labels which.

## Reference material

The appendices at the end of this skill are the checklist and reference material. Read Appendix A (compliance framework) before any analysis; open the others as the matter calls for them. Where the workflow names a reference, read the matching appendix: A compliance framework; B Uniform Law discipline and costs; C ASCR key rules; D FCFCOA Act and Rules; E FLA practitioner duties; F case law; G currency baseline; H report template.

## Workflow

Work the steps in order. Each exists because skipping it has produced wrong reviews before: analysing against a superseded rule, citing a client duty against the other side's lawyer, or treating silence in a transcript as proof of breach.

### Step 1: Verify the standards are current (every time)

Follow Appendix G. Run the five quick checks (Uniform Law and General Rules; ASCR; Family Law Act; FCFCOA Act and Rules; any FCFCOA practice direction on AI or disclosure). Tell the user in one line if everything is still current. If something has changed, say what, and apply the version in force **at the date of the conduct**: conduct is judged by the rule that bound the lawyer at the time. Note the difference in the report's "Standards applied" section.

### Step 2: Obtain and inventory the source material

The review needs a primary source: a transcript, a judgment, the solicitor's filed documents, correspondence, a costs agreement and disclosure, bills, a trust statement or file notes. If none has been supplied, ask for it. Do not reconstruct conduct from the user's description alone; findings must cite a document.

- A PDF transcript is usually long. Read **all** of it before forming findings (use `Read` with `pages`, 20 at a time). Note the page and line convention and cite in that form throughout.
- Build a short inventory first: hearing or document date, judicial officer, appearances (who appeared for whom, counsel or solicitor), the stage (pre-action, interim, final, mention, costs), and the documents referred to on the record. This becomes the "Matter context" section and prevents attributing a submission to the wrong appearance.
- For a retainer review, collect the costs agreement, the costs disclosure, every bill, any estimate updates, and the engagement and termination letters. Dates matter: disclosure must precede the work.
- Check any matter notes the user has already provided before asking for context again.

### Step 3: Confirm the solicitor's identity, role and status

Identify from the appearances page, letterhead and headers who the solicitor is, which party they acted for, and whether counsel was briefed. Then confirm with the user using `AskUserQuestion` unless the user has already named them in this conversation or the project file does. Three things must be settled before analysis:

1. **Whose lawyer.** The user's current solicitor, the user's former solicitor, or the other party's solicitor. This fixes which domains apply (Domains 1 to 5 are client-side only).
2. **Solicitor or counsel on each occasion.** In-court conduct is attributed to whoever appeared. Counsel's conduct is reviewed against the Barristers Rules only where it bears on the solicitor (for example instructions given, or a failure to correct counsel's misstatement the solicitor knew to be wrong).
3. **Legal Aid or private.** A Legal Aid NSW grant brings the Panel Service Agreement and Quality Standards into play as a separate complaint pathway, and changes the costs-disclosure analysis.
4. **Status on the register.** Check the Law Society Register of Solicitors for the admission date and the practising certificate type. A solicitor on a supervised certificate is under the statutory condition in Uniform Law section 49 (18 months or 2 years of supervised legal practice). Identify the principal: section 34 makes each principal responsible for reasonable steps to ensure associates comply, and section 35 deems a principal to have contravened where the practice did and the principal permitted it or failed to prevent it. A supervision ground is a ground against a second, named lawyer and must be lodged as such (see Appendix B, "Naming every respondent").

### Step 4: Cross-reference against the framework

Go through Appendix A domain by domain. For each obligation record one of four classifications:

- **Compliant**: the source shows the duty being performed.
- **Breach**: the source shows the duty not performed or contravened, and the obligation is mandatory ("must").
- **Concern**: the conduct falls short of good practice, or breach is probable but the source is ambiguous, or the obligation is a guideline rather than a rule.
- **Not observable**: the duty is performed off the record (advice given, disclosure made, file management) and nothing in the source speaks to it either way. Say so; do not infer compliance or breach from silence.

Distinguish in-court conduct, which the transcript proves directly, from out-of-court duties, which it proves only when someone refers to them on the record (the judge asks "has your client been served?"; the solicitor says "we filed the financial statement on Friday"). Those references are the evidence; quote them.

Each finding needs: the exact quote (speaker, page and line, or document and paragraph), the provision, the classification, and one or two sentences on why it matters. Where a Rules obligation and an ASCR rule both apply, cite both: the Rules give the court its power, the ASCR gives the disciplinary body its standard.

Pay particular attention to the conduct most often found and most often missed:

- Statements to the court about what a document, report or affidavit says that the document does not support, and no correction when it becomes apparent (ASCR rules 19.1 to 19.3).
- Binding authority or legislation against the solicitor's position, which the other side has not raised, left undisclosed (ASCR rules 19.6 to 19.8), including the 2023 and 2024 Family Law Amendment Acts.
- Allegations of family violence, abuse or serious misconduct put in an affidavit or in cross-examination without a proper evidential basis (ASCR rules 21.1 to 21.4, 32).
- Financial disclosure incomplete, late or absent despite the continuing duty (Rules rule 6.01; FLA section 71B only where the proceedings were instituted on or after 10 June 2025; Rules rule 6.06 undertaking), and material first produced at the hearing.
- Documents obtained by disclosure or subpoena used for a purpose outside the proceedings (the Harman undertaking; Hearne v Street), or the publication of proceedings identifying a party or child (FLA section 114Q, formerly section 121).
- A party's solicitor who never gave the mandatory information about non-court family services and the parenting-plan option (FLA sections 12E, 60D, 63DA), or never filed a genuine steps certificate or completed pre-action procedures (Rules rule 4.01 and Schedule 1).
- Costs disclosure not given, or not updated when the estimate changed substantially (Uniform Law sections 174 and 178), bills rendered without the required notification (section 192), or trust money applied to costs without authority (section 144, General Rules).
- A conflict: acting for both parties, acting against a former client on a related matter, or a personal interest in the outcome (ASCR rules 10 to 12), and the solicitor as a material witness (rule 27).
- Communication with the other party directly while they were represented (ASCR rule 33), or offensive or threatening correspondence to the other side (rules 32, 34).
- Failing to raise section 102NA when a self-represented party would otherwise cross-examine, or failing to inform the court of a family violence order, child protection notification or care arrangement (FLA sections 60CF to 60CI).
- Late service, late filing, duplicative evidence or adjournments that offend the overarching purpose (FCFCOA Act section 67; Rules rule 1.04), which can found a costs order against the lawyer personally (FCFCOA Act section 69; Rules Part 12).
- Generative AI used to prepare an affidavit, submission or list of authorities without verification, producing fictitious citations or unverified facts.
- Binding Financial Agreement advice without the independent-advice certificate requirements in FLA section 90G or 90UJ.

Conduct by *other* lawyers belongs in the report only where it bears on the solicitor under review (for example the other side's late service explains why the solicitor lacked a document, which counts for the solicitor, not against). Say in one sentence that it is not the subject of the review.

### Step 5: Classify the seriousness

For every Breach, say which of three consequences it supports, using Appendix B:

1. **Court consequence**: a costs order against the lawyer, an order for compliance, a rehearing ground. Needs a Rules or Act breach that affected the proceedings.
2. **Disciplinary consequence**: unsatisfactory professional conduct (section 296: conduct falling short of the standard of competence and diligence a member of the public is entitled to expect) or professional misconduct (section 297: substantial or consistent failure, or conduct justifying a finding the person is not a fit and proper person). Needs an ASCR or Uniform Law breach. Do not label a single lapse "professional misconduct"; the default for a single lapse is section 296.
3. **Civil consequence**: negligence or breach of retainer, where the breach caused identifiable loss. Note the advocate's immunity point: work intimately connected with the conduct of the case in court is immune (D'Orta-Ekenaike), but advice leading to a settlement is not (Attwells v Jackson Lalic Lawyers).

Keep the three distinct in the report: a Rules breach supports (1) and may support (2); only an ASCR or Uniform Law breach supports (2); (3) needs loss.

### Step 6: Check interpretation points against authority

When a finding depends on how a provision is read (what counts as misleading, the scope of the Harman undertaking, what full and frank disclosure requires, whether costs can be ordered against a lawyer, the limits of advocate's immunity), consult Appendix F and run one targeted web search for anything newer (search FCFCOA and NSWCATOD decisions for the provision number). Cite the authority with its medium-neutral citation. Do not pad with authority the finding does not need.

### Step 7: Stress-test every ground before writing

A ground is only as strong as its weakest link, and a regulator will find that link first. Run these five checks on each Breach and Concern. Record the result, because it decides the order of the grounds and which ones are dropped.

1. **Who did the act?** Name the person who sent the email, signed the letter or stood up in court, from the document itself. If that person is not the solicitor complained about, the ground does not attach to them as it stands. Either reframe it as a supervision ground (ASCR rule 37.1, a solicitor with designated responsibility for the matter; Uniform Law ss 34 and 35 for a principal), or name the other person as a separate respondent (Appendix B, "Naming every respondent"), or drop it. Check dates of leave, handover and file carriage before deciding. Invented example: the letter complained of was sent on 3 March by an employed solicitor while the principal was on leave; the ground against the principal is supervision, not the sending.
2. **Does it survive the complainant's own concessions?** List every point the user has accepted or withdrawn (in this letter or an earlier one) and read each ground against that list. A ground that complains of something the user has conceded was permitted contradicts itself. Narrow it to the part the concession does not cover, and say in one sentence what that part is. Invented example: the user accepts that an order allowed a document to go to a named lender; a ground about a later copy to the same lender fails, but a ground about a copy to a stranger to the order survives.
3. **Does the document say what the ground needs?** Read the exact words relied on. A filed document that says a party "alleges" something does not assert it as fact. A statement cannot mislead a person who already had the true position; note who knew what, and when. Rule 19.1 needs the court to have been misled or at real risk of it; rule 34.1.1 needs both limbs (grossly exceeds the client's rights, and misleads or intimidates).
4. **What is the innocent explanation?** State the most likely one in a sentence (oversight, instructions, firm practice, cost) and say what in the documents answers it. If nothing answers it, the finding is a Concern, not a Breach.
5. **Do the dates work?** Every enclosure must be dated on or before the letter. Every "x months after" and every count of documents, orders or pages must be re-added from the source.

Then grade each ground **Strong**, **Arguable** or **Weak**:

- **Strong**: the act is the respondent's own, the document says it in terms, no concession cuts across it, and the innocent explanation is answered by a document.
- **Arguable**: one of those is missing or depends on something only the solicitor's file can show.
- **Weak**: two or more are missing, or the ground depends on reading a document against its own words.

Lead with the Strong grounds. Keep an Arguable ground only if it is framed as a question for the regulator to put to the solicitor. Tell the user plainly which grounds are Weak and recommend leaving them out, because a weak allegation of misleading the court or the regulator can cost the credibility of the strong grounds beside it. The user decides; if a Weak ground stays in, it goes last and is worded as a request to consider, not an assertion.

### Step 8: Write the report

Use Appendix H. The structure is fixed because the user reuses these reports as the spine of complaints and submissions:

1. **Matter context**: proceeding, event or documents reviewed, solicitor (confirmed) and whose lawyer, counsel if briefed, Legal Aid or private, standards applied with versions and currency confirmation.
2. **Summary verdict**: per domain, counts of compliant, breach, concern and not observable, and a two-sentence overall assessment.
3. **Findings table**: one row per obligation examined, with the consequence column (court, disciplinary, civil, none).
4. **Critical findings**: the three to five strongest items in order of the Step 7 grade, each with the full quote, the provision, the seriousness classification, the grade (Strong or Arguable) and why it matters. Weak items are listed separately with the reason, not presented as grounds.
5. **Gaps and next steps**: what the source cannot show and what would resolve it (the solicitor's file under Uniform Law section 371 or a complaint, the court file, the trust ledger, further transcript days, a costs assessment under Part 4.3).
6. **Sources**: every document and authority relied on.

Tone: factual, measured, no adjectives doing the work a quote should do, no speculation about motive. Where the solicitor complied, say so plainly in the summary; the report is more persuasive when it is visibly balanced.

Deliverable format follows the user's stated preferences. Unless the user asks for a file, create the report as a Docs artifact (the user keeps and reuses these). When the review is to become a complaint or submission, hand the findings to the `complaint-letter-format` skill: each Critical finding becomes a Ground with its three lead-ins (what the document says, what the solicitor had, breach), the quotes go to Annexure A, and the comparison tables to Annexure B. Record a one-line summary of the review (date, event, headline findings) in the project's lodgement record if one exists and the review is for a live complaint.

## Common failure modes to avoid

- **Citing a client duty against the other side's lawyer.** The opponent's solicitor owes the user no duty of competence, advice or costs disclosure. Only rules 19 to 35 and the court's rules apply to them.
- **Treating silence as breach.** A transcript rarely shows whether advice was given or disclosure made. "Not observable" plus a next step is the right finding.
- **Confusing counsel with the solicitor.** Attribute in-court conduct to whoever was on their feet; the solicitor's accountability for counsel is a separate and narrower point.
- **Applying today's rule to yesterday's conduct.** Use the compilation in force at the date of the conduct; the ASCR changed on 1 July 2026 and the Family Law Act on 6 May 2024 and 10 June 2025.
- **Inflating seriousness.** A single lapse is section 296, not section 297. Say which and why.
- **Over-estimating a complaint about the other side's lawyer.** Read "Prospects: the other side's lawyer" in Appendix B and give the user the likely outcome before drafting. A well-documented ground can still be closed at preliminary assessment without the lawyer being asked to respond.
- **A ground pinned on the wrong person.** If the document shows someone else sent it, the named solicitor's ground is supervision or nothing (Step 7, check 1).
- **A ground the user has already conceded away.** Read every ground against the concessions before it goes in (Step 7, check 2).
- **A weak ground left beside strong ones.** Grade every ground and say which to drop (Step 7).
- **An enclosure dated after the letter.** Check every date before the letter is finalised (Step 7, check 5).
- **Two lawyers in one complaint.** A supervision or principal ground is a separate respondent. Lodge and track it separately (Appendix B, "Naming every respondent").
- **Citing the wrong Uniform Law section.** Itemised bills are s 187, not s 194. Non-compliance with a notice is s 298(h), not s 298(f). Withdrawal of trust money is s 144; holding and disbursing is s 138. There is no client-confidentiality section; s 468 is witness non-compellability.
- **Over-counting.** One act can breach several provisions; report it once with all the provisions, not three times.
- **Quoting guidelines as binding.** The Law Society and Family Law Section best-practice guidelines and the Legal Aid Quality Standards are practice standards, not rules. Frame each accordingly.

---

# Appendices

## Appendix A: compliance framework (obligations matrix)

Work through every domain that applies. Domains 1 to 5 apply only where the solicitor acted for the user (current or former). Domains 6 to 10 apply to any solicitor in the proceedings, including the other party's. For each row record: citation → classification (Compliant / Breach / Concern / Not observable) → consequence (court / disciplinary / civil / none) → note. "Obs." says where the evidence usually lives: **T** = directly observable in a transcript or filed document; **R** = usually on the record only if someone refers to it; **D** = needs the solicitor's file, the court file, the costs agreement, bills or trust records.

Legend: **UL** = Legal Profession Uniform Law (NSW); **GR** = Legal Profession Uniform General Rules 2015; **ASCR** = Legal Profession Uniform Law Australian Solicitors' Conduct Rules 2015 (as amended 1 July 2026); **BR** = Legal Profession Uniform Conduct (Barristers) Rules 2015 (counsel only); **FLA** = Family Law Act 1975 (Cth); **Act** = Federal Circuit and Family Court of Australia Act 2021 (Cth); **R** = FCFCOA (Family Law) Rules 2021; **PD** = FCFCOA practice direction or notice to the profession; **LA** = Legal Aid NSW Panel Service Agreement and Quality Standards.

### Domain 1: Retainer, instructions and advice (client-side only)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 1.1 | Act in the best interests of the client; be honest and courteous; deliver legal services competently, diligently and promptly | ASCR 4.1.1 to 4.1.3 | T/D | Unprepared appearances; unfamiliarity with the file; missed deadlines; months without a step |
| 1.2 | Follow the client's lawful, proper and competent instructions; from 1 July 2026, explain why the solicitor cannot act on unlawful, improper or incompetent instructions | ASCR 8.1 (as amended 2026) | D | Orders consented to, positions abandoned or documents filed without instructions |
| 1.3 | Communicate advice clearly and in time for the client to make an informed decision | ASCR 7.1 | D | Advice on a settlement, consent order or hearing risk given orally on the morning, or not at all |
| 1.4 | Give the client the prescribed information about non-court based family services and the court's processes before filing | FLA s 12E; s 12F | D | No record of the information being given |
| 1.5 | Parenting: advise that the child's best interests are paramount, and of the option of a parenting plan; inform of family counselling and FDR | FLA s 60D; s 63DA | D | Parenting plan never mentioned; FDR skipped without a s 60I exemption being considered |
| 1.6 | Inform the client of costs consequences and of the court's power to make costs orders, including against lawyers | Act s 69; FLA s 117; ASCR 7.1 | D | Offers of settlement not explained; costs exposure never advised |
| 1.7 | Not continue to act where the retainer must be terminated for just cause and give reasonable notice | ASCR 13.1 (as amended 2026) | D | Withdrawal on the eve of a hearing without notice; or continuing despite a conflict |
| 1.8 | Return client documents on termination, subject only to a proper lien | ASCR 14; UL Pt 4.3 | D | File withheld after fees paid or after a costs dispute is lodged |

### Domain 2: Costs disclosure and billing (client-side only)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 2.1 | Costs fair and reasonable, proportionately and reasonably incurred and charged | UL s 172 | D | Bills disproportionate to the stage; duplicated attendances |
| 2.2 | Disclose basis of charging, estimate of total costs and the client's rights as soon as practicable after instructions | UL s 174(1); GR Pt 4.3 | D | No written costs agreement or disclosure; disclosure after substantial work; no estimate |
| 2.3 | Update disclosure on any significant change, including the estimate | UL s 174(1)(b) | D | Estimate exceeded several times over without a written update |
| 2.4 | Take reasonable steps to ensure the client understood and consented to the course of action and the costs | UL s 174(3) | D | Client could not explain what they were being charged for |
| 2.5 | Consequences of non-disclosure: costs agreement void; client need not pay until assessed; conduct capable of being UPC or PM | UL s 178 | D | Record the consequence, not just the breach |
| 2.6 | Costs agreement in writing; no contingency fee | UL ss 180, 181, 183 | D | Uplift or conditional fee in a family law matter |
| 2.7 | Bills carry the prescribed notification of rights; interim bills identified | UL s 192; GR r 73 | D | Bills without the notice; "final" bill followed by further bills |
| 2.8 | Legal Aid matters: comply with the Panel Service Agreement on disclosure, contributions and reporting | LA | D | Client charged privately for work covered by the grant |
| 2.9 | Not act in a way that unnecessarily increases the client's costs; avoid unnecessary delay | UL s 173 | D/T | Adjournments, duplicated work or repeated correspondence that added cost without purpose |
| 2.10 | Before a litigious matter is settled, disclose a reasonable estimate of the costs payable on settlement and of any contribution from another party | UL s 177 | D | Consent orders or a property settlement signed with no written costs estimate first |
| 2.11 | On reasonable request give a free written progress report of costs to date; no charge for preparing a bill; bill signed by or nominating a responsible principal | UL ss 190, 191, 188 | D | Request for costs to date ignored; fee charged for the bill; no responsible principal named |
| 2.12 | If another law practice or counsel is retained, disclose that practice's basis of charging and estimate as well | UL s 175 | D | Counsel briefed with no disclosure of counsel's fees |
| 2.13 | No recovery proceedings until a compliant bill has been given and 30 days have passed, or while a costs dispute is before the regulator | UL s 194 | D | Statement of claim or statutory demand for fees inside 30 days or during an OLSC costs dispute |

### Domain 3: Trust money (client-side only)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 3.1 | Trust money held in a general trust account; withdrawn only as authorised; costs withdrawn only after a bill or written authority | UL Pt 4.2 (ss 127 to 168, esp. s 135 deal with trust money only as the Law and Rules allow, s 137 deposit, s 138 hold and disburse only on the person's direction, s 144 withdrawal including for costs); GR Pt 4.2 (esp. r 42) | D | Funds applied to costs before a bill or without authority |
| 3.2 | Trust records and statements kept and provided; irregularities reported | UL ss 147, 154; GR rr 35 to 61 | D | No trust statement despite money held; unexplained entries |
| 3.3 | Settlement funds disbursed as ordered or agreed, promptly | ASCR 4.1.3; UL Pt 4.2 | D | Proceeds held for weeks without reason |

### Domain 4: Conflicts, confidentiality and the solicitor's own interests

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 4.1 | No conflict between duties to two or more current clients | ASCR 11 | D/T | Acting for both parties, or a party and a relative or company, in the same or related matter |
| 4.2 | Not act against a former client where the solicitor holds material confidential information | ASCR 10 | D/T | Previously acted for the other party or the family; no information barrier; no consent |
| 4.3 | No conflict with the solicitor's own interests | ASCR 12 | D | Advice shaped by fee recovery; personal relationship with the other side |
| 4.4 | Confidentiality of client information, during and after the retainer | ASCR 9 (the Uniform Law has no client-confidentiality section: s 462 binds regulators and their staff, s 468 is witness non-compellability; do not cite either against a solicitor) | T/D | Client information disclosed without authority or compulsion |
| 4.5 | Not act as a material witness except in limited circumstances | ASCR 27 | T | Solicitor swears a contested affidavit of fact and continues to appear |
| 4.6 | Independence; no compromise to integrity | ASCR 4.1.4; 17.1 | T | Mouthpiece for allegations the solicitor knows lack basis |

### Domain 5: Competence in the conduct of the matter (client-side only)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 5.1 | Comply with the Rules and directions: file and serve within time; attend every event | R 1.04; R 1.05; R 2.27; R 5.03 to 5.04; Act s 68 | T | Affidavit out of time; non-attendance; documents served minutes before a listing |
| 5.2 | Prepare the evidence the case needs: admissible affidavits, financial statement, subpoenas, expert evidence | R Ch 7; R Pt 6.3; R 5.08 to 5.12 | T/D | Case run without the records the issue required; hearsay and opinion struck out |
| 5.3 | Advise on and comply with pre-action procedures and genuine steps | R 4.01; Sch 1; FLA s 60I | T/D | No genuine steps certificate; no s 60I certificate or exemption |
| 5.4 | Consent orders and settlement: advise on effect; terms reflect instructions; s 90G/90UJ certificate for a BFA | FLA ss 90G, 90UJ; ASCR 7.1 | D | BFA signed without the independent advice statement; consent orders not matching instructions |
| 5.5 | Advocate's immunity: in-court connected work immune from negligence; advice leading to settlement is not | D'Orta-Ekenaike; Attwells; Kendirjian | n/a | Record which side of the line a negligence finding falls |
| 5.6 | Supervise staff and keep adequate records | ASCR 37; UL ss 34, 35, 49 | D | Unsupervised work by unqualified staff; no file notes |

### Domain 6: Duty to the court, honesty and candour (any solicitor)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 6.1 | Paramount duty to the court and the administration of justice | ASCR 3.1; Act s 69(1) | T | Any of 6.2 to 6.6 |
| 6.2 | Not deceive or knowingly or recklessly mislead the court | ASCR 19.1 | T | Mis-states what a report, affidavit or order says; asserts a fact with no basis |
| 6.3 | Correct a misleading statement as soon as possible | ASCR 19.2 | T | Error pointed out; no correction on the record or by letter |
| 6.4 | Not make a submission not believed open on the material, or state a fact known to be false | ASCR 19.3, 19.4 | T | "There is no evidence of…" when there is |
| 6.5 | Disclose binding contrary authority or legislation the opponent has not raised; inform the court of a matter the opponent omitted | ASCR 19.6, 19.7, 19.8 | T | Argues a parenting point without the FLAA 2023 changes to s 60CC |
| 6.6 | Ex parte applications: disclose everything material, including adverse matters | ASCR 19.4; R 5.14 | T | Recovery or injunction obtained without disclosing the other side's known position |
| 6.7 | Assist the court to achieve the overarching purpose | Act ss 67, 69; R 1.04 | T | Unnecessary adjournments; duplicative evidence; late filing; prolix documents |
| 6.8 | Costs against the lawyer personally where the lawyer's failure caused the breach | Act s 69(2) to (3); R Pt 12; FLA s 117 | T | Record the exposure where 6.7 is found |
| 6.9 | Use generative AI only in accordance with the court's notice; verify every citation and fact; no AI-generated affidavit content | PD / notice to the profession (check currency) | T/D | Fictitious or misattributed citations; affidavit paragraphs the deponent cannot explain |
| 6.10 | Undertakings honoured; proposed undertakings filed in form | ASCR 6; R 10.18 | T/D | Undertaking given and not kept; announced orally and never filed |

### Domain 7: Responsible use of court process and allegations (any solicitor)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 7.1 | No case, allegation or application without reasonable grounds and a proper basis | ASCR 21.1, 21.2 | T | Application pursued knowing it cannot succeed; affidavit assertions with no source |
| 7.2 | Allegations of criminality, fraud or serious misconduct (including family violence and child abuse) only with a proper basis and relevance | ASCR 21.3, 21.4 | T | Abuse alleged with nothing to support it |
| 7.3 | Not seek to inflame or bias the court against a party | ASCR 21.3 | T | Loaded characterisations in submissions |
| 7.4 | Cross-examination: no suggestion of misconduct without basis; no questions to harass or humiliate | ASCR 21.5 to 21.8; Evidence Act 1995 (Cth) s 41 | T | Questions on matters known to be false; improper questions not withdrawn |
| 7.5 | Not threaten criminal or disciplinary proceedings to gain an advantage | ASCR 34.1.2 | D/T | "Unless your client agrees we will report him to…" |
| 7.6 | No allegation against another lawyer without a proper basis | ASCR 32 | T/D | Unfounded accusation against the opponent's solicitor |
| 7.7 | Not misuse court process to delay or increase the other party's costs | R 1.04; Act s 68; ASCR 21.1 | T | Serial interim applications on the same point |

### Domain 8: Disclosure, documents and the Harman undertaking (any solicitor)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 8.1 | Full and frank disclosure of all documents relevant to an issue, continuing until finalised | R 6.01; R 6.02 to 6.06; FLA s 71B and s 90RI (proceedings instituted from 10 June 2025 only) | T/D | Bank, superannuation, company and trust documents missing or produced only under subpoena |
| 8.2 | Financial statement and undertaking as to disclosure filed; undertaking honoured | R 6.06; R 6.07 | T/D | Undertaking signed while documents known to exist are withheld |
| 8.3 | Parenting: disclose relevant medical, school, police and child protection documents | R 6.01 | T/D | Reports withheld then relied on at hearing |
| 8.4 | Serve every filed document on every other party, including the ICL, within time and by a permitted method | R 2.27; R Pt 2.7 | T | Case outline served minutes before the listing; ICL not served |
| 8.5 | Subpoenas: proper purpose, not oppressive, served on the parties; material used only for the proceeding | R 6.27 to 6.38; Hearne v Street | T/D | Fishing subpoena; subpoenaed records given to a third party |
| 8.6 | Documents obtained by compulsion not used for any collateral purpose without leave | Hearne v Street [2008] HCA 36 | T/D | Disclosed financial documents used in a separate claim; medical records shown to family |
| 8.7 | Not publish an account of the proceedings identifying a party, child or witness | FLA s 114Q (formerly s 121); Pt XIVB | T/D | Material posted online or circulated to third parties |
| 8.8 | Inadvertent disclosure: return privileged material received by mistake; do not use it | ASCR 31 | D | Opponent's privileged email used in cross-examination |
| 8.9 | Not communicate directly with a represented party | ASCR 33 | D/T | Letters or texts sent straight to the user while represented |
| 8.10 | No unfair advantage of another's obvious error; no misleading statements to opponents or third parties | ASCR 22, 29, 30 | T/D | Consent orders drafted to exploit a drafting error |

### Domain 9: Family violence, risk and the vulnerable party (any solicitor)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 9.1 | Inform the court of any family violence order, child welfare notification, investigation or care arrangement | FLA ss 60CF, 60CH, 60CI | T | AVO in force and not disclosed |
| 9.2 | File the Notice of Child Abuse, Family Violence or Risk with the application or response; keep it accurate | R 2.06; FLA s 67Z, s 67ZBA, s 67ZBB | T/D | Notice not filed; affidavit allegations absent from the notice or the reverse |
| 9.3 | Raise s 102NA where a self-represented party would otherwise cross-examine | FLA s 102NA | T | Direct cross-examination permitted without the point being taken |
| 9.4 | Propose safety measures where risk is in evidence | FLA s 68B; R 5.13 to 5.14 | T | No interim position on safety despite evidence of risk |
| 9.5 | No discrimination, harassment or bullying; courtesy to parties and witnesses | ASCR 4.1.2, 42 | T | Demeaning conduct, especially toward a self-represented party |
| 9.6 | Deal fairly with a self-represented litigant; explain the solicitor's role | ASCR 29, 30 | T | Procedural errors of a self-represented party exploited to obtain orders by default |

### Domain 10: Appointment, withdrawal and the Rules of practice (any solicitor)

| # | Obligation | Source | Obs. | What breach looks like |
|---|---|---|---|---|
| 10.1 | Notice of address for service on commencing; notice of ceasing to act filed and served, with leave where a hearing date is fixed | R 2.14 to 2.16; R 2.17 to 2.20 | D/T | "Off the record" by email only; party left unrepresented at a listing |
| 10.2 | Appear only when properly instructed | ASCR 8; R Pt 2.4 | T | Appearance announced for a client who had changed lawyers |
| 10.3 | Documents in approved form; affidavits confined to admissible evidence; outlines filed when directed | R 5.08 to 5.12; R 2.03; practice directions | T | Affidavit mostly opinion and hearsay; outline not filed |
| 10.4 | Comply with the Central Practice Direction and the parenting or financial practice direction in force | PD (check currency) | T | Procedural steps ignored |
| 10.5 | Legal Aid grant conditions observed; extension sought before work beyond the grant | LA | D | Work outside the grant; client billed privately |
| 10.6 | Deal honestly and promptly with the regulator | ASCR 43; UL ss 371, 466(6), 298(h) | D | Relevant only after a complaint is lodged |

### Observability guide

| Usually visible on transcript or filed documents | Usually needs other evidence |
|---|---|
| Submissions, statements of fact, corrections | Advice given and when; instructions taken |
| Allegations put and their stated basis | Costs agreement, disclosure, bills, estimate updates |
| Service and filing dates (record and seals) | Trust ledger and statements |
| Whether a FV order, s 102NA or risk notice was raised | Conflict checks; former-client relationships |
| Disclosure complaints raised by the other side | What the solicitor held and when |
| Attendance and preparedness | File notes, supervision, AI use |
| Cross-examination conduct | Correspondence with the other side |

Silence on an "other evidence" item is **Not observable**, with a next step naming the document that would resolve it (the solicitor's file under a Uniform Law section 371 notice through the OLSC; a costs assessment under Part 4.3; the court file; the trust ledger through the Law Society's trust account investigators).

## Appendix B: Uniform Law discipline, costs and complaint pathways (NSW)

The Legal Profession Uniform Law is Schedule 1 to the Legal Profession Uniform Law Application Act 2014 (Vic), applied in NSW by the Legal Profession Uniform Law Application Act 2014 (NSW), commencing 1 July 2015. Cite as "section 296 of the Legal Profession Uniform Law (NSW)". Section numbers are the same in NSW, Victoria and WA.

### The two conduct categories

| Category | Section | Definition (paraphrased: quote the section in the report) | Typical findings |
|---|---|---|---|
| Unsatisfactory professional conduct | s 296 | Conduct in connection with the practice of law that falls short of the standard of competence and diligence a member of the public is entitled to expect of a reasonably competent lawyer | A single costs-disclosure failure; a missed deadline; a careless misstatement corrected late; discourtesy |
| Professional misconduct | s 297 | (a) UPC involving a **substantial or consistent** failure to reach or maintain a reasonable standard of competence and diligence; or (b) conduct, whether in connection with practice or not, that would justify a finding that the lawyer is **not a fit and proper person** | Knowingly misleading the court; trust defalcation; acting in a conflict for gain; a pattern of disclosure failures; dishonesty to the regulator |

Section 298 lists conduct **capable of** constituting either category. Cite the paragraph: (a) contravention of the Uniform Law; (b) contravention of the Uniform Rules (this is the paragraph for any ASCR breach); (c) contravention of the Application Act; (d) charging more than a fair and reasonable amount; (e) conviction for a serious offence, a tax offence or an offence of dishonesty; (f) insolvency under administration; (g) disqualification from managing a corporation; (h) failure to comply with the requirements of a notice under the Law or Rules (for example a section 371 notice); (i) failure to comply with a tribunal order; (j) failure to comply with a compensation order.

Other sections that say in terms that a contravention is capable of being UPC or PM, and against whom: s 34(2) (principal's failure of responsibility); s 35(2) (principal deemed to have contravened); s 178(1)(d) (costs non-disclosure: any principal and any associate involved); s 207 (overcharging: the responsible principal for the bill under s 188 and each associate involved in giving it); s 290(3) (non-compliance with a consumer-matter order); s 466(6) (non-compliance with a s 371 requirement).

Section 296 is confined to conduct "in connection with the practice of law". Section 297(1)(b) reaches conduct outside practice. Section 262 applies Chapter 5 to acts and omissions and to former practitioners for conduct while they held a certificate.

**Classification rule.** A single lapse is s 296 unless it involves dishonesty, breach of trust obligations or knowing deception of the court, in which case s 297(b) is open. A pattern (three or more instances of the same failure, or failures across several domains) is s 297(a). State the limb and why in one sentence. Never write "professional misconduct" without naming the limb.

### Costs provisions most often engaged

| Provision | Content | Relevance |
|---|---|---|
| s 172 | Costs must be fair and reasonable; proportionately and reasonably incurred and charged | Foundation of any overcharging finding |
| s 174(1) | Disclosure: basis of costs, estimate of total costs, significant changes, client's rights, as soon as practicable | The most common breach; disclosure must precede the work |
| s 174(3) | Reasonable steps to ensure the client understood and consented | |
| s 174(4), GR r 72 | Exemption under the lower threshold ($750); short-form between $750 and $3,000 | Almost never applies to litigated family matters |
| s 178 | Non-disclosure: costs agreement void; client not required to pay until assessed; no recovery proceedings until then; conduct capable of being UPC or PM | State all four consequences |
| ss 180 to 183 | Costs agreements: writing, acceptance, conditional agreements, uplift; contingency fees prohibited (s 183) | |
| s 185 | Contravening costs agreement void | |
| s 192 | Bills with the prescribed notice of rights (GR r 73); interim bills | |
| s 173 | Must not act in a way that unnecessarily increases costs; avoid unnecessary delay | Pairs with FCFCOA Act s 67 on the client side |
| s 175 | Disclosure where another law practice (including counsel) is retained | |
| s 177 | Before settlement of a litigious matter: estimate of costs payable and of contributions from another party | Consent orders and property settlements |
| s 187 | Itemised bill: request within 30 days after the costs become payable; practice must comply within 21 days | Use before a costs assessment. (Not s 194.) |
| s 188 | Bill signed by, or nominating, a responsible principal; if none, every principal is responsible | Identifies who answers for overcharging under s 207 |
| s 190, s 191 | Free written progress report of costs on reasonable request; no charge for a bill | |
| s 193 | Interim bills may be assessed then or with the final bill | |
| s 194 | No recovery proceedings without a compliant bill, within 30 days of the bill or itemised bill, or while a costs dispute is before the regulator | |
| s 207 | Overcharging is capable of being UPC or PM by the responsible principal and each associate involved | |
| Pt 4.3 Div 7 (ss 196 to 205; application s 198; s 197 bars assessment of costs already in a Chapter 5 costs dispute unless the regulator could not resolve it; s 202 assessor may refer unfair costs and must refer possible UPC or PM) | Costs assessment within 12 months of the bill (extendable); assessor may refer conduct to the regulator | Pathway for billing complaints |
| GR r 72A | Written estimate updates on significant change | |

### Trust money

| Provision | Content |
|---|---|
| s 129 | Meaning of trust money (includes money received on account of costs in advance) |
| s 135 | Trust money dealt with only in accordance with the Law and the Uniform Rules |
| ss 136, 137 | General trust account maintained; trust money deposited as soon as practicable |
| s 138 | Held exclusively for the person on whose behalf it was received; disbursed only on that person's direction; accounted for as the Rules require |
| s 144 | Withdrawal of trust money: only by cheque or EFT; for the practice's costs only if the procedures in the Uniform Rules are complied with (GR r 42: after a bill and the required period, or with written authority) |
| s 147 | Trust records; GR Pt 4.2 (rr 35 to 61) prescribe ledgers, receipts, statements and reconciliation |
| s 148 | Deficiency in a trust account is an offence |
| s 154 | Reporting irregularities |

### Complaint pathways (NSW), kept distinct in the report

1. **OLSC**, Uniform Law Chapter 5 (ss 260 to 321). Consumer matter (s 269: only about legal services provided **to the complainant**, so never available against the other side's lawyer), disciplinary matter (s 270), or both (s 268). Time limit 3 years from the conduct (s 272(1)), waivable. A costs dispute must be lodged within 60 days after the costs become payable, or 30 days after an itemised bill requested under s 187 is provided, with a further 4 months at the regulator's discretion (s 272(2), (3)). Costs disputes are dealt with only where the total bill is under $100,000, or the amount in dispute is under $10,000 (s 291); binding determination only under $10,000 (s 292). Powers: investigation (s 282, Part 5.2 Division 4); requirement to produce documents and information (s 371, in Chapter 7; privilege and liens are no excuse, s 466(2); non-compliance is conduct under s 298(h) and s 466(6)); determination of UPC (s 299: caution, reprimand, apology, redo work or reduce fees, training or supervision, fine up to $25,000, recommendation of a certificate condition); proceedings in NSWCATOD (s 300; orders s 302; costs s 303). Compensation orders up to $25,000 need proven loss (ss 306 to 309). The Commissioner may delegate Chapter 5 functions to the Law Society (ss 405, 406) and may take a matter back from the delegate and decide it afresh (s 411).
2. **Costs assessment**, Uniform Law Pt 4.3 Div 7 and the Application Act Pt 7: application within 12 months of the bill. Needs no misconduct; an unreasonable-costs finding may be referred to the OLSC.
3. **Legal Aid NSW**, Private Lawyer Quality Standards Unit, for a panel lawyer: breach of the Panel Service Agreement and Quality Standards. Audit, training, panel removal.
4. **The court**: costs against the lawyer personally (Act s 69; FLA s 117; R Pt 12), compliance orders, strike-out, appeal ground.
5. **Civil claim** for negligence or breach of retainer, subject to advocate's immunity and the Limitation Act 1969 (NSW) six-year period. Requires loss.

A Rules breach supports (4) and may support (1); only a Uniform Law or ASCR breach supports (1); (2) needs only unreasonableness; (5) needs loss.

### How a complaint moves through Chapter 5 (read before estimating prospects)

| Stage | Section | What it means for the complainant |
|---|---|---|
| Making | ss 265 to 267 | Any person may complain. The complaint must be in writing, identify the complainant, **identify the lawyer or law practice complained about**, and describe the conduct. A complaint can be about a lawyer, a law practice, or both (note to s 265) |
| Preliminary assessment | s 276 | Mandatory. Not bound by the rules of evidence. The regulator may ask the complainant, respondent or anyone else for information |
| Closure | s 277 | May close "without further consideration of its merits" on ten grounds: (a) vexatious, misconceived, frivolous or lacking in substance; (b) out of time; (c) no or inadequate response to a request for information; (d) already investigated; (e) better dealt with by police or another body; (f) a s 82(4) recommendation already made; (g) subject of civil proceedings, **except so far as it is a disciplinary matter**; (h) regulator "forms the view that the complaint requires no further investigation", except so far as it is a consumer matter; (i) no power; (j) public interest. No investigation needed (s 277(3)). No right to be heard first (s 277(4)). Part of a complaint may be closed (s 277(5)) |
| Notice to the lawyer | ss 279 to 281 | Mandatory only once the regulator decides to investigate, or before a determination. A complaint closed at preliminary assessment may never be put to the lawyer |
| Investigation | ss 282, 283; Ch 7 | Whole or part; scope may be extended to conduct revealed |
| Determination | ss 299, 300 | Before a s 299 determination the complainant is given the proposed determination and may make written submissions (s 299(2)) |
| Finality | s 312 | A determination is final except as Part 5.6 provides |
| Internal review | s 313 | "At its absolute discretion". The test is in s 313(2): "whether the decision was dealt with appropriately and whether the decision was based on reasonable grounds". Outcomes in s 313(3): confirm, make a new decision, or refer back to the original decision-maker. OLSC policy: request in writing within 30 days of the decision letter, identifying the defect; it is not a re-investigation |
| Tribunal review | s 314 | **Respondent only**, and only for a s 299 determination or a compensation order over $10,000. A complainant has no tribunal review of a closure or of a refusal to review |
| Regulator's duties | ss 315 to 319 | Duty to deal with all complaints properly made (s 315); to exercise discretions fairly having regard to both parties and the public interest (s 316); to be efficient and expeditious (s 317); to give written notice of a closure, determination or review decision "as soon as practicable" with "a statement of reasons" (s 318); procedural fairness applies to the extent not inconsistent with the Law (s 319) |
| Privilege | s 321 | A client who complains about their own lawyer is taken to waive privilege to the extent needed to deal with the complaint. Warn the user before a client-side complaint |

### Naming every respondent

A ground against a second lawyer (the supervising principal under ss 34 and 35 or ASCR rule 37, a partner who signed the bill, a successor solicitor) is a complaint about a different person. The OLSC records and refers complaints lawyer by lawyer. Where one letter complains about a solicitor and the supervising principal together, the acknowledgement or referral can name only the first lawyer. The delegate then says it cannot consider the second lawyer because only the first was referred, and the ground against the second lawyer is never assessed by anyone.

So: lodge one complaint form per lawyer, or head the letter with each lawyer as a separately numbered respondent and ask in the first request that each be recorded and acknowledged by name. When the acknowledgement or referral letter arrives, check its heading against the respondents the same day and write at once if one is missing. Do not wait for allocation.

### Prospects: the other side's lawyer

Be candid before drafting. A complaint by a party about what the opposing lawyers said or filed is the category most often closed at preliminary assessment under s 277(1)(h) or (a), usually on the reasoning that a dispute about submissions and evidence is for the court and that a lawyer acting for the other party will say things adverse to the complainant. That can happen within days of the acknowledgement, on a complaint with many enclosures and pinpointed transcript references, and without the lawyer being asked to respond. Do not give an estimate of "about even" or better for a complaint in this category unless one of the features below is present.

A complaint in this category has realistic prospects only where one or more of these is present, and the report should say which:

- a finding, criticism or costs order by the court itself about the lawyer's conduct (FCFCOA Act s 69; the judgment or orders are then the primary enclosure);
- a breach that needs no weighing of evidence: an undertaking not honoured, direct contact with a represented party (ASCR 33), a threat (ASCR 34), a document served late on its face, a filed document contradicted by the same lawyer's own later filed document;
- a continuing failure after the proceedings ended, so "the court can deal with it" has no answer (ASCR 19.2 where the lawyer later put the true position in writing and never corrected the record);
- conduct of the solicitor personally (a letter, an affidavit sworn or witnessed, a certificate signed), not a submission made by counsel on instructions the complainant cannot see.

Where counsel made the submission and the complainant cannot see the instructions, classify the solicitor's part as **Concern** with a s 371 next step, not **Breach**, and tell the user the likely outcome is closure. If the conduct was raised with the court at the time and the court ruled, say what the court did: a regulator will treat an issue the court resolved without criticism as resolved.

If closed, the only step is a s 313 request framed on the s 313(2) test (not dealt with appropriately; not based on reasonable grounds), limited to defects visible on the face of the decision: a respondent or ground not dealt with (s 315), reasons that do not address a ground (s 318(2)), a reason that describes a different complaint from the one made. Expect up to six months and a low success rate. Do not advise judicial review.

### What a complaint to the OLSC needs

In writing, identifying the lawyer, the conduct, the dates and the documents; the complaint-letter-format skill governs layout. For each ground: document and pinpoint; what the lawyer had at the time; the provision; the category (s 296 or s 297 and limb, with the s 298 paragraph); outcome sought (investigation under s 282 with a s 371 notice, s 299 determination, s 300 proceedings, or a costs order). Ask in terms that the complaint be investigated rather than closed under s 277, and that each named respondent be recorded. Where a fact is in the lawyer's file, say so and ask the Commissioner to obtain it under s 371.

## Appendix C: ASCR 2015 key rules

Full title for the first citation in each ground: "rule 19.1 of the Legal Profession Uniform Law Australian Solicitors' Conduct Rules 2015". Current version 1 July 2026 (amendments to rules 8 and 13 only); conduct before 1 July 2026 is judged under the 9 August 2024 version, identical except where marked. Rule 2.2 and 2.3: a breach is capable of constituting UPC or PM (Uniform Law s 298(a)).

### Fundamental duties (rules 3 to 5)

| Rule | Content | Notes |
|---|---|---|
| 3.1 | Paramount duty to the court and the administration of justice | Cite with every Domain 6 finding |
| 4.1.1 | Act in the best interests of the client | Client-side only |
| 4.1.2 | Honest and courteous in all dealings | Any solicitor |
| 4.1.3 | Competent, diligent, prompt | Client-side only |
| 4.1.4 | No compromise to integrity and independence | Any solicitor |
| 4.1.5 | Comply with the rules and the law | |
| 5.1 | No conduct showing the solicitor is not fit and proper, or likely to diminish public confidence or bring the profession into disrepute | Maps to s 297(b) |

### Relations with clients (rules 7 to 16)

| Rule | Content | Notes |
|---|---|---|
| 7.1 | Clear and timely advice so the client can make informed choices | |
| 7.2 | Inform the client of alternatives to fully contested adjudication | Overlaps FLA s 12E, s 60D |
| 8.1 | Follow lawful, proper and competent instructions; from 1 July 2026 explain why improper instructions cannot be acted on | |
| 9.1, 9.2 | Confidentiality, with the listed exceptions; survives termination | |
| 10.1, 10.2 | Former client: not act against where material confidential information held, absent consent or an effective barrier | Conflict grounds |
| 11.1 to 11.5 | Current clients with adverse interests: informed consent and ability to act for each; cease where unmanageable | |
| 12.1, 12.2 | Solicitor's own interests | |
| 13.1 | Termination: complete the engagement unless discharged, just cause on reasonable notice, or (from 1 July 2026) continuing would breach ethical or statutory obligations | Withdrawal timing |
| 14.1, 14.2 | Deliver client documents on termination, subject to a lien; lien yields to a new solicitor's undertaking | File transfer |
| 15 | Lien over essential documents must not prejudice the client's case | |
| 16 | Charge only for work done or responsible for | |

### Advocacy and litigation (rules 17 to 29)

| Rule | Content | Notes |
|---|---|---|
| 17.1 | Independent forensic judgment; not a mere mouthpiece | |
| 17.3 | No personal opinion on the merits to the court | |
| 18.1 | Formality; no conferring with a witness under cross-examination without leave | |
| 19.1 | Not deceive or knowingly or recklessly mislead the court | Central candour rule |
| 19.2 | Correct a misleading statement as soon as possible | |
| 19.3 | No submission not believed open on the material | |
| 19.4 | Ex parte: disclose all material matters, including adverse | Recovery and injunction applications |
| 19.5 | Not mislead by inaction after a client's or witness's false statement | |
| 19.6 | Inform the court of binding contrary authority or legislation the opponent has not raised | |
| 19.7 | Inform the court of a matter the opponent has omitted | Includes an amendment or practice direction |
| 19.8 | Duty continues until judgment | |
| 19.9 to 19.12 | No influencing the court outside proceedings; no private communication with the judge; notice of without-notice applications | |
| 20 | Delinquent client who has lied or fabricated: refuse to take further part unless correction authorised | Rarely provable without the file |
| 21.1 | Decisions to begin, continue, allege or raise must be reasonably justified by the material and not principally to harass | |
| 21.2 | No allegation of fact without a proper basis | |
| 21.3 | No allegation of criminality, fraud or serious misconduct without reasonable grounds; no inflaming the court | Family violence and abuse allegations |
| 21.4 | Fraud or serious misconduct in a document needs instructions and a proper basis | |
| 21.5 to 21.8 | Cross-examination: no misconduct suggestion without basis; no harassment; withdraw improper questions | Read with Evidence Act s 41 |
| 22.1 to 22.8 | Communication with opponents: no false statements; honour undertakings; confirm oral agreements | |
| 23, 24 | Access to witnesses; integrity of evidence: no coaching | |
| 25 | Integrity of hearings | |
| 26 | Undertakings honoured; none that cannot be fulfilled | Read with R 10.18 |
| 27 | Solicitor as material witness: not appear, with exceptions | |
| 28 | No public comment prejudicing a fair trial | Read with FLA s 114Q |
| 29 | Dealing with other persons: no false statements; no unfair advantage; explain the role to the unrepresented | |

### Relations with other persons (rules 30 to 35)

| Rule | Content | Notes |
|---|---|---|
| 30.1 | No unfair advantage of another's obvious error | Drafting errors in consent orders |
| 31.1, 31.2 | Inadvertent disclosure: return, notify, do not use | |
| 32.1 | No allegation or complaint against another practitioner without a proper basis | Also governs the user's own complaint |
| 33.1 | Not deal directly with another practitioner's client, with narrow exceptions | |
| 34.1 | No threats of criminal or disciplinary proceedings for advantage; no intimidating or abusive communication | Threatening correspondence |
| 35 | Honour fees and disbursements to third parties | |

### Law practice management (rules 36 to 43)

| Rule | Content |
|---|---|
| 37.1 | Reasonable supervision of staff (paralegals; AI-drafted documents) |
| 42.1 | No discrimination, sexual harassment or bullying |
| 43 | Deal honestly with the regulator; comply with requirements |

### Barristers Rules equivalents (counsel)

Paramount duty r 4(a), r 23; no misleading rr 24 to 26; contrary authority r 29; allegations and cross-examination rr 60 to 65; integrity of evidence rr 68 to 74; opponents and unrepresented persons rr 49 to 55; anti-discrimination r 123. The instructing solicitor is reviewed for instructions given and for failing to correct counsel's misstatement the solicitor knew to be wrong (ASCR 19.2, 19.5), not for counsel's forensic choices.

## Appendix D: FCFCOA Act 2021 and Rules 2021 provisions binding a party's lawyer

Cite as "section 67 of the Federal Circuit and Family Court of Australia Act 2021 (Cth)" and "rule 6.01 of the Federal Circuit and Family Court of Australia (Family Law) Rules 2021". Rules compilation No. 4 (10 June 2025) unless the currency check says otherwise. Rule numbers marked † must be confirmed against the compilation in force at the date of the conduct before they go into a complaint; the 2025 amendments renumbered parts of the Rules.

### FCFCOA Act 2021 (Cth)

| Provision | Content | Use |
|---|---|---|
| s 67 (Div 2: s 190) | Overarching purpose: just resolution according to law, as quickly, inexpensively and efficiently as possible | Foundation of every efficiency and proportionality finding |
| s 68 (Div 2: s 191) | Parties must conduct the proceeding consistently with the overarching purpose | The party's breach is often the lawyer's conduct |
| s 69 (Div 2: s 192) | A party's lawyer must take account of s 68 and assist the party to comply; the court must consider non-compliance on costs; may order the lawyer to bear costs personally and not pass them on | The costs-against-lawyer provision; quote the subsection |
| s 70 (Div 2: s 193) | Costs where the lawyer's conduct caused costs to be incurred unnecessarily | |

### FCFCOA (Family Law) Rules 2021

| Rule | Content |
|---|---|
| r 1.04, 1.05 | Overarching purpose; parties and lawyers must comply; a lawyer must take account of it |
| r 1.06 to 1.13 | Dispensing with compliance; consequences including costs; lawyers must not file non-compliant documents; costs against a lawyer for late, excessive or baseless documents |
| r 2.03 | Approved forms; length limits (practice directions set limits) |
| r 2.06 † | Notice of Child Abuse, Family Violence or Risk with every initiating application and response in parenting proceedings |
| r 2.14 to 2.16 † | Address for service on commencing to act |
| r 2.17 to 2.20 † | Ceasing to act: notice filed and served; leave where a hearing date is fixed; lawyer remains on the record until then |
| r 2.27; Pt 2.7 | Service of every filed document on each other party including the ICL, within time, by a permitted method; a party's failure to serve the ICL counts against the party |
| r 4.01; Sch 1 | Pre-action procedures (parenting and financial) unless exempt; Genuine Steps Certificate; a lawyer must advise the client of the procedures and costs consequences; FLA s 60I certificate or s 60I(9) exemption |
| r 5.03 to 5.04 † | Filing within time; limits on affidavits at interim hearings |
| r 5.08 to 5.12 † | Affidavits confined to admissible evidence; strike-out and costs |
| r 5.13 to 5.14 † | Urgent and without-notice applications: disclose all material facts including adverse; state why notice not given |
| r 5.16 † | Interim hearings: time limits; documents relied on |
| r 6.01 to 6.05 | Full and frank disclosure of all information relevant to an issue, timely, from pre-action until finalised; undisclosed documents not relied on without leave |
| r 6.06 | Undertaking as to disclosure before the first court event; breach is contempt |
| r 6.07 to 6.10 † | Financial statement; financial disclosure (with FLA s 71B and s 90RI for proceedings instituted from 10 June 2025) |
| r 6.27 to 6.38 † | Subpoenas: legitimate forensic purpose; not oppressive; served on parties; material used only for the proceeding |
| r 7.03 to 7.20 | Single expert: joint instructions; communication only as permitted; no other expert without leave |
| r 8.10 † | Children not called or sworn without leave |
| r 10.01 to 10.11 † | Consent orders: approved form; signatures; a lawyer filing without instructions breaches ASCR 8 |
| r 10.18 † | Undertakings in writing and filed, or recorded and reduced to writing |
| Pt 12.1 to 12.3 † | Costs; costs against a lawyer personally for costs thrown away or incurred improperly, after an opportunity to be heard; disallowance as between lawyer and client |
| r 12.15 † | Lawyer to inform the client of costs orders and give a written statement of costs after each court event (confirm numbering) |
| FLA s 117 | Each party bears own costs unless the court orders otherwise; s 117(2A) factors |

### Practice directions and notices (confirm currency)

Central Practice Direction: Family Law Case Management (core principles: identify real issues, confine evidence, comply with disclosure, attend dispute resolution); Family Law Practice Directions for Parenting, Financial and Evatt proceedings; any notice to the profession on generative AI (lawyers verify every citation and fact; no AI-generated affidavit content).

### The Harman (implied) undertaking

A document obtained under compulsion (disclosure, subpoena, order, filed affidavit) may be used only for that litigation unless leave is granted or the document is read in open court. The obligation binds the party **and** the lawyer; breach is contempt and, for a lawyer, conduct capable of being professional misconduct. Authority: Hearne v Street [2008] HCA 36. It runs alongside FLA s 114Q (formerly s 121), which concerns publication to the public; Harman concerns any collateral use at all.

## Appendix E: Family Law Act 1975 duties on practitioners

Compilation No. 101 (10 June 2025) unless the currency check says otherwise; use the section in force at the date of the conduct.

### Information obligations

| Provision | Content | Breach looks like |
|---|---|---|
| s 12E, s 12F | A practitioner consulted by a person considering proceedings must give the prescribed information about non-court based family services and court processes | No record of the documents being given |
| s 60D | An adviser in a parenting matter must inform the person that the child's best interests are paramount and encourage focus on s 60CC | Advice framed around the parent's rights |
| s 63DA | Inform the person of the option of a parenting plan and where assistance is available | Parenting plan never mentioned |
| s 60I, s 60J | No Part VII application without a s 60I certificate or a s 60I(9) exemption; s 60J information where abuse or family violence is the exemption | Application filed without a certificate and no exemption pleaded |

### Family violence, risk and child welfare

| Provision | Content | Breach looks like |
|---|---|---|
| s 60CC(2)(a), (2A) | Safety of the child and carers; history of family violence and any family violence order (from 6 May 2024) | Safety evidence not put before the court |
| s 60CF | Party must inform the court of any family violence order | AVO not disclosed |
| s 60CG | Parenting order consistent with a family violence order; no unacceptable risk | Orders sought that conflict with an AVO |
| s 60CH, s 60CI | Inform the court of care arrangements and child welfare notifications or investigations | DCJ involvement not disclosed |
| s 67Z, s 67ZBA, s 67ZBB | Notice of child abuse or family violence; court to consider interim and procedural orders promptly | Allegations with no notice filed; no protective orders sought |
| s 68B | Personal protection injunctions | |
| s 102NA | Ban on direct cross-examination where the conditions are met; representation through the Commonwealth scheme | Self-represented alleged perpetrator allowed to cross-examine without the point taken |

### Publication and confidentiality

| Provision | Content |
|---|---|
| s 114Q (Pt XIVB, from 6 May 2024; formerly s 121) | Offence to communicate to the public an account of proceedings identifying a party, related person, witness or child; s 114P defines communication to the public |
| s 114R | Exceptions: lawyer, court, professional for a purpose connected with the proceedings, prescribed body |
| s 10D, s 10H | Family counselling and FDR communications confidential and inadmissible, with exceptions |

### Property and financial

| Provision | Content | Breach looks like |
|---|---|---|
| s 71B (married), s 90RI (de facto), from 10 June 2025 | Statutory duty of full and frank financial disclosure; non-disclosure considered in orders and costs | Applies only to proceedings instituted on or after 10 June 2025 (Attorney-General's Department guidance; confirm against the transitional provisions of the Family Law Amendment Act 2024). The test is when the proceedings started, not when the conduct happened. For proceedings instituted earlier, cite Rules r 6.01 even for conduct after 10 June 2025 |
| s 79(4), (5); s 90SM(4) | Effect of family violence on contributions and economic circumstances (from 10 June 2025) | Not pleaded or evidenced where instructions support it |
| s 90G, s 90UJ | Financial agreement binding only with independent legal advice from a practitioner who signs the statement | Certificate without advice; both parties advised by one practitioner |
| s 90K, s 90UM | Setting aside: fraud, non-disclosure, unconscionable conduct, impracticability | |

### Costs

s 117(1) each party bears own costs; s 117(2) order as is just; s 117(2A) factors: financial circumstances, legal aid, conduct of the parties (including compliance with the Rules, disclosure and directions), proceedings necessitated by non-compliance, wholly unsuccessful party, offers of settlement, other matters; s 117C offers; costs against the lawyer personally via FCFCOA Act s 69.

### From 10 June 2025

Pt VII Div 10A (children's contact services accreditation); Pt XI Div 1A (protected confidences, ss 102BA to 102BG: the court may direct that counselling, medical or FV service records not be adduced; a lawyer issuing such a subpoena must consider the division).

### Temporal rules of thumb

- Before 6 May 2024: old s 60CC and s 61DA presumption; s 121 not s 114Q.
- 6 May 2024 to 9 June 2025: FLAA 2023 in force; new s 60CC; s 114Q; no statutory financial disclosure duty (Rules r 6.01 only).
- On or after 10 June 2025: FLAA 2024 in force; s 71B and s 90RI (only for proceedings instituted on or after that date); family violence in property; protected confidences; children's contact services.

## Appendix F: case law

Cite with the medium-neutral citation; run one targeted search for anything newer before relying on an entry.

| Topic | Authority | Proposition |
|---|---|---|
| Duty to the court | Giannarelli v Wraith (1988) 165 CLR 543 | Duty to the court paramount; the advocate is not a mere mouthpiece |
| Misleading by omission | Kyle v Legal Practitioners Complaints Committee (1999) 21 WAR 56 | Half-truth or omission as serious as a positive misstatement |
| Misleading in negotiation | Legal Services Commissioner v Mullins [2006] LPT 012 | Allowing a known misleading impression to stand is professional misconduct |
| False understanding | Meek v Fleming [1961] 2 QB 366 | Letting the court proceed on a false material fact is misconduct |
| Allegations without basis | Clyne v New South Wales Bar Association (1960) 104 CLR 186 | Serious allegations without proper basis or for a collateral purpose are professional misconduct |
| Harman undertaking | Hearne v Street [2008] HCA 36; Harman v Secretary of State [1983] 1 AC 280 | Compelled documents used only for the litigation; binds the lawyer; breach is contempt |
| Disclosure (family law) | Weir & Weir (1992) FLC 92-338; Kannis & Kannis [2003] FamCA 1443; Oriolo & Oriolo (1985) FLC 91-653 | Non-disclosure justifies adverse inferences and costs; the duty is at least as wide as in civil litigation |
| Costs against lawyers | Lemoto v Able Technical Pty Ltd [2005] NSWCA 153; Re Bendeich (No 2) (1994) 53 FCR 422 | Serious dereliction, not mere error; opportunity to be heard; search FCFCOA s 69 decisions for the latest |
| Advocate's immunity | D'Orta-Ekenaike v Victoria Legal Aid [2005] HCA 12; Attwells v Jackson Lalic Lawyers [2016] HCA 16; Kendirjian v Lepore [2017] HCA 13 | Immunity covers in-court connected work; not advice leading to a settlement or to rejecting an offer |
| Solicitor's duty of care | Hawkins v Clayton (1988) 164 CLR 539; Astley v Austrust Ltd [1999] HCA 6 | Scope of duty; contributory negligence |
| Conflicts | Prince Jefri Bolkiah v KPMG [1999] 2 AC 222; Kallinicos v Hunt [2005] NSWSC 1181; Spincode v Look Software [2001] VSCA 248; McMillan v McMillan (2000) FLC 93-048 | Former-client restraint; inherent jurisdiction to restrain; loyalty; family law restraint applications |
| Overcharging | Council of the Law Society of NSW v Croke [2017] NSWCATOD; Legal Services Commissioner v Baker (No 2) [2006] QCA 145; Re Veron (1966) 84 WN (Pt 1) (NSW) 136 | Gross overcharging is professional misconduct without dishonesty |
| s 102NA | Carter & Wilson [2023] FedCFamC1A 9 | Court must apply the ban where conditions are met |
| Generative AI | Valu v Minister for Immigration (No 2) [2025] FedCFamC2G 95; Dayal [2024] FedCFamC2F 1166; Supreme Court of NSW PN SC Gen 23 (3 Feb 2025) | Fictitious AI citations referred to the regulator; AI output must be verified; no AI-generated affidavit content |

## Appendix G: currency baseline and verification

**Baseline date: 3 November 2026.** Re-verify at the start of every review.

| Standard | Current version | Last change | Where to check |
|---|---|---|---|
| Legal Profession Uniform Law (NSW) | In-force version dated 1 July 2022 (act-2014-16a) | Every Uniform Law section cited in this skill was checked against the legislation.nsw.gov.au XML of the in-force version downloaded 1 December 2026. That file shows no amendment after 1 July 2022; an earlier note here about 2024 to 2026 AML/CTF amendments was not supported by it and has been removed. Sections checked: 34, 35, 49, 129, 135 to 138, 144, 147, 148, 154, 172 to 178, 180 to 194, 196 to 207, 262, 265 to 283, 290 to 293, 296 to 303, 306 to 309, 312 to 321, 371, 405, 406, 411, 462, 466, 468 | legislation.nsw.gov.au/view/html/inforce/current/act-2014-16a; legalservicescouncil.org.au |
| Uniform General Rules 2015 | Current compilation | Check rr 42, 72, 72A, 73 | legislation.nsw.gov.au sl-2015-0242 |
| ASCR 2015 | 1 July 2026 to date | Amendment Rules 2026 (NSW SI 2026 No 276): rr 8 and 13; previous version 9 Aug 2024 | legislation.nsw.gov.au sl-2015-0244; lawcouncil.au |
| Barristers Rules 2015 | 4 March 2022 to date | No amendment since | legislation.nsw.gov.au sl-2015-0243 |
| Family Law Act 1975 | C101, 10 June 2025 (C2025C00341) | FLAA 2023 commenced 6 May 2024; FLAA 2024 commenced 10 June 2025 | legislation.gov.au/C2004A00275/latest |
| FCFCOA Act 2021 | Latest compilation | ss 67 to 70, 190 to 193 unchanged since 1 Sep 2021 | legislation.gov.au/C2021A00012/latest |
| FCFCOA Rules 2021 | C04, 10 June 2025 (F2025C00594) | Amendment (2025 Measures No. 1) Rules 2025 | legislation.gov.au/F2021L01197/latest/versions |
| Practice directions | Current on fcfcoa.gov.au | Check the date on each document | fcfcoa.gov.au/fl/practice-directions |
| FCFCOA position on generative AI | Check for a notice or practice direction; none confirmed at baseline | NSW Supreme Court PN SC Gen 23 (3 Feb 2025) by analogy | fcfcoa.gov.au updates to the profession |
| Legal Aid NSW Panel Service Agreement and Quality Standards | Current edition | Check the document's own date | legalaid.nsw.gov.au |
| Law Society / Family Law Section Best Practice Guidelines | 4th edition (2017) or later | Practice standard only | familylawsection.org.au |

### Verification procedure (run every time)

1. Uniform Law and General Rules: `WebSearch: Legal Profession Uniform Law NSW amendment <current year>`; `WebSearch: Legal Services Council recent changes Uniform Rules`.
2. ASCR: `WebSearch: Australian Solicitors' Conduct Rules amendment <current year>`.
3. Family Law Act: `WebSearch: Family Law Act 1975 compilation latest legislation.gov.au`; `WebSearch: Family Law Amendment Bill <current year>`.
4. FCFCOA Act and Rules: `WebFetch: https://www.legislation.gov.au/F2021L01197/latest/versions`; if a C05 exists, read the explanatory statement and update the † rule numbers.
5. Practice directions and AI: `WebSearch: FCFCOA practice direction <current year>`; `WebSearch: FCFCOA generative AI notice to the profession`.

Report in one line if nothing has changed ("Standards verified current as at [date]: Uniform Law (NSW) current; ASCR 1 Jul 2026; FLA C101 (10 Jun 2025); FCFCOA Act current; Rules C04 (10 Jun 2025); practice directions as dated."). If something has changed, tell the user before analysing and apply the version in force at the date of the conduct.

### Temporal rules of thumb

- Solicitor conduct before 1 July 2026: ASCR 9 Aug 2024 version (court, opponent and allegation rules identical).
- Before 6 May 2024: old s 60CC and s 61DA; s 121 not s 114Q.
- 6 May 2024 to 9 June 2025: FLA C98 to C100; Rules C03; no statutory financial disclosure duty.
- On or after 10 June 2025: FLA C101; Rules C04; s 71B and s 90RI, but only for proceedings instituted on or after that date. Check the filing date of the proceedings first.
- OLSC complaints: 3 years from the conduct (s 272(1)); costs dispute to the OLSC: 60 days after the costs become payable, or 30 days after an itemised bill is provided (s 272(3)); itemised bill request: 30 days (s 187); costs assessment: 12 months from the bill (s 198(3)); internal review request: 30 days from the decision letter (OLSC policy under s 313).

## Appendix H: report template

Use this structure every time. Headings are fixed; drop a sub-section only if empty, and say so. No em dashes; use a comma, colon or new sentence.

```
# Solicitor Conduct Review: [Matter name]: [Event or documents reviewed]: [Date]

## 1. Matter context
| Proceeding | [Court, Division, file number] |
| Event or documents reviewed | [...], [date], before [Judge / SJR] |
| Source material | [Transcript (pages x to y) / judgment / filed documents / costs agreement, disclosure and bills / letters] |
| Solicitor (confirmed) | [Name, firm]; acting for [the user / the other party]; [current / former]; [Legal Aid / private]; [counsel briefed: name, barrister] |
| Children | [first names and ages at the event] |
| Standards applied | Uniform Law (NSW); General Rules 2015; ASCR 2015 ([1 Jul 2026 or 9 Aug 2024]); FLA 1975 (C101 or version in force); FCFCOA Act 2021; Rules 2021 (C04); [practice directions]; [Legal Aid Quality Standards] |
| Currency check | Verified [date]: [one line] |

## 2. Summary verdict
| Domain | Applies | Compliant | Breach | Concern | Not observable |
(rows for Domains 1 to 10; Domains 1 to 5 marked client-side only)
Overall: [two sentences: what the solicitor did properly; where the material shortfalls lie.]
Seriousness: [one sentence: how many findings support a court, disciplinary (s 296 or s 297, which limb) and civil consequence.]

## 3. Findings
| # | Obligation | Source | Citation | Classification | Consequence | Note |
(one row per obligation examined; Consequence is Court / Disciplinary (s 296 or s 297(a) or (b)) / Civil / None)

## 4. Critical findings (three to five, in order of significance)
### 4.n [Short title, e.g. "Family report misstated to the court: ASCR rule 19.1"]
**What happened.** [Quote: "..." (transcript page x, lines y to z, Mr X).]
**What the solicitor had.** [Dated bullets of the documents and facts available at the time.]
**Provision.** [Full citation the first time.]
**Seriousness.** [Court / disciplinary (section and limb) / civil, with the one-sentence reason.]
**Why it matters.** [Effect on the orders, the weight of the submission, costs, the complaint.]
**Authority.** [Only if the point turns on interpretation.]

## 5. Gaps and next steps
| Cannot be determined from this source | Would be resolved by |
(e.g. costs disclosure: the costs agreement and disclosure letter; the solicitor's file under a s 371 notice; trust money: trust statement; Law Society trust inspection)

## 6. Sources
(documents reviewed with dates and page counts; legislation links; practice directions; cases with medium-neutral citations)
```

Style rules: quote, do not paraphrase; page and line every quote; one classification and one consequence per row; record compliance explicitly; client-side domains marked not applicable for the other party's solicitor with the one-sentence reason; no speculation about motive; summary numbers match §3 rows. When the report becomes a complaint, each §4 item becomes a Ground in the complaint-letter-format layout: the three lead-ins map directly (what the document says; what the solicitor had; breach), quotes to Annexure A, comparison tables to Annexure B.
