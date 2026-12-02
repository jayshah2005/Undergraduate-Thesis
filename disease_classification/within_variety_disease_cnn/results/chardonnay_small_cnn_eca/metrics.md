# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.580 [0.548, 0.608] | 0.590 [0.549, 0.631] | 0.570 [0.523, 0.610] | 0.567 [0.535, 0.597] | 0.578 [0.546, 0.610] |
| CNN + ECA, mean pool | 0.552 [0.524, 0.580] | 0.639 [0.607, 0.672] | 0.469 [0.422, 0.516] | 0.534 [0.510, 0.559] | 0.582 [0.556, 0.607] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72 | 50 | 55 | 73 |
| CNN + ECA, mean pool | 78 | 44 | 68 | 60 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.624 [0.576, 0.672] | 0.398 [0.307, 0.477] | 0.747 [0.691, 0.796] | 0.461 [0.385, 0.537] | 0.427 [0.346, 0.500] |
| CNN + ECA, mean pool | 0.536 [0.496, 0.576] | 0.580 [0.500, 0.648] | 0.512 [0.463, 0.562] | 0.392 [0.353, 0.431] | 0.468 [0.417, 0.515] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 35 | 53 | 41 | 121 |
| CNN + ECA, mean pool | 51 | 37 | 79 | 83 |
