# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | 0.682 [0.663, 0.700] | 0.647 [0.623, 0.670] | 0.745 [0.715, 0.776] | 0.817 [0.799, 0.836] | 0.722 [0.704, 0.739] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, mean pool | 412 | 225 | 92 | 269 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | 0.598 [0.575, 0.620] | 0.452 [0.419, 0.485] | 0.761 [0.730, 0.793] | 0.681 [0.648, 0.713] | 0.543 [0.512, 0.574] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, mean pool | 179 | 217 | 84 | 268 |
