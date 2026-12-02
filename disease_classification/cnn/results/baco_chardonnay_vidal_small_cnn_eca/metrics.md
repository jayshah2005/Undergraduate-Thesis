# Disease CNN: CNN + ECA, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.630 [0.610, 0.648] | 0.710 [0.684, 0.735] | 0.540 [0.511, 0.565] | 0.634 [0.618, 0.650] | 0.670 [0.651, 0.687] |
| CNN + ECA, mean pool | 0.600 [0.578, 0.624] | 0.662 [0.629, 0.697] | 0.531 [0.500, 0.560] | 0.614 [0.594, 0.633] | 0.637 [0.613, 0.660] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 281 | 115 | 162 | 190 |
| CNN + ECA, mean pool | 262 | 134 | 165 | 187 |
