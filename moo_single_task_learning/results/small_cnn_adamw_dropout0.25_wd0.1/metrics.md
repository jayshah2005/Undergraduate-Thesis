# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.886 [0.873, 0.900] |
| six-head CNN, AdamW, MGDA | 0.867 [0.849, 0.882] |
| six-head CNN, AdamW, MGDA-GN | 0.865 [0.853, 0.877] |
| six-head CNN, AdamW, MGDA-LN | 0.848 [0.832, 0.864] |
| six-head CNN, AdamW, MGDA-LGN | 0.897 [0.885, 0.909] |
| six-head CNN, AdamW, SVD-PGA | 0.797 [0.781, 0.812] |
| six-head CNN, AdamW, OSNMF-PGA | 0.787 [0.773, 0.801] |
| six-head CNN, AdamW, UPGrad | 0.889 [0.877, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.935 | 0.835 |
| six-head CNN, AdamW, LS | Cab Franc | 0.940 | 0.833 |
| six-head CNN, AdamW, LS | Chardonnay | 0.936 | 0.932 |
| six-head CNN, AdamW, LS | Vidal | 0.732 | 0.979 |
| six-head CNN, AdamW, MGDA | Baco | 0.956 | 0.988 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.752 | 0.825 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.980 | 0.914 |
| six-head CNN, AdamW, MGDA | Vidal | 0.780 | 0.744 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.863 | 0.735 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.828 | 0.932 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.988 | 0.898 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.780 | 0.929 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.879 | 0.858 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.780 | 0.848 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.972 | 0.841 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.760 | 0.844 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.984 | 0.984 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.960 | 0.743 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.916 | 0.962 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.728 | 0.963 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.919 | 0.946 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.740 | 0.740 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.928 | 0.714 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.600 | 0.824 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.871 | 0.844 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.700 | 0.956 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.984 | 0.670 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.592 | 0.771 |
| six-head CNN, AdamW, UPGrad | Baco | 0.960 | 0.933 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.800 | 0.870 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.992 | 0.954 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.804 | 0.794 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 232 | 0 | 15 | 1 |
| six-head CNN, AdamW, LS | Cab Franc | 10 | 235 | 2 | 3 |
| six-head CNN, AdamW, LS | Chardonnay | 3 | 13 | 234 | 0 |
| six-head CNN, AdamW, LS | Vidal | 33 | 34 | 0 | 183 |
| six-head CNN, AdamW, MGDA | Baco | 237 | 1 | 7 | 3 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 188 | 1 | 61 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 2 | 245 | 3 |
| six-head CNN, AdamW, MGDA | Vidal | 3 | 37 | 15 | 195 |
| six-head CNN, AdamW, MGDA-GN | Baco | 214 | 0 | 23 | 11 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 38 | 207 | 3 | 2 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 1 | 0 | 247 | 2 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 38 | 15 | 2 | 195 |
| six-head CNN, AdamW, MGDA-LN | Baco | 218 | 1 | 8 | 21 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 7 | 195 | 35 | 13 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 6 | 243 | 1 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 29 | 28 | 3 | 190 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 244 | 1 | 1 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 240 | 8 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 18 | 229 | 3 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 4 | 64 | 0 | 182 |
| six-head CNN, AdamW, SVD-PGA | Baco | 228 | 0 | 13 | 7 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 6 | 185 | 35 | 24 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 1 | 16 | 232 | 1 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 6 | 49 | 45 | 150 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 216 | 5 | 18 | 9 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 5 | 175 | 38 | 32 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 1 | 246 | 3 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 35 | 2 | 65 | 148 |
| six-head CNN, AdamW, UPGrad | Baco | 238 | 0 | 8 | 2 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 200 | 2 | 48 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, UPGrad | Vidal | 17 | 30 | 2 | 201 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.603 [0.584, 0.623] | 0.706 [0.675, 0.737] | 0.550 [0.527, 0.574] | 0.448 [0.431, 0.466] | 0.548 [0.528, 0.569] |
| six-head CNN, AdamW, MGDA | 0.587 [0.574, 0.600] | 0.725 [0.698, 0.753] | 0.515 [0.501, 0.529] | 0.436 [0.424, 0.449] | 0.545 [0.529, 0.561] |
| six-head CNN, AdamW, MGDA-GN | 0.623 [0.610, 0.638] | 0.659 [0.635, 0.678] | 0.604 [0.586, 0.623] | 0.463 [0.449, 0.477] | 0.544 [0.528, 0.559] |
| six-head CNN, AdamW, MGDA-LN | 0.646 [0.626, 0.666] | 0.722 [0.686, 0.757] | 0.606 [0.584, 0.631] | 0.487 [0.467, 0.507] | 0.581 [0.559, 0.603] |
| six-head CNN, AdamW, MGDA-LGN | 0.582 [0.561, 0.603] | 0.796 [0.761, 0.831] | 0.471 [0.444, 0.497] | 0.438 [0.422, 0.455] | 0.565 [0.543, 0.586] |
| six-head CNN, AdamW, SVD-PGA | 0.639 [0.623, 0.656] | 0.749 [0.722, 0.776] | 0.582 [0.562, 0.602] | 0.481 [0.466, 0.497] | 0.586 [0.568, 0.604] |
| six-head CNN, AdamW, OSNMF-PGA | 0.610 [0.594, 0.626] | 0.616 [0.588, 0.639] | 0.606 [0.588, 0.625] | 0.447 [0.431, 0.464] | 0.518 [0.500, 0.536] |
| six-head CNN, AdamW, UPGrad | 0.590 [0.574, 0.604] | 0.714 [0.690, 0.741] | 0.525 [0.507, 0.544] | 0.438 [0.424, 0.450] | 0.542 [0.526, 0.558] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 180 | 75 | 222 | 271 |
| six-head CNN, AdamW, MGDA | 185 | 70 | 239 | 254 |
| six-head CNN, AdamW, MGDA-GN | 168 | 87 | 195 | 298 |
| six-head CNN, AdamW, MGDA-LN | 184 | 71 | 194 | 299 |
| six-head CNN, AdamW, MGDA-LGN | 203 | 52 | 261 | 232 |
| six-head CNN, AdamW, SVD-PGA | 191 | 64 | 206 | 287 |
| six-head CNN, AdamW, OSNMF-PGA | 157 | 98 | 194 | 299 |
| six-head CNN, AdamW, UPGrad | 182 | 73 | 234 | 259 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.697 [0.682, 0.712] | 0.703 [0.672, 0.734] | 0.695 [0.679, 0.713] | 0.443 [0.426, 0.462] | 0.544 [0.523, 0.565] |
| six-head CNN, AdamW, MGDA | 0.688 [0.677, 0.699] | 0.723 [0.695, 0.750] | 0.677 [0.666, 0.687] | 0.435 [0.423, 0.448] | 0.543 [0.527, 0.560] |
| six-head CNN, AdamW, MGDA-GN | 0.701 [0.687, 0.713] | 0.656 [0.633, 0.676] | 0.717 [0.701, 0.732] | 0.444 [0.428, 0.460] | 0.530 [0.513, 0.545] |
| six-head CNN, AdamW, MGDA-LN | 0.721 [0.705, 0.737] | 0.719 [0.684, 0.754] | 0.722 [0.705, 0.740] | 0.472 [0.452, 0.492] | 0.570 [0.547, 0.593] |
| six-head CNN, AdamW, MGDA-LGN | 0.654 [0.637, 0.672] | 0.793 [0.758, 0.828] | 0.606 [0.585, 0.627] | 0.410 [0.394, 0.427] | 0.541 [0.521, 0.561] |
| six-head CNN, AdamW, SVD-PGA | 0.720 [0.706, 0.734] | 0.746 [0.719, 0.773] | 0.712 [0.697, 0.726] | 0.472 [0.455, 0.489] | 0.578 [0.559, 0.596] |
| six-head CNN, AdamW, OSNMF-PGA | 0.676 [0.662, 0.690] | 0.613 [0.586, 0.637] | 0.698 [0.682, 0.714] | 0.412 [0.395, 0.429] | 0.493 [0.474, 0.511] |
| six-head CNN, AdamW, UPGrad | 0.674 [0.661, 0.687] | 0.711 [0.688, 0.734] | 0.662 [0.647, 0.677] | 0.420 [0.407, 0.434] | 0.528 [0.512, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 180 | 76 | 226 | 516 |
| six-head CNN, AdamW, MGDA | 185 | 71 | 240 | 502 |
| six-head CNN, AdamW, MGDA-GN | 168 | 88 | 210 | 532 |
| six-head CNN, AdamW, MGDA-LN | 184 | 72 | 206 | 536 |
| six-head CNN, AdamW, MGDA-LGN | 203 | 53 | 292 | 450 |
| six-head CNN, AdamW, SVD-PGA | 191 | 65 | 214 | 528 |
| six-head CNN, AdamW, OSNMF-PGA | 157 | 99 | 224 | 518 |
| six-head CNN, AdamW, UPGrad | 182 | 74 | 251 | 491 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.683 [0.669, 0.697] | 0.609 [0.590, 0.628] | 0.814 [0.789, 0.837] | 0.853 [0.836, 0.869] | 0.711 [0.696, 0.725] |
| six-head CNN, AdamW, MGDA | 0.667 [0.653, 0.682] | 0.615 [0.598, 0.633] | 0.759 [0.737, 0.784] | 0.818 [0.803, 0.834] | 0.703 [0.689, 0.716] |
| six-head CNN, AdamW, MGDA-GN | 0.693 [0.681, 0.705] | 0.694 [0.680, 0.708] | 0.693 [0.670, 0.712] | 0.799 [0.788, 0.811] | 0.743 [0.732, 0.753] |
| six-head CNN, AdamW, MGDA-LN | 0.669 [0.655, 0.683] | 0.669 [0.653, 0.686] | 0.670 [0.645, 0.698] | 0.782 [0.768, 0.796] | 0.721 [0.708, 0.734] |
| six-head CNN, AdamW, MGDA-LGN | 0.655 [0.640, 0.670] | 0.623 [0.604, 0.641] | 0.712 [0.687, 0.737] | 0.792 [0.777, 0.808] | 0.698 [0.682, 0.712] |
| six-head CNN, AdamW, SVD-PGA | 0.642 [0.629, 0.654] | 0.543 [0.526, 0.560] | 0.817 [0.798, 0.837] | 0.840 [0.825, 0.854] | 0.660 [0.645, 0.674] |
| six-head CNN, AdamW, OSNMF-PGA | 0.644 [0.628, 0.661] | 0.620 [0.597, 0.642] | 0.687 [0.662, 0.715] | 0.778 [0.763, 0.793] | 0.690 [0.672, 0.707] |
| six-head CNN, AdamW, UPGrad | 0.670 [0.656, 0.683] | 0.622 [0.606, 0.636] | 0.756 [0.731, 0.778] | 0.818 [0.803, 0.833] | 0.707 [0.694, 0.719] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 388 | 249 | 67 | 294 |
| six-head CNN, AdamW, MGDA | 392 | 245 | 87 | 274 |
| six-head CNN, AdamW, MGDA-GN | 442 | 195 | 111 | 250 |
| six-head CNN, AdamW, MGDA-LN | 426 | 211 | 119 | 242 |
| six-head CNN, AdamW, MGDA-LGN | 397 | 240 | 104 | 257 |
| six-head CNN, AdamW, SVD-PGA | 346 | 291 | 66 | 295 |
| six-head CNN, AdamW, OSNMF-PGA | 395 | 242 | 113 | 248 |
| six-head CNN, AdamW, UPGrad | 396 | 241 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.592 [0.574, 0.610] | 0.379 [0.351, 0.407] | 0.832 [0.807, 0.855] | 0.718 [0.685, 0.750] | 0.496 [0.468, 0.524] |
| six-head CNN, AdamW, MGDA | 0.568 [0.549, 0.587] | 0.381 [0.354, 0.409] | 0.778 [0.753, 0.801] | 0.659 [0.630, 0.690] | 0.483 [0.456, 0.510] |
| six-head CNN, AdamW, MGDA-GN | 0.604 [0.588, 0.620] | 0.510 [0.487, 0.533] | 0.710 [0.688, 0.733] | 0.664 [0.646, 0.684] | 0.577 [0.557, 0.596] |
| six-head CNN, AdamW, MGDA-LN | 0.575 [0.556, 0.592] | 0.475 [0.449, 0.500] | 0.688 [0.662, 0.713] | 0.631 [0.608, 0.654] | 0.542 [0.519, 0.564] |
| six-head CNN, AdamW, MGDA-LGN | 0.557 [0.537, 0.575] | 0.407 [0.381, 0.434] | 0.727 [0.702, 0.753] | 0.626 [0.598, 0.652] | 0.493 [0.466, 0.519] |
| six-head CNN, AdamW, SVD-PGA | 0.541 [0.525, 0.557] | 0.280 [0.258, 0.306] | 0.835 [0.815, 0.852] | 0.657 [0.623, 0.689] | 0.393 [0.366, 0.421] |
| six-head CNN, AdamW, OSNMF-PGA | 0.567 [0.547, 0.586] | 0.449 [0.419, 0.477] | 0.699 [0.673, 0.724] | 0.627 [0.601, 0.651] | 0.524 [0.496, 0.548] |
| six-head CNN, AdamW, UPGrad | 0.574 [0.556, 0.591] | 0.394 [0.369, 0.419] | 0.776 [0.750, 0.798] | 0.664 [0.636, 0.690] | 0.494 [0.469, 0.518] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 150 | 246 | 59 | 293 |
| six-head CNN, AdamW, MGDA | 151 | 245 | 78 | 274 |
| six-head CNN, AdamW, MGDA-GN | 202 | 194 | 102 | 250 |
| six-head CNN, AdamW, MGDA-LN | 188 | 208 | 110 | 242 |
| six-head CNN, AdamW, MGDA-LGN | 161 | 235 | 96 | 256 |
| six-head CNN, AdamW, SVD-PGA | 111 | 285 | 58 | 294 |
| six-head CNN, AdamW, OSNMF-PGA | 178 | 218 | 106 | 246 |
| six-head CNN, AdamW, UPGrad | 156 | 240 | 79 | 273 |
