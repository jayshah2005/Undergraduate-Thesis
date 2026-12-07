# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.891 [0.878, 0.904] |
| six-head CNN, SGD, MGDA | 0.872 [0.858, 0.885] |
| six-head CNN, SGD, MGDA-GN | 0.890 [0.874, 0.905] |
| six-head CNN, SGD, MGDA-LN | 0.877 [0.862, 0.892] |
| six-head CNN, SGD, MGDA-LGN | 0.893 [0.878, 0.907] |
| six-head CNN, SGD, SVD-PGA | 0.892 [0.877, 0.906] |
| six-head CNN, SGD, OSNMF-PGA | 0.882 [0.866, 0.897] |
| six-head CNN, SGD, UPGrad | 0.877 [0.862, 0.892] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.976 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.860 | 0.782 |
| six-head CNN, SGD, LS | Chardonnay | 0.948 | 0.979 |
| six-head CNN, SGD, LS | Vidal | 0.780 | 0.816 |
| six-head CNN, SGD, MGDA | Baco | 0.980 | 0.988 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.816 | 0.776 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.968 | 0.942 |
| six-head CNN, SGD, MGDA | Vidal | 0.724 | 0.780 |
| six-head CNN, SGD, MGDA-GN | Baco | 0.944 | 0.975 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0.812 | 0.857 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0.968 | 0.931 |
| six-head CNN, SGD, MGDA-GN | Vidal | 0.836 | 0.801 |
| six-head CNN, SGD, MGDA-LN | Baco | 0.940 | 0.996 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0.812 | 0.802 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0.960 | 0.938 |
| six-head CNN, SGD, MGDA-LN | Vidal | 0.796 | 0.780 |
| six-head CNN, SGD, MGDA-LGN | Baco | 1.000 | 0.976 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0.804 | 0.848 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0.972 | 0.920 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 0.796 | 0.819 |
| six-head CNN, SGD, SVD-PGA | Baco | 0.992 | 0.992 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0.800 | 0.830 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0.952 | 0.964 |
| six-head CNN, SGD, SVD-PGA | Vidal | 0.824 | 0.786 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 0.919 | 0.974 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0.832 | 0.856 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0.972 | 0.874 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 0.804 | 0.827 |
| six-head CNN, SGD, UPGrad | Baco | 0.944 | 0.996 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0.808 | 0.842 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0.912 | 0.950 |
| six-head CNN, SGD, UPGrad | Vidal | 0.844 | 0.746 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 242 | 4 | 1 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 215 | 4 | 31 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 237 | 12 |
| six-head CNN, SGD, LS | Vidal | 0 | 55 | 0 | 195 |
| six-head CNN, SGD, MGDA | Baco | 243 | 0 | 3 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 204 | 5 | 41 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 3 | 59 | 7 | 181 |
| six-head CNN, SGD, MGDA-GN | Baco | 234 | 0 | 13 | 1 |
| six-head CNN, SGD, MGDA-GN | Cab Franc | 0 | 203 | 4 | 43 |
| six-head CNN, SGD, MGDA-GN | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA-GN | Vidal | 6 | 34 | 1 | 209 |
| six-head CNN, SGD, MGDA-LN | Baco | 233 | 1 | 11 | 3 |
| six-head CNN, SGD, MGDA-LN | Cab Franc | 0 | 203 | 4 | 43 |
| six-head CNN, SGD, MGDA-LN | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, MGDA-LN | Vidal | 1 | 49 | 1 | 199 |
| six-head CNN, SGD, MGDA-LGN | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA-LGN | Cab Franc | 0 | 201 | 12 | 37 |
| six-head CNN, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA-LGN | Vidal | 6 | 36 | 9 | 199 |
| six-head CNN, SGD, SVD-PGA | Baco | 246 | 0 | 2 | 0 |
| six-head CNN, SGD, SVD-PGA | Cab Franc | 0 | 200 | 6 | 44 |
| six-head CNN, SGD, SVD-PGA | Chardonnay | 0 | 0 | 238 | 12 |
| six-head CNN, SGD, SVD-PGA | Vidal | 2 | 41 | 1 | 206 |
| six-head CNN, SGD, OSNMF-PGA | Baco | 228 | 0 | 19 | 1 |
| six-head CNN, SGD, OSNMF-PGA | Cab Franc | 0 | 208 | 8 | 34 |
| six-head CNN, SGD, OSNMF-PGA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, OSNMF-PGA | Vidal | 6 | 35 | 8 | 201 |
| six-head CNN, SGD, UPGrad | Baco | 234 | 0 | 11 | 3 |
| six-head CNN, SGD, UPGrad | Cab Franc | 0 | 202 | 1 | 47 |
| six-head CNN, SGD, UPGrad | Chardonnay | 0 | 0 | 228 | 22 |
| six-head CNN, SGD, UPGrad | Vidal | 1 | 38 | 0 | 211 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.610 [0.595, 0.626] | 0.706 [0.678, 0.733] | 0.560 [0.544, 0.578] | 0.453 [0.439, 0.468] | 0.552 [0.535, 0.570] |
| six-head CNN, SGD, MGDA | 0.568 [0.551, 0.586] | 0.722 [0.682, 0.761] | 0.489 [0.471, 0.509] | 0.422 [0.407, 0.437] | 0.533 [0.510, 0.554] |
| six-head CNN, SGD, MGDA-GN | 0.596 [0.578, 0.614] | 0.788 [0.753, 0.820] | 0.497 [0.477, 0.519] | 0.448 [0.432, 0.463] | 0.571 [0.551, 0.591] |
| six-head CNN, SGD, MGDA-LN | 0.607 [0.591, 0.623] | 0.761 [0.729, 0.792] | 0.527 [0.511, 0.544] | 0.454 [0.440, 0.468] | 0.569 [0.551, 0.587] |
| six-head CNN, SGD, MGDA-LGN | 0.570 [0.553, 0.586] | 0.835 [0.800, 0.867] | 0.432 [0.414, 0.450] | 0.432 [0.419, 0.445] | 0.570 [0.551, 0.587] |
| six-head CNN, SGD, SVD-PGA | 0.557 [0.541, 0.574] | 0.753 [0.725, 0.780] | 0.456 [0.438, 0.475] | 0.417 [0.405, 0.430] | 0.537 [0.520, 0.554] |
| six-head CNN, SGD, OSNMF-PGA | 0.592 [0.576, 0.608] | 0.694 [0.667, 0.722] | 0.540 [0.519, 0.560] | 0.438 [0.423, 0.453] | 0.537 [0.519, 0.555] |
| six-head CNN, SGD, UPGrad | 0.560 [0.547, 0.574] | 0.761 [0.733, 0.784] | 0.456 [0.442, 0.473] | 0.420 [0.409, 0.431] | 0.541 [0.527, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 75 | 217 | 276 |
| six-head CNN, SGD, MGDA | 184 | 71 | 252 | 241 |
| six-head CNN, SGD, MGDA-GN | 201 | 54 | 248 | 245 |
| six-head CNN, SGD, MGDA-LN | 194 | 61 | 233 | 260 |
| six-head CNN, SGD, MGDA-LGN | 213 | 42 | 280 | 213 |
| six-head CNN, SGD, SVD-PGA | 192 | 63 | 268 | 225 |
| six-head CNN, SGD, OSNMF-PGA | 177 | 78 | 227 | 266 |
| six-head CNN, SGD, UPGrad | 194 | 61 | 268 | 225 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.659 [0.647, 0.671] | 0.703 [0.672, 0.730] | 0.644 [0.631, 0.658] | 0.405 [0.392, 0.419] | 0.514 [0.496, 0.531] |
| six-head CNN, SGD, MGDA | 0.635 [0.620, 0.650] | 0.719 [0.680, 0.758] | 0.606 [0.592, 0.621] | 0.387 [0.371, 0.401] | 0.503 [0.482, 0.524] |
| six-head CNN, SGD, MGDA-GN | 0.688 [0.673, 0.702] | 0.785 [0.750, 0.817] | 0.655 [0.639, 0.670] | 0.440 [0.424, 0.455] | 0.564 [0.543, 0.583] |
| six-head CNN, SGD, MGDA-LN | 0.689 [0.676, 0.702] | 0.758 [0.727, 0.789] | 0.666 [0.652, 0.679] | 0.439 [0.424, 0.454] | 0.556 [0.537, 0.574] |
| six-head CNN, SGD, MGDA-LGN | 0.653 [0.638, 0.667] | 0.832 [0.801, 0.863] | 0.592 [0.575, 0.607] | 0.413 [0.399, 0.426] | 0.552 [0.534, 0.569] |
| six-head CNN, SGD, SVD-PGA | 0.650 [0.636, 0.664] | 0.750 [0.723, 0.781] | 0.616 [0.600, 0.632] | 0.403 [0.389, 0.416] | 0.524 [0.506, 0.541] |
| six-head CNN, SGD, OSNMF-PGA | 0.685 [0.672, 0.699] | 0.691 [0.664, 0.719] | 0.683 [0.667, 0.698] | 0.430 [0.414, 0.446] | 0.530 [0.511, 0.548] |
| six-head CNN, SGD, UPGrad | 0.616 [0.602, 0.630] | 0.758 [0.730, 0.781] | 0.567 [0.551, 0.585] | 0.377 [0.365, 0.389] | 0.503 [0.488, 0.519] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 76 | 264 | 478 |
| six-head CNN, SGD, MGDA | 184 | 72 | 292 | 450 |
| six-head CNN, SGD, MGDA-GN | 201 | 55 | 256 | 486 |
| six-head CNN, SGD, MGDA-LN | 194 | 62 | 248 | 494 |
| six-head CNN, SGD, MGDA-LGN | 213 | 43 | 303 | 439 |
| six-head CNN, SGD, SVD-PGA | 192 | 64 | 285 | 457 |
| six-head CNN, SGD, OSNMF-PGA | 177 | 79 | 235 | 507 |
| six-head CNN, SGD, UPGrad | 194 | 62 | 321 | 421 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.687 [0.677, 0.696] | 0.650 [0.639, 0.661] | 0.753 [0.734, 0.773] | 0.823 [0.812, 0.834] | 0.726 [0.718, 0.735] |
| six-head CNN, SGD, MGDA | 0.674 [0.662, 0.686] | 0.639 [0.623, 0.655] | 0.737 [0.717, 0.759] | 0.811 [0.799, 0.823] | 0.715 [0.703, 0.726] |
| six-head CNN, SGD, MGDA-GN | 0.662 [0.651, 0.673] | 0.593 [0.579, 0.608] | 0.784 [0.767, 0.801] | 0.829 [0.817, 0.840] | 0.692 [0.680, 0.703] |
| six-head CNN, SGD, MGDA-LN | 0.666 [0.652, 0.679] | 0.612 [0.595, 0.630] | 0.762 [0.737, 0.787] | 0.819 [0.803, 0.835] | 0.701 [0.687, 0.714] |
| six-head CNN, SGD, MGDA-LGN | 0.676 [0.663, 0.689] | 0.620 [0.604, 0.636] | 0.776 [0.753, 0.798] | 0.830 [0.816, 0.844] | 0.710 [0.697, 0.723] |
| six-head CNN, SGD, SVD-PGA | 0.666 [0.655, 0.678] | 0.642 [0.625, 0.658] | 0.709 [0.693, 0.726] | 0.796 [0.786, 0.805] | 0.711 [0.699, 0.722] |
| six-head CNN, SGD, OSNMF-PGA | 0.691 [0.682, 0.701] | 0.662 [0.651, 0.673] | 0.742 [0.726, 0.759] | 0.819 [0.810, 0.829] | 0.733 [0.724, 0.742] |
| six-head CNN, SGD, UPGrad | 0.679 [0.669, 0.688] | 0.628 [0.614, 0.641] | 0.770 [0.756, 0.784] | 0.828 [0.819, 0.837] | 0.714 [0.704, 0.724] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 414 | 223 | 89 | 272 |
| six-head CNN, SGD, MGDA | 407 | 230 | 95 | 266 |
| six-head CNN, SGD, MGDA-GN | 378 | 259 | 78 | 283 |
| six-head CNN, SGD, MGDA-LN | 390 | 247 | 86 | 275 |
| six-head CNN, SGD, MGDA-LGN | 395 | 242 | 81 | 280 |
| six-head CNN, SGD, SVD-PGA | 409 | 228 | 105 | 256 |
| six-head CNN, SGD, OSNMF-PGA | 422 | 215 | 93 | 268 |
| six-head CNN, SGD, UPGrad | 400 | 237 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.599 [0.588, 0.610] | 0.444 [0.432, 0.460] | 0.773 [0.756, 0.790] | 0.688 [0.669, 0.705] | 0.540 [0.527, 0.553] |
| six-head CNN, SGD, MGDA | 0.587 [0.571, 0.603] | 0.439 [0.417, 0.462] | 0.753 [0.730, 0.776] | 0.667 [0.644, 0.691] | 0.530 [0.509, 0.551] |
| six-head CNN, SGD, MGDA-GN | 0.572 [0.559, 0.586] | 0.371 [0.354, 0.391] | 0.798 [0.781, 0.815] | 0.674 [0.652, 0.697] | 0.479 [0.460, 0.498] |
| six-head CNN, SGD, MGDA-LN | 0.572 [0.555, 0.591] | 0.386 [0.361, 0.412] | 0.781 [0.756, 0.807] | 0.665 [0.635, 0.694] | 0.489 [0.464, 0.514] |
| six-head CNN, SGD, MGDA-LGN | 0.584 [0.567, 0.602] | 0.396 [0.371, 0.422] | 0.795 [0.773, 0.818] | 0.686 [0.659, 0.714] | 0.502 [0.477, 0.528] |
| six-head CNN, SGD, SVD-PGA | 0.580 [0.567, 0.594] | 0.455 [0.434, 0.475] | 0.722 [0.705, 0.736] | 0.647 [0.630, 0.663] | 0.534 [0.516, 0.552] |
| six-head CNN, SGD, OSNMF-PGA | 0.602 [0.591, 0.614] | 0.462 [0.447, 0.480] | 0.759 [0.741, 0.773] | 0.683 [0.667, 0.700] | 0.551 [0.536, 0.567] |
| six-head CNN, SGD, UPGrad | 0.602 [0.592, 0.611] | 0.437 [0.424, 0.449] | 0.787 [0.773, 0.801] | 0.698 [0.682, 0.713] | 0.537 [0.524, 0.549] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 220 | 80 | 272 |
| six-head CNN, SGD, MGDA | 174 | 222 | 87 | 265 |
| six-head CNN, SGD, MGDA-GN | 147 | 249 | 71 | 281 |
| six-head CNN, SGD, MGDA-LN | 153 | 243 | 77 | 275 |
| six-head CNN, SGD, MGDA-LGN | 157 | 239 | 72 | 280 |
| six-head CNN, SGD, SVD-PGA | 180 | 216 | 98 | 254 |
| six-head CNN, SGD, OSNMF-PGA | 183 | 213 | 85 | 267 |
| six-head CNN, SGD, UPGrad | 173 | 223 | 75 | 277 |
