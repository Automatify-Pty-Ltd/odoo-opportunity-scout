# Audit checklist and scoring

Status: proposed design, 29 November 2026. This is a draft for review, not an implemented skill.

The report leads with one overall **Opportunity Score**: higher means stronger evidence of worthwhile improvements. Supporting scores belong to distinct opportunities, not every perspective. Confidence is shown separately. Website health remains a secondary score, with higher meaning fewer demonstrated website issues. These scores are not combined. Opportunity scoring and aggregation formulas remain undecided; website point rules below are proposals.

This checklist adapts Digital Home Auditor's evidence requirements, transparent score breakdown, and numbered gaps. It replaces that skill's conversion criteria with website and operational checks. It also accounts for selective research and limited access to internal systems.

## A. Establish the outcome and announce the route

1. Identify the company and website. Reuse context already supplied.
2. Ask for the desired outcome and depth before the main workflow. Offer Quick scan with 1–2 selected investigation questions, Focused audit with 3–5, or Broader audit with 6–8. These counts refer to questions from the pattern table, not questions asked of the user.
3. If depth is unanswered, apply Focused audit. This fallback answers only the depth question. Required inputs and other open questions remain unresolved.
4. Announce the outcome, depth, and whether the user selected it or the default was applied before proceeding.
5. Establish what is known about Odoo use. Record current use, non-use, or unknown, with the supporting source and date. An old case study does not establish current use.

Example route announcement:

> I'll investigate website problems and possible operational improvements using a Focused audit of 3–5 questions. I'm applying the default depth because none was specified. Current Odoo use is unknown.

## B. Select a small investigation

Use [the pattern questions](../audit-pattern-questions.md) as a menu. Do not work through all rows or all scoring areas.

1. Use the outcome, business model, existing clues, and available access to select the most useful questions.
2. Record the selected question IDs, the buyer or staff task to examine, and what successful completion would look like. Base that expectation on this business's needs, not a preferred software product.
3. Connect each selected question to relevant website checks in section D or operational investigations in section E. One investigation may supply evidence for both scores, but each score needs its own supported conclusion.
4. Record the initial scope before detailed testing. Change it when new evidence warrants a better question. Explain the change and defer lower-priority work rather than expanding without limit.
5. Stop when evidence supports a bounded conclusion, further research is unlikely to change it, access is unavailable, or the research budget is reached. Record unresolved questions.

Time, page, and research-cost limits remain `[placeholder]`. The depth counts do not permit unlimited work on one question.

## C. Record evidence and distinguish issues from hypotheses

For each check, record the question ID, scoring area, task, source URL or supplied document, inspection date, observed result, and limitations. Include screenshots, exact text, measurements, or reproduction steps where relevant.

Use these evidence labels:

| Label | Meaning | Effect on scoring |
| --- | --- | --- |
| Observed | The agent directly inspected the behavior, content, or authorised records. | Can support a scored result within the inspected scope. |
| Reported | A customer, company, employee, or other source describes a problem or capability. | Supports investigation. Score only when current, specific evidence establishes the criterion; explain verification. |
| Hypothesis | An explanation or possible gap that still needs checking. | Can support a conditional opportunity only when company-specific evidence justifies investigation. Show uncertainty; do not treat the explanation or benefit as proven. Does not deduct website points. |
| Unknown | The necessary evidence or access is unavailable, conflicting, or insufficient. | Does not earn or lose points. Show separately. |

A page that cannot be read is unknown. A feature hidden behind login is unknown unless relevant evidence establishes its behavior. A missing feature is an issue only when it is needed for the task being assessed and its absence is actually established.

Check public reports for dates, the correct business, independent incidents, company responses, and alternative explanations. A single review is a reported experience, not proof of a company-wide system failure.

Do not submit applications, place orders, change records, or inspect private systems without authorisation. Record where a public journey stops. Do not award a successful end-to-end result for steps that were not tested.

