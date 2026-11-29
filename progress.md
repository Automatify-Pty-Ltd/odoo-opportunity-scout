# Session Progress Log

## Current State

**Last Updated:** 2026-11-29, Australia/Sydney, first implementation verified with independent trial
**Session ID:** Not recorded
**Active Feature:** Odoo Opportunity Scout, first implementation and trial review complete

## Status

### What's Done

- [x] Confirmed the intended purpose with Maksim.
- [x] Chosen the skill and repository name: `odoo-opportunity-scout`.
- [x] Reviewed the existing Digital Home Auditor README and skill instructions.
- [x] Reviewed the Upwork outreach trial brief, playbook, research prompt, and qualification design.
- [x] Read the requested brainstorming skill and progress template.
- [x] Started this progress log from the requested template.
- [x] Adapted the gdacogen `.gitignore` for this repository.
- [x] Created `audit-pattern-questions.md` with reusable perspective, evidence, hypothesis, follow-up, and solution questions.
- [x] Created `README.md` using Digital Home Auditor as the structural example, with prominent work-in-progress status and placeholders for open decisions.
- [x] Implemented the entrypoint, schema, six CLIs, config and report utilities, and 13 focused tests.
- [x] Completed independent first-use trial and local follow-up; fixed identified workflow and report defects.

### What's In Progress

The first implementation, local checks, independent public-site trial, and follow-up fixes are complete. WIP status remains while the skill gathers wider usage feedback. No active implementation blocker remains.

### What's Next

1. Review `.local/trials/2026-11-29-first-use/review-summary.md` and the archived report.
2. Use real engagements to decide whether report detail needs further reduction.
3. Add limits or capabilities only when actual usage demonstrates the need.

## Blockers / Risks

- [ ] Website faults may justify further research, but do not establish internal operational problems or poor provider performance.
- [ ] Public sources may not reveal current Odoo usage, hosting, version, provider, or internal workflows. Keep these unknown unless supported.
- [ ] A numerical score could hide weak evidence. Scores, aggregation, confidence, and priority rules are agreed; implementation must preserve evidence limits.
- [ ] Research uses available tools with mandatory pauses on failures. Source ceilings are agreed; numerical time and monetary research budgets remain open.

## Decisions Made

- **Name:** Odoo Opportunity Scout, repository `odoo-opportunity-scout`.
  - Context: Maksim selected this name from three alternatives.
  - Alternatives considered: Business Systems Scout and Business Improvement Auditor.
- **Separate skill and repository:** Develop the idea independently of Digital Home Auditor.
  - Context: Reuse its evidence-first approach, scoring, and ranked recommendations where appropriate.
  - The existing skill covers website conversion and explicitly excludes security, performance, and technical audits. The new skill's scope needs its own design.
- **Two business groups:** Support existing Odoo users and businesses that do not use Odoo.
  - Existing users: Investigate possible gaps, issues, and improvements in their current setup and operations.
  - Other businesses: Investigate possible operational improvements and whether Odoo could help.
- **Scope boundary:** Outreach guidance and message drafting are out of scope. The skill produces an audit and recommendations, following an approach similar to Digital Home Auditor.
- **Separate scores:** Score website health separately from operational opportunities, as confirmed by Maksim. Include website findings even when they have no clear Odoo connection.
  - Latest confirmed structure: one headline Opportunity Score with supporting scores for distinct improvements; higher means stronger evidence of worthwhile improvements. Confidence is separate. Website health remains secondary and separate, with higher meaning fewer demonstrated issues. Benefit bands, aggregation, confidence, and website calculations are agreed; see the current checklist and config.
- **Pattern library:** Enumerate common patterns and ideas that guide checks of websites, systems, and public company information.
  - For each pattern, identify relevant Odoo solutions, rank them, and explain which evidenced issues or possible gaps each could address.
  - Separate observed issues from hypotheses about operations. Record what would confirm or contradict each hypothesis.
- **Intended use:** Inform Automatify outreach and marketing with company-specific findings and recommendations.
  - Desired reasoning: Public evidence supports hypotheses about gaps, followed by scoring and tailored recommendations.
  - Website issues are one possible starting point. Research also uses other public information.
- **Response structure:** List the perspectives explored or considered when presenting findings and ideas. Distinguish direct observations from hypotheses and checks still to perform.
- **Write for a reader with no prior context:** Make every response understandable without reading earlier messages. Introduce the business and relevant process before discussing findings. Explain necessary terms when first used, including who does what and why.
  - Example: A wholesale credit application is a retailer request to receive goods and pay later, subject to the supplier approval. Explain this before discussing the form or possible improvements.
  - Use concrete descriptions rather than labels that require interpretation. Retain the context needed for clarity when shortening responses.
- **Discovery process:** Work collaboratively, ask one question at a time, and move from high-impact choices to details.
  - Research available context proactively. Offer alternatives and a recommendation when asking for a choice.
  - Keep responses concise. Report unavailable referenced resources or major tool problems promptly.
- **Progress capture:** Maintain this file using `/Users/maksim/repos/gdacogen/.agents/templates/progress.md` as the starting structure.
- **Git ignore rules:** Use `/Users/maksim/repos/gdacogen/.gitignore` as the baseline.
  - Keep common rules for operating-system files, secrets, dependencies, caches, logs, and local agent state.
  - Omit gdacogen-specific screenshots and diagram output paths. Keep `.env.example` eligible for tracking.

## Files Modified This Session

- `progress.md`: Discovery context, confirmed decisions, risks, next questions, and exploratory NF findings.
- `audit-pattern-questions.md`: Reusable audit question table and finding record questions.
- `README.md`: Project overview, proposed workflow, confirmed scope, current files, and placeholders.
- `.gitignore`: Shared ignore rules adapted from gdacogen.
- `.local/evidence/nf-2026-11-29/homepage-overlap-1250.png`: Browser reproduction of the introduction-section overlap.
- `.local/evidence/nf-2026-11-29/product-CNT004.png`: Screenshot of the inspected public product-details page.

