# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.895 [0.880, 0.910] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.814 [0.800, 0.829] |
| six-head small ResNet, SGD, UPGrad | 0.849 [0.833, 0.865] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.960 | 0.835 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.876 | 0.952 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.956 | 0.968 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.788 | 0.835 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.847 | 0.837 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.760 | 0.844 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.976 | 0.957 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.672 | 0.629 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.798 | 0.943 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.900 | 0.776 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.908 | 0.978 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.788 | 0.741 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 238 | 0 | 2 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 5 | 219 | 5 | 21 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 0 | 239 | 10 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 41 | 11 | 1 | 197 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 210 | 1 | 0 | 37 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 190 | 4 | 56 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 244 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 41 | 34 | 7 | 168 |
| six-head small ResNet, SGD, UPGrad | Baco | 198 | 12 | 2 | 36 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1 | 225 | 0 | 24 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 14 | 227 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 11 | 39 | 3 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.619 [0.604, 0.634] | 0.635 [0.612, 0.659] | 0.611 [0.592, 0.629] | 0.458 [0.443, 0.473] | 0.532 [0.515, 0.549] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.575 [0.560, 0.590] | 0.675 [0.655, 0.694] | 0.523 [0.503, 0.542] | 0.423 [0.411, 0.435] | 0.520 [0.506, 0.533] |
| six-head small ResNet, SGD, UPGrad | 0.590 [0.579, 0.600] | 0.671 [0.655, 0.686] | 0.548 [0.533, 0.562] | 0.434 [0.424, 0.444] | 0.527 [0.516, 0.537] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 162 | 93 | 192 | 301 |
| six-head small ResNet, SGD, OSNMF-PGA | 172 | 83 | 235 | 258 |
| six-head small ResNet, SGD, UPGrad | 171 | 84 | 223 | 270 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.617 [0.602, 0.632] | 0.633 [0.609, 0.656] | 0.612 [0.593, 0.631] | 0.360 [0.346, 0.374] | 0.459 [0.443, 0.476] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.643 [0.629, 0.657] | 0.672 [0.652, 0.691] | 0.633 [0.615, 0.652] | 0.387 [0.375, 0.401] | 0.491 [0.477, 0.506] |
| six-head small ResNet, SGD, UPGrad | 0.584 [0.571, 0.597] | 0.672 [0.656, 0.688] | 0.554 [0.536, 0.570] | 0.342 [0.332, 0.352] | 0.453 [0.442, 0.464] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 162 | 94 | 288 | 454 |
| six-head small ResNet, SGD, OSNMF-PGA | 172 | 84 | 272 | 470 |
| six-head small ResNet, SGD, UPGrad | 172 | 84 | 331 | 411 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.641 [0.624, 0.659] | 0.589 [0.568, 0.611] | 0.734 [0.704, 0.762] | 0.796 [0.777, 0.814] | 0.677 [0.659, 0.695] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.651 [0.636, 0.666] | 0.623 [0.606, 0.642] | 0.701 [0.670, 0.726] | 0.786 [0.769, 0.802] | 0.695 [0.681, 0.709] |
| six-head small ResNet, SGD, UPGrad | 0.665 [0.649, 0.681] | 0.662 [0.642, 0.683] | 0.670 [0.645, 0.695] | 0.780 [0.766, 0.794] | 0.716 [0.701, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 375 | 262 | 96 | 265 |
| six-head small ResNet, SGD, OSNMF-PGA | 397 | 240 | 108 | 253 |
| six-head small ResNet, SGD, UPGrad | 422 | 215 | 119 | 242 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.547 [0.527, 0.568] | 0.366 [0.338, 0.396] | 0.750 [0.722, 0.778] | 0.622 [0.590, 0.658] | 0.461 [0.432, 0.492] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.551 [0.531, 0.570] | 0.402 [0.374, 0.427] | 0.719 [0.690, 0.747] | 0.616 [0.587, 0.645] | 0.486 [0.460, 0.510] |
| six-head small ResNet, SGD, UPGrad | 0.579 [0.559, 0.599] | 0.485 [0.455, 0.515] | 0.685 [0.659, 0.710] | 0.634 [0.609, 0.657] | 0.549 [0.523, 0.575] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 145 | 251 | 88 | 264 |
| six-head small ResNet, SGD, OSNMF-PGA | 159 | 237 | 99 | 253 |
| six-head small ResNet, SGD, UPGrad | 192 | 204 | 111 | 241 |
