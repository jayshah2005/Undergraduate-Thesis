# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.899 [0.886, 0.912] |
| six-head small ResNet, AdamW, MGDA | 0.854 [0.838, 0.870] |
| six-head small ResNet, AdamW, MGDA-GN | 0.883 [0.868, 0.897] |
| six-head small ResNet, AdamW, MGDA-LN | 0.846 [0.832, 0.859] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.830 [0.815, 0.845] |
| six-head small ResNet, AdamW, SVD-PGA | 0.799 [0.781, 0.817] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.845 [0.831, 0.858] |
| six-head small ResNet, AdamW, UPGrad | 0.914 [0.902, 0.925] |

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
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.716 | 0.891 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.980 | 0.763 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.708 | 0.831 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 0.891 | 0.957 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0.772 | 0.707 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 0.880 | 0.909 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 0.652 | 0.647 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 0.948 | 0.987 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 0.872 | 0.804 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0.952 | 0.773 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 0.608 | 0.840 |
| six-head small ResNet, AdamW, UPGrad | Baco | 0.996 | 0.996 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0.848 | 0.841 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0.976 | 0.996 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 0.836 | 0.826 |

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
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 179 | 46 | 25 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 1 | 245 | 4 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 36 | 21 | 16 | 177 |
| six-head small ResNet, AdamW, SVD-PGA | Baco | 221 | 0 | 2 | 25 |
| six-head small ResNet, AdamW, SVD-PGA | Cab Franc | 0 | 193 | 13 | 44 |
| six-head small ResNet, AdamW, SVD-PGA | Chardonnay | 2 | 8 | 220 | 20 |
| six-head small ResNet, AdamW, SVD-PGA | Vidal | 8 | 72 | 7 | 163 |
| six-head small ResNet, AdamW, OSNMF-PGA | Baco | 235 | 1 | 10 | 2 |
| six-head small ResNet, AdamW, OSNMF-PGA | Cab Franc | 1 | 218 | 11 | 20 |
| six-head small ResNet, AdamW, OSNMF-PGA | Chardonnay | 0 | 5 | 238 | 7 |
| six-head small ResNet, AdamW, OSNMF-PGA | Vidal | 2 | 47 | 49 | 152 |
| six-head small ResNet, AdamW, UPGrad | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, AdamW, UPGrad | Cab Franc | 0 | 212 | 1 | 37 |
| six-head small ResNet, AdamW, UPGrad | Chardonnay | 0 | 0 | 244 | 6 |
| six-head small ResNet, AdamW, UPGrad | Vidal | 1 | 40 | 0 | 209 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.583 [0.566, 0.602] | 0.757 [0.721, 0.796] | 0.493 [0.473, 0.513] | 0.436 [0.420, 0.452] | 0.553 [0.532, 0.575] |
| six-head small ResNet, AdamW, MGDA | 0.590 [0.568, 0.611] | 0.494 [0.455, 0.533] | 0.639 [0.615, 0.663] | 0.414 [0.388, 0.439] | 0.451 [0.420, 0.480] |
| six-head small ResNet, AdamW, MGDA-GN | 0.551 [0.533, 0.570] | 0.855 [0.824, 0.886] | 0.394 [0.371, 0.416] | 0.422 [0.409, 0.434] | 0.565 [0.547, 0.582] |
| six-head small ResNet, AdamW, MGDA-LN | 0.559 [0.539, 0.579] | 0.710 [0.675, 0.745] | 0.481 [0.458, 0.505] | 0.414 [0.398, 0.431] | 0.523 [0.501, 0.545] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.532 [0.512, 0.552] | 0.694 [0.659, 0.729] | 0.448 [0.424, 0.473] | 0.394 [0.379, 0.410] | 0.503 [0.483, 0.523] |
| six-head small ResNet, AdamW, SVD-PGA | 0.631 [0.618, 0.644] | 0.635 [0.612, 0.659] | 0.629 [0.613, 0.645] | 0.470 [0.455, 0.484] | 0.540 [0.523, 0.555] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.571 [0.553, 0.590] | 0.729 [0.694, 0.765] | 0.489 [0.469, 0.511] | 0.425 [0.410, 0.441] | 0.537 [0.517, 0.557] |
| six-head small ResNet, AdamW, UPGrad | 0.647 [0.632, 0.663] | 0.780 [0.757, 0.804] | 0.578 [0.560, 0.598] | 0.489 [0.476, 0.504] | 0.601 [0.586, 0.617] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 193 | 62 | 250 | 243 |
| six-head small ResNet, AdamW, MGDA | 126 | 129 | 178 | 315 |
| six-head small ResNet, AdamW, MGDA-GN | 218 | 37 | 299 | 194 |
| six-head small ResNet, AdamW, MGDA-LN | 181 | 74 | 256 | 237 |
| six-head small ResNet, AdamW, MGDA-LGN | 177 | 78 | 272 | 221 |
| six-head small ResNet, AdamW, SVD-PGA | 162 | 93 | 183 | 310 |
| six-head small ResNet, AdamW, OSNMF-PGA | 186 | 69 | 252 | 241 |
| six-head small ResNet, AdamW, UPGrad | 199 | 56 | 208 | 285 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.654 [0.638, 0.670] | 0.754 [0.715, 0.793] | 0.620 [0.601, 0.637] | 0.406 [0.390, 0.423] | 0.528 [0.507, 0.550] |
| six-head small ResNet, AdamW, MGDA | 0.648 [0.628, 0.667] | 0.492 [0.449, 0.531] | 0.702 [0.681, 0.722] | 0.363 [0.336, 0.390] | 0.418 [0.387, 0.448] |
| six-head small ResNet, AdamW, MGDA-GN | 0.612 [0.597, 0.625] | 0.852 [0.820, 0.883] | 0.530 [0.515, 0.544] | 0.384 [0.373, 0.396] | 0.530 [0.513, 0.546] |
| six-head small ResNet, AdamW, MGDA-LN | 0.606 [0.587, 0.623] | 0.707 [0.668, 0.742] | 0.571 [0.553, 0.592] | 0.363 [0.345, 0.378] | 0.479 [0.457, 0.499] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.605 [0.587, 0.623] | 0.691 [0.656, 0.727] | 0.575 [0.554, 0.597] | 0.360 [0.344, 0.376] | 0.473 [0.452, 0.493] |
| six-head small ResNet, AdamW, SVD-PGA | 0.685 [0.671, 0.698] | 0.633 [0.609, 0.656] | 0.704 [0.687, 0.720] | 0.424 [0.408, 0.440] | 0.508 [0.490, 0.524] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.639 [0.623, 0.655] | 0.727 [0.691, 0.758] | 0.609 [0.590, 0.628] | 0.391 [0.375, 0.406] | 0.508 [0.487, 0.528] |
| six-head small ResNet, AdamW, UPGrad | 0.697 [0.682, 0.712] | 0.777 [0.754, 0.801] | 0.670 [0.651, 0.689] | 0.448 [0.433, 0.465] | 0.569 [0.552, 0.586] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 193 | 63 | 282 | 460 |
| six-head small ResNet, AdamW, MGDA | 126 | 130 | 221 | 521 |
| six-head small ResNet, AdamW, MGDA-GN | 218 | 38 | 349 | 393 |
| six-head small ResNet, AdamW, MGDA-LN | 181 | 75 | 318 | 424 |
| six-head small ResNet, AdamW, MGDA-LGN | 177 | 79 | 315 | 427 |
| six-head small ResNet, AdamW, SVD-PGA | 162 | 94 | 220 | 522 |
| six-head small ResNet, AdamW, OSNMF-PGA | 186 | 70 | 290 | 452 |
| six-head small ResNet, AdamW, UPGrad | 199 | 57 | 245 | 497 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.661 [0.647, 0.674] | 0.604 [0.587, 0.620] | 0.762 [0.742, 0.781] | 0.817 [0.804, 0.832] | 0.695 [0.681, 0.708] |
| six-head small ResNet, AdamW, MGDA | 0.667 [0.653, 0.680] | 0.669 [0.653, 0.684] | 0.665 [0.640, 0.690] | 0.779 [0.765, 0.792] | 0.720 [0.707, 0.732] |
| six-head small ResNet, AdamW, MGDA-GN | 0.664 [0.646, 0.683] | 0.655 [0.633, 0.677] | 0.681 [0.651, 0.712] | 0.784 [0.766, 0.802] | 0.713 [0.696, 0.731] |
| six-head small ResNet, AdamW, MGDA-LN | 0.679 [0.663, 0.696] | 0.684 [0.662, 0.708] | 0.670 [0.645, 0.695] | 0.786 [0.772, 0.800] | 0.732 [0.716, 0.748] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.663 [0.648, 0.678] | 0.593 [0.575, 0.612] | 0.787 [0.762, 0.812] | 0.831 [0.814, 0.847] | 0.692 [0.677, 0.708] |
| six-head small ResNet, AdamW, SVD-PGA | 0.695 [0.680, 0.711] | 0.699 [0.680, 0.719] | 0.690 [0.665, 0.715] | 0.799 [0.786, 0.812] | 0.745 [0.731, 0.760] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.663 [0.646, 0.679] | 0.694 [0.673, 0.713] | 0.609 [0.582, 0.640] | 0.758 [0.744, 0.773] | 0.725 [0.710, 0.738] |
| six-head small ResNet, AdamW, UPGrad | 0.654 [0.641, 0.667] | 0.614 [0.597, 0.630] | 0.726 [0.704, 0.748] | 0.798 [0.785, 0.811] | 0.694 [0.680, 0.707] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 385 | 252 | 86 | 275 |
| six-head small ResNet, AdamW, MGDA | 426 | 211 | 121 | 240 |
| six-head small ResNet, AdamW, MGDA-GN | 417 | 220 | 115 | 246 |
| six-head small ResNet, AdamW, MGDA-LN | 436 | 201 | 119 | 242 |
| six-head small ResNet, AdamW, MGDA-LGN | 378 | 259 | 77 | 284 |
| six-head small ResNet, AdamW, SVD-PGA | 445 | 192 | 112 | 249 |
| six-head small ResNet, AdamW, OSNMF-PGA | 442 | 195 | 141 | 220 |
| six-head small ResNet, AdamW, UPGrad | 391 | 246 | 99 | 262 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.563 [0.545, 0.580] | 0.371 [0.343, 0.396] | 0.778 [0.759, 0.798] | 0.653 [0.626, 0.680] | 0.473 [0.447, 0.498] |
| six-head small ResNet, AdamW, MGDA | 0.574 [0.555, 0.591] | 0.477 [0.455, 0.500] | 0.682 [0.656, 0.707] | 0.628 [0.605, 0.650] | 0.542 [0.521, 0.562] |
| six-head small ResNet, AdamW, MGDA-GN | 0.582 [0.560, 0.604] | 0.480 [0.447, 0.513] | 0.696 [0.665, 0.727] | 0.640 [0.613, 0.668] | 0.548 [0.520, 0.577] |
| six-head small ResNet, AdamW, MGDA-LN | 0.598 [0.576, 0.619] | 0.520 [0.490, 0.551] | 0.685 [0.659, 0.710] | 0.650 [0.627, 0.674] | 0.578 [0.552, 0.604] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.568 [0.549, 0.587] | 0.359 [0.333, 0.386] | 0.804 [0.781, 0.827] | 0.673 [0.639, 0.706] | 0.468 [0.439, 0.497] |
| six-head small ResNet, AdamW, SVD-PGA | 0.608 [0.588, 0.628] | 0.520 [0.490, 0.551] | 0.707 [0.682, 0.733] | 0.667 [0.644, 0.690] | 0.584 [0.560, 0.610] |
| six-head small ResNet, AdamW, OSNMF-PGA | 0.568 [0.547, 0.590] | 0.518 [0.485, 0.548] | 0.625 [0.597, 0.653] | 0.608 [0.584, 0.632] | 0.559 [0.534, 0.583] |
| six-head small ResNet, AdamW, UPGrad | 0.557 [0.541, 0.575] | 0.391 [0.369, 0.419] | 0.744 [0.724, 0.764] | 0.633 [0.608, 0.657] | 0.484 [0.461, 0.509] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 147 | 249 | 78 | 274 |
| six-head small ResNet, AdamW, MGDA | 189 | 207 | 112 | 240 |
| six-head small ResNet, AdamW, MGDA-GN | 190 | 206 | 107 | 245 |
| six-head small ResNet, AdamW, MGDA-LN | 206 | 190 | 111 | 241 |
| six-head small ResNet, AdamW, MGDA-LGN | 142 | 254 | 69 | 283 |
| six-head small ResNet, AdamW, SVD-PGA | 206 | 190 | 103 | 249 |
| six-head small ResNet, AdamW, OSNMF-PGA | 205 | 191 | 132 | 220 |
| six-head small ResNet, AdamW, UPGrad | 155 | 241 | 90 | 262 |
