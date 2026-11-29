# Recommendation ranking

WIP, 29 November 2026. The formula and ordering rules are agreed. Concrete effort, cost, and time bands remain to be defined.

Read when ranking actions after the audit. Each action must link to a finding or explicitly conditional hypothesis. Recommend only justified work; do not pad the list.

## Ratings and calculation

| Input | Meaning |
| --- | --- |
| Benefit | The supported 1–10 potential-business-benefit score. Explain which opportunity the action addresses and the benefit it can actually deliver. |
| Effort | Hands-on implementation work, rated 1–5. |
| Cost rating | One-off setup costs only, rated 1–5, unless the user requests another basis. Include paid implementation; treat internal staff time as effort. Show recurring fees separately, outside the priority calculation. |
| Time rating | Elapsed time until the improvement can be used, rated 1–5. |

Higher implementation ratings mean more demanding work. Concrete bands are `[placeholder]`. Keep confidence separate from benefit and priority. Do not automatically give a small preparatory action the full benefit of a larger project.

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

A ranks first despite its smaller potential benefit. These numbers illustrate the formula; they are not company findings or approved implementation-band examples. The headline Opportunity Score still averages the strongest distinct opportunity benefits, independently of action order.
