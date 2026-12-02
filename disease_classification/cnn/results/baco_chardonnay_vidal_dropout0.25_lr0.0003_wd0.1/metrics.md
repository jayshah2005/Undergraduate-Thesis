# Disease CNN: CNN, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.622 [0.598, 0.644] | 0.699 [0.667, 0.732] | 0.534 [0.500, 0.565] | 0.628 [0.607, 0.648] | 0.662 [0.638, 0.684] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 277 | 119 | 164 | 188 |
