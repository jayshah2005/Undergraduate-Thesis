# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.904 [0.891, 0.917] |
| six-head CNN, SGD, MGDA | 0.879 [0.863, 0.895] |
| six-head CNN, SGD, MGDA-GN | 0.874 [0.858, 0.889] |
| six-head CNN, SGD, MGDA-LN | 0.872 [0.858, 0.886] |
| six-head CNN, SGD, MGDA-LGN | 0.877 [0.863, 0.890] |
| six-head CNN, SGD, SVD-PGA | 0.887 [0.873, 0.900] |
| six-head CNN, SGD, OSNMF-PGA | 0.891 [0.877, 0.904] |
| six-head CNN, SGD, UPGrad | 0.904 [0.892, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.975 |
| six-head CNN, SGD, LS | Cab Franc | 0.824 | 0.900 |
| six-head CNN, SGD, LS | Chardonnay | 0.988 | 0.957 |
| six-head CNN, SGD, LS | Vidal | 0.848 | 0.791 |
| six-head CNN, SGD, MGDA | Baco | 0.968 | 0.976 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.808 | 0.798 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.968 | 0.972 |
| six-head CNN, SGD, MGDA | Vidal | 0.772 | 0.772 |
| six-head CNN, SGD, MGDA-GN | Baco | 1.000 | 0.980 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.752 | 0.807 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.940 | 0.983 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.804 | 0.736 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.960 | 1.000 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.880 | 0.764 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.848 | 0.972 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.800 | 0.787 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.976 | 0.980 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.796 | 0.799 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.956 | 0.945 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.780 | 0.783 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.996 | 0.980 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.840 | 0.787 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.964 | 0.976 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.748 | 0.806 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 1.000 | 0.976 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.836 | 0.820 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.932 | 0.987 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.796 | 0.787 |
| six-head CNN, SGD, UPGrad | Baco | 0.944 | 0.959 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.884 | 0.853 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.980 | 0.968 |
| six-head CNN, SGD, UPGrad | Vidal | 0.808 | 0.835 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 0 | 11 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 206 | 1 | 43 |
| six-head CNN, SGD, LS | Chardonnay | 1 | 0 | 247 | 2 |
| six-head CNN, SGD, LS | Vidal | 5 | 23 | 10 | 212 |
| six-head CNN, SGD, MGDA | Baco | 240 | 0 | 1 | 7 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 202 | 6 | 42 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 51 | 0 | 193 |
| six-head CNN, SGD, MGDA-GN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 188 | 4 | 58 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 1 | 235 | 14 |
| six-head CNN, SGD, MGDA-GN | Vidal | 5 | 44 | 0 | 201 |
| six-head CNN, SGD, MGDA-LN | Baco | 238 | 0 | 4 | 6 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 220 | 1 | 29 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 19 | 212 | 19 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0 | 49 | 1 | 200 |
| six-head CNN, SGD, MGDA-LGN | Baco | 242 | 0 | 6 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 199 | 8 | 43 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 5 | 50 | 0 | 195 |
| six-head CNN, SGD, SVD-PGA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 210 | 4 | 36 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, SVD-PGA | Vidal | 5 | 57 | 1 | 187 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 209 | 2 | 39 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 1 | 1 | 233 | 15 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 5 | 45 | 1 | 199 |
| six-head CNN, SGD, UPGrad | Baco | 234 | 0 | 5 | 9 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 221 | 3 | 26 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, UPGrad | Vidal | 10 | 38 | 0 | 202 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.576 [0.563, 0.590] | 0.745 [0.722, 0.765] | 0.489 [0.473, 0.505] | 0.430 [0.419, 0.440] | 0.545 [0.532, 0.557] |
| six-head CNN, SGD, MGDA | 0.592 [0.578, 0.607] | 0.522 [0.498, 0.545] | 0.629 [0.611, 0.647] | 0.421 [0.405, 0.437] | 0.466 [0.449, 0.484] |
| six-head CNN, SGD, MGDA-GN | 0.582 [0.566, 0.598] | 0.847 [0.820, 0.875] | 0.444 [0.424, 0.465] | 0.441 [0.429, 0.453] | 0.580 [0.565, 0.594] |
| six-head CNN, SGD, MGDA-LN | 0.599 [0.582, 0.616] | 0.678 [0.647, 0.710] | 0.558 [0.537, 0.580] | 0.442 [0.426, 0.459] | 0.536 [0.516, 0.555] |
| six-head CNN, SGD, MGDA-LGN | 0.591 [0.574, 0.610] | 0.682 [0.651, 0.714] | 0.544 [0.521, 0.566] | 0.436 [0.420, 0.453] | 0.532 [0.512, 0.552] |
| six-head CNN, SGD, SVD-PGA | 0.600 [0.584, 0.618] | 0.859 [0.831, 0.886] | 0.467 [0.444, 0.489] | 0.454 [0.442, 0.468] | 0.594 [0.579, 0.610] |
| six-head CNN, SGD, OSNMF-PGA | 0.606 [0.588, 0.623] | 0.824 [0.792, 0.855] | 0.493 [0.473, 0.513] | 0.457 [0.443, 0.470] | 0.587 [0.570, 0.605] |
| six-head CNN, SGD, UPGrad | 0.588 [0.574, 0.603] | 0.706 [0.686, 0.725] | 0.527 [0.507, 0.548] | 0.436 [0.423, 0.448] | 0.539 [0.526, 0.552] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 190 | 65 | 252 | 241 |
| six-head CNN, SGD, MGDA | 133 | 122 | 183 | 310 |
| six-head CNN, SGD, MGDA-GN | 216 | 39 | 274 | 219 |
| six-head CNN, SGD, MGDA-LN | 173 | 82 | 218 | 275 |
| six-head CNN, SGD, MGDA-LGN | 174 | 81 | 225 | 268 |
| six-head CNN, SGD, SVD-PGA | 219 | 36 | 263 | 230 |
| six-head CNN, SGD, OSNMF-PGA | 210 | 45 | 250 | 243 |
| six-head CNN, SGD, UPGrad | 180 | 75 | 233 | 260 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.642 [0.629, 0.655] | 0.742 [0.719, 0.762] | 0.608 [0.590, 0.624] | 0.395 [0.383, 0.407] | 0.516 [0.502, 0.529] |
| six-head CNN, SGD, MGDA | 0.671 [0.657, 0.684] | 0.520 [0.496, 0.543] | 0.724 [0.706, 0.740] | 0.393 [0.376, 0.412] | 0.448 [0.430, 0.466] |
| six-head CNN, SGD, MGDA-GN | 0.673 [0.660, 0.686] | 0.844 [0.816, 0.871] | 0.615 [0.600, 0.629] | 0.430 [0.418, 0.443] | 0.570 [0.554, 0.586] |
| six-head CNN, SGD, MGDA-LN | 0.678 [0.664, 0.693] | 0.676 [0.645, 0.707] | 0.679 [0.662, 0.697] | 0.421 [0.405, 0.439] | 0.519 [0.499, 0.539] |
| six-head CNN, SGD, MGDA-LGN | 0.677 [0.662, 0.692] | 0.680 [0.648, 0.711] | 0.677 [0.659, 0.694] | 0.420 [0.403, 0.437] | 0.519 [0.500, 0.540] |
| six-head CNN, SGD, SVD-PGA | 0.684 [0.670, 0.698] | 0.855 [0.828, 0.883] | 0.625 [0.608, 0.643] | 0.441 [0.427, 0.454] | 0.582 [0.566, 0.597] |
| six-head CNN, SGD, OSNMF-PGA | 0.680 [0.664, 0.696] | 0.820 [0.789, 0.848] | 0.632 [0.615, 0.650] | 0.435 [0.420, 0.450] | 0.568 [0.550, 0.587] |
| six-head CNN, SGD, UPGrad | 0.676 [0.663, 0.689] | 0.703 [0.684, 0.723] | 0.667 [0.651, 0.683] | 0.422 [0.408, 0.435] | 0.527 [0.513, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 190 | 66 | 291 | 451 |
| six-head CNN, SGD, MGDA | 133 | 123 | 205 | 537 |
| six-head CNN, SGD, MGDA-GN | 216 | 40 | 286 | 456 |
| six-head CNN, SGD, MGDA-LN | 173 | 83 | 238 | 504 |
| six-head CNN, SGD, MGDA-LGN | 174 | 82 | 240 | 502 |
| six-head CNN, SGD, SVD-PGA | 219 | 37 | 278 | 464 |
| six-head CNN, SGD, OSNMF-PGA | 210 | 46 | 273 | 469 |
| six-head CNN, SGD, UPGrad | 180 | 76 | 247 | 495 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.689 [0.676, 0.701] | 0.636 [0.620, 0.651] | 0.784 [0.765, 0.803] | 0.839 [0.826, 0.852] | 0.723 [0.710, 0.735] |
| six-head CNN, SGD, MGDA | 0.687 [0.675, 0.699] | 0.662 [0.648, 0.675] | 0.731 [0.712, 0.753] | 0.813 [0.801, 0.827] | 0.730 [0.719, 0.741] |
| six-head CNN, SGD, MGDA-GN | 0.675 [0.663, 0.687] | 0.639 [0.623, 0.653] | 0.740 [0.723, 0.756] | 0.812 [0.801, 0.824] | 0.715 [0.703, 0.727] |
| six-head CNN, SGD, MGDA-LN | 0.671 [0.657, 0.685] | 0.667 [0.651, 0.683] | 0.679 [0.654, 0.704] | 0.786 [0.772, 0.799] | 0.722 [0.709, 0.734] |
| six-head CNN, SGD, MGDA-LGN | 0.673 [0.659, 0.686] | 0.615 [0.598, 0.631] | 0.776 [0.753, 0.798] | 0.829 [0.814, 0.844] | 0.706 [0.692, 0.720] |
| six-head CNN, SGD, SVD-PGA | 0.680 [0.670, 0.690] | 0.666 [0.655, 0.678] | 0.706 [0.687, 0.726] | 0.800 [0.789, 0.811] | 0.727 [0.718, 0.736] |
| six-head CNN, SGD, OSNMF-PGA | 0.673 [0.661, 0.685] | 0.634 [0.619, 0.650] | 0.742 [0.723, 0.762] | 0.813 [0.800, 0.826] | 0.713 [0.700, 0.725] |
| six-head CNN, SGD, UPGrad | 0.679 [0.668, 0.689] | 0.626 [0.611, 0.641] | 0.773 [0.759, 0.787] | 0.830 [0.821, 0.839] | 0.714 [0.702, 0.725] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 405 | 232 | 78 | 283 |
| six-head CNN, SGD, MGDA | 422 | 215 | 97 | 264 |
| six-head CNN, SGD, MGDA-GN | 407 | 230 | 94 | 267 |
| six-head CNN, SGD, MGDA-LN | 425 | 212 | 116 | 245 |
| six-head CNN, SGD, MGDA-LGN | 392 | 245 | 81 | 280 |
| six-head CNN, SGD, SVD-PGA | 424 | 213 | 106 | 255 |
| six-head CNN, SGD, OSNMF-PGA | 404 | 233 | 93 | 268 |
| six-head CNN, SGD, UPGrad | 399 | 238 | 82 | 279 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.602 [0.586, 0.618] | 0.422 [0.399, 0.444] | 0.804 [0.784, 0.824] | 0.708 [0.684, 0.731] | 0.528 [0.506, 0.550] |
| six-head CNN, SGD, MGDA | 0.598 [0.582, 0.614] | 0.465 [0.444, 0.487] | 0.747 [0.724, 0.770] | 0.674 [0.652, 0.696] | 0.550 [0.531, 0.569] |
| six-head CNN, SGD, MGDA-GN | 0.586 [0.571, 0.600] | 0.432 [0.409, 0.455] | 0.759 [0.739, 0.776] | 0.668 [0.647, 0.688] | 0.525 [0.503, 0.545] |
| six-head CNN, SGD, MGDA-LN | 0.574 [0.555, 0.591] | 0.465 [0.437, 0.490] | 0.696 [0.670, 0.722] | 0.632 [0.608, 0.656] | 0.536 [0.512, 0.557] |
| six-head CNN, SGD, MGDA-LGN | 0.591 [0.575, 0.607] | 0.412 [0.389, 0.434] | 0.793 [0.770, 0.815] | 0.691 [0.665, 0.718] | 0.516 [0.493, 0.538] |
| six-head CNN, SGD, SVD-PGA | 0.590 [0.576, 0.603] | 0.470 [0.452, 0.487] | 0.724 [0.705, 0.744] | 0.657 [0.639, 0.676] | 0.548 [0.533, 0.564] |
| six-head CNN, SGD, OSNMF-PGA | 0.587 [0.571, 0.603] | 0.432 [0.409, 0.455] | 0.761 [0.739, 0.784] | 0.671 [0.648, 0.693] | 0.525 [0.504, 0.546] |
| six-head CNN, SGD, UPGrad | 0.590 [0.576, 0.603] | 0.409 [0.389, 0.429] | 0.793 [0.778, 0.807] | 0.689 [0.671, 0.708] | 0.513 [0.494, 0.533] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 167 | 229 | 69 | 283 |
| six-head CNN, SGD, MGDA | 184 | 212 | 89 | 263 |
| six-head CNN, SGD, MGDA-GN | 171 | 225 | 85 | 267 |
| six-head CNN, SGD, MGDA-LN | 184 | 212 | 107 | 245 |
| six-head CNN, SGD, MGDA-LGN | 163 | 233 | 73 | 279 |
| six-head CNN, SGD, SVD-PGA | 186 | 210 | 97 | 255 |
| six-head CNN, SGD, OSNMF-PGA | 171 | 225 | 84 | 268 |
| six-head CNN, SGD, UPGrad | 162 | 234 | 73 | 279 |
