# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.831 [0.814, 0.846] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.783 [0.768, 0.798] |
| six-head small ResNet, SGD, UPGrad | 0.927 [0.917, 0.938] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.835 | 0.981 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.728 | 0.755 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.968 | 0.900 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.792 | 0.715 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.835 | 0.963 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.768 | 0.797 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.912 | 0.750 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.616 | 0.647 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.948 | 0.829 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.960 | 0.984 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.808 | 0.910 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 207 | 17 | 11 | 13 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 182 | 8 | 60 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 1 | 242 | 6 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 3 | 41 | 8 | 198 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 207 | 0 | 14 | 27 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 192 | 20 | 38 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 228 | 19 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 46 | 42 | 154 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 1 | 1 | 0 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 237 | 2 | 11 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 47 | 1 | 202 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.610 [0.596, 0.623] | 0.557 [0.533, 0.580] | 0.637 [0.623, 0.651] | 0.442 [0.428, 0.458] | 0.493 [0.476, 0.510] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.574 [0.560, 0.587] | 0.694 [0.671, 0.718] | 0.511 [0.495, 0.529] | 0.423 [0.412, 0.436] | 0.526 [0.511, 0.542] |
| six-head small ResNet, SGD, UPGrad | 0.591 [0.576, 0.606] | 0.659 [0.635, 0.678] | 0.556 [0.535, 0.574] | 0.434 [0.421, 0.448] | 0.523 [0.508, 0.538] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 142 | 113 | 179 | 314 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 78 | 241 | 252 |
| six-head small ResNet, SGD, UPGrad | 168 | 87 | 219 | 274 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.700 [0.689, 0.710] | 0.555 [0.531, 0.574] | 0.751 [0.739, 0.761] | 0.434 [0.419, 0.450] | 0.487 [0.470, 0.503] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.678 [0.667, 0.689] | 0.691 [0.668, 0.715] | 0.674 [0.662, 0.686] | 0.422 [0.410, 0.435] | 0.524 [0.510, 0.540] |
| six-head small ResNet, SGD, UPGrad | 0.555 [0.539, 0.571] | 0.656 [0.633, 0.676] | 0.520 [0.500, 0.540] | 0.321 [0.309, 0.332] | 0.431 [0.417, 0.445] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 142 | 114 | 185 | 557 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 79 | 242 | 500 |
| six-head small ResNet, SGD, UPGrad | 168 | 88 | 356 | 386 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.665 [0.652, 0.678] | 0.634 [0.617, 0.651] | 0.720 [0.698, 0.742] | 0.800 [0.787, 0.813] | 0.708 [0.694, 0.720] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.692 [0.678, 0.706] | 0.680 [0.661, 0.697] | 0.715 [0.693, 0.737] | 0.808 [0.795, 0.822] | 0.738 [0.725, 0.751] |
| six-head small ResNet, SGD, UPGrad | 0.659 [0.644, 0.674] | 0.571 [0.551, 0.592] | 0.814 [0.792, 0.837] | 0.845 [0.828, 0.862] | 0.682 [0.665, 0.698] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 404 | 233 | 101 | 260 |
| six-head small ResNet, SGD, OSNMF-PGA | 433 | 204 | 103 | 258 |
| six-head small ResNet, SGD, UPGrad | 364 | 273 | 67 | 294 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.574 [0.556, 0.590] | 0.427 [0.402, 0.452] | 0.739 [0.716, 0.761] | 0.648 [0.623, 0.670] | 0.514 [0.490, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.604 [0.587, 0.622] | 0.490 [0.462, 0.518] | 0.733 [0.710, 0.756] | 0.674 [0.651, 0.696] | 0.567 [0.543, 0.590] |
| six-head small ResNet, SGD, UPGrad | 0.566 [0.545, 0.584] | 0.326 [0.295, 0.356] | 0.835 [0.812, 0.858] | 0.690 [0.652, 0.727] | 0.443 [0.408, 0.476] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 169 | 227 | 92 | 260 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 202 | 94 | 258 |
| six-head small ResNet, SGD, UPGrad | 129 | 267 | 58 | 294 |
