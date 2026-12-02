# Disease CNN: small ResNet + CBAM, Baco + Chardonnay + Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Red blotch, pooled, trained without Cab Franc (Baco + Chardonnay + Vidal) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.616 [0.591, 0.642] | 0.604 [0.568, 0.641] | 0.631 [0.597, 0.665] | 0.648 [0.622, 0.672] | 0.625 [0.598, 0.654] |
| small ResNet + CBAM, mean pool | 0.611 [0.588, 0.632] | 0.646 [0.614, 0.682] | 0.571 [0.540, 0.599] | 0.629 [0.609, 0.648] | 0.638 [0.614, 0.661] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 239 | 157 | 130 | 222 |
| small ResNet + CBAM, mean pool | 256 | 140 | 151 | 201 |
