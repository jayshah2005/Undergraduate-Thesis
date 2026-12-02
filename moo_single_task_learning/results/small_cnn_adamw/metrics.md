# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.880 [0.868, 0.891] |
| six-head CNN, AdamW, MGDA | 0.888 [0.873, 0.902] |
| six-head CNN, AdamW, MGDA-GN | 0.832 [0.816, 0.848] |
| six-head CNN, AdamW, MGDA-LN | 0.845 [0.831, 0.859] |
| six-head CNN, AdamW, MGDA-LGN | 0.863 [0.847, 0.877] |
| six-head CNN, AdamW, SVD-PGA | 0.859 [0.845, 0.873] |
| six-head CNN, AdamW, OSNMF-PGA | 0.864 [0.851, 0.878] |
| six-head CNN, AdamW, UPGrad | 0.897 [0.885, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.915 | 0.919 |
| six-head CNN, AdamW, LS | Cab Franc | 0.808 | 0.878 |
| six-head CNN, AdamW, LS | Chardonnay | 0.996 | 0.947 |
| six-head CNN, AdamW, LS | Vidal | 0.800 | 0.775 |
| six-head CNN, AdamW, MGDA | Baco | 0.940 | 0.967 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.832 | 0.852 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.988 | 0.929 |
| six-head CNN, AdamW, MGDA | Vidal | 0.792 | 0.802 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.923 | 0.954 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.688 | 0.827 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.976 | 0.797 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.740 | 0.758 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.855 | 0.934 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.768 | 0.842 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.968 | 0.890 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.788 | 0.727 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.923 | 0.974 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.748 | 0.817 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.988 | 0.922 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.792 | 0.744 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.851 | 0.991 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.780 | 0.837 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.980 | 0.869 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.824 | 0.763 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.879 | 1.000 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.920 | 0.782 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.868 | 0.908 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.788 | 0.798 |
| six-head CNN, AdamW, UPGrad | Baco | 0.952 | 0.996 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.856 | 0.814 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.984 | 0.972 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.796 | 0.812 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 227 | 0 | 8 | 13 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 202 | 4 | 44 |
| six-head CNN, AdamW, LS | Chardonnay | 0 | 0 | 249 | 1 |
| six-head CNN, AdamW, LS | Vidal | 20 | 28 | 2 | 200 |
| six-head CNN, AdamW, MGDA | Baco | 233 | 0 | 7 | 8 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 208 | 4 | 38 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, MGDA | Vidal | 8 | 36 | 8 | 198 |
| six-head CNN, AdamW, MGDA-GN | Baco | 229 | 0 | 14 | 5 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 1 | 172 | 29 | 48 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 10 | 36 | 19 | 185 |
| six-head CNN, AdamW, MGDA-LN | Baco | 212 | 0 | 21 | 15 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 192 | 6 | 52 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 15 | 35 | 3 | 197 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 229 | 0 | 4 | 15 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 187 | 12 | 51 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 1 | 247 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 6 | 41 | 5 | 198 |
| six-head CNN, AdamW, SVD-PGA | Baco | 211 | 0 | 29 | 8 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0 | 195 | 3 | 52 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 1 | 245 | 4 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 2 | 37 | 5 | 206 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 218 | 1 | 19 | 10 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0 | 230 | 0 | 20 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 13 | 217 | 20 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0 | 50 | 3 | 197 |
| six-head CNN, AdamW, UPGrad | Baco | 236 | 0 | 5 | 7 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 214 | 1 | 35 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, AdamW, UPGrad | Vidal | 1 | 49 | 1 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.595 [0.580, 0.611] | 0.706 [0.678, 0.733] | 0.538 [0.519, 0.558] | 0.441 [0.428, 0.455] | 0.543 [0.526, 0.560] |
| six-head CNN, AdamW, MGDA | 0.590 [0.578, 0.602] | 0.651 [0.627, 0.671] | 0.558 [0.542, 0.574] | 0.432 [0.420, 0.444] | 0.520 [0.504, 0.534] |
| six-head CNN, AdamW, MGDA-GN | 0.608 [0.596, 0.622] | 0.663 [0.643, 0.678] | 0.580 [0.564, 0.596] | 0.449 [0.437, 0.462] | 0.536 [0.522, 0.548] |
| six-head CNN, AdamW, MGDA-LN | 0.616 [0.599, 0.634] | 0.667 [0.647, 0.686] | 0.590 [0.568, 0.615] | 0.457 [0.441, 0.474] | 0.542 [0.526, 0.558] |
| six-head CNN, AdamW, MGDA-LGN | 0.566 [0.552, 0.579] | 0.686 [0.663, 0.710] | 0.503 [0.487, 0.521] | 0.417 [0.405, 0.429] | 0.519 [0.504, 0.534] |
| six-head CNN, AdamW, SVD-PGA | 0.600 [0.584, 0.616] | 0.722 [0.694, 0.753] | 0.538 [0.519, 0.556] | 0.447 [0.433, 0.461] | 0.552 [0.535, 0.569] |
| six-head CNN, AdamW, OSNMF-PGA | 0.586 [0.572, 0.599] | 0.690 [0.667, 0.714] | 0.531 [0.513, 0.548] | 0.432 [0.421, 0.445] | 0.532 [0.517, 0.547] |
| six-head CNN, AdamW, UPGrad | 0.587 [0.575, 0.599] | 0.718 [0.694, 0.741] | 0.519 [0.505, 0.533] | 0.436 [0.425, 0.447] | 0.542 [0.529, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 180 | 75 | 228 | 265 |
| six-head CNN, AdamW, MGDA | 166 | 89 | 218 | 275 |
| six-head CNN, AdamW, MGDA-GN | 169 | 86 | 207 | 286 |
| six-head CNN, AdamW, MGDA-LN | 170 | 85 | 202 | 291 |
| six-head CNN, AdamW, MGDA-LGN | 175 | 80 | 245 | 248 |
| six-head CNN, AdamW, SVD-PGA | 184 | 71 | 228 | 265 |
| six-head CNN, AdamW, OSNMF-PGA | 176 | 79 | 231 | 262 |
| six-head CNN, AdamW, UPGrad | 183 | 72 | 237 | 256 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.694 [0.682, 0.706] | 0.703 [0.676, 0.730] | 0.691 [0.679, 0.704] | 0.440 [0.426, 0.455] | 0.541 [0.524, 0.558] |
| six-head CNN, AdamW, MGDA | 0.689 [0.679, 0.699] | 0.648 [0.625, 0.672] | 0.704 [0.693, 0.714] | 0.430 [0.418, 0.442] | 0.517 [0.502, 0.532] |
| six-head CNN, AdamW, MGDA-GN | 0.702 [0.691, 0.712] | 0.660 [0.641, 0.676] | 0.717 [0.705, 0.729] | 0.446 [0.433, 0.459] | 0.532 [0.518, 0.545] |
| six-head CNN, AdamW, MGDA-LN | 0.699 [0.685, 0.713] | 0.664 [0.641, 0.688] | 0.712 [0.695, 0.729] | 0.443 [0.427, 0.460] | 0.531 [0.515, 0.549] |
| six-head CNN, AdamW, MGDA-LGN | 0.667 [0.656, 0.678] | 0.684 [0.660, 0.707] | 0.662 [0.650, 0.675] | 0.411 [0.399, 0.423] | 0.513 [0.498, 0.528] |
| six-head CNN, AdamW, SVD-PGA | 0.697 [0.685, 0.709] | 0.719 [0.691, 0.746] | 0.690 [0.677, 0.702] | 0.444 [0.430, 0.459] | 0.549 [0.531, 0.568] |
| six-head CNN, AdamW, OSNMF-PGA | 0.682 [0.671, 0.694] | 0.688 [0.664, 0.715] | 0.681 [0.668, 0.693] | 0.426 [0.413, 0.440] | 0.526 [0.510, 0.542] |
| six-head CNN, AdamW, UPGrad | 0.688 [0.678, 0.698] | 0.715 [0.691, 0.738] | 0.679 [0.670, 0.689] | 0.435 [0.423, 0.446] | 0.541 [0.526, 0.555] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 180 | 76 | 229 | 513 |
| six-head CNN, AdamW, MGDA | 166 | 90 | 220 | 522 |
| six-head CNN, AdamW, MGDA-GN | 169 | 87 | 210 | 532 |
| six-head CNN, AdamW, MGDA-LN | 170 | 86 | 214 | 528 |
| six-head CNN, AdamW, MGDA-LGN | 175 | 81 | 251 | 491 |
| six-head CNN, AdamW, SVD-PGA | 184 | 72 | 230 | 512 |
| six-head CNN, AdamW, OSNMF-PGA | 176 | 80 | 237 | 505 |
| six-head CNN, AdamW, UPGrad | 183 | 73 | 238 | 504 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.665 [0.653, 0.678] | 0.612 [0.597, 0.628] | 0.759 [0.737, 0.781] | 0.818 [0.804, 0.833] | 0.700 [0.687, 0.713] |
| six-head CNN, AdamW, MGDA | 0.680 [0.667, 0.692] | 0.670 [0.655, 0.686] | 0.698 [0.679, 0.720] | 0.797 [0.786, 0.809] | 0.728 [0.716, 0.740] |
| six-head CNN, AdamW, MGDA-GN | 0.672 [0.656, 0.687] | 0.623 [0.604, 0.642] | 0.759 [0.731, 0.787] | 0.820 [0.802, 0.837] | 0.708 [0.692, 0.723] |
| six-head CNN, AdamW, MGDA-LN | 0.681 [0.670, 0.692] | 0.651 [0.637, 0.666] | 0.734 [0.715, 0.753] | 0.812 [0.801, 0.824] | 0.723 [0.713, 0.733] |
| six-head CNN, AdamW, MGDA-LGN | 0.689 [0.676, 0.703] | 0.670 [0.653, 0.688] | 0.723 [0.701, 0.748] | 0.810 [0.797, 0.824] | 0.734 [0.721, 0.747] |
| six-head CNN, AdamW, SVD-PGA | 0.692 [0.679, 0.705] | 0.664 [0.648, 0.680] | 0.742 [0.723, 0.765] | 0.820 [0.807, 0.833] | 0.734 [0.722, 0.745] |
| six-head CNN, AdamW, OSNMF-PGA | 0.666 [0.654, 0.678] | 0.590 [0.575, 0.606] | 0.801 [0.781, 0.820] | 0.839 [0.826, 0.852] | 0.693 [0.680, 0.706] |
| six-head CNN, AdamW, UPGrad | 0.698 [0.684, 0.711] | 0.672 [0.653, 0.689] | 0.745 [0.726, 0.767] | 0.823 [0.811, 0.837] | 0.740 [0.727, 0.752] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 390 | 247 | 87 | 274 |
| six-head CNN, AdamW, MGDA | 427 | 210 | 109 | 252 |
| six-head CNN, AdamW, MGDA-GN | 397 | 240 | 87 | 274 |
| six-head CNN, AdamW, MGDA-LN | 415 | 222 | 96 | 265 |
| six-head CNN, AdamW, MGDA-LGN | 427 | 210 | 100 | 261 |
| six-head CNN, AdamW, SVD-PGA | 423 | 214 | 93 | 268 |
| six-head CNN, AdamW, OSNMF-PGA | 376 | 261 | 72 | 289 |
| six-head CNN, AdamW, UPGrad | 428 | 209 | 92 | 269 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.568 [0.551, 0.584] | 0.384 [0.359, 0.407] | 0.776 [0.753, 0.798] | 0.658 [0.631, 0.684] | 0.485 [0.461, 0.509] |
| six-head CNN, AdamW, MGDA | 0.587 [0.571, 0.603] | 0.472 [0.447, 0.497] | 0.716 [0.696, 0.739] | 0.652 [0.631, 0.673] | 0.548 [0.525, 0.569] |
| six-head CNN, AdamW, MGDA-GN | 0.576 [0.556, 0.596] | 0.396 [0.366, 0.427] | 0.778 [0.750, 0.804] | 0.668 [0.634, 0.700] | 0.498 [0.467, 0.527] |
| six-head CNN, AdamW, MGDA-LN | 0.590 [0.576, 0.604] | 0.444 [0.424, 0.465] | 0.753 [0.733, 0.773] | 0.669 [0.649, 0.690] | 0.534 [0.516, 0.553] |
| six-head CNN, AdamW, MGDA-LGN | 0.599 [0.582, 0.618] | 0.472 [0.444, 0.497] | 0.741 [0.719, 0.764] | 0.673 [0.649, 0.697] | 0.555 [0.530, 0.579] |
| six-head CNN, AdamW, SVD-PGA | 0.604 [0.588, 0.620] | 0.465 [0.442, 0.487] | 0.761 [0.739, 0.784] | 0.687 [0.664, 0.710] | 0.554 [0.533, 0.575] |
| six-head CNN, AdamW, OSNMF-PGA | 0.571 [0.555, 0.587] | 0.348 [0.326, 0.374] | 0.821 [0.801, 0.838] | 0.687 [0.658, 0.712] | 0.462 [0.437, 0.488] |
| six-head CNN, AdamW, UPGrad | 0.612 [0.594, 0.630] | 0.477 [0.449, 0.505] | 0.764 [0.741, 0.787] | 0.695 [0.671, 0.717] | 0.566 [0.541, 0.590] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 152 | 244 | 79 | 273 |
| six-head CNN, AdamW, MGDA | 187 | 209 | 100 | 252 |
| six-head CNN, AdamW, MGDA-GN | 157 | 239 | 78 | 274 |
| six-head CNN, AdamW, MGDA-LN | 176 | 220 | 87 | 265 |
| six-head CNN, AdamW, MGDA-LGN | 187 | 209 | 91 | 261 |
| six-head CNN, AdamW, SVD-PGA | 184 | 212 | 84 | 268 |
| six-head CNN, AdamW, OSNMF-PGA | 138 | 258 | 63 | 289 |
| six-head CNN, AdamW, UPGrad | 189 | 207 | 83 | 269 |
