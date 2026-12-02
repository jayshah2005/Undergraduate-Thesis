# Disease CNN: CNN, Vidal, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.464 [0.420, 0.512] | 0.500 [0.385, 0.615] | 0.460 [0.411, 0.509] | 0.097 [0.076, 0.119] | 0.163 [0.127, 0.198] |
| CNN, mean pool | 0.536 [0.512, 0.560] | 0.192 [0.192, 0.192] | 0.576 [0.549, 0.603] | 0.050 [0.047, 0.053] | 0.079 [0.076, 0.083] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 13 | 13 | 121 | 103 |
| CNN, mean pool | 5 | 21 | 95 | 129 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.484 [0.440, 0.528] | 0.416 [0.364, 0.468] | 0.636 [0.545, 0.727] | 0.720 [0.667, 0.777] | 0.527 [0.478, 0.577] |
| CNN, mean pool | 0.468 [0.420, 0.516] | 0.393 [0.341, 0.451] | 0.636 [0.545, 0.727] | 0.708 [0.648, 0.770] | 0.506 [0.451, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 72 | 101 | 28 | 49 |
| CNN, mean pool | 68 | 105 | 28 | 49 |
