# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.894 [0.880, 0.907] |
| six-head CNN, SGD, MGDA | 0.831 [0.815, 0.847] |
| six-head CNN, SGD, MGDA-GN | 0.865 [0.849, 0.881] |
| six-head CNN, SGD, MGDA-LN | 0.852 [0.836, 0.867] |
| six-head CNN, SGD, MGDA-LGN | 0.861 [0.843, 0.878] |
| six-head CNN, SGD, SVD-PGA | 0.871 [0.855, 0.887] |
| six-head CNN, SGD, OSNMF-PGA | 0.865 [0.853, 0.877] |
| six-head CNN, SGD, UPGrad | 0.879 [0.866, 0.892] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.964 | 0.992 |
| six-head CNN, SGD, LS | Cab Franc | 0.804 | 0.845 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.968 |
| six-head CNN, SGD, LS | Vidal | 0.828 | 0.778 |
| six-head CNN, SGD, MGDA | Baco | 0.867 | 0.995 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.864 | 0.671 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.868 | 0.931 |
| six-head CNN, SGD, MGDA | Vidal | 0.724 | 0.797 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.915 | 0.966 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.788 | 0.860 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.916 | 0.916 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.840 | 0.739 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.911 | 0.942 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.716 | 0.877 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.972 | 0.865 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.808 | 0.740 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.923 | 0.927 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.764 | 0.876 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.924 | 0.975 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.832 | 0.703 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.980 | 0.972 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.800 | 0.813 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.968 | 0.903 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.736 | 0.786 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.980 | 0.931 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.740 | 0.837 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.945 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.784 | 0.745 |
| six-head CNN, SGD, UPGrad | Baco | 0.976 | 0.896 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.856 | 0.918 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.888 | 0.961 |
| six-head CNN, SGD, UPGrad | Vidal | 0.796 | 0.754 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 239 | 0 | 0 | 9 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 201 | 3 | 46 |
| six-head CNN, SGD, LS | Chardonnay | 1 | 0 | 245 | 4 |
| six-head CNN, SGD, LS | Vidal | 1 | 37 | 5 | 207 |
| six-head CNN, SGD, MGDA | Baco | 215 | 15 | 10 | 8 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 216 | 0 | 34 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 29 | 217 | 4 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 62 | 6 | 181 |
| six-head CNN, SGD, MGDA-GN | Baco | 227 | 0 | 18 | 3 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 197 | 3 | 50 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 229 | 21 |
| six-head CNN, SGD, MGDA-GN | Vidal | 8 | 32 | 0 | 210 |
| six-head CNN, SGD, MGDA-LN | Baco | 226 | 0 | 11 | 11 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 179 | 18 | 53 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA-LN | Vidal | 14 | 25 | 9 | 202 |
| six-head CNN, SGD, MGDA-LGN | Baco | 229 | 0 | 6 | 13 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 2 | 191 | 0 | 57 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 231 | 18 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 16 | 26 | 0 | 208 |
| six-head CNN, SGD, SVD-PGA | Baco | 243 | 2 | 2 | 1 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 200 | 7 | 43 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 1 | 1 | 242 | 6 |
| six-head CNN, SGD, SVD-PGA | Vidal | 6 | 43 | 17 | 184 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 243 | 0 | 4 | 1 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 185 | 10 | 55 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 18 | 36 | 0 | 196 |
| six-head CNN, SGD, UPGrad | Baco | 242 | 0 | 3 | 3 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 214 | 2 | 34 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 222 | 28 |
| six-head CNN, SGD, UPGrad | Vidal | 28 | 19 | 4 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.618 [0.607, 0.627] | 0.800 [0.780, 0.816] | 0.523 [0.511, 0.535] | 0.465 [0.456, 0.473] | 0.588 [0.576, 0.598] |
| six-head CNN, SGD, MGDA | 0.559 [0.539, 0.579] | 0.506 [0.467, 0.545] | 0.586 [0.566, 0.609] | 0.387 [0.365, 0.410] | 0.439 [0.411, 0.467] |
| six-head CNN, SGD, MGDA-GN | 0.545 [0.525, 0.564] | 0.835 [0.808, 0.867] | 0.396 [0.371, 0.420] | 0.417 [0.403, 0.430] | 0.556 [0.539, 0.573] |
| six-head CNN, SGD, MGDA-LN | 0.556 [0.539, 0.572] | 0.710 [0.678, 0.741] | 0.477 [0.456, 0.497] | 0.412 [0.398, 0.426] | 0.522 [0.504, 0.539] |
| six-head CNN, SGD, MGDA-LGN | 0.555 [0.533, 0.575] | 0.639 [0.608, 0.671] | 0.511 [0.485, 0.538] | 0.403 [0.386, 0.421] | 0.495 [0.473, 0.514] |
| six-head CNN, SGD, SVD-PGA | 0.595 [0.580, 0.610] | 0.769 [0.741, 0.792] | 0.505 [0.489, 0.523] | 0.445 [0.434, 0.457] | 0.564 [0.549, 0.579] |
| six-head CNN, SGD, OSNMF-PGA | 0.612 [0.592, 0.632] | 0.808 [0.776, 0.839] | 0.511 [0.487, 0.535] | 0.461 [0.445, 0.477] | 0.587 [0.568, 0.606] |
| six-head CNN, SGD, UPGrad | 0.595 [0.583, 0.608] | 0.753 [0.733, 0.776] | 0.513 [0.499, 0.527] | 0.444 [0.434, 0.455] | 0.559 [0.546, 0.573] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 204 | 51 | 235 | 258 |
| six-head CNN, SGD, MGDA | 129 | 126 | 204 | 289 |
| six-head CNN, SGD, MGDA-GN | 213 | 42 | 298 | 195 |
| six-head CNN, SGD, MGDA-LN | 181 | 74 | 258 | 235 |
| six-head CNN, SGD, MGDA-LGN | 163 | 92 | 241 | 252 |
| six-head CNN, SGD, SVD-PGA | 196 | 59 | 244 | 249 |
| six-head CNN, SGD, OSNMF-PGA | 206 | 49 | 241 | 252 |
| six-head CNN, SGD, UPGrad | 192 | 63 | 240 | 253 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.704 [0.695, 0.713] | 0.797 [0.777, 0.812] | 0.673 [0.662, 0.683] | 0.456 [0.446, 0.466] | 0.580 [0.568, 0.591] |
| six-head CNN, SGD, MGDA | 0.614 [0.597, 0.630] | 0.504 [0.465, 0.543] | 0.652 [0.633, 0.671] | 0.333 [0.312, 0.354] | 0.401 [0.375, 0.427] |
| six-head CNN, SGD, MGDA-GN | 0.654 [0.639, 0.669] | 0.832 [0.801, 0.863] | 0.593 [0.577, 0.609] | 0.414 [0.400, 0.427] | 0.553 [0.534, 0.569] |
| six-head CNN, SGD, MGDA-LN | 0.650 [0.635, 0.664] | 0.707 [0.676, 0.738] | 0.631 [0.615, 0.647] | 0.398 [0.383, 0.412] | 0.509 [0.491, 0.528] |
| six-head CNN, SGD, MGDA-LGN | 0.639 [0.622, 0.656] | 0.637 [0.605, 0.668] | 0.640 [0.620, 0.660] | 0.379 [0.362, 0.397] | 0.475 [0.454, 0.496] |
| six-head CNN, SGD, SVD-PGA | 0.694 [0.683, 0.705] | 0.766 [0.742, 0.793] | 0.670 [0.658, 0.682] | 0.444 [0.432, 0.457] | 0.562 [0.547, 0.578] |
| six-head CNN, SGD, OSNMF-PGA | 0.705 [0.689, 0.720] | 0.805 [0.770, 0.836] | 0.671 [0.655, 0.689] | 0.458 [0.441, 0.474] | 0.584 [0.562, 0.603] |
| six-head CNN, SGD, UPGrad | 0.691 [0.681, 0.701] | 0.750 [0.727, 0.773] | 0.671 [0.660, 0.682] | 0.440 [0.429, 0.451] | 0.555 [0.541, 0.569] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 204 | 52 | 243 | 499 |
| six-head CNN, SGD, MGDA | 129 | 127 | 258 | 484 |
| six-head CNN, SGD, MGDA-GN | 213 | 43 | 302 | 440 |
| six-head CNN, SGD, MGDA-LN | 181 | 75 | 274 | 468 |
| six-head CNN, SGD, MGDA-LGN | 163 | 93 | 267 | 475 |
| six-head CNN, SGD, SVD-PGA | 196 | 60 | 245 | 497 |
| six-head CNN, SGD, OSNMF-PGA | 206 | 50 | 244 | 498 |
| six-head CNN, SGD, UPGrad | 192 | 64 | 244 | 498 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.684 [0.674, 0.693] | 0.625 [0.612, 0.636] | 0.789 [0.773, 0.809] | 0.840 [0.828, 0.852] | 0.716 [0.706, 0.726] |
| six-head CNN, SGD, MGDA | 0.684 [0.670, 0.698] | 0.732 [0.716, 0.747] | 0.601 [0.576, 0.629] | 0.764 [0.752, 0.777] | 0.747 [0.735, 0.759] |
| six-head CNN, SGD, MGDA-GN | 0.677 [0.665, 0.688] | 0.661 [0.647, 0.675] | 0.706 [0.690, 0.723] | 0.799 [0.790, 0.809] | 0.723 [0.712, 0.734] |
| six-head CNN, SGD, MGDA-LN | 0.643 [0.631, 0.656] | 0.595 [0.579, 0.612] | 0.729 [0.709, 0.748] | 0.795 [0.782, 0.808] | 0.680 [0.668, 0.694] |
| six-head CNN, SGD, MGDA-LGN | 0.672 [0.659, 0.686] | 0.653 [0.636, 0.670] | 0.706 [0.684, 0.731] | 0.797 [0.784, 0.811] | 0.718 [0.705, 0.731] |
| six-head CNN, SGD, SVD-PGA | 0.669 [0.657, 0.680] | 0.630 [0.615, 0.645] | 0.740 [0.720, 0.759] | 0.810 [0.798, 0.822] | 0.708 [0.697, 0.720] |
| six-head CNN, SGD, OSNMF-PGA | 0.687 [0.676, 0.699] | 0.662 [0.650, 0.675] | 0.731 [0.712, 0.751] | 0.813 [0.801, 0.825] | 0.730 [0.720, 0.741] |
| six-head CNN, SGD, UPGrad | 0.696 [0.681, 0.710] | 0.667 [0.650, 0.684] | 0.748 [0.726, 0.773] | 0.824 [0.810, 0.838] | 0.737 [0.723, 0.750] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 398 | 239 | 76 | 285 |
| six-head CNN, SGD, MGDA | 466 | 171 | 144 | 217 |
| six-head CNN, SGD, MGDA-GN | 421 | 216 | 106 | 255 |
| six-head CNN, SGD, MGDA-LN | 379 | 258 | 98 | 263 |
| six-head CNN, SGD, MGDA-LGN | 416 | 221 | 106 | 255 |
| six-head CNN, SGD, SVD-PGA | 401 | 236 | 94 | 267 |
| six-head CNN, SGD, OSNMF-PGA | 422 | 215 | 97 | 264 |
| six-head CNN, SGD, UPGrad | 425 | 212 | 91 | 270 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.594 [0.580, 0.606] | 0.402 [0.384, 0.419] | 0.810 [0.793, 0.827] | 0.704 [0.683, 0.726] | 0.511 [0.493, 0.529] |
| six-head CNN, SGD, MGDA | 0.596 [0.579, 0.614] | 0.581 [0.558, 0.604] | 0.614 [0.588, 0.642] | 0.628 [0.610, 0.647] | 0.604 [0.585, 0.621] |
| six-head CNN, SGD, MGDA-GN | 0.596 [0.584, 0.610] | 0.485 [0.467, 0.503] | 0.722 [0.705, 0.739] | 0.662 [0.646, 0.679] | 0.560 [0.544, 0.576] |
| six-head CNN, SGD, MGDA-LN | 0.548 [0.532, 0.564] | 0.374 [0.351, 0.396] | 0.744 [0.724, 0.767] | 0.622 [0.598, 0.647] | 0.467 [0.444, 0.490] |
| six-head CNN, SGD, MGDA-LGN | 0.586 [0.568, 0.603] | 0.465 [0.442, 0.490] | 0.722 [0.696, 0.744] | 0.652 [0.629, 0.676] | 0.543 [0.521, 0.565] |
| six-head CNN, SGD, SVD-PGA | 0.572 [0.557, 0.588] | 0.407 [0.384, 0.432] | 0.759 [0.739, 0.778] | 0.654 [0.632, 0.678] | 0.502 [0.480, 0.525] |
| six-head CNN, SGD, OSNMF-PGA | 0.598 [0.583, 0.612] | 0.465 [0.444, 0.485] | 0.747 [0.724, 0.767] | 0.674 [0.653, 0.694] | 0.550 [0.532, 0.567] |
| six-head CNN, SGD, UPGrad | 0.612 [0.594, 0.630] | 0.477 [0.449, 0.503] | 0.764 [0.739, 0.787] | 0.695 [0.669, 0.719] | 0.566 [0.542, 0.588] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 159 | 237 | 67 | 285 |
| six-head CNN, SGD, MGDA | 230 | 166 | 136 | 216 |
| six-head CNN, SGD, MGDA-GN | 192 | 204 | 98 | 254 |
| six-head CNN, SGD, MGDA-LN | 148 | 248 | 90 | 262 |
| six-head CNN, SGD, MGDA-LGN | 184 | 212 | 98 | 254 |
| six-head CNN, SGD, SVD-PGA | 161 | 235 | 85 | 267 |
| six-head CNN, SGD, OSNMF-PGA | 184 | 212 | 89 | 263 |
| six-head CNN, SGD, UPGrad | 189 | 207 | 83 | 269 |
