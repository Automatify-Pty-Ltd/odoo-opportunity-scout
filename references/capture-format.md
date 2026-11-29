# Saving audit data

Read when creating or updating an audit. Commands below use the prepared Python interpreter and scripts from the installed skill directory. Paths returned by `init_audit.py` are absolute. The contract is [audit.schema.json](../assets/audit.schema.json).

## Record updates

Keep `audit.json` as the shared source for calculations and the report. Write a small patch file, then run `update_audit.py <run> --input patch.json`. Collections merge by stable ID; omitted records are preserved. Generate a new record with `update_audit.py --template opportunities > patch.json` (or another collection), then fill the blank fields with evidence. Every new record must include its schema fields. Existing records accept partial field updates. A rejected batch leaves the saved audit unchanged.

| Collection | Record fields |
| --- | --- |
| `questions` | `id` (Q01–Q32), `perspective`, `task`, `reason`, `result`. |
| `sources` | `id` (S1…), `title`, `url`, `method`, `status`, `accessed`, `published`, `note`, `evidence_files`, `failure`, `user_feedback`. |
| `findings` | `id` (G1…), `status`, `summary`, `effect`, `limitations`, `severity`, `source_ids`. |
| `hypotheses` | `id` (H1…), `summary`, `source_ids`, `alternatives`, `next_check`. |
| `opportunities` | `id` (O1…), `summary`, `root_cause`, `task`, `current_steps`, `works`, `finding_ids`, `hypothesis_ids`, `source_ids`, `benefit_score`, `benefit_reason`, `confidence`, `confidence_reason`, `alternatives`, `next_check`. |
| `website` | `id` (W1–W5), `result`, `tasks`, `source_ids`, `finding_ids`, `note`. Initial unknown records already exist. |
| `recommendations` | `id` (R1…), `title`, `why`, `opportunity_id`, `finding_ids`, `hypothesis_ids`, `source_ids`, `benefit_score`, `confidence`, `estimates`, `estimate_basis`, `resources`, `dependencies`, `options`, `success_measure`. |

Source methods are `search`, `browser`, or `provided`; statuses are `planned`, `read`, `partial`, `unread`, or `skipped`. Use the actual access date. Published date may be null. Source attempts are preserved; resolve a planned record once, and give a retry a new ID. One search query, page opening, or supplied document uses one slot. Search results are not additional read pages until opened. Scrolling, screenshots, and measurements on the same open page stay within that attempt; reopening or retrying uses a new ID and slot. Skipped reads consume no slot. Do not exceed the ceiling.

Evidence paths must name actual files inside `evidence/`. References use IDs, not repeated copies of whole records. Use the same `root_cause` for the same underlying issue; do not score it as multiple opportunities.

Findings use `observed`, `reported`, or `unknown`. Severity is `low`, `medium`, `high`, or `critical`. Website results are `no_issue`, `limited`, `failed`, `unknown`, or `not_applicable`; give reasons and tasks. Confidence is `high`, `medium`, or `low`; low-confidence hypotheses remain unscored. Use null for unknown scores and estimates, never zero as a substitute.

`estimates` contains `effort_hours`, `setup_cost`, and `elapsed_days`. Express cost in the snapshot currency and state the estimate basis. Prerequisites are recommendation IDs. Explain each option, including current-tool and Odoo alternatives where relevant; cite vendor-document sources. Benefits of preparatory actions may be lower than their parent opportunity. `alternatives` means competing explanations of the observation, not possible fixes; fixes belong in recommendation `options`.

## Minimal source patch

```json
{
  "sources": [{
    "id": "S1", "title": "Homepage", "url": "https://example.com/",
    "method": "browser", "status": "read", "accessed": "2026-11-29",
    "published": null, "note": "Public homepage inspected.",
    "evidence_files": ["evidence/home.md"], "failure": null,
    "user_feedback": null
  }]
}
```

Save `evidence/home.md` before applying this patch. Do not copy the example as an observation; replace it with actual evidence.

To replace a selected question, include `"defer_questions": [{"id": "Q04", "reason": "Why the scope changed"}]` with new question records in the same patch. The old question and reason remain in deferred history; its sources still consume allowance. There is no command to erase research history.

## Pauses and completion

A failure is `unavailable`, `technical`, or `blocked`. Record the actual issue as an unread source with no fabricated user feedback. The audit becomes paused. Ask the user and wait. After a reply, apply only:

```json
{"user_feedback": {"S1": "Actual user reply and agreed next step"}}
```

Unanswered failures remain paused. An alternative or retry is allowed only after user feedback. Resuming does not make the failed source readable.

Update `subject.company` or `subject.outcome` when clarified. `odoo` contains `status` (`uses_odoo`, `not_using_odoo`, `unknown`), `source_ids`, and `note`. `narrative` contains `business_context`, `main_reason`, `deferred` (strings), and `follow_up` records with `question`, `answer`, `resolver`, and `decision`.

If stopping below the configured minimum question count, explain why in `narrative.scope_reason`; final validation requires it. Do not add weak questions just to meet the range. Updates invalidate `derived`. Run calculate, render, then final validation. Config, site, date, and depth are frozen per run; begin a new run for changed limits or currency. Keep the snapshot with the audit for reproducible results. Final validation checks structure and consistency, not the truth of source claims.
