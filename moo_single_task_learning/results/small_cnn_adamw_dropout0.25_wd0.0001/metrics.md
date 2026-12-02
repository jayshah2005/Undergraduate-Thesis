# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.899 [0.886, 0.911] |
| six-head CNN, AdamW, MGDA | 0.859 [0.847, 0.870] |
| six-head CNN, AdamW, MGDA-GN | 0.879 [0.862, 0.896] |
| six-head CNN, AdamW, MGDA-LN | 0.835 [0.819, 0.851] |
| six-head CNN, AdamW, MGDA-LGN | 0.876 [0.861, 0.891] |
| six-head CNN, AdamW, SVD-PGA | 0.788 [0.775, 0.802] |
| six-head CNN, AdamW, OSNMF-PGA | 0.789 [0.776, 0.800] |
| six-head CNN, AdamW, UPGrad | 0.914 [0.899, 0.929] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.984 | 0.844 |
| six-head CNN, AdamW, LS | Cab Franc | 0.916 | 0.854 |
| six-head CNN, AdamW, LS | Chardonnay | 0.936 | 0.992 |
| six-head CNN, AdamW, LS | Vidal | 0.760 | 0.927 |
| six-head CNN, AdamW, MGDA | Baco | 0.988 | 0.798 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.700 | 0.907 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.996 | 0.871 |
| six-head CNN, AdamW, MGDA | Vidal | 0.752 | 0.887 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.891 | 0.987 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.892 | 0.808 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.996 | 0.830 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.736 | 0.929 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.879 | 0.765 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.804 | 0.874 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.964 | 0.837 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.692 | 0.887 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.988 | 0.965 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.796 | 0.777 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.976 | 0.850 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.744 | 0.925 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.899 | 0.974 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.864 | 0.688 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.800 | 0.685 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.588 | 0.902 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.766 | 0.876 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.764 | 0.936 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.996 | 0.684 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.628 | 0.737 |
| six-head CNN, AdamW, UPGrad | Baco | 0.915 | 1.000 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.856 | 0.892 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.980 | 0.968 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.904 | 0.813 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 244 | 1 | 0 | 3 |
| six-head CNN, AdamW, LS | Cab Franc | 8 | 229 | 2 | 11 |
| six-head CNN, AdamW, LS | Chardonnay | 2 | 13 | 234 | 1 |
| six-head CNN, AdamW, LS | Vidal | 35 | 25 | 0 | 190 |
| six-head CNN, AdamW, MGDA | Baco | 245 | 0 | 2 | 1 |
| six-head CNN, AdamW, MGDA | Cab Franc | 40 | 175 | 13 | 22 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, MGDA | Vidal | 22 | 18 | 22 | 188 |
| six-head CNN, AdamW, MGDA-GN | Baco | 221 | 4 | 19 | 4 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0 | 223 | 18 | 9 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 3 | 49 | 14 | 184 |
| six-head CNN, AdamW, MGDA-LN | Baco | 218 | 1 | 11 | 18 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 15 | 201 | 30 | 4 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 1 | 8 | 241 | 0 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 51 | 20 | 6 | 173 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 245 | 0 | 1 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 2 | 199 | 39 | 10 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 3 | 244 | 3 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 7 | 54 | 3 | 186 |
| six-head CNN, AdamW, SVD-PGA | Baco | 223 | 2 | 17 | 6 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0 | 216 | 27 | 7 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 47 | 200 | 3 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 6 | 49 | 48 | 147 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 190 | 4 | 46 | 8 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0 | 191 | 11 | 48 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 1 | 0 | 249 | 0 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 26 | 9 | 58 | 157 |
| six-head CNN, AdamW, UPGrad | Baco | 227 | 1 | 4 | 16 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 214 | 4 | 32 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, AdamW, UPGrad | Vidal | 0 | 24 | 0 | 226 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.579 [0.564, 0.592] | 0.722 [0.698, 0.745] | 0.505 [0.485, 0.523] | 0.430 [0.418, 0.442] | 0.539 [0.525, 0.553] |
| six-head CNN, AdamW, MGDA | 0.551 [0.537, 0.564] | 0.765 [0.745, 0.780] | 0.440 [0.422, 0.458] | 0.414 [0.405, 0.424] | 0.537 [0.526, 0.548] |
| six-head CNN, AdamW, MGDA-GN | 0.611 [0.595, 0.627] | 0.698 [0.667, 0.729] | 0.566 [0.548, 0.584] | 0.454 [0.439, 0.469] | 0.550 [0.530, 0.570] |
| six-head CNN, AdamW, MGDA-LN | 0.572 [0.556, 0.587] | 0.733 [0.706, 0.761] | 0.489 [0.471, 0.505] | 0.426 [0.413, 0.439] | 0.539 [0.523, 0.555] |
| six-head CNN, AdamW, MGDA-LGN | 0.545 [0.528, 0.564] | 0.765 [0.737, 0.796] | 0.432 [0.410, 0.454] | 0.411 [0.398, 0.424] | 0.534 [0.518, 0.552] |
| six-head CNN, AdamW, SVD-PGA | 0.638 [0.622, 0.652] | 0.765 [0.741, 0.788] | 0.572 [0.554, 0.590] | 0.480 [0.466, 0.494] | 0.590 [0.574, 0.605] |
| six-head CNN, AdamW, OSNMF-PGA | 0.576 [0.557, 0.595] | 0.729 [0.706, 0.749] | 0.497 [0.473, 0.521] | 0.429 [0.414, 0.443] | 0.540 [0.523, 0.555] |
| six-head CNN, AdamW, UPGrad | 0.587 [0.572, 0.600] | 0.745 [0.718, 0.773] | 0.505 [0.489, 0.521] | 0.438 [0.426, 0.450] | 0.552 [0.536, 0.567] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 184 | 71 | 244 | 249 |
| six-head CNN, AdamW, MGDA | 195 | 60 | 276 | 217 |
| six-head CNN, AdamW, MGDA-GN | 178 | 77 | 214 | 279 |
| six-head CNN, AdamW, MGDA-LN | 187 | 68 | 252 | 241 |
| six-head CNN, AdamW, MGDA-LGN | 195 | 60 | 280 | 213 |
| six-head CNN, AdamW, SVD-PGA | 195 | 60 | 211 | 282 |
| six-head CNN, AdamW, OSNMF-PGA | 186 | 69 | 248 | 245 |
| six-head CNN, AdamW, UPGrad | 190 | 65 | 244 | 249 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.665 [0.652, 0.678] | 0.719 [0.695, 0.742] | 0.647 [0.631, 0.662] | 0.413 [0.400, 0.426] | 0.524 [0.509, 0.539] |
| six-head CNN, AdamW, MGDA | 0.645 [0.632, 0.657] | 0.762 [0.746, 0.777] | 0.605 [0.590, 0.620] | 0.400 [0.388, 0.411] | 0.524 [0.513, 0.536] |
| six-head CNN, AdamW, MGDA-GN | 0.657 [0.644, 0.670] | 0.695 [0.664, 0.727] | 0.644 [0.631, 0.658] | 0.403 [0.389, 0.417] | 0.510 [0.492, 0.529] |
| six-head CNN, AdamW, MGDA-LN | 0.616 [0.601, 0.630] | 0.730 [0.703, 0.758] | 0.577 [0.559, 0.593] | 0.373 [0.360, 0.386] | 0.494 [0.478, 0.510] |
| six-head CNN, AdamW, MGDA-LGN | 0.618 [0.602, 0.634] | 0.762 [0.734, 0.789] | 0.569 [0.550, 0.589] | 0.379 [0.366, 0.393] | 0.506 [0.489, 0.523] |
| six-head CNN, AdamW, SVD-PGA | 0.722 [0.710, 0.734] | 0.762 [0.734, 0.785] | 0.709 [0.695, 0.722] | 0.474 [0.460, 0.489] | 0.585 [0.568, 0.600] |
| six-head CNN, AdamW, OSNMF-PGA | 0.655 [0.639, 0.670] | 0.727 [0.703, 0.746] | 0.631 [0.611, 0.650] | 0.404 [0.389, 0.419] | 0.520 [0.503, 0.535] |
| six-head CNN, AdamW, UPGrad | 0.687 [0.676, 0.698] | 0.742 [0.715, 0.770] | 0.668 [0.658, 0.679] | 0.436 [0.424, 0.448] | 0.549 [0.533, 0.566] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 184 | 72 | 262 | 480 |
| six-head CNN, AdamW, MGDA | 195 | 61 | 293 | 449 |
| six-head CNN, AdamW, MGDA-GN | 178 | 78 | 264 | 478 |
| six-head CNN, AdamW, MGDA-LN | 187 | 69 | 314 | 428 |
| six-head CNN, AdamW, MGDA-LGN | 195 | 61 | 320 | 422 |
| six-head CNN, AdamW, SVD-PGA | 195 | 61 | 216 | 526 |
| six-head CNN, AdamW, OSNMF-PGA | 186 | 70 | 274 | 468 |
| six-head CNN, AdamW, UPGrad | 190 | 66 | 246 | 496 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.665 [0.651, 0.678] | 0.603 [0.586, 0.620] | 0.776 [0.753, 0.798] | 0.826 [0.811, 0.841] | 0.697 [0.683, 0.710] |
| six-head CNN, AdamW, MGDA | 0.676 [0.666, 0.685] | 0.645 [0.633, 0.658] | 0.731 [0.715, 0.748] | 0.809 [0.799, 0.819] | 0.718 [0.708, 0.727] |
| six-head CNN, AdamW, MGDA-GN | 0.687 [0.674, 0.700] | 0.642 [0.625, 0.659] | 0.767 [0.745, 0.787] | 0.830 [0.816, 0.842] | 0.724 [0.710, 0.737] |
| six-head CNN, AdamW, MGDA-LN | 0.672 [0.656, 0.688] | 0.641 [0.622, 0.658] | 0.729 [0.701, 0.759] | 0.806 [0.790, 0.824] | 0.714 [0.699, 0.729] |
| six-head CNN, AdamW, MGDA-LGN | 0.663 [0.647, 0.679] | 0.662 [0.641, 0.683] | 0.665 [0.645, 0.687] | 0.777 [0.765, 0.790] | 0.715 [0.699, 0.731] |
| six-head CNN, AdamW, SVD-PGA | 0.640 [0.625, 0.655] | 0.567 [0.549, 0.586] | 0.770 [0.745, 0.795] | 0.813 [0.796, 0.831] | 0.668 [0.653, 0.683] |
| six-head CNN, AdamW, OSNMF-PGA | 0.685 [0.672, 0.697] | 0.644 [0.629, 0.659] | 0.759 [0.737, 0.781] | 0.825 [0.810, 0.839] | 0.723 [0.711, 0.735] |
| six-head CNN, AdamW, UPGrad | 0.689 [0.672, 0.705] | 0.673 [0.651, 0.694] | 0.717 [0.693, 0.742] | 0.808 [0.793, 0.823] | 0.735 [0.718, 0.750] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 384 | 253 | 81 | 280 |
| six-head CNN, AdamW, MGDA | 411 | 226 | 97 | 264 |
| six-head CNN, AdamW, MGDA-GN | 409 | 228 | 84 | 277 |
| six-head CNN, AdamW, MGDA-LN | 408 | 229 | 98 | 263 |
| six-head CNN, AdamW, MGDA-LGN | 422 | 215 | 121 | 240 |
| six-head CNN, AdamW, SVD-PGA | 361 | 276 | 83 | 278 |
| six-head CNN, AdamW, OSNMF-PGA | 410 | 227 | 87 | 274 |
| six-head CNN, AdamW, UPGrad | 429 | 208 | 102 | 259 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.568 [0.551, 0.587] | 0.366 [0.341, 0.391] | 0.795 [0.773, 0.818] | 0.668 [0.638, 0.700] | 0.473 [0.446, 0.499] |
| six-head CNN, AdamW, MGDA | 0.586 [0.575, 0.598] | 0.442 [0.424, 0.460] | 0.747 [0.730, 0.764] | 0.663 [0.647, 0.680] | 0.530 [0.515, 0.546] |
| six-head CNN, AdamW, MGDA-GN | 0.596 [0.580, 0.614] | 0.432 [0.407, 0.457] | 0.781 [0.759, 0.801] | 0.690 [0.665, 0.714] | 0.531 [0.508, 0.556] |
| six-head CNN, AdamW, MGDA-LN | 0.586 [0.566, 0.604] | 0.442 [0.417, 0.470] | 0.747 [0.716, 0.778] | 0.663 [0.634, 0.692] | 0.530 [0.507, 0.554] |
| six-head CNN, AdamW, MGDA-LGN | 0.572 [0.553, 0.592] | 0.477 [0.444, 0.508] | 0.679 [0.656, 0.702] | 0.626 [0.604, 0.648] | 0.542 [0.515, 0.567] |
| six-head CNN, AdamW, SVD-PGA | 0.535 [0.516, 0.553] | 0.308 [0.283, 0.336] | 0.790 [0.764, 0.815] | 0.622 [0.587, 0.658] | 0.412 [0.384, 0.442] |
| six-head CNN, AdamW, OSNMF-PGA | 0.594 [0.578, 0.611] | 0.429 [0.407, 0.455] | 0.778 [0.756, 0.801] | 0.685 [0.660, 0.711] | 0.528 [0.505, 0.552] |
| six-head CNN, AdamW, UPGrad | 0.602 [0.580, 0.622] | 0.482 [0.449, 0.513] | 0.736 [0.707, 0.761] | 0.673 [0.645, 0.699] | 0.562 [0.532, 0.588] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 145 | 251 | 72 | 280 |
| six-head CNN, AdamW, MGDA | 175 | 221 | 89 | 263 |
| six-head CNN, AdamW, MGDA-GN | 171 | 225 | 77 | 275 |
| six-head CNN, AdamW, MGDA-LN | 175 | 221 | 89 | 263 |
| six-head CNN, AdamW, MGDA-LGN | 189 | 207 | 113 | 239 |
| six-head CNN, AdamW, SVD-PGA | 122 | 274 | 74 | 278 |
| six-head CNN, AdamW, OSNMF-PGA | 170 | 226 | 78 | 274 |
| six-head CNN, AdamW, UPGrad | 191 | 205 | 93 | 259 |
