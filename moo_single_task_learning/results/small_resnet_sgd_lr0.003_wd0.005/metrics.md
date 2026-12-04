# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.885 [0.868, 0.902] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.895 [0.879, 0.910] |
| six-head small ResNet, SGD, UPGrad | 0.898 [0.886, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.948 | 0.955 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.848 | 0.851 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.936 | 0.975 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.808 | 0.768 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.968 | 0.964 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.860 | 0.830 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.960 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.800 | 0.826 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.976 | 0.968 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.860 | 0.840 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.952 | 0.992 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.804 | 0.798 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 235 | 0 | 0 | 13 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 212 | 3 | 35 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 3 | 234 | 13 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 11 | 34 | 3 | 202 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 240 | 1 | 6 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 215 | 3 | 32 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 238 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 9 | 40 | 1 | 200 |
| six-head small ResNet, SGD, UPGrad | Baco | 242 | 0 | 0 | 6 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 215 | 2 | 33 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 238 | 12 |
| six-head small ResNet, SGD, UPGrad | Vidal | 8 | 41 | 0 | 201 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.555 [0.536, 0.572] | 0.812 [0.780, 0.843] | 0.422 [0.400, 0.444] | 0.421 [0.407, 0.434] | 0.554 [0.537, 0.571] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.584 [0.564, 0.603] | 0.812 [0.776, 0.847] | 0.467 [0.444, 0.489] | 0.440 [0.425, 0.455] | 0.571 [0.550, 0.590] |
| six-head small ResNet, SGD, UPGrad | 0.595 [0.579, 0.611] | 0.780 [0.749, 0.812] | 0.499 [0.481, 0.519] | 0.446 [0.433, 0.460] | 0.568 [0.550, 0.585] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 207 | 48 | 285 | 208 |
| six-head small ResNet, SGD, OSNMF-PGA | 207 | 48 | 263 | 230 |
| six-head small ResNet, SGD, UPGrad | 199 | 56 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.612 [0.598, 0.626] | 0.809 [0.777, 0.840] | 0.544 [0.530, 0.559] | 0.380 [0.368, 0.392] | 0.517 [0.500, 0.533] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.677 [0.661, 0.692] | 0.809 [0.773, 0.844] | 0.632 [0.616, 0.650] | 0.431 [0.415, 0.447] | 0.562 [0.542, 0.582] |
| six-head small ResNet, SGD, UPGrad | 0.693 [0.680, 0.706] | 0.777 [0.746, 0.809] | 0.664 [0.651, 0.678] | 0.444 [0.431, 0.458] | 0.565 [0.548, 0.583] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 207 | 49 | 338 | 404 |
| six-head small ResNet, SGD, OSNMF-PGA | 207 | 49 | 273 | 469 |
| six-head small ResNet, SGD, UPGrad | 199 | 57 | 249 | 493 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.695 [0.680, 0.710] | 0.691 [0.672, 0.710] | 0.704 [0.679, 0.729] | 0.804 [0.791, 0.818] | 0.743 [0.729, 0.756] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.691 [0.681, 0.701] | 0.658 [0.645, 0.672] | 0.751 [0.734, 0.767] | 0.823 [0.813, 0.833] | 0.731 [0.721, 0.741] |
| six-head small ResNet, SGD, UPGrad | 0.680 [0.667, 0.693] | 0.642 [0.625, 0.658] | 0.748 [0.729, 0.767] | 0.818 [0.805, 0.831] | 0.719 [0.706, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 440 | 197 | 107 | 254 |
| six-head small ResNet, SGD, OSNMF-PGA | 419 | 218 | 90 | 271 |
| six-head small ResNet, SGD, UPGrad | 409 | 228 | 91 | 270 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.611 [0.592, 0.631] | 0.513 [0.485, 0.540] | 0.722 [0.696, 0.744] | 0.674 [0.652, 0.698] | 0.582 [0.557, 0.607] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.603 [0.590, 0.616] | 0.455 [0.434, 0.475] | 0.770 [0.753, 0.784] | 0.690 [0.672, 0.706] | 0.548 [0.529, 0.567] |
| six-head small ResNet, SGD, UPGrad | 0.587 [0.571, 0.603] | 0.427 [0.402, 0.452] | 0.767 [0.747, 0.787] | 0.673 [0.650, 0.696] | 0.522 [0.498, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 203 | 193 | 98 | 254 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 216 | 81 | 271 |
| six-head small ResNet, SGD, UPGrad | 169 | 227 | 82 | 270 |
