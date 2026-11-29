---
name: odoo-opportunity-scout
description: Audits company websites and public information for evidence-supported website issues and business improvement opportunities. Use when assessing an existing Odoo setup, investigating whether Odoo or current-tool improvements could help a business, or requesting an opportunity audit with scores and ranked actions. Do not use for outreach messages, implementing changes, penetration testing, or claims about private systems without evidence.
---

# Odoo Opportunity Scout

Produce a readable audit and reusable data for existing Odoo users and businesses using other tools. Keep website health separate from potential improvement benefit. A visible fault prompts investigation; it does not establish poor internal operations.

Scripts run locally. Use the Python interpreter with `requirements.txt` installed, preferably `<skill-dir>/.venv/bin/python`. Resolve `<skill-dir>` to this installed folder. Run from the user's working directory and pass the user's local date. Outputs belong outside the installed skill.

## 1. Load settings and confirm the request

1. Read `references/report-writing-rules.md` once before user-facing audit output. Run `python3 <skill-dir>/scripts/verify_skill.py --config-only` using the prepared interpreter. Read its compact JSON settings. If config is invalid or dependencies are missing, explain and pause for feedback.
2. Confirm company, website, and desired outcome, reusing supplied answers. Ask one question at a time only for missing decisions. A generic platform, directory, profile, or mismatched URL needs target clarification; ask and wait. A confirmed platform company is a valid target. Explain out-of-scope requests and ask for a supported outcome.
3. Offer the configured Quick, Focused, and Broader depths with question and source limits. If depth is unanswered, apply the configured default. This fallback answers depth only. Announce the desired outcome, chosen depth, and whether defaulted before research.
4. Use available search and browser tools, with browser scripting for structured extraction where supported. If either tool is unavailable, fails technically, or is blocked, always explain the issue and pause. Wait for user feedback before retrying, switching methods, skipping, or continuing. Never silently fall back.

## 2. Create the saved audit

1. Run `python3 <skill-dir>/scripts/init_audit.py <site> --date YYYY-MM-DD --company "Company" --outcome "Outcome"`. Pass `--depth` only when selected; omission records the default correctly. Optional `--overrides <file>` and `--currency AUD` apply explicit preferences for this run. Do not rewrite the installed config.
2. The command snapshots settings and creates `./odoo-opportunity-audits/<site>-<date>/` with a unique suffix when needed. If the working folder is the installed skill, use `--root` for a sibling output folder. Announce the returned location. Do not run an audit until the target and outcome are clear.
3. Read `references/capture-format.md` for record fields and batch updates. Use `update_audit.py --template <collection>` to scaffold records instead of recreating their fields. Other commands take the returned run path. Preserve existing runs and partial evidence.

## 3. Select questions and gather evidence

1. Read `references/audit-checklist.md`. Run `verify_skill.py --patterns` for a compact index, then read only relevant rows in `audit-pattern-questions.md`; select a small set by context and evidence, not row order. Record question IDs, perspectives, tasks, and selection reasons; plan the allowance across evidence and solution research.
2. Use the configured ceilings across company pages, reviews, documents, and vendor documentation. Stop early when enough evidence is gathered. Before each read, check remaining allowance. Record each attempted source; retries get a new source ID and consume allowance. A planned record can reserve a slot before web access.
3. Batch local data updates with `update_audit.py <run> --input <patch.json>`. Save actual screenshots, excerpts, or measurements under `evidence/`, recording their relative paths. Keep tool output summaries concise; do not repeatedly rewrite the whole audit.
4. On a web-tool failure, record an unread source with its failure and explanation, then pause and ask the user. The update command preserves paused status. Record the actual reply through the documented feedback patch before continuing. A passing script cannot replace user feedback.
5. Separate direct observations, attributed reports, hypotheses, and unknowns. Check source dates and alternative explanations. Record strengths worth preserving, important deferred work, and limits. Do not submit forms, place orders, contact others, or inspect private systems without authorisation.

## 4. Assess and calculate

1. Supply evidence-backed findings, distinct improvement opportunities, benefit judgments, confidence reasons, website-area results, and follow-up questions. For each hypothesis, identify what could confirm or reject it. Unknowns stay unscored.
2. Research current vendor documentation for relevant solutions. Compare content or setting fixes, existing tools, connections, and Odoo features. Establish current Odoo use with evidence; otherwise retain unknown. Do not propose migration from appearance alone.
3. Read `references/recommendation-rubric.md` when preparing actions. Record supported benefit, hands-on hours, setup costs in the configured currency, elapsed calendar days, people, and prerequisites. Exclude recurring fees entirely unless requested. Explain estimates and any currency conversion. A preparatory task does not automatically earn the benefit of a whole project.
4. Run `calculate_audit.py <run>`. It calculates ratings, the configured top-opportunity average and lowest contributor confidence, separate website health and coverage, and action priorities with prerequisites first. Scripts do not decide whether the underlying business claim is true.

## 5. Render and verify

1. Fill narrative fields with the business context, main reason, deferred work, and follow-up questions. Name the affected page or process and link each opportunity to its investigation questions. Use an update patch, then recalculate because updates invalidate derived results.
2. Run `render_report.py <run>` to fill `assets/report-template.md` from the saved data. Use `--draft` only for explicitly incomplete work. Do not hand-edit calculated tables or maintain a separate report version.
3. Read the generated report as a new reader before final validation. For every opportunity, identify who is affected, where the issue occurs, what was found, how the change could help, and what remains uncertain without following IDs. Fix the saved text and regenerate if any answer is unclear. Run `validate_audit.py <run> --stage final`. Resolve validation errors before claiming completion. If a supported estimate cannot be obtained, retain unknown instead of inventing a number.
4. Give the headline result, confidence, separate website health, scope limits, and links to `report.md`, `audit.json`, and `evidence/`. Explain that the Opportunity Score covers selected improvements, not the whole company's health. Outreach guidance remains excluded.

## Local checks

Run `python3 <skill-dir>/scripts/verify_skill.py` after changes to the skill. It validates config, schema, metadata, links, and CLI tests without network access. It does not prove live browser behavior or the truth of a company's public claims.
