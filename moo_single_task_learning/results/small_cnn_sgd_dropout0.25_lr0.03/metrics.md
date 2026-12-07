# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.865 [0.849, 0.880] |
| six-head CNN, SGD, MGDA | 0.855 [0.839, 0.871] |
| six-head CNN, SGD, MGDA-GN | 0.775 [0.758, 0.791] |
| six-head CNN, SGD, MGDA-LN | 0.877 [0.863, 0.891] |
| six-head CNN, SGD, MGDA-LGN | 0.828 [0.812, 0.844] |
| six-head CNN, SGD, SVD-PGA | 0.833 [0.818, 0.849] |
| six-head CNN, SGD, OSNMF-PGA | 0.890 [0.876, 0.904] |
| six-head CNN, SGD, UPGrad | 0.896 [0.883, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.971 |
| six-head CNN, SGD, LS | Cab Franc | 0.772 | 0.791 |
| six-head CNN, SGD, LS | Chardonnay | 0.984 | 0.943 |
| six-head CNN, SGD, LS | Vidal | 0.748 | 0.751 |
| six-head CNN, SGD, MGDA | Baco | 0.952 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.796 | 0.768 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.952 | 0.926 |
| six-head CNN, SGD, MGDA | Vidal | 0.720 | 0.735 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.895 | 0.871 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.740 | 0.768 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.816 | 0.936 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.648 | 0.570 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.931 | 0.924 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.880 | 0.843 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.932 | 0.893 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.764 | 0.845 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.911 | 0.983 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.752 | 0.764 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.880 | 0.969 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.768 | 0.651 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.984 | 0.961 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.936 | 0.648 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.852 | 0.951 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.560 | 0.881 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.944 | 1.000 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.892 | 0.791 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.948 | 0.940 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.776 | 0.843 |
| six-head CNN, SGD, UPGrad | Baco | 0.964 | 0.926 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.860 | 0.860 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.972 | 0.992 |
| six-head CNN, SGD, UPGrad | Vidal | 0.788 | 0.804 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 6 | 5 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 193 | 4 | 53 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, SGD, LS | Vidal | 7 | 51 | 5 | 187 |
| six-head CNN, SGD, MGDA | Baco | 236 | 0 | 5 | 7 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 199 | 1 | 50 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 4 | 238 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 56 | 13 | 180 |
| six-head CNN, SGD, MGDA-GN | Baco | 222 | 0 | 5 | 21 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 185 | 4 | 61 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 1 | 5 | 204 | 40 |
| six-head CNN, SGD, MGDA-GN | Vidal | 32 | 51 | 5 | 162 |
| six-head CNN, SGD, MGDA-LN | Baco | 231 | 0 | 13 | 4 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 220 | 3 | 27 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 13 | 233 | 4 |
| six-head CNN, SGD, MGDA-LN | Vidal | 19 | 28 | 12 | 191 |
| six-head CNN, SGD, MGDA-LGN | Baco | 226 | 0 | 3 | 19 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 188 | 1 | 61 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 7 | 220 | 23 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 4 | 51 | 3 | 192 |
| six-head CNN, SGD, SVD-PGA | Baco | 244 | 0 | 4 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 234 | 4 | 12 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 30 | 213 | 7 |
| six-head CNN, SGD, SVD-PGA | Vidal | 10 | 97 | 3 | 140 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 234 | 0 | 11 | 3 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 223 | 1 | 26 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 6 | 237 | 7 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0 | 53 | 3 | 194 |
| six-head CNN, SGD, UPGrad | Baco | 239 | 0 | 0 | 9 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 215 | 2 | 33 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 1 | 243 | 6 |
| six-head CNN, SGD, UPGrad | Vidal | 19 | 34 | 0 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.631 [0.616, 0.646] | 0.604 [0.576, 0.631] | 0.645 [0.629, 0.661] | 0.468 [0.452, 0.485] | 0.527 [0.507, 0.546] |
| six-head CNN, SGD, MGDA | 0.579 [0.560, 0.599] | 0.518 [0.486, 0.549] | 0.611 [0.586, 0.637] | 0.407 [0.387, 0.430] | 0.456 [0.432, 0.480] |
| six-head CNN, SGD, MGDA-GN | 0.634 [0.619, 0.648] | 0.800 [0.769, 0.827] | 0.548 [0.531, 0.564] | 0.478 [0.465, 0.491] | 0.598 [0.581, 0.614] |
| six-head CNN, SGD, MGDA-LN | 0.599 [0.587, 0.612] | 0.690 [0.675, 0.706] | 0.552 [0.535, 0.570] | 0.443 [0.432, 0.455] | 0.540 [0.527, 0.552] |
| six-head CNN, SGD, MGDA-LGN | 0.616 [0.598, 0.634] | 0.490 [0.463, 0.518] | 0.682 [0.659, 0.704] | 0.443 [0.421, 0.465] | 0.466 [0.443, 0.488] |
| six-head CNN, SGD, SVD-PGA | 0.549 [0.536, 0.563] | 0.749 [0.725, 0.769] | 0.446 [0.430, 0.465] | 0.412 [0.402, 0.422] | 0.531 [0.518, 0.543] |
| six-head CNN, SGD, OSNMF-PGA | 0.592 [0.582, 0.604] | 0.753 [0.737, 0.765] | 0.509 [0.495, 0.525] | 0.442 [0.434, 0.452] | 0.557 [0.547, 0.567] |
| six-head CNN, SGD, UPGrad | 0.614 [0.598, 0.630] | 0.580 [0.549, 0.608] | 0.631 [0.611, 0.649] | 0.448 [0.430, 0.466] | 0.506 [0.484, 0.525] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 154 | 101 | 175 | 318 |
| six-head CNN, SGD, MGDA | 132 | 123 | 192 | 301 |
| six-head CNN, SGD, MGDA-GN | 204 | 51 | 223 | 270 |
| six-head CNN, SGD, MGDA-LN | 176 | 79 | 221 | 272 |
| six-head CNN, SGD, MGDA-LGN | 125 | 130 | 157 | 336 |
| six-head CNN, SGD, SVD-PGA | 191 | 64 | 273 | 220 |
| six-head CNN, SGD, OSNMF-PGA | 192 | 63 | 242 | 251 |
| six-head CNN, SGD, UPGrad | 148 | 107 | 182 | 311 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.708 [0.695, 0.721] | 0.602 [0.574, 0.629] | 0.745 [0.730, 0.759] | 0.449 [0.431, 0.467] | 0.514 [0.493, 0.534] |
| six-head CNN, SGD, MGDA | 0.675 [0.659, 0.690] | 0.516 [0.480, 0.547] | 0.730 [0.713, 0.748] | 0.398 [0.375, 0.419] | 0.449 [0.424, 0.473] |
| six-head CNN, SGD, MGDA-GN | 0.723 [0.712, 0.734] | 0.797 [0.770, 0.824] | 0.698 [0.687, 0.709] | 0.477 [0.464, 0.490] | 0.596 [0.580, 0.613] |
| six-head CNN, SGD, MGDA-LN | 0.690 [0.679, 0.700] | 0.688 [0.668, 0.703] | 0.691 [0.678, 0.705] | 0.435 [0.422, 0.446] | 0.533 [0.520, 0.545] |
| six-head CNN, SGD, MGDA-LGN | 0.689 [0.672, 0.704] | 0.488 [0.461, 0.516] | 0.759 [0.740, 0.776] | 0.411 [0.387, 0.434] | 0.446 [0.423, 0.468] |
| six-head CNN, SGD, SVD-PGA | 0.642 [0.630, 0.655] | 0.746 [0.723, 0.766] | 0.606 [0.592, 0.621] | 0.395 [0.384, 0.407] | 0.517 [0.503, 0.530] |
| six-head CNN, SGD, OSNMF-PGA | 0.692 [0.683, 0.701] | 0.750 [0.734, 0.762] | 0.673 [0.662, 0.683] | 0.441 [0.432, 0.451] | 0.556 [0.546, 0.565] |
| six-head CNN, SGD, UPGrad | 0.708 [0.696, 0.720] | 0.578 [0.547, 0.605] | 0.753 [0.741, 0.765] | 0.447 [0.429, 0.465] | 0.504 [0.483, 0.524] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 154 | 102 | 189 | 553 |
| six-head CNN, SGD, MGDA | 132 | 124 | 200 | 542 |
| six-head CNN, SGD, MGDA-GN | 204 | 52 | 224 | 518 |
| six-head CNN, SGD, MGDA-LN | 176 | 80 | 229 | 513 |
| six-head CNN, SGD, MGDA-LGN | 125 | 131 | 179 | 563 |
| six-head CNN, SGD, SVD-PGA | 191 | 65 | 292 | 450 |
| six-head CNN, SGD, OSNMF-PGA | 192 | 64 | 243 | 499 |
| six-head CNN, SGD, UPGrad | 148 | 108 | 183 | 559 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.665 [0.651, 0.679] | 0.612 [0.593, 0.630] | 0.759 [0.734, 0.784] | 0.818 [0.802, 0.834] | 0.700 [0.686, 0.714] |
| six-head CNN, SGD, MGDA | 0.687 [0.673, 0.701] | 0.673 [0.655, 0.691] | 0.712 [0.690, 0.734] | 0.805 [0.792, 0.819] | 0.733 [0.720, 0.746] |
| six-head CNN, SGD, MGDA-GN | 0.636 [0.620, 0.652] | 0.556 [0.535, 0.576] | 0.778 [0.753, 0.806] | 0.816 [0.797, 0.835] | 0.661 [0.644, 0.678] |
| six-head CNN, SGD, MGDA-LN | 0.654 [0.638, 0.670] | 0.625 [0.603, 0.645] | 0.706 [0.684, 0.731] | 0.790 [0.775, 0.805] | 0.698 [0.681, 0.714] |
| six-head CNN, SGD, MGDA-LGN | 0.701 [0.687, 0.715] | 0.732 [0.714, 0.749] | 0.648 [0.626, 0.670] | 0.786 [0.775, 0.797] | 0.758 [0.746, 0.770] |
| six-head CNN, SGD, SVD-PGA | 0.640 [0.625, 0.654] | 0.593 [0.576, 0.611] | 0.723 [0.698, 0.748] | 0.791 [0.775, 0.806] | 0.678 [0.664, 0.692] |
| six-head CNN, SGD, OSNMF-PGA | 0.676 [0.662, 0.690] | 0.645 [0.626, 0.662] | 0.731 [0.709, 0.753] | 0.809 [0.796, 0.823] | 0.718 [0.704, 0.731] |
| six-head CNN, SGD, UPGrad | 0.706 [0.694, 0.717] | 0.700 [0.686, 0.713] | 0.717 [0.695, 0.740] | 0.814 [0.803, 0.826] | 0.753 [0.742, 0.763] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 390 | 247 | 87 | 274 |
| six-head CNN, SGD, MGDA | 429 | 208 | 104 | 257 |
| six-head CNN, SGD, MGDA-GN | 354 | 283 | 80 | 281 |
| six-head CNN, SGD, MGDA-LN | 398 | 239 | 106 | 255 |
| six-head CNN, SGD, MGDA-LGN | 466 | 171 | 127 | 234 |
| six-head CNN, SGD, SVD-PGA | 378 | 259 | 100 | 261 |
| six-head CNN, SGD, OSNMF-PGA | 411 | 226 | 97 | 264 |
| six-head CNN, SGD, UPGrad | 446 | 191 | 102 | 259 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.570 [0.551, 0.588] | 0.386 [0.359, 0.412] | 0.776 [0.750, 0.801] | 0.659 [0.629, 0.689] | 0.487 [0.460, 0.513] |
| six-head CNN, SGD, MGDA | 0.602 [0.584, 0.619] | 0.490 [0.465, 0.515] | 0.727 [0.705, 0.750] | 0.669 [0.647, 0.692] | 0.566 [0.544, 0.589] |
| six-head CNN, SGD, MGDA-GN | 0.531 [0.509, 0.552] | 0.293 [0.260, 0.323] | 0.798 [0.773, 0.824] | 0.620 [0.581, 0.660] | 0.398 [0.362, 0.431] |
| six-head CNN, SGD, MGDA-LN | 0.582 [0.563, 0.602] | 0.460 [0.429, 0.490] | 0.719 [0.696, 0.741] | 0.648 [0.624, 0.673] | 0.538 [0.511, 0.563] |
| six-head CNN, SGD, MGDA-LGN | 0.622 [0.606, 0.639] | 0.586 [0.563, 0.611] | 0.662 [0.639, 0.685] | 0.661 [0.644, 0.679] | 0.621 [0.603, 0.641] |
| six-head CNN, SGD, SVD-PGA | 0.540 [0.523, 0.557] | 0.366 [0.343, 0.391] | 0.736 [0.710, 0.759] | 0.609 [0.582, 0.636] | 0.457 [0.433, 0.482] |
| six-head CNN, SGD, OSNMF-PGA | 0.587 [0.570, 0.604] | 0.444 [0.419, 0.467] | 0.747 [0.724, 0.770] | 0.664 [0.640, 0.688] | 0.533 [0.508, 0.554] |
| six-head CNN, SGD, UPGrad | 0.622 [0.607, 0.636] | 0.520 [0.497, 0.543] | 0.736 [0.716, 0.759] | 0.689 [0.670, 0.708] | 0.593 [0.574, 0.611] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 153 | 243 | 79 | 273 |
| six-head CNN, SGD, MGDA | 194 | 202 | 96 | 256 |
| six-head CNN, SGD, MGDA-GN | 116 | 280 | 71 | 281 |
| six-head CNN, SGD, MGDA-LN | 182 | 214 | 99 | 253 |
| six-head CNN, SGD, MGDA-LGN | 232 | 164 | 119 | 233 |
| six-head CNN, SGD, SVD-PGA | 145 | 251 | 93 | 259 |
| six-head CNN, SGD, OSNMF-PGA | 176 | 220 | 89 | 263 |
| six-head CNN, SGD, UPGrad | 206 | 190 | 93 | 259 |
