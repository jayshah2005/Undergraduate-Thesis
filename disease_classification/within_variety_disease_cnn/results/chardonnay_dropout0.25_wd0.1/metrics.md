# Disease CNN: CNN, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.556 [0.520, 0.588] | 0.590 [0.549, 0.631] | 0.523 [0.469, 0.578] | 0.541 [0.507, 0.576] | 0.565 [0.534, 0.595] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 72 | 50 | 61 | 67 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.560 [0.504, 0.616] | 0.477 [0.386, 0.568] | 0.605 [0.537, 0.673] | 0.396 [0.336, 0.460] | 0.433 [0.361, 0.500] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 42 | 46 | 64 | 98 |
