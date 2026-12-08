# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.904 [0.889, 0.918] |
| six-head small ResNet, SGD, MGDA | 0.856 [0.840, 0.872] |
| six-head small ResNet, SGD, MGDA-GN | 0.865 [0.850, 0.879] |
| six-head small ResNet, SGD, MGDA-LN | 0.874 [0.859, 0.888] |
| six-head small ResNet, SGD, MGDA-LGN | 0.875 [0.859, 0.890] |
| six-head small ResNet, SGD, SVD-PGA | 0.860 [0.845, 0.875] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.830 [0.817, 0.842] |
| six-head small ResNet, SGD, UPGrad | 0.908 [0.896, 0.920] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.952 | 0.897 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.920 | 0.916 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.940 | 0.955 |
| six-head small ResNet, SGD, LS | Vidal | 0.804 | 0.845 |
| six-head small ResNet, SGD, MGDA | Baco | 0.944 | 0.890 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.820 | 0.817 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.904 | 0.978 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.756 | 0.747 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.911 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.804 | 0.807 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.996 | 0.865 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.748 | 0.796 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.915 | 0.894 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.792 | 0.912 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.980 | 0.946 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.808 | 0.754 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.996 | 0.946 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.800 | 0.847 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.952 | 0.933 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.752 | 0.764 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.956 | 0.992 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.880 | 0.769 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.928 | 0.899 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.676 | 0.786 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.895 | 0.991 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.968 | 0.658 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.764 | 0.864 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.692 | 0.935 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.931 | 0.906 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.952 | 0.869 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.964 | 0.964 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.784 | 0.895 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 236 | 0 | 2 | 10 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 230 | 5 | 15 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 3 | 235 | 12 |
| six-head small ResNet, SGD, LS | Vidal | 27 | 18 | 4 | 201 |
| six-head small ResNet, SGD, MGDA | Baco | 234 | 0 | 0 | 14 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 205 | 3 | 42 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 16 | 226 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 29 | 30 | 2 | 189 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 226 | 0 | 8 | 14 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 201 | 16 | 33 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 0 | 249 | 1 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 48 | 15 | 187 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 227 | 0 | 6 | 15 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 198 | 5 | 47 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 1 | 0 | 245 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 26 | 19 | 3 | 202 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 200 | 5 | 45 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 238 | 12 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 14 | 36 | 12 | 188 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 237 | 0 | 0 | 11 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 220 | 9 | 21 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 4 | 232 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 2 | 62 | 17 | 169 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 222 | 0 | 26 | 0 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 1 | 242 | 0 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 54 | 191 | 5 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 72 | 4 | 173 |
| six-head small ResNet, SGD, UPGrad | Baco | 231 | 7 | 6 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 238 | 1 | 11 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, UPGrad | Vidal | 24 | 28 | 2 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.607 [0.590, 0.624] | 0.698 [0.667, 0.729] | 0.560 [0.542, 0.580] | 0.451 [0.435, 0.466] | 0.548 [0.527, 0.567] |
| six-head small ResNet, SGD, MGDA | 0.648 [0.634, 0.663] | 0.604 [0.580, 0.627] | 0.671 [0.653, 0.690] | 0.487 [0.471, 0.505] | 0.539 [0.521, 0.556] |
| six-head small ResNet, SGD, MGDA-GN | 0.680 [0.664, 0.697] | 0.565 [0.533, 0.592] | 0.740 [0.724, 0.759] | 0.529 [0.507, 0.552] | 0.546 [0.523, 0.568] |
| six-head small ResNet, SGD, MGDA-LN | 0.616 [0.606, 0.627] | 0.655 [0.639, 0.671] | 0.596 [0.582, 0.609] | 0.456 [0.446, 0.466] | 0.538 [0.527, 0.549] |
| six-head small ResNet, SGD, MGDA-LGN | 0.643 [0.627, 0.660] | 0.702 [0.671, 0.729] | 0.613 [0.592, 0.633] | 0.484 [0.467, 0.501] | 0.573 [0.553, 0.592] |
| six-head small ResNet, SGD, SVD-PGA | 0.627 [0.614, 0.640] | 0.616 [0.592, 0.639] | 0.633 [0.617, 0.649] | 0.464 [0.450, 0.479] | 0.530 [0.512, 0.546] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.620 [0.606, 0.635] | 0.643 [0.620, 0.667] | 0.609 [0.590, 0.627] | 0.459 [0.444, 0.475] | 0.536 [0.518, 0.553] |
| six-head small ResNet, SGD, UPGrad | 0.587 [0.574, 0.600] | 0.706 [0.678, 0.733] | 0.525 [0.511, 0.540] | 0.435 [0.423, 0.447] | 0.538 [0.521, 0.555] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 178 | 77 | 217 | 276 |
| six-head small ResNet, SGD, MGDA | 154 | 101 | 162 | 331 |
| six-head small ResNet, SGD, MGDA-GN | 144 | 111 | 128 | 365 |
| six-head small ResNet, SGD, MGDA-LN | 167 | 88 | 199 | 294 |
| six-head small ResNet, SGD, MGDA-LGN | 179 | 76 | 191 | 302 |
| six-head small ResNet, SGD, SVD-PGA | 157 | 98 | 181 | 312 |
| six-head small ResNet, SGD, OSNMF-PGA | 164 | 91 | 193 | 300 |
| six-head small ResNet, SGD, UPGrad | 180 | 75 | 234 | 259 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.674 [0.659, 0.689] | 0.695 [0.660, 0.730] | 0.667 [0.651, 0.683] | 0.419 [0.402, 0.436] | 0.523 [0.501, 0.545] |
| six-head small ResNet, SGD, MGDA | 0.733 [0.721, 0.745] | 0.602 [0.578, 0.625] | 0.779 [0.767, 0.792] | 0.484 [0.466, 0.503] | 0.537 [0.518, 0.554] |
| six-head small ResNet, SGD, MGDA-GN | 0.758 [0.745, 0.769] | 0.562 [0.535, 0.590] | 0.825 [0.813, 0.837] | 0.526 [0.504, 0.547] | 0.543 [0.521, 0.563] |
| six-head small ResNet, SGD, MGDA-LN | 0.698 [0.688, 0.708] | 0.652 [0.633, 0.668] | 0.714 [0.702, 0.726] | 0.441 [0.429, 0.453] | 0.526 [0.513, 0.538] |
| six-head small ResNet, SGD, MGDA-LGN | 0.626 [0.609, 0.642] | 0.699 [0.668, 0.727] | 0.601 [0.581, 0.621] | 0.377 [0.362, 0.391] | 0.490 [0.471, 0.507] |
| six-head small ResNet, SGD, SVD-PGA | 0.719 [0.709, 0.729] | 0.613 [0.586, 0.637] | 0.756 [0.745, 0.767] | 0.464 [0.450, 0.480] | 0.529 [0.511, 0.545] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.702 [0.688, 0.715] | 0.641 [0.617, 0.668] | 0.724 [0.709, 0.739] | 0.444 [0.427, 0.462] | 0.525 [0.506, 0.543] |
| six-head small ResNet, SGD, UPGrad | 0.657 [0.644, 0.670] | 0.703 [0.676, 0.730] | 0.642 [0.628, 0.655] | 0.404 [0.391, 0.417] | 0.513 [0.496, 0.530] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 178 | 78 | 247 | 495 |
| six-head small ResNet, SGD, MGDA | 154 | 102 | 164 | 578 |
| six-head small ResNet, SGD, MGDA-GN | 144 | 112 | 130 | 612 |
| six-head small ResNet, SGD, MGDA-LN | 167 | 89 | 212 | 530 |
| six-head small ResNet, SGD, MGDA-LGN | 179 | 77 | 296 | 446 |
| six-head small ResNet, SGD, SVD-PGA | 157 | 99 | 181 | 561 |
| six-head small ResNet, SGD, OSNMF-PGA | 164 | 92 | 205 | 537 |
| six-head small ResNet, SGD, UPGrad | 180 | 76 | 266 | 476 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.675 [0.659, 0.690] | 0.677 [0.658, 0.695] | 0.673 [0.645, 0.701] | 0.785 [0.770, 0.801] | 0.727 [0.712, 0.741] |
| six-head small ResNet, SGD, MGDA | 0.637 [0.621, 0.653] | 0.576 [0.556, 0.595] | 0.745 [0.720, 0.773] | 0.800 [0.783, 0.817] | 0.670 [0.653, 0.686] |
| six-head small ResNet, SGD, MGDA-GN | 0.653 [0.640, 0.667] | 0.584 [0.567, 0.601] | 0.776 [0.753, 0.798] | 0.821 [0.806, 0.837] | 0.683 [0.669, 0.697] |
| six-head small ResNet, SGD, MGDA-LN | 0.612 [0.597, 0.628] | 0.554 [0.535, 0.575] | 0.715 [0.687, 0.742] | 0.774 [0.756, 0.791] | 0.646 [0.630, 0.663] |
| six-head small ResNet, SGD, MGDA-LGN | 0.669 [0.655, 0.683] | 0.673 [0.655, 0.692] | 0.662 [0.640, 0.687] | 0.779 [0.766, 0.792] | 0.722 [0.709, 0.736] |
| six-head small ResNet, SGD, SVD-PGA | 0.644 [0.630, 0.658] | 0.631 [0.614, 0.648] | 0.668 [0.643, 0.693] | 0.770 [0.756, 0.784] | 0.694 [0.681, 0.707] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.678 [0.666, 0.690] | 0.645 [0.631, 0.659] | 0.737 [0.717, 0.759] | 0.812 [0.800, 0.825] | 0.719 [0.708, 0.731] |
| six-head small ResNet, SGD, UPGrad | 0.686 [0.676, 0.696] | 0.642 [0.631, 0.653] | 0.765 [0.745, 0.784] | 0.828 [0.815, 0.840] | 0.723 [0.714, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 431 | 206 | 118 | 243 |
| six-head small ResNet, SGD, MGDA | 367 | 270 | 92 | 269 |
| six-head small ResNet, SGD, MGDA-GN | 372 | 265 | 81 | 280 |
| six-head small ResNet, SGD, MGDA-LN | 353 | 284 | 103 | 258 |
| six-head small ResNet, SGD, MGDA-LGN | 429 | 208 | 122 | 239 |
| six-head small ResNet, SGD, SVD-PGA | 402 | 235 | 120 | 241 |
| six-head small ResNet, SGD, OSNMF-PGA | 411 | 226 | 95 | 266 |
| six-head small ResNet, SGD, UPGrad | 409 | 228 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.586 [0.566, 0.604] | 0.495 [0.467, 0.520] | 0.688 [0.656, 0.716] | 0.641 [0.616, 0.666] | 0.558 [0.535, 0.581] |
| six-head small ResNet, SGD, MGDA | 0.545 [0.527, 0.566] | 0.354 [0.326, 0.381] | 0.761 [0.736, 0.787] | 0.625 [0.595, 0.657] | 0.452 [0.423, 0.479] |
| six-head small ResNet, SGD, MGDA-GN | 0.561 [0.544, 0.578] | 0.356 [0.331, 0.379] | 0.793 [0.767, 0.815] | 0.659 [0.630, 0.688] | 0.462 [0.436, 0.485] |
| six-head small ResNet, SGD, MGDA-LN | 0.513 [0.496, 0.533] | 0.321 [0.295, 0.348] | 0.730 [0.702, 0.761] | 0.572 [0.542, 0.608] | 0.411 [0.385, 0.439] |
| six-head small ResNet, SGD, MGDA-LGN | 0.580 [0.561, 0.599] | 0.497 [0.470, 0.523] | 0.673 [0.650, 0.696] | 0.631 [0.609, 0.654] | 0.556 [0.533, 0.578] |
| six-head small ResNet, SGD, SVD-PGA | 0.541 [0.523, 0.560] | 0.414 [0.389, 0.439] | 0.685 [0.659, 0.710] | 0.596 [0.571, 0.622] | 0.489 [0.465, 0.512] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.590 [0.575, 0.604] | 0.442 [0.422, 0.462] | 0.756 [0.736, 0.776] | 0.670 [0.650, 0.693] | 0.533 [0.515, 0.551] |
| six-head small ResNet, SGD, UPGrad | 0.596 [0.583, 0.610] | 0.429 [0.414, 0.447] | 0.784 [0.761, 0.804] | 0.691 [0.669, 0.712] | 0.530 [0.513, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 196 | 200 | 110 | 242 |
| six-head small ResNet, SGD, MGDA | 140 | 256 | 84 | 268 |
| six-head small ResNet, SGD, MGDA-GN | 141 | 255 | 73 | 279 |
| six-head small ResNet, SGD, MGDA-LN | 127 | 269 | 95 | 257 |
| six-head small ResNet, SGD, MGDA-LGN | 197 | 199 | 115 | 237 |
| six-head small ResNet, SGD, SVD-PGA | 164 | 232 | 111 | 241 |
| six-head small ResNet, SGD, OSNMF-PGA | 175 | 221 | 86 | 266 |
| six-head small ResNet, SGD, UPGrad | 170 | 226 | 76 | 276 |
