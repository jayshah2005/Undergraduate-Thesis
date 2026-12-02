# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.565 [0.528, 0.605] | 0.486 [0.421, 0.551] | 0.624 [0.574, 0.674] | 0.495 [0.450, 0.543] | 0.491 [0.438, 0.541] |
| CNN + CBAM, mean pool | 0.585 [0.560, 0.609] | 0.664 [0.626, 0.701] | 0.525 [0.496, 0.560] | 0.514 [0.493, 0.536] | 0.580 [0.551, 0.605] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 52 | 55 | 53 | 88 |
| CNN + CBAM, mean pool | 71 | 36 | 67 | 74 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.512 [0.460, 0.565] | 0.452 [0.378, 0.526] | 0.584 [0.513, 0.655] | 0.565 [0.505, 0.623] | 0.502 [0.437, 0.563] |
| CNN + CBAM, mean pool | 0.464 [0.415, 0.508] | 0.385 [0.319, 0.452] | 0.558 [0.487, 0.619] | 0.510 [0.449, 0.564] | 0.439 [0.373, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61 | 74 | 47 | 66 |
| CNN + CBAM, mean pool | 52 | 83 | 50 | 63 |
