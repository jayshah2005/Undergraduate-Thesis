# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.896 [0.883, 0.909] |
| six-head small ResNet, AdamW, MGDA | 0.786 [0.769, 0.803] |
| six-head small ResNet, AdamW, MGDA-GN | 0.793 [0.780, 0.805] |
| six-head small ResNet, AdamW, MGDA-LN | 0.802 [0.785, 0.820] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.834 [0.817, 0.850] |
| six-head small ResNet, AdamW, SVD-PGA | 0.793 [0.778, 0.808] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.831 [0.820, 0.842] |
| six-head small ResNet, AdamW, UPGrad | 0.870 [0.855, 0.885] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.786 | 1.000 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.872 | 0.920 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.980 | 0.984 |
| six-head small ResNet, AdamW, LS | Vidal | 0.944 | 0.744 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.790 | 0.985 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.808 | 0.616 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.800 | 0.943 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.744 | 0.718 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.782 | 0.995 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.888 | 0.589 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.792 | 0.888 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.708 | 0.872 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.875 | 0.828 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.804 | 0.905 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.952 | 0.796 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.576 | 0.670 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.907 | 0.792 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.844 | 0.824 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.896 | 0.941 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.688 | 0.782 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 1.000 | 0.732 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.860 | 0.674 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.748 | 0.964 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.564 | 0.966 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.810 | 0.976 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.956 | 0.619 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.800 | 0.985 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.756 | 0.931 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.935 | 1.000 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.832 | 0.803 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.912 | 0.987 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.800 | 0.725 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 195 | 3 | 2 | 48 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 218 | 2 | 30 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 2 | 245 | 3 |
| six-head small ResNet, AdamW, LS | Vidal | 0 | 14 | 0 | 236 |
| six-head small ResNet, AdamW, MGDA | Baco | 196 | 27 | 4 | 21 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 202 | 3 | 45 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 1 | 42 | 200 | 7 |
| six-head small ResNet, AdamW, MGDA | Vidal | 2 | 57 | 5 | 186 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 194 | 50 | 2 | 2 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 1 | 222 | 5 | 22 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 50 | 198 | 2 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0 | 55 | 18 | 177 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 217 | 0 | 7 | 24 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 1 | 201 | 10 | 38 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 1 | 2 | 238 | 9 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 43 | 19 | 44 | 144 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 225 | 0 | 13 | 10 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 4 | 211 | 1 | 34 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 9 | 13 | 224 | 4 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 46 | 32 | 0 | 172 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 248 | 0 | 0 | 0 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 32 | 215 | 0 | 3 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 18 | 43 | 187 | 2 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 41 | 61 | 7 | 141 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 201 | 41 | 0 | 6 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 1 | 239 | 2 | 8 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 2 | 48 | 200 | 0 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 2 | 58 | 1 | 189 |
| six-head small ResNet, AdamW, UPGrad | Baco | 232 | 0 | 1 | 15 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0 | 208 | 2 | 40 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 1 | 228 | 21 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0 | 50 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.595 [0.579, 0.611] | 0.761 [0.729, 0.788] | 0.509 [0.491, 0.527] | 0.445 [0.431, 0.459] | 0.562 [0.543, 0.580] |
| six-head small ResNet, AdamW, MGDA | 0.563 [0.544, 0.583] | 0.620 [0.580, 0.659] | 0.533 [0.511, 0.558] | 0.407 [0.388, 0.426] | 0.491 [0.466, 0.515] |
| six-head small ResNet, AdamW, MGDA-GN | 0.551 [0.537, 0.566] | 0.761 [0.737, 0.784] | 0.442 [0.424, 0.460] | 0.414 [0.403, 0.425] | 0.536 [0.522, 0.550] |
| six-head small ResNet, AdamW, MGDA-LN | 0.567 [0.549, 0.584] | 0.820 [0.792, 0.847] | 0.436 [0.414, 0.458] | 0.429 [0.416, 0.442] | 0.563 [0.547, 0.580] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.654 [0.638, 0.670] | 0.600 [0.576, 0.624] | 0.682 [0.659, 0.702] | 0.494 [0.475, 0.513] | 0.542 [0.523, 0.560] |
| six-head small ResNet, AdamW, SVD-PGA | 0.571 [0.556, 0.584] | 0.757 [0.729, 0.784] | 0.475 [0.456, 0.491] | 0.427 [0.414, 0.438] | 0.546 [0.530, 0.561] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.547 [0.529, 0.564] | 0.675 [0.647, 0.702] | 0.481 [0.458, 0.503] | 0.402 [0.387, 0.416] | 0.504 [0.486, 0.520] |
| six-head small ResNet, AdamW, UPGrad | 0.584 [0.571, 0.599] | 0.839 [0.820, 0.859] | 0.452 [0.434, 0.473] | 0.442 [0.432, 0.453] | 0.579 [0.568, 0.592] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 194 | 61 | 242 | 251 |
| six-head small ResNet, AdamW, MGDA | 158 | 97 | 230 | 263 |
| six-head small ResNet, AdamW, MGDA-GN | 194 | 61 | 275 | 218 |
| six-head small ResNet, AdamW, MGDA-LN | 209 | 46 | 278 | 215 |
| six-head small ResNet, AdamW, MGDA-LGN | 153 | 102 | 157 | 336 |
| six-head small ResNet, AdamW, SVD-PGA | 193 | 62 | 259 | 234 |
| six-head small ResNet, AdamW, OSNMF-PGA | 172 | 83 | 256 | 237 |
| six-head small ResNet, AdamW, UPGrad | 214 | 41 | 270 | 223 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.664 [0.649, 0.678] | 0.758 [0.727, 0.785] | 0.632 [0.615, 0.648] | 0.415 [0.400, 0.430] | 0.537 [0.518, 0.554] |
| six-head small ResNet, AdamW, MGDA | 0.598 [0.579, 0.615] | 0.617 [0.578, 0.656] | 0.592 [0.570, 0.612] | 0.343 [0.324, 0.361] | 0.441 [0.417, 0.464] |
| six-head small ResNet, AdamW, MGDA-GN | 0.649 [0.637, 0.661] | 0.758 [0.734, 0.781] | 0.612 [0.597, 0.627] | 0.402 [0.391, 0.414] | 0.526 [0.512, 0.540] |
| six-head small ResNet, AdamW, MGDA-LN | 0.631 [0.616, 0.646] | 0.820 [0.793, 0.844] | 0.566 [0.547, 0.584] | 0.395 [0.381, 0.408] | 0.533 [0.517, 0.549] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.736 [0.723, 0.748] | 0.598 [0.574, 0.621] | 0.784 [0.770, 0.799] | 0.489 [0.469, 0.508] | 0.538 [0.518, 0.556] |
| six-head small ResNet, AdamW, SVD-PGA | 0.583 [0.569, 0.596] | 0.754 [0.727, 0.777] | 0.524 [0.508, 0.540] | 0.353 [0.342, 0.364] | 0.481 [0.466, 0.496] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.592 [0.576, 0.608] | 0.672 [0.645, 0.695] | 0.565 [0.546, 0.585] | 0.347 [0.335, 0.361] | 0.458 [0.442, 0.474] |
| six-head small ResNet, AdamW, UPGrad | 0.667 [0.653, 0.680] | 0.836 [0.816, 0.855] | 0.609 [0.593, 0.625] | 0.425 [0.413, 0.436] | 0.563 [0.551, 0.576] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 194 | 62 | 273 | 469 |
| six-head small ResNet, AdamW, MGDA | 158 | 98 | 303 | 439 |
| six-head small ResNet, AdamW, MGDA-GN | 194 | 62 | 288 | 454 |
| six-head small ResNet, AdamW, MGDA-LN | 210 | 46 | 322 | 420 |
| six-head small ResNet, AdamW, MGDA-LGN | 153 | 103 | 160 | 582 |
| six-head small ResNet, AdamW, SVD-PGA | 193 | 63 | 353 | 389 |
| six-head small ResNet, AdamW, OSNMF-PGA | 172 | 84 | 323 | 419 |
| six-head small ResNet, AdamW, UPGrad | 214 | 42 | 290 | 452 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.655 [0.638, 0.672] | 0.651 [0.631, 0.670] | 0.662 [0.632, 0.693] | 0.773 [0.756, 0.790] | 0.707 [0.692, 0.722] |
| six-head small ResNet, AdamW, MGDA | 0.677 [0.663, 0.692] | 0.702 [0.684, 0.719] | 0.634 [0.607, 0.662] | 0.772 [0.759, 0.786] | 0.735 [0.722, 0.748] |
| six-head small ResNet, AdamW, MGDA-GN | 0.643 [0.630, 0.657] | 0.603 [0.586, 0.620] | 0.715 [0.690, 0.740] | 0.789 [0.775, 0.803] | 0.683 [0.670, 0.697] |
| six-head small ResNet, AdamW, MGDA-LN | 0.645 [0.627, 0.662] | 0.554 [0.532, 0.576] | 0.806 [0.778, 0.834] | 0.835 [0.814, 0.856] | 0.666 [0.647, 0.684] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.672 [0.656, 0.687] | 0.678 [0.658, 0.697] | 0.662 [0.640, 0.687] | 0.780 [0.767, 0.793] | 0.725 [0.710, 0.739] |
| six-head small ResNet, AdamW, SVD-PGA | 0.652 [0.633, 0.670] | 0.598 [0.576, 0.620] | 0.748 [0.720, 0.776] | 0.807 [0.788, 0.826] | 0.687 [0.668, 0.705] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.680 [0.663, 0.696] | 0.636 [0.615, 0.655] | 0.759 [0.731, 0.787] | 0.823 [0.805, 0.841] | 0.717 [0.701, 0.733] |
| six-head small ResNet, AdamW, UPGrad | 0.664 [0.651, 0.678] | 0.636 [0.619, 0.653] | 0.715 [0.693, 0.737] | 0.797 [0.784, 0.811] | 0.707 [0.694, 0.721] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 415 | 222 | 122 | 239 |
| six-head small ResNet, AdamW, MGDA | 447 | 190 | 132 | 229 |
| six-head small ResNet, AdamW, MGDA-GN | 384 | 253 | 103 | 258 |
| six-head small ResNet, AdamW, MGDA-LN | 353 | 284 | 70 | 291 |
| six-head small ResNet, AdamW, MGDA-LGN | 432 | 205 | 122 | 239 |
| six-head small ResNet, AdamW, SVD-PGA | 381 | 256 | 91 | 270 |
| six-head small ResNet, AdamW, OSNMF-PGA | 405 | 232 | 87 | 274 |
| six-head small ResNet, AdamW, UPGrad | 405 | 232 | 103 | 258 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.553 [0.531, 0.576] | 0.447 [0.417, 0.480] | 0.673 [0.642, 0.705] | 0.606 [0.578, 0.634] | 0.515 [0.486, 0.543] |
| six-head small ResNet, AdamW, MGDA | 0.584 [0.566, 0.603] | 0.525 [0.500, 0.551] | 0.651 [0.625, 0.679] | 0.628 [0.607, 0.649] | 0.572 [0.551, 0.594] |
| six-head small ResNet, AdamW, MGDA-GN | 0.543 [0.525, 0.560] | 0.374 [0.348, 0.399] | 0.733 [0.710, 0.756] | 0.612 [0.586, 0.638] | 0.464 [0.439, 0.488] |
| six-head small ResNet, AdamW, MGDA-LN | 0.556 [0.535, 0.578] | 0.318 [0.285, 0.348] | 0.824 [0.795, 0.852] | 0.670 [0.627, 0.714] | 0.432 [0.396, 0.464] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.583 [0.563, 0.603] | 0.497 [0.467, 0.528] | 0.679 [0.653, 0.705] | 0.635 [0.613, 0.658] | 0.558 [0.533, 0.583] |
| six-head small ResNet, AdamW, SVD-PGA | 0.575 [0.555, 0.595] | 0.409 [0.381, 0.437] | 0.761 [0.733, 0.790] | 0.659 [0.628, 0.690] | 0.505 [0.477, 0.531] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.594 [0.574, 0.614] | 0.434 [0.407, 0.462] | 0.773 [0.741, 0.801] | 0.683 [0.651, 0.714] | 0.531 [0.503, 0.558] |
| six-head small ResNet, AdamW, UPGrad | 0.571 [0.553, 0.588] | 0.429 [0.404, 0.455] | 0.730 [0.707, 0.753] | 0.642 [0.619, 0.667] | 0.514 [0.490, 0.538] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 177 | 219 | 115 | 237 |
| six-head small ResNet, AdamW, MGDA | 208 | 188 | 123 | 229 |
| six-head small ResNet, AdamW, MGDA-GN | 148 | 248 | 94 | 258 |
| six-head small ResNet, AdamW, MGDA-LN | 126 | 270 | 62 | 290 |
| six-head small ResNet, AdamW, MGDA-LGN | 197 | 199 | 113 | 239 |
| six-head small ResNet, AdamW, SVD-PGA | 162 | 234 | 84 | 268 |
| six-head small ResNet, AdamW, OSNMF-PGA | 172 | 224 | 80 | 272 |
| six-head small ResNet, AdamW, UPGrad | 170 | 226 | 95 | 257 |
