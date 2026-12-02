# Disease CNN: CNN, Baco, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.524 [0.492, 0.556] | 0.458 [0.411, 0.495] | 0.574 [0.525, 0.617] | 0.450 [0.413, 0.485] | 0.454 [0.413, 0.486] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 49 | 58 | 60 | 81 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.488 [0.435, 0.544] | 0.459 [0.393, 0.533] | 0.522 [0.451, 0.593] | 0.534 [0.477, 0.594] | 0.494 [0.432, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 62 | 73 | 54 | 59 |
