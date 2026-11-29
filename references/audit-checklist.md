# Audit checklist and scoring

WIP, 29 November 2026. Workflow and score presentation reflect agreed decisions. Individual opportunity scoring, confidence rules, research budgets, and the website calculation below remain proposals or open decisions.

## A. Establish the outcome and announce the route

Identify the company and website. Ask for the desired outcome and audit depth, reusing answers supplied:

- Quick scan: 1–2 selected investigation questions.
- Focused audit: 3–5 questions. Apply this default if depth is unanswered.
- Broader audit: 6–8 questions, requiring more time and cost.

The counts refer to investigations, not questions asked of the user. Announce the outcome, depth, and whether the user selected it or the default was applied before research. Other unanswered questions remain open. Establish Odoo use as confirmed, confirmed non-use, or unknown, with dated evidence.

## B. Select and bound the investigation

Use [the pattern questions](../audit-pattern-questions.md) as a menu. Select relevant questions using business context, available evidence, likely value, and research budget. Record question IDs, perspectives, tasks, and why they matter.

Adapt as evidence develops. Replace or defer lower-value checks rather than expanding indefinitely. Stop when evidence supports a bounded conclusion, further research adds little, access is unavailable, or the budget is reached. Report important areas deferred. Numerical time, page, and cost limits remain `[placeholder]`.

## C. Record evidence and uncertainty

Record each observation's source, date, relevant conditions, and screenshots, quotes, or measurements. Use stable IDs for findings (G01), hypotheses (H01), and opportunities (O01).

| Status | Treatment |
| --- | --- |
| Observed | State exactly what was inspected and established. |
| Reported | Attribute the claim. Check date, business identity, repetition, and corroboration. |
| Hypothesis | Give supporting clues, alternative explanations, and a confirming question. |
| Unknown | Explain missing evidence or access. Do not treat as success, failure, or zero opportunity. |

Unread pages and hidden account features remain unknown. Public appearance does not establish internal processes, missing IT support, or current software connections. A review is a reported experience, not proof of a company-wide failure. Do not submit forms, place orders, change records, or inspect private systems without authorisation.

## D. Website checks

Investigate only areas relevant to selected questions:

| Area | Question | Pattern references |
| --- | --- | --- |
| W1. Information | Can the buyer understand the offer, requirements, and next step? | Q01, Q02, Q05, Q08 |
| W2. Navigation | Can buyers find the promised item and return without losing their place? | Q09–Q11 |
| W3. Actions | Does the selected enquiry, registration, or buying step work? | Q02, Q03, Q06, Q16 |
| W4. Readability and access | Can customers read and operate it under tested conditions? | Q12–Q14, Q19 |
| W5. Reliability | Do tested pages load reliably and handle submitted information without a demonstrated fault? | Q18, Q20–Q22 |

Record actual tasks and conditions. Limited security or accessibility checks do not establish full compliance or safety. A technology name or dated appearance is not a defect.

## E. Operational opportunities and solutions

Use selected patterns to investigate responsibility, repeated data entry, commercial rules, service delivery, and problem resolution. A perspective can reveal several opportunities or none; it does not require its own score.

For each distinct opportunity, explain the affected task, evidence, possible benefit, uncertainty, and next check. Identify useful existing capabilities to preserve. Research current documentation for detected technologies and relevant limitations, then test whether company-specific clues support them.

Compare current-tool repairs or settings, connections between systems, relevant Odoo capabilities, and custom work where justified. Existing Odoo users may need configuration rather than replacement. Other businesses need verified requirements before an adoption recommendation. Software availability alone does not establish need or fit.

## F. Scores

### Opportunity Score: benefit and aggregation agreed, scoring anchors open

Score each distinct opportunity on potential business benefit supported by evidence. Effort, cost, and time affect action priority separately; easier work does not receive extra benefit points. Show confidence and its reason separately. Lead with one overall Opportunity Score summarizing the strongest opportunities.

Average the three highest-scoring distinct, supported opportunities. If only one or two are scored, average those; do not pad the set. Show the contributing scores and count, for example `7/10, based on 3 opportunities` from 8, 7, and 6. If none can be scored, report `Not scored` rather than zero.

Do not count symptoms of one cause as separate benefits. Keep website health outside the average. Benefit scoring anchors remain open, so actual opportunity scores remain `Not scored: scoring method not yet agreed` until those criteria are approved. Numerical design examples must be labelled illustrative.

### Website health: proposed method, not approved

Higher means fewer demonstrated website issues within the assessed scope.

- No issue found in completed checks: 2 points.
- Evidenced friction, task still works: 1 point.
- Evidenced failure of a necessary task: 0 points.
- Unknown: unscored. Genuinely inapplicable: excluded, with a reason.

Use the lowest supported result within each assessed W area. Unresolved necessary checks leave that area unknown. Assign each fault to one primary area; explain any separate effect before counting it elsewhere.

Proposed score = `10 × earned points / (2 × assessed areas)`. Report assessed versus applicable areas, tested tasks, and unknowns. If none can be assessed, use `Not scored: insufficient evidence`. Mark partial results provisional. Do not compare differing scopes as equivalent or drop a failed check to improve the score. No score bands are approved.

## G. Recommend and report

Rank concrete actions linked to findings or explicitly conditional hypotheses. Explain likely benefit, effort, cost, time, people, prerequisites, and estimate assumptions. Explain ranking ties and dependencies. Detailed ranking rules remain `[placeholder]`. Surface urgent findings regardless of the headline score.

Read [the writing rules](report-writing-rules.md) and fill [the report template](../assets/report-template.md). Present the headline result first, then supporting detail. Include explored perspectives, source and access coverage, material unknowns, and unanswered questions. Outreach guidance is out of scope. Capture behavior, final packaging, and runtime tools remain undecided; claim only work actually done.
