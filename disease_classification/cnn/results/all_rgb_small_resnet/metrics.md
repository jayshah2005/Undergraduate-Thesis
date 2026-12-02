# Disease CNN: small ResNet, all 998 leaves, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.583 [0.563, 0.603] | 0.776 [0.733, 0.816] | 0.483 [0.460, 0.505] | 0.437 [0.420, 0.454] | 0.559 [0.536, 0.581] |
| small ResNet, mean pool | 0.563 [0.540, 0.584] | 0.702 [0.659, 0.745] | 0.491 [0.467, 0.515] | 0.416 [0.397, 0.435] | 0.523 [0.497, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 198 | 57 | 255 | 238 |
| small ResNet, mean pool | 179 | 76 | 251 | 242 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.648 [0.629, 0.667] | 0.589 [0.564, 0.614] | 0.753 [0.729, 0.778] | 0.808 [0.791, 0.826] | 0.681 [0.660, 0.701] |
| small ResNet, mean pool | 0.648 [0.628, 0.667] | 0.589 [0.564, 0.614] | 0.753 [0.726, 0.784] | 0.808 [0.788, 0.829] | 0.681 [0.659, 0.701] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 375 | 262 | 89 | 272 |
| small ResNet, mean pool | 375 | 262 | 89 | 272 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.583 [0.563, 0.604] | 0.419 [0.389, 0.452] | 0.767 [0.739, 0.793] | 0.669 [0.639, 0.701] | 0.516 [0.486, 0.545] |
| small ResNet, mean pool | 0.580 [0.556, 0.603] | 0.414 [0.379, 0.447] | 0.767 [0.736, 0.798] | 0.667 [0.633, 0.701] | 0.511 [0.477, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 166 | 230 | 82 | 270 |
| small ResNet, mean pool | 164 | 232 | 82 | 270 |
