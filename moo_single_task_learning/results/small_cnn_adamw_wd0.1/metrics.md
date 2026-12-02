# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.907 [0.893, 0.921] |
| six-head CNN, AdamW, MGDA | 0.862 [0.843, 0.879] |
| six-head CNN, AdamW, MGDA-GN | 0.833 [0.815, 0.851] |
| six-head CNN, AdamW, MGDA-LN | 0.830 [0.814, 0.845] |
| six-head CNN, AdamW, MGDA-LGN | 0.842 [0.826, 0.858] |
| six-head CNN, AdamW, SVD-PGA | 0.729 [0.716, 0.742] |
| six-head CNN, AdamW, OSNMF-PGA | 0.731 [0.715, 0.747] |
| six-head CNN, AdamW, UPGrad | 0.900 [0.888, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.935 | 0.991 |
| six-head CNN, AdamW, LS | Cab Franc | 0.792 | 0.934 |
| six-head CNN, AdamW, LS | Chardonnay | 0.992 | 0.899 |
| six-head CNN, AdamW, LS | Vidal | 0.908 | 0.822 |
| six-head CNN, AdamW, MGDA | Baco | 0.907 | 0.938 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.920 | 0.757 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.908 | 0.915 |
| six-head CNN, AdamW, MGDA | Vidal | 0.712 | 0.864 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.919 | 0.908 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.792 | 0.876 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.836 | 0.846 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.784 | 0.715 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.794 | 0.938 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.752 | 0.922 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.948 | 0.888 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.824 | 0.650 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.895 | 0.895 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.800 | 0.806 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.908 | 0.958 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.764 | 0.721 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.815 | 0.874 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.760 | 0.681 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.784 | 0.601 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.560 | 0.864 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.823 | 0.826 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.796 | 0.743 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.940 | 0.630 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.368 | 0.836 |
| six-head CNN, AdamW, UPGrad | Baco | 0.923 | 0.996 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.936 | 0.804 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 1.000 | 0.877 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.740 | 0.964 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 232 | 0 | 13 | 3 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 198 | 8 | 44 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 248 | 2 |
| six-head CNN, AdamW, LS | Vidal | 2 | 14 | 7 | 227 |
| six-head CNN, AdamW, MGDA | Baco | 225 | 0 | 13 | 10 |
| six-head CNN, AdamW, MGDA | Cab Franc | 1 | 230 | 3 | 16 |
| six-head CNN, AdamW, MGDA | Chardonnay | 4 | 17 | 227 | 2 |
| six-head CNN, AdamW, MGDA | Vidal | 10 | 57 | 5 | 178 |
| six-head CNN, AdamW, MGDA-GN | Baco | 228 | 0 | 19 | 1 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 2 | 198 | 7 | 43 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 7 | 209 | 34 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 21 | 21 | 12 | 196 |
| six-head CNN, AdamW, MGDA-LN | Baco | 197 | 3 | 5 | 43 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 188 | 5 | 57 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 1 | 1 | 237 | 11 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 12 | 12 | 20 | 206 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 222 | 2 | 3 | 21 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 200 | 6 | 44 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 14 | 227 | 9 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 26 | 32 | 1 | 191 |
| six-head CNN, AdamW, SVD-PGA | Baco | 202 | 0 | 46 | 0 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 9 | 190 | 35 | 16 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 2 | 46 | 196 | 6 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 18 | 43 | 49 | 140 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 204 | 1 | 41 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 18 | 199 | 19 | 14 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 13 | 235 | 2 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 25 | 55 | 78 | 92 |
| six-head CNN, AdamW, UPGrad | Baco | 229 | 3 | 12 | 4 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 234 | 13 | 3 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 250 | 0 |
| six-head CNN, AdamW, UPGrad | Vidal | 1 | 54 | 10 | 185 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.587 [0.572, 0.600] | 0.706 [0.682, 0.733] | 0.525 [0.509, 0.542] | 0.435 [0.422, 0.447] | 0.538 [0.522, 0.554] |
| six-head CNN, AdamW, MGDA | 0.570 [0.556, 0.583] | 0.580 [0.557, 0.600] | 0.564 [0.546, 0.580] | 0.408 [0.395, 0.421] | 0.479 [0.464, 0.494] |
| six-head CNN, AdamW, MGDA-GN | 0.563 [0.545, 0.580] | 0.792 [0.761, 0.824] | 0.444 [0.424, 0.465] | 0.424 [0.411, 0.437] | 0.553 [0.535, 0.570] |
| six-head CNN, AdamW, MGDA-LN | 0.564 [0.544, 0.586] | 0.706 [0.667, 0.745] | 0.491 [0.469, 0.515] | 0.418 [0.400, 0.436] | 0.525 [0.501, 0.548] |
| six-head CNN, AdamW, MGDA-LGN | 0.572 [0.557, 0.588] | 0.863 [0.831, 0.890] | 0.422 [0.404, 0.440] | 0.436 [0.425, 0.447] | 0.579 [0.563, 0.594] |
| six-head CNN, AdamW, SVD-PGA | 0.594 [0.584, 0.604] | 0.675 [0.659, 0.686] | 0.552 [0.540, 0.566] | 0.438 [0.429, 0.447] | 0.531 [0.521, 0.540] |
| six-head CNN, AdamW, OSNMF-PGA | 0.620 [0.600, 0.640] | 0.792 [0.757, 0.824] | 0.531 [0.507, 0.556] | 0.467 [0.450, 0.484] | 0.587 [0.566, 0.608] |
| six-head CNN, AdamW, UPGrad | 0.556 [0.544, 0.570] | 0.761 [0.737, 0.784] | 0.450 [0.434, 0.467] | 0.417 [0.407, 0.428] | 0.539 [0.525, 0.552] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 180 | 75 | 234 | 259 |
| six-head CNN, AdamW, MGDA | 148 | 107 | 215 | 278 |
| six-head CNN, AdamW, MGDA-GN | 202 | 53 | 274 | 219 |
| six-head CNN, AdamW, MGDA-LN | 180 | 75 | 251 | 242 |
| six-head CNN, AdamW, MGDA-LGN | 220 | 35 | 285 | 208 |
| six-head CNN, AdamW, SVD-PGA | 172 | 83 | 221 | 272 |
| six-head CNN, AdamW, OSNMF-PGA | 202 | 53 | 231 | 262 |
| six-head CNN, AdamW, UPGrad | 194 | 61 | 271 | 222 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.685 [0.674, 0.696] | 0.703 [0.676, 0.727] | 0.679 [0.667, 0.690] | 0.431 [0.418, 0.443] | 0.534 [0.518, 0.549] |
| six-head CNN, AdamW, MGDA | 0.668 [0.656, 0.679] | 0.578 [0.555, 0.598] | 0.699 [0.686, 0.713] | 0.399 [0.385, 0.413] | 0.472 [0.456, 0.487] |
| six-head CNN, AdamW, MGDA-GN | 0.666 [0.652, 0.680] | 0.789 [0.758, 0.820] | 0.624 [0.609, 0.639] | 0.420 [0.406, 0.434] | 0.548 [0.530, 0.566] |
| six-head CNN, AdamW, MGDA-LN | 0.637 [0.619, 0.655] | 0.703 [0.664, 0.746] | 0.615 [0.594, 0.633] | 0.386 [0.368, 0.405] | 0.499 [0.475, 0.523] |
| six-head CNN, AdamW, MGDA-LGN | 0.663 [0.648, 0.676] | 0.859 [0.828, 0.887] | 0.596 [0.581, 0.611] | 0.423 [0.410, 0.436] | 0.567 [0.550, 0.583] |
| six-head CNN, AdamW, SVD-PGA | 0.672 [0.661, 0.682] | 0.672 [0.656, 0.684] | 0.673 [0.659, 0.686] | 0.414 [0.403, 0.425] | 0.513 [0.501, 0.523] |
| six-head CNN, AdamW, OSNMF-PGA | 0.705 [0.690, 0.721] | 0.789 [0.754, 0.820] | 0.677 [0.659, 0.694] | 0.457 [0.441, 0.475] | 0.579 [0.559, 0.599] |
| six-head CNN, AdamW, UPGrad | 0.586 [0.572, 0.599] | 0.758 [0.734, 0.781] | 0.527 [0.511, 0.543] | 0.356 [0.345, 0.366] | 0.484 [0.471, 0.497] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 180 | 76 | 238 | 504 |
| six-head CNN, AdamW, MGDA | 148 | 108 | 223 | 519 |
| six-head CNN, AdamW, MGDA-GN | 202 | 54 | 279 | 463 |
| six-head CNN, AdamW, MGDA-LN | 180 | 76 | 286 | 456 |
| six-head CNN, AdamW, MGDA-LGN | 220 | 36 | 300 | 442 |
| six-head CNN, AdamW, SVD-PGA | 172 | 84 | 243 | 499 |
| six-head CNN, AdamW, OSNMF-PGA | 202 | 54 | 240 | 502 |
| six-head CNN, AdamW, UPGrad | 194 | 62 | 351 | 391 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.682 [0.668, 0.697] | 0.648 [0.631, 0.664] | 0.742 [0.720, 0.767] | 0.816 [0.802, 0.832] | 0.723 [0.710, 0.736] |
| six-head CNN, AdamW, MGDA | 0.684 [0.670, 0.698] | 0.699 [0.681, 0.716] | 0.659 [0.634, 0.684] | 0.783 [0.770, 0.797] | 0.739 [0.726, 0.751] |
| six-head CNN, AdamW, MGDA-GN | 0.679 [0.664, 0.693] | 0.664 [0.645, 0.681] | 0.706 [0.681, 0.731] | 0.800 [0.785, 0.814] | 0.726 [0.711, 0.738] |
| six-head CNN, AdamW, MGDA-LN | 0.660 [0.645, 0.675] | 0.639 [0.619, 0.658] | 0.698 [0.673, 0.723] | 0.789 [0.774, 0.803] | 0.706 [0.691, 0.721] |
| six-head CNN, AdamW, MGDA-LGN | 0.678 [0.666, 0.689] | 0.641 [0.625, 0.655] | 0.745 [0.726, 0.765] | 0.816 [0.804, 0.828] | 0.718 [0.706, 0.729] |
| six-head CNN, AdamW, SVD-PGA | 0.653 [0.637, 0.669] | 0.600 [0.579, 0.619] | 0.748 [0.723, 0.773] | 0.808 [0.791, 0.825] | 0.688 [0.671, 0.703] |
| six-head CNN, AdamW, OSNMF-PGA | 0.679 [0.665, 0.692] | 0.637 [0.622, 0.651] | 0.753 [0.729, 0.778] | 0.820 [0.805, 0.836] | 0.717 [0.705, 0.729] |
| six-head CNN, AdamW, UPGrad | 0.648 [0.635, 0.661] | 0.560 [0.543, 0.579] | 0.803 [0.784, 0.823] | 0.834 [0.821, 0.848] | 0.670 [0.655, 0.685] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 413 | 224 | 93 | 268 |
| six-head CNN, AdamW, MGDA | 445 | 192 | 123 | 238 |
| six-head CNN, AdamW, MGDA-GN | 423 | 214 | 106 | 255 |
| six-head CNN, AdamW, MGDA-LN | 407 | 230 | 109 | 252 |
| six-head CNN, AdamW, MGDA-LGN | 408 | 229 | 92 | 269 |
| six-head CNN, AdamW, SVD-PGA | 382 | 255 | 91 | 270 |
| six-head CNN, AdamW, OSNMF-PGA | 406 | 231 | 89 | 272 |
| six-head CNN, AdamW, UPGrad | 357 | 280 | 71 | 290 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.591 [0.574, 0.610] | 0.439 [0.412, 0.465] | 0.761 [0.739, 0.790] | 0.674 [0.649, 0.703] | 0.532 [0.507, 0.556] |
| six-head CNN, AdamW, MGDA | 0.594 [0.575, 0.612] | 0.520 [0.495, 0.545] | 0.676 [0.651, 0.705] | 0.644 [0.622, 0.667] | 0.575 [0.554, 0.598] |
| six-head CNN, AdamW, MGDA-GN | 0.586 [0.566, 0.606] | 0.462 [0.434, 0.492] | 0.724 [0.696, 0.750] | 0.654 [0.626, 0.679] | 0.541 [0.516, 0.566] |
| six-head CNN, AdamW, MGDA-LN | 0.584 [0.567, 0.603] | 0.470 [0.444, 0.495] | 0.713 [0.690, 0.736] | 0.648 [0.625, 0.671] | 0.545 [0.521, 0.568] |
| six-head CNN, AdamW, MGDA-LGN | 0.588 [0.574, 0.603] | 0.437 [0.417, 0.457] | 0.759 [0.739, 0.778] | 0.671 [0.650, 0.692] | 0.529 [0.511, 0.549] |
| six-head CNN, AdamW, SVD-PGA | 0.564 [0.544, 0.583] | 0.386 [0.356, 0.414] | 0.764 [0.739, 0.790] | 0.648 [0.618, 0.680] | 0.484 [0.455, 0.512] |
| six-head CNN, AdamW, OSNMF-PGA | 0.591 [0.575, 0.608] | 0.429 [0.409, 0.452] | 0.773 [0.747, 0.798] | 0.680 [0.653, 0.707] | 0.526 [0.506, 0.547] |
| six-head CNN, AdamW, UPGrad | 0.547 [0.531, 0.564] | 0.301 [0.273, 0.328] | 0.824 [0.804, 0.844] | 0.657 [0.624, 0.690] | 0.412 [0.382, 0.441] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 174 | 222 | 84 | 268 |
| six-head CNN, AdamW, MGDA | 206 | 190 | 114 | 238 |
| six-head CNN, AdamW, MGDA-GN | 183 | 213 | 97 | 255 |
| six-head CNN, AdamW, MGDA-LN | 186 | 210 | 101 | 251 |
| six-head CNN, AdamW, MGDA-LGN | 173 | 223 | 85 | 267 |
| six-head CNN, AdamW, SVD-PGA | 153 | 243 | 83 | 269 |
| six-head CNN, AdamW, OSNMF-PGA | 170 | 226 | 80 | 272 |
| six-head CNN, AdamW, UPGrad | 119 | 277 | 62 | 290 |