## Evidence of Completion

- [x] Read the source progress template and preserved its top-level section structure.
- [x] Confirmed the referenced brainstorming skill and Upwork project files are available.
- [x] Verified the repository is on `main` and contains `progress.md` and `.gitignore`.
- [x] Used `git check-ignore --no-index` to confirm that secrets, local agent state, dependencies, and Python bytecode are ignored.
- [x] Confirmed that `.env.example`, `progress.md`, and `.gitignore` remain eligible for tracking.
- No skill code or audit has been implemented. Automated tests do not apply to this initial documentation setup.

## Notes for Next Session

### Original motivation

Maksim described a website issue in a message posted to the Automatify Slack channel. He reported overlapping text and an image on smaller screens at https://nf.com.au/.

Initially user-reported. Maksim later supplied a screenshot identifying the company introduction section. The overlap was then independently reproduced at a 1,250-pixel viewport. See the technology and product-page inspection notes below.

His proposed chain of reasoning is that visible website issues can motivate research into other website and operational gaps. Multiple issues might suggest limited IT support or maintenance. These are hypotheses to investigate, not established facts about this company.

The intended outreach would share useful findings and explore whether the company wants help or a further audit. No offer, message, or outreach action has been approved as part of this discovery session.

### Context from the Upwork project

The supplied brief describes a paid trial to review 37 Australian companies with evidence of Odoo use and arrange founder conversations. It prioritises small businesses and NSW, while allowing other suitable Australian businesses.

Its playbook favours a specific, manageable job, including work alongside an existing provider. It says to separate facts from assumptions and avoid assuming provider dissatisfaction.

A useful existing structure is: source and date -> observed fact -> possible need -> suitable offer -> buyer -> unknowns.

These are requirements of that trial and useful context for this skill. They do not yet restrict the new skill's geography, business size, or industries. The separate qualification design is marked as a draft, not a deployed capability.

### Sources reviewed

- `/Users/maksim/repos/digital-home-auditor/README.md`
- `/Users/maksim/repos/digital-home-auditor/SKILL.md`
- `/Users/maksim/repos/automatify-marketing/projects/2026-11-upwork-outreach-trial/README.md`
- `/Users/maksim/repos/automatify-marketing/projects/2026-11-upwork-outreach-trial/2026-11-upwork-trial-task-description.md`
- `/Users/maksim/repos/automatify-marketing/projects/2026-11-upwork-outreach-trial/2026-11-odoo-outreach-playbook.md`
- `/Users/maksim/repos/automatify-marketing/projects/2026-11-upwork-outreach-trial/QUALIFICATION_DESIGN.md`
- `/Users/maksim/repos/automatify-marketing/projects/2026-11-upwork-outreach-trial/leads/RESEARCH_PROMPT.md`
- `/Users/maksim/repos/pi-agent-config/skills/brainstorming/SKILL.md`
- `/Users/maksim/repos/gdacogen/.agents/templates/progress.md`
- `/Users/maksim/repos/gdacogen/.gitignore`

### Next discovery question

Who should the first version's main output serve?

1. An internal audit brief containing evidence, hypotheses, scores, and ranked improvements.
2. An audit that can be shared directly with the prospect.
3. Both an internal brief and a separate prospect-facing summary.

The internal brief direction makes sense to Maksim, with outreach guidance explicitly excluded. Sharing format, scoring, research budget, and technical implementation remain open.

### Exploratory NF research, 2026-11-29

Purpose: Find real examples to inform the pattern library. This was public-page exploration, not a completed audit or an assessment of internal systems.

Tool: Ego Browser. Its first launch failed in the sandbox. A retry with desktop access succeeded. The research task space and its tabs were closed after exploration. No accounts were created and no forms were submitted.

Observed facts and sources:

- Homepage: https://nf.com.au/. Describes wholesale sales to retailers, over 2,000 product lines, seasonal collections, and trade-fair participation. Links to an existing online shop and retailer registration. These are company statements, not independently verified operational measurements.
- Terms: https://nf.com.au/wholesale-terms-and-conditions-australia/. Describes first orders on a proforma basis, subsequent account orders subject to credit application, approximate dispatch of four working days, and a seven-day claims notification period. The page describes the credit application as downloadable.
- Linked credit application: https://nicholasagency.snapforms.com.au/form/credit-application. Requires online completion and electronic signatures and rejects PDF submissions. The public instructions differ from the terms page's description. The application gathers business, buying, accounts, reference, and delivery information.
- New shop registration: https://shop.nf.net.au/WebSignup.asp?Mode=New. Separately asks for company name, ABN, delivery address, buyer contact, and email. Includes an option to request a sales-team appointment. Some requested business details also appear in the credit application. This does not establish repeated manual entry by staff or prove the forms are unconnected.
- Fee wording: The terms page says below-minimum orders may attract a handling fee. Shop registration describes an automatic fee. Different wording is observed. Whether customer categories or other conditions explain it remains unknown.
- Sales agents: https://nf.com.au/wholesale-homewares-sales-agents-australia/. Lists sales-agent coverage across Australian regions. This supports investigating how enquiries, appointments, and orders are assigned, not claiming that assignments fail.
- Both https://shop.nf.net.au/WebLogin.asp and the footer's https://scanxpress.com.au/nfshop/WebLogin.asp loaded an NF-branded login and catalogue navigation. Multiple domains alone do not establish a broken login, separate databases, or disconnected systems.
- In the first exploration, homepage screenshots were inspected at widths of 390, 768, and 1024 CSS pixels. The exact reported text-image overlap was not reliably reproduced. One 768-pixel capture lacked imagery during resizing and was not treated as a persistent fault. No performance or security conclusion was reached.
- A limited public search did not establish current Odoo use. ERP, hosting, provider responsibilities, integrations, and internal workflows remain unknown.

Ideas to discuss, not agreed design decisions:

1. Investigate both visible defects and business activities that suggest possible improvements. Mark these as different kinds of findings.
2. Compare public instructions with the actual linked process. Conflicting instructions can be verified without access to internal systems.
3. Follow a customer's journey across enquiry, registration, credit approval, ordering, dispatch, and claims. Look for unclear status, repeated fields, and ownership changes.
4. Use public service commitments to identify operational checks. A dispatch timeframe suggests questions about order status and stock allocation, not an assertion of delays.
5. Use a large or seasonal catalogue to investigate product-data and price maintenance across the website, shop, and agents.
6. Use agent coverage, appointment requests, and trade fairs to investigate enquiry assignment and follow-up.
7. Record working capabilities and plausible alternative explanations. Avoid recommending features that already exist.
8. Distinguish standard Odoo configuration, an additional standard app, integration with current tools, and custom work. Rank against the verified requirement and include dependencies.
9. Keep evidence confidence, possible business impact, and priority for further investigation separate. Limited public visibility is not evidence of poor internal operations.
10. Group findings that may share one cause so scoring does not count the same possible gap repeatedly.
11. For each hypothesis, record a confirming check and a result that would rule it out. Existing automated integration could rule out a duplicate-entry hypothesis.
12. Consider additional public sources: job advertisements, customer reviews, partner case studies, announcements, public help documents, and technical metadata. Treat each source according to what it can actually establish.

Official Odoo documentation consulted for candidate solutions:

- https://www.odoo.com/documentation/19.0/applications/websites/ecommerce/checkout.html
- https://www.odoo.com/documentation/19.0/applications/websites/website/web_design/building_blocks/forms.html
- https://www.odoo.com/documentation/19.0/applications/services/helpdesk/overview/receiving_tickets.html
- https://www.odoo.com/documentation/19.0/applications/sales/crm/pipeline/manage_sales_teams.html
- https://www.odoo.com/documentation/19.0/applications/sales/crm/track_leads/unattended_leads_report.html
- https://www.odoo.com/documentation/19.0/applications/finance/accounting/customer_invoices/payment_terms.html

These identify capabilities worth evaluating. They do not establish NF's requirements, product fit, subscription eligibility, or implementation cost. No company score or solution ranking has been calculated.

### NF website technology and product-page inspection, 2026-11-29

Trigger: Maksim supplied a screenshot showing the company introduction image extending behind the text. He also pointed out separate ASP product pages with minimal information and an older shopping interface. He wants the skill to examine how the website is built, alongside how customers use it.

Perspectives explored:

1. Technology and separate systems. The main website declares WordPress and Divi in its generator tags, supported by WordPress and Divi asset paths. Divi is a visual page builder used to arrange website content. Public asset paths also identify Divi Responsive Helper, Supreme Modules for Divi, and Smart Slider. These are observed technology markers, not a security or version-support assessment. The separate shop uses ASP page URLs and JavaScript form submissions for category navigation. The filename extension alone does not establish its exact server software, programming language, database, maintenance status, or security. Snapforms hosts the separate application for customers requesting permission to pay later.
2. Layout behaviour. Reproduced the supplied overlap in the company introduction section at a viewport width of 1,250 pixels. The visible image was 600 pixels wide, its column was about 459 pixels wide, and the text began about 528 pixels from the row's left edge. The image extended about 72 pixels into the text area. This is a confirmed website issue. It suggests checking the image or slider's sizing within its column. It does not justify replacing the business's operational software.
3. Product information and browsing. Followed the catalogue's own navigation through Homewares - Ceramic Decor and Contemporary Ceramic. Opened product CNT004, Nuvia Vase 20*35cm. Clicking it invokes a separate product window requested at 640 by 640 pixels. The public detail page contains a product code, short description, range, one 450-by-450-pixel product image, and Close, Prev, and Next controls. The single inspected public product page had no extended specification or image gallery. Do not generalise this result to every product or to authenticated ordering.
4. Phone usability. The inspected product page has no viewport meta tag. With a 390-pixel mobile screen emulated, the browser used a 980-pixel layout scaled to about 40 percent. This indicates a desktop-style page being shrunk rather than a layout adapted to a phone. The product page uses an HTML table for its detail layout.
5. Website-to-shop navigation. A homepage ceramic promotion links to https://shop.nf.net.au/WebCatalogue.asp?RangeID1=1-354 . This loaded an empty range view with no product links. The current catalogue's ceramic category uses 1-441, and its Contemporary Ceramic subcategory uses 2-493. The corresponding URL https://shop.nf.net.au/WebCatalogue.asp?RangeID1=1-441&RangeID2=2-493 loaded nine product entries. The two URLs were compared in the same browser session. The exact history behind the outdated or mismatched reference remains unknown.
6. Operational requirements and cost of change. These observations justify investigating product-data quality, mobile ordering, and the maintenance of links between the main site and shop. They do not establish manual re-entry, a missing IT team, poor provider performance, lost sales, or a need for ERP replacement. Prices and ordering controls may be restricted to approved wholesale customers. They were not assessed while signed in.

Product source:
https://shop.nf.net.au/WebProductDetails.asp?ItemID=1&TotalItems=9&ProductID=CNT004

Candidate pattern for discussion:
A marketing website sends customers to a separate catalogue whose product presentation, phone layout, or category links create observable obstacles to browsing and ordering.

Candidate checks:

- Inventory the technologies used by each public part of the customer journey. Distinguish observed markers from inferred implementation details.
- Follow selected product and campaign links all the way to actual products. A page returning successfully is not enough if it has no relevant products.
- Inspect representative product pages for images, descriptions, dimensions, packaging quantities, availability information, and ordering guidance. Judge what is needed for that business's buyers.
- Test the affected sections below the top of the homepage, including intermediate screen widths. Preserve a screenshot and reproduction conditions.
- Check whether product details open in separate windows and whether the resulting pages work on phones.
- Record what guests can see separately from what requires an approved customer account.
- Investigate how product and category changes are kept consistent between the main website, shop, and internal systems. Public appearance alone cannot establish those connections.