## D. Website health checks

Select applicable checks from these areas. The examples guide selection; they are not additional mandatory tasks.

| Area | Question to assess | Examples of evidence to inspect | Related pattern questions |
| --- | --- | --- | --- |
| W1. Clear and sufficient information | Can the intended customer understand the offer, requirements, terms, and next step for the selected task? | Relevant product or service details, form instructions, linked policies, and consistent wording. | Q01, Q02, Q05, Q08 |
| W2. Finding and navigating | Can the customer reach the promised item or information and return without losing their place? | A sampled search, category, promotion link, product address, and browser navigation. | Q09, Q10, Q11 |
| W3. Completing an action | Can the customer complete the selected enquiry, booking, registration, or buying step? | Required fields, validation, controls, and confirmation, to the extent authorised and observable. | Q02, Q03, Q06, Q16 |
| W4. Readability and access | Can the customer read and operate the selected pages in the tested conditions? | Relevant screen widths, image overlap, phone controls, keyboard use, enlarged text, and error guidance. | Q12, Q13, Q14, Q19 |
| W5. Reliability and public information handling | Do the selected pages work reliably and avoid demonstrated problems in how submitted information is handled? | Repeated loading observations, failed requests, connection protection, and publicly visible form behavior. | Q18, Q20, Q21, Q22 |

A small sample of connection or form checks does not establish that a site is secure. Report the specific checks and limits. A dated visual style, WordPress, Divi, or an `.asp` address does not lose points by itself.

## E. Operational investigations that can reveal opportunities

Use these areas to identify distinct, worthwhile improvements supported by the selected investigation. They are research perspectives, not five mandatory scores or proof of overall operational health. A perspective can reveal several opportunities or none. Explain likely benefit, supporting evidence, relevant current-tool and Odoo options, and confidence separately.

| Area | Question to assess | Examples of evidence to inspect | Related pattern questions |
| --- | --- | --- | --- |
| O1. Requests and responsibility | Does the selected request reach an accountable person and move through the required steps without an evidenced breakdown? | A documented process, assignment records, status history, or an authorised demonstration. | Q03, Q06, Q23 |
| O2. Records and information transfer | Is information needed for the selected task accurate and transferred without evidenced avoidable repetition or missing updates? | Comparable dated records, visible inconsistencies, documented manual work, or an authorised transfer test. | Q04, Q07 |
| O3. Commercial rules and administration | Are the agreed pricing, eligibility, approval, or payment rules applied consistently in the assessed process? | Current rules compared with relevant quotes, invoices, approval records, or authorised account behavior. | Q02, Q03, Q05 |
| O4. Delivering the promised service | Does the selected delivery or service process meet its stated commitments and handle delays? | Promised times compared with dated fulfilment records, exception handling, or a verified current process account. | Q15, Q27 |
| O5. Resolving problems | Are the selected customer problems recorded, assigned, tracked, and resolved through a clear process? | Support or returns records, ownership, customer updates, and evidence of resolution. | Q16, Q26 |

Assess these areas for both Odoo and other systems. Do not deduct points because a business uses another platform or lacks a particular Odoo app. Check whether its actual process meets the relevant need.

Overlapping public forms can establish repeated entry by a customer if the journey demonstrates it. They do not establish that staff copy information between systems. Conflicting website prices can establish a website problem while the internal pricing process remains unknown. Keep those conclusions separate.

When internal work cannot be established from public evidence, report hypotheses and follow-up questions. Do not turn missing visibility into a diagnosis of poor operations. An opportunity may remain unscored when the evidence or agreed method is insufficient.

## F. Investigate technology and improvement hypotheses

Use Q17–Q24 and Q27–Q31 when selected or directly relevant to a finding. These are explanations and solution research, not extra scoring requirements.

