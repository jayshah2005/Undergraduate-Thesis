# Disease CNN: CNN, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.568 [0.540, 0.596] | 0.525 [0.492, 0.557] | 0.609 [0.570, 0.648] | 0.561 [0.532, 0.591] | 0.542 [0.517, 0.570] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 64 | 58 | 50 | 78 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.620 [0.568, 0.672] | 0.443 [0.352, 0.534] | 0.716 [0.654, 0.778] | 0.459 [0.385, 0.537] | 0.451 [0.369, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 39 | 49 | 46 | 116 |
