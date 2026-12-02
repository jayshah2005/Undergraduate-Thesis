# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.833 [0.816, 0.850] |
| six-head small ResNet, SGD, UPGrad | 0.882 [0.869, 0.895] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.883 | 0.995 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.876 | 0.691 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.900 | 0.987 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.672 | 0.721 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 0.992 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.868 | 0.819 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.876 | 0.978 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.792 | 0.759 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 219 | 0 | 0 | 29 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 219 | 3 | 28 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 17 | 225 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 81 | 0 | 168 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 0 | 1 | 1 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 217 | 2 | 31 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 219 | 31 |
| six-head small ResNet, SGD, UPGrad | Vidal | 2 | 48 | 2 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.578 [0.561, 0.595] | 0.706 [0.678, 0.733] | 0.511 [0.489, 0.533] | 0.428 [0.413, 0.442] | 0.533 [0.515, 0.550] |
| six-head small ResNet, SGD, UPGrad | 0.611 [0.596, 0.626] | 0.624 [0.596, 0.655] | 0.604 [0.588, 0.621] | 0.449 [0.434, 0.465] | 0.522 [0.503, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 75 | 241 | 252 |
| six-head small ResNet, SGD, UPGrad | 159 | 96 | 195 | 298 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.677 [0.664, 0.691] | 0.703 [0.672, 0.734] | 0.668 [0.654, 0.683] | 0.423 [0.408, 0.438] | 0.528 [0.509, 0.547] |
| six-head small ResNet, SGD, UPGrad | 0.690 [0.677, 0.703] | 0.621 [0.594, 0.652] | 0.714 [0.701, 0.728] | 0.429 [0.412, 0.445] | 0.507 [0.487, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 76 | 246 | 496 |
| six-head small ResNet, SGD, UPGrad | 159 | 97 | 212 | 530 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.666 [0.653, 0.679] | 0.626 [0.609, 0.642] | 0.737 [0.715, 0.759] | 0.808 [0.794, 0.822] | 0.706 [0.692, 0.719] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.655, 0.680] | 0.619 [0.603, 0.634] | 0.756 [0.737, 0.776] | 0.817 [0.804, 0.830] | 0.704 [0.692, 0.717] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 399 | 238 | 95 | 266 |
| six-head small ResNet, SGD, UPGrad | 394 | 243 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.571 [0.553, 0.587] | 0.409 [0.384, 0.434] | 0.753 [0.730, 0.776] | 0.651 [0.625, 0.675] | 0.502 [0.477, 0.526] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.556, 0.588] | 0.391 [0.366, 0.417] | 0.776 [0.756, 0.795] | 0.662 [0.638, 0.687] | 0.492 [0.468, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 234 | 87 | 265 |
| six-head small ResNet, SGD, UPGrad | 155 | 241 | 79 | 273 |
