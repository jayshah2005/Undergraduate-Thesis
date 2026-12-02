# Disease CNN: small ResNet + ECA, all 998 leaves, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.548 [0.527, 0.568] | 0.784 [0.741, 0.824] | 0.426 [0.404, 0.448] | 0.414 [0.398, 0.429] | 0.542 [0.519, 0.563] |
| small ResNet + ECA, mean pool | 0.557 [0.537, 0.578] | 0.769 [0.725, 0.808] | 0.448 [0.426, 0.471] | 0.419 [0.402, 0.435] | 0.542 [0.519, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 200 | 55 | 283 | 210 |
| small ResNet + ECA, mean pool | 196 | 59 | 272 | 221 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.648 [0.629, 0.667] | 0.576 [0.549, 0.601] | 0.776 [0.751, 0.801] | 0.819 [0.800, 0.837] | 0.676 [0.655, 0.697] |
| small ResNet + ECA, mean pool | 0.652 [0.634, 0.671] | 0.586 [0.560, 0.611] | 0.770 [0.745, 0.798] | 0.818 [0.800, 0.837] | 0.683 [0.663, 0.702] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 367 | 270 | 81 | 280 |
| small ResNet + ECA, mean pool | 373 | 264 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.582 [0.561, 0.603] | 0.394 [0.364, 0.427] | 0.793 [0.767, 0.818] | 0.681 [0.649, 0.715] | 0.499 [0.469, 0.532] |
| small ResNet + ECA, mean pool | 0.583 [0.561, 0.604] | 0.404 [0.371, 0.434] | 0.784 [0.759, 0.810] | 0.678 [0.648, 0.710] | 0.506 [0.475, 0.536] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 156 | 240 | 73 | 279 |
| small ResNet + ECA, mean pool | 160 | 236 | 76 | 276 |
