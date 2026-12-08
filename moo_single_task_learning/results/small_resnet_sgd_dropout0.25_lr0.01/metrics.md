# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.921 [0.911, 0.931] |
| six-head small ResNet, SGD, MGDA | 0.866 [0.849, 0.882] |
| six-head small ResNet, SGD, MGDA-GN | 0.872 [0.858, 0.886] |
| six-head small ResNet, SGD, MGDA-LN | 0.847 [0.833, 0.862] |
| six-head small ResNet, SGD, MGDA-LGN | 0.849 [0.832, 0.864] |
| six-head small ResNet, SGD, SVD-PGA | 0.839 [0.822, 0.856] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.838 [0.822, 0.855] |
| six-head small ResNet, SGD, UPGrad | 0.876 [0.862, 0.890] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.988 | 0.860 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.932 | 0.955 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.964 | 0.980 |
| six-head small ResNet, SGD, LS | Vidal | 0.800 | 0.897 |
| six-head small ResNet, SGD, MGDA | Baco | 0.956 | 0.956 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.792 | 0.828 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.940 | 0.951 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.776 | 0.735 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.891 | 1.000 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.952 | 0.746 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.920 | 0.966 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.724 | 0.823 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.948 | 0.933 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.720 | 0.874 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.896 | 0.961 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.824 | 0.671 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.940 | 1.000 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.788 | 0.788 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.904 | 0.908 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.764 | 0.718 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.952 | 0.996 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.808 | 0.687 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.940 | 0.951 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.656 | 0.745 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.895 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.872 | 0.694 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.908 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.676 | 0.722 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.996 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.856 | 0.814 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.900 | 0.970 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.749 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 245 | 0 | 0 | 3 |
| six-head small ResNet, SGD, LS | Cab Franc | 1 | 233 | 4 | 12 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, LS | Vidal | 39 | 10 | 1 | 200 |
| six-head small ResNet, SGD, MGDA | Baco | 237 | 0 | 4 | 7 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 198 | 3 | 49 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 1 | 0 | 235 | 14 |
| six-head small ResNet, SGD, MGDA | Vidal | 10 | 41 | 5 | 194 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 221 | 0 | 2 | 25 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 238 | 1 | 11 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 17 | 230 | 3 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0 | 64 | 5 | 181 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 235 | 0 | 4 | 9 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 180 | 3 | 67 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 1 | 224 | 25 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 17 | 25 | 2 | 206 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 233 | 0 | 11 | 4 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 197 | 6 | 47 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 0 | 226 | 24 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0 | 53 | 6 | 191 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 236 | 0 | 0 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 202 | 11 | 37 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 8 | 235 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 1 | 84 | 1 | 164 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 222 | 0 | 0 | 26 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 218 | 1 | 31 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 15 | 227 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 81 | 0 | 169 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 4 | 9 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 214 | 3 | 33 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 225 | 25 |
| six-head small ResNet, SGD, UPGrad | Vidal | 1 | 49 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.576 [0.557, 0.594] | 0.678 [0.655, 0.702] | 0.523 [0.499, 0.548] | 0.424 [0.409, 0.439] | 0.522 [0.505, 0.538] |
| six-head small ResNet, SGD, MGDA | 0.611 [0.591, 0.630] | 0.616 [0.584, 0.647] | 0.609 [0.584, 0.633] | 0.449 [0.429, 0.468] | 0.519 [0.497, 0.542] |
| six-head small ResNet, SGD, MGDA-GN | 0.602 [0.587, 0.616] | 0.659 [0.635, 0.682] | 0.572 [0.552, 0.592] | 0.443 [0.429, 0.457] | 0.530 [0.515, 0.545] |
| six-head small ResNet, SGD, MGDA-LN | 0.640 [0.628, 0.652] | 0.835 [0.816, 0.855] | 0.540 [0.525, 0.554] | 0.484 [0.474, 0.494] | 0.613 [0.600, 0.624] |
| six-head small ResNet, SGD, MGDA-LGN | 0.603 [0.586, 0.620] | 0.565 [0.533, 0.600] | 0.623 [0.602, 0.641] | 0.436 [0.417, 0.455] | 0.492 [0.469, 0.516] |
| six-head small ResNet, SGD, SVD-PGA | 0.553 [0.536, 0.571] | 0.733 [0.706, 0.761] | 0.460 [0.438, 0.483] | 0.413 [0.399, 0.426] | 0.528 [0.511, 0.545] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.566 [0.549, 0.582] | 0.725 [0.698, 0.753] | 0.483 [0.462, 0.503] | 0.420 [0.407, 0.433] | 0.532 [0.516, 0.549] |
| six-head small ResNet, SGD, UPGrad | 0.570 [0.555, 0.584] | 0.725 [0.698, 0.749] | 0.489 [0.471, 0.505] | 0.423 [0.411, 0.435] | 0.535 [0.519, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 173 | 82 | 235 | 258 |
| six-head small ResNet, SGD, MGDA | 157 | 98 | 193 | 300 |
| six-head small ResNet, SGD, MGDA-GN | 168 | 87 | 211 | 282 |
| six-head small ResNet, SGD, MGDA-LN | 213 | 42 | 227 | 266 |
| six-head small ResNet, SGD, MGDA-LGN | 144 | 111 | 186 | 307 |
| six-head small ResNet, SGD, SVD-PGA | 187 | 68 | 266 | 227 |
| six-head small ResNet, SGD, OSNMF-PGA | 185 | 70 | 255 | 238 |
| six-head small ResNet, SGD, UPGrad | 185 | 70 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.660 [0.645, 0.674] | 0.676 [0.652, 0.699] | 0.655 [0.636, 0.673] | 0.403 [0.388, 0.419] | 0.505 [0.488, 0.522] |
| six-head small ResNet, SGD, MGDA | 0.676 [0.658, 0.693] | 0.613 [0.582, 0.645] | 0.698 [0.678, 0.718] | 0.412 [0.391, 0.434] | 0.493 [0.470, 0.517] |
| six-head small ResNet, SGD, MGDA-GN | 0.695 [0.683, 0.707] | 0.656 [0.633, 0.680] | 0.709 [0.695, 0.724] | 0.438 [0.423, 0.453] | 0.525 [0.510, 0.541] |
| six-head small ResNet, SGD, MGDA-LN | 0.692 [0.681, 0.703] | 0.836 [0.812, 0.855] | 0.643 [0.629, 0.656] | 0.447 [0.436, 0.458] | 0.582 [0.569, 0.595] |
| six-head small ResNet, SGD, MGDA-LGN | 0.617 [0.603, 0.632] | 0.566 [0.535, 0.598] | 0.635 [0.619, 0.651] | 0.349 [0.333, 0.365] | 0.432 [0.411, 0.453] |
| six-head small ResNet, SGD, SVD-PGA | 0.640 [0.624, 0.655] | 0.730 [0.699, 0.758] | 0.609 [0.590, 0.627] | 0.392 [0.377, 0.407] | 0.510 [0.492, 0.528] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.660 [0.646, 0.674] | 0.723 [0.695, 0.750] | 0.639 [0.621, 0.655] | 0.408 [0.394, 0.423] | 0.522 [0.504, 0.540] |
| six-head small ResNet, SGD, UPGrad | 0.669 [0.657, 0.681] | 0.723 [0.695, 0.746] | 0.651 [0.637, 0.664] | 0.417 [0.404, 0.430] | 0.529 [0.513, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 173 | 83 | 256 | 486 |
| six-head small ResNet, SGD, MGDA | 157 | 99 | 224 | 518 |
| six-head small ResNet, SGD, MGDA-GN | 168 | 88 | 216 | 526 |
| six-head small ResNet, SGD, MGDA-LN | 214 | 42 | 265 | 477 |
| six-head small ResNet, SGD, MGDA-LGN | 145 | 111 | 271 | 471 |
| six-head small ResNet, SGD, SVD-PGA | 187 | 69 | 290 | 452 |
| six-head small ResNet, SGD, OSNMF-PGA | 185 | 71 | 268 | 474 |
| six-head small ResNet, SGD, UPGrad | 185 | 71 | 259 | 483 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.687 [0.672, 0.701] | 0.695 [0.678, 0.711] | 0.673 [0.648, 0.698] | 0.790 [0.777, 0.804] | 0.740 [0.726, 0.752] |
| six-head small ResNet, SGD, MGDA | 0.689 [0.675, 0.703] | 0.700 [0.683, 0.716] | 0.670 [0.648, 0.695] | 0.789 [0.777, 0.802] | 0.742 [0.729, 0.754] |
| six-head small ResNet, SGD, MGDA-GN | 0.651 [0.641, 0.661] | 0.562 [0.551, 0.575] | 0.809 [0.789, 0.825] | 0.838 [0.825, 0.852] | 0.673 [0.664, 0.683] |
| six-head small ResNet, SGD, MGDA-LN | 0.644 [0.628, 0.660] | 0.582 [0.560, 0.603] | 0.753 [0.731, 0.776] | 0.807 [0.791, 0.822] | 0.676 [0.659, 0.693] |
| six-head small ResNet, SGD, MGDA-LGN | 0.661 [0.646, 0.676] | 0.622 [0.603, 0.641] | 0.731 [0.712, 0.751] | 0.803 [0.790, 0.816] | 0.701 [0.685, 0.716] |
| six-head small ResNet, SGD, SVD-PGA | 0.692 [0.676, 0.707] | 0.658 [0.639, 0.677] | 0.753 [0.729, 0.778] | 0.825 [0.809, 0.840] | 0.732 [0.716, 0.746] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.656 [0.643, 0.669] | 0.581 [0.565, 0.597] | 0.789 [0.767, 0.809] | 0.830 [0.814, 0.844] | 0.683 [0.670, 0.697] |
| six-head small ResNet, SGD, UPGrad | 0.667 [0.654, 0.680] | 0.589 [0.571, 0.606] | 0.806 [0.787, 0.825] | 0.843 [0.829, 0.857] | 0.693 [0.680, 0.707] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 443 | 194 | 118 | 243 |
| six-head small ResNet, SGD, MGDA | 446 | 191 | 119 | 242 |
| six-head small ResNet, SGD, MGDA-GN | 358 | 279 | 69 | 292 |
| six-head small ResNet, SGD, MGDA-LN | 371 | 266 | 89 | 272 |
| six-head small ResNet, SGD, MGDA-LGN | 396 | 241 | 97 | 264 |
| six-head small ResNet, SGD, SVD-PGA | 419 | 218 | 89 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 370 | 267 | 76 | 285 |
| six-head small ResNet, SGD, UPGrad | 375 | 262 | 70 | 291 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.602 [0.583, 0.620] | 0.525 [0.497, 0.553] | 0.688 [0.662, 0.713] | 0.654 [0.632, 0.677] | 0.583 [0.560, 0.604] |
| six-head small ResNet, SGD, MGDA | 0.602 [0.584, 0.620] | 0.528 [0.503, 0.556] | 0.685 [0.659, 0.710] | 0.653 [0.633, 0.675] | 0.584 [0.562, 0.606] |
| six-head small ResNet, SGD, MGDA-GN | 0.548 [0.535, 0.561] | 0.298 [0.280, 0.318] | 0.830 [0.810, 0.847] | 0.663 [0.634, 0.690] | 0.411 [0.391, 0.432] |
| six-head small ResNet, SGD, MGDA-LN | 0.557 [0.539, 0.576] | 0.369 [0.341, 0.399] | 0.770 [0.747, 0.793] | 0.643 [0.614, 0.673] | 0.469 [0.439, 0.498] |
| six-head small ResNet, SGD, MGDA-LGN | 0.588 [0.572, 0.604] | 0.447 [0.422, 0.472] | 0.747 [0.727, 0.767] | 0.665 [0.644, 0.688] | 0.535 [0.512, 0.557] |
| six-head small ResNet, SGD, SVD-PGA | 0.606 [0.586, 0.627] | 0.457 [0.427, 0.487] | 0.773 [0.744, 0.798] | 0.693 [0.665, 0.723] | 0.551 [0.523, 0.579] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.560 [0.543, 0.576] | 0.338 [0.316, 0.364] | 0.810 [0.787, 0.830] | 0.667 [0.636, 0.698] | 0.449 [0.423, 0.474] |
| six-head small ResNet, SGD, UPGrad | 0.579 [0.561, 0.596] | 0.359 [0.333, 0.384] | 0.827 [0.804, 0.847] | 0.700 [0.670, 0.731] | 0.474 [0.449, 0.500] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 208 | 188 | 110 | 242 |
| six-head small ResNet, SGD, MGDA | 209 | 187 | 111 | 241 |
| six-head small ResNet, SGD, MGDA-GN | 118 | 278 | 60 | 292 |
| six-head small ResNet, SGD, MGDA-LN | 146 | 250 | 81 | 271 |
| six-head small ResNet, SGD, MGDA-LGN | 177 | 219 | 89 | 263 |
| six-head small ResNet, SGD, SVD-PGA | 181 | 215 | 80 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 134 | 262 | 67 | 285 |
| six-head small ResNet, SGD, UPGrad | 142 | 254 | 61 | 291 |
