# Disease CNN: CNN, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.610 [0.586, 0.632] | 0.629 [0.596, 0.662] | 0.588 [0.560, 0.616] | 0.632 [0.611, 0.653] | 0.630 [0.605, 0.655] |
| CNN, mean pool | 0.606 [0.582, 0.627] | 0.624 [0.591, 0.659] | 0.585 [0.554, 0.614] | 0.628 [0.608, 0.647] | 0.626 [0.601, 0.650] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 249 | 147 | 145 | 207 |
| CNN, mean pool | 247 | 149 | 146 | 206 |
