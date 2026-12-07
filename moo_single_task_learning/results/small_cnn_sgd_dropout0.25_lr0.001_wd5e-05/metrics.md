# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.877 [0.861, 0.892] |
| six-head CNN, SGD, MGDA | 0.862 [0.846, 0.877] |
| six-head CNN, SGD, MGDA-GN | 0.887 [0.871, 0.901] |
| six-head CNN, SGD, MGDA-LN | 0.882 [0.865, 0.898] |
| six-head CNN, SGD, MGDA-LGN | 0.870 [0.854, 0.885] |
| six-head CNN, SGD, SVD-PGA | 0.874 [0.858, 0.890] |
| six-head CNN, SGD, OSNMF-PGA | 0.863 [0.845, 0.879] |
| six-head CNN, SGD, UPGrad | 0.899 [0.887, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.944 | 0.996 |
| six-head CNN, SGD, LS | Cab Franc | 0.796 | 0.783 |
| six-head CNN, SGD, LS | Chardonnay | 0.944 | 0.987 |
| six-head CNN, SGD, LS | Vidal | 0.824 | 0.763 |
| six-head CNN, SGD, MGDA | Baco | 0.972 | 0.972 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.764 | 0.780 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.968 | 0.960 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.735 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.992 | 0.976 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.776 | 0.829 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.968 | 0.945 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.812 | 0.793 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.935 | 0.935 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.868 | 0.831 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.956 | 0.960 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.768 | 0.800 |
| six-head CNN, SGD, MGDA-LGN | Baco | 0.944 | 0.967 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.772 | 0.818 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.931 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.792 | 0.764 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.903 | 0.974 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.792 | 0.853 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.968 | 0.858 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.832 | 0.819 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.899 | 0.974 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.776 | 0.847 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.964 | 0.858 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.812 | 0.784 |
| six-head CNN, SGD, UPGrad | Baco | 0.964 | 0.988 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.872 | 0.816 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.968 | 0.949 |
| six-head CNN, SGD, UPGrad | Vidal | 0.792 | 0.846 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 234 | 1 | 0 | 13 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 199 | 2 | 49 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 12 | 236 | 2 |
| six-head CNN, SGD, LS | Vidal | 1 | 42 | 1 | 206 |
| six-head CNN, SGD, MGDA | Baco | 241 | 0 | 1 | 6 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 191 | 6 | 53 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 7 | 54 | 3 | 186 |
| six-head CNN, SGD, MGDA-GN | Baco | 246 | 0 | 2 | 0 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 194 | 11 | 45 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA-GN | Vidal | 6 | 40 | 1 | 203 |
| six-head CNN, SGD, MGDA-LN | Baco | 232 | 2 | 8 | 6 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 217 | 1 | 32 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 1 | 239 | 10 |
| six-head CNN, SGD, MGDA-LN | Vidal | 16 | 41 | 1 | 192 |
| six-head CNN, SGD, MGDA-LGN | Baco | 234 | 0 | 12 | 2 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 193 | 5 | 52 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 8 | 43 | 1 | 198 |
| six-head CNN, SGD, SVD-PGA | Baco | 224 | 0 | 24 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 198 | 14 | 38 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, SVD-PGA | Vidal | 6 | 34 | 2 | 208 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 223 | 0 | 23 | 2 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 194 | 11 | 45 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 6 | 35 | 6 | 203 |
| six-head CNN, SGD, UPGrad | Baco | 239 | 0 | 8 | 1 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 218 | 5 | 27 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, UPGrad | Vidal | 3 | 49 | 0 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.616 [0.600, 0.632] | 0.725 [0.694, 0.757] | 0.560 [0.542, 0.578] | 0.460 [0.445, 0.475] | 0.563 [0.543, 0.583] |
| six-head CNN, SGD, MGDA | 0.544 [0.523, 0.566] | 0.627 [0.588, 0.667] | 0.501 [0.479, 0.525] | 0.394 [0.375, 0.413] | 0.484 [0.459, 0.509] |
| six-head CNN, SGD, MGDA-GN | 0.579 [0.560, 0.596] | 0.812 [0.776, 0.847] | 0.458 [0.438, 0.479] | 0.437 [0.422, 0.450] | 0.568 [0.549, 0.586] |
| six-head CNN, SGD, MGDA-LN | 0.583 [0.564, 0.603] | 0.749 [0.710, 0.788] | 0.497 [0.475, 0.519] | 0.435 [0.419, 0.452] | 0.550 [0.528, 0.572] |
| six-head CNN, SGD, MGDA-LGN | 0.616 [0.596, 0.635] | 0.780 [0.741, 0.820] | 0.531 [0.507, 0.554] | 0.463 [0.445, 0.479] | 0.581 [0.558, 0.602] |
| six-head CNN, SGD, SVD-PGA | 0.567 [0.545, 0.588] | 0.753 [0.710, 0.796] | 0.471 [0.448, 0.495] | 0.424 [0.407, 0.441] | 0.542 [0.518, 0.566] |
| six-head CNN, SGD, OSNMF-PGA | 0.541 [0.525, 0.557] | 0.702 [0.667, 0.733] | 0.458 [0.442, 0.477] | 0.401 [0.387, 0.415] | 0.511 [0.491, 0.529] |
| six-head CNN, SGD, UPGrad | 0.595 [0.578, 0.612] | 0.753 [0.725, 0.784] | 0.513 [0.493, 0.533] | 0.444 [0.430, 0.459] | 0.559 [0.541, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 70 | 217 | 276 |
| six-head CNN, SGD, MGDA | 160 | 95 | 246 | 247 |
| six-head CNN, SGD, MGDA-GN | 207 | 48 | 267 | 226 |
| six-head CNN, SGD, MGDA-LN | 191 | 64 | 248 | 245 |
| six-head CNN, SGD, MGDA-LGN | 199 | 56 | 231 | 262 |
| six-head CNN, SGD, SVD-PGA | 192 | 63 | 261 | 232 |
| six-head CNN, SGD, OSNMF-PGA | 179 | 76 | 267 | 226 |
| six-head CNN, SGD, UPGrad | 192 | 63 | 240 | 253 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.708 [0.696, 0.721] | 0.723 [0.691, 0.754] | 0.704 [0.691, 0.717] | 0.457 [0.442, 0.473] | 0.560 [0.541, 0.580] |
| six-head CNN, SGD, MGDA | 0.621 [0.604, 0.638] | 0.625 [0.586, 0.664] | 0.620 [0.601, 0.637] | 0.362 [0.343, 0.381] | 0.458 [0.434, 0.483] |
| six-head CNN, SGD, MGDA-GN | 0.676 [0.662, 0.691] | 0.809 [0.773, 0.844] | 0.631 [0.615, 0.646] | 0.430 [0.416, 0.445] | 0.562 [0.542, 0.581] |
| six-head CNN, SGD, MGDA-LN | 0.682 [0.666, 0.697] | 0.746 [0.707, 0.785] | 0.660 [0.644, 0.675] | 0.431 [0.414, 0.448] | 0.546 [0.523, 0.568] |
| six-head CNN, SGD, MGDA-LGN | 0.703 [0.686, 0.719] | 0.777 [0.738, 0.816] | 0.678 [0.660, 0.695] | 0.454 [0.435, 0.473] | 0.573 [0.549, 0.596] |
| six-head CNN, SGD, SVD-PGA | 0.660 [0.643, 0.677] | 0.750 [0.707, 0.789] | 0.629 [0.611, 0.647] | 0.411 [0.394, 0.429] | 0.531 [0.507, 0.554] |
| six-head CNN, SGD, OSNMF-PGA | 0.610 [0.597, 0.624] | 0.699 [0.664, 0.734] | 0.580 [0.566, 0.593] | 0.365 [0.351, 0.378] | 0.479 [0.460, 0.498] |
| six-head CNN, SGD, UPGrad | 0.694 [0.682, 0.707] | 0.750 [0.723, 0.781] | 0.675 [0.662, 0.689] | 0.443 [0.429, 0.458] | 0.557 [0.540, 0.576] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 71 | 220 | 522 |
| six-head CNN, SGD, MGDA | 160 | 96 | 282 | 460 |
| six-head CNN, SGD, MGDA-GN | 207 | 49 | 274 | 468 |
| six-head CNN, SGD, MGDA-LN | 191 | 65 | 252 | 490 |
| six-head CNN, SGD, MGDA-LGN | 199 | 57 | 239 | 503 |
| six-head CNN, SGD, SVD-PGA | 192 | 64 | 275 | 467 |
| six-head CNN, SGD, OSNMF-PGA | 179 | 77 | 312 | 430 |
| six-head CNN, SGD, UPGrad | 192 | 64 | 241 | 501 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.681 [0.671, 0.689] | 0.647 [0.634, 0.658] | 0.742 [0.729, 0.756] | 0.816 [0.807, 0.824] | 0.722 [0.712, 0.730] |
| six-head CNN, SGD, MGDA | 0.651 [0.636, 0.666] | 0.573 [0.553, 0.592] | 0.789 [0.767, 0.812] | 0.828 [0.813, 0.844] | 0.677 [0.660, 0.693] |
| six-head CNN, SGD, MGDA-GN | 0.655 [0.644, 0.666] | 0.579 [0.564, 0.595] | 0.789 [0.778, 0.801] | 0.829 [0.820, 0.838] | 0.682 [0.670, 0.694] |
| six-head CNN, SGD, MGDA-LN | 0.665 [0.649, 0.681] | 0.620 [0.601, 0.639] | 0.745 [0.720, 0.770] | 0.811 [0.795, 0.827] | 0.703 [0.687, 0.718] |
| six-head CNN, SGD, MGDA-LGN | 0.679 [0.668, 0.690] | 0.628 [0.614, 0.642] | 0.770 [0.753, 0.787] | 0.828 [0.817, 0.839] | 0.714 [0.703, 0.725] |
| six-head CNN, SGD, SVD-PGA | 0.658 [0.646, 0.670] | 0.611 [0.595, 0.626] | 0.742 [0.723, 0.762] | 0.807 [0.795, 0.819] | 0.695 [0.683, 0.707] |
| six-head CNN, SGD, OSNMF-PGA | 0.651 [0.638, 0.664] | 0.606 [0.589, 0.623] | 0.731 [0.709, 0.753] | 0.799 [0.786, 0.813] | 0.689 [0.675, 0.704] |
| six-head CNN, SGD, UPGrad | 0.672 [0.660, 0.683] | 0.645 [0.631, 0.659] | 0.720 [0.701, 0.740] | 0.803 [0.790, 0.815] | 0.715 [0.704, 0.726] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 412 | 225 | 93 | 268 |
| six-head CNN, SGD, MGDA | 365 | 272 | 76 | 285 |
| six-head CNN, SGD, MGDA-GN | 369 | 268 | 76 | 285 |
| six-head CNN, SGD, MGDA-LN | 395 | 242 | 92 | 269 |
| six-head CNN, SGD, MGDA-LGN | 400 | 237 | 83 | 278 |
| six-head CNN, SGD, SVD-PGA | 389 | 248 | 93 | 268 |
| six-head CNN, SGD, OSNMF-PGA | 386 | 251 | 97 | 264 |
| six-head CNN, SGD, UPGrad | 411 | 226 | 101 | 260 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.592 [0.582, 0.603] | 0.444 [0.429, 0.462] | 0.759 [0.741, 0.773] | 0.674 [0.658, 0.689] | 0.536 [0.521, 0.551] |
| six-head CNN, SGD, MGDA | 0.563 [0.544, 0.580] | 0.348 [0.321, 0.376] | 0.804 [0.781, 0.827] | 0.667 [0.636, 0.697] | 0.458 [0.428, 0.484] |
| six-head CNN, SGD, MGDA-GN | 0.571 [0.560, 0.582] | 0.364 [0.346, 0.381] | 0.804 [0.790, 0.815] | 0.676 [0.657, 0.693] | 0.473 [0.454, 0.491] |
| six-head CNN, SGD, MGDA-LN | 0.580 [0.561, 0.600] | 0.419 [0.394, 0.447] | 0.761 [0.733, 0.787] | 0.664 [0.635, 0.692] | 0.514 [0.489, 0.540] |
| six-head CNN, SGD, MGDA-LGN | 0.586 [0.571, 0.599] | 0.404 [0.381, 0.427] | 0.790 [0.773, 0.807] | 0.684 [0.662, 0.704] | 0.508 [0.486, 0.529] |
| six-head CNN, SGD, SVD-PGA | 0.568 [0.553, 0.582] | 0.399 [0.379, 0.419] | 0.759 [0.741, 0.776] | 0.650 [0.628, 0.671] | 0.495 [0.475, 0.515] |
| six-head CNN, SGD, OSNMF-PGA | 0.568 [0.552, 0.584] | 0.409 [0.386, 0.432] | 0.747 [0.724, 0.770] | 0.645 [0.622, 0.669] | 0.501 [0.480, 0.523] |
| six-head CNN, SGD, UPGrad | 0.578 [0.563, 0.592] | 0.434 [0.412, 0.457] | 0.739 [0.719, 0.759] | 0.652 [0.631, 0.672] | 0.521 [0.501, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 220 | 85 | 267 |
| six-head CNN, SGD, MGDA | 138 | 258 | 69 | 283 |
| six-head CNN, SGD, MGDA-GN | 144 | 252 | 69 | 283 |
| six-head CNN, SGD, MGDA-LN | 166 | 230 | 84 | 268 |
| six-head CNN, SGD, MGDA-LGN | 160 | 236 | 74 | 278 |
| six-head CNN, SGD, SVD-PGA | 158 | 238 | 85 | 267 |
| six-head CNN, SGD, OSNMF-PGA | 162 | 234 | 89 | 263 |
| six-head CNN, SGD, UPGrad | 172 | 224 | 92 | 260 |
