# Disease CNN: CNN, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.552 [0.520, 0.584] | 0.590 [0.549, 0.631] | 0.516 [0.461, 0.570] | 0.537 [0.507, 0.570] | 0.562 [0.532, 0.594] |
| CNN, mean pool | 0.568 [0.536, 0.600] | 0.598 [0.549, 0.639] | 0.539 [0.492, 0.586] | 0.553 [0.522, 0.586] | 0.575 [0.541, 0.608] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 72 | 50 | 62 | 66 |
| CNN, mean pool | 73 | 49 | 59 | 69 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.516 [0.468, 0.564] | 0.500 [0.409, 0.580] | 0.525 [0.469, 0.586] | 0.364 [0.315, 0.413] | 0.421 [0.360, 0.478] |
| CNN, mean pool | 0.540 [0.496, 0.584] | 0.466 [0.375, 0.545] | 0.580 [0.531, 0.630] | 0.376 [0.324, 0.426] | 0.416 [0.352, 0.475] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 44 | 44 | 77 | 85 |
| CNN, mean pool | 41 | 47 | 68 | 94 |
