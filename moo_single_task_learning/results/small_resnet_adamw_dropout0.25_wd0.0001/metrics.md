# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.869 [0.856, 0.881] |
| six-head small ResNet, AdamW, MGDA | 0.793 [0.775, 0.811] |
| six-head small ResNet, AdamW, MGDA-GN | 0.741 [0.726, 0.756] |
| six-head small ResNet, AdamW, MGDA-LN | 0.824 [0.808, 0.839] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.865 [0.848, 0.881] |
| six-head small ResNet, AdamW, SVD-PGA | 0.859 [0.845, 0.873] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.834 [0.820, 0.848] |
| six-head small ResNet, AdamW, UPGrad | 0.905 [0.894, 0.916] |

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
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.980 | 0.942 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.812 | 0.802 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.916 | 0.950 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.752 | 0.764 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.831 | 0.986 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.908 | 0.808 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.952 | 0.902 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.744 | 0.762 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.835 | 0.661 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.808 | 0.976 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.904 | 0.873 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.788 | 0.900 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.980 | 1.000 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.840 | 0.817 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.988 | 0.996 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.812 | 0.812 |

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
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 203 | 5 | 42 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 10 | 229 | 11 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 15 | 40 | 7 | 188 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 206 | 2 | 4 | 36 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0 | 227 | 12 | 11 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0 | 1 | 238 | 11 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 3 | 51 | 10 | 186 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 207 | 0 | 31 | 10 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 35 | 202 | 1 | 12 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 24 | 0 | 226 | 0 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 47 | 5 | 1 | 197 |
| six-head small ResNet, AdamW, UPGrad | Baco | 243 | 0 | 0 | 5 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0 | 210 | 1 | 39 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0 | 47 | 0 | 203 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.586 [0.572, 0.599] | 0.639 [0.608, 0.671] | 0.558 [0.544, 0.572] | 0.428 [0.414, 0.442] | 0.513 [0.494, 0.531] |
| six-head small ResNet, AdamW, MGDA | 0.532 [0.515, 0.548] | 0.682 [0.659, 0.706] | 0.454 [0.432, 0.475] | 0.393 [0.379, 0.406] | 0.499 [0.482, 0.514] |
| six-head small ResNet, AdamW, MGDA-GN | 0.596 [0.584, 0.608] | 0.604 [0.576, 0.631] | 0.592 [0.580, 0.604] | 0.434 [0.420, 0.448] | 0.505 [0.487, 0.523] |
| six-head small ResNet, AdamW, MGDA-LN | 0.600 [0.586, 0.615] | 0.792 [0.765, 0.816] | 0.501 [0.485, 0.519] | 0.451 [0.439, 0.463] | 0.575 [0.559, 0.590] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.663 [0.648, 0.678] | 0.616 [0.592, 0.639] | 0.688 [0.667, 0.706] | 0.505 [0.487, 0.523] | 0.555 [0.537, 0.572] |
| six-head small ResNet, AdamW, SVD-PGA | 0.531 [0.517, 0.545] | 0.698 [0.682, 0.714] | 0.444 [0.426, 0.467] | 0.394 [0.384, 0.404] | 0.504 [0.493, 0.515] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.626 [0.612, 0.638] | 0.600 [0.576, 0.624] | 0.639 [0.625, 0.653] | 0.462 [0.448, 0.476] | 0.522 [0.505, 0.539] |
| six-head small ResNet, AdamW, UPGrad | 0.587 [0.575, 0.600] | 0.612 [0.584, 0.639] | 0.574 [0.560, 0.586] | 0.426 [0.414, 0.440] | 0.502 [0.485, 0.520] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 163 | 92 | 218 | 275 |
| six-head small ResNet, AdamW, MGDA | 174 | 81 | 269 | 224 |
| six-head small ResNet, AdamW, MGDA-GN | 154 | 101 | 201 | 292 |
| six-head small ResNet, AdamW, MGDA-LN | 202 | 53 | 246 | 247 |
| six-head small ResNet, AdamW, MGDA-LGN | 157 | 98 | 154 | 339 |
| six-head small ResNet, AdamW, SVD-PGA | 178 | 77 | 274 | 219 |
| six-head small ResNet, AdamW, OSNMF-PGA | 153 | 102 | 178 | 315 |
| six-head small ResNet, AdamW, UPGrad | 156 | 99 | 210 | 283 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.659 [0.647, 0.672] | 0.637 [0.605, 0.668] | 0.667 [0.654, 0.682] | 0.398 [0.382, 0.413] | 0.489 [0.470, 0.509] |
| six-head small ResNet, AdamW, MGDA | 0.574 [0.558, 0.590] | 0.684 [0.660, 0.707] | 0.536 [0.518, 0.555] | 0.337 [0.326, 0.350] | 0.452 [0.437, 0.468] |
| six-head small ResNet, AdamW, MGDA-GN | 0.661 [0.650, 0.672] | 0.605 [0.578, 0.633] | 0.681 [0.668, 0.693] | 0.395 [0.381, 0.409] | 0.478 [0.461, 0.495] |
| six-head small ResNet, AdamW, MGDA-LN | 0.655 [0.643, 0.667] | 0.789 [0.762, 0.812] | 0.609 [0.596, 0.623] | 0.411 [0.399, 0.422] | 0.540 [0.525, 0.554] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.734 [0.721, 0.747] | 0.613 [0.586, 0.637] | 0.776 [0.760, 0.792] | 0.486 [0.466, 0.506] | 0.542 [0.523, 0.561] |
| six-head small ResNet, AdamW, SVD-PGA | 0.604 [0.592, 0.616] | 0.695 [0.676, 0.711] | 0.573 [0.558, 0.588] | 0.360 [0.350, 0.369] | 0.474 [0.462, 0.485] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.716 [0.706, 0.725] | 0.598 [0.570, 0.621] | 0.757 [0.747, 0.768] | 0.459 [0.444, 0.474] | 0.520 [0.502, 0.536] |
| six-head small ResNet, AdamW, UPGrad | 0.657 [0.645, 0.668] | 0.609 [0.586, 0.637] | 0.674 [0.662, 0.686] | 0.392 [0.378, 0.406] | 0.477 [0.460, 0.494] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 163 | 93 | 247 | 495 |
| six-head small ResNet, AdamW, MGDA | 175 | 81 | 344 | 398 |
| six-head small ResNet, AdamW, MGDA-GN | 155 | 101 | 237 | 505 |
| six-head small ResNet, AdamW, MGDA-LN | 202 | 54 | 290 | 452 |
| six-head small ResNet, AdamW, MGDA-LGN | 157 | 99 | 166 | 576 |
| six-head small ResNet, AdamW, SVD-PGA | 178 | 78 | 317 | 425 |
| six-head small ResNet, AdamW, OSNMF-PGA | 153 | 103 | 180 | 562 |
| six-head small ResNet, AdamW, UPGrad | 156 | 100 | 242 | 500 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.663 [0.648, 0.677] | 0.593 [0.575, 0.611] | 0.787 [0.762, 0.812] | 0.831 [0.813, 0.849] | 0.692 [0.677, 0.706] |
| six-head small ResNet, AdamW, MGDA | 0.642 [0.625, 0.659] | 0.601 [0.579, 0.623] | 0.715 [0.690, 0.740] | 0.788 [0.772, 0.804] | 0.682 [0.664, 0.700] |
| six-head small ResNet, AdamW, MGDA-GN | 0.680 [0.668, 0.693] | 0.644 [0.630, 0.658] | 0.745 [0.723, 0.767] | 0.817 [0.804, 0.831] | 0.720 [0.709, 0.732] |
| six-head small ResNet, AdamW, MGDA-LN | 0.683 [0.668, 0.699] | 0.678 [0.659, 0.697] | 0.693 [0.668, 0.717] | 0.796 [0.781, 0.811] | 0.732 [0.718, 0.747] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.649 [0.633, 0.665] | 0.595 [0.575, 0.615] | 0.745 [0.723, 0.770] | 0.805 [0.788, 0.822] | 0.684 [0.667, 0.700] |
| six-head small ResNet, AdamW, SVD-PGA | 0.660 [0.644, 0.676] | 0.728 [0.708, 0.749] | 0.540 [0.515, 0.568] | 0.737 [0.724, 0.750] | 0.732 [0.719, 0.746] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.681 [0.666, 0.695] | 0.703 [0.684, 0.722] | 0.643 [0.618, 0.665] | 0.776 [0.763, 0.789] | 0.738 [0.724, 0.751] |
| six-head small ResNet, AdamW, UPGrad | 0.685 [0.671, 0.698] | 0.642 [0.626, 0.658] | 0.762 [0.740, 0.784] | 0.826 [0.812, 0.840] | 0.723 [0.710, 0.735] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 378 | 259 | 77 | 284 |
| six-head small ResNet, AdamW, MGDA | 383 | 254 | 103 | 258 |
| six-head small ResNet, AdamW, MGDA-GN | 410 | 227 | 92 | 269 |
| six-head small ResNet, AdamW, MGDA-LN | 432 | 205 | 111 | 250 |
| six-head small ResNet, AdamW, MGDA-LGN | 379 | 258 | 92 | 269 |
| six-head small ResNet, AdamW, SVD-PGA | 464 | 173 | 166 | 195 |
| six-head small ResNet, AdamW, OSNMF-PGA | 448 | 189 | 129 | 232 |
| six-head small ResNet, AdamW, UPGrad | 409 | 228 | 86 | 275 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.572 [0.555, 0.591] | 0.366 [0.338, 0.391] | 0.804 [0.778, 0.830] | 0.678 [0.647, 0.711] | 0.475 [0.448, 0.502] |
| six-head small ResNet, AdamW, MGDA | 0.566 [0.545, 0.586] | 0.417 [0.386, 0.447] | 0.733 [0.707, 0.759] | 0.637 [0.610, 0.665] | 0.504 [0.476, 0.531] |
| six-head small ResNet, AdamW, MGDA-GN | 0.588 [0.572, 0.604] | 0.432 [0.412, 0.455] | 0.764 [0.741, 0.787] | 0.673 [0.648, 0.699] | 0.526 [0.506, 0.548] |
| six-head small ResNet, AdamW, MGDA-LN | 0.592 [0.572, 0.612] | 0.487 [0.457, 0.515] | 0.710 [0.682, 0.736] | 0.654 [0.628, 0.679] | 0.559 [0.532, 0.583] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.559 [0.539, 0.579] | 0.376 [0.348, 0.407] | 0.764 [0.739, 0.790] | 0.642 [0.611, 0.674] | 0.475 [0.446, 0.503] |
| six-head small ResNet, AdamW, SVD-PGA | 0.560 [0.539, 0.580] | 0.566 [0.533, 0.596] | 0.554 [0.528, 0.580] | 0.588 [0.568, 0.608] | 0.577 [0.551, 0.599] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.596 [0.579, 0.614] | 0.543 [0.518, 0.568] | 0.656 [0.631, 0.682] | 0.640 [0.620, 0.660] | 0.587 [0.567, 0.608] |
| six-head small ResNet, AdamW, UPGrad | 0.592 [0.574, 0.610] | 0.424 [0.396, 0.449] | 0.781 [0.759, 0.804] | 0.686 [0.659, 0.714] | 0.524 [0.498, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 145 | 251 | 69 | 283 |
| six-head small ResNet, AdamW, MGDA | 165 | 231 | 94 | 258 |
| six-head small ResNet, AdamW, MGDA-GN | 171 | 225 | 83 | 269 |
| six-head small ResNet, AdamW, MGDA-LN | 193 | 203 | 102 | 250 |
| six-head small ResNet, AdamW, MGDA-LGN | 149 | 247 | 83 | 269 |
| six-head small ResNet, AdamW, SVD-PGA | 224 | 172 | 157 | 195 |
| six-head small ResNet, AdamW, OSNMF-PGA | 215 | 181 | 121 | 231 |
| six-head small ResNet, AdamW, UPGrad | 168 | 228 | 77 | 275 |
