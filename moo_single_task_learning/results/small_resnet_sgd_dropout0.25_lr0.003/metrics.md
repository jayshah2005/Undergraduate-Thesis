# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.917 [0.907, 0.927] |
| six-head small ResNet, SGD, MGDA | 0.861 [0.846, 0.876] |
| six-head small ResNet, SGD, MGDA-LN | 0.888 [0.874, 0.901] |
| six-head small ResNet, SGD, MGDA-LGN | 0.870 [0.855, 0.885] |
| six-head small ResNet, SGD, SVD-PGA | 0.870 [0.854, 0.885] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.877 [0.862, 0.891] |
| six-head small ResNet, SGD, UPGrad | 0.923 [0.909, 0.937] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.988 | 0.988 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.956 | 0.813 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.924 | 0.996 |
| six-head small ResNet, SGD, LS | Vidal | 0.800 | 0.893 |
| six-head small ResNet, SGD, MGDA | Baco | 0.948 | 0.983 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.756 | 0.784 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.927 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.772 | 0.751 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.988 | 0.961 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.824 | 0.814 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.952 | 0.975 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.788 | 0.801 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.923 | 0.950 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.824 | 0.848 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.948 | 0.894 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.784 | 0.787 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.931 | 0.951 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.820 | 0.830 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.952 | 0.960 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.776 | 0.746 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.984 | 0.957 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.796 | 0.809 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.964 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.768 | 0.774 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.931 | 0.979 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.892 | 0.914 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.976 | 0.984 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.892 | 0.826 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 245 | 0 | 0 | 3 |
| six-head small ResNet, SGD, LS | Cab Franc | 1 | 239 | 1 | 9 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 7 | 231 | 12 |
| six-head small ResNet, SGD, LS | Vidal | 2 | 48 | 0 | 200 |
| six-head small ResNet, SGD, MGDA | Baco | 235 | 1 | 6 | 6 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 189 | 9 | 52 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 2 | 242 | 6 |
| six-head small ResNet, SGD, MGDA | Vidal | 4 | 49 | 4 | 193 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 245 | 0 | 1 | 2 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 1 | 206 | 5 | 38 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 3 | 238 | 9 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 9 | 44 | 0 | 197 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 229 | 0 | 16 | 3 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 206 | 6 | 38 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 237 | 12 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 12 | 36 | 6 | 196 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 231 | 0 | 0 | 17 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 205 | 6 | 39 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 1 | 238 | 10 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 11 | 41 | 4 | 194 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 244 | 0 | 4 | 0 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 199 | 4 | 47 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 11 | 46 | 1 | 192 |
| six-head small ResNet, SGD, UPGrad | Baco | 231 | 0 | 1 | 16 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 223 | 1 | 26 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 1 | 244 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 5 | 20 | 2 | 223 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.580 [0.564, 0.595] | 0.718 [0.690, 0.745] | 0.509 [0.491, 0.529] | 0.431 [0.418, 0.444] | 0.538 [0.522, 0.555] |
| six-head small ResNet, SGD, MGDA | 0.614 [0.596, 0.631] | 0.420 [0.388, 0.451] | 0.714 [0.694, 0.734] | 0.431 [0.406, 0.456] | 0.425 [0.399, 0.451] |
| six-head small ResNet, SGD, MGDA-LN | 0.620 [0.600, 0.640] | 0.706 [0.671, 0.737] | 0.576 [0.552, 0.600] | 0.463 [0.445, 0.482] | 0.559 [0.537, 0.580] |
| six-head small ResNet, SGD, MGDA-LGN | 0.594 [0.574, 0.615] | 0.682 [0.639, 0.725] | 0.548 [0.525, 0.570] | 0.438 [0.419, 0.459] | 0.534 [0.508, 0.559] |
| six-head small ResNet, SGD, SVD-PGA | 0.588 [0.568, 0.608] | 0.808 [0.773, 0.843] | 0.475 [0.450, 0.499] | 0.443 [0.427, 0.458] | 0.572 [0.551, 0.592] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.582 [0.563, 0.602] | 0.835 [0.804, 0.867] | 0.450 [0.426, 0.477] | 0.440 [0.426, 0.455] | 0.576 [0.559, 0.594] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.553, 0.591] | 0.757 [0.729, 0.784] | 0.477 [0.454, 0.501] | 0.428 [0.414, 0.443] | 0.547 [0.529, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 183 | 72 | 242 | 251 |
| six-head small ResNet, SGD, MGDA | 107 | 148 | 141 | 352 |
| six-head small ResNet, SGD, MGDA-LN | 180 | 75 | 209 | 284 |
| six-head small ResNet, SGD, MGDA-LGN | 174 | 81 | 223 | 270 |
| six-head small ResNet, SGD, SVD-PGA | 206 | 49 | 259 | 234 |
| six-head small ResNet, SGD, OSNMF-PGA | 213 | 42 | 271 | 222 |
| six-head small ResNet, SGD, UPGrad | 193 | 62 | 258 | 235 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.618 [0.601, 0.634] | 0.715 [0.688, 0.742] | 0.585 [0.565, 0.605] | 0.373 [0.358, 0.387] | 0.490 [0.473, 0.507] |
| six-head small ResNet, SGD, MGDA | 0.698 [0.684, 0.712] | 0.418 [0.387, 0.449] | 0.795 [0.779, 0.811] | 0.413 [0.387, 0.440] | 0.416 [0.389, 0.442] |
| six-head small ResNet, SGD, MGDA-LN | 0.661 [0.644, 0.677] | 0.703 [0.668, 0.734] | 0.647 [0.627, 0.666] | 0.407 [0.389, 0.424] | 0.516 [0.494, 0.536] |
| six-head small ResNet, SGD, MGDA-LGN | 0.673 [0.655, 0.691] | 0.680 [0.637, 0.723] | 0.671 [0.652, 0.690] | 0.416 [0.395, 0.437] | 0.516 [0.489, 0.544] |
| six-head small ResNet, SGD, SVD-PGA | 0.687 [0.671, 0.703] | 0.805 [0.766, 0.840] | 0.647 [0.631, 0.664] | 0.440 [0.424, 0.457] | 0.569 [0.548, 0.589] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.660 [0.643, 0.676] | 0.832 [0.801, 0.863] | 0.601 [0.581, 0.620] | 0.418 [0.404, 0.433] | 0.557 [0.539, 0.574] |
| six-head small ResNet, SGD, UPGrad | 0.603 [0.586, 0.620] | 0.758 [0.727, 0.789] | 0.550 [0.528, 0.570] | 0.367 [0.353, 0.382] | 0.495 [0.477, 0.512] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 183 | 73 | 308 | 434 |
| six-head small ResNet, SGD, MGDA | 107 | 149 | 152 | 590 |
| six-head small ResNet, SGD, MGDA-LN | 180 | 76 | 262 | 480 |
| six-head small ResNet, SGD, MGDA-LGN | 174 | 82 | 244 | 498 |
| six-head small ResNet, SGD, SVD-PGA | 206 | 50 | 262 | 480 |
| six-head small ResNet, SGD, OSNMF-PGA | 213 | 43 | 296 | 446 |
| six-head small ResNet, SGD, UPGrad | 194 | 62 | 334 | 408 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.678 [0.666, 0.689] | 0.623 [0.608, 0.639] | 0.776 [0.762, 0.790] | 0.831 [0.821, 0.841] | 0.712 [0.700, 0.724] |
| six-head small ResNet, SGD, MGDA | 0.667 [0.655, 0.680] | 0.686 [0.670, 0.702] | 0.634 [0.612, 0.657] | 0.768 [0.757, 0.780] | 0.725 [0.713, 0.737] |
| six-head small ResNet, SGD, MGDA-LN | 0.652 [0.634, 0.669] | 0.592 [0.570, 0.614] | 0.759 [0.731, 0.784] | 0.812 [0.794, 0.831] | 0.685 [0.667, 0.702] |
| six-head small ResNet, SGD, MGDA-LGN | 0.695 [0.682, 0.708] | 0.680 [0.662, 0.697] | 0.723 [0.701, 0.742] | 0.812 [0.800, 0.824] | 0.740 [0.728, 0.752] |
| six-head small ResNet, SGD, SVD-PGA | 0.677 [0.662, 0.692] | 0.658 [0.637, 0.677] | 0.712 [0.690, 0.734] | 0.801 [0.788, 0.815] | 0.722 [0.707, 0.737] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.679 [0.667, 0.691] | 0.647 [0.631, 0.662] | 0.737 [0.717, 0.756] | 0.813 [0.801, 0.825] | 0.720 [0.708, 0.732] |
| six-head small ResNet, SGD, UPGrad | 0.676 [0.663, 0.688] | 0.622 [0.606, 0.637] | 0.773 [0.751, 0.792] | 0.828 [0.814, 0.842] | 0.710 [0.697, 0.723] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 397 | 240 | 81 | 280 |
| six-head small ResNet, SGD, MGDA | 437 | 200 | 132 | 229 |
| six-head small ResNet, SGD, MGDA-LN | 377 | 260 | 87 | 274 |
| six-head small ResNet, SGD, MGDA-LGN | 433 | 204 | 100 | 261 |
| six-head small ResNet, SGD, SVD-PGA | 419 | 218 | 104 | 257 |
| six-head small ResNet, SGD, OSNMF-PGA | 412 | 225 | 95 | 266 |
| six-head small ResNet, SGD, UPGrad | 396 | 241 | 82 | 279 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.584 [0.570, 0.599] | 0.402 [0.379, 0.427] | 0.790 [0.776, 0.804] | 0.682 [0.662, 0.703] | 0.506 [0.483, 0.528] |
| six-head small ResNet, SGD, MGDA | 0.570 [0.552, 0.586] | 0.497 [0.475, 0.523] | 0.651 [0.628, 0.673] | 0.616 [0.596, 0.635] | 0.550 [0.530, 0.569] |
| six-head small ResNet, SGD, MGDA-LN | 0.570 [0.549, 0.590] | 0.389 [0.359, 0.419] | 0.773 [0.744, 0.798] | 0.658 [0.628, 0.690] | 0.489 [0.458, 0.517] |
| six-head small ResNet, SGD, MGDA-LGN | 0.616 [0.600, 0.632] | 0.508 [0.485, 0.533] | 0.739 [0.716, 0.759] | 0.686 [0.667, 0.705] | 0.583 [0.563, 0.604] |
| six-head small ResNet, SGD, SVD-PGA | 0.602 [0.584, 0.619] | 0.490 [0.462, 0.518] | 0.727 [0.707, 0.750] | 0.669 [0.648, 0.690] | 0.566 [0.542, 0.589] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.594 [0.579, 0.608] | 0.452 [0.429, 0.475] | 0.753 [0.733, 0.773] | 0.673 [0.652, 0.693] | 0.541 [0.521, 0.561] |
| six-head small ResNet, SGD, UPGrad | 0.583 [0.567, 0.599] | 0.402 [0.376, 0.427] | 0.787 [0.764, 0.807] | 0.679 [0.654, 0.705] | 0.505 [0.481, 0.527] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 159 | 237 | 74 | 278 |
| six-head small ResNet, SGD, MGDA | 197 | 199 | 123 | 229 |
| six-head small ResNet, SGD, MGDA-LN | 154 | 242 | 80 | 272 |
| six-head small ResNet, SGD, MGDA-LGN | 201 | 195 | 92 | 260 |
| six-head small ResNet, SGD, SVD-PGA | 194 | 202 | 96 | 256 |
| six-head small ResNet, SGD, OSNMF-PGA | 179 | 217 | 87 | 265 |
| six-head small ResNet, SGD, UPGrad | 159 | 237 | 75 | 277 |
