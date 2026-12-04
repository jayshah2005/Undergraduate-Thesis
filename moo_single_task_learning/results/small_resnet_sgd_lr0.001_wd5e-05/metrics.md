# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.886 [0.872, 0.898] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.879 [0.865, 0.892] |
| six-head small ResNet, SGD, UPGrad | 0.873 [0.860, 0.885] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.988 | 0.980 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.796 | 0.806 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.968 | 0.984 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.792 | 0.776 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.984 | 0.968 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.800 | 0.791 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.972 | 0.972 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.760 | 0.782 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.927 | 0.950 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.836 | 0.843 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.932 | 0.943 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.796 | 0.762 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 245 | 0 | 0 | 3 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 199 | 4 | 47 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 5 | 47 | 0 | 198 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 200 | 6 | 44 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 243 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 52 | 0 | 190 |
| six-head small ResNet, SGD, UPGrad | Baco | 230 | 0 | 9 | 9 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 209 | 5 | 36 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 233 | 17 |
| six-head small ResNet, SGD, UPGrad | Vidal | 12 | 39 | 0 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.555 [0.535, 0.574] | 0.753 [0.718, 0.784] | 0.452 [0.428, 0.475] | 0.416 [0.400, 0.430] | 0.536 [0.515, 0.554] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.533 [0.515, 0.552] | 0.722 [0.682, 0.757] | 0.436 [0.414, 0.458] | 0.398 [0.383, 0.413] | 0.513 [0.492, 0.534] |
| six-head small ResNet, SGD, UPGrad | 0.580 [0.567, 0.594] | 0.706 [0.690, 0.722] | 0.515 [0.497, 0.533] | 0.430 [0.419, 0.441] | 0.534 [0.522, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 192 | 63 | 270 | 223 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 71 | 278 | 215 |
| six-head small ResNet, SGD, UPGrad | 180 | 75 | 239 | 254 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.628 [0.612, 0.644] | 0.750 [0.719, 0.785] | 0.586 [0.567, 0.604] | 0.385 [0.371, 0.400] | 0.509 [0.490, 0.528] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.609 [0.593, 0.625] | 0.719 [0.684, 0.754] | 0.571 [0.553, 0.589] | 0.367 [0.351, 0.382] | 0.485 [0.465, 0.505] |
| six-head small ResNet, SGD, UPGrad | 0.665 [0.653, 0.677] | 0.703 [0.688, 0.719] | 0.652 [0.637, 0.668] | 0.411 [0.400, 0.423] | 0.519 [0.506, 0.530] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 192 | 64 | 307 | 435 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 72 | 318 | 424 |
| six-head small ResNet, SGD, UPGrad | 180 | 76 | 258 | 484 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.675 [0.660, 0.690] | 0.667 [0.647, 0.686] | 0.690 [0.668, 0.712] | 0.791 [0.779, 0.804] | 0.724 [0.709, 0.738] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.668 [0.653, 0.682] | 0.705 [0.688, 0.722] | 0.604 [0.579, 0.629] | 0.758 [0.746, 0.771] | 0.731 [0.717, 0.743] |
| six-head small ResNet, SGD, UPGrad | 0.671 [0.657, 0.684] | 0.615 [0.600, 0.631] | 0.770 [0.748, 0.792] | 0.825 [0.810, 0.841] | 0.705 [0.691, 0.718] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 425 | 212 | 112 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 449 | 188 | 143 | 218 |
| six-head small ResNet, SGD, UPGrad | 392 | 245 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.590 [0.571, 0.607] | 0.485 [0.457, 0.513] | 0.707 [0.685, 0.730] | 0.651 [0.629, 0.673] | 0.556 [0.532, 0.580] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.578 [0.560, 0.595] | 0.543 [0.520, 0.566] | 0.616 [0.591, 0.642] | 0.614 [0.595, 0.633] | 0.576 [0.557, 0.595] |
| six-head small ResNet, SGD, UPGrad | 0.578 [0.561, 0.595] | 0.391 [0.366, 0.417] | 0.787 [0.761, 0.810] | 0.674 [0.647, 0.702] | 0.495 [0.471, 0.520] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 192 | 204 | 103 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 215 | 181 | 135 | 217 |
| six-head small ResNet, SGD, UPGrad | 155 | 241 | 75 | 277 |
