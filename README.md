# Odoo Opportunity Scout

> **Work in progress as of 29 November 2026.**
>
> This skill is being designed and is not yet implemented or installable. The repository currently contains discovery notes, a reusable audit question table, and example evidence. Audit execution, scoring, and packaging are still being designed.
>
> `[placeholder]` marks missing information or a decision that is not yet locked.

Odoo Opportunity Scout is being designed as an agent skill, a reusable set of instructions for an AI assistant. The assistant would inspect a company website and public information, identify website problems, investigate possible operational gaps, and recommend improvements. Odoo is business software for managing sales, stock, accounts, and other daily work.

The skill is intended for both groups:

- **Businesses already using Odoo:** identify gaps, unused capabilities, configuration problems, or opportunities to connect systems and improve daily work.
- **Businesses using other tools:** investigate current processes and assess whether Odoo, a connection between existing tools, or a smaller change could help.

The approach builds on Digital Home Auditor's use of evidence, separate findings, scores, and ranked recommendations. A visible website fault can start an investigation. It does not establish that internal processes are failing or that the company lacks IT support.

The audit is intended to support business improvement decisions, consulting, outreach, and marketing. Writing outreach guidance or messages is outside the skill's scope.

## How it works

Read [config.json](config.json) before the workflow. Values below describe shipped defaults; the current config and explicit user overrides control each audit.

1. **Confirm the target and announce the route.** Clarify ambiguous platform, directory, profile, or mismatched URLs and wait for confirmation. Explain out-of-scope requests and ask for a supported goal. Before the main workflow, ask for the desired outcome and audit depth, unless already supplied. Offer Quick scan (1–2 selected investigation questions), Focused audit (3–5; default if depth is unanswered), or Broader audit (6–8; greater time and cost). Announce the outcome, depth, and whether the user chose it or the default was applied before proceeding. Identify the company, website, and known systems. Odoo use remains unknown until supported by evidence. `[placeholder]` Remaining required inputs and exact outcome choices.
2. **Gather evidence.** Follow relevant website journeys and examine public sources such as company documents, reviews, job advertisements, and software case studies. Record source dates, screenshots, reproduction conditions, and gaps in access. Apply the depth-specific source ceilings in the [checklist](references/audit-checklist.md). Use the agent’s available search and browser tools. If either is unavailable, fails technically, or is blocked, explain the issue and pause until user feedback before continuing or trying another method. `[placeholder]` Time and cost limits.
3. **Investigate patterns.** Use the [audit question table](audit-pattern-questions.md) as a menu, not a checklist. Select a small set of relevant questions based on the business context, evidence, and time and research budget. Adapt that selection as findings develop; do not investigate every row. State which perspectives were explored and which important areas were deferred. `[placeholder]` Time and cost limits for each depth. Use the combined evidence to form hypotheses, meaning possible explanations to verify, and identify follow-up questions. Research known limitations of detected technologies and check whether company-specific evidence supports them.
4. **Lead with one Opportunity Score.** Score potential business benefit, then average the three strongest distinct, supported opportunities, using fewer when fewer are scored. Show the contributing count and confidence separately. Keep website health secondary and separate, with higher scores meaning fewer demonstrated website issues. Perspectives do not each require a score. See the [draft audit checklist](references/audit-checklist.md). The checklist defines benefit bands with examples.
5. **Rank improvements.** Connect each recommendation to its supporting findings. Compare relevant Odoo solutions with improvements to existing tools. Consider expected benefit, effort, cost, time, people required, and dependencies. Use the [recommendation rubric](references/recommendation-rubric.md) to balance benefit against effort, setup cost, and time. Exclude recurring fees entirely unless requested. Implementation bands and currency come from the config.
6. **Deliver the audit.** Use the [draft report template](assets/report-template.md) and [writing rules](references/report-writing-rules.md). Lead with the overall Opportunity Score, confidence, main reason, and next action, then reveal supporting findings, website health, scope, and ranked recommendations. Automatically save each audit’s report and evidence folder in a new run directory under the user’s working folder. Announce the location and preserve earlier runs. Save `report.md`, `audit.json`, and `evidence/`. `[placeholder]` Exact run-folder naming and JSON schema.

## Example

Illustrative interaction only. The skill cannot yet run this audit.

> **You:** Audit https://example.com. Look for website issues and possible operational improvements. We do not know whether the business uses Odoo.
>
> **Scout:** A product promotion opens an empty category. That is an observed website issue. Separate forms request overlapping details, which suggests checking whether information is entered twice. It does not establish that the systems are disconnected.
>
> **Scout:** Next, verify how those records are updated and compare suitable fixes. Website health score: `[placeholder]`. Operational opportunity score: `[placeholder]`. Ranked recommendations: `[placeholder]`.

