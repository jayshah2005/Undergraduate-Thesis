# Disease CNN: CNN, Baco, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 [0.440, 0.500] | 0.533 [0.495, 0.579] | 0.418 [0.383, 0.461] | 0.410 [0.385, 0.436] | 0.463 [0.434, 0.496] |
| CNN, mean pool | 0.480 [0.452, 0.512] | 0.626 [0.589, 0.673] | 0.369 [0.326, 0.411] | 0.429 [0.406, 0.453] | 0.510 [0.481, 0.539] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57 | 50 | 82 | 59 |
| CNN, mean pool | 67 | 40 | 89 | 52 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.480 [0.435, 0.524] | 0.422 [0.363, 0.481] | 0.549 [0.478, 0.619] | 0.528 [0.477, 0.578] | 0.469 [0.417, 0.520] |
| CNN, mean pool | 0.484 [0.444, 0.528] | 0.319 [0.259, 0.378] | 0.681 [0.619, 0.743] | 0.544 [0.479, 0.610] | 0.402 [0.341, 0.462] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57 | 78 | 51 | 62 |
| CNN, mean pool | 43 | 92 | 36 | 77 |
