# Disease CNN: CNN, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.556 [0.536, 0.576] | 0.648 [0.648, 0.648] | 0.469 [0.430, 0.508] | 0.537 [0.520, 0.556] | 0.587 [0.577, 0.598] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 79 | 43 | 68 | 60 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.640 [0.592, 0.688] | 0.386 [0.295, 0.477] | 0.778 [0.716, 0.833] | 0.486 [0.394, 0.574] | 0.430 [0.340, 0.509] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 34 | 54 | 36 | 126 |
