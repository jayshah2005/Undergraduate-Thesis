# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.899 [0.887, 0.911] |
| six-head small ResNet, SGD, MGDA | 0.857 [0.840, 0.872] |
| six-head small ResNet, SGD, MGDA-GN | 0.872 [0.856, 0.886] |
| six-head small ResNet, SGD, MGDA-LN | 0.815 [0.799, 0.831] |
| six-head small ResNet, SGD, MGDA-LGN | 0.893 [0.880, 0.906] |
| six-head small ResNet, SGD, SVD-PGA | 0.841 [0.827, 0.856] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.853 [0.839, 0.867] |
| six-head small ResNet, SGD, UPGrad | 0.907 [0.895, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.952 | 0.925 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.960 | 0.851 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.888 | 0.969 |
| six-head small ResNet, SGD, LS | Vidal | 0.796 | 0.858 |
| six-head small ResNet, SGD, MGDA | Baco | 0.968 | 0.876 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.720 | 0.891 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.960 | 0.960 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.780 | 0.717 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.956 | 0.988 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.860 | 0.805 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.968 | 0.890 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.704 | 0.804 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.887 | 0.940 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.676 | 0.862 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.872 | 0.883 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.824 | 0.642 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.992 | 0.939 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.832 | 0.867 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.964 | 0.968 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.784 | 0.794 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.952 | 0.955 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.824 | 0.741 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.952 | 0.915 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.636 | 0.746 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.972 | 0.984 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.824 | 0.736 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.968 | 0.931 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.648 | 0.761 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 0.972 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.844 | 0.844 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.980 | 0.988 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.812 | 0.822 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 236 | 0 | 6 | 6 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 240 | 0 | 10 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 11 | 222 | 17 |
| six-head small ResNet, SGD, LS | Vidal | 19 | 31 | 1 | 199 |
| six-head small ResNet, SGD, MGDA | Baco | 240 | 0 | 0 | 8 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 2 | 180 | 7 | 61 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 2 | 240 | 8 |
| six-head small ResNet, SGD, MGDA | Vidal | 32 | 20 | 3 | 195 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 237 | 0 | 4 | 7 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 215 | 4 | 31 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 3 | 242 | 5 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 3 | 49 | 22 | 176 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 220 | 0 | 7 | 21 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 169 | 17 | 64 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 1 | 1 | 218 | 30 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 13 | 26 | 5 | 206 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 246 | 0 | 0 | 2 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 1 | 208 | 1 | 40 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 15 | 32 | 7 | 196 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 236 | 0 | 4 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 206 | 10 | 34 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 0 | 238 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 11 | 72 | 8 | 159 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 241 | 0 | 1 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 206 | 6 | 38 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 4 | 73 | 11 | 162 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 0 | 0 | 2 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 211 | 2 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 245 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 7 | 39 | 1 | 203 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.592 [0.583, 0.600] | 0.698 [0.686, 0.710] | 0.538 [0.525, 0.550] | 0.438 [0.431, 0.446] | 0.539 [0.530, 0.547] |
| six-head small ResNet, SGD, MGDA | 0.648 [0.631, 0.664] | 0.600 [0.569, 0.627] | 0.673 [0.653, 0.696] | 0.487 [0.467, 0.506] | 0.538 [0.515, 0.557] |
| six-head small ResNet, SGD, MGDA-GN | 0.592 [0.575, 0.610] | 0.710 [0.678, 0.741] | 0.531 [0.509, 0.552] | 0.439 [0.423, 0.455] | 0.543 [0.524, 0.561] |
| six-head small ResNet, SGD, MGDA-LN | 0.607 [0.587, 0.627] | 0.659 [0.620, 0.702] | 0.580 [0.558, 0.600] | 0.448 [0.428, 0.467] | 0.533 [0.507, 0.558] |
| six-head small ResNet, SGD, MGDA-LGN | 0.622 [0.603, 0.640] | 0.627 [0.596, 0.663] | 0.619 [0.596, 0.641] | 0.460 [0.441, 0.479] | 0.531 [0.508, 0.552] |
| six-head small ResNet, SGD, SVD-PGA | 0.557 [0.540, 0.575] | 0.788 [0.757, 0.820] | 0.438 [0.418, 0.460] | 0.421 [0.407, 0.434] | 0.548 [0.531, 0.566] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.630 [0.614, 0.646] | 0.627 [0.600, 0.651] | 0.631 [0.611, 0.651] | 0.468 [0.450, 0.486] | 0.536 [0.517, 0.555] |
| six-head small ResNet, SGD, UPGrad | 0.630 [0.615, 0.643] | 0.671 [0.643, 0.698] | 0.609 [0.592, 0.625] | 0.470 [0.455, 0.484] | 0.553 [0.535, 0.570] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 178 | 77 | 228 | 265 |
| six-head small ResNet, SGD, MGDA | 153 | 102 | 161 | 332 |
| six-head small ResNet, SGD, MGDA-GN | 181 | 74 | 231 | 262 |
| six-head small ResNet, SGD, MGDA-LN | 168 | 87 | 207 | 286 |
| six-head small ResNet, SGD, MGDA-LGN | 160 | 95 | 188 | 305 |
| six-head small ResNet, SGD, SVD-PGA | 201 | 54 | 277 | 216 |
| six-head small ResNet, SGD, OSNMF-PGA | 160 | 95 | 182 | 311 |
| six-head small ResNet, SGD, UPGrad | 171 | 84 | 193 | 300 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.644 [0.632, 0.655] | 0.695 [0.680, 0.707] | 0.627 [0.611, 0.642] | 0.391 [0.380, 0.401] | 0.501 [0.490, 0.511] |
| six-head small ResNet, SGD, MGDA | 0.692 [0.675, 0.708] | 0.598 [0.566, 0.625] | 0.725 [0.705, 0.744] | 0.429 [0.407, 0.450] | 0.499 [0.476, 0.521] |
| six-head small ResNet, SGD, MGDA-GN | 0.690 [0.677, 0.704] | 0.707 [0.676, 0.738] | 0.685 [0.670, 0.699] | 0.436 [0.421, 0.452] | 0.539 [0.520, 0.560] |
| six-head small ResNet, SGD, MGDA-LN | 0.665 [0.648, 0.682] | 0.656 [0.613, 0.699] | 0.668 [0.650, 0.687] | 0.406 [0.384, 0.426] | 0.501 [0.474, 0.528] |
| six-head small ResNet, SGD, MGDA-LGN | 0.698 [0.683, 0.713] | 0.625 [0.586, 0.660] | 0.724 [0.706, 0.741] | 0.438 [0.418, 0.459] | 0.515 [0.491, 0.539] |
| six-head small ResNet, SGD, SVD-PGA | 0.656 [0.642, 0.671] | 0.785 [0.750, 0.816] | 0.612 [0.597, 0.628] | 0.411 [0.397, 0.425] | 0.540 [0.521, 0.558] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.719 [0.706, 0.732] | 0.625 [0.598, 0.648] | 0.752 [0.739, 0.765] | 0.465 [0.447, 0.484] | 0.533 [0.514, 0.552] |
| six-head small ResNet, SGD, UPGrad | 0.679 [0.667, 0.691] | 0.668 [0.641, 0.695] | 0.683 [0.671, 0.697] | 0.421 [0.406, 0.435] | 0.517 [0.498, 0.534] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 178 | 78 | 277 | 465 |
| six-head small ResNet, SGD, MGDA | 153 | 103 | 204 | 538 |
| six-head small ResNet, SGD, MGDA-GN | 181 | 75 | 234 | 508 |
| six-head small ResNet, SGD, MGDA-LN | 168 | 88 | 246 | 496 |
| six-head small ResNet, SGD, MGDA-LGN | 160 | 96 | 205 | 537 |
| six-head small ResNet, SGD, SVD-PGA | 201 | 55 | 288 | 454 |
| six-head small ResNet, SGD, OSNMF-PGA | 160 | 96 | 184 | 558 |
| six-head small ResNet, SGD, UPGrad | 171 | 85 | 235 | 507 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.660 [0.647, 0.671] | 0.582 [0.567, 0.598] | 0.798 [0.778, 0.817] | 0.836 [0.822, 0.848] | 0.686 [0.673, 0.699] |
| six-head small ResNet, SGD, MGDA | 0.675 [0.659, 0.692] | 0.702 [0.681, 0.722] | 0.629 [0.601, 0.657] | 0.769 [0.756, 0.784] | 0.734 [0.719, 0.749] |
| six-head small ResNet, SGD, MGDA-GN | 0.668 [0.658, 0.678] | 0.617 [0.604, 0.630] | 0.759 [0.745, 0.776] | 0.819 [0.809, 0.829] | 0.704 [0.694, 0.714] |
| six-head small ResNet, SGD, MGDA-LN | 0.625 [0.611, 0.639] | 0.531 [0.512, 0.549] | 0.792 [0.770, 0.812] | 0.818 [0.803, 0.834] | 0.644 [0.628, 0.660] |
| six-head small ResNet, SGD, MGDA-LGN | 0.672 [0.659, 0.684] | 0.675 [0.658, 0.691] | 0.668 [0.645, 0.690] | 0.782 [0.770, 0.794] | 0.725 [0.712, 0.736] |
| six-head small ResNet, SGD, SVD-PGA | 0.646 [0.634, 0.658] | 0.567 [0.553, 0.581] | 0.787 [0.765, 0.806] | 0.824 [0.808, 0.839] | 0.672 [0.660, 0.683] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.663 [0.651, 0.675] | 0.592 [0.578, 0.606] | 0.789 [0.770, 0.809] | 0.832 [0.818, 0.846] | 0.692 [0.679, 0.704] |
| six-head small ResNet, SGD, UPGrad | 0.702 [0.690, 0.714] | 0.743 [0.730, 0.757] | 0.632 [0.609, 0.654] | 0.781 [0.770, 0.791] | 0.761 [0.751, 0.771] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 371 | 266 | 73 | 288 |
| six-head small ResNet, SGD, MGDA | 447 | 190 | 134 | 227 |
| six-head small ResNet, SGD, MGDA-GN | 393 | 244 | 87 | 274 |
| six-head small ResNet, SGD, MGDA-LN | 338 | 299 | 75 | 286 |
| six-head small ResNet, SGD, MGDA-LGN | 430 | 207 | 120 | 241 |
| six-head small ResNet, SGD, SVD-PGA | 361 | 276 | 77 | 284 |
| six-head small ResNet, SGD, OSNMF-PGA | 377 | 260 | 76 | 285 |
| six-head small ResNet, SGD, UPGrad | 473 | 164 | 133 | 228 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.561 [0.545, 0.578] | 0.333 [0.311, 0.356] | 0.818 [0.795, 0.838] | 0.673 [0.644, 0.702] | 0.446 [0.421, 0.471] |
| six-head small ResNet, SGD, MGDA | 0.606 [0.587, 0.624] | 0.573 [0.548, 0.601] | 0.642 [0.614, 0.670] | 0.643 [0.623, 0.664] | 0.606 [0.586, 0.628] |
| six-head small ResNet, SGD, MGDA-GN | 0.571 [0.557, 0.584] | 0.386 [0.366, 0.407] | 0.778 [0.761, 0.795] | 0.662 [0.642, 0.683] | 0.488 [0.468, 0.509] |
| six-head small ResNet, SGD, MGDA-LN | 0.552 [0.536, 0.570] | 0.326 [0.303, 0.351] | 0.807 [0.784, 0.827] | 0.655 [0.626, 0.685] | 0.435 [0.410, 0.461] |
| six-head small ResNet, SGD, MGDA-LGN | 0.582 [0.566, 0.598] | 0.492 [0.470, 0.515] | 0.682 [0.659, 0.705] | 0.635 [0.616, 0.656] | 0.555 [0.536, 0.574] |
| six-head small ResNet, SGD, SVD-PGA | 0.544 [0.531, 0.559] | 0.313 [0.293, 0.333] | 0.804 [0.781, 0.824] | 0.642 [0.615, 0.670] | 0.421 [0.400, 0.443] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.566 [0.549, 0.582] | 0.348 [0.326, 0.371] | 0.810 [0.790, 0.830] | 0.673 [0.644, 0.700] | 0.459 [0.434, 0.484] |
| six-head small ResNet, SGD, UPGrad | 0.618 [0.603, 0.632] | 0.591 [0.571, 0.611] | 0.648 [0.625, 0.670] | 0.654 [0.638, 0.669] | 0.621 [0.605, 0.636] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 132 | 264 | 64 | 288 |
| six-head small ResNet, SGD, MGDA | 227 | 169 | 126 | 226 |
| six-head small ResNet, SGD, MGDA-GN | 153 | 243 | 78 | 274 |
| six-head small ResNet, SGD, MGDA-LN | 129 | 267 | 68 | 284 |
| six-head small ResNet, SGD, MGDA-LGN | 195 | 201 | 112 | 240 |
| six-head small ResNet, SGD, SVD-PGA | 124 | 272 | 69 | 283 |
| six-head small ResNet, SGD, OSNMF-PGA | 138 | 258 | 67 | 285 |
| six-head small ResNet, SGD, UPGrad | 234 | 162 | 124 | 228 |