Potential remedies to compare, not an approved ranking:

1. Correct the homepage layout and product-category links within the existing website.
2. Improve product information and phone usability in the current catalogue, if its capabilities and maintenance arrangements allow it.
3. Assess Odoo eCommerce as a replacement or connected sales channel when verified buying and operational requirements justify the change. Check product data, customer-specific terms, existing systems, integration effort, and ongoing support before ranking it.

The inspection used public pages only. No forms, customer accounts, or orders were created. Browser task space 19 and its tabs were closed after research. Two screenshots were saved in `.local/evidence/nf-2026-11-29/`.

### Reusable audit question table, 2026-11-29

Maksim requested that the previously discussed perspectives become a separate Markdown table without details tied to the example company. The table must contain actual questions, evidence checks, hypotheses, and follow-up questions. Technology identification must lead to research into relevant documented limitations and company-specific evidence, not assumptions that a platform is poor.

Created `audit-pattern-questions.md`. It brings together the original business and customer perspectives, the later technology and shopping checks, and areas previously considered but not yet investigated. WordPress and Divi appear as conditional examples because Maksim explicitly asked for that line of investigation.

The document remains a discovery draft. The questions do not establish findings, approved scope for every audit, scoring weights, or a final Odoo solution ranking. The existing company-specific evidence remains in this progress log and the evidence folder.

Validation: Read the saved question table, confirmed 32 consistently structured audit rows, and checked that every research cell ends with a question. Checked for the example company's domain, name, product code, category identifier, and measured dimensions. None is present in the reusable document. Added short explanations of WordPress, themes, plugins, Divi, integrations, configuration, and hosting for readers without prior technical context.

### Audit question table revisions from inline feedback, 2026-11-29

Maksim requested keeping all 32 rows while making narrow patterns reusable and strengthening the questions that follow from accumulated evidence.

- Q03 now covers requests, approvals, assignments, status changes, and handoffs across business processes. It no longer assumes a request to buy goods and pay later.
- Q04 now asks whether the evidence and context already gathered indicate repeated entry, inconsistent records, missing connections, or updates not transferring between systems.
- Added a separate evidence-location question to every row. Locations include company pages, actual customer journeys, public documents, relevant job advertisements, vendor documentation, and appropriate review platforms.
- Q15 and Q16 explicitly include Google Maps reviews and other relevant public reports for delivery and support. The questions also check dates, recurrence, business identity, alternative explanations, and company replies.
- Q17 now connects detected technologies with documented limitations and commonly reported problems, then asks which company-specific evidence supports or contradicts each possibility.
- Preserved the existing question content for the approved rows Q08 through Q14 and Q27. Their new evidence-location questions supplement those rows.
- Added a finding-record question asking what further investigations become useful given all evidence and context gathered so far.

Ongoing authoring rule: Write reusable investigation recipes rather than elevating a narrow example into a general audit requirement. Use the business context to determine which questions apply. Named technologies can guide conditional research into their known limitations, but company-specific evidence is needed to establish an actual issue.

### Draft README, 2026-11-29

Maksim requested a README using Digital Home Auditor's README as the example. He explicitly requested `[placeholder]` wherever information is insufficient or a decision is not locked, and a prominent statement that the skill is work in progress as of today.

Created `README.md` with a dated work-in-progress notice directly below the title. It states that no installable skill exists yet. It follows the reference README's main sections: how it works, example, skill folder, output, setup, scope, and docs.

Confirmed intent, two business groups, separate scores, evidence handling, ranked improvements, and the outreach boundary are described. Required inputs, research limits and tooling, scoring and ranking rules, packaging, setup, output formats, technical audit boundaries, and licensing remain placeholders. The example is labelled as illustrative rather than a completed skill run. Only existing project files are linked.

README verification: Read the saved draft, checked its project tree against the actual files, confirmed the question table still has 32 rows, and ran the README skill's mechanical check. It reported no broken relative links. The dated work-in-progress notice is directly below the title. Placeholders are intentional and required by Maksim. No installation or audit command is claimed to work because the skill is not implemented.

### Public repository preparation, 2026-11-29

Maksim requested a public repository under the Automatify GitHub organisation and a push of the project. He also requested moving exploration evidence into a Git-ignored `.local` folder.

Moved `evidence/` to `.local/evidence/`. The existing `.gitignore` already excludes `.local/`. Updated the README and current evidence references. Public project documents remain at the repository root. Local screenshots are excluded from publication.

GitHub organisation confirmed: `Automatify-Pty-Ltd`. Intended public repository: `Automatify-Pty-Ltd/odoo-opportunity-scout`.

Publication completed on 29 November 2026: https://github.com/Automatify-Pty-Ltd/odoo-opportunity-scout . The repository is public and the initial documents were pushed to `main`. The tracked files are `.gitignore`, `README.md`, `audit-pattern-questions.md`, and `progress.md`. Exploration screenshots remain in the ignored `.local/evidence/` folder and were not included in the commit history.

### Public skill audience clarification, 2026-11-29

Maksim clarified that this is a public skill, not a skill intended only for Automatify. Updated the README's description of audit uses and report audiences accordingly. Automatify remains historical project context, not a restriction on who the skill serves. Outreach guidance and message drafting remain out of scope.

### Locked decision: selective audit scope, 2026-11-29

Maksim confirmed that the question table is a collection of reusable investigation options, not a checklist for every audit. The agent must adapt to the business context and accumulated evidence, choose a small, reasonable set of questions, and bound the work to avoid excessive cost and duration.

Recorded this rule prominently before the question table and in the README workflow. Follow-up research must be useful enough to justify its cost; lower-priority questions may be replaced or deferred. Reports must identify what was explored, important areas deferred, and unknowns. An unexamined area must not be scored as healthy or faulty.

The selective approach is locked. Default question counts, time limits, and research budgets remain undecided. All 32 question rows are retained.

