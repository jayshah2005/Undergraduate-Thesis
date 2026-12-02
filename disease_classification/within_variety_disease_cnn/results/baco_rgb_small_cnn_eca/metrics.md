# Disease CNN: CNN + ECA, Baco, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.536 [0.484, 0.589] | 0.374 [0.299, 0.458] | 0.660 [0.589, 0.723] | 0.455 [0.384, 0.528] | 0.410 [0.337, 0.480] |
| CNN + ECA, mean pool | 0.415 [0.383, 0.448] | 0.430 [0.374, 0.495] | 0.404 [0.362, 0.447] | 0.354 [0.320, 0.388] | 0.388 [0.346, 0.433] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 40 | 67 | 48 | 93 |
| CNN + ECA, mean pool | 46 | 61 | 84 | 57 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.496 [0.452, 0.544] | 0.326 [0.274, 0.385] | 0.699 [0.628, 0.770] | 0.564 [0.494, 0.639] | 0.413 [0.355, 0.476] |
| CNN + ECA, mean pool | 0.500 [0.456, 0.548] | 0.378 [0.319, 0.444] | 0.646 [0.575, 0.717] | 0.560 [0.500, 0.629] | 0.451 [0.393, 0.511] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44 | 91 | 34 | 79 |
| CNN + ECA, mean pool | 51 | 84 | 40 | 73 |
