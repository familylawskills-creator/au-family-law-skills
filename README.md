# Australian Family Law Self-Help Skills

A set of Claude "skills" that help people in Australian family law matters, whether they represent themselves or have a solicitor, and the lawyers and other professionals involved in those matters, check documents against the law: compliance with court orders and child support agreements, the conduct of lawyers and experts, and how to write a complaint to a regulator. One skill drafts and checks affidavits and court forms. One is for practice: rehearsing hard conversations with professionals.

## What can this help with?

Common questions these skills help you work through, using your own documents:

- **Is the other parent breaching the parenting orders?** Check a missed call, a late changeover or a missed payment against your final orders or Binding Child Support Agreement.
- **How do I challenge a family report or a single expert report?** Check a psychiatrist's, psychologist's or social worker's report, a Child Impact Report or a Family Report against the Family Law Rules and the Family Law Act.
- **Did the Independent Children's Lawyer (ICL) do their job properly?** Review an ICL's conduct from a hearing transcript.
- **Can I complain about a family lawyer in NSW?** Review a solicitor's conduct, costs disclosure and bills, yours or the other side's.
- **How do I write a complaint to the HCCC, the OLSC or Legal Aid?** Turn findings into a complaint letter a regulator can check line by line.
- **How do I write an affidavit that holds up?** Draft or check an affidavit and the forms that go with it, checked against every affidavit already filed, and matched to your lawyer's style if you want.
- **How do I stay calm when a professional has only heard the other side?** Practise answering harsh questions from a GP, counsellor, school, support worker or report writer, with a score for each answer.

They are written for the Federal Circuit and Family Court of Australia (FCFCOA). Some conduct and complaint rules are specific to New South Wales.

## How to use

1. **Get the skills:** [open the repository on GitHub](https://github.com/familylawskills-creator/au-family-law-skills) or [download everything as a ZIP](https://github.com/familylawskills-creator/au-family-law-skills/releases/latest/download/au-family-law-skills.zip).
2. **Read the guide:** start with [GETTING-STARTED.md](GETTING-STARTED.md). Each skill folder also has a `USER-GUIDE.md`.
3. **Read the terms:** [DISCLAIMER.md](DISCLAIMER.md) and [LICENSE.md](LICENSE.md).
4. **Check the limits:** [SCOPE.md](SCOPE.md) says what is and is not covered. [PROVENANCE.md](PROVENANCE.md) says where the law came from and how far it has been checked.

## Skills

| Skill | What it does |
|---|---|
| `family-orders-compliance-check` | Checks compliance with final parenting orders, property orders and a Binding Child Support Agreement |
| `single-expert-report-review` | Reviews a single expert report (Part 7.1) or a court report such as a Child Impact Report or Family Report (s 62G) |
| `icl-transcript-review` | Reviews an Independent Children's Lawyer's conduct |
| `party-solicitor-conduct-review` | Reviews a solicitor's conduct for a regulator or costs complaint |
| `complaint-letter-format` | A format for complaints and submissions to regulators |
| `report-pseudonymiser` | Makes a pseudonymised working copy of a report or court document, with a separate private key |
| `hostile-allegation-response-practice` | Practice for answering family violence allegations put harshly by a professional who has heard only the other parent's side, with each answer scored out of 10 |
| `family-law-affidavit-writer` | Drafts and checks affidavits, court forms and hearing documents, cross-checked against every affidavit already filed, with optional matching to your lawyer's style |

## Using another AI (ChatGPT, Gemini, Grok and others)

These skills were written for Claude, so some instructions name Claude-only features. Before you rely on a skill in another AI, upload the skill file and ask:

> Review this skill. Rewrite any instruction that depends on a tool or feature you do not have, so it works with your own tools. Do not change the legal content, the checklists or the citations. List every change you made.

Then read the list of changes. If the AI altered a legal test, a section number or a deadline, discard that change. Results may differ between AI tools, and none of them replace legal advice.

## Disclaimer

**This is a review tool, not legal advice.** It was not written or reviewed by a lawyer. Laws change and AI makes mistakes, so check every citation against the official source and speak to a solicitor or a legal aid service before acting. To the maximum extent permitted by law, the author accepts no liability for any loss arising from use of this repository or its output. Read the full terms in `DISCLAIMER.md`.

## Privacy

Do not put real names, children's details, case numbers or sealed documents into a public repository or any public tool. Section 114Q of the Family Law Act 1975 (Cth) restricts publishing material that identifies people involved in proceedings.

## Licence

**Free to use and share for personal, non-commercial purposes.** You may use, adapt, copy and share these skills at no cost, as long as you give credit, link to this repository, keep the licence and disclaimer with every copy, and say what you changed. 

**Free for anyone involved in family court proceedings.** That includes parties and the people helping them, family lawyers, solicitors and barristers, Independent Children's Lawyers, experts and report writers, mediators, social workers and community services. You may use the skills in your work at no cost, including paid work on a client's matter.

**It is your responsibility to check the law.** Whoever you are, check every Act, rule, regulation, guideline and case cross-referenced in a skill, and in anything an AI produces with it, against the current official source before relying on it. The skills were not written or reviewed by a lawyer.

Other commercial use, such as selling the skills or building them into a paid product, needs a paid licence from the author. To ask for one, open an issue titled "Licence request". Full terms are in `LICENSE.md`.