### Locked decision: user selects depth during intake, 2026-11-29

Before the main workflow, the skill asks for the desired outcome and audit depth, following the intake approach in Digital Home Auditor. Reuse information already supplied. Offer Quick scan (1–2 selected investigation questions), Focused audit (3–5), and Broader audit (6–8, with greater time and cost).

Focused audit is the default when no depth answer is received. Always announce the chosen route before proceeding, including the desired outcome, selected depth, and whether the depth came from the user or the default. This fallback concerns depth only; other unanswered questions remain open. This supersedes the earlier note that the default question count was undecided. Time limits, research budgets, and exact outcome choices remain open.

Maksim also requested reliable questions during this discovery session: ask directly in chat and wait for answers to decisions that depend on them. Do not silently skip unanswered questions. An interactive question previously disappeared from the interface without an answer being received.

Reviewed `/Users/maksim/repos/skills-best-practices/README.md` and `skill/SKILL.md` alongside the original auditor's intake and research limits. Apply their guidance on concrete procedures, loading supporting guidance only when relevant, and validating behavior when the skill is implemented. Existing user-requested project documents remain in place.

### Earlier draft audit checklist and score direction, 2026-11-29 (superseded for opportunity scoring)

Maksim rejected a score where higher values mean greater opportunity or Odoo suitability. Confirmed direction: higher scores mean fewer issues found, following Digital Home Auditor's audit checklist. Requested adapting the scoring for this skill and saving a draft checklist.

Created `references/audit-checklist.md`, using the original checklist's evidence requirements, fixed point rules, score bands, and numbered gaps. Proposed separate Website health and Operational health scores out of 10. The operational score name is proposed to avoid implying that higher values mean a stronger sales opportunity.

The draft defines five areas per score, worth 0, 1, or 2 points each. Select only relevant questions and assess only supported areas. Convert assessed points to a score out of 10, display coverage and sampled scope, and leave unknown areas unscored. If no area can be assessed, report Not scored. Hypotheses do not deduct points. Recommendations link to numbered gaps or explicitly conditional hypotheses.

Included full, partial, and insufficient-evidence examples. Updated the README and question table to link the draft and reflect the confirmed score direction. The formula, area definitions, bands, and final names are proposed, not locked. No audit execution or SKILL.md was implemented.

### Latest scoring choice for review example, 2026-11-29

Maksim selected: a higher operational opportunity score means stronger evidence of worthwhile improvements, considering likely benefit, supporting evidence, and relevant Odoo capabilities. Confidence is shown separately. He requested a concise example to review before further detail.

The working tree already contains an uncommitted draft checklist and related documentation using the opposite direction (higher means fewer issues). Those existing edits have been preserved. The example follows this latest explicit choice; reconciliation of the draft checklist remains pending review of the example. No scoring formula or illustrative numeric value is approved by this choice.

### Locked decision: headline Opportunity Score and adapted report, 2026-11-29

Maksim approved one overall Opportunity Score for fastest feedback, supported by scores for distinct improvement opportunities rather than every perspective. Higher means stronger evidence of worthwhile improvements, considering likely benefit, evidence, and relevant solutions. Confidence remains separate. Website health is separate and secondary. Several symptoms of one cause must not inflate opportunity value, and more findings must not automatically raise the headline score. Opportunity criteria, aggregation, bands, and confidence rules remain open.

This supersedes the earlier draft's operational-health score and its direction. Preserved the draft's reusable checks and proposed website calculation, but removed instructions to apply health points to operational opportunities. Historical notes above retain the design history. Website points remain a proposal, not an approved formula.

Maksim requested adapting `/Users/maksim/repos/digital-home-auditor/assets/report-template.md`, including structure, guidance, progressive disclosure, and constraints. Read that file and its report-writing rules. Created `assets/report-template.md` and `references/report-writing-rules.md`. The template leads with one headline score, confidence, scope, main reason, and next action. Supporting opportunity details, website health, source and access coverage, findings, ranked options, unanswered questions, and sources follow.

Authoring comments explain how to fill the report without forcing every research question. Reports must stand alone, link findings to evidence, show unknowns and failed reads, compare suitable current-tool and Odoo options, and state estimate assumptions. They must not invent calculations, internal access, capture files, tool capabilities, or savings. Numerical design examples remain illustrative. Actual opportunity scores remain Not scored until a method is agreed.

Updated README and question-table guidance to match. The skill is still WIP, with no executable SKILL.md. Storage, capture behavior, numerical research budgets, scoring formulas, and final packaging remain open.

Verification: read the saved template, writing rules, and reconciled checklist; all relative document links resolve. All 32 pattern rows are retained. Checked that current guidance does not instruct the agent to calculate operational-health points or combine website health with opportunity value. No actual audit, score computation, or executable skill is claimed by these draft documents.

### Lessons from the sample audit report, 2026-11-29

Maksim recommended the sample report in `/Users/maksim/repos/wiki/digital-home-audits`, saying he liked it. Located and read `setoutdigital-com-au-2026-10-25/report.md`. Reviewed it as a writing and report-design example, not as a newly verified audit of that company.

Useful patterns: a plain explanation of the report's purpose, a prominent score with a concise reason, explicit customer paths, evidence attached to score reasoning, acknowledgement of existing strengths, specific ranked work, and explanations for ranking ties and dependencies. Adapted these in `assets/report-template.md` and `references/report-writing-rules.md`.

Added guidance to identify exactly which finding or score an evidence limitation affects. Also clarified currency, cost inclusions, recurring charges, hands-on effort versus delivery time, and the need to label unobserved journey steps. Do not infer absent internal systems or follow-up from absent public content. No company-specific facts, prices, statistics, or scoring formula were copied into the reusable template. These changes do not settle the open scoring methods.

### Report-writing rules adapted directly from the original, 2026-11-29

Maksim explicitly requested learning from `/Users/maksim/repos/digital-home-auditor/references/report-writing-rules.md` and generating the new skill's rules. Re-read the source and revised the existing `references/report-writing-rules.md` rather than creating a duplicate.

