# Disease CNN: small ResNet + ECA, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.616 [0.594, 0.639] | 0.641 [0.609, 0.674] | 0.588 [0.557, 0.616] | 0.637 [0.616, 0.656] | 0.639 [0.614, 0.663] |
| small ResNet + ECA, mean pool | 0.619 [0.596, 0.640] | 0.664 [0.631, 0.697] | 0.568 [0.537, 0.597] | 0.634 [0.612, 0.653] | 0.649 [0.625, 0.672] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 254 | 142 | 145 | 207 |
| small ResNet + ECA, mean pool | 263 | 133 | 152 | 200 |
