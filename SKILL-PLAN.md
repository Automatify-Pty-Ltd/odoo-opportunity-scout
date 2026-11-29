# First implementation plan

Implementation reference, 29 November 2026. Initial scripts and entrypoint are implemented; an independent public-site trial and follow-up review have passed. Build the agreed audit workflow into a usable skill. Keep the public skill configurable and its instructions close to the original auditor's length.

## Proposed workflow

| Step | What happens | Supporting files | Check before continuing |
| --- | --- | --- | --- |
| Intake | Load config, confirm target and desired outcome, ask depth, announce route and saved location. | `config.json`, audit checklist | Clarify ambiguous targets; preserve unanswered decisions. |
| Research | Select a few relevant questions and gather dated evidence with available web tools. | Pattern questions, audit checklist | Enforce configured source ceilings. Pause for any unavailable, failed, or blocked search or browser tool until user feedback. |
| Assess | Separate facts, hypotheses, and unknowns; judge benefit and compare suitable current-tool and Odoo options. | Audit checklist | Evidence must support findings and benefit claims. |
| Calculate | Derive ratings, headline score and confidence, website health, and action priorities. | Config, recommendation rubric, local helper | Unknowns remain unscored; contributors are distinct opportunities. |
| Deliver | Validate structured results and fill the report from those same results. | Output schema, report template, writing rules | Check evidence links, calculations, scope, and agreement between report and JSON. |

## Implementation files

- `SKILL.md`: concise routing and workflow, loading references only when needed.
- `assets/audit.schema.json`: the saved-data contract for intake, effective config, sources and access attempts, findings, hypotheses, opportunities, website checks, recommendations, and derived results.
- `references/capture-format.md`: short field definitions and a minimal example.
- `requirements.txt`: the JSON Schema validator dependency. Use Python's standard library for other local operations.

### Planned scripts and commands

Run these implemented commands through the agent’s execution tool using the prepared Python interpreter.

| Script and example command | Programmatic responsibility |
| --- | --- |
| `python3 scripts/init_audit.py <site> --depth focused --date YYYY-MM-DD` | Validate config and overrides; snapshot effective settings; create a unique run folder, initial `audit.json`, report scaffold, and `evidence/`. Print paths and remaining source allowance as compact JSON. |
| `python3 scripts/update_audit.py <run> --input patch.json` (or `--template collection`) | Apply a batch of records by stable ID, avoiding rewrites of the full audit. Generate record scaffolds; preserve scope-change history; check allowance, evidence paths, and IDs; and preserve paused status until recorded user feedback permits continuation. Save updates atomically. |
| `python3 scripts/calculate_audit.py <run>` | Derive implementation ratings, headline average and confidence, website points and coverage, recommendation priorities, and dependency ordering from recorded inputs and effective config. Keep unsupported values unscored. |
| `python3 scripts/render_report.py <run>` | Fill the existing Markdown template from validated audit data. Generate tables, calculations, links, and source disclosures; use agent-supplied text for explanations. Reject missing required content and unresolved placeholders. |
| `python3 scripts/validate_audit.py <run> --stage final` | Check JSON Schema, ID references, supporting evidence files, source limits, config, unknown handling, recalculated results, dependency order, and report agreement. Draft mode permits clearly identified unfinished work. |
| `python3 scripts/verify_skill.py` | Run config and schema checks, metadata and relative-link checks, and the test suite. Print concise pass/fail diagnostics with nonzero exit status on failure. No network requests. |

Use `scripts/_audit_common.py` only for shared config loading, data checks, calculations, and atomic file operations. This prevents validators from implementing a second scoring formula. Use an established JSON Schema validator rather than writing one.

Use `./odoo-opportunity-audits/<company>-<date>/`, suffixed for repeated runs. Never overwrite an earlier run. Preserve partial work when paused and keep the installed skill unchanged.

## How the agent uses code

Batch independent local reads and checks through the execution tool. Update captured data in batches and read compact summaries instead of repeatedly loading entire artifacts. Use available browser scripting for structured page extraction and measurements where supported. Available search and browser tools remain responsible for web access; their failures still require immediate disclosure and a pause.

The agent supplies observations, hypotheses, benefit judgments, and explanations. Scripts calculate and check the recorded data; they cannot establish whether a business claim is true. Do not treat a passing validator as verification of the underlying evidence.

## Verification

Use `tests/test_cli.py` with temporary working folders and small synthetic fixtures for an existing Odoo user, unknown systems, and a paused audit. Exercise overrides, all rating boundaries, unsupported scores, duplicate opportunities, coverage, priorities, dependency cycles, source limits, repeated runs, and running outside the skill directory. Deliberately corrupt IDs, scores, evidence paths, and rendered output to prove validation catches errors. Test recorded failure and user-feedback transitions; review actual browser-stop behavior during a bounded public-site trial. Reuse the original scaffold design and best-practices metadata checks after inspecting them; do not copy its web-fetching stack.

Update README setup instructions only after the documented commands work. Keep WIP status until meaningful validation passes. Research time and monetary ceilings remain optional future settings; the first version uses the approved question and source limits.