Carried over its concrete guidance on plain words, evidence instead of adjectives, readable sentences, direct statements, punctuation, specific endings, and writing for a reader with no prior context. Added short examples for website and operational findings. Adapted source attribution so the report avoids framework commentary while retaining evidence links, attributed claims, and benchmark limitations.

Retained the agreed headline Opportunity Score, separate confidence and website health, selective scope, explicit unknowns, current-tool and Odoo comparisons, cost assumptions, and sample-report lessons. Rules now apply before the first audit presentation, recommendations, audit-related answers, and saved reports. Scoring formulas and runtime implementation remain open.

### Concise agent guidance, 2026-11-29

Maksim requested cutting instruction volume to roughly the size of the original documents or less. Shortened the writing rules, report template, and checklist. Kept the approved route, selective research, evidence distinctions, headline Opportunity Score, separate confidence and website health, and concrete recommendations. Removed repeated explanations, extended examples, and unapproved score bands. Each document now owns its main purpose: writing, output structure, or investigation and scoring. Future agent-facing documents should use the reference's length as a budget and avoid repeating rules maintained elsewhere.

### Locked decision: average up to three strongest opportunities, 2026-11-29

Maksim approved averaging the three strongest distinct opportunity scores for the headline Opportunity Score. Use fewer when fewer are supported and scored, show the contributing count and scores, and do not pad the set. If none can be scored, report Not scored rather than zero. Website health remains outside the calculation, and confidence remains separate. Individual opportunity scoring criteria remain open; approval of the averaging method does not approve the illustrative individual scores.

Updated the checklist, report-template calculation field, and README. Kept the rule in the checklist rather than repeating it across the writing guidance.

### Locked decision: individual scores measure potential business benefit, 2026-11-29

Maksim approved potential business benefit as the basis for individual opportunity scores. Implementation effort, cost, and time affect action priority separately, not the benefit score. Confidence remains separate. The headline still averages up to three strongest distinct, supported opportunities. Benefit scoring anchors, confidence rules, and the detailed action-priority formula remain open.

Updated the checklist, README, and report's score explanation without adding another rule or document.

### Locked decision: benefit bands with concise examples, 2026-11-29

Maksim approved the proposed bands and requested an example for each. Added one illustrative example per band to the checklist: 1–3 small improvement to a limited task; 4–6 meaningful improvement to recurring work; 7–8 substantial improvement to a core process; 9–10 exceptional benefit across major operations. Examples illustrate scale, not automatic ratings. Actual scoring must use company-specific frequency, people affected, and likely consequences. Unsupported benefit remains Not scored; confidence and implementation priority stay separate.

Replaced the obsolete opportunity-method placeholder and updated the README. Trimmed other checklist wording to maintain the reference document's approximate size. No new reference file or repeated band table was added elsewhere.

### Additional service and manufacturing score examples, 2026-11-29

Maksim approved adding the two suggested examples alongside the existing higher-band examples. Added missed billing of completed service work to 7–8 and coordination of customer orders, materials, and production to address widespread stoppages and delays to 9–10. They illustrate benefit scale, not automatic scores or mandatory Odoo adoption. Kept feature details out of the scoring table and trimmed nearby wording to maintain its size.

Research inspiration came from official Odoo capability descriptions, not evidence of a problem at a particular company: https://www.odoo.com/documentation/19.0/applications/services/project/project_management/project_profitability.html and https://www.odoo.com/app/inventory-features . Confidence definitions are the next decision; no new confidence rule is locked yet.

### Locked decision: confidence levels, 2026-11-29

Maksim approved three confidence levels, each with a short reason. High means current evidence supports both the problem and likely scale of benefit. Medium means the problem is supported but benefit partly depends on unverified assumptions. Low means indirect clues leave key assumptions unverified; retain these ideas as unscored hypotheses. Confidence is separate from benefit and implementation priority. How contributing confidence levels determine headline confidence remains open.

Added the definitions to the checklist and updated the README's remaining placeholder. Removed repetitive wording to preserve the document's size budget.

### Locked decision: headline confidence, 2026-11-29

Maksim approved using the lowest confidence among the scored opportunities contributing to the headline average. High, High, and Medium therefore produce Medium headline confidence. Unscored hypotheses do not affect it. Recorded the rule in the checklist and removed the obsolete README placeholder. Research budgets and website-health scoring remain open.

### Locked decision: source ceilings by depth, 2026-11-29

Maksim approved per-company research ceilings of 5 pages or sources for Quick scan, 10 for Focused audit, and 20 for Broader audit, alongside the existing 1–2, 3–5, and 6–8 selected-question counts. Company pages, reviews, documents, and vendor documentation all count. Limits are ceilings, not targets; stop earlier when evidence is sufficient and report unfinished questions when the limit is reached. Separate numerical time and cost limits remain undecided.

Updated the checklist, question-library guidance, README, and report budget field. No runtime enforcement or audit execution is implemented yet.

### Locked decision: website-health calculation, 2026-11-29

Maksim approved the proposed website-health method: assess the five defined areas using 2 points for completed checks with no issue found, 1 for demonstrated friction where the task works, and 0 for demonstrated failure of a necessary task. Unknown areas are unscored; genuinely inapplicable areas are excluded with a reason. Convert assessed points to a score out of 10 using `10 × earned points / (2 × assessed areas)`.

Always show coverage and tested scope. Partial results are provisional. With no assessable areas, report Not scored rather than zero. Keep website health separate from the Opportunity Score. Removed obsolete proposal wording from the checklist, README, and question library. Website-health bands remain undecided; no new bands were introduced.

### Locked decision: automatic audit capture, 2026-11-29

Maksim selected automatic saving: every audit creates a report and evidence folder. Unlike the original auditor, this does not require a capture opt-in question. Record outputs under the user's working folder, outside the installed skill, in a new run directory that preserves earlier results. Announce the location and link saved results when complete. Exact folder naming and additional output formats remain open. The skill itself is still unimplemented; this decision records intended behavior.

