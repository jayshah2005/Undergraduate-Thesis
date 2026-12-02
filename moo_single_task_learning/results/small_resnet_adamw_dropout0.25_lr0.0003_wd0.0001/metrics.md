# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.899 [0.886, 0.912] |
| six-head small ResNet, AdamW, MGDA | 0.854 [0.838, 0.870] |
| six-head small ResNet, AdamW, MGDA-GN | 0.883 [0.868, 0.897] |
| six-head small ResNet, AdamW, MGDA-LN | 0.846 [0.832, 0.859] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.797 [0.783, 0.811] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.980 | 0.984 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.856 | 0.820 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.964 | 0.972 |
| six-head small ResNet, AdamW, LS | Vidal | 0.796 | 0.822 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.899 | 0.996 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.900 | 0.699 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.908 | 0.934 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.708 | 0.847 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.988 | 0.953 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.840 | 0.795 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.976 | 0.953 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.728 | 0.824 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.911 | 0.915 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.792 | 0.872 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.868 | 0.948 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.812 | 0.688 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.915 | 0.863 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.708 | 0.770 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.960 | 0.755 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.604 | 0.807 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 243 | 0 | 5 | 0 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 214 | 2 | 34 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, AdamW, LS | Vidal | 4 | 47 | 0 | 199 |
| six-head small ResNet, AdamW, MGDA | Baco | 223 | 11 | 10 | 4 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 225 | 2 | 23 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 18 | 227 | 5 |
| six-head small ResNet, AdamW, MGDA | Vidal | 1 | 68 | 4 | 177 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 245 | 0 | 1 | 2 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 1 | 210 | 5 | 34 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 3 | 244 | 3 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 11 | 51 | 6 | 182 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 226 | 0 | 7 | 15 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 3 | 198 | 5 | 44 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 0 | 217 | 33 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 18 | 29 | 0 | 203 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 227 | 0 | 14 | 7 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 177 | 48 | 25 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 6 | 240 | 4 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 36 | 47 | 16 | 151 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.583 [0.566, 0.602] | 0.757 [0.721, 0.796] | 0.493 [0.473, 0.513] | 0.436 [0.420, 0.452] | 0.553 [0.532, 0.575] |
| six-head small ResNet, AdamW, MGDA | 0.590 [0.568, 0.611] | 0.494 [0.455, 0.533] | 0.639 [0.615, 0.663] | 0.414 [0.388, 0.439] | 0.451 [0.420, 0.480] |
| six-head small ResNet, AdamW, MGDA-GN | 0.551 [0.533, 0.570] | 0.855 [0.824, 0.886] | 0.394 [0.371, 0.416] | 0.422 [0.409, 0.434] | 0.565 [0.547, 0.582] |
| six-head small ResNet, AdamW, MGDA-LN | 0.559 [0.539, 0.579] | 0.710 [0.675, 0.745] | 0.481 [0.458, 0.505] | 0.414 [0.398, 0.431] | 0.523 [0.501, 0.545] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.537 [0.519, 0.556] | 0.686 [0.651, 0.722] | 0.460 [0.438, 0.481] | 0.397 [0.381, 0.412] | 0.503 [0.481, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 193 | 62 | 250 | 243 |
| six-head small ResNet, AdamW, MGDA | 126 | 129 | 178 | 315 |
| six-head small ResNet, AdamW, MGDA-GN | 218 | 37 | 299 | 194 |
| six-head small ResNet, AdamW, MGDA-LN | 181 | 74 | 256 | 237 |
| six-head small ResNet, AdamW, MGDA-LGN | 175 | 80 | 266 | 227 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.654 [0.638, 0.670] | 0.754 [0.715, 0.793] | 0.620 [0.601, 0.637] | 0.406 [0.390, 0.423] | 0.528 [0.507, 0.550] |
| six-head small ResNet, AdamW, MGDA | 0.648 [0.628, 0.667] | 0.492 [0.449, 0.531] | 0.702 [0.681, 0.722] | 0.363 [0.336, 0.390] | 0.418 [0.387, 0.448] |
| six-head small ResNet, AdamW, MGDA-GN | 0.612 [0.597, 0.625] | 0.852 [0.820, 0.883] | 0.530 [0.515, 0.544] | 0.384 [0.373, 0.396] | 0.530 [0.513, 0.546] |
| six-head small ResNet, AdamW, MGDA-LN | 0.606 [0.587, 0.623] | 0.707 [0.668, 0.742] | 0.571 [0.553, 0.592] | 0.363 [0.345, 0.378] | 0.479 [0.457, 0.499] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.608 [0.590, 0.624] | 0.684 [0.648, 0.719] | 0.582 [0.562, 0.601] | 0.361 [0.345, 0.377] | 0.472 [0.452, 0.493] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 193 | 63 | 282 | 460 |
| six-head small ResNet, AdamW, MGDA | 126 | 130 | 221 | 521 |
| six-head small ResNet, AdamW, MGDA-GN | 218 | 38 | 349 | 393 |
| six-head small ResNet, AdamW, MGDA-LN | 181 | 75 | 318 | 424 |
| six-head small ResNet, AdamW, MGDA-LGN | 175 | 81 | 310 | 432 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.661 [0.647, 0.674] | 0.604 [0.587, 0.620] | 0.762 [0.742, 0.781] | 0.817 [0.804, 0.832] | 0.695 [0.681, 0.708] |
| six-head small ResNet, AdamW, MGDA | 0.667 [0.653, 0.680] | 0.669 [0.653, 0.684] | 0.665 [0.640, 0.690] | 0.779 [0.765, 0.792] | 0.720 [0.707, 0.732] |
| six-head small ResNet, AdamW, MGDA-GN | 0.664 [0.646, 0.683] | 0.655 [0.633, 0.677] | 0.681 [0.651, 0.712] | 0.784 [0.766, 0.802] | 0.713 [0.696, 0.731] |
| six-head small ResNet, AdamW, MGDA-LN | 0.679 [0.663, 0.696] | 0.684 [0.662, 0.708] | 0.670 [0.645, 0.695] | 0.786 [0.772, 0.800] | 0.732 [0.716, 0.748] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.660 [0.645, 0.674] | 0.593 [0.575, 0.612] | 0.778 [0.756, 0.801] | 0.825 [0.809, 0.842] | 0.690 [0.675, 0.705] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 385 | 252 | 86 | 275 |
| six-head small ResNet, AdamW, MGDA | 426 | 211 | 121 | 240 |
| six-head small ResNet, AdamW, MGDA-GN | 417 | 220 | 115 | 246 |
| six-head small ResNet, AdamW, MGDA-LN | 436 | 201 | 119 | 242 |
| six-head small ResNet, AdamW, MGDA-LGN | 378 | 259 | 80 | 281 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.563 [0.545, 0.580] | 0.371 [0.343, 0.396] | 0.778 [0.759, 0.798] | 0.653 [0.626, 0.680] | 0.473 [0.447, 0.498] |
| six-head small ResNet, AdamW, MGDA | 0.574 [0.555, 0.591] | 0.477 [0.455, 0.500] | 0.682 [0.656, 0.707] | 0.628 [0.605, 0.650] | 0.542 [0.521, 0.562] |
| six-head small ResNet, AdamW, MGDA-GN | 0.582 [0.560, 0.604] | 0.480 [0.447, 0.513] | 0.696 [0.665, 0.727] | 0.640 [0.613, 0.668] | 0.548 [0.520, 0.577] |
| six-head small ResNet, AdamW, MGDA-LN | 0.598 [0.576, 0.619] | 0.520 [0.490, 0.551] | 0.685 [0.659, 0.710] | 0.650 [0.627, 0.674] | 0.578 [0.552, 0.604] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.567 [0.548, 0.586] | 0.364 [0.336, 0.391] | 0.795 [0.773, 0.818] | 0.667 [0.635, 0.697] | 0.471 [0.442, 0.499] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 147 | 249 | 78 | 274 |
| six-head small ResNet, AdamW, MGDA | 189 | 207 | 112 | 240 |
| six-head small ResNet, AdamW, MGDA-GN | 190 | 206 | 107 | 245 |
| six-head small ResNet, AdamW, MGDA-LN | 206 | 190 | 111 | 241 |
| six-head small ResNet, AdamW, MGDA-LGN | 144 | 252 | 72 | 280 |