1. Identify which tools run the relevant website, store, forms, and business process. Separate observed software markers from assumptions about versions or connections.
2. Research relevant, current vendor documentation and known limitations. Check which company-specific observations support or contradict each possible explanation.
3. Record the hypothesis, evidence, alternative explanation, and the next check that could confirm or reject it.
4. Compare correcting content or settings, improving the current tool, connecting systems, and relevant Odoo capabilities. Preserve useful existing functionality.
5. For an existing Odoo user, investigate whether existing features, settings, or connections meet the need. For another business, establish the requirement before proposing Odoo adoption.

Technology preferences, growth announcements, and competitor features can suggest research. They are not scored defects on their own. A documented Odoo capability can inform the solution comparison. Its existence alone does not establish company need, benefit, or a high opportunity score.

## G. Score distinct opportunities and keep website health separate

### Opportunity Score: agreed structure, formula still open

1. Identify distinct improvement opportunities and give each an ID such as O01. Link each to observations, attributed reports, or explicitly conditional hypotheses. Explain expected benefit, supporting evidence, and relevant solutions. Show confidence and its reason separately.
2. Produce one overall Opportunity Score for the assessed scope, supported by individual opportunity scores. A higher score means stronger evidence of worthwhile improvements. Do not assign a score to each perspective or question by default.
3. Do not count several symptoms of the same underlying problem as separate benefits. More findings must not automatically increase the score. Keep website health out of the aggregation. Surface urgent findings regardless of the headline number.
4. Record the rubric, inputs, weights, and aggregation calculation so the number can be reviewed. Opportunity score criteria, formula, aggregation, bands, and confidence rules remain `[placeholder]`.
5. Until that method is agreed, report `Not scored: scoring method not yet agreed`. Design examples may show numbers only when prominently labelled illustrative. Unknowns are not zero opportunity, and a low score is not proof of healthy operations.

### Website health: proposed calculation

The following calculation applies only to website health. It does not calculate opportunity value, an overall Opportunity Score, or operational health. It remains a proposal awaiting approval.

### Assign a result to each assessed area

Apply these proposed rules to W1–W5 only. Each website area has a maximum of 2 points.

| Result | Points | Rule |
| --- | --- | --- |
| No issue found | 2 | The selected checks in this area were completed with sufficient evidence, and no relevant issue was found within that stated scope. |
| Limited | 1 | An evidenced weakness creates friction or extra work, but the assessed task can still be completed. Describe the obstacle. |
| Failed | 0 | An evidenced problem prevents the assessed task from meeting a necessary requirement, or demonstrates an incorrect result. |
| Unknown | Unscored | The area was not examined, access was insufficient, or the evidence does not support a result. Record the reason. |
| Not applicable | Excluded | The area genuinely does not apply to this business and outcome. Explain why. Lack of access does not make an area inapplicable. |

When several selected checks belong to one area, use the lowest evidenced result for that area. If evidence is insufficient for a selected check, retain the supported findings but mark the area's overall result unknown. Do not average away a blocked task or assume an untested step works.

Assign each website issue to one primary website scoring area. Explain any genuinely separate effect that justifies scoring it in another area. Repeated screenshots of one fault do not create additional point losses. Keep every distinct finding in the gap list even when the area's points cannot fall further.

### Compute the number and show its coverage

For website health only:

```text
assessed areas = areas with a result of No issue found, Limited, or Failed
available points = 2 × number of assessed areas
score = 10 × earned points / available points
coverage = assessed areas / applicable areas
```

Applicable areas include unknown areas and exclude areas explicitly marked not applicable. Record coverage as counts, such as `2 of 5 areas assessed`, alongside the selected tasks and question IDs. The count describes areas reached, not exhaustive testing within them.

