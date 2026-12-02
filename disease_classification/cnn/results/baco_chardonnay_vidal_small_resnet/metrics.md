# Disease CNN: small ResNet, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.584 [0.561, 0.607] | 0.540 [0.505, 0.576] | 0.634 [0.605, 0.659] | 0.624 [0.600, 0.646] | 0.579 [0.550, 0.607] |
| small ResNet, mean pool | 0.604 [0.580, 0.627] | 0.616 [0.581, 0.652] | 0.591 [0.560, 0.622] | 0.629 [0.606, 0.650] | 0.622 [0.597, 0.648] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 214 | 182 | 129 | 223 |
| small ResNet, mean pool | 244 | 152 | 144 | 208 |