Updated the checklist, README, and report's saved-location field. No audit files were generated by this design update.

### Locked decision: readable report, evidence, and JSON, 2026-11-29

Maksim selected report + evidence + JSON. Each audit will save `report.md`, `audit.json`, and supporting files in `evidence/`. JSON supports comparing companies and later workflows; outreach guidance remains excluded. Findings, opportunities, sources, scores, confidence, and scope must use consistent IDs and results across report and JSON. Exact schema and run-folder naming remain to be designed. No runtime capture was implemented by this documentation update.

Updated the checklist, README, and report's structured-data link. The next design choice is whether web research uses tools already available to the agent or dedicated bundled page-fetching tools.

### Locked decision: available web tools and mandatory pause on failure, 2026-11-29

Maksim selected the agent's available search and browser tools rather than a bundled web-fetching stack. He explicitly requires always flagging unavailable tools, technical issues, or blocks, then pausing and waiting for user feedback before proceeding. Do not silently retry, switch methods, skip the affected work, or continue the audit without that feedback. Explain the actual failure and affected work. This user-directed pause replaces automatic fallback or skip behavior; it does not concern ordinary local document editing.

Recorded the rule in the checklist and README, including setup guidance. No web research was attempted during this documentation update. Local helpers for capture or score calculations are a separate implementation choice.

### Locked decision: action-priority formula, 2026-11-29

Maksim approved adapting the original recommendation-ranking method: priority = benefit / (effort + cost rating + time rating). Benefit remains the 1–10 potential-business-benefit score; implementation ratings use 1–5, with higher meaning more demanding. Show people and prerequisites, order prerequisites before dependent actions, break ties using lower effort, and leave priority uncalculated when estimates lack support. Recommend only justified work without padding.

Created the concise `references/recommendation-rubric.md`, with a labelled illustrative calculation, and linked it from the checklist and README. Concrete implementation bands and cost inclusions remain to be agreed. This priority calculation is separate from the headline Opportunity Score. Local calculation helpers and runtime behavior are not yet implemented.

### Locked decision: setup-only cost rating, 2026-11-29

Maksim selected setup costs only as the default cost basis, unless the user asks otherwise. Include paid implementation; internal staff time is reflected in effort. Show recurring fees separately, outside the action-priority calculation. Updated the recommendation rubric. Concrete 1–5 bands remain open.

Maksim also suggested a mechanism to flag an apparently irrelevant or mistaken target, such as linkedin.com, and request confirmation before an expensive audit. Proposed next design: a short target-and-scope check, not a numerical suitability score. Ambiguous platform, directory, or profile targets need clarification; a platform can still be the intended business when explicitly confirmed. This proposal has not yet been locked.

### Clarification: exclude recurring fees entirely by default, 2026-11-29

Maksim clarified that recurring fees should be excluded from the default analysis completely, not merely shown outside the priority calculation. Include them only if the audit user asks otherwise. Updated the recommendation rubric, README, and report estimate field. This supersedes the earlier instruction to show recurring fees separately. Setup cost remains the default cost basis, including paid implementation; internal staff time is effort.

### Locked decision: target and scope check, 2026-11-29

Maksim approved a short target check before research, without another numerical suitability score. A clear business and supported goal proceed to intake. If a platform, directory, company profile, or mismatched URL leaves the intended target unclear, explain and ask for clarification, then wait. A confirmed platform business remains a valid target. For out-of-scope work, explain the boundary and request a supported goal. A generic linkedin.com URL should prompt clarification of LinkedIn itself versus another business found there.

Added this to the checklist's intake and README. Existing-context answers should be reused. Trimmed repetitive checklist wording to keep the document close to the reference length.

### Locked decision: configurable defaults and AUD currency, 2026-11-29

Maksim approved the proposed 1–5 implementation bands and requested a JSON config to make the skill customizable. AUD is the default currency because Automatify is Australian; the skill remains public and currency can be changed. Created `config.json` with currency, default depth, depth question ranges and source ceilings, headline contributor count, and three implementation-rating arrays.

Approved ceilings by rating: total hands-on hours 2, 8, 24, 80, then unbounded; one-off setup costs 0, 500, 2500, 10000, then unbounded; elapsed calendar days 1, 7, 30, 90, then unbounded. The cost ceilings now mean AUD, not converted USD values. Choose the first ceiling covering an estimate. JSON null is used only for each final unbounded threshold; unavailable estimates remain unknown and unscored.

Updated the audit checklist, recommendation rubric, question-library intake, and README to read configuration rather than treating printed defaults as fixed runtime values. Explicit audit-user requests override tunable settings for that run without rewriting the file; record effective settings with the audit. Required evidence, target confirmation, and web-tool failure pauses are not configurable switches. The future SKILL.md must load this config before intake. A main skill entrypoint and runtime config loader do not exist yet; this change adds data and guidance, not a runnable audit.

Verification: parsed the saved JSON and checked configured defaults, depth ranges, positive headline count, ordered five-level thresholds, and boundary cases for all three implementation ratings. Relative document links resolve and all 32 question rows remain. This validates the configuration data and its documented rating interpretation, not a runtime loader or completed skill.

### First implementation plan, 2026-11-29

Maksim asked to continue after approving configuration. Read the plan and skill templates in `/Users/maksim/repos/skills-best-practices/skill/assets/`. Created a concise `SKILL-PLAN.md` adapting their workflow, selective loading, explicit checkpoints, JSON artifacts, and validation guidance without reproducing the large technique catalogue.

The plan proposes a lean SKILL.md, saved-audit schema and short field reference, local capture/validation/calculation helpers, and focused verification. Web research stays with the agent's tools. Proposed run-folder naming is `./odoo-opportunity-audits/<company>-<date>/`, with a suffix for repeated runs. That naming, exact data schema, helper interfaces, and main skill remain design work; no runnable entrypoint or helper was added in this step. Updated the top of this log to reflect decisions already made rather than stale initial-discovery questions.

