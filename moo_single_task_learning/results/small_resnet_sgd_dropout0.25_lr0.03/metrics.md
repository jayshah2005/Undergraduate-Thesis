# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.751 [0.734, 0.766] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.817 [0.802, 0.832] |
| six-head small ResNet, SGD, UPGrad | 0.884 [0.869, 0.899] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.827 | 0.976 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.660 | 0.767 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.792 | 0.789 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.724 | 0.562 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.931 | 0.991 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.852 | 0.672 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.940 | 0.897 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.544 | 0.731 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.960 | 0.905 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.788 | 0.966 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.924 | 0.955 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.864 | 0.747 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 205 | 1 | 28 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 165 | 10 | 75 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 0 | 198 | 52 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 5 | 49 | 15 | 181 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 231 | 0 | 12 | 5 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 213 | 2 | 35 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 4 | 235 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 100 | 13 | 136 |
| six-head small ResNet, SGD, UPGrad | Baco | 238 | 0 | 6 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 197 | 3 | 50 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 231 | 19 |
| six-head small ResNet, SGD, UPGrad | Vidal | 25 | 7 | 2 | 216 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.631 [0.615, 0.646] | 0.533 [0.506, 0.557] | 0.682 [0.663, 0.700] | 0.464 [0.445, 0.483] | 0.496 [0.476, 0.516] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.622 [0.611, 0.632] | 0.710 [0.690, 0.725] | 0.576 [0.564, 0.590] | 0.464 [0.454, 0.474] | 0.561 [0.549, 0.571] |
| six-head small ResNet, SGD, UPGrad | 0.607 [0.596, 0.618] | 0.671 [0.655, 0.682] | 0.574 [0.560, 0.588] | 0.449 [0.439, 0.459] | 0.538 [0.527, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 136 | 119 | 157 | 336 |
| six-head small ResNet, SGD, OSNMF-PGA | 181 | 74 | 209 | 284 |
| six-head small ResNet, SGD, UPGrad | 171 | 84 | 210 | 283 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.720 [0.708, 0.732] | 0.531 [0.504, 0.555] | 0.786 [0.772, 0.799] | 0.461 [0.441, 0.481] | 0.494 [0.473, 0.513] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.713 [0.704, 0.721] | 0.707 [0.688, 0.723] | 0.716 [0.706, 0.725] | 0.462 [0.451, 0.472] | 0.559 [0.547, 0.569] |
| six-head small ResNet, SGD, UPGrad | 0.598 [0.585, 0.611] | 0.668 [0.652, 0.680] | 0.574 [0.558, 0.592] | 0.351 [0.342, 0.361] | 0.460 [0.450, 0.471] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 136 | 120 | 159 | 583 |
| six-head small ResNet, SGD, OSNMF-PGA | 181 | 75 | 211 | 531 |
| six-head small ResNet, SGD, UPGrad | 171 | 85 | 316 | 426 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.683 [0.668, 0.697] | 0.666 [0.648, 0.681] | 0.715 [0.687, 0.742] | 0.805 [0.788, 0.821] | 0.729 [0.715, 0.741] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.676 [0.661, 0.691] | 0.648 [0.633, 0.666] | 0.726 [0.698, 0.753] | 0.807 [0.790, 0.824] | 0.719 [0.705, 0.732] |
| six-head small ResNet, SGD, UPGrad | 0.679 [0.667, 0.692] | 0.617 [0.603, 0.631] | 0.789 [0.767, 0.814] | 0.838 [0.822, 0.854] | 0.711 [0.699, 0.723] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 424 | 213 | 103 | 258 |
| six-head small ResNet, SGD, OSNMF-PGA | 413 | 224 | 99 | 262 |
| six-head small ResNet, SGD, UPGrad | 393 | 244 | 76 | 285 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.594 [0.575, 0.612] | 0.470 [0.447, 0.495] | 0.733 [0.705, 0.761] | 0.664 [0.637, 0.692] | 0.550 [0.528, 0.572] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.583 [0.563, 0.602] | 0.442 [0.414, 0.467] | 0.741 [0.713, 0.770] | 0.658 [0.630, 0.685] | 0.529 [0.503, 0.552] |
| six-head small ResNet, SGD, UPGrad | 0.586 [0.568, 0.603] | 0.389 [0.366, 0.412] | 0.807 [0.781, 0.830] | 0.694 [0.665, 0.724] | 0.498 [0.475, 0.522] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 186 | 210 | 94 | 258 |
| six-head small ResNet, SGD, OSNMF-PGA | 175 | 221 | 91 | 261 |
| six-head small ResNet, SGD, UPGrad | 154 | 242 | 68 | 284 |
