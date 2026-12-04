# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.799 [0.781, 0.818] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.838 [0.822, 0.855] |
| six-head small ResNet, SGD, UPGrad | 0.876 [0.862, 0.890] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.952 | 0.996 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.804 | 0.605 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.876 | 0.948 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.564 | 0.712 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.895 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.872 | 0.694 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.908 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.676 | 0.722 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.996 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.856 | 0.814 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.900 | 0.970 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.749 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 236 | 0 | 0 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 201 | 11 | 38 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 24 | 219 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 1 | 107 | 1 | 141 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 222 | 0 | 0 | 26 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 218 | 1 | 31 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 15 | 227 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 81 | 0 | 169 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 4 | 9 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 214 | 3 | 33 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 225 | 25 |
| six-head small ResNet, SGD, UPGrad | Vidal | 1 | 49 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.545 [0.531, 0.560] | 0.749 [0.722, 0.773] | 0.440 [0.422, 0.458] | 0.409 [0.398, 0.420] | 0.529 [0.514, 0.544] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.566 [0.549, 0.582] | 0.725 [0.698, 0.753] | 0.483 [0.462, 0.503] | 0.420 [0.407, 0.433] | 0.532 [0.516, 0.549] |
| six-head small ResNet, SGD, UPGrad | 0.570 [0.555, 0.584] | 0.725 [0.698, 0.749] | 0.489 [0.471, 0.505] | 0.423 [0.411, 0.435] | 0.535 [0.519, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 191 | 64 | 276 | 217 |
| six-head small ResNet, SGD, OSNMF-PGA | 185 | 70 | 255 | 238 |
| six-head small ResNet, SGD, UPGrad | 185 | 70 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.634 [0.620, 0.648] | 0.746 [0.719, 0.773] | 0.596 [0.580, 0.612] | 0.389 [0.376, 0.402] | 0.511 [0.495, 0.527] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.660 [0.646, 0.674] | 0.723 [0.695, 0.750] | 0.639 [0.621, 0.655] | 0.408 [0.394, 0.423] | 0.522 [0.504, 0.540] |
| six-head small ResNet, SGD, UPGrad | 0.669 [0.657, 0.681] | 0.723 [0.695, 0.746] | 0.651 [0.637, 0.664] | 0.417 [0.404, 0.430] | 0.529 [0.513, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 191 | 65 | 300 | 442 |
| six-head small ResNet, SGD, OSNMF-PGA | 185 | 71 | 268 | 474 |
| six-head small ResNet, SGD, UPGrad | 185 | 71 | 259 | 483 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.692 [0.676, 0.707] | 0.658 [0.639, 0.677] | 0.753 [0.729, 0.778] | 0.825 [0.809, 0.841] | 0.732 [0.717, 0.746] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.656 [0.643, 0.669] | 0.581 [0.565, 0.597] | 0.789 [0.767, 0.809] | 0.830 [0.814, 0.844] | 0.683 [0.670, 0.697] |
| six-head small ResNet, SGD, UPGrad | 0.667 [0.654, 0.680] | 0.589 [0.571, 0.606] | 0.806 [0.787, 0.825] | 0.843 [0.829, 0.857] | 0.693 [0.680, 0.707] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 419 | 218 | 89 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 370 | 267 | 76 | 285 |
| six-head small ResNet, SGD, UPGrad | 375 | 262 | 70 | 291 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.604 [0.584, 0.626] | 0.455 [0.427, 0.485] | 0.773 [0.744, 0.798] | 0.692 [0.663, 0.723] | 0.549 [0.522, 0.577] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.560 [0.543, 0.576] | 0.338 [0.316, 0.364] | 0.810 [0.787, 0.830] | 0.667 [0.636, 0.698] | 0.449 [0.423, 0.474] |
| six-head small ResNet, SGD, UPGrad | 0.579 [0.561, 0.596] | 0.359 [0.333, 0.384] | 0.827 [0.804, 0.847] | 0.700 [0.670, 0.731] | 0.474 [0.449, 0.500] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 180 | 216 | 80 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 134 | 262 | 67 | 285 |
| six-head small ResNet, SGD, UPGrad | 142 | 254 | 61 | 291 |
