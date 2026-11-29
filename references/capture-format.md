# Saving audit data

Use the prepared Python interpreter. [audit.schema.json](../assets/audit.schema.json) defines fields; generate them instead of retyping:

```bash
python3 <skill-dir>/scripts/update_audit.py --template opportunities > patch.json
python3 <skill-dir>/scripts/update_audit.py <run> --input patch.json
```

Replace blank fields with actual observations and judgments. Existing records accept partial updates by ID; omitted records remain. Rejected batches leave saved data unchanged.

| Collection | What to record |
| --- | --- |
| `questions` | Q01–Q32, perspective, task, selection reason, result or stop reason. |
| `sources` | S1…, actual title, URL, reading method, dates, result, saved evidence, and any failure. |
| `findings` | G1…, specific observation, affected task, limitations, severity, source IDs. |
| `hypotheses` | H1…, possible explanation, source IDs, competing explanations, next check. |
| `opportunities` | O1…, linked questions/findings, affected process, practical benefit, confidence, and uncertainty. |
| `website` | W1–W5 already exist. Update tested tasks, evidence, result, and limits. |
| `recommendations` | R1…, concrete action, linked findings, options, estimates, people, prerequisites, success measure. |

## Meaning and evidence

Sources use methods `search`, `browser`, or `provided` and statuses `planned`, `read`, `partial`, `unread`, or `skipped`. Use the actual access date; unknown publication date is null. One query, page opening, or supplied document uses one slot. Unvisited search results add none. Scrolling, screenshots, and measurements on the same open page stay within that attempt. Reopening uses a new ID. Resolve a planned record once; preserve completed attempts. Skipped reads consume no slot.

Evidence paths must name existing files inside `evidence/`. Findings use `observed`, `reported`, or `unknown`; severity is `low`, `medium`, `high`, or `critical`. Website results are `no_issue`, `limited`, `failed`, `unknown`, or `not_applicable`.

Each opportunity needs `question_ids` linking its investigation perspectives, `affected_area` naming the page or process, `task`, `current_steps`, and `benefit_reason`. Describe the person, observation, and useful change without relying on IDs. For scored opportunities, `confidence_finding_id` selects the relevant issue from `finding_ids`, not merely the first context record. `confidence_reason` explains remaining uncertainty or verification of benefit. Optional `benefit_example` is a labelled illustration, never invented evidence. `alternatives` means competing explanations; fixes belong in recommendation `options`. Distinct scored opportunities need distinct `root_cause` keys.

Confidence is `high`, `medium`, or `low`. Low-confidence ideas remain unscored. Use null for unknown scores and estimates. Recommendation `estimates` contains `effort_hours`, `setup_cost` in the saved currency, and `elapsed_days`. State estimate assumptions. Dependencies are recommendation IDs.

## Scope changes and pauses

Replace a question with `"defer_questions": [{"id": "Q04", "reason": "Why scope changed"}]` alongside new questions. History and source usage remain. Below the minimum question count, explain early stopping in `narrative.scope_reason`.

For a tool failure, record an unread source with `failure` set to `unavailable`, `technical`, or `blocked`, and `user_feedback` null. Pause and ask the user. After their reply, apply only:

```json
{"user_feedback": {"S1": "Actual reply and agreed next step"}}
```

Updates invalidate derived results. Calculate, render, then validate. The run's config stays frozen; changed limits or currency need a new run. Validation checks consistency, not the truth or readability of claims.
