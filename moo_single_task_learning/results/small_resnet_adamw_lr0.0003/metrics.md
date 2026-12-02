# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.898 [0.887, 0.908] |
| six-head small ResNet, AdamW, MGDA | 0.866 [0.850, 0.880] |
| six-head small ResNet, AdamW, MGDA-GN | 0.794 [0.778, 0.810] |
| six-head small ResNet, AdamW, MGDA-LN | 0.859 [0.843, 0.874] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.843 [0.826, 0.860] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.976 | 0.917 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.828 | 0.873 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.992 | 0.895 |
| six-head small ResNet, AdamW, LS | Vidal | 0.796 | 0.905 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.940 | 1.000 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.860 | 0.779 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.940 | 0.933 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.724 | 0.764 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.750 | 0.894 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.808 | 0.842 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.944 | 0.688 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.672 | 0.812 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.903 | 0.991 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.756 | 0.784 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.988 | 0.892 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.788 | 0.776 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.786 | 1.000 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.772 | 0.858 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.944 | 0.881 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.868 | 0.700 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 242 | 0 | 4 | 2 |
| six-head small ResNet, AdamW, LS | Cab Franc | 1 | 207 | 24 | 18 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 0 | 248 | 1 |
| six-head small ResNet, AdamW, LS | Vidal | 20 | 30 | 1 | 199 |
| six-head small ResNet, AdamW, MGDA | Baco | 233 | 2 | 6 | 7 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 215 | 0 | 35 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 1 | 235 | 14 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0 | 58 | 11 | 181 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 186 | 0 | 52 | 10 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 1 | 202 | 21 | 26 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 8 | 3 | 236 | 3 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 13 | 35 | 34 | 168 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 224 | 2 | 21 | 1 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 1 | 189 | 6 | 54 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 1 | 247 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 1 | 49 | 3 | 197 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 195 | 1 | 20 | 32 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 193 | 8 | 49 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0 | 29 | 4 | 217 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.607 [0.591, 0.622] | 0.651 [0.627, 0.675] | 0.584 [0.564, 0.602] | 0.447 [0.432, 0.462] | 0.530 [0.512, 0.547] |
| six-head small ResNet, AdamW, MGDA | 0.615 [0.591, 0.638] | 0.502 [0.459, 0.549] | 0.673 [0.647, 0.700] | 0.443 [0.411, 0.472] | 0.471 [0.435, 0.504] |
| six-head small ResNet, AdamW, MGDA-GN | 0.579 [0.559, 0.598] | 0.616 [0.580, 0.647] | 0.560 [0.537, 0.584] | 0.420 [0.400, 0.439] | 0.499 [0.475, 0.521] |
| six-head small ResNet, AdamW, MGDA-LN | 0.557 [0.540, 0.574] | 0.761 [0.729, 0.792] | 0.452 [0.434, 0.471] | 0.418 [0.405, 0.431] | 0.540 [0.522, 0.556] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.556 [0.536, 0.576] | 0.765 [0.729, 0.800] | 0.448 [0.426, 0.473] | 0.418 [0.401, 0.433] | 0.540 [0.519, 0.561] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 166 | 89 | 205 | 288 |
| six-head small ResNet, AdamW, MGDA | 128 | 127 | 161 | 332 |
| six-head small ResNet, AdamW, MGDA-GN | 157 | 98 | 217 | 276 |
| six-head small ResNet, AdamW, MGDA-LN | 194 | 61 | 270 | 223 |
| six-head small ResNet, AdamW, MGDA-LGN | 195 | 60 | 272 | 221 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.622 [0.606, 0.638] | 0.648 [0.625, 0.672] | 0.613 [0.593, 0.632] | 0.366 [0.352, 0.381] | 0.468 [0.451, 0.485] |
| six-head small ResNet, AdamW, MGDA | 0.647 [0.627, 0.667] | 0.500 [0.457, 0.543] | 0.698 [0.677, 0.721] | 0.364 [0.338, 0.390] | 0.421 [0.390, 0.452] |
| six-head small ResNet, AdamW, MGDA-GN | 0.622 [0.605, 0.639] | 0.613 [0.578, 0.645] | 0.625 [0.606, 0.644] | 0.361 [0.343, 0.379] | 0.454 [0.432, 0.476] |
| six-head small ResNet, AdamW, MGDA-LN | 0.616 [0.604, 0.629] | 0.758 [0.727, 0.789] | 0.567 [0.555, 0.580] | 0.377 [0.365, 0.389] | 0.503 [0.487, 0.520] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.621 [0.603, 0.639] | 0.762 [0.723, 0.801] | 0.573 [0.553, 0.594] | 0.381 [0.365, 0.397] | 0.508 [0.486, 0.529] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 166 | 90 | 287 | 455 |
| six-head small ResNet, AdamW, MGDA | 128 | 128 | 224 | 518 |
| six-head small ResNet, AdamW, MGDA-GN | 157 | 99 | 278 | 464 |
| six-head small ResNet, AdamW, MGDA-LN | 194 | 62 | 321 | 421 |
| six-head small ResNet, AdamW, MGDA-LGN | 195 | 61 | 317 | 425 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.640 [0.624, 0.656] | 0.603 [0.582, 0.623] | 0.706 [0.679, 0.731] | 0.784 [0.767, 0.800] | 0.681 [0.665, 0.697] |
| six-head small ResNet, AdamW, MGDA | 0.670 [0.654, 0.686] | 0.667 [0.645, 0.689] | 0.676 [0.651, 0.701] | 0.784 [0.771, 0.799] | 0.721 [0.705, 0.736] |
| six-head small ResNet, AdamW, MGDA-GN | 0.669 [0.652, 0.685] | 0.659 [0.639, 0.678] | 0.687 [0.657, 0.715] | 0.788 [0.772, 0.803] | 0.718 [0.702, 0.733] |
| six-head small ResNet, AdamW, MGDA-LN | 0.670 [0.654, 0.686] | 0.620 [0.600, 0.639] | 0.759 [0.731, 0.784] | 0.820 [0.801, 0.837] | 0.706 [0.691, 0.722] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.626 [0.609, 0.642] | 0.560 [0.540, 0.581] | 0.742 [0.717, 0.767] | 0.793 [0.776, 0.811] | 0.657 [0.639, 0.675] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 384 | 253 | 106 | 255 |
| six-head small ResNet, AdamW, MGDA | 425 | 212 | 117 | 244 |
| six-head small ResNet, AdamW, MGDA-GN | 420 | 217 | 113 | 248 |
| six-head small ResNet, AdamW, MGDA-LN | 395 | 242 | 87 | 274 |
| six-head small ResNet, AdamW, MGDA-LGN | 357 | 280 | 93 | 268 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.551 [0.531, 0.571] | 0.402 [0.374, 0.429] | 0.719 [0.690, 0.744] | 0.616 [0.587, 0.645] | 0.486 [0.459, 0.511] |
| six-head small ResNet, AdamW, MGDA | 0.592 [0.572, 0.612] | 0.505 [0.475, 0.533] | 0.690 [0.665, 0.716] | 0.647 [0.624, 0.671] | 0.567 [0.542, 0.592] |
| six-head small ResNet, AdamW, MGDA-GN | 0.580 [0.560, 0.602] | 0.472 [0.442, 0.500] | 0.702 [0.670, 0.730] | 0.640 [0.614, 0.668] | 0.544 [0.517, 0.568] |
| six-head small ResNet, AdamW, MGDA-LN | 0.578 [0.556, 0.599] | 0.402 [0.371, 0.432] | 0.776 [0.744, 0.804] | 0.668 [0.634, 0.703] | 0.502 [0.472, 0.531] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.536 [0.516, 0.555] | 0.341 [0.313, 0.369] | 0.756 [0.730, 0.781] | 0.611 [0.577, 0.642] | 0.438 [0.407, 0.466] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 159 | 237 | 99 | 253 |
| six-head small ResNet, AdamW, MGDA | 200 | 196 | 109 | 243 |
| six-head small ResNet, AdamW, MGDA-GN | 187 | 209 | 105 | 247 |
| six-head small ResNet, AdamW, MGDA-LN | 159 | 237 | 79 | 273 |
| six-head small ResNet, AdamW, MGDA-LGN | 135 | 261 | 86 | 266 |