- If no areas can be assessed, report `Not scored: insufficient evidence`. Do not report zero or ten.
- If all five areas are assessed, the score is the direct sum of their points, out of 10.
- For a partial audit, convert the earned points to a score out of 10 using the formula. Always label it `sampled scope`.
- Round only the displayed score to one decimal place. Use the unrounded score to select the band.
- Mark a score provisional if an applicable area is unknown or material evidence remains unresolved. Explain what would establish a firmer result.
- Do not remove a failed check from scope to improve the number. Retain discovered issues and disclose any changes in scope.
- Do not compare scores from different scopes as though they were equivalent. For a later audit, repeat the earlier checks before claiming improvement.

### Proposed score bands

| Unrounded score | Label, always qualified by assessed scope |
| --- | --- |
| Below 4 | Major issues in assessed work |
| 4 to below 8 | Improvements needed in assessed work |
| 8 to 10 | Few or no issues found in assessed work |

A high score means fewer or less serious evidenced issues in the assessed work. It is not a count of every issue or proof that the whole business is healthy. Report issue counts and severity alongside it. Always surface a critical finding even when the average score is high.

### Worked examples

**All five website areas assessed:** W1 Limited = 1, W2 No issue found = 2, W3 Failed = 0, W4 Limited = 1, W5 No issue found = 2. Total = **6/10**, improvements needed in assessed work. Show the tasks and evidence behind all five results.

**Partial website audit:** W1 Limited = 1, W2 No issue found = 2, W3 Unknown, W4 Limited = 1, W5 Unknown. Earned points = 4 of 6 available. Score = **6.7/10, sampled scope, provisional**, with 3 of 5 areas assessed. The other two areas neither earn nor lose points.

**Public operational clues only:** Separate tools and overlapping forms suggest possible disconnected records, but no evidence establishes how staff transfer data. Report the conditional opportunity, its evidence limits, and the next question. Do not claim an internal failure. Until an opportunity scoring method is agreed, show **Opportunity Score: not scored**.

## H. Number the gaps and connect recommendations

Give each evidenced gap an ID such as G01. Include the selected question, affected task, scoring area, evidence, observed effect, severity, and what remains unknown.

Use these severity labels:

- `critical`: a necessary customer or operational task is blocked, or a directly demonstrated information-handling problem requires urgent attention.
- `high`: a major obstacle, incorrect result, or repeated failure has substantial evidenced consequences.
- `medium`: a task works but creates avoidable confusion, delay, or extra work.
- `low`: a minor defect with limited demonstrated effect.

Severity guides explanation and recommendation priority. It is not an extra website-point deduction or a substitute for opportunity value.

Number hypotheses separately, such as H01. Do not count them as established gaps or lost points. Link each hypothesis to its supporting observations and the follow-up that could resolve it.

Every recommendation must cite its gap IDs. A conditional improvement idea may cite a hypothesis, but must state what needs confirming before implementation is justified. Compare alternatives by likely benefit, effort, cost, time, people, and dependencies. The detailed ranking formula remains `[placeholder]`.

## I. Present the result for a reader with no prior context

Read [the report writing rules](report-writing-rules.md), then fill [the report template](../assets/report-template.md). Lead with one overall Opportunity Score, confidence, the main reason, the next action, and audit depth and scope. Explain what the business does and who it serves. Use `Not scored` where evidence or the agreed method is insufficient.

Reveal the support in this order:

1. Supporting scores for distinct opportunities, aggregation reasoning, and material unknowns.
2. Evidence, possible benefits, alternative explanations, and follow-up questions for each opportunity.
3. Website health and its separate score breakdown, tested scope, and website findings.
4. Perspectives explored, selected questions, methods actually used, attempted sources, failed reads, and important areas deferred.
5. Numbered findings and hypotheses, with stable evidence references.
6. Ranked recommendations and suitable Odoo and current-tool options, linked to findings and estimated effort, cost, time, people, and dependencies.
7. Questions answered, unresolved questions, sources, and any supporting files actually saved.

Keep the opening concise. Keep outreach guidance out of the report. Exact scoring methods, numerical research budgets, capture behavior, and final output packaging remain `[placeholder]`.
