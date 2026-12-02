# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.859 [0.846, 0.871] |
| six-head CNN, AdamW, MGDA | 0.834 [0.818, 0.850] |
| six-head CNN, AdamW, MGDA-GN | 0.844 [0.829, 0.858] |
| six-head CNN, AdamW, MGDA-LN | 0.819 [0.805, 0.834] |
| six-head CNN, AdamW, MGDA-LGN | 0.829 [0.813, 0.845] |
| six-head CNN, AdamW, SVD-PGA | 0.711 [0.694, 0.728] |
| six-head CNN, AdamW, OSNMF-PGA | 0.804 [0.787, 0.820] |
| six-head CNN, AdamW, UPGrad | 0.847 [0.831, 0.863] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.984 | 0.938 |
| six-head CNN, AdamW, LS | Cab Franc | 0.836 | 0.755 |
| six-head CNN, AdamW, LS | Chardonnay | 0.960 | 0.984 |
| six-head CNN, AdamW, LS | Vidal | 0.656 | 0.756 |
| six-head CNN, AdamW, MGDA | Baco | 0.927 | 0.902 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.912 | 0.719 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.964 | 0.956 |
| six-head CNN, AdamW, MGDA | Vidal | 0.532 | 0.764 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.819 | 0.944 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.948 | 0.727 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.984 | 0.857 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.624 | 0.918 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.839 | 0.797 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.772 | 0.877 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.984 | 0.730 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.680 | 0.944 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.903 | 0.855 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.832 | 0.740 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.888 | 0.929 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.692 | 0.801 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.762 | 0.580 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.580 | 0.918 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.920 | 0.747 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.584 | 0.709 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.940 | 0.876 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.772 | 0.723 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.952 | 0.778 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.552 | 0.868 |
| six-head CNN, AdamW, UPGrad | Baco | 0.931 | 0.959 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.740 | 0.819 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.888 | 0.965 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.828 | 0.688 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 244 | 0 | 1 | 3 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 209 | 1 | 40 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, AdamW, LS | Vidal | 16 | 68 | 2 | 164 |
| six-head CNN, AdamW, MGDA | Baco | 230 | 2 | 0 | 16 |
| six-head CNN, AdamW, MGDA | Cab Franc | 2 | 228 | 0 | 20 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 4 | 241 | 5 |
| six-head CNN, AdamW, MGDA | Vidal | 23 | 83 | 11 | 133 |
| six-head CNN, AdamW, MGDA-GN | Baco | 203 | 20 | 21 | 4 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 1 | 237 | 4 | 8 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 2 | 246 | 2 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 11 | 67 | 16 | 156 |
| six-head CNN, AdamW, MGDA-LN | Baco | 208 | 7 | 33 | 0 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 19 | 193 | 30 | 8 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 2 | 246 | 2 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 34 | 18 | 28 | 170 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 224 | 0 | 7 | 17 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 16 | 208 | 2 | 24 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 4 | 22 | 222 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 18 | 51 | 8 | 173 |
| six-head CNN, AdamW, SVD-PGA | Baco | 189 | 0 | 35 | 24 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 55 | 145 | 15 | 35 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 17 | 2 | 230 | 1 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 65 | 11 | 28 | 146 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 233 | 1 | 14 | 0 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 13 | 193 | 27 | 17 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 2 | 6 | 238 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 18 | 67 | 27 | 138 |
| six-head CNN, AdamW, UPGrad | Baco | 231 | 0 | 7 | 10 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 185 | 1 | 64 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 8 | 222 | 20 |
| six-head CNN, AdamW, UPGrad | Vidal | 10 | 33 | 0 | 207 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.614 [0.595, 0.632] | 0.698 [0.667, 0.729] | 0.570 [0.548, 0.592] | 0.456 [0.439, 0.474] | 0.552 [0.531, 0.572] |
| six-head CNN, AdamW, MGDA | 0.628 [0.614, 0.643] | 0.639 [0.616, 0.659] | 0.623 [0.604, 0.643] | 0.467 [0.453, 0.482] | 0.540 [0.524, 0.554] |
| six-head CNN, AdamW, MGDA-GN | 0.543 [0.527, 0.559] | 0.694 [0.675, 0.714] | 0.465 [0.442, 0.487] | 0.401 [0.389, 0.414] | 0.509 [0.494, 0.522] |
| six-head CNN, AdamW, MGDA-LN | 0.561 [0.549, 0.575] | 0.690 [0.678, 0.702] | 0.495 [0.477, 0.513] | 0.414 [0.405, 0.424] | 0.518 [0.507, 0.528] |
| six-head CNN, AdamW, MGDA-LGN | 0.586 [0.566, 0.608] | 0.659 [0.624, 0.694] | 0.548 [0.523, 0.574] | 0.430 [0.411, 0.450] | 0.520 [0.498, 0.544] |
| six-head CNN, AdamW, SVD-PGA | 0.590 [0.568, 0.610] | 0.729 [0.694, 0.765] | 0.517 [0.493, 0.540] | 0.439 [0.421, 0.455] | 0.548 [0.525, 0.569] |
| six-head CNN, AdamW, OSNMF-PGA | 0.614 [0.599, 0.628] | 0.639 [0.616, 0.663] | 0.600 [0.582, 0.619] | 0.453 [0.438, 0.467] | 0.530 [0.513, 0.546] |
| six-head CNN, AdamW, UPGrad | 0.578 [0.563, 0.592] | 0.776 [0.757, 0.796] | 0.475 [0.454, 0.495] | 0.433 [0.423, 0.444] | 0.556 [0.545, 0.568] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 178 | 77 | 212 | 281 |
| six-head CNN, AdamW, MGDA | 163 | 92 | 186 | 307 |
| six-head CNN, AdamW, MGDA-GN | 177 | 78 | 264 | 229 |
| six-head CNN, AdamW, MGDA-LN | 176 | 79 | 249 | 244 |
| six-head CNN, AdamW, MGDA-LGN | 168 | 87 | 223 | 270 |
| six-head CNN, AdamW, SVD-PGA | 186 | 69 | 238 | 255 |
| six-head CNN, AdamW, OSNMF-PGA | 163 | 92 | 197 | 296 |
| six-head CNN, AdamW, UPGrad | 198 | 57 | 259 | 234 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.703 [0.689, 0.717] | 0.695 [0.664, 0.727] | 0.706 [0.690, 0.722] | 0.449 [0.432, 0.466] | 0.546 [0.526, 0.566] |
| six-head CNN, AdamW, MGDA | 0.701 [0.688, 0.713] | 0.637 [0.617, 0.656] | 0.724 [0.708, 0.739] | 0.443 [0.427, 0.459] | 0.522 [0.507, 0.537] |
| six-head CNN, AdamW, MGDA-GN | 0.641 [0.627, 0.655] | 0.691 [0.672, 0.711] | 0.624 [0.606, 0.642] | 0.388 [0.375, 0.401] | 0.497 [0.482, 0.511] |
| six-head CNN, AdamW, MGDA-LN | 0.644 [0.631, 0.658] | 0.688 [0.672, 0.699] | 0.629 [0.613, 0.647] | 0.390 [0.379, 0.403] | 0.498 [0.487, 0.509] |
| six-head CNN, AdamW, MGDA-LGN | 0.662 [0.646, 0.680] | 0.656 [0.621, 0.691] | 0.664 [0.646, 0.685] | 0.403 [0.384, 0.423] | 0.499 [0.476, 0.522] |
| six-head CNN, AdamW, SVD-PGA | 0.680 [0.664, 0.695] | 0.727 [0.691, 0.762] | 0.664 [0.647, 0.682] | 0.428 [0.410, 0.445] | 0.538 [0.516, 0.559] |
| six-head CNN, AdamW, OSNMF-PGA | 0.709 [0.698, 0.720] | 0.637 [0.613, 0.660] | 0.735 [0.722, 0.747] | 0.453 [0.439, 0.467] | 0.529 [0.513, 0.545] |
| six-head CNN, AdamW, UPGrad | 0.662 [0.649, 0.675] | 0.773 [0.754, 0.793] | 0.624 [0.608, 0.639] | 0.415 [0.403, 0.428] | 0.540 [0.527, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 178 | 78 | 218 | 524 |
| six-head CNN, AdamW, MGDA | 163 | 93 | 205 | 537 |
| six-head CNN, AdamW, MGDA-GN | 177 | 79 | 279 | 463 |
| six-head CNN, AdamW, MGDA-LN | 176 | 80 | 275 | 467 |
| six-head CNN, AdamW, MGDA-LGN | 168 | 88 | 249 | 493 |
| six-head CNN, AdamW, SVD-PGA | 186 | 70 | 249 | 493 |
| six-head CNN, AdamW, OSNMF-PGA | 163 | 93 | 197 | 545 |
| six-head CNN, AdamW, UPGrad | 198 | 58 | 279 | 463 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.678 [0.664, 0.692] | 0.633 [0.615, 0.650] | 0.759 [0.737, 0.781] | 0.822 [0.808, 0.837] | 0.715 [0.701, 0.729] |
| six-head CNN, AdamW, MGDA | 0.689 [0.673, 0.705] | 0.684 [0.664, 0.705] | 0.698 [0.676, 0.720] | 0.800 [0.786, 0.814] | 0.738 [0.723, 0.753] |
| six-head CNN, AdamW, MGDA-GN | 0.694 [0.681, 0.706] | 0.732 [0.716, 0.747] | 0.629 [0.609, 0.648] | 0.777 [0.767, 0.787] | 0.753 [0.742, 0.764] |
| six-head CNN, AdamW, MGDA-LN | 0.659 [0.645, 0.673] | 0.628 [0.611, 0.645] | 0.715 [0.693, 0.737] | 0.795 [0.782, 0.809] | 0.702 [0.688, 0.716] |
| six-head CNN, AdamW, MGDA-LGN | 0.665 [0.651, 0.678] | 0.636 [0.619, 0.651] | 0.717 [0.693, 0.742] | 0.799 [0.785, 0.813] | 0.708 [0.694, 0.721] |
| six-head CNN, AdamW, SVD-PGA | 0.627 [0.608, 0.646] | 0.557 [0.529, 0.582] | 0.751 [0.723, 0.776] | 0.798 [0.778, 0.816] | 0.656 [0.634, 0.676] |
| six-head CNN, AdamW, OSNMF-PGA | 0.688 [0.671, 0.703] | 0.677 [0.656, 0.695] | 0.709 [0.679, 0.737] | 0.804 [0.788, 0.820] | 0.735 [0.719, 0.749] |
| six-head CNN, AdamW, UPGrad | 0.673 [0.659, 0.688] | 0.623 [0.603, 0.642] | 0.762 [0.740, 0.787] | 0.822 [0.807, 0.837] | 0.709 [0.694, 0.724] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 403 | 234 | 87 | 274 |
| six-head CNN, AdamW, MGDA | 436 | 201 | 109 | 252 |
| six-head CNN, AdamW, MGDA-GN | 466 | 171 | 134 | 227 |
| six-head CNN, AdamW, MGDA-LN | 400 | 237 | 103 | 258 |
| six-head CNN, AdamW, MGDA-LGN | 405 | 232 | 102 | 259 |
| six-head CNN, AdamW, SVD-PGA | 355 | 282 | 90 | 271 |
| six-head CNN, AdamW, OSNMF-PGA | 431 | 206 | 105 | 256 |
| six-head CNN, AdamW, UPGrad | 397 | 240 | 86 | 275 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.583 [0.566, 0.600] | 0.409 [0.381, 0.437] | 0.778 [0.756, 0.801] | 0.675 [0.648, 0.703] | 0.509 [0.484, 0.535] |
| six-head CNN, AdamW, MGDA | 0.606 [0.587, 0.626] | 0.508 [0.477, 0.538] | 0.716 [0.693, 0.739] | 0.668 [0.645, 0.691] | 0.577 [0.551, 0.602] |
| six-head CNN, AdamW, MGDA-GN | 0.608 [0.592, 0.624] | 0.576 [0.553, 0.598] | 0.645 [0.622, 0.668] | 0.646 [0.629, 0.663] | 0.609 [0.591, 0.627] |
| six-head CNN, AdamW, MGDA-LN | 0.561 [0.544, 0.579] | 0.409 [0.384, 0.437] | 0.733 [0.710, 0.756] | 0.633 [0.608, 0.659] | 0.497 [0.472, 0.522] |
| six-head CNN, AdamW, MGDA-LGN | 0.570 [0.552, 0.587] | 0.422 [0.394, 0.449] | 0.736 [0.710, 0.759] | 0.642 [0.617, 0.667] | 0.509 [0.484, 0.533] |
| six-head CNN, AdamW, SVD-PGA | 0.575 [0.553, 0.596] | 0.409 [0.376, 0.442] | 0.761 [0.733, 0.787] | 0.659 [0.628, 0.689] | 0.505 [0.474, 0.535] |
| six-head CNN, AdamW, OSNMF-PGA | 0.607 [0.587, 0.628] | 0.500 [0.472, 0.528] | 0.727 [0.696, 0.759] | 0.673 [0.646, 0.702] | 0.574 [0.550, 0.599] |
| six-head CNN, AdamW, UPGrad | 0.587 [0.568, 0.607] | 0.414 [0.386, 0.442] | 0.781 [0.756, 0.804] | 0.680 [0.652, 0.709] | 0.515 [0.487, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 162 | 234 | 78 | 274 |
| six-head CNN, AdamW, MGDA | 201 | 195 | 100 | 252 |
| six-head CNN, AdamW, MGDA-GN | 228 | 168 | 125 | 227 |
| six-head CNN, AdamW, MGDA-LN | 162 | 234 | 94 | 258 |
| six-head CNN, AdamW, MGDA-LGN | 167 | 229 | 93 | 259 |
| six-head CNN, AdamW, SVD-PGA | 162 | 234 | 84 | 268 |
| six-head CNN, AdamW, OSNMF-PGA | 198 | 198 | 96 | 256 |
| six-head CNN, AdamW, UPGrad | 164 | 232 | 77 | 275 |
