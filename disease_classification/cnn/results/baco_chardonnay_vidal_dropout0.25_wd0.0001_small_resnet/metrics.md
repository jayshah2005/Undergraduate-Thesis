# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, mean pool | 0.607 [0.583, 0.630] | 0.583 [0.548, 0.619] | 0.634 [0.599, 0.665] | 0.642 [0.616, 0.665] | 0.611 [0.583, 0.638] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, mean pool | 231 | 165 | 129 | 223 |
