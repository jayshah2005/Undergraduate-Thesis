# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.847 [0.831, 0.863] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.842 [0.825, 0.858] |
| six-head small ResNet, SGD, UPGrad | 0.900 [0.889, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.815 | 1.000 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.912 | 0.763 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.964 | 0.909 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.696 | 0.750 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.940 | 0.991 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.792 | 0.715 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.948 | 0.871 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.688 | 0.804 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.929 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.856 | 0.892 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.996 | 0.899 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.877 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 202 | 11 | 0 | 35 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 228 | 8 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0 | 60 | 16 | 174 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 233 | 0 | 15 | 0 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 198 | 16 | 36 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 7 | 237 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 2 | 72 | 4 | 172 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 9 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 214 | 13 | 23 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 249 | 1 |
| six-head small ResNet, SGD, UPGrad | Vidal | 18 | 26 | 6 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.596 [0.582, 0.612] | 0.694 [0.667, 0.722] | 0.546 [0.527, 0.564] | 0.441 [0.427, 0.456] | 0.540 [0.521, 0.558] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.541 [0.524, 0.557] | 0.729 [0.702, 0.757] | 0.444 [0.422, 0.465] | 0.404 [0.391, 0.417] | 0.520 [0.504, 0.536] |
| six-head small ResNet, SGD, UPGrad | 0.615 [0.602, 0.630] | 0.745 [0.722, 0.769] | 0.548 [0.531, 0.564] | 0.460 [0.448, 0.473] | 0.569 [0.554, 0.585] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 177 | 78 | 224 | 269 |
| six-head small ResNet, SGD, OSNMF-PGA | 186 | 69 | 274 | 219 |
| six-head small ResNet, SGD, UPGrad | 190 | 65 | 223 | 270 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.694 [0.682, 0.707] | 0.691 [0.664, 0.719] | 0.695 [0.682, 0.709] | 0.439 [0.425, 0.455] | 0.537 [0.519, 0.555] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.622 [0.606, 0.637] | 0.727 [0.699, 0.750] | 0.586 [0.566, 0.605] | 0.377 [0.364, 0.390] | 0.497 [0.480, 0.512] |
| six-head small ResNet, SGD, UPGrad | 0.661 [0.647, 0.675] | 0.742 [0.715, 0.766] | 0.633 [0.617, 0.650] | 0.411 [0.398, 0.425] | 0.529 [0.513, 0.546] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 177 | 79 | 226 | 516 |
| six-head small ResNet, SGD, OSNMF-PGA | 186 | 70 | 307 | 435 |
| six-head small ResNet, SGD, UPGrad | 190 | 66 | 272 | 470 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.643 [0.628, 0.658] | 0.617 [0.598, 0.636] | 0.690 [0.665, 0.715] | 0.778 [0.763, 0.794] | 0.688 [0.673, 0.703] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.678 [0.663, 0.692] | 0.669 [0.651, 0.684] | 0.695 [0.670, 0.720] | 0.795 [0.781, 0.808] | 0.726 [0.713, 0.739] |
| six-head small ResNet, SGD, UPGrad | 0.657 [0.643, 0.671] | 0.576 [0.557, 0.593] | 0.801 [0.778, 0.823] | 0.836 [0.820, 0.852] | 0.682 [0.667, 0.697] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 393 | 244 | 112 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 426 | 211 | 110 | 251 |
| six-head small ResNet, SGD, UPGrad | 367 | 270 | 72 | 289 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.560 [0.543, 0.579] | 0.437 [0.412, 0.462] | 0.699 [0.673, 0.724] | 0.620 [0.598, 0.644] | 0.513 [0.490, 0.536] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.575, 0.608] | 0.485 [0.462, 0.510] | 0.710 [0.685, 0.733] | 0.653 [0.632, 0.676] | 0.557 [0.536, 0.579] |
| six-head small ResNet, SGD, UPGrad | 0.567 [0.549, 0.584] | 0.343 [0.318, 0.366] | 0.818 [0.795, 0.841] | 0.680 [0.649, 0.712] | 0.456 [0.431, 0.482] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 173 | 223 | 106 | 246 |
| six-head small ResNet, SGD, OSNMF-PGA | 192 | 204 | 102 | 250 |
| six-head small ResNet, SGD, UPGrad | 136 | 260 | 64 | 288 |
