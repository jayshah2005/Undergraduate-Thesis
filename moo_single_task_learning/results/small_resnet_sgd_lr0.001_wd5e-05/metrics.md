# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.900 [0.887, 0.913] |
| six-head small ResNet, SGD, MGDA | 0.863 [0.847, 0.878] |
| six-head small ResNet, SGD, MGDA-GN | 0.864 [0.848, 0.878] |
| six-head small ResNet, SGD, MGDA-LN | 0.863 [0.849, 0.877] |
| six-head small ResNet, SGD, MGDA-LGN | 0.892 [0.879, 0.904] |
| six-head small ResNet, SGD, SVD-PGA | 0.886 [0.872, 0.898] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.879 [0.865, 0.892] |
| six-head small ResNet, SGD, UPGrad | 0.873 [0.860, 0.885] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.952 | 0.952 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.864 | 0.874 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.960 | 0.952 |
| six-head small ResNet, SGD, LS | Vidal | 0.824 | 0.821 |
| six-head small ResNet, SGD, MGDA | Baco | 0.940 | 0.971 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.824 | 0.780 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.936 | 0.971 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.752 | 0.743 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.923 | 0.958 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.808 | 0.795 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.972 | 0.917 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.752 | 0.783 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.956 | 0.992 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.888 | 0.705 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.836 | 0.950 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.772 | 0.862 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.972 | 0.996 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.832 | 0.800 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.976 | 0.961 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.788 | 0.814 |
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
| six-head small ResNet, SGD, LS | Baco | 236 | 0 | 8 | 4 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 216 | 2 | 32 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, LS | Vidal | 12 | 30 | 2 | 206 |
| six-head small ResNet, SGD, MGDA | Baco | 233 | 0 | 0 | 15 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 206 | 2 | 42 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 8 | 234 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 7 | 50 | 5 | 188 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 229 | 0 | 15 | 4 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 202 | 6 | 42 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 1 | 243 | 6 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 10 | 51 | 1 | 188 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 237 | 1 | 4 | 6 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 222 | 6 | 22 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 38 | 209 | 3 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 2 | 54 | 1 | 193 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 241 | 0 | 6 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 208 | 3 | 39 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 244 | 5 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 1 | 51 | 1 | 197 |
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
| six-head small ResNet, SGD, LS | 0.610 [0.590, 0.628] | 0.749 [0.714, 0.784] | 0.538 [0.513, 0.560] | 0.456 [0.438, 0.472] | 0.567 [0.545, 0.588] |
| six-head small ResNet, SGD, MGDA | 0.584 [0.564, 0.603] | 0.529 [0.494, 0.565] | 0.613 [0.588, 0.637] | 0.414 [0.392, 0.436] | 0.465 [0.440, 0.490] |
| six-head small ResNet, SGD, MGDA-GN | 0.543 [0.523, 0.561] | 0.733 [0.698, 0.769] | 0.444 [0.420, 0.467] | 0.406 [0.390, 0.421] | 0.522 [0.501, 0.543] |
| six-head small ResNet, SGD, MGDA-LN | 0.606 [0.591, 0.620] | 0.694 [0.674, 0.718] | 0.560 [0.542, 0.578] | 0.449 [0.436, 0.462] | 0.545 [0.530, 0.561] |
| six-head small ResNet, SGD, MGDA-LGN | 0.567 [0.547, 0.587] | 0.722 [0.686, 0.757] | 0.487 [0.460, 0.513] | 0.421 [0.404, 0.438] | 0.532 [0.510, 0.552] |
| six-head small ResNet, SGD, SVD-PGA | 0.555 [0.535, 0.574] | 0.753 [0.718, 0.784] | 0.452 [0.428, 0.475] | 0.416 [0.400, 0.430] | 0.536 [0.515, 0.554] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.533 [0.515, 0.552] | 0.722 [0.682, 0.757] | 0.436 [0.414, 0.458] | 0.398 [0.383, 0.413] | 0.513 [0.492, 0.534] |
| six-head small ResNet, SGD, UPGrad | 0.580 [0.567, 0.594] | 0.706 [0.690, 0.722] | 0.515 [0.497, 0.533] | 0.430 [0.419, 0.441] | 0.534 [0.522, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 191 | 64 | 228 | 265 |
| six-head small ResNet, SGD, MGDA | 135 | 120 | 191 | 302 |
| six-head small ResNet, SGD, MGDA-GN | 187 | 68 | 274 | 219 |
| six-head small ResNet, SGD, MGDA-LN | 177 | 78 | 217 | 276 |
| six-head small ResNet, SGD, MGDA-LGN | 184 | 71 | 253 | 240 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 63 | 270 | 223 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 71 | 278 | 215 |
| six-head small ResNet, SGD, UPGrad | 180 | 75 | 239 | 254 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.703 [0.688, 0.717] | 0.746 [0.711, 0.781] | 0.689 [0.673, 0.704] | 0.453 [0.435, 0.469] | 0.563 [0.542, 0.584] |
| six-head small ResNet, SGD, MGDA | 0.686 [0.671, 0.701] | 0.527 [0.492, 0.562] | 0.741 [0.725, 0.756] | 0.413 [0.391, 0.435] | 0.463 [0.438, 0.489] |
| six-head small ResNet, SGD, MGDA-GN | 0.615 [0.599, 0.631] | 0.730 [0.699, 0.766] | 0.575 [0.557, 0.594] | 0.373 [0.358, 0.387] | 0.493 [0.474, 0.513] |
| six-head small ResNet, SGD, MGDA-LN | 0.686 [0.673, 0.699] | 0.691 [0.668, 0.715] | 0.685 [0.670, 0.701] | 0.431 [0.416, 0.445] | 0.531 [0.514, 0.547] |
| six-head small ResNet, SGD, MGDA-LGN | 0.633 [0.616, 0.649] | 0.719 [0.684, 0.754] | 0.604 [0.585, 0.624] | 0.385 [0.369, 0.401] | 0.501 [0.480, 0.522] |
| six-head small ResNet, SGD, SVD-PGA | 0.628 [0.612, 0.644] | 0.750 [0.719, 0.785] | 0.586 [0.567, 0.604] | 0.385 [0.371, 0.400] | 0.509 [0.490, 0.528] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.609 [0.593, 0.625] | 0.719 [0.684, 0.754] | 0.571 [0.553, 0.589] | 0.367 [0.351, 0.382] | 0.485 [0.465, 0.505] |
| six-head small ResNet, SGD, UPGrad | 0.665 [0.653, 0.677] | 0.703 [0.688, 0.719] | 0.652 [0.637, 0.668] | 0.411 [0.400, 0.423] | 0.519 [0.506, 0.530] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 191 | 65 | 231 | 511 |
| six-head small ResNet, SGD, MGDA | 135 | 121 | 192 | 550 |
| six-head small ResNet, SGD, MGDA-GN | 187 | 69 | 315 | 427 |
| six-head small ResNet, SGD, MGDA-LN | 177 | 79 | 234 | 508 |
| six-head small ResNet, SGD, MGDA-LGN | 184 | 72 | 294 | 448 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 64 | 307 | 435 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 72 | 318 | 424 |
| six-head small ResNet, SGD, UPGrad | 180 | 76 | 258 | 484 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.690 [0.680, 0.700] | 0.673 [0.661, 0.686] | 0.720 [0.704, 0.740] | 0.809 [0.800, 0.820] | 0.735 [0.726, 0.745] |
| six-head small ResNet, SGD, MGDA | 0.677 [0.661, 0.693] | 0.677 [0.655, 0.697] | 0.679 [0.654, 0.704] | 0.788 [0.774, 0.802] | 0.728 [0.712, 0.743] |
| six-head small ResNet, SGD, MGDA-GN | 0.664 [0.650, 0.677] | 0.695 [0.680, 0.710] | 0.609 [0.584, 0.634] | 0.759 [0.747, 0.771] | 0.726 [0.714, 0.736] |
| six-head small ResNet, SGD, MGDA-LN | 0.662 [0.647, 0.677] | 0.673 [0.655, 0.692] | 0.643 [0.620, 0.665] | 0.769 [0.756, 0.782] | 0.718 [0.704, 0.732] |
| six-head small ResNet, SGD, MGDA-LGN | 0.681 [0.666, 0.695] | 0.655 [0.636, 0.672] | 0.729 [0.704, 0.751] | 0.810 [0.795, 0.824] | 0.724 [0.709, 0.737] |
| six-head small ResNet, SGD, SVD-PGA | 0.675 [0.660, 0.690] | 0.667 [0.647, 0.686] | 0.690 [0.668, 0.712] | 0.791 [0.779, 0.804] | 0.724 [0.709, 0.738] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.668 [0.653, 0.682] | 0.705 [0.688, 0.722] | 0.604 [0.579, 0.629] | 0.758 [0.746, 0.771] | 0.731 [0.717, 0.743] |
| six-head small ResNet, SGD, UPGrad | 0.671 [0.657, 0.684] | 0.615 [0.600, 0.631] | 0.770 [0.748, 0.792] | 0.825 [0.810, 0.841] | 0.705 [0.691, 0.718] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 429 | 208 | 101 | 260 |
| six-head small ResNet, SGD, MGDA | 431 | 206 | 116 | 245 |
| six-head small ResNet, SGD, MGDA-GN | 443 | 194 | 141 | 220 |
| six-head small ResNet, SGD, MGDA-LN | 429 | 208 | 129 | 232 |
| six-head small ResNet, SGD, MGDA-LGN | 417 | 220 | 98 | 263 |
| six-head small ResNet, SGD, SVD-PGA | 425 | 212 | 112 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 449 | 188 | 143 | 218 |
| six-head small ResNet, SGD, UPGrad | 392 | 245 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.602 [0.590, 0.615] | 0.480 [0.462, 0.497] | 0.739 [0.722, 0.756] | 0.674 [0.657, 0.692] | 0.560 [0.545, 0.576] |
| six-head small ResNet, SGD, MGDA | 0.607 [0.588, 0.626] | 0.533 [0.505, 0.561] | 0.690 [0.665, 0.716] | 0.659 [0.638, 0.682] | 0.589 [0.568, 0.612] |
| six-head small ResNet, SGD, MGDA-GN | 0.570 [0.553, 0.586] | 0.520 [0.497, 0.540] | 0.625 [0.599, 0.651] | 0.609 [0.592, 0.628] | 0.561 [0.542, 0.579] |
| six-head small ResNet, SGD, MGDA-LN | 0.572 [0.553, 0.592] | 0.497 [0.470, 0.528] | 0.656 [0.631, 0.682] | 0.619 [0.598, 0.642] | 0.552 [0.527, 0.577] |
| six-head small ResNet, SGD, MGDA-LGN | 0.594 [0.576, 0.611] | 0.462 [0.434, 0.490] | 0.741 [0.719, 0.764] | 0.668 [0.645, 0.692] | 0.546 [0.522, 0.570] |
| six-head small ResNet, SGD, SVD-PGA | 0.590 [0.571, 0.607] | 0.485 [0.457, 0.513] | 0.707 [0.685, 0.730] | 0.651 [0.629, 0.673] | 0.556 [0.532, 0.580] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.578 [0.560, 0.595] | 0.543 [0.520, 0.566] | 0.616 [0.591, 0.642] | 0.614 [0.595, 0.633] | 0.576 [0.557, 0.595] |
| six-head small ResNet, SGD, UPGrad | 0.578 [0.561, 0.595] | 0.391 [0.366, 0.417] | 0.787 [0.761, 0.810] | 0.674 [0.647, 0.702] | 0.495 [0.471, 0.520] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 190 | 206 | 92 | 260 |
| six-head small ResNet, SGD, MGDA | 211 | 185 | 109 | 243 |
| six-head small ResNet, SGD, MGDA-GN | 206 | 190 | 132 | 220 |
| six-head small ResNet, SGD, MGDA-LN | 197 | 199 | 121 | 231 |
| six-head small ResNet, SGD, MGDA-LGN | 183 | 213 | 91 | 261 |
| six-head small ResNet, SGD, SVD-PGA | 192 | 204 | 103 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 215 | 181 | 135 | 217 |
| six-head small ResNet, SGD, UPGrad | 155 | 241 | 75 | 277 |
