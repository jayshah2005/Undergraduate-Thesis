# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.869 [0.856, 0.881] |
| six-head small ResNet, AdamW, MGDA | 0.793 [0.775, 0.811] |
| six-head small ResNet, AdamW, MGDA-GN | 0.741 [0.726, 0.756] |
| six-head small ResNet, AdamW, MGDA-LN | 0.824 [0.808, 0.839] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.868 [0.851, 0.884] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.956 | 0.960 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.828 | 0.859 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.876 | 0.961 |
| six-head small ResNet, AdamW, LS | Vidal | 0.816 | 0.723 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.883 | 0.995 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.772 | 0.652 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.828 | 0.967 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.688 | 0.642 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.726 | 0.845 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.796 | 0.587 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.812 | 0.781 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.632 | 0.849 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.879 | 0.912 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.788 | 0.735 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.860 | 0.896 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.768 | 0.765 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.980 | 0.931 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.856 | 0.796 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.884 | 0.953 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.752 | 0.797 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 237 | 0 | 7 | 4 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 207 | 0 | 43 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 0 | 219 | 31 |
| six-head small ResNet, AdamW, LS | Vidal | 10 | 34 | 2 | 204 |
| six-head small ResNet, AdamW, MGDA | Baco | 219 | 3 | 5 | 21 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 193 | 0 | 57 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 25 | 207 | 18 |
| six-head small ResNet, AdamW, MGDA | Vidal | 1 | 75 | 2 | 172 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 180 | 50 | 7 | 11 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 24 | 199 | 11 | 16 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 3 | 43 | 203 | 1 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 6 | 47 | 39 | 158 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 218 | 0 | 16 | 14 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 7 | 197 | 3 | 43 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 4 | 29 | 215 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 10 | 42 | 6 | 192 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 243 | 0 | 0 | 5 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 214 | 4 | 32 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 18 | 221 | 11 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 18 | 37 | 7 | 188 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.586 [0.572, 0.599] | 0.639 [0.608, 0.671] | 0.558 [0.544, 0.572] | 0.428 [0.414, 0.442] | 0.513 [0.494, 0.531] |
| six-head small ResNet, AdamW, MGDA | 0.532 [0.515, 0.548] | 0.682 [0.659, 0.706] | 0.454 [0.432, 0.475] | 0.393 [0.379, 0.406] | 0.499 [0.482, 0.514] |
| six-head small ResNet, AdamW, MGDA-GN | 0.596 [0.584, 0.608] | 0.604 [0.576, 0.631] | 0.592 [0.580, 0.604] | 0.434 [0.420, 0.448] | 0.505 [0.487, 0.523] |
| six-head small ResNet, AdamW, MGDA-LN | 0.600 [0.586, 0.615] | 0.792 [0.765, 0.816] | 0.501 [0.485, 0.519] | 0.451 [0.439, 0.463] | 0.575 [0.559, 0.590] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.674 [0.659, 0.689] | 0.600 [0.573, 0.624] | 0.712 [0.692, 0.730] | 0.519 [0.500, 0.538] | 0.556 [0.535, 0.576] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 163 | 92 | 218 | 275 |
| six-head small ResNet, AdamW, MGDA | 174 | 81 | 269 | 224 |
| six-head small ResNet, AdamW, MGDA-GN | 154 | 101 | 201 | 292 |
| six-head small ResNet, AdamW, MGDA-LN | 202 | 53 | 246 | 247 |
| six-head small ResNet, AdamW, MGDA-LGN | 153 | 102 | 142 | 351 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.659 [0.647, 0.672] | 0.637 [0.605, 0.668] | 0.667 [0.654, 0.682] | 0.398 [0.382, 0.413] | 0.489 [0.470, 0.509] |
| six-head small ResNet, AdamW, MGDA | 0.574 [0.558, 0.590] | 0.684 [0.660, 0.707] | 0.536 [0.518, 0.555] | 0.337 [0.326, 0.350] | 0.452 [0.437, 0.468] |
| six-head small ResNet, AdamW, MGDA-GN | 0.661 [0.650, 0.672] | 0.605 [0.578, 0.633] | 0.681 [0.668, 0.693] | 0.395 [0.381, 0.409] | 0.478 [0.461, 0.495] |
| six-head small ResNet, AdamW, MGDA-LN | 0.655 [0.643, 0.667] | 0.789 [0.762, 0.812] | 0.609 [0.596, 0.623] | 0.411 [0.399, 0.422] | 0.540 [0.525, 0.554] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.711 [0.696, 0.725] | 0.598 [0.570, 0.621] | 0.751 [0.733, 0.767] | 0.453 [0.432, 0.473] | 0.515 [0.494, 0.535] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 163 | 93 | 247 | 495 |
| six-head small ResNet, AdamW, MGDA | 175 | 81 | 344 | 398 |
| six-head small ResNet, AdamW, MGDA-GN | 155 | 101 | 237 | 505 |
| six-head small ResNet, AdamW, MGDA-LN | 202 | 54 | 290 | 452 |
| six-head small ResNet, AdamW, MGDA-LGN | 153 | 103 | 185 | 557 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.663 [0.648, 0.677] | 0.593 [0.575, 0.611] | 0.787 [0.762, 0.812] | 0.831 [0.813, 0.849] | 0.692 [0.677, 0.706] |
| six-head small ResNet, AdamW, MGDA | 0.642 [0.625, 0.659] | 0.601 [0.579, 0.623] | 0.715 [0.690, 0.740] | 0.788 [0.772, 0.804] | 0.682 [0.664, 0.700] |
| six-head small ResNet, AdamW, MGDA-GN | 0.680 [0.668, 0.693] | 0.644 [0.630, 0.658] | 0.745 [0.723, 0.767] | 0.817 [0.804, 0.831] | 0.720 [0.709, 0.732] |
| six-head small ResNet, AdamW, MGDA-LN | 0.683 [0.668, 0.699] | 0.678 [0.659, 0.697] | 0.693 [0.668, 0.717] | 0.796 [0.781, 0.811] | 0.732 [0.718, 0.747] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.655 [0.636, 0.673] | 0.631 [0.608, 0.655] | 0.698 [0.668, 0.729] | 0.787 [0.769, 0.804] | 0.700 [0.681, 0.718] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 378 | 259 | 77 | 284 |
| six-head small ResNet, AdamW, MGDA | 383 | 254 | 103 | 258 |
| six-head small ResNet, AdamW, MGDA-GN | 410 | 227 | 92 | 269 |
| six-head small ResNet, AdamW, MGDA-LN | 432 | 205 | 111 | 250 |
| six-head small ResNet, AdamW, MGDA-LGN | 402 | 235 | 109 | 252 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.572 [0.555, 0.591] | 0.366 [0.338, 0.391] | 0.804 [0.778, 0.830] | 0.678 [0.647, 0.711] | 0.475 [0.448, 0.502] |
| six-head small ResNet, AdamW, MGDA | 0.566 [0.545, 0.586] | 0.417 [0.386, 0.447] | 0.733 [0.707, 0.759] | 0.637 [0.610, 0.665] | 0.504 [0.476, 0.531] |
| six-head small ResNet, AdamW, MGDA-GN | 0.588 [0.572, 0.604] | 0.432 [0.412, 0.455] | 0.764 [0.741, 0.787] | 0.673 [0.648, 0.699] | 0.526 [0.506, 0.548] |
| six-head small ResNet, AdamW, MGDA-LN | 0.592 [0.572, 0.612] | 0.487 [0.457, 0.515] | 0.710 [0.682, 0.736] | 0.654 [0.628, 0.679] | 0.559 [0.532, 0.583] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.568 [0.545, 0.591] | 0.437 [0.404, 0.470] | 0.716 [0.688, 0.744] | 0.634 [0.603, 0.665] | 0.517 [0.485, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 145 | 251 | 69 | 283 |
| six-head small ResNet, AdamW, MGDA | 165 | 231 | 94 | 258 |
| six-head small ResNet, AdamW, MGDA-GN | 171 | 225 | 83 | 269 |
| six-head small ResNet, AdamW, MGDA-LN | 193 | 203 | 102 | 250 |
| six-head small ResNet, AdamW, MGDA-LGN | 173 | 223 | 100 | 252 |
