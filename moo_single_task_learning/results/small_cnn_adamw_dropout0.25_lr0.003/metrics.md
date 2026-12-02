# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.881 [0.867, 0.894] |
| six-head CNN, AdamW, MGDA | 0.823 [0.805, 0.840] |
| six-head CNN, AdamW, MGDA-GN | 0.798 [0.785, 0.810] |
| six-head CNN, AdamW, MGDA-LN | 0.812 [0.800, 0.824] |
| six-head CNN, AdamW, MGDA-LGN | 0.843 [0.826, 0.859] |
| six-head CNN, AdamW, SVD-PGA | 0.798 [0.783, 0.813] |
| six-head CNN, AdamW, OSNMF-PGA | 0.866 [0.850, 0.881] |
| six-head CNN, AdamW, UPGrad | 0.877 [0.863, 0.890] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.968 | 0.899 |
| six-head CNN, AdamW, LS | Cab Franc | 0.800 | 0.866 |
| six-head CNN, AdamW, LS | Chardonnay | 0.952 | 0.988 |
| six-head CNN, AdamW, LS | Vidal | 0.804 | 0.776 |
| six-head CNN, AdamW, MGDA | Baco | 0.907 | 0.918 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.744 | 0.772 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.968 | 0.890 |
| six-head CNN, AdamW, MGDA | Vidal | 0.672 | 0.700 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.903 | 0.725 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.752 | 0.758 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.988 | 0.843 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.548 | 0.926 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.734 | 0.938 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.752 | 0.954 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.992 | 0.625 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.768 | 0.914 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.851 | 0.921 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.716 | 0.869 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.972 | 0.931 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.832 | 0.689 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.823 | 0.903 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.836 | 0.798 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.960 | 0.736 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.572 | 0.777 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.907 | 0.987 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.768 | 0.857 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.964 | 0.873 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.824 | 0.763 |
| six-head CNN, AdamW, UPGrad | Baco | 0.935 | 0.987 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.876 | 0.777 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.988 | 0.932 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.708 | 0.819 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 240 | 0 | 2 | 6 |
| six-head CNN, AdamW, LS | Cab Franc | 2 | 200 | 1 | 47 |
| six-head CNN, AdamW, LS | Chardonnay | 2 | 5 | 238 | 5 |
| six-head CNN, AdamW, LS | Vidal | 23 | 26 | 0 | 201 |
| six-head CNN, AdamW, MGDA | Baco | 225 | 0 | 8 | 15 |
| six-head CNN, AdamW, MGDA | Cab Franc | 9 | 186 | 3 | 52 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 3 | 242 | 5 |
| six-head CNN, AdamW, MGDA | Vidal | 11 | 52 | 19 | 168 |
| six-head CNN, AdamW, MGDA-GN | Baco | 224 | 12 | 12 | 0 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 25 | 188 | 28 | 9 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 1 | 247 | 2 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 60 | 47 | 6 | 137 |
| six-head CNN, AdamW, MGDA-LN | Baco | 182 | 0 | 60 | 6 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0 | 188 | 50 | 12 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 1 | 1 | 248 | 0 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 11 | 8 | 39 | 192 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 211 | 2 | 14 | 21 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0 | 179 | 2 | 69 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0 | 3 | 243 | 4 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 18 | 22 | 2 | 208 |
| six-head CNN, AdamW, SVD-PGA | Baco | 204 | 0 | 39 | 5 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 2 | 209 | 4 | 35 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0 | 9 | 240 | 1 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 20 | 44 | 43 | 143 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 225 | 6 | 16 | 1 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0 | 192 | 2 | 56 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 1 | 1 | 241 | 7 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 2 | 25 | 17 | 206 |
| six-head CNN, AdamW, UPGrad | Baco | 232 | 0 | 9 | 7 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0 | 219 | 2 | 29 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, AdamW, UPGrad | Vidal | 3 | 63 | 7 | 177 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.603 [0.590, 0.618] | 0.722 [0.694, 0.749] | 0.542 [0.525, 0.558] | 0.449 [0.436, 0.462] | 0.553 [0.536, 0.570] |
| six-head CNN, AdamW, MGDA | 0.632 [0.618, 0.647] | 0.620 [0.596, 0.643] | 0.639 [0.621, 0.657] | 0.470 [0.455, 0.486] | 0.535 [0.518, 0.550] |
| six-head CNN, AdamW, MGDA-GN | 0.571 [0.551, 0.590] | 0.706 [0.675, 0.737] | 0.501 [0.479, 0.525] | 0.423 [0.407, 0.439] | 0.529 [0.509, 0.548] |
| six-head CNN, AdamW, MGDA-LN | 0.574 [0.560, 0.587] | 0.737 [0.714, 0.761] | 0.489 [0.473, 0.505] | 0.427 [0.416, 0.438] | 0.541 [0.527, 0.556] |
| six-head CNN, AdamW, MGDA-LGN | 0.612 [0.595, 0.628] | 0.620 [0.592, 0.647] | 0.609 [0.588, 0.629] | 0.450 [0.432, 0.468] | 0.521 [0.502, 0.541] |
| six-head CNN, AdamW, SVD-PGA | 0.590 [0.575, 0.604] | 0.878 [0.859, 0.894] | 0.440 [0.420, 0.458] | 0.448 [0.438, 0.458] | 0.593 [0.582, 0.605] |
| six-head CNN, AdamW, OSNMF-PGA | 0.559 [0.543, 0.576] | 0.671 [0.643, 0.698] | 0.501 [0.483, 0.521] | 0.410 [0.396, 0.425] | 0.509 [0.490, 0.526] |
| six-head CNN, AdamW, UPGrad | 0.608 [0.591, 0.624] | 0.788 [0.757, 0.820] | 0.515 [0.495, 0.533] | 0.457 [0.443, 0.470] | 0.578 [0.560, 0.595] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 184 | 71 | 226 | 267 |
| six-head CNN, AdamW, MGDA | 158 | 97 | 178 | 315 |
| six-head CNN, AdamW, MGDA-GN | 180 | 75 | 246 | 247 |
| six-head CNN, AdamW, MGDA-LN | 188 | 67 | 252 | 241 |
| six-head CNN, AdamW, MGDA-LGN | 158 | 97 | 193 | 300 |
| six-head CNN, AdamW, SVD-PGA | 224 | 31 | 276 | 217 |
| six-head CNN, AdamW, OSNMF-PGA | 171 | 84 | 246 | 247 |
| six-head CNN, AdamW, UPGrad | 201 | 54 | 239 | 254 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.694 [0.683, 0.706] | 0.719 [0.691, 0.746] | 0.686 [0.674, 0.698] | 0.441 [0.428, 0.455] | 0.547 [0.530, 0.564] |
| six-head CNN, AdamW, MGDA | 0.695 [0.682, 0.708] | 0.617 [0.594, 0.641] | 0.722 [0.706, 0.739] | 0.434 [0.418, 0.451] | 0.510 [0.492, 0.527] |
| six-head CNN, AdamW, MGDA-GN | 0.671 [0.656, 0.685] | 0.703 [0.672, 0.734] | 0.660 [0.643, 0.677] | 0.417 [0.400, 0.432] | 0.523 [0.504, 0.543] |
| six-head CNN, AdamW, MGDA-LN | 0.670 [0.658, 0.682] | 0.734 [0.707, 0.762] | 0.648 [0.636, 0.662] | 0.419 [0.406, 0.431] | 0.533 [0.517, 0.549] |
| six-head CNN, AdamW, MGDA-LGN | 0.693 [0.678, 0.707] | 0.617 [0.590, 0.645] | 0.720 [0.702, 0.736] | 0.432 [0.413, 0.450] | 0.508 [0.489, 0.528] |
| six-head CNN, AdamW, SVD-PGA | 0.684 [0.671, 0.696] | 0.875 [0.855, 0.891] | 0.619 [0.602, 0.633] | 0.442 [0.430, 0.453] | 0.587 [0.574, 0.599] |
| six-head CNN, AdamW, OSNMF-PGA | 0.648 [0.634, 0.662] | 0.668 [0.637, 0.695] | 0.642 [0.625, 0.658] | 0.391 [0.377, 0.406] | 0.494 [0.474, 0.511] |
| six-head CNN, AdamW, UPGrad | 0.703 [0.690, 0.716] | 0.785 [0.754, 0.816] | 0.675 [0.662, 0.687] | 0.455 [0.441, 0.470] | 0.576 [0.557, 0.595] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 184 | 72 | 233 | 509 |
| six-head CNN, AdamW, MGDA | 158 | 98 | 206 | 536 |
| six-head CNN, AdamW, MGDA-GN | 180 | 76 | 252 | 490 |
| six-head CNN, AdamW, MGDA-LN | 188 | 68 | 261 | 481 |
| six-head CNN, AdamW, MGDA-LGN | 158 | 98 | 208 | 534 |
| six-head CNN, AdamW, SVD-PGA | 224 | 32 | 283 | 459 |
| six-head CNN, AdamW, OSNMF-PGA | 171 | 85 | 266 | 476 |
| six-head CNN, AdamW, UPGrad | 201 | 55 | 241 | 501 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.663 [0.650, 0.675] | 0.622 [0.606, 0.637] | 0.737 [0.717, 0.756] | 0.807 [0.794, 0.819] | 0.702 [0.689, 0.714] |
| six-head CNN, AdamW, MGDA | 0.642 [0.626, 0.658] | 0.662 [0.642, 0.683] | 0.607 [0.579, 0.632] | 0.748 [0.734, 0.762] | 0.703 [0.688, 0.718] |
| six-head CNN, AdamW, MGDA-GN | 0.670 [0.655, 0.684] | 0.626 [0.608, 0.645] | 0.748 [0.723, 0.773] | 0.814 [0.800, 0.829] | 0.708 [0.693, 0.722] |
| six-head CNN, AdamW, MGDA-LN | 0.661 [0.648, 0.673] | 0.581 [0.565, 0.597] | 0.803 [0.787, 0.820] | 0.839 [0.826, 0.852] | 0.686 [0.673, 0.700] |
| six-head CNN, AdamW, MGDA-LGN | 0.643 [0.629, 0.656] | 0.604 [0.587, 0.622] | 0.712 [0.690, 0.731] | 0.787 [0.774, 0.800] | 0.684 [0.670, 0.697] |
| six-head CNN, AdamW, SVD-PGA | 0.689 [0.679, 0.699] | 0.672 [0.659, 0.683] | 0.720 [0.704, 0.737] | 0.809 [0.800, 0.819] | 0.734 [0.725, 0.743] |
| six-head CNN, AdamW, OSNMF-PGA | 0.708 [0.694, 0.722] | 0.738 [0.721, 0.754] | 0.657 [0.629, 0.681] | 0.791 [0.778, 0.805] | 0.764 [0.751, 0.776] |
| six-head CNN, AdamW, UPGrad | 0.687 [0.675, 0.699] | 0.672 [0.658, 0.686] | 0.715 [0.695, 0.737] | 0.806 [0.794, 0.818] | 0.733 [0.722, 0.744] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 396 | 241 | 95 | 266 |
| six-head CNN, AdamW, MGDA | 422 | 215 | 142 | 219 |
| six-head CNN, AdamW, MGDA-GN | 399 | 238 | 91 | 270 |
| six-head CNN, AdamW, MGDA-LN | 370 | 267 | 71 | 290 |
| six-head CNN, AdamW, MGDA-LGN | 385 | 252 | 104 | 257 |
| six-head CNN, AdamW, SVD-PGA | 428 | 209 | 101 | 260 |
| six-head CNN, AdamW, OSNMF-PGA | 470 | 167 | 124 | 237 |
| six-head CNN, AdamW, UPGrad | 428 | 209 | 103 | 258 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.568 [0.552, 0.583] | 0.402 [0.379, 0.424] | 0.756 [0.736, 0.776] | 0.649 [0.627, 0.672] | 0.496 [0.474, 0.517] |
| six-head CNN, AdamW, MGDA | 0.545 [0.524, 0.566] | 0.480 [0.449, 0.508] | 0.619 [0.591, 0.648] | 0.586 [0.562, 0.609] | 0.528 [0.502, 0.552] |
| six-head CNN, AdamW, MGDA-GN | 0.590 [0.572, 0.607] | 0.434 [0.409, 0.460] | 0.764 [0.739, 0.787] | 0.675 [0.648, 0.701] | 0.528 [0.505, 0.553] |
| six-head CNN, AdamW, MGDA-LN | 0.564 [0.549, 0.580] | 0.333 [0.308, 0.359] | 0.824 [0.807, 0.841] | 0.680 [0.652, 0.709] | 0.447 [0.421, 0.473] |
| six-head CNN, AdamW, MGDA-LGN | 0.540 [0.524, 0.557] | 0.371 [0.346, 0.396] | 0.730 [0.707, 0.750] | 0.607 [0.583, 0.632] | 0.461 [0.436, 0.485] |
| six-head CNN, AdamW, SVD-PGA | 0.599 [0.587, 0.612] | 0.477 [0.460, 0.495] | 0.736 [0.719, 0.753] | 0.670 [0.655, 0.688] | 0.558 [0.542, 0.573] |
| six-head CNN, AdamW, OSNMF-PGA | 0.627 [0.608, 0.646] | 0.586 [0.561, 0.611] | 0.673 [0.648, 0.702] | 0.669 [0.648, 0.689] | 0.624 [0.604, 0.644] |
| six-head CNN, AdamW, UPGrad | 0.596 [0.580, 0.612] | 0.475 [0.452, 0.497] | 0.733 [0.710, 0.756] | 0.667 [0.646, 0.689] | 0.555 [0.534, 0.574] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 159 | 237 | 86 | 266 |
| six-head CNN, AdamW, MGDA | 190 | 206 | 134 | 218 |
| six-head CNN, AdamW, MGDA-GN | 172 | 224 | 83 | 269 |
| six-head CNN, AdamW, MGDA-LN | 132 | 264 | 62 | 290 |
| six-head CNN, AdamW, MGDA-LGN | 147 | 249 | 95 | 257 |
| six-head CNN, AdamW, SVD-PGA | 189 | 207 | 93 | 259 |
| six-head CNN, AdamW, OSNMF-PGA | 232 | 164 | 115 | 237 |
| six-head CNN, AdamW, UPGrad | 188 | 208 | 94 | 258 |
