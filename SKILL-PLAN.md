# First implementation plan

Draft for review, 29 November 2026. Build the agreed audit workflow into a usable skill. Keep the public skill configurable and its instructions close to the original auditor's length.

## Proposed workflow

| Step | What happens | Supporting files | Check before continuing |
| --- | --- | --- | --- |
| Intake | Load config, confirm target and desired outcome, ask depth, announce route and saved location. | `config.json`, audit checklist | Clarify ambiguous targets; preserve unanswered decisions. |
| Research | Select a few relevant questions and gather dated evidence with available web tools. | Pattern questions, audit checklist | Enforce configured source ceilings. Pause for any unavailable, failed, or blocked search or browser tool until user feedback. |
| Assess | Separate facts, hypotheses, and unknowns; judge benefit and compare suitable current-tool and Odoo options. | Audit checklist | Evidence must support findings and benefit claims. |
| Calculate | Derive ratings, headline score and confidence, website health, and action priorities. | Config, recommendation rubric, local helper | Unknowns remain unscored; contributors are distinct opportunities. |
| Deliver | Validate structured results and fill the report from those same results. | Output schema, report template, writing rules | Check evidence links, calculations, scope, and agreement between report and JSON. |

## Files to add

- `SKILL.md`: concise entrypoint with positive and negative triggers, numbered workflow, and instructions to load supporting references only when needed.
- `assets/audit.schema.json`: the saved-data contract covering company context, intake, effective config, selected questions, sources and access attempts, findings, hypotheses, opportunities, website checks, recommendations, and derived scores.
- `references/capture-format.md`: short field definitions and an example for producing `audit.json`.
- Small local helpers for creating collision-safe run folders, validating config and audit data, and calculating results. Use the standard library where practical. Helpers do not fetch websites or make business judgments.
- Focused tests for those helpers.

Use `./odoo-opportunity-audits/<company>-<date>/` as the proposed output location, with a suffix for repeated runs. Save `report.md`, `audit.json`, and `evidence/`; preserve partial work when paused. Keep the installed skill unchanged during an audit.

## Verification

Check metadata using the supplied best-practices validator. Test configuration overrides, rating boundaries, unknown values, top-opportunity averaging, confidence, website coverage, priority calculations, dependencies, and repeated-run preservation. Validate synthetic cases for an existing Odoo user and a business whose systems are unknown. Review ambiguous-target and blocked-tool behavior. Then run one bounded public-site trial and inspect the saved artifacts.

Update README setup instructions only after the documented commands work. Keep WIP status until meaningful validation passes. Research time and monetary ceilings remain optional future settings; the first version uses the approved question and source limits.
