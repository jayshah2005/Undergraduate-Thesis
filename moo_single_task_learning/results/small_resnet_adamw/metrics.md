# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.906 [0.895, 0.917] |
| six-head small ResNet, AdamW, MGDA | 0.876 [0.862, 0.890] |
| six-head small ResNet, AdamW, MGDA-GN | 0.864 [0.850, 0.878] |
| six-head small ResNet, AdamW, MGDA-LN | 0.866 [0.853, 0.879] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.879 [0.864, 0.893] |
| six-head small ResNet, AdamW, SVD-PGA | 0.816 [0.801, 0.831] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.884 [0.872, 0.897] |
| six-head small ResNet, AdamW, UPGrad | 0.907 [0.896, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.984 | 0.968 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.820 | 0.865 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.988 | 0.984 |
| six-head small ResNet, AdamW, LS | Vidal | 0.832 | 0.806 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.935 | 0.879 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.824 | 0.877 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.984 | 0.928 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.760 | 0.812 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.923 | 0.877 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.768 | 0.919 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.996 | 0.850 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.768 | 0.817 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.867 | 0.991 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.828 | 0.821 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.980 | 0.881 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.788 | 0.785 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.895 | 0.899 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.856 | 0.899 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.984 | 0.918 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.780 | 0.796 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.875 | 0.707 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.792 | 0.943 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.964 | 0.876 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.632 | 0.767 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.992 | 0.834 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.788 | 0.912 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.996 | 0.929 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.760 | 0.868 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.976 | 1.000 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.860 | 0.827 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.976 | 0.984 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.816 | 0.823 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 205 | 1 | 44 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, LS | Vidal | 8 | 32 | 2 | 208 |
| six-head small ResNet, AdamW, MGDA | Baco | 232 | 0 | 7 | 9 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 6 | 206 | 6 | 32 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 1 | 0 | 246 | 3 |
| six-head small ResNet, AdamW, MGDA | Vidal | 25 | 29 | 6 | 190 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 229 | 0 | 5 | 14 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 2 | 192 | 28 | 28 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 249 | 1 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 30 | 17 | 11 | 192 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 215 | 0 | 13 | 20 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0 | 207 | 14 | 29 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 0 | 245 | 5 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 2 | 45 | 6 | 197 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 222 | 0 | 12 | 14 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 1 | 214 | 2 | 33 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 1 | 246 | 3 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 24 | 23 | 8 | 195 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 217 | 0 | 17 | 14 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 10 | 198 | 11 | 31 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 6 | 0 | 241 | 3 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 74 | 12 | 6 | 158 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 246 | 0 | 0 | 2 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 18 | 197 | 9 | 26 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 0 | 249 | 1 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 31 | 19 | 10 | 190 |
| six-head small ResNet, AdamW, UPGrad | Baco | 242 | 0 | 2 | 4 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0 | 215 | 1 | 34 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 0 | 244 | 6 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0 | 45 | 1 | 204 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.582 [0.572, 0.591] | 0.702 [0.694, 0.714] | 0.519 [0.505, 0.533] | 0.430 [0.423, 0.438] | 0.534 [0.526, 0.541] |
| six-head small ResNet, AdamW, MGDA | 0.650 [0.635, 0.664] | 0.588 [0.565, 0.612] | 0.682 [0.665, 0.700] | 0.489 [0.471, 0.506] | 0.534 [0.515, 0.551] |
| six-head small ResNet, AdamW, MGDA-GN | 0.600 [0.588, 0.614] | 0.725 [0.694, 0.757] | 0.535 [0.525, 0.548] | 0.447 [0.435, 0.459] | 0.553 [0.536, 0.570] |
| six-head small ResNet, AdamW, MGDA-LN | 0.628 [0.614, 0.642] | 0.635 [0.612, 0.659] | 0.625 [0.606, 0.641] | 0.467 [0.452, 0.482] | 0.538 [0.521, 0.554] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.579 [0.561, 0.598] | 0.737 [0.706, 0.773] | 0.497 [0.477, 0.519] | 0.431 [0.417, 0.447] | 0.544 [0.525, 0.565] |
| six-head small ResNet, AdamW, SVD-PGA | 0.607 [0.592, 0.620] | 0.749 [0.722, 0.773] | 0.533 [0.517, 0.552] | 0.454 [0.441, 0.466] | 0.565 [0.549, 0.580] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.598 [0.592, 0.604] | 0.682 [0.671, 0.690] | 0.554 [0.548, 0.562] | 0.442 [0.436, 0.448] | 0.536 [0.529, 0.542] |
| six-head small ResNet, AdamW, UPGrad | 0.603 [0.590, 0.616] | 0.675 [0.651, 0.698] | 0.566 [0.550, 0.582] | 0.446 [0.433, 0.459] | 0.537 [0.521, 0.552] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 179 | 76 | 237 | 256 |
| six-head small ResNet, AdamW, MGDA | 150 | 105 | 157 | 336 |
| six-head small ResNet, AdamW, MGDA-GN | 185 | 70 | 229 | 264 |
| six-head small ResNet, AdamW, MGDA-LN | 162 | 93 | 185 | 308 |
| six-head small ResNet, AdamW, MGDA-LGN | 188 | 67 | 248 | 245 |
| six-head small ResNet, AdamW, SVD-PGA | 191 | 64 | 230 | 263 |
| six-head small ResNet, AdamW, OSNMF-PGA | 174 | 81 | 220 | 273 |
| six-head small ResNet, AdamW, UPGrad | 172 | 83 | 214 | 279 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.653 [0.643, 0.664] | 0.699 [0.691, 0.707] | 0.637 [0.624, 0.651] | 0.400 [0.390, 0.410] | 0.509 [0.499, 0.518] |
| six-head small ResNet, AdamW, MGDA | 0.734 [0.722, 0.745] | 0.586 [0.559, 0.609] | 0.786 [0.774, 0.798] | 0.485 [0.467, 0.503] | 0.531 [0.512, 0.548] |
| six-head small ResNet, AdamW, MGDA-GN | 0.698 [0.688, 0.708] | 0.723 [0.695, 0.750] | 0.690 [0.682, 0.698] | 0.446 [0.433, 0.458] | 0.551 [0.535, 0.568] |
| six-head small ResNet, AdamW, MGDA-LN | 0.712 [0.700, 0.724] | 0.633 [0.605, 0.656] | 0.740 [0.725, 0.753] | 0.456 [0.440, 0.472] | 0.530 [0.512, 0.547] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.652 [0.636, 0.668] | 0.734 [0.703, 0.770] | 0.624 [0.606, 0.642] | 0.403 [0.387, 0.419] | 0.520 [0.500, 0.539] |
| six-head small ResNet, AdamW, SVD-PGA | 0.702 [0.691, 0.713] | 0.746 [0.719, 0.770] | 0.687 [0.675, 0.699] | 0.452 [0.438, 0.464] | 0.563 [0.546, 0.578] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.696 [0.691, 0.701] | 0.680 [0.668, 0.688] | 0.702 [0.697, 0.708] | 0.441 [0.435, 0.446] | 0.535 [0.528, 0.541] |
| six-head small ResNet, AdamW, UPGrad | 0.699 [0.688, 0.710] | 0.672 [0.648, 0.695] | 0.709 [0.697, 0.721] | 0.443 [0.430, 0.456] | 0.534 [0.518, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 179 | 77 | 269 | 473 |
| six-head small ResNet, AdamW, MGDA | 150 | 106 | 159 | 583 |
| six-head small ResNet, AdamW, MGDA-GN | 185 | 71 | 230 | 512 |
| six-head small ResNet, AdamW, MGDA-LN | 162 | 94 | 193 | 549 |
| six-head small ResNet, AdamW, MGDA-LGN | 188 | 68 | 279 | 463 |
| six-head small ResNet, AdamW, SVD-PGA | 191 | 65 | 232 | 510 |
| six-head small ResNet, AdamW, OSNMF-PGA | 174 | 82 | 221 | 521 |
| six-head small ResNet, AdamW, UPGrad | 172 | 84 | 216 | 526 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.683 [0.671, 0.695] | 0.653 [0.637, 0.667] | 0.737 [0.717, 0.756] | 0.814 [0.803, 0.827] | 0.725 [0.713, 0.736] |
| six-head small ResNet, AdamW, MGDA | 0.691 [0.678, 0.704] | 0.699 [0.683, 0.714] | 0.679 [0.659, 0.701] | 0.793 [0.782, 0.806] | 0.743 [0.731, 0.755] |
| six-head small ResNet, AdamW, MGDA-GN | 0.650 [0.641, 0.660] | 0.564 [0.553, 0.576] | 0.803 [0.787, 0.820] | 0.835 [0.823, 0.848] | 0.673 [0.664, 0.683] |
| six-head small ResNet, AdamW, MGDA-LN | 0.657 [0.646, 0.668] | 0.609 [0.595, 0.623] | 0.742 [0.726, 0.762] | 0.807 [0.795, 0.818] | 0.694 [0.683, 0.705] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.685 [0.671, 0.699] | 0.661 [0.642, 0.678] | 0.729 [0.706, 0.751] | 0.811 [0.798, 0.826] | 0.728 [0.715, 0.742] |
| six-head small ResNet, AdamW, SVD-PGA | 0.678 [0.665, 0.691] | 0.636 [0.619, 0.653] | 0.753 [0.731, 0.773] | 0.820 [0.807, 0.833] | 0.716 [0.702, 0.729] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.652 [0.637, 0.666] | 0.611 [0.593, 0.628] | 0.726 [0.701, 0.751] | 0.797 [0.782, 0.812] | 0.692 [0.677, 0.705] |
| six-head small ResNet, AdamW, UPGrad | 0.681 [0.667, 0.695] | 0.645 [0.626, 0.662] | 0.745 [0.723, 0.767] | 0.817 [0.803, 0.831] | 0.721 [0.707, 0.735] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 416 | 221 | 95 | 266 |
| six-head small ResNet, AdamW, MGDA | 445 | 192 | 116 | 245 |
| six-head small ResNet, AdamW, MGDA-GN | 359 | 278 | 71 | 290 |
| six-head small ResNet, AdamW, MGDA-LN | 388 | 249 | 93 | 268 |
| six-head small ResNet, AdamW, MGDA-LGN | 421 | 216 | 98 | 263 |
| six-head small ResNet, AdamW, SVD-PGA | 405 | 232 | 89 | 272 |
| six-head small ResNet, AdamW, OSNMF-PGA | 389 | 248 | 99 | 262 |
| six-head small ResNet, AdamW, UPGrad | 411 | 226 | 92 | 269 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.591 [0.576, 0.607] | 0.444 [0.419, 0.470] | 0.756 [0.736, 0.776] | 0.672 [0.651, 0.694] | 0.535 [0.512, 0.559] |
| six-head small ResNet, AdamW, MGDA | 0.603 [0.587, 0.619] | 0.523 [0.497, 0.545] | 0.693 [0.670, 0.716] | 0.657 [0.639, 0.676] | 0.582 [0.562, 0.601] |
| six-head small ResNet, AdamW, MGDA-GN | 0.548 [0.535, 0.560] | 0.303 [0.285, 0.321] | 0.824 [0.804, 0.841] | 0.659 [0.632, 0.685] | 0.415 [0.395, 0.436] |
| six-head small ResNet, AdamW, MGDA-LN | 0.556 [0.541, 0.571] | 0.374 [0.351, 0.396] | 0.761 [0.741, 0.778] | 0.638 [0.615, 0.660] | 0.471 [0.450, 0.493] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.596 [0.578, 0.615] | 0.462 [0.434, 0.490] | 0.747 [0.724, 0.770] | 0.673 [0.648, 0.697] | 0.548 [0.523, 0.574] |
| six-head small ResNet, AdamW, SVD-PGA | 0.587 [0.570, 0.603] | 0.422 [0.396, 0.447] | 0.773 [0.750, 0.795] | 0.676 [0.650, 0.702] | 0.519 [0.495, 0.542] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.556 [0.539, 0.574] | 0.391 [0.369, 0.417] | 0.741 [0.716, 0.767] | 0.630 [0.603, 0.657] | 0.483 [0.458, 0.507] |
| six-head small ResNet, AdamW, UPGrad | 0.588 [0.570, 0.607] | 0.432 [0.402, 0.460] | 0.764 [0.741, 0.787] | 0.673 [0.648, 0.698] | 0.526 [0.498, 0.551] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 176 | 220 | 86 | 266 |
| six-head small ResNet, AdamW, MGDA | 207 | 189 | 108 | 244 |
| six-head small ResNet, AdamW, MGDA-GN | 120 | 276 | 62 | 290 |
| six-head small ResNet, AdamW, MGDA-LN | 148 | 248 | 84 | 268 |
| six-head small ResNet, AdamW, MGDA-LGN | 183 | 213 | 89 | 263 |
| six-head small ResNet, AdamW, SVD-PGA | 167 | 229 | 80 | 272 |
| six-head small ResNet, AdamW, OSNMF-PGA | 155 | 241 | 91 | 261 |
| six-head small ResNet, AdamW, UPGrad | 171 | 225 | 83 | 269 |
