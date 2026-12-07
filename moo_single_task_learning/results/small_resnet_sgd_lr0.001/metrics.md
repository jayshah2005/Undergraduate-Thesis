# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.914 [0.903, 0.924] |
| six-head small ResNet, SGD, MGDA | 0.880 [0.865, 0.893] |
| six-head small ResNet, SGD, MGDA-GN | 0.863 [0.847, 0.877] |
| six-head small ResNet, SGD, MGDA-LN | 0.858 [0.843, 0.872] |
| six-head small ResNet, SGD, MGDA-LGN | 0.881 [0.868, 0.894] |
| six-head small ResNet, SGD, SVD-PGA | 0.874 [0.859, 0.888] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.887 [0.874, 0.899] |
| six-head small ResNet, SGD, UPGrad | 0.888 [0.877, 0.899] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.976 | 0.988 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.980 | 0.785 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.936 | 0.963 |
| six-head small ResNet, SGD, LS | Vidal | 0.764 | 0.965 |
| six-head small ResNet, SGD, MGDA | Baco | 0.988 | 0.972 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.828 | 0.793 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.932 | 0.967 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.772 | 0.791 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.919 | 0.958 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.804 | 0.798 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.972 | 0.914 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.756 | 0.781 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.931 | 0.987 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.840 | 0.727 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.860 | 0.977 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.800 | 0.784 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.972 | 0.992 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.808 | 0.780 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.931 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.772 | 0.821 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.984 | 0.972 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.812 | 0.769 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.968 | 0.980 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.732 | 0.775 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.984 | 0.968 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.804 | 0.814 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.972 | 0.972 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.791 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.996 | 0.957 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.832 | 0.839 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.936 | 0.971 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.788 | 0.785 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 242 | 2 | 3 | 1 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 245 | 0 | 5 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 15 | 234 | 1 |
| six-head small ResNet, SGD, LS | Vidal | 3 | 50 | 6 | 191 |
| six-head small ResNet, SGD, MGDA | Baco | 245 | 0 | 2 | 1 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 207 | 3 | 40 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 7 | 233 | 10 |
| six-head small ResNet, SGD, MGDA | Vidal | 7 | 47 | 3 | 193 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 228 | 0 | 16 | 4 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 201 | 6 | 43 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 1 | 243 | 6 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 10 | 50 | 1 | 189 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 231 | 1 | 5 | 11 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 210 | 0 | 40 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 31 | 215 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 3 | 47 | 0 | 200 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 241 | 0 | 6 | 1 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 202 | 12 | 36 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 1 | 1 | 243 | 5 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 1 | 56 | 0 | 193 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 203 | 4 | 43 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 7 | 60 | 0 | 183 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 201 | 6 | 43 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 243 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 45 | 0 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 208 | 5 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 234 | 16 |
| six-head small ResNet, SGD, UPGrad | Vidal | 11 | 40 | 2 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.611 [0.598, 0.624] | 0.667 [0.647, 0.686] | 0.582 [0.566, 0.600] | 0.452 [0.439, 0.465] | 0.539 [0.525, 0.552] |
| six-head small ResNet, SGD, MGDA | 0.583 [0.560, 0.606] | 0.596 [0.549, 0.643] | 0.576 [0.550, 0.600] | 0.421 [0.396, 0.444] | 0.494 [0.463, 0.524] |
| six-head small ResNet, SGD, MGDA-GN | 0.541 [0.521, 0.560] | 0.733 [0.698, 0.769] | 0.442 [0.418, 0.465] | 0.405 [0.389, 0.419] | 0.522 [0.501, 0.542] |
| six-head small ResNet, SGD, MGDA-LN | 0.608 [0.591, 0.626] | 0.643 [0.608, 0.678] | 0.590 [0.570, 0.613] | 0.448 [0.430, 0.466] | 0.528 [0.506, 0.550] |
| six-head small ResNet, SGD, MGDA-LGN | 0.559 [0.535, 0.580] | 0.671 [0.631, 0.710] | 0.501 [0.473, 0.527] | 0.410 [0.390, 0.429] | 0.509 [0.484, 0.532] |
| six-head small ResNet, SGD, SVD-PGA | 0.549 [0.529, 0.568] | 0.733 [0.694, 0.773] | 0.454 [0.430, 0.477] | 0.410 [0.394, 0.426] | 0.526 [0.504, 0.547] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.533 [0.515, 0.552] | 0.722 [0.682, 0.757] | 0.436 [0.414, 0.458] | 0.398 [0.383, 0.413] | 0.513 [0.492, 0.534] |
| six-head small ResNet, SGD, UPGrad | 0.582 [0.568, 0.596] | 0.737 [0.714, 0.757] | 0.501 [0.483, 0.521] | 0.433 [0.422, 0.445] | 0.546 [0.532, 0.558] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 170 | 85 | 206 | 287 |
| six-head small ResNet, SGD, MGDA | 152 | 103 | 209 | 284 |
| six-head small ResNet, SGD, MGDA-GN | 187 | 68 | 275 | 218 |
| six-head small ResNet, SGD, MGDA-LN | 164 | 91 | 202 | 291 |
| six-head small ResNet, SGD, MGDA-LGN | 171 | 84 | 246 | 247 |
| six-head small ResNet, SGD, SVD-PGA | 187 | 68 | 269 | 224 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 71 | 278 | 215 |
| six-head small ResNet, SGD, UPGrad | 188 | 67 | 246 | 247 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.665 [0.653, 0.677] | 0.664 [0.641, 0.684] | 0.666 [0.651, 0.681] | 0.407 [0.394, 0.419] | 0.504 [0.490, 0.519] |
| six-head small ResNet, SGD, MGDA | 0.662 [0.641, 0.680] | 0.594 [0.547, 0.641] | 0.686 [0.666, 0.705] | 0.395 [0.369, 0.419] | 0.474 [0.442, 0.504] |
| six-head small ResNet, SGD, MGDA-GN | 0.614 [0.598, 0.630] | 0.730 [0.699, 0.766] | 0.574 [0.555, 0.593] | 0.372 [0.357, 0.387] | 0.493 [0.473, 0.512] |
| six-head small ResNet, SGD, MGDA-LN | 0.686 [0.671, 0.701] | 0.641 [0.605, 0.672] | 0.702 [0.685, 0.720] | 0.426 [0.407, 0.445] | 0.512 [0.488, 0.534] |
| six-head small ResNet, SGD, MGDA-LGN | 0.593 [0.575, 0.612] | 0.668 [0.633, 0.703] | 0.567 [0.547, 0.589] | 0.348 [0.331, 0.365] | 0.457 [0.435, 0.479] |
| six-head small ResNet, SGD, SVD-PGA | 0.624 [0.608, 0.640] | 0.730 [0.695, 0.770] | 0.588 [0.569, 0.606] | 0.379 [0.364, 0.395] | 0.499 [0.479, 0.520] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.609 [0.593, 0.625] | 0.719 [0.684, 0.754] | 0.571 [0.553, 0.589] | 0.367 [0.351, 0.382] | 0.485 [0.465, 0.505] |
| six-head small ResNet, SGD, UPGrad | 0.682 [0.671, 0.693] | 0.734 [0.711, 0.754] | 0.664 [0.651, 0.678] | 0.430 [0.418, 0.443] | 0.543 [0.529, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 170 | 86 | 248 | 494 |
| six-head small ResNet, SGD, MGDA | 152 | 104 | 233 | 509 |
| six-head small ResNet, SGD, MGDA-GN | 187 | 69 | 316 | 426 |
| six-head small ResNet, SGD, MGDA-LN | 164 | 92 | 221 | 521 |
| six-head small ResNet, SGD, MGDA-LGN | 171 | 85 | 321 | 421 |
| six-head small ResNet, SGD, SVD-PGA | 187 | 69 | 306 | 436 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 72 | 318 | 424 |
| six-head small ResNet, SGD, UPGrad | 188 | 68 | 249 | 493 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.650 [0.637, 0.663] | 0.598 [0.581, 0.614] | 0.742 [0.723, 0.762] | 0.804 [0.790, 0.817] | 0.686 [0.672, 0.699] |
| six-head small ResNet, SGD, MGDA | 0.657 [0.639, 0.674] | 0.637 [0.614, 0.659] | 0.693 [0.665, 0.720] | 0.785 [0.770, 0.802] | 0.704 [0.687, 0.720] |
| six-head small ResNet, SGD, MGDA-GN | 0.664 [0.650, 0.677] | 0.695 [0.680, 0.710] | 0.609 [0.584, 0.634] | 0.759 [0.747, 0.771] | 0.726 [0.714, 0.736] |
| six-head small ResNet, SGD, MGDA-LN | 0.659 [0.644, 0.674] | 0.662 [0.645, 0.681] | 0.654 [0.629, 0.681] | 0.771 [0.758, 0.786] | 0.713 [0.699, 0.727] |
| six-head small ResNet, SGD, MGDA-LGN | 0.681 [0.667, 0.694] | 0.656 [0.637, 0.672] | 0.726 [0.704, 0.745] | 0.809 [0.796, 0.821] | 0.724 [0.711, 0.737] |
| six-head small ResNet, SGD, SVD-PGA | 0.676 [0.661, 0.691] | 0.669 [0.648, 0.688] | 0.690 [0.668, 0.712] | 0.792 [0.779, 0.805] | 0.725 [0.710, 0.739] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.669 [0.654, 0.683] | 0.705 [0.688, 0.721] | 0.607 [0.582, 0.632] | 0.760 [0.747, 0.772] | 0.731 [0.718, 0.743] |
| six-head small ResNet, SGD, UPGrad | 0.673 [0.661, 0.684] | 0.608 [0.595, 0.620] | 0.789 [0.770, 0.809] | 0.836 [0.823, 0.849] | 0.704 [0.692, 0.714] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 381 | 256 | 93 | 268 |
| six-head small ResNet, SGD, MGDA | 406 | 231 | 111 | 250 |
| six-head small ResNet, SGD, MGDA-GN | 443 | 194 | 141 | 220 |
| six-head small ResNet, SGD, MGDA-LN | 422 | 215 | 125 | 236 |
| six-head small ResNet, SGD, MGDA-LGN | 418 | 219 | 99 | 262 |
| six-head small ResNet, SGD, SVD-PGA | 426 | 211 | 112 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 449 | 188 | 142 | 219 |
| six-head small ResNet, SGD, UPGrad | 387 | 250 | 76 | 285 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.547 [0.529, 0.564] | 0.356 [0.331, 0.381] | 0.761 [0.741, 0.784] | 0.627 [0.600, 0.654] | 0.454 [0.428, 0.479] |
| six-head small ResNet, SGD, MGDA | 0.590 [0.571, 0.610] | 0.487 [0.462, 0.515] | 0.705 [0.676, 0.733] | 0.650 [0.626, 0.676] | 0.557 [0.535, 0.581] |
| six-head small ResNet, SGD, MGDA-GN | 0.570 [0.553, 0.586] | 0.520 [0.497, 0.540] | 0.625 [0.599, 0.651] | 0.609 [0.592, 0.628] | 0.561 [0.542, 0.579] |
| six-head small ResNet, SGD, MGDA-LN | 0.557 [0.537, 0.579] | 0.460 [0.432, 0.490] | 0.668 [0.642, 0.693] | 0.609 [0.584, 0.634] | 0.524 [0.499, 0.550] |
| six-head small ResNet, SGD, MGDA-LGN | 0.594 [0.578, 0.610] | 0.465 [0.439, 0.487] | 0.739 [0.716, 0.759] | 0.667 [0.645, 0.688] | 0.548 [0.525, 0.569] |
| six-head small ResNet, SGD, SVD-PGA | 0.590 [0.571, 0.608] | 0.487 [0.460, 0.515] | 0.705 [0.682, 0.727] | 0.650 [0.628, 0.672] | 0.557 [0.533, 0.580] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.579 [0.561, 0.596] | 0.543 [0.520, 0.566] | 0.619 [0.594, 0.645] | 0.616 [0.598, 0.634] | 0.577 [0.558, 0.596] |
| six-head small ResNet, SGD, UPGrad | 0.576 [0.560, 0.590] | 0.369 [0.346, 0.389] | 0.810 [0.787, 0.830] | 0.685 [0.658, 0.711] | 0.479 [0.456, 0.501] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 141 | 255 | 84 | 268 |
| six-head small ResNet, SGD, MGDA | 193 | 203 | 104 | 248 |
| six-head small ResNet, SGD, MGDA-GN | 206 | 190 | 132 | 220 |
| six-head small ResNet, SGD, MGDA-LN | 182 | 214 | 117 | 235 |
| six-head small ResNet, SGD, MGDA-LGN | 184 | 212 | 92 | 260 |
| six-head small ResNet, SGD, SVD-PGA | 193 | 203 | 104 | 248 |
| six-head small ResNet, SGD, OSNMF-PGA | 215 | 181 | 134 | 218 |
| six-head small ResNet, SGD, UPGrad | 146 | 250 | 67 | 285 |
