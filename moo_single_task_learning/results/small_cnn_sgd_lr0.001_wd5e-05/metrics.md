# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.883 [0.869, 0.897] |
| six-head CNN, SGD, MGDA | 0.866 [0.851, 0.879] |
| six-head CNN, SGD, MGDA-GN | 0.889 [0.873, 0.904] |
| six-head CNN, SGD, MGDA-LN | 0.852 [0.835, 0.868] |
| six-head CNN, SGD, MGDA-LGN | 0.891 [0.876, 0.905] |
| six-head CNN, SGD, SVD-PGA | 0.883 [0.867, 0.898] |
| six-head CNN, SGD, OSNMF-PGA | 0.868 [0.853, 0.882] |
| six-head CNN, SGD, UPGrad | 0.881 [0.866, 0.895] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.944 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.812 | 0.812 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.927 |
| six-head CNN, SGD, LS | Vidal | 0.808 | 0.798 |
| six-head CNN, SGD, MGDA | Baco | 0.944 | 0.987 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.752 | 0.800 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.931 |
| six-head CNN, SGD, MGDA | Vidal | 0.796 | 0.751 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.944 | 0.975 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.812 | 0.853 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.968 | 0.931 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.832 | 0.800 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.968 | 0.964 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.732 | 0.779 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.984 | 0.904 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.724 | 0.748 |
| six-head CNN, SGD, MGDA-LGN | Baco | 1.000 | 0.976 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.796 | 0.847 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.914 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.796 | 0.819 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.911 | 0.978 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.808 | 0.863 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.968 | 0.890 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.844 | 0.808 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.903 | 0.987 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.824 | 0.808 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.980 | 0.872 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.764 | 0.813 |
| six-head CNN, SGD, UPGrad | Baco | 0.927 | 0.966 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.840 | 0.827 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.964 | 0.934 |
| six-head CNN, SGD, UPGrad | Vidal | 0.792 | 0.798 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 234 | 0 | 14 | 0 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 203 | 4 | 43 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, LS | Vidal | 0 | 47 | 1 | 202 |
| six-head CNN, SGD, MGDA | Baco | 234 | 0 | 12 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 188 | 5 | 57 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 3 | 47 | 1 | 199 |
| six-head CNN, SGD, MGDA-GN | Baco | 234 | 0 | 13 | 1 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 203 | 4 | 43 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA-GN | Vidal | 6 | 35 | 1 | 208 |
| six-head CNN, SGD, MGDA-LN | Baco | 240 | 0 | 6 | 2 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 183 | 12 | 55 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, SGD, MGDA-LN | Vidal | 9 | 52 | 8 | 181 |
| six-head CNN, SGD, MGDA-LGN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 199 | 14 | 37 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 6 | 36 | 9 | 199 |
| six-head CNN, SGD, SVD-PGA | Baco | 226 | 0 | 20 | 2 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 202 | 8 | 40 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, SVD-PGA | Vidal | 5 | 32 | 2 | 211 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 224 | 0 | 22 | 2 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 206 | 7 | 37 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 3 | 49 | 7 | 191 |
| six-head CNN, SGD, UPGrad | Baco | 230 | 0 | 17 | 1 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 210 | 0 | 40 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, UPGrad | Vidal | 8 | 44 | 0 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.598 [0.590, 0.606] | 0.675 [0.659, 0.686] | 0.558 [0.548, 0.568] | 0.441 [0.433, 0.448] | 0.533 [0.523, 0.542] |
| six-head CNN, SGD, MGDA | 0.557 [0.543, 0.572] | 0.533 [0.498, 0.565] | 0.570 [0.554, 0.586] | 0.391 [0.374, 0.407] | 0.451 [0.428, 0.472] |
| six-head CNN, SGD, MGDA-GN | 0.595 [0.576, 0.612] | 0.788 [0.753, 0.820] | 0.495 [0.473, 0.515] | 0.447 [0.431, 0.461] | 0.570 [0.551, 0.590] |
| six-head CNN, SGD, MGDA-LN | 0.610 [0.594, 0.626] | 0.757 [0.725, 0.788] | 0.533 [0.515, 0.552] | 0.456 [0.442, 0.470] | 0.569 [0.551, 0.588] |
| six-head CNN, SGD, MGDA-LGN | 0.567 [0.551, 0.583] | 0.835 [0.804, 0.867] | 0.428 [0.410, 0.446] | 0.430 [0.418, 0.442] | 0.568 [0.551, 0.585] |
| six-head CNN, SGD, SVD-PGA | 0.560 [0.543, 0.578] | 0.745 [0.714, 0.776] | 0.465 [0.444, 0.485] | 0.419 [0.405, 0.433] | 0.536 [0.518, 0.554] |
| six-head CNN, SGD, OSNMF-PGA | 0.599 [0.587, 0.612] | 0.729 [0.706, 0.749] | 0.531 [0.517, 0.548] | 0.446 [0.436, 0.457] | 0.554 [0.540, 0.567] |
| six-head CNN, SGD, UPGrad | 0.598 [0.582, 0.615] | 0.765 [0.741, 0.788] | 0.511 [0.491, 0.533] | 0.447 [0.434, 0.461] | 0.564 [0.549, 0.580] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 172 | 83 | 218 | 275 |
| six-head CNN, SGD, MGDA | 136 | 119 | 212 | 281 |
| six-head CNN, SGD, MGDA-GN | 201 | 54 | 249 | 244 |
| six-head CNN, SGD, MGDA-LN | 193 | 62 | 230 | 263 |
| six-head CNN, SGD, MGDA-LGN | 213 | 42 | 282 | 211 |
| six-head CNN, SGD, SVD-PGA | 190 | 65 | 264 | 229 |
| six-head CNN, SGD, OSNMF-PGA | 186 | 69 | 231 | 262 |
| six-head CNN, SGD, UPGrad | 195 | 60 | 241 | 252 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.649 [0.641, 0.656] | 0.672 [0.656, 0.684] | 0.642 [0.632, 0.651] | 0.393 [0.385, 0.400] | 0.496 [0.486, 0.504] |
| six-head CNN, SGD, MGDA | 0.628 [0.615, 0.642] | 0.531 [0.500, 0.562] | 0.662 [0.648, 0.675] | 0.351 [0.334, 0.369] | 0.423 [0.402, 0.445] |
| six-head CNN, SGD, MGDA-GN | 0.686 [0.671, 0.700] | 0.785 [0.750, 0.817] | 0.652 [0.636, 0.668] | 0.438 [0.422, 0.453] | 0.562 [0.542, 0.581] |
| six-head CNN, SGD, MGDA-LN | 0.704 [0.691, 0.716] | 0.754 [0.723, 0.785] | 0.687 [0.674, 0.699] | 0.454 [0.439, 0.469] | 0.567 [0.547, 0.585] |
| six-head CNN, SGD, MGDA-LGN | 0.654 [0.639, 0.668] | 0.832 [0.797, 0.863] | 0.593 [0.577, 0.609] | 0.414 [0.400, 0.427] | 0.553 [0.534, 0.570] |
| six-head CNN, SGD, SVD-PGA | 0.648 [0.633, 0.663] | 0.742 [0.711, 0.773] | 0.616 [0.598, 0.633] | 0.400 [0.386, 0.415] | 0.520 [0.501, 0.538] |
| six-head CNN, SGD, OSNMF-PGA | 0.691 [0.680, 0.701] | 0.727 [0.703, 0.750] | 0.679 [0.667, 0.691] | 0.439 [0.426, 0.451] | 0.547 [0.532, 0.561] |
| six-head CNN, SGD, UPGrad | 0.694 [0.681, 0.707] | 0.762 [0.738, 0.785] | 0.671 [0.656, 0.686] | 0.444 [0.430, 0.458] | 0.561 [0.545, 0.578] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 172 | 84 | 266 | 476 |
| six-head CNN, SGD, MGDA | 136 | 120 | 251 | 491 |
| six-head CNN, SGD, MGDA-GN | 201 | 55 | 258 | 484 |
| six-head CNN, SGD, MGDA-LN | 193 | 63 | 232 | 510 |
| six-head CNN, SGD, MGDA-LGN | 213 | 43 | 302 | 440 |
| six-head CNN, SGD, SVD-PGA | 190 | 66 | 285 | 457 |
| six-head CNN, SGD, OSNMF-PGA | 186 | 70 | 238 | 504 |
| six-head CNN, SGD, UPGrad | 195 | 61 | 244 | 498 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.679 [0.669, 0.689] | 0.619 [0.604, 0.631] | 0.787 [0.770, 0.803] | 0.837 [0.826, 0.847] | 0.711 [0.700, 0.721] |
| six-head CNN, SGD, MGDA | 0.683 [0.671, 0.696] | 0.651 [0.636, 0.667] | 0.740 [0.717, 0.762] | 0.815 [0.803, 0.828] | 0.724 [0.712, 0.736] |
| six-head CNN, SGD, MGDA-GN | 0.663 [0.652, 0.674] | 0.595 [0.581, 0.609] | 0.784 [0.767, 0.801] | 0.829 [0.818, 0.841] | 0.693 [0.681, 0.704] |
| six-head CNN, SGD, MGDA-LN | 0.686 [0.677, 0.695] | 0.659 [0.650, 0.670] | 0.734 [0.717, 0.751] | 0.814 [0.804, 0.823] | 0.729 [0.721, 0.737] |
| six-head CNN, SGD, MGDA-LGN | 0.672 [0.658, 0.685] | 0.617 [0.601, 0.634] | 0.770 [0.748, 0.792] | 0.826 [0.811, 0.841] | 0.706 [0.693, 0.720] |
| six-head CNN, SGD, SVD-PGA | 0.654 [0.640, 0.667] | 0.636 [0.619, 0.653] | 0.687 [0.665, 0.709] | 0.782 [0.770, 0.795] | 0.701 [0.688, 0.714] |
| six-head CNN, SGD, OSNMF-PGA | 0.684 [0.673, 0.696] | 0.664 [0.650, 0.678] | 0.720 [0.701, 0.740] | 0.807 [0.796, 0.819] | 0.729 [0.718, 0.739] |
| six-head CNN, SGD, UPGrad | 0.674 [0.662, 0.686] | 0.631 [0.617, 0.645] | 0.751 [0.729, 0.770] | 0.817 [0.804, 0.830] | 0.712 [0.701, 0.724] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 394 | 243 | 77 | 284 |
| six-head CNN, SGD, MGDA | 415 | 222 | 94 | 267 |
| six-head CNN, SGD, MGDA-GN | 379 | 258 | 78 | 283 |
| six-head CNN, SGD, MGDA-LN | 420 | 217 | 96 | 265 |
| six-head CNN, SGD, MGDA-LGN | 393 | 244 | 83 | 278 |
| six-head CNN, SGD, SVD-PGA | 405 | 232 | 113 | 248 |
| six-head CNN, SGD, OSNMF-PGA | 423 | 214 | 101 | 260 |
| six-head CNN, SGD, UPGrad | 402 | 235 | 90 | 271 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.586 [0.572, 0.598] | 0.389 [0.369, 0.409] | 0.807 [0.790, 0.824] | 0.694 [0.673, 0.714] | 0.498 [0.478, 0.517] |
| six-head CNN, SGD, MGDA | 0.592 [0.575, 0.608] | 0.444 [0.422, 0.467] | 0.759 [0.736, 0.781] | 0.674 [0.650, 0.698] | 0.536 [0.514, 0.556] |
| six-head CNN, SGD, MGDA-GN | 0.574 [0.560, 0.587] | 0.374 [0.356, 0.394] | 0.798 [0.781, 0.815] | 0.676 [0.655, 0.698] | 0.481 [0.462, 0.500] |
| six-head CNN, SGD, MGDA-LN | 0.596 [0.584, 0.608] | 0.457 [0.444, 0.472] | 0.753 [0.736, 0.770] | 0.675 [0.658, 0.692] | 0.545 [0.532, 0.559] |
| six-head CNN, SGD, MGDA-LGN | 0.580 [0.563, 0.598] | 0.394 [0.369, 0.419] | 0.790 [0.767, 0.812] | 0.678 [0.651, 0.706] | 0.498 [0.474, 0.523] |
| six-head CNN, SGD, SVD-PGA | 0.564 [0.547, 0.580] | 0.444 [0.419, 0.467] | 0.699 [0.679, 0.722] | 0.624 [0.603, 0.645] | 0.519 [0.497, 0.540] |
| six-head CNN, SGD, OSNMF-PGA | 0.595 [0.580, 0.610] | 0.470 [0.449, 0.490] | 0.736 [0.716, 0.756] | 0.667 [0.647, 0.687] | 0.551 [0.533, 0.569] |
| six-head CNN, SGD, UPGrad | 0.578 [0.561, 0.594] | 0.407 [0.384, 0.429] | 0.770 [0.750, 0.790] | 0.665 [0.640, 0.690] | 0.505 [0.482, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 154 | 242 | 68 | 284 |
| six-head CNN, SGD, MGDA | 176 | 220 | 85 | 267 |
| six-head CNN, SGD, MGDA-GN | 148 | 248 | 71 | 281 |
| six-head CNN, SGD, MGDA-LN | 181 | 215 | 87 | 265 |
| six-head CNN, SGD, MGDA-LGN | 156 | 240 | 74 | 278 |
| six-head CNN, SGD, SVD-PGA | 176 | 220 | 106 | 246 |
| six-head CNN, SGD, OSNMF-PGA | 186 | 210 | 93 | 259 |
| six-head CNN, SGD, UPGrad | 161 | 235 | 81 | 271 |
