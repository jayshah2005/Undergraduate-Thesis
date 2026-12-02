# Six-head CNN (MOO): CNN, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, AdamW, LS | 0.876 [0.860, 0.890] |
| six-head CNN, AdamW, MGDA | 0.836 [0.820, 0.851] |
| six-head CNN, AdamW, MGDA-GN | 0.772 [0.753, 0.791] |
| six-head CNN, AdamW, MGDA-LN | 0.760 [0.740, 0.778] |
| six-head CNN, AdamW, MGDA-LGN | 0.799 [0.783, 0.813] |
| six-head CNN, AdamW, SVD-PGA | 0.670 [0.657, 0.683] |
| six-head CNN, AdamW, OSNMF-PGA | 0.840 [0.824, 0.856] |
| six-head CNN, AdamW, UPGrad | 0.863 [0.848, 0.878] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 0.980 | 0.980 |
| six-head CNN, AdamW, LS | Cab Franc | 0.888 | 0.723 |
| six-head CNN, AdamW, LS | Chardonnay | 0.944 | 0.996 |
| six-head CNN, AdamW, LS | Vidal | 0.692 | 0.840 |
| six-head CNN, AdamW, MGDA | Baco | 0.907 | 0.949 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0.864 | 0.720 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0.980 | 0.932 |
| six-head CNN, AdamW, MGDA | Vidal | 0.592 | 0.747 |
| six-head CNN, AdamW, MGDA-GN | Baco | 0.730 | 0.938 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 0.720 | 0.841 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0.972 | 0.628 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 0.664 | 0.814 |
| six-head CNN, AdamW, MGDA-LN | Baco | 0.851 | 0.725 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 0.608 | 0.859 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 0.964 | 0.837 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 0.616 | 0.636 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 0.915 | 0.785 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 0.664 | 0.851 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 0.980 | 0.754 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 0.636 | 0.841 |
| six-head CNN, AdamW, SVD-PGA | Baco | 0.641 | 0.783 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 0.728 | 0.609 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 0.956 | 0.610 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 0.356 | 0.856 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 0.923 | 0.920 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 0.840 | 0.737 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0.940 | 0.907 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 0.656 | 0.800 |
| six-head CNN, AdamW, UPGrad | Baco | 0.956 | 0.975 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 0.764 | 0.827 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0.960 | 0.916 |
| six-head CNN, AdamW, UPGrad | Vidal | 0.772 | 0.737 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | Baco | 243 | 1 | 1 | 3 |
| six-head CNN, AdamW, LS | Cab Franc | 0 | 222 | 0 | 28 |
| six-head CNN, AdamW, LS | Chardonnay | 1 | 11 | 236 | 2 |
| six-head CNN, AdamW, LS | Vidal | 4 | 73 | 0 | 173 |
| six-head CNN, AdamW, MGDA | Baco | 225 | 0 | 6 | 17 |
| six-head CNN, AdamW, MGDA | Cab Franc | 0 | 216 | 3 | 31 |
| six-head CNN, AdamW, MGDA | Chardonnay | 0 | 3 | 245 | 2 |
| six-head CNN, AdamW, MGDA | Vidal | 12 | 81 | 9 | 148 |
| six-head CNN, AdamW, MGDA-GN | Baco | 181 | 0 | 63 | 4 |
| six-head CNN, AdamW, MGDA-GN | Cab Franc | 1 | 180 | 38 | 31 |
| six-head CNN, AdamW, MGDA-GN | Chardonnay | 0 | 4 | 243 | 3 |
| six-head CNN, AdamW, MGDA-GN | Vidal | 11 | 30 | 43 | 166 |
| six-head CNN, AdamW, MGDA-LN | Baco | 211 | 0 | 1 | 36 |
| six-head CNN, AdamW, MGDA-LN | Cab Franc | 38 | 152 | 13 | 47 |
| six-head CNN, AdamW, MGDA-LN | Chardonnay | 2 | 2 | 241 | 5 |
| six-head CNN, AdamW, MGDA-LN | Vidal | 40 | 23 | 33 | 154 |
| six-head CNN, AdamW, MGDA-LGN | Baco | 227 | 6 | 13 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Cab Franc | 18 | 166 | 40 | 26 |
| six-head CNN, AdamW, MGDA-LGN | Chardonnay | 2 | 1 | 245 | 2 |
| six-head CNN, AdamW, MGDA-LGN | Vidal | 42 | 22 | 27 | 159 |
| six-head CNN, AdamW, SVD-PGA | Baco | 159 | 14 | 64 | 11 |
| six-head CNN, AdamW, SVD-PGA | Cab Franc | 17 | 182 | 48 | 3 |
| six-head CNN, AdamW, SVD-PGA | Chardonnay | 3 | 7 | 239 | 1 |
| six-head CNN, AdamW, SVD-PGA | Vidal | 24 | 96 | 41 | 89 |
| six-head CNN, AdamW, OSNMF-PGA | Baco | 229 | 1 | 14 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Cab Franc | 5 | 210 | 2 | 33 |
| six-head CNN, AdamW, OSNMF-PGA | Chardonnay | 0 | 11 | 235 | 4 |
| six-head CNN, AdamW, OSNMF-PGA | Vidal | 15 | 63 | 8 | 164 |
| six-head CNN, AdamW, UPGrad | Baco | 237 | 0 | 7 | 4 |
| six-head CNN, AdamW, UPGrad | Cab Franc | 1 | 191 | 2 | 56 |
| six-head CNN, AdamW, UPGrad | Chardonnay | 0 | 1 | 240 | 9 |
| six-head CNN, AdamW, UPGrad | Vidal | 5 | 39 | 13 | 193 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.571 [0.556, 0.586] | 0.682 [0.659, 0.706] | 0.513 [0.493, 0.533] | 0.420 [0.408, 0.433] | 0.520 [0.505, 0.535] |
| six-head CNN, AdamW, MGDA | 0.627 [0.618, 0.636] | 0.620 [0.596, 0.639] | 0.631 [0.621, 0.641] | 0.465 [0.454, 0.475] | 0.531 [0.516, 0.544] |
| six-head CNN, AdamW, MGDA-GN | 0.543 [0.531, 0.555] | 0.765 [0.745, 0.784] | 0.428 [0.416, 0.442] | 0.409 [0.400, 0.418] | 0.533 [0.521, 0.544] |
| six-head CNN, AdamW, MGDA-LN | 0.586 [0.569, 0.602] | 0.749 [0.718, 0.780] | 0.501 [0.481, 0.519] | 0.437 [0.423, 0.450] | 0.552 [0.534, 0.569] |
| six-head CNN, AdamW, MGDA-LGN | 0.553 [0.536, 0.571] | 0.718 [0.690, 0.745] | 0.469 [0.448, 0.489] | 0.411 [0.397, 0.425] | 0.523 [0.506, 0.540] |
| six-head CNN, AdamW, SVD-PGA | 0.614 [0.596, 0.631] | 0.576 [0.549, 0.600] | 0.633 [0.611, 0.653] | 0.448 [0.429, 0.467] | 0.504 [0.485, 0.524] |
| six-head CNN, AdamW, OSNMF-PGA | 0.628 [0.611, 0.646] | 0.686 [0.659, 0.718] | 0.598 [0.574, 0.621] | 0.469 [0.452, 0.487] | 0.557 [0.537, 0.578] |
| six-head CNN, AdamW, UPGrad | 0.640 [0.626, 0.655] | 0.780 [0.753, 0.808] | 0.568 [0.550, 0.586] | 0.483 [0.469, 0.496] | 0.597 [0.580, 0.613] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 174 | 81 | 240 | 253 |
| six-head CNN, AdamW, MGDA | 158 | 97 | 182 | 311 |
| six-head CNN, AdamW, MGDA-GN | 195 | 60 | 282 | 211 |
| six-head CNN, AdamW, MGDA-LN | 191 | 64 | 246 | 247 |
| six-head CNN, AdamW, MGDA-LGN | 183 | 72 | 262 | 231 |
| six-head CNN, AdamW, SVD-PGA | 147 | 108 | 181 | 312 |
| six-head CNN, AdamW, OSNMF-PGA | 175 | 80 | 198 | 295 |
| six-head CNN, AdamW, UPGrad | 199 | 56 | 213 | 280 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.643 [0.628, 0.658] | 0.680 [0.656, 0.699] | 0.631 [0.613, 0.650] | 0.388 [0.373, 0.403] | 0.494 [0.478, 0.509] |
| six-head CNN, AdamW, MGDA | 0.718 [0.710, 0.725] | 0.617 [0.594, 0.637] | 0.753 [0.745, 0.760] | 0.463 [0.452, 0.474] | 0.529 [0.514, 0.542] |
| six-head CNN, AdamW, MGDA-GN | 0.595 [0.584, 0.605] | 0.762 [0.742, 0.781] | 0.538 [0.526, 0.550] | 0.362 [0.353, 0.371] | 0.491 [0.479, 0.502] |
| six-head CNN, AdamW, MGDA-LN | 0.684 [0.672, 0.697] | 0.746 [0.715, 0.777] | 0.663 [0.650, 0.675] | 0.433 [0.420, 0.447] | 0.548 [0.530, 0.567] |
| six-head CNN, AdamW, MGDA-LGN | 0.614 [0.602, 0.626] | 0.715 [0.687, 0.742] | 0.580 [0.565, 0.593] | 0.370 [0.358, 0.382] | 0.487 [0.471, 0.503] |
| six-head CNN, AdamW, SVD-PGA | 0.702 [0.689, 0.715] | 0.574 [0.547, 0.598] | 0.747 [0.732, 0.761] | 0.439 [0.421, 0.458] | 0.497 [0.479, 0.516] |
| six-head CNN, AdamW, OSNMF-PGA | 0.718 [0.704, 0.733] | 0.684 [0.652, 0.715] | 0.730 [0.714, 0.747] | 0.467 [0.448, 0.486] | 0.555 [0.534, 0.575] |
| six-head CNN, AdamW, UPGrad | 0.718 [0.705, 0.731] | 0.777 [0.750, 0.805] | 0.698 [0.683, 0.713] | 0.470 [0.456, 0.486] | 0.586 [0.568, 0.603] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 174 | 82 | 274 | 468 |
| six-head CNN, AdamW, MGDA | 158 | 98 | 183 | 559 |
| six-head CNN, AdamW, MGDA-GN | 195 | 61 | 343 | 399 |
| six-head CNN, AdamW, MGDA-LN | 191 | 65 | 250 | 492 |
| six-head CNN, AdamW, MGDA-LGN | 183 | 73 | 312 | 430 |
| six-head CNN, AdamW, SVD-PGA | 147 | 109 | 188 | 554 |
| six-head CNN, AdamW, OSNMF-PGA | 175 | 81 | 200 | 542 |
| six-head CNN, AdamW, UPGrad | 199 | 57 | 224 | 518 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.656 [0.641, 0.671] | 0.592 [0.573, 0.611] | 0.770 [0.745, 0.795] | 0.820 [0.803, 0.837] | 0.687 [0.671, 0.703] |
| six-head CNN, AdamW, MGDA | 0.701 [0.688, 0.714] | 0.735 [0.717, 0.752] | 0.643 [0.623, 0.662] | 0.784 [0.773, 0.794] | 0.759 [0.746, 0.770] |
| six-head CNN, AdamW, MGDA-GN | 0.687 [0.671, 0.702] | 0.664 [0.645, 0.683] | 0.729 [0.704, 0.753] | 0.812 [0.797, 0.826] | 0.731 [0.715, 0.746] |
| six-head CNN, AdamW, MGDA-LN | 0.644 [0.630, 0.657] | 0.637 [0.620, 0.655] | 0.657 [0.637, 0.676] | 0.766 [0.754, 0.778] | 0.696 [0.683, 0.708] |
| six-head CNN, AdamW, MGDA-LGN | 0.683 [0.668, 0.698] | 0.684 [0.666, 0.702] | 0.681 [0.654, 0.709] | 0.791 [0.776, 0.806] | 0.734 [0.720, 0.748] |
| six-head CNN, AdamW, SVD-PGA | 0.701 [0.689, 0.713] | 0.681 [0.667, 0.695] | 0.737 [0.712, 0.762] | 0.820 [0.806, 0.834] | 0.744 [0.734, 0.755] |
| six-head CNN, AdamW, OSNMF-PGA | 0.637 [0.620, 0.654] | 0.562 [0.542, 0.581] | 0.770 [0.745, 0.798] | 0.812 [0.794, 0.831] | 0.664 [0.647, 0.681] |
| six-head CNN, AdamW, UPGrad | 0.674 [0.660, 0.689] | 0.658 [0.639, 0.675] | 0.704 [0.681, 0.726] | 0.797 [0.783, 0.811] | 0.721 [0.706, 0.734] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 377 | 260 | 83 | 278 |
| six-head CNN, AdamW, MGDA | 468 | 169 | 129 | 232 |
| six-head CNN, AdamW, MGDA-GN | 423 | 214 | 98 | 263 |
| six-head CNN, AdamW, MGDA-LN | 406 | 231 | 124 | 237 |
| six-head CNN, AdamW, MGDA-LGN | 436 | 201 | 115 | 246 |
| six-head CNN, AdamW, SVD-PGA | 434 | 203 | 95 | 266 |
| six-head CNN, AdamW, OSNMF-PGA | 358 | 279 | 83 | 278 |
| six-head CNN, AdamW, UPGrad | 419 | 218 | 107 | 254 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, AdamW, LS | 0.560 [0.540, 0.582] | 0.359 [0.328, 0.391] | 0.787 [0.761, 0.812] | 0.654 [0.620, 0.688] | 0.463 [0.432, 0.494] |
| six-head CNN, AdamW, MGDA | 0.623 [0.606, 0.639] | 0.593 [0.568, 0.619] | 0.656 [0.636, 0.676] | 0.660 [0.644, 0.676] | 0.625 [0.606, 0.644] |
| six-head CNN, AdamW, MGDA-GN | 0.618 [0.599, 0.636] | 0.505 [0.477, 0.533] | 0.744 [0.719, 0.770] | 0.690 [0.666, 0.713] | 0.583 [0.560, 0.606] |
| six-head CNN, AdamW, MGDA-LN | 0.543 [0.525, 0.560] | 0.427 [0.399, 0.455] | 0.673 [0.651, 0.693] | 0.595 [0.572, 0.618] | 0.497 [0.473, 0.520] |
| six-head CNN, AdamW, MGDA-LGN | 0.591 [0.571, 0.611] | 0.495 [0.467, 0.523] | 0.699 [0.670, 0.727] | 0.649 [0.624, 0.674] | 0.562 [0.537, 0.587] |
| six-head CNN, AdamW, SVD-PGA | 0.616 [0.600, 0.631] | 0.495 [0.475, 0.518] | 0.753 [0.727, 0.776] | 0.693 [0.670, 0.715] | 0.577 [0.559, 0.596] |
| six-head CNN, AdamW, OSNMF-PGA | 0.531 [0.511, 0.551] | 0.301 [0.270, 0.331] | 0.790 [0.761, 0.818] | 0.617 [0.578, 0.655] | 0.404 [0.371, 0.438] |
| six-head CNN, AdamW, UPGrad | 0.602 [0.584, 0.619] | 0.497 [0.475, 0.520] | 0.719 [0.696, 0.744] | 0.666 [0.644, 0.688] | 0.569 [0.548, 0.589] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, AdamW, LS | 142 | 254 | 75 | 277 |
| six-head CNN, AdamW, MGDA | 235 | 161 | 121 | 231 |
| six-head CNN, AdamW, MGDA-GN | 200 | 196 | 90 | 262 |
| six-head CNN, AdamW, MGDA-LN | 169 | 227 | 115 | 237 |
| six-head CNN, AdamW, MGDA-LGN | 196 | 200 | 106 | 246 |
| six-head CNN, AdamW, SVD-PGA | 196 | 200 | 87 | 265 |
| six-head CNN, AdamW, OSNMF-PGA | 119 | 277 | 74 | 278 |
| six-head CNN, AdamW, UPGrad | 197 | 199 | 99 | 253 |
