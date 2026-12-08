# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.887 [0.872, 0.902] |
| six-head small ResNet, SGD, MGDA | 0.867 [0.851, 0.883] |
| six-head small ResNet, SGD, MGDA-GN | 0.884 [0.868, 0.900] |
| six-head small ResNet, SGD, MGDA-LN | 0.882 [0.867, 0.896] |
| six-head small ResNet, SGD, MGDA-LGN | 0.875 [0.859, 0.890] |
| six-head small ResNet, SGD, SVD-PGA | 0.884 [0.867, 0.900] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.890 [0.874, 0.905] |
| six-head small ResNet, SGD, UPGrad | 0.898 [0.885, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.931 | 0.979 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.792 | 0.892 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.940 | 0.975 |
| six-head small ResNet, SGD, LS | Vidal | 0.884 | 0.739 |
| six-head small ResNet, SGD, MGDA | Baco | 0.944 | 1.000 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.824 | 0.730 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.920 | 0.966 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.780 | 0.799 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.956 | 0.960 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.808 | 0.863 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.952 | 0.926 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.820 | 0.788 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.964 | 0.941 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.856 | 0.863 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.956 | 0.912 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.752 | 0.803 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.935 | 0.939 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.796 | 0.877 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.944 | 0.940 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.824 | 0.755 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.960 | 0.944 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.812 | 0.886 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.944 | 0.944 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.820 | 0.768 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.960 | 0.967 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.857 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.975 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.836 | 0.771 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 0.996 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.868 | 0.819 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.932 | 0.991 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.797 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 231 | 0 | 1 | 16 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 198 | 4 | 48 |
| six-head small ResNet, SGD, LS | Chardonnay | 1 | 0 | 235 | 14 |
| six-head small ResNet, SGD, LS | Vidal | 4 | 24 | 1 | 221 |
| six-head small ResNet, SGD, MGDA | Baco | 234 | 6 | 3 | 5 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 206 | 4 | 40 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 16 | 230 | 4 |
| six-head small ResNet, SGD, MGDA | Vidal | 0 | 54 | 1 | 195 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 237 | 0 | 9 | 2 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 202 | 5 | 43 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 10 | 30 | 5 | 205 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 239 | 0 | 8 | 1 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 214 | 1 | 35 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 1 | 0 | 239 | 10 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 14 | 34 | 14 | 188 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 232 | 0 | 9 | 7 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 199 | 3 | 48 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 15 | 26 | 3 | 206 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 238 | 0 | 0 | 10 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 203 | 7 | 40 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 14 | 24 | 7 | 205 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 238 | 0 | 1 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 4 | 43 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 32 | 1 | 209 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 0 | 0 | 2 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 217 | 1 | 32 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 233 | 17 |
| six-head small ResNet, SGD, UPGrad | Vidal | 1 | 48 | 1 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.595 [0.583, 0.607] | 0.682 [0.663, 0.702] | 0.550 [0.533, 0.566] | 0.439 [0.428, 0.450] | 0.535 [0.521, 0.546] |
| six-head small ResNet, SGD, MGDA | 0.572 [0.549, 0.595] | 0.400 [0.361, 0.439] | 0.661 [0.635, 0.690] | 0.379 [0.349, 0.410] | 0.389 [0.355, 0.422] |
| six-head small ResNet, SGD, MGDA-GN | 0.587 [0.567, 0.607] | 0.757 [0.718, 0.796] | 0.499 [0.479, 0.519] | 0.439 [0.422, 0.455] | 0.555 [0.533, 0.578] |
| six-head small ResNet, SGD, MGDA-LN | 0.591 [0.574, 0.608] | 0.780 [0.745, 0.816] | 0.493 [0.473, 0.513] | 0.443 [0.429, 0.458] | 0.565 [0.545, 0.585] |
| six-head small ResNet, SGD, MGDA-LGN | 0.600 [0.576, 0.624] | 0.682 [0.639, 0.725] | 0.558 [0.529, 0.586] | 0.444 [0.421, 0.466] | 0.538 [0.510, 0.565] |
| six-head small ResNet, SGD, SVD-PGA | 0.566 [0.544, 0.587] | 0.816 [0.780, 0.851] | 0.436 [0.410, 0.462] | 0.428 [0.412, 0.444] | 0.561 [0.541, 0.581] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.551 [0.529, 0.572] | 0.820 [0.784, 0.855] | 0.412 [0.383, 0.438] | 0.419 [0.404, 0.434] | 0.554 [0.535, 0.574] |
| six-head small ResNet, SGD, UPGrad | 0.592 [0.576, 0.608] | 0.773 [0.737, 0.804] | 0.499 [0.483, 0.515] | 0.444 [0.430, 0.457] | 0.564 [0.544, 0.583] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 174 | 81 | 222 | 271 |
| six-head small ResNet, SGD, MGDA | 102 | 153 | 167 | 326 |
| six-head small ResNet, SGD, MGDA-GN | 193 | 62 | 247 | 246 |
| six-head small ResNet, SGD, MGDA-LN | 199 | 56 | 250 | 243 |
| six-head small ResNet, SGD, MGDA-LGN | 174 | 81 | 218 | 275 |
| six-head small ResNet, SGD, SVD-PGA | 208 | 47 | 278 | 215 |
| six-head small ResNet, SGD, OSNMF-PGA | 209 | 46 | 290 | 203 |
| six-head small ResNet, SGD, UPGrad | 197 | 58 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.688 [0.677, 0.699] | 0.680 [0.660, 0.699] | 0.691 [0.678, 0.704] | 0.432 [0.419, 0.444] | 0.528 [0.514, 0.542] |
| six-head small ResNet, SGD, MGDA | 0.659 [0.640, 0.677] | 0.398 [0.359, 0.438] | 0.749 [0.729, 0.768] | 0.354 [0.324, 0.383] | 0.375 [0.343, 0.406] |
| six-head small ResNet, SGD, MGDA-GN | 0.688 [0.674, 0.703] | 0.754 [0.715, 0.793] | 0.666 [0.652, 0.681] | 0.438 [0.421, 0.454] | 0.554 [0.532, 0.575] |
| six-head small ResNet, SGD, MGDA-LN | 0.646 [0.629, 0.664] | 0.777 [0.742, 0.812] | 0.601 [0.582, 0.621] | 0.402 [0.386, 0.419] | 0.530 [0.510, 0.550] |
| six-head small ResNet, SGD, MGDA-LGN | 0.637 [0.617, 0.656] | 0.680 [0.637, 0.727] | 0.623 [0.601, 0.644] | 0.383 [0.363, 0.403] | 0.490 [0.463, 0.516] |
| six-head small ResNet, SGD, SVD-PGA | 0.617 [0.601, 0.633] | 0.812 [0.777, 0.848] | 0.550 [0.532, 0.569] | 0.384 [0.369, 0.398] | 0.521 [0.502, 0.540] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.611 [0.595, 0.627] | 0.816 [0.781, 0.852] | 0.540 [0.523, 0.559] | 0.380 [0.367, 0.394] | 0.519 [0.501, 0.536] |
| six-head small ResNet, SGD, UPGrad | 0.652 [0.639, 0.665] | 0.770 [0.734, 0.801] | 0.612 [0.598, 0.625] | 0.406 [0.392, 0.419] | 0.532 [0.512, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 174 | 82 | 229 | 513 |
| six-head small ResNet, SGD, MGDA | 102 | 154 | 186 | 556 |
| six-head small ResNet, SGD, MGDA-GN | 193 | 63 | 248 | 494 |
| six-head small ResNet, SGD, MGDA-LN | 199 | 57 | 296 | 446 |
| six-head small ResNet, SGD, MGDA-LGN | 174 | 82 | 280 | 462 |
| six-head small ResNet, SGD, SVD-PGA | 208 | 48 | 334 | 408 |
| six-head small ResNet, SGD, OSNMF-PGA | 209 | 47 | 341 | 401 |
| six-head small ResNet, SGD, UPGrad | 197 | 59 | 288 | 454 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.677 [0.664, 0.691] | 0.633 [0.615, 0.651] | 0.756 [0.731, 0.778] | 0.821 [0.806, 0.835] | 0.715 [0.701, 0.728] |
| six-head small ResNet, SGD, MGDA | 0.688 [0.675, 0.700] | 0.666 [0.650, 0.681] | 0.729 [0.704, 0.751] | 0.812 [0.799, 0.825] | 0.732 [0.720, 0.743] |
| six-head small ResNet, SGD, MGDA-GN | 0.678 [0.662, 0.694] | 0.645 [0.625, 0.667] | 0.737 [0.712, 0.762] | 0.812 [0.797, 0.828] | 0.719 [0.703, 0.735] |
| six-head small ResNet, SGD, MGDA-LN | 0.668 [0.654, 0.683] | 0.655 [0.637, 0.672] | 0.693 [0.668, 0.717] | 0.790 [0.776, 0.804] | 0.716 [0.703, 0.729] |
| six-head small ResNet, SGD, MGDA-LGN | 0.669 [0.650, 0.687] | 0.614 [0.590, 0.637] | 0.767 [0.740, 0.795] | 0.823 [0.805, 0.842] | 0.703 [0.684, 0.721] |
| six-head small ResNet, SGD, SVD-PGA | 0.684 [0.667, 0.701] | 0.699 [0.677, 0.721] | 0.659 [0.634, 0.687] | 0.783 [0.770, 0.798] | 0.739 [0.722, 0.754] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.671 [0.653, 0.687] | 0.639 [0.615, 0.659] | 0.729 [0.706, 0.753] | 0.806 [0.791, 0.821] | 0.713 [0.694, 0.729] |
| six-head small ResNet, SGD, UPGrad | 0.658 [0.645, 0.670] | 0.601 [0.586, 0.617] | 0.759 [0.737, 0.778] | 0.815 [0.801, 0.828] | 0.692 [0.679, 0.705] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 403 | 234 | 88 | 273 |
| six-head small ResNet, SGD, MGDA | 424 | 213 | 98 | 263 |
| six-head small ResNet, SGD, MGDA-GN | 411 | 226 | 95 | 266 |
| six-head small ResNet, SGD, MGDA-LN | 417 | 220 | 111 | 250 |
| six-head small ResNet, SGD, MGDA-LGN | 391 | 246 | 84 | 277 |
| six-head small ResNet, SGD, SVD-PGA | 445 | 192 | 123 | 238 |
| six-head small ResNet, SGD, OSNMF-PGA | 407 | 230 | 98 | 263 |
| six-head small ResNet, SGD, UPGrad | 383 | 254 | 87 | 274 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.587 [0.570, 0.604] | 0.419 [0.394, 0.444] | 0.776 [0.750, 0.801] | 0.678 [0.650, 0.705] | 0.518 [0.493, 0.543] |
| six-head small ResNet, SGD, MGDA | 0.600 [0.583, 0.618] | 0.470 [0.444, 0.495] | 0.747 [0.724, 0.770] | 0.676 [0.653, 0.700] | 0.554 [0.531, 0.576] |
| six-head small ResNet, SGD, MGDA-GN | 0.594 [0.574, 0.614] | 0.455 [0.424, 0.485] | 0.750 [0.724, 0.776] | 0.672 [0.646, 0.698] | 0.542 [0.515, 0.570] |
| six-head small ResNet, SGD, MGDA-LN | 0.571 [0.552, 0.588] | 0.447 [0.422, 0.475] | 0.710 [0.688, 0.736] | 0.634 [0.610, 0.658] | 0.524 [0.501, 0.548] |
| six-head small ResNet, SGD, MGDA-LGN | 0.599 [0.578, 0.619] | 0.437 [0.407, 0.467] | 0.781 [0.753, 0.810] | 0.692 [0.661, 0.723] | 0.536 [0.505, 0.563] |
| six-head small ResNet, SGD, SVD-PGA | 0.603 [0.583, 0.623] | 0.540 [0.510, 0.571] | 0.673 [0.648, 0.699] | 0.650 [0.629, 0.673] | 0.590 [0.565, 0.615] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.596 [0.578, 0.614] | 0.470 [0.442, 0.500] | 0.739 [0.713, 0.761] | 0.669 [0.645, 0.693] | 0.552 [0.527, 0.576] |
| six-head small ResNet, SGD, UPGrad | 0.560 [0.545, 0.576] | 0.366 [0.343, 0.389] | 0.778 [0.756, 0.798] | 0.650 [0.624, 0.677] | 0.468 [0.447, 0.492] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 166 | 230 | 79 | 273 |
| six-head small ResNet, SGD, MGDA | 186 | 210 | 89 | 263 |
| six-head small ResNet, SGD, MGDA-GN | 180 | 216 | 88 | 264 |
| six-head small ResNet, SGD, MGDA-LN | 177 | 219 | 102 | 250 |
| six-head small ResNet, SGD, MGDA-LGN | 173 | 223 | 77 | 275 |
| six-head small ResNet, SGD, SVD-PGA | 214 | 182 | 115 | 237 |
| six-head small ResNet, SGD, OSNMF-PGA | 186 | 210 | 92 | 260 |
| six-head small ResNet, SGD, UPGrad | 145 | 251 | 78 | 274 |
