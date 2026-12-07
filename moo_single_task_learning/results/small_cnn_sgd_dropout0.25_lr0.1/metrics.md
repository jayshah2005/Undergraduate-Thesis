# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.720 [0.703, 0.738] |
| six-head CNN, SGD, MGDA | 0.808 [0.792, 0.823] |
| six-head CNN, SGD, MGDA-GN | 0.797 [0.782, 0.812] |
| six-head CNN, SGD, MGDA-LN | 0.836 [0.819, 0.852] |
| six-head CNN, SGD, MGDA-LGN | 0.833 [0.816, 0.850] |
| six-head CNN, SGD, SVD-PGA | 0.850 [0.834, 0.866] |
| six-head CNN, SGD, OSNMF-PGA | 0.764 [0.743, 0.784] |
| six-head CNN, SGD, UPGrad | 0.861 [0.845, 0.877] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.786 | 0.816 |
| six-head CNN, SGD, LS | Cab Franc | 0.788 | 0.743 |
| six-head CNN, SGD, LS | Chardonnay | 0.868 | 0.731 |
| six-head CNN, SGD, LS | Vidal | 0.440 | 0.558 |
| six-head CNN, SGD, MGDA | Baco | 0.810 | 1.000 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.860 | 0.721 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.924 | 0.924 |
| six-head CNN, SGD, MGDA | Vidal | 0.636 | 0.639 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.919 | 0.908 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.904 | 0.635 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.724 | 0.968 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.640 | 0.784 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.968 | 0.930 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.824 | 0.760 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.900 | 0.915 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.652 | 0.731 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.806 | 0.917 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.732 | 0.901 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.968 | 0.846 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.824 | 0.708 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.879 | 0.924 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.808 | 0.808 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.964 | 0.916 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.748 | 0.751 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.806 | 0.881 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.816 | 0.678 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.836 | 0.893 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.596 | 0.631 |
| six-head CNN, SGD, UPGrad | Baco | 0.948 | 0.940 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.808 | 0.783 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.944 | 0.948 |
| six-head CNN, SGD, UPGrad | Vidal | 0.744 | 0.772 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 195 | 0 | 0 | 53 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 197 | 32 | 21 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 20 | 217 | 13 |
| six-head CNN, SGD, LS | Vidal | 44 | 48 | 48 | 110 |
| six-head CNN, SGD, MGDA | Baco | 201 | 0 | 0 | 47 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 215 | 0 | 35 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 11 | 231 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 0 | 72 | 19 | 159 |
| six-head CNN, SGD, MGDA-GN | Baco | 228 | 0 | 4 | 16 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 1 | 226 | 0 | 23 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 2 | 62 | 181 | 5 |
| six-head CNN, SGD, MGDA-GN | Vidal | 20 | 68 | 2 | 160 |
| six-head CNN, SGD, MGDA-LN | Baco | 240 | 0 | 1 | 7 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 206 | 9 | 35 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 7 | 225 | 18 |
| six-head CNN, SGD, MGDA-LN | Vidal | 18 | 58 | 11 | 163 |
| six-head CNN, SGD, MGDA-LGN | Baco | 200 | 0 | 24 | 24 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 183 | 13 | 54 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 18 | 19 | 7 | 206 |
| six-head CNN, SGD, SVD-PGA | Baco | 218 | 0 | 16 | 14 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 202 | 4 | 44 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 5 | 241 | 4 |
| six-head CNN, SGD, SVD-PGA | Vidal | 18 | 43 | 2 | 187 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 200 | 8 | 9 | 31 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 9 | 204 | 10 | 27 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 12 | 209 | 29 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 18 | 77 | 6 | 149 |
| six-head CNN, SGD, UPGrad | Baco | 235 | 0 | 9 | 4 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 202 | 2 | 46 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 9 | 236 | 5 |
| six-head CNN, SGD, UPGrad | Vidal | 15 | 47 | 2 | 186 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.559 [0.543, 0.576] | 0.580 [0.553, 0.608] | 0.548 [0.525, 0.570] | 0.399 [0.383, 0.416] | 0.473 [0.454, 0.492] |
| six-head CNN, SGD, MGDA | 0.647 [0.628, 0.666] | 0.678 [0.643, 0.710] | 0.631 [0.609, 0.655] | 0.487 [0.468, 0.507] | 0.567 [0.545, 0.589] |
| six-head CNN, SGD, MGDA-GN | 0.655 [0.639, 0.670] | 0.604 [0.573, 0.631] | 0.682 [0.661, 0.700] | 0.495 [0.476, 0.513] | 0.544 [0.521, 0.565] |
| six-head CNN, SGD, MGDA-LN | 0.646 [0.631, 0.659] | 0.631 [0.612, 0.651] | 0.653 [0.635, 0.671] | 0.485 [0.469, 0.500] | 0.549 [0.533, 0.563] |
| six-head CNN, SGD, MGDA-LGN | 0.623 [0.604, 0.640] | 0.569 [0.537, 0.600] | 0.651 [0.629, 0.673] | 0.457 [0.436, 0.478] | 0.507 [0.482, 0.529] |
| six-head CNN, SGD, SVD-PGA | 0.658 [0.644, 0.671] | 0.737 [0.714, 0.757] | 0.617 [0.600, 0.633] | 0.499 [0.486, 0.512] | 0.595 [0.580, 0.609] |
| six-head CNN, SGD, OSNMF-PGA | 0.639 [0.623, 0.654] | 0.643 [0.620, 0.671] | 0.637 [0.617, 0.655] | 0.478 [0.462, 0.494] | 0.548 [0.530, 0.566] |
| six-head CNN, SGD, UPGrad | 0.646 [0.632, 0.659] | 0.612 [0.588, 0.631] | 0.663 [0.645, 0.682] | 0.484 [0.469, 0.500] | 0.541 [0.524, 0.557] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 107 | 223 | 270 |
| six-head CNN, SGD, MGDA | 173 | 82 | 182 | 311 |
| six-head CNN, SGD, MGDA-GN | 154 | 101 | 157 | 336 |
| six-head CNN, SGD, MGDA-LN | 161 | 94 | 171 | 322 |
| six-head CNN, SGD, MGDA-LGN | 145 | 110 | 172 | 321 |
| six-head CNN, SGD, SVD-PGA | 188 | 67 | 189 | 304 |
| six-head CNN, SGD, OSNMF-PGA | 164 | 91 | 179 | 314 |
| six-head CNN, SGD, UPGrad | 156 | 99 | 166 | 327 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.613 [0.599, 0.626] | 0.578 [0.551, 0.605] | 0.625 [0.609, 0.640] | 0.347 [0.333, 0.362] | 0.434 [0.416, 0.452] |
| six-head CNN, SGD, MGDA | 0.690 [0.675, 0.705] | 0.676 [0.641, 0.707] | 0.695 [0.679, 0.712] | 0.434 [0.415, 0.452] | 0.528 [0.506, 0.549] |
| six-head CNN, SGD, MGDA-GN | 0.738 [0.725, 0.752] | 0.602 [0.570, 0.633] | 0.786 [0.772, 0.798] | 0.492 [0.471, 0.513] | 0.541 [0.518, 0.564] |
| six-head CNN, SGD, MGDA-LN | 0.673 [0.658, 0.687] | 0.629 [0.609, 0.648] | 0.689 [0.671, 0.708] | 0.411 [0.394, 0.427] | 0.497 [0.480, 0.513] |
| six-head CNN, SGD, MGDA-LGN | 0.642 [0.625, 0.659] | 0.566 [0.535, 0.598] | 0.668 [0.648, 0.687] | 0.371 [0.351, 0.390] | 0.448 [0.425, 0.470] |
| six-head CNN, SGD, SVD-PGA | 0.740 [0.730, 0.751] | 0.734 [0.711, 0.754] | 0.743 [0.730, 0.755] | 0.496 [0.483, 0.509] | 0.592 [0.577, 0.607] |
| six-head CNN, SGD, OSNMF-PGA | 0.693 [0.678, 0.708] | 0.641 [0.613, 0.668] | 0.712 [0.694, 0.729] | 0.434 [0.416, 0.453] | 0.517 [0.498, 0.537] |
| six-head CNN, SGD, UPGrad | 0.718 [0.705, 0.730] | 0.609 [0.586, 0.629] | 0.756 [0.741, 0.771] | 0.463 [0.445, 0.480] | 0.526 [0.509, 0.543] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 108 | 278 | 464 |
| six-head CNN, SGD, MGDA | 173 | 83 | 226 | 516 |
| six-head CNN, SGD, MGDA-GN | 154 | 102 | 159 | 583 |
| six-head CNN, SGD, MGDA-LN | 161 | 95 | 231 | 511 |
| six-head CNN, SGD, MGDA-LGN | 145 | 111 | 246 | 496 |
| six-head CNN, SGD, SVD-PGA | 188 | 68 | 191 | 551 |
| six-head CNN, SGD, OSNMF-PGA | 164 | 92 | 214 | 528 |
| six-head CNN, SGD, UPGrad | 156 | 100 | 181 | 561 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.560 [0.546, 0.574] | 0.465 [0.446, 0.484] | 0.729 [0.715, 0.742] | 0.751 [0.739, 0.764] | 0.574 [0.557, 0.592] |
| six-head CNN, SGD, MGDA | 0.687 [0.675, 0.699] | 0.699 [0.686, 0.711] | 0.668 [0.643, 0.693] | 0.788 [0.775, 0.800] | 0.740 [0.730, 0.751] |
| six-head CNN, SGD, MGDA-GN | 0.659 [0.648, 0.669] | 0.670 [0.658, 0.683] | 0.640 [0.623, 0.659] | 0.767 [0.758, 0.776] | 0.715 [0.705, 0.725] |
| six-head CNN, SGD, MGDA-LN | 0.662 [0.649, 0.677] | 0.656 [0.639, 0.675] | 0.673 [0.651, 0.695] | 0.780 [0.767, 0.793] | 0.713 [0.700, 0.727] |
| six-head CNN, SGD, MGDA-LGN | 0.643 [0.626, 0.659] | 0.641 [0.619, 0.661] | 0.648 [0.623, 0.676] | 0.763 [0.748, 0.778] | 0.696 [0.680, 0.712] |
| six-head CNN, SGD, SVD-PGA | 0.646 [0.631, 0.660] | 0.593 [0.573, 0.611] | 0.740 [0.717, 0.765] | 0.801 [0.786, 0.816] | 0.682 [0.666, 0.696] |
| six-head CNN, SGD, OSNMF-PGA | 0.639 [0.622, 0.654] | 0.601 [0.578, 0.622] | 0.706 [0.681, 0.731] | 0.783 [0.767, 0.800] | 0.680 [0.662, 0.696] |
| six-head CNN, SGD, UPGrad | 0.682 [0.670, 0.694] | 0.631 [0.615, 0.645] | 0.773 [0.753, 0.795] | 0.831 [0.817, 0.844] | 0.717 [0.705, 0.729] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 296 | 341 | 98 | 263 |
| six-head CNN, SGD, MGDA | 445 | 192 | 120 | 241 |
| six-head CNN, SGD, MGDA-GN | 427 | 210 | 130 | 231 |
| six-head CNN, SGD, MGDA-LN | 418 | 219 | 118 | 243 |
| six-head CNN, SGD, MGDA-LGN | 408 | 229 | 127 | 234 |
| six-head CNN, SGD, SVD-PGA | 378 | 259 | 94 | 267 |
| six-head CNN, SGD, OSNMF-PGA | 383 | 254 | 106 | 255 |
| six-head CNN, SGD, UPGrad | 402 | 235 | 82 | 279 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.500 [0.488, 0.512] | 0.283 [0.265, 0.301] | 0.744 [0.730, 0.761] | 0.554 [0.533, 0.576] | 0.375 [0.355, 0.394] |
| six-head CNN, SGD, MGDA | 0.595 [0.579, 0.611] | 0.515 [0.495, 0.535] | 0.685 [0.659, 0.707] | 0.648 [0.627, 0.667] | 0.574 [0.556, 0.592] |
| six-head CNN, SGD, MGDA-GN | 0.563 [0.549, 0.576] | 0.480 [0.462, 0.497] | 0.656 [0.639, 0.673] | 0.611 [0.596, 0.626] | 0.537 [0.521, 0.553] |
| six-head CNN, SGD, MGDA-LN | 0.570 [0.552, 0.587] | 0.462 [0.437, 0.487] | 0.690 [0.668, 0.716] | 0.627 [0.605, 0.648] | 0.532 [0.510, 0.553] |
| six-head CNN, SGD, MGDA-LGN | 0.559 [0.539, 0.579] | 0.465 [0.437, 0.492] | 0.665 [0.636, 0.690] | 0.609 [0.584, 0.634] | 0.527 [0.502, 0.551] |
| six-head CNN, SGD, SVD-PGA | 0.547 [0.529, 0.564] | 0.361 [0.333, 0.389] | 0.756 [0.733, 0.778] | 0.624 [0.597, 0.653] | 0.458 [0.430, 0.485] |
| six-head CNN, SGD, OSNMF-PGA | 0.560 [0.541, 0.579] | 0.419 [0.391, 0.447] | 0.719 [0.693, 0.744] | 0.626 [0.601, 0.652] | 0.502 [0.477, 0.527] |
| six-head CNN, SGD, UPGrad | 0.592 [0.576, 0.608] | 0.414 [0.391, 0.437] | 0.793 [0.773, 0.812] | 0.692 [0.668, 0.717] | 0.518 [0.496, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 112 | 284 | 90 | 262 |
| six-head CNN, SGD, MGDA | 204 | 192 | 111 | 241 |
| six-head CNN, SGD, MGDA-GN | 190 | 206 | 121 | 231 |
| six-head CNN, SGD, MGDA-LN | 183 | 213 | 109 | 243 |
| six-head CNN, SGD, MGDA-LGN | 184 | 212 | 118 | 234 |
| six-head CNN, SGD, SVD-PGA | 143 | 253 | 86 | 266 |
| six-head CNN, SGD, OSNMF-PGA | 166 | 230 | 99 | 253 |
| six-head CNN, SGD, UPGrad | 164 | 232 | 73 | 279 |