`[placeholder]` A completed audit example produced by the implemented skill.

## Skill folder

Current project files:

```text
odoo-opportunity-scout/
├── README.md                    # purpose, planned workflow, and project status
├── config.json                  # editable defaults, currency, and rating thresholds
├── audit-pattern-questions.md   # reusable audit and follow-up questions
├── SKILL-PLAN.md                # proposed first implementation
├── progress.md                  # decisions, open questions, and research notes
├── references/
│   ├── audit-checklist.md        # audit procedure and agreed scoring
│   ├── recommendation-rubric.md  # action ranking and estimate requirements
│   └── report-writing-rules.md   # evidence, clarity, and report constraints
├── assets/
│   └── report-template.md        # headline result, then supporting detail
├── .gitignore                   # local files, secrets, dependencies, and caches
└── .local/                      # local files excluded from Git
```

`[placeholder]` Final skill instructions, scripts, reference files, templates, and package structure. A `SKILL.md` implementation does not exist yet.

## Output

The intended audit contains:

- Company context, known systems, and sources inspected.
- Perspectives explored and specific website findings, with supporting evidence.
- Possible operational gaps, alternative explanations, and questions that could confirm or reject them.
- One overall Opportunity Score, supporting scores for distinct improvements, and confidence with its main reason. Higher opportunity scores mean stronger evidence of worthwhile improvements.
- Separate, secondary website health, with higher scores meaning fewer demonstrated website issues, plus coverage and unknowns.
- Ranked improvements, relevant Odoo options, implementation requirements, and estimated effort.

Every audit saves a readable Markdown report (`report.md`), structured findings and scores (`audit.json`), and supporting files (`evidence/`). JSON is a data format other tools can read. Use shared IDs and matching results across both outputs. A [draft report template](assets/report-template.md) is available. `[placeholder]` JSON schema, evidence retention, and audience-specific adaptations.

## Configuration

Edit [config.json](config.json) to customize currency, audit depths and source ceilings, the number of opportunities averaged, and implementation ratings. Currency defaults to **AUD**. Each rating array contains five increasing upper limits; the final `null` means no ceiling. Setup-cost thresholds are in the configured currency, not automatic conversions from USD.

User requests override defaults for that audit without rewriting the config. Save the effective settings with the results. Required evidence, target confirmation, and pauses for web-tool failures remain fixed rules. `[placeholder]` Runtime config loading and validation; the skill is not yet implemented.

## Setup

Uses the agent’s existing search and browser tools, with no required browser vendor or dedicated page-reading stack. Missing tools, technical failures, and blocks require disclosure and a pause for user feedback. `[placeholder]` Installation instructions and any supporting local scripts or dependencies.

There is no installation command yet. For discovery, start with [audit-pattern-questions.md](audit-pattern-questions.md) and [progress.md](progress.md).

## Scope

The confirmed direction covers website findings, research into possible operational gaps, and recommendations relevant to existing or potential Odoo users. The question table includes customer journeys, product information, navigation, mobile usability, technology choices, system connections, public feedback, and business changes.

Website findings remain relevant even when they have no clear Odoo connection. Technology names, older page designs, and features hidden behind login are clues to investigate. They do not establish a poor system by themselves.

Outreach guidance and message drafting are out of scope. Implementing fixes or changing a company's systems is not authorised by an audit request.

`[placeholder]` Final depth and boundaries for security, performance, accessibility, code inspection, and assessment of internal systems.

## Docs

- [Audit patterns and follow-up questions](audit-pattern-questions.md): 32 reusable investigation recipes, evidence sources, hypotheses, and solution questions.
- [Draft audit checklist](references/audit-checklist.md): selective checks, evidence rules, opportunity score structure, and website-health calculation.
- [Draft report template](assets/report-template.md): one headline score, supporting opportunities, website health, evidence, scope, and ranked actions.
- [Recommendation rubric](references/recommendation-rubric.md): priority calculation, dependencies, and estimates.
- [Report writing rules](references/report-writing-rules.md): progressive detail, plain language, evidence, and score constraints.
- [First implementation plan](SKILL-PLAN.md): proposed entrypoint, capture, helpers, and verification.
- [Progress log](progress.md): confirmed decisions, open questions, and exploratory research.
- Local exploration screenshots are stored in `.local/evidence/` and excluded from Git.
- `[placeholder]` Usage guide and runtime implementation.

License: `[placeholder]`.
