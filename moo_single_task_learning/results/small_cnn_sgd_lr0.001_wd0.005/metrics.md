# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.888 [0.874, 0.902] |
| six-head CNN, SGD, MGDA | 0.877 [0.864, 0.890] |
| six-head CNN, SGD, MGDA-GN | 0.889 [0.873, 0.904] |
| six-head CNN, SGD, MGDA-LN | 0.873 [0.857, 0.888] |
| six-head CNN, SGD, MGDA-LGN | 0.886 [0.870, 0.900] |
| six-head CNN, SGD, SVD-PGA | 0.860 [0.842, 0.877] |
| six-head CNN, SGD, OSNMF-PGA | 0.870 [0.853, 0.886] |
| six-head CNN, SGD, UPGrad | 0.883 [0.869, 0.898] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.931 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.896 | 0.812 |
| six-head CNN, SGD, LS | Chardonnay | 0.956 | 0.892 |
| six-head CNN, SGD, LS | Vidal | 0.768 | 0.861 |
| six-head CNN, SGD, MGDA | Baco | 0.996 | 0.988 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.744 | 0.798 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.949 |
| six-head CNN, SGD, MGDA | Vidal | 0.796 | 0.768 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.952 | 0.975 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.832 | 0.846 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.956 | 0.930 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.816 | 0.806 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.996 | 0.976 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.716 | 0.829 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.948 | 0.956 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.832 | 0.740 |
| six-head CNN, SGD, MGDA-LGN | Baco | 1.000 | 0.976 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.772 | 0.832 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.914 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.800 | 0.813 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.927 | 0.987 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.724 | 0.834 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.960 | 0.876 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.828 | 0.755 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.931 | 0.975 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.820 | 0.830 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.968 | 0.871 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.760 | 0.805 |
| six-head CNN, SGD, UPGrad | Baco | 0.972 | 1.000 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.800 | 0.837 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.916 | 0.979 |
| six-head CNN, SGD, UPGrad | Vidal | 0.844 | 0.743 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 231 | 0 | 16 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 224 | 4 | 22 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 3 | 239 | 8 |
| six-head CNN, SGD, LS | Vidal | 0 | 49 | 9 | 192 |
| six-head CNN, SGD, MGDA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 186 | 11 | 53 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 3 | 47 | 1 | 199 |
| six-head CNN, SGD, MGDA-GN | Baco | 236 | 0 | 11 | 1 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 208 | 5 | 37 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, MGDA-GN | Vidal | 6 | 38 | 2 | 204 |
| six-head CNN, SGD, MGDA-LN | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 179 | 9 | 62 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 2 | 237 | 11 |
| six-head CNN, SGD, MGDA-LN | Vidal | 6 | 35 | 1 | 208 |
| six-head CNN, SGD, MGDA-LGN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 193 | 18 | 39 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 6 | 39 | 5 | 200 |
| six-head CNN, SGD, SVD-PGA | Baco | 230 | 0 | 17 | 1 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 181 | 13 | 56 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, SVD-PGA | Vidal | 3 | 36 | 4 | 207 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 231 | 0 | 17 | 0 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 205 | 6 | 39 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 6 | 41 | 13 | 190 |
| six-head CNN, SGD, UPGrad | Baco | 241 | 0 | 4 | 3 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 200 | 1 | 49 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 229 | 21 |
| six-head CNN, SGD, UPGrad | Vidal | 0 | 39 | 0 | 211 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.610 [0.592, 0.627] | 0.698 [0.663, 0.733] | 0.564 [0.544, 0.584] | 0.453 [0.436, 0.470] | 0.549 [0.528, 0.570] |
| six-head CNN, SGD, MGDA | 0.557 [0.540, 0.575] | 0.671 [0.635, 0.710] | 0.499 [0.481, 0.517] | 0.409 [0.393, 0.425] | 0.508 [0.486, 0.530] |
| six-head CNN, SGD, MGDA-GN | 0.595 [0.576, 0.614] | 0.773 [0.737, 0.808] | 0.503 [0.483, 0.523] | 0.446 [0.430, 0.461] | 0.565 [0.545, 0.585] |
| six-head CNN, SGD, MGDA-LN | 0.560 [0.544, 0.576] | 0.784 [0.753, 0.816] | 0.444 [0.426, 0.462] | 0.422 [0.409, 0.435] | 0.549 [0.531, 0.566] |
| six-head CNN, SGD, MGDA-LGN | 0.574 [0.560, 0.587] | 0.867 [0.839, 0.890] | 0.422 [0.406, 0.438] | 0.437 [0.427, 0.447] | 0.581 [0.567, 0.594] |
| six-head CNN, SGD, SVD-PGA | 0.566 [0.549, 0.582] | 0.725 [0.698, 0.753] | 0.483 [0.465, 0.503] | 0.420 [0.407, 0.433] | 0.532 [0.515, 0.548] |
| six-head CNN, SGD, OSNMF-PGA | 0.595 [0.578, 0.612] | 0.694 [0.663, 0.725] | 0.544 [0.523, 0.564] | 0.440 [0.424, 0.456] | 0.539 [0.520, 0.559] |
| six-head CNN, SGD, UPGrad | 0.574 [0.557, 0.590] | 0.761 [0.741, 0.784] | 0.477 [0.456, 0.497] | 0.429 [0.417, 0.441] | 0.549 [0.535, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 77 | 215 | 278 |
| six-head CNN, SGD, MGDA | 171 | 84 | 247 | 246 |
| six-head CNN, SGD, MGDA-GN | 197 | 58 | 245 | 248 |
| six-head CNN, SGD, MGDA-LN | 200 | 55 | 274 | 219 |
| six-head CNN, SGD, MGDA-LGN | 221 | 34 | 285 | 208 |
| six-head CNN, SGD, SVD-PGA | 185 | 70 | 255 | 238 |
| six-head CNN, SGD, OSNMF-PGA | 177 | 78 | 225 | 268 |
| six-head CNN, SGD, UPGrad | 194 | 61 | 258 | 235 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.662 [0.648, 0.676] | 0.695 [0.660, 0.727] | 0.651 [0.636, 0.666] | 0.407 [0.391, 0.423] | 0.514 [0.493, 0.534] |
| six-head CNN, SGD, MGDA | 0.626 [0.612, 0.641] | 0.668 [0.633, 0.703] | 0.612 [0.597, 0.627] | 0.373 [0.357, 0.389] | 0.478 [0.458, 0.500] |
| six-head CNN, SGD, MGDA-GN | 0.687 [0.672, 0.702] | 0.770 [0.734, 0.805] | 0.659 [0.643, 0.675] | 0.438 [0.421, 0.454] | 0.558 [0.538, 0.578] |
| six-head CNN, SGD, MGDA-LN | 0.650 [0.636, 0.664] | 0.781 [0.746, 0.812] | 0.605 [0.589, 0.620] | 0.406 [0.391, 0.419] | 0.534 [0.515, 0.552] |
| six-head CNN, SGD, MGDA-LGN | 0.650 [0.638, 0.662] | 0.863 [0.836, 0.887] | 0.577 [0.563, 0.590] | 0.413 [0.402, 0.424] | 0.559 [0.545, 0.572] |
| six-head CNN, SGD, SVD-PGA | 0.664 [0.651, 0.678] | 0.723 [0.695, 0.750] | 0.644 [0.629, 0.659] | 0.412 [0.398, 0.426] | 0.525 [0.507, 0.542] |
| six-head CNN, SGD, OSNMF-PGA | 0.687 [0.673, 0.701] | 0.691 [0.660, 0.723] | 0.686 [0.670, 0.702] | 0.432 [0.416, 0.448] | 0.532 [0.512, 0.551] |
| six-head CNN, SGD, UPGrad | 0.662 [0.649, 0.675] | 0.758 [0.734, 0.781] | 0.629 [0.613, 0.646] | 0.414 [0.401, 0.427] | 0.535 [0.521, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 78 | 259 | 483 |
| six-head CNN, SGD, MGDA | 171 | 85 | 288 | 454 |
| six-head CNN, SGD, MGDA-GN | 197 | 59 | 253 | 489 |
| six-head CNN, SGD, MGDA-LN | 200 | 56 | 293 | 449 |
| six-head CNN, SGD, MGDA-LGN | 221 | 35 | 314 | 428 |
| six-head CNN, SGD, SVD-PGA | 185 | 71 | 264 | 478 |
| six-head CNN, SGD, OSNMF-PGA | 177 | 79 | 233 | 509 |
| six-head CNN, SGD, UPGrad | 194 | 62 | 275 | 467 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.684 [0.674, 0.694] | 0.664 [0.653, 0.675] | 0.720 [0.701, 0.740] | 0.807 [0.796, 0.818] | 0.729 [0.720, 0.738] |
| six-head CNN, SGD, MGDA | 0.674 [0.662, 0.686] | 0.622 [0.608, 0.636] | 0.767 [0.745, 0.789] | 0.825 [0.811, 0.839] | 0.709 [0.697, 0.721] |
| six-head CNN, SGD, MGDA-GN | 0.659 [0.647, 0.670] | 0.595 [0.579, 0.611] | 0.773 [0.756, 0.789] | 0.822 [0.811, 0.833] | 0.690 [0.678, 0.703] |
| six-head CNN, SGD, MGDA-LN | 0.659 [0.644, 0.674] | 0.601 [0.582, 0.619] | 0.762 [0.737, 0.787] | 0.817 [0.799, 0.834] | 0.693 [0.677, 0.707] |
| six-head CNN, SGD, MGDA-LGN | 0.687 [0.676, 0.698] | 0.658 [0.644, 0.670] | 0.740 [0.720, 0.762] | 0.817 [0.805, 0.830] | 0.729 [0.718, 0.739] |
| six-head CNN, SGD, SVD-PGA | 0.686 [0.676, 0.696] | 0.650 [0.637, 0.661] | 0.751 [0.734, 0.767] | 0.821 [0.811, 0.832] | 0.726 [0.716, 0.735] |
| six-head CNN, SGD, OSNMF-PGA | 0.691 [0.680, 0.702] | 0.664 [0.651, 0.678] | 0.740 [0.720, 0.756] | 0.818 [0.808, 0.829] | 0.733 [0.723, 0.743] |
| six-head CNN, SGD, UPGrad | 0.654 [0.644, 0.664] | 0.609 [0.595, 0.622] | 0.734 [0.720, 0.748] | 0.802 [0.792, 0.811] | 0.692 [0.682, 0.703] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 423 | 214 | 101 | 260 |
| six-head CNN, SGD, MGDA | 396 | 241 | 84 | 277 |
| six-head CNN, SGD, MGDA-GN | 379 | 258 | 82 | 279 |
| six-head CNN, SGD, MGDA-LN | 383 | 254 | 86 | 275 |
| six-head CNN, SGD, MGDA-LGN | 419 | 218 | 94 | 267 |
| six-head CNN, SGD, SVD-PGA | 414 | 223 | 90 | 271 |
| six-head CNN, SGD, OSNMF-PGA | 423 | 214 | 94 | 267 |
| six-head CNN, SGD, UPGrad | 388 | 249 | 96 | 265 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.595 [0.583, 0.607] | 0.467 [0.452, 0.485] | 0.739 [0.719, 0.759] | 0.668 [0.650, 0.687] | 0.550 [0.536, 0.565] |
| six-head CNN, SGD, MGDA | 0.584 [0.570, 0.599] | 0.407 [0.386, 0.427] | 0.784 [0.761, 0.804] | 0.679 [0.655, 0.704] | 0.509 [0.488, 0.528] |
| six-head CNN, SGD, MGDA-GN | 0.571 [0.557, 0.584] | 0.379 [0.359, 0.402] | 0.787 [0.770, 0.801] | 0.667 [0.645, 0.686] | 0.483 [0.463, 0.505] |
| six-head CNN, SGD, MGDA-LN | 0.563 [0.544, 0.582] | 0.369 [0.341, 0.396] | 0.781 [0.753, 0.807] | 0.655 [0.623, 0.686] | 0.472 [0.443, 0.501] |
| six-head CNN, SGD, MGDA-LGN | 0.596 [0.582, 0.611] | 0.455 [0.434, 0.477] | 0.756 [0.733, 0.778] | 0.677 [0.656, 0.698] | 0.544 [0.525, 0.563] |
| six-head CNN, SGD, SVD-PGA | 0.596 [0.584, 0.608] | 0.444 [0.427, 0.462] | 0.767 [0.750, 0.784] | 0.682 [0.664, 0.701] | 0.538 [0.522, 0.555] |
| six-head CNN, SGD, OSNMF-PGA | 0.602 [0.588, 0.615] | 0.462 [0.442, 0.482] | 0.759 [0.741, 0.776] | 0.683 [0.664, 0.702] | 0.551 [0.533, 0.569] |
| six-head CNN, SGD, UPGrad | 0.559 [0.547, 0.571] | 0.386 [0.369, 0.407] | 0.753 [0.739, 0.767] | 0.637 [0.619, 0.655] | 0.481 [0.463, 0.499] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 211 | 92 | 260 |
| six-head CNN, SGD, MGDA | 161 | 235 | 76 | 276 |
| six-head CNN, SGD, MGDA-GN | 150 | 246 | 75 | 277 |
| six-head CNN, SGD, MGDA-LN | 146 | 250 | 77 | 275 |
| six-head CNN, SGD, MGDA-LGN | 180 | 216 | 86 | 266 |
| six-head CNN, SGD, SVD-PGA | 176 | 220 | 82 | 270 |
| six-head CNN, SGD, OSNMF-PGA | 183 | 213 | 85 | 267 |
| six-head CNN, SGD, UPGrad | 153 | 243 | 87 | 265 |
