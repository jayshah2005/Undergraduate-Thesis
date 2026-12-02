# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.890 [0.879, 0.900] |
| six-head small ResNet, AdamW, MGDA | 0.849 [0.834, 0.864] |
| six-head small ResNet, AdamW, MGDA-GN | 0.735 [0.717, 0.754] |
| six-head small ResNet, AdamW, MGDA-LN | 0.804 [0.788, 0.820] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.844 [0.826, 0.861] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.948 | 0.918 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.820 | 0.869 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.992 | 0.873 |
| six-head small ResNet, AdamW, LS | Vidal | 0.800 | 0.901 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.851 | 0.981 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.820 | 0.798 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.940 | 0.940 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.784 | 0.710 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.645 | 0.894 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.540 | 0.918 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.976 | 0.687 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.780 | 0.615 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.940 | 0.812 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.800 | 0.727 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.840 | 0.847 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.636 | 0.846 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.806 | 1.000 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.776 | 0.833 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.916 | 0.927 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.876 | 0.689 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 235 | 0 | 13 | 0 |
| six-head small ResNet, AdamW, LS | Cab Franc | 2 | 205 | 22 | 21 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 0 | 248 | 1 |
| six-head small ResNet, AdamW, LS | Vidal | 18 | 31 | 1 | 200 |
| six-head small ResNet, AdamW, MGDA | Baco | 211 | 1 | 12 | 24 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 205 | 3 | 42 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 1 | 235 | 14 |
| six-head small ResNet, AdamW, MGDA | Vidal | 4 | 50 | 0 | 196 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 160 | 0 | 35 | 53 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 135 | 52 | 63 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 244 | 6 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 19 | 12 | 24 | 195 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 233 | 0 | 0 | 15 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 22 | 200 | 17 | 11 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 17 | 20 | 210 | 3 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 15 | 55 | 21 | 159 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 200 | 0 | 11 | 37 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 194 | 6 | 50 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 9 | 229 | 12 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0 | 30 | 1 | 219 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.561 [0.545, 0.578] | 0.706 [0.682, 0.733] | 0.487 [0.467, 0.507] | 0.416 [0.403, 0.429] | 0.523 [0.508, 0.540] |
| six-head small ResNet, AdamW, MGDA | 0.556 [0.539, 0.574] | 0.537 [0.510, 0.565] | 0.566 [0.542, 0.588] | 0.390 [0.373, 0.408] | 0.452 [0.433, 0.472] |
| six-head small ResNet, AdamW, MGDA-GN | 0.579 [0.563, 0.595] | 0.663 [0.635, 0.686] | 0.535 [0.515, 0.556] | 0.425 [0.411, 0.439] | 0.518 [0.501, 0.534] |
| six-head small ResNet, AdamW, MGDA-LN | 0.596 [0.575, 0.618] | 0.702 [0.667, 0.737] | 0.542 [0.517, 0.566] | 0.442 [0.423, 0.462] | 0.542 [0.519, 0.566] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.566 [0.549, 0.582] | 0.631 [0.600, 0.659] | 0.531 [0.511, 0.550] | 0.411 [0.396, 0.425] | 0.498 [0.479, 0.516] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 75 | 253 | 240 |
| six-head small ResNet, AdamW, MGDA | 137 | 118 | 214 | 279 |
| six-head small ResNet, AdamW, MGDA-GN | 169 | 86 | 229 | 264 |
| six-head small ResNet, AdamW, MGDA-LN | 179 | 76 | 226 | 267 |
| six-head small ResNet, AdamW, MGDA-LGN | 161 | 94 | 231 | 262 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.583 [0.567, 0.598] | 0.703 [0.676, 0.730] | 0.542 [0.522, 0.561] | 0.346 [0.333, 0.359] | 0.464 [0.448, 0.479] |
| six-head small ResNet, AdamW, MGDA | 0.621 [0.606, 0.637] | 0.535 [0.508, 0.562] | 0.651 [0.632, 0.670] | 0.346 [0.329, 0.362] | 0.420 [0.401, 0.438] |
| six-head small ResNet, AdamW, MGDA-GN | 0.674 [0.660, 0.687] | 0.660 [0.633, 0.684] | 0.679 [0.663, 0.694] | 0.415 [0.400, 0.430] | 0.510 [0.492, 0.526] |
| six-head small ResNet, AdamW, MGDA-LN | 0.685 [0.668, 0.702] | 0.699 [0.660, 0.738] | 0.681 [0.662, 0.699] | 0.430 [0.410, 0.450] | 0.533 [0.509, 0.557] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.603 [0.585, 0.620] | 0.633 [0.605, 0.660] | 0.593 [0.571, 0.615] | 0.349 [0.333, 0.365] | 0.450 [0.430, 0.468] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 76 | 340 | 402 |
| six-head small ResNet, AdamW, MGDA | 137 | 119 | 259 | 483 |
| six-head small ResNet, AdamW, MGDA-GN | 169 | 87 | 238 | 504 |
| six-head small ResNet, AdamW, MGDA-LN | 179 | 77 | 237 | 505 |
| six-head small ResNet, AdamW, MGDA-LGN | 162 | 94 | 302 | 440 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.654 [0.641, 0.667] | 0.589 [0.573, 0.604] | 0.770 [0.748, 0.792] | 0.819 [0.804, 0.834] | 0.685 [0.672, 0.698] |
| six-head small ResNet, AdamW, MGDA | 0.665 [0.648, 0.681] | 0.677 [0.655, 0.697] | 0.645 [0.618, 0.670] | 0.771 [0.756, 0.785] | 0.721 [0.704, 0.736] |
| six-head small ResNet, AdamW, MGDA-GN | 0.658 [0.647, 0.669] | 0.688 [0.675, 0.699] | 0.607 [0.584, 0.629] | 0.755 [0.745, 0.766] | 0.720 [0.710, 0.729] |
| six-head small ResNet, AdamW, MGDA-LN | 0.646 [0.630, 0.663] | 0.597 [0.575, 0.619] | 0.734 [0.706, 0.759] | 0.798 [0.780, 0.815] | 0.683 [0.665, 0.700] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.671 [0.655, 0.687] | 0.644 [0.623, 0.664] | 0.720 [0.698, 0.745] | 0.802 [0.789, 0.817] | 0.714 [0.698, 0.730] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 375 | 262 | 83 | 278 |
| six-head small ResNet, AdamW, MGDA | 431 | 206 | 128 | 233 |
| six-head small ResNet, AdamW, MGDA-GN | 438 | 199 | 142 | 219 |
| six-head small ResNet, AdamW, MGDA-LN | 380 | 257 | 96 | 265 |
| six-head small ResNet, AdamW, MGDA-LGN | 410 | 227 | 101 | 260 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.553 [0.536, 0.570] | 0.343 [0.321, 0.369] | 0.790 [0.767, 0.812] | 0.648 [0.617, 0.676] | 0.449 [0.424, 0.473] |
| six-head small ResNet, AdamW, MGDA | 0.580 [0.561, 0.599] | 0.513 [0.485, 0.540] | 0.656 [0.628, 0.682] | 0.627 [0.604, 0.648] | 0.564 [0.540, 0.587] |
| six-head small ResNet, AdamW, MGDA-GN | 0.559 [0.544, 0.574] | 0.503 [0.485, 0.520] | 0.622 [0.599, 0.645] | 0.599 [0.583, 0.617] | 0.547 [0.532, 0.562] |
| six-head small ResNet, AdamW, MGDA-LN | 0.553 [0.533, 0.574] | 0.379 [0.351, 0.409] | 0.750 [0.722, 0.776] | 0.630 [0.598, 0.661] | 0.473 [0.443, 0.503] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.594 [0.575, 0.612] | 0.470 [0.442, 0.497] | 0.733 [0.707, 0.759] | 0.664 [0.641, 0.690] | 0.550 [0.526, 0.574] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 136 | 260 | 74 | 278 |
| six-head small ResNet, AdamW, MGDA | 203 | 193 | 121 | 231 |
| six-head small ResNet, AdamW, MGDA-GN | 199 | 197 | 133 | 219 |
| six-head small ResNet, AdamW, MGDA-LN | 150 | 246 | 88 | 264 |
| six-head small ResNet, AdamW, MGDA-LGN | 186 | 210 | 94 | 258 |
