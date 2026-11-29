# Audit checklist and scoring

WIP, 29 November 2026. Research time and cost limits remain open. Read [config.json](../config.json) at startup for currency, depth limits, rating thresholds, and headline count. Apply explicit user overrides for this run and record effective settings in `audit.json`. If config is missing or invalid, explain and pause.

## A. Establish the outcome and announce the route

Confirm company, website, and desired outcome, reusing supplied context. If a platform, directory, profile, or mismatched URL leaves the target unclear, ask and wait. A confirmed platform business can be audited. For out-of-scope work, explain the boundary and request a supported goal. Then ask for depth using configured limits. Shipped defaults:

- Quick scan: 1–2 questions; up to 5 pages or sources.
- Focused audit (default): 3–5 questions; up to 10 pages or sources.
- Broader audit: 6–8 questions; up to 20 pages or sources.

Announce outcome, depth, and whether the default was applied before research. Keep unanswered decisions open. Record Odoo use, non-use, or unknown with dated evidence.

Use available search and browser tools. Dedicated page-reading tools are not required. If either is unavailable, fails technically, or is blocked, explain the issue and pause. Wait for user feedback before continuing, retrying, switching methods, or skipping.

## B. Select and bound the investigation

Select [pattern questions](../audit-pattern-questions.md) by context, evidence, value, and budget. Record IDs, perspectives, tasks, and selection reasons.

Replace lower-value checks as evidence develops. Stop with sufficient evidence, little research value, or exhausted budget. Report deferred areas and sources used; count company pages, reviews, documents, and vendor documentation. Access failures require the pause above.

## C. Record evidence and uncertainty

Record each observation's source, date, relevant conditions, and screenshots, quotes, or measurements. Use stable IDs for findings (G01), hypotheses (H01), and opportunities (O01).

| Status | Treatment |
| --- | --- |
| Observed | State exactly what was inspected and established. |
| Reported | Attribute the claim. Check date, business identity, repetition, and corroboration. |
| Hypothesis | Give supporting clues, alternative explanations, and a confirming question. |
| Unknown | Explain missing evidence or access. Do not treat as success, failure, or zero opportunity. |

Unread pages and hidden features remain unknown. Public appearance does not establish internal processes or absent IT support. Reviews report experiences, not company-wide facts. Forms, orders, changes, and private access require authorisation.

## D. Website checks

Investigate only areas relevant to selected questions:

| Area | Question | Pattern references |
| --- | --- | --- |
| W1. Information | Can the buyer understand the offer, requirements, and next step? | Q01, Q02, Q05, Q08 |
| W2. Navigation | Can buyers find the promised item and return without losing their place? | Q09–Q11 |
| W3. Actions | Does the selected enquiry, registration, or buying step work? | Q02, Q03, Q06, Q16 |
| W4. Readability and access | Can customers read and operate it under tested conditions? | Q12–Q14, Q19 |
| W5. Reliability | Do tested pages load reliably and handle submitted information without a demonstrated fault? | Q18, Q20–Q22 |

Record tasks and conditions. Limited security or accessibility checks do not establish full safety or compliance. Appearance alone is not a defect.

## E. Operational opportunities and solutions

Explain each opportunity’s task, evidence, benefit, uncertainty, next check, and capabilities to preserve. Research documented technology limitations, then check whether company-specific evidence supports them.

Compare current-tool repairs or settings, connections between systems, relevant Odoo capabilities, and custom work where justified. Existing Odoo users may need configuration; other businesses need verified requirements before adoption. Software availability alone does not establish fit.

## F. Scores

### Opportunity Score

Score each distinct opportunity on supported potential business benefit. Effort, cost, and time affect action priority separately. Give confidence with a reason:

- **High:** current evidence supports the problem and likely scale of benefit.
- **Medium:** the problem is supported; benefit partly depends on unverified assumptions.
- **Low:** indirect clues leave key assumptions unverified. Keep these ideas as unscored hypotheses.

Average the highest-scoring distinct, supported opportunities up to the configured headline count (default three). Show contributing scores and count. Do not pad the set. If none qualify, report `Not scored`, not zero. Headline confidence is the lowest confidence among those contributors; unscored hypotheses do not affect it.

| Score | Potential benefit | Illustrative examples |
| --- | --- | --- |
| 1–3 | Small improvement to a limited task | Clarify an instruction that causes occasional customer questions. |
| 4–6 | Meaningful improvement to recurring work | Remove duplicate order entry that consumes several staff hours each week. |
| 7–8 | Substantial improvement to a core process | Correct stock updates that repeatedly cause accepted orders to be cancelled. Recover completed service work repeatedly missed from invoices because hours and expenses are recorded separately. |
| 9–10 | Exceptional benefit across major operations | Resolve a shared record mismatch causing widespread order, purchasing, and invoicing errors across departments. Connect customer orders, materials, and production plans to address widespread stoppages, emergency purchases, and late deliveries. |

Examples illustrate scale, not automatic scores. Justify the rating using frequency, people affected, and likely consequences. If benefit cannot be supported, report `Not scored`. Do not count symptoms of one cause separately or include website health in the average.

### Website health

Higher means fewer demonstrated website issues within the assessed scope.

- No issue found in completed checks: 2 points.
- Evidenced friction, task still works: 1 point.
- Evidenced failure of a necessary task: 0 points.
- Unknown: unscored. Genuinely inapplicable: excluded, with a reason.

Use the lowest supported result within each assessed W area. Unresolved necessary checks leave that area unknown. Assign each fault to one primary area; explain any separate effect before counting it elsewhere.

Score = `10 × earned points / (2 × assessed areas)`. Show assessed versus applicable areas, tasks, and unknowns. With none assessed, report `Not scored: insufficient evidence`. Partial results are provisional. Compare equivalent scopes only; never drop failed checks to improve a score. Website bands remain open.

## G. Recommend and report

Rank actions using [the recommendation rubric](recommendation-rubric.md). Show people, prerequisites, estimates, and assumptions. Use configured implementation bands.

Apply [the writing rules](report-writing-rules.md) and [report template](../assets/report-template.md). Save `report.md`, `audit.json`, and `evidence/` under the user’s working directory, outside the skill. Preserve earlier runs; announce the new folder and link results. Keep report and JSON consistent. Outreach guidance is excluded. Schema and folder naming remain open.
