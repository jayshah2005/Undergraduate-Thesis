# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.882 [0.871, 0.893] |
| six-head CNN, AdamW, MGDA | 0.839 [0.822, 0.855] |
| six-head CNN, AdamW, MGDA-GN | 0.881 [0.868, 0.893] |
| six-head CNN, AdamW, MGDA-LN | 0.853 [0.837, 0.868] |
| six-head CNN, AdamW, MGDA-LGN | 0.885 [0.870, 0.899] |
| six-head CNN, AdamW, SVD-PGA | 0.859 [0.848, 0.871] |
| six-head CNN, AdamW, OSNMF-PGA | 0.875 [0.860, 0.889] |
| six-head CNN, AdamW, UPGrad | 0.879 [0.867, 0.891] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.952 | 0.918 |
| six-head CNN, AdamW, LS | Cab Franc | 0.808 | 0.856 |
| six-head CNN, AdamW, LS | Chardonnay | 0.972 | 0.931 |
| six-head CNN, AdamW, LS | Vidal | 0.796 | 0.816 |
| six-head CNN, AdamW, MGDA | Baco | 0.907 | 0.983 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.784 | 0.766 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.876 | 0.952 |
| six-head CNN, AdamW, MGDA | Vidal | 0.788 | 0.696 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.899 | 0.957 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.832 | 0.842 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.996 | 0.915 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.796 | 0.809 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.899 | 0.945 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.836 | 0.813 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.908 | 0.915 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.768 | 0.747 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.911 | 0.934 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.816 | 0.879 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.980 | 0.950 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.832 | 0.782 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.855 | 0.880 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.772 | 0.937 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.984 | 0.869 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.824 | 0.769 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.875 | 0.956 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.736 | 0.948 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.968 | 0.931 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.920 | 0.726 |
| six-head CNN, AdamW, UPGrad | Baco | 0.968 | 0.952 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.844 | 0.818 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.932 | 0.963 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.772 | 0.785 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 236 | 0 | 5 | 7 |
| six-head CNN, AdamW, LS | Cab Franc | 3 | 202 | 13 | 32 |
| six-head CNN, AdamW, LS | Chardonnay | 1 | 0 | 243 | 6 |
| six-head CNN, AdamW, LS | Vidal | 17 | 34 | 0 | 199 |
| six-head CNN, AdamW, MGDA | Baco | 225 | 0 | 11 | 12 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 196 | 0 | 54 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 11 | 219 | 20 |
| six-head CNN, AdamW, MGDA | Vidal | 4 | 49 | 0 | 197 |
| six-head CNN, AdamW, MGDA-GN | Baco | 223 | 0 | 16 | 9 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 1 | 208 | 4 | 37 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 9 | 39 | 3 | 199 |
| six-head CNN, AdamW, MGDA-LN | Baco | 223 | 1 | 17 | 7 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 209 | 0 | 41 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 6 | 227 | 17 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 13 | 41 | 4 | 192 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 226 | 0 | 12 | 10 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 1 | 204 | 0 | 45 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 2 | 245 | 3 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 15 | 26 | 1 | 208 |
| six-head CNN, AdamW, SVD-PGA | Baco | 212 | 0 | 29 | 7 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 2 | 193 | 4 | 51 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 27 | 13 | 4 | 206 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 217 | 0 | 15 | 16 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 1 | 184 | 1 | 64 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 9 | 9 | 2 | 230 |
| six-head CNN, AdamW, UPGrad | Baco | 240 | 0 | 7 | 1 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 211 | 2 | 37 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 1 | 1 | 233 | 15 |
| six-head CNN, AdamW, UPGrad | Vidal | 11 | 46 | 0 | 193 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.594 [0.579, 0.610] | 0.651 [0.627, 0.671] | 0.564 [0.546, 0.584] | 0.436 [0.422, 0.450] | 0.522 [0.506, 0.537] |
| six-head CNN, AdamW, MGDA | 0.561 [0.547, 0.576] | 0.565 [0.537, 0.588] | 0.560 [0.544, 0.578] | 0.399 [0.384, 0.413] | 0.468 [0.449, 0.485] |
| six-head CNN, AdamW, MGDA-GN | 0.615 [0.600, 0.630] | 0.682 [0.659, 0.706] | 0.580 [0.562, 0.598] | 0.457 [0.443, 0.471] | 0.547 [0.531, 0.563] |
| six-head CNN, AdamW, MGDA-LN | 0.615 [0.600, 0.630] | 0.741 [0.714, 0.769] | 0.550 [0.533, 0.568] | 0.460 [0.447, 0.473] | 0.568 [0.551, 0.584] |
| six-head CNN, AdamW, MGDA-LGN | 0.556 [0.540, 0.572] | 0.714 [0.686, 0.741] | 0.475 [0.454, 0.495] | 0.413 [0.399, 0.426] | 0.523 [0.506, 0.539] |
| six-head CNN, AdamW, SVD-PGA | 0.587 [0.571, 0.604] | 0.682 [0.651, 0.710] | 0.538 [0.517, 0.558] | 0.433 [0.418, 0.448] | 0.530 [0.511, 0.548] |
| six-head CNN, AdamW, OSNMF-PGA | 0.551 [0.540, 0.562] | 0.702 [0.678, 0.725] | 0.473 [0.460, 0.485] | 0.408 [0.398, 0.417] | 0.516 [0.502, 0.529] |
| six-head CNN, AdamW, UPGrad | 0.583 [0.570, 0.596] | 0.753 [0.729, 0.776] | 0.495 [0.479, 0.511] | 0.435 [0.425, 0.446] | 0.552 [0.538, 0.566] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 166 | 89 | 215 | 278 |
| six-head CNN, AdamW, MGDA | 144 | 111 | 217 | 276 |
| six-head CNN, AdamW, MGDA-GN | 174 | 81 | 207 | 286 |
| six-head CNN, AdamW, MGDA-LN | 189 | 66 | 222 | 271 |
| six-head CNN, AdamW, MGDA-LGN | 182 | 73 | 259 | 234 |
| six-head CNN, AdamW, SVD-PGA | 174 | 81 | 228 | 265 |
| six-head CNN, AdamW, OSNMF-PGA | 179 | 76 | 260 | 233 |
| six-head CNN, AdamW, UPGrad | 192 | 63 | 249 | 244 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.689 [0.677, 0.701] | 0.648 [0.625, 0.668] | 0.704 [0.689, 0.718] | 0.430 [0.416, 0.445] | 0.517 [0.501, 0.532] |
| six-head CNN, AdamW, MGDA | 0.665 [0.653, 0.677] | 0.562 [0.535, 0.586] | 0.701 [0.687, 0.714] | 0.393 [0.378, 0.408] | 0.463 [0.445, 0.480] |
| six-head CNN, AdamW, MGDA-GN | 0.703 [0.691, 0.714] | 0.680 [0.656, 0.703] | 0.712 [0.697, 0.725] | 0.448 [0.434, 0.463] | 0.540 [0.524, 0.556] |
| six-head CNN, AdamW, MGDA-LN | 0.702 [0.690, 0.714] | 0.738 [0.711, 0.766] | 0.690 [0.677, 0.704] | 0.451 [0.437, 0.465] | 0.560 [0.543, 0.577] |
| six-head CNN, AdamW, MGDA-LGN | 0.620 [0.607, 0.632] | 0.711 [0.680, 0.738] | 0.589 [0.575, 0.602] | 0.374 [0.361, 0.385] | 0.490 [0.473, 0.505] |
| six-head CNN, AdamW, SVD-PGA | 0.687 [0.675, 0.700] | 0.680 [0.648, 0.707] | 0.690 [0.677, 0.704] | 0.431 [0.416, 0.446] | 0.527 [0.508, 0.545] |
| six-head CNN, AdamW, OSNMF-PGA | 0.598 [0.585, 0.611] | 0.699 [0.676, 0.723] | 0.563 [0.549, 0.580] | 0.356 [0.345, 0.367] | 0.472 [0.457, 0.485] |
| six-head CNN, AdamW, UPGrad | 0.667 [0.656, 0.678] | 0.750 [0.727, 0.773] | 0.639 [0.625, 0.652] | 0.417 [0.406, 0.429] | 0.536 [0.522, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 166 | 90 | 220 | 522 |
| six-head CNN, AdamW, MGDA | 144 | 112 | 222 | 520 |
| six-head CNN, AdamW, MGDA-GN | 174 | 82 | 214 | 528 |
| six-head CNN, AdamW, MGDA-LN | 189 | 67 | 230 | 512 |
| six-head CNN, AdamW, MGDA-LGN | 182 | 74 | 305 | 437 |
| six-head CNN, AdamW, SVD-PGA | 174 | 82 | 230 | 512 |
| six-head CNN, AdamW, OSNMF-PGA | 179 | 77 | 324 | 418 |
| six-head CNN, AdamW, UPGrad | 192 | 64 | 268 | 474 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.673 [0.659, 0.687] | 0.615 [0.598, 0.633] | 0.776 [0.753, 0.798] | 0.829 [0.814, 0.844] | 0.706 [0.692, 0.720] |
| six-head CNN, AdamW, MGDA | 0.652 [0.638, 0.666] | 0.590 [0.571, 0.608] | 0.762 [0.740, 0.781] | 0.814 [0.800, 0.828] | 0.684 [0.669, 0.699] |
| six-head CNN, AdamW, MGDA-GN | 0.683 [0.667, 0.699] | 0.636 [0.615, 0.655] | 0.767 [0.740, 0.795] | 0.828 [0.811, 0.845] | 0.719 [0.703, 0.735] |
| six-head CNN, AdamW, MGDA-LN | 0.682 [0.664, 0.699] | 0.648 [0.626, 0.670] | 0.742 [0.715, 0.770] | 0.816 [0.799, 0.834] | 0.723 [0.705, 0.739] |
| six-head CNN, AdamW, MGDA-LGN | 0.674 [0.658, 0.690] | 0.650 [0.631, 0.669] | 0.717 [0.690, 0.745] | 0.802 [0.786, 0.819] | 0.718 [0.703, 0.733] |
| six-head CNN, AdamW, SVD-PGA | 0.670 [0.652, 0.689] | 0.661 [0.637, 0.683] | 0.687 [0.654, 0.720] | 0.788 [0.770, 0.808] | 0.719 [0.702, 0.736] |
| six-head CNN, AdamW, OSNMF-PGA | 0.676 [0.658, 0.694] | 0.625 [0.603, 0.647] | 0.767 [0.742, 0.792] | 0.826 [0.809, 0.843] | 0.711 [0.694, 0.729] |
| six-head CNN, AdamW, UPGrad | 0.678 [0.661, 0.694] | 0.656 [0.633, 0.678] | 0.717 [0.690, 0.745] | 0.804 [0.788, 0.821] | 0.723 [0.705, 0.739] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 392 | 245 | 81 | 280 |
| six-head CNN, AdamW, MGDA | 376 | 261 | 86 | 275 |
| six-head CNN, AdamW, MGDA-GN | 405 | 232 | 84 | 277 |
| six-head CNN, AdamW, MGDA-LN | 413 | 224 | 93 | 268 |
| six-head CNN, AdamW, MGDA-LGN | 414 | 223 | 102 | 259 |
| six-head CNN, AdamW, SVD-PGA | 421 | 216 | 113 | 248 |
| six-head CNN, AdamW, OSNMF-PGA | 398 | 239 | 84 | 277 |
| six-head CNN, AdamW, UPGrad | 418 | 219 | 102 | 259 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.578 [0.560, 0.596] | 0.384 [0.356, 0.409] | 0.795 [0.773, 0.818] | 0.679 [0.650, 0.707] | 0.490 [0.463, 0.517] |
| six-head CNN, AdamW, MGDA | 0.555 [0.536, 0.572] | 0.354 [0.328, 0.381] | 0.781 [0.759, 0.804] | 0.645 [0.616, 0.674] | 0.457 [0.429, 0.485] |
| six-head CNN, AdamW, MGDA-GN | 0.595 [0.574, 0.616] | 0.427 [0.394, 0.460] | 0.784 [0.759, 0.810] | 0.690 [0.659, 0.721] | 0.527 [0.496, 0.557] |
| six-head CNN, AdamW, MGDA-LN | 0.595 [0.572, 0.618] | 0.447 [0.412, 0.482] | 0.761 [0.733, 0.790] | 0.678 [0.648, 0.709] | 0.539 [0.508, 0.568] |
| six-head CNN, AdamW, MGDA-LGN | 0.587 [0.566, 0.606] | 0.457 [0.429, 0.485] | 0.733 [0.705, 0.761] | 0.658 [0.629, 0.687] | 0.539 [0.514, 0.564] |
| six-head CNN, AdamW, SVD-PGA | 0.588 [0.566, 0.612] | 0.487 [0.455, 0.520] | 0.702 [0.668, 0.733] | 0.648 [0.618, 0.678] | 0.556 [0.528, 0.585] |
| six-head CNN, AdamW, OSNMF-PGA | 0.598 [0.576, 0.619] | 0.432 [0.399, 0.465] | 0.784 [0.756, 0.810] | 0.692 [0.662, 0.723] | 0.532 [0.501, 0.563] |
| six-head CNN, AdamW, UPGrad | 0.588 [0.564, 0.610] | 0.457 [0.422, 0.492] | 0.736 [0.705, 0.764] | 0.661 [0.631, 0.691] | 0.540 [0.508, 0.571] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 152 | 244 | 72 | 280 |
| six-head CNN, AdamW, MGDA | 140 | 256 | 77 | 275 |
| six-head CNN, AdamW, MGDA-GN | 169 | 227 | 76 | 276 |
| six-head CNN, AdamW, MGDA-LN | 177 | 219 | 84 | 268 |
| six-head CNN, AdamW, MGDA-LGN | 181 | 215 | 94 | 258 |
| six-head CNN, AdamW, SVD-PGA | 193 | 203 | 105 | 247 |
| six-head CNN, AdamW, OSNMF-PGA | 171 | 225 | 76 | 276 |
| six-head CNN, AdamW, UPGrad | 181 | 215 | 93 | 259 |
