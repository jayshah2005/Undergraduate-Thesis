# Disease CNN: CNN + ECA, Chardonnay, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.572 [0.528, 0.616] | 0.467 [0.402, 0.533] | 0.672 [0.609, 0.734] | 0.576 [0.520, 0.636] | 0.516 [0.458, 0.570] |
| CNN + ECA, mean pool | 0.552 [0.512, 0.592] | 0.361 [0.295, 0.426] | 0.734 [0.680, 0.789] | 0.564 [0.500, 0.628] | 0.440 [0.378, 0.500] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 57 | 65 | 42 | 86 |
| CNN + ECA, mean pool | 44 | 78 | 34 | 94 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.624 [0.572, 0.676] | 0.534 [0.443, 0.625] | 0.673 [0.605, 0.741] | 0.470 [0.404, 0.538] | 0.500 [0.429, 0.570] |
| CNN + ECA, mean pool | 0.620 [0.564, 0.676] | 0.534 [0.443, 0.625] | 0.667 [0.599, 0.735] | 0.465 [0.400, 0.535] | 0.497 [0.426, 0.568] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 47 | 41 | 53 | 109 |
| CNN + ECA, mean pool | 47 | 41 | 54 | 108 |
