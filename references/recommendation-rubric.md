# Recommendation ranking

WIP, 29 November 2026. The formula and rating bands are agreed. Read [config.json](../config.json) for current currency and thresholds.

Read when ranking actions after the audit. Each action must link to a finding or explicitly conditional hypothesis. Recommend only justified work; do not pad the list.

## Ratings and calculation

| Input | Meaning |
| --- | --- |
| Benefit | The supported 1–10 potential-business-benefit score. Explain which opportunity the action addresses and the benefit it can actually deliver. |
| Effort | Hands-on implementation work, rated 1–5. |
| Cost rating | One-off setup costs including paid implementation, rated 1–5. Treat internal staff time as effort. Exclude recurring fees from the analysis entirely unless the user requests them. |
| Time rating | Elapsed time until the improvement can be used, rated 1–5. |

Higher implementation ratings mean more demanding work. Choose the first configured ceiling covering the estimate; its position is the 1–5 rating. Final `null` means no upper limit, not missing evidence. Effort is total hours across people; elapsed time is calendar days including waits. Setup amounts and caps use the configured currency (default AUD); explain any currency conversion. Keep confidence separate from benefit and priority. Do not automatically give a small preparatory action the full benefit of a larger project.

```text
priority = benefit / (effort + cost_rating + time_rating)
```

Sort highest priority first. Show inputs and the displayed result to two decimal places; sort using the unrounded value. Break ties using lower effort. Put prerequisites before dependent actions and explain any override. Surface urgent findings even if the formula gives another action higher priority.

If benefit or implementation estimates lack support, leave priority uncalculated and state what evidence is needed. Keep low-confidence ideas as unscored hypotheses. Unknown estimates are not free or effortless work.

## Explain the recommendation

Give the action, linked finding IDs, likely benefit, confidence, estimates and assumptions, required people, prerequisites, and success measure. Compare relevant current-tool changes and Odoo options. Distinguish estimated benefits from measured results.

## Illustrative example

- Action A: benefit 6, effort 1, cost 1, time 1. Priority = **2.00**.
- Action B: benefit 8, effort 4, cost 3, time 3. Priority = **0.80**.

A ranks first despite its smaller potential benefit. These numbers illustrate the formula, not company findings. The headline Opportunity Score still averages the strongest distinct opportunity benefits, independently of action order.
