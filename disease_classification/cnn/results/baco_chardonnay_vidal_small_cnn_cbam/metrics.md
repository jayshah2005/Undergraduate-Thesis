# Disease CNN: CNN + CBAM, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.594 [0.571, 0.616] | 0.657 [0.621, 0.692] | 0.523 [0.494, 0.551] | 0.607 [0.589, 0.626] | 0.631 [0.607, 0.655] |
| CNN + CBAM, mean pool | 0.608 [0.586, 0.630] | 0.621 [0.591, 0.654] | 0.594 [0.565, 0.619] | 0.632 [0.612, 0.652] | 0.627 [0.603, 0.650] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 260 | 136 | 168 | 184 |
| CNN + CBAM, mean pool | 246 | 150 | 143 | 209 |
