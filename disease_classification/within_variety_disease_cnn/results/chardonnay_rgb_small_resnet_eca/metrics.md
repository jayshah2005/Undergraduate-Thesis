# Disease CNN: small ResNet + ECA, Chardonnay, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.568 [0.536, 0.604] | 0.492 [0.443, 0.549] | 0.641 [0.594, 0.688] | 0.566 [0.527, 0.608] | 0.526 [0.482, 0.570] |
| small ResNet + ECA, mean pool | 0.572 [0.532, 0.608] | 0.475 [0.426, 0.533] | 0.664 [0.609, 0.719] | 0.574 [0.525, 0.622] | 0.520 [0.473, 0.566] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 60 | 62 | 46 | 82 |
| small ResNet + ECA, mean pool | 58 | 64 | 43 | 85 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.624 [0.572, 0.676] | 0.500 [0.409, 0.591] | 0.691 [0.629, 0.759] | 0.468 [0.398, 0.541] | 0.484 [0.409, 0.554] |
| small ResNet + ECA, mean pool | 0.656 [0.604, 0.704] | 0.534 [0.443, 0.614] | 0.722 [0.660, 0.784] | 0.511 [0.444, 0.581] | 0.522 [0.452, 0.587] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 44 | 44 | 50 | 112 |
| small ResNet + ECA, mean pool | 47 | 41 | 45 | 117 |