### Explicit scripts and programmatic verification plan, 2026-11-29

Maksim requested specific scripts in the implementation plan and greater use of code mode and programmatic utilities to reduce agent tokens and make checks reliable. Inspected the original auditor's scripts, including `init_capture.py`. Its scaffolding is reusable inspiration; business scoring and report rendering need dedicated utilities in the new skill. No tests directory exists in the original repository.

Expanded `SKILL-PLAN.md` with concrete proposed CLIs: init_audit.py, update_audit.py, calculate_audit.py, render_report.py, validate_audit.py, and verify_skill.py. A shared private support module avoids duplicated config and calculation logic. Use a standard JSON Schema validator for the data contract. Tests exercise actual CLIs in temporary working folders, including corrupt artifacts and cross-directory execution.

The plan now explicitly uses batch updates, compact JSON summaries, programmatic tables and calculations, dependency checks, and source/evidence validation. Browser scripting can extract structured evidence when supported, while all required web-tool failure pauses remain intact. Business judgments and source truth still require agent assessment. These are proposed interfaces and verification duties; no scripts were implemented in this planning revision.

### First implementation and local verification, 2026-11-29

Implemented the planned entrypoint, saved-audit schema, six CLIs, capture guide, and a shared local data module. The only added dependency is a standard JSON Schema validator; capture, calculations, and rendering otherwise use Python's standard library. Created one focused end-to-end test file with synthetic records, following the requested Ponytail approach. No dedicated web-fetching stack was added.

Seven initial CLI tests pass, covering unknown and existing-Odoo workflows, configuration snapshots and repeated runs, rating boundaries, headline averaging and confidence, dependencies and cycles, corrupt references/reports, mandatory pauses and feedback, and source ceilings. `verify_skill.py` also checks metadata, schema, and relative links. The report is rendered from the same data used for calculations and final validation detects stale scores or report edits.

The independent trial subagent has been asked to use the skill from a fresh working folder and report improvements to the skill itself. The user explicitly clarified that feedback should concern the skill, not recommendations for the audited business. Trial feedback is pending; WIP status remains prominent.

### Independent trial, improvements, and final verification, 2026-11-29

The independent subagent completed a fresh Focused public-site trial in about 7½ minutes, without a web-tool failure. It captured four questions, ten sources, ten evidence files, three findings, three hypotheses, three opportunities (one unscored), and three recommendations. It inspected the actual report and evidence, confirmed agreement of scores and priorities, and reported improvements to the skill itself.

Fixed source-accounting guidance, scope replacement while preserving history, minimum-question early-stop explanations, the definition of alternatives, empty prerequisite display, linked evidence and claim references, duplicate source logs, stale documentation, template ownership, grammar, list formatting, and displayed website arithmetic. The independent local follow-up verified the minimum-question correction and all 82 internal links and 13 local targets. No further score or local-link error was found. The report remains detailed; further brevity is an improvement opportunity, not a scoring failure.

Final local verification passes 13 tests plus config, schema, metadata, and relative-link checks. The original best-practices metadata validator also passed. Regression checks include preserving literal template-like website evidence, respecting edited layout headings, refusing missing report blocks, unknown estimates, evidence-path escapes, and stale reports. The archived real trial was recalculated, rendered, and passed final validation with the current scripts. Live tool-failure behavior was not encountered; synthetic tests cover pause and feedback transitions.

Artifacts are archived in ignored `.local/trials/2026-11-29-first-use/`: original feedback, follow-up feedback, summary, before-fix files, latest report, JSON, and evidence. No company screenshots or trial evidence are included in the public commit. Ponytail was requested by Maksim, located at `/Users/maksim/repos/ponytail/skills/ponytail/SKILL.md`, read, and applied in full mode. Local utilities use the standard library apart from the established JSON Schema validator.

### Cold-reader report feedback applied to the skill, 2026-11-29

Maksim reviewed the NF report through the website-health section and identified hidden context in its introduction, confidence, depth label, summary, first action, opportunity explanations, and benefit descriptions. He requested learning from the original sample and writing rules and applying the same corrections throughout the report. He clarified that consistent skill behavior, not a one-off rewritten report, is the main goal.

Updated the template, renderer, schema, capture guide, main workflow, and writing rules. Reports now begin by explaining their purpose and actual source types. Scored opportunities must identify a deliberate confidence finding, investigation question IDs, affected area, actor/task, current steps, and practical benefit. Optional examples are labelled as illustrations. Opening metadata is a list with actual checks and sources. Perspectives and tasks appear for every opportunity. Missing website assessments and unavailable numerical priorities are described honestly. The useful How-to-read block is preserved. A cold-reader read-through is now part of the skill workflow before final validation.

Revised the NF text in audit.json, then regenerated the whole report; it was not hand-edited separately. Preserved before-review artifacts. Existing evidence and all numerical results are unchanged. Corrected editable deferred prose while retaining generated question-history entries. The writing rules are 448 words versus the original's 482; capture guidance is 487 words versus the original's 579, using CLI-generated records rather than more prose.

An independent subagent used the revised skill on fictional maintenance-business records to test generalization beyond NF. Its review found two renderer assumptions, both fixed in code: falsely claiming website research for supplied-record work, and falsely claiming numerical ranking when all priorities were unknown. It also prompted actual-source scope descriptions, deliberate confidence-finding selection, simpler source labels, and omission of empty website grids. The local follow-up judged the new report understandable, with no unexpected scoring or evidence changes.

Final verification: 16 tests pass, both archived reports pass final validation, and their internal/local links resolve. The NF derived results match before-review values exactly. Trial feedback and reports are archived in ignored `.local/trials/2026-11-29-readability-aster/`; the change summary is `.local/trials/2026-11-29-first-use/cold-reader-skill-review.md`. No new web research was needed.
