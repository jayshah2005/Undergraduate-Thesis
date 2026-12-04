# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.869 [0.854, 0.884] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.855 [0.841, 0.869] |
| six-head small ResNet, SGD, UPGrad | 0.877 [0.861, 0.893] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.851 | 0.981 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.752 | 0.908 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.972 | 0.938 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.900 | 0.710 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.923 | 0.954 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.884 | 0.850 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.980 | 0.839 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.632 | 0.767 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.968 | 0.913 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.828 | 0.908 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.876 | 0.973 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.836 | 0.741 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 211 | 0 | 10 | 27 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 188 | 2 | 60 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 2 | 0 | 243 | 5 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 2 | 19 | 4 | 225 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 229 | 0 | 2 | 17 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 1 | 221 | 2 | 26 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 245 | 5 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 10 | 39 | 43 | 158 |
| six-head small ResNet, SGD, UPGrad | Baco | 240 | 0 | 4 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1 | 207 | 2 | 40 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 2 | 219 | 29 |
| six-head small ResNet, SGD, UPGrad | Vidal | 22 | 19 | 0 | 209 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.591 [0.578, 0.603] | 0.651 [0.627, 0.671] | 0.560 [0.546, 0.574] | 0.433 [0.421, 0.445] | 0.520 [0.505, 0.534] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.594 [0.579, 0.608] | 0.635 [0.612, 0.659] | 0.572 [0.554, 0.590] | 0.434 [0.420, 0.449] | 0.516 [0.500, 0.532] |
| six-head small ResNet, SGD, UPGrad | 0.578 [0.559, 0.594] | 0.576 [0.549, 0.600] | 0.578 [0.554, 0.600] | 0.414 [0.397, 0.430] | 0.482 [0.463, 0.499] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 166 | 89 | 217 | 276 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 93 | 211 | 282 |
| six-head small ResNet, SGD, UPGrad | 147 | 108 | 208 | 285 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.691 [0.681, 0.700] | 0.648 [0.625, 0.668] | 0.706 [0.697, 0.716] | 0.432 [0.420, 0.444] | 0.519 [0.503, 0.532] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.679 [0.666, 0.692] | 0.633 [0.609, 0.656] | 0.695 [0.679, 0.712] | 0.418 [0.402, 0.432] | 0.503 [0.485, 0.519] |
| six-head small ResNet, SGD, UPGrad | 0.650 [0.633, 0.665] | 0.574 [0.547, 0.598] | 0.677 [0.655, 0.695] | 0.380 [0.361, 0.397] | 0.457 [0.438, 0.476] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 166 | 90 | 218 | 524 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 94 | 226 | 516 |
| six-head small ResNet, SGD, UPGrad | 147 | 109 | 240 | 502 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.675 [0.661, 0.689] | 0.677 [0.661, 0.692] | 0.673 [0.645, 0.698] | 0.785 [0.771, 0.800] | 0.727 [0.715, 0.740] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.664 [0.650, 0.678] | 0.655 [0.639, 0.672] | 0.681 [0.657, 0.706] | 0.784 [0.771, 0.797] | 0.713 [0.701, 0.726] |
| six-head small ResNet, SGD, UPGrad | 0.674 [0.657, 0.690] | 0.708 [0.688, 0.725] | 0.615 [0.582, 0.648] | 0.764 [0.749, 0.781] | 0.735 [0.721, 0.748] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 431 | 206 | 118 | 243 |
| six-head small ResNet, SGD, OSNMF-PGA | 417 | 220 | 115 | 246 |
| six-head small ResNet, SGD, UPGrad | 451 | 186 | 139 | 222 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.582 [0.563, 0.599] | 0.485 [0.460, 0.508] | 0.690 [0.662, 0.716] | 0.638 [0.613, 0.661] | 0.551 [0.528, 0.572] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.579 [0.563, 0.595] | 0.472 [0.449, 0.495] | 0.699 [0.676, 0.724] | 0.638 [0.617, 0.660] | 0.543 [0.522, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.584 [0.563, 0.606] | 0.543 [0.515, 0.571] | 0.631 [0.597, 0.662] | 0.623 [0.599, 0.647] | 0.580 [0.556, 0.603] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 192 | 204 | 109 | 243 |
| six-head small ResNet, SGD, OSNMF-PGA | 187 | 209 | 106 | 246 |
| six-head small ResNet, SGD, UPGrad | 215 | 181 | 130 | 222 |
