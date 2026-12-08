# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, LS | 0.906 [0.894, 0.918] |
| six-head small ResNet, SGD, MGDA | 0.854 [0.838, 0.870] |
| six-head small ResNet, SGD, MGDA-GN | 0.876 [0.860, 0.890] |
| six-head small ResNet, SGD, MGDA-LN | 0.885 [0.870, 0.899] |
| six-head small ResNet, SGD, MGDA-LGN | 0.876 [0.861, 0.890] |
| six-head small ResNet, SGD, SVD-PGA | 0.880 [0.865, 0.895] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.881 [0.866, 0.895] |
| six-head small ResNet, SGD, UPGrad | 0.896 [0.884, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 0.935 | 0.939 |
| six-head small ResNet, SGD, LS | Cab Franc | 0.916 | 0.861 |
| six-head small ResNet, SGD, LS | Chardonnay | 0.984 | 0.939 |
| six-head small ResNet, SGD, LS | Vidal | 0.788 | 0.883 |
| six-head small ResNet, SGD, MGDA | Baco | 0.968 | 0.972 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0.740 | 0.781 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0.968 | 0.896 |
| six-head small ResNet, SGD, MGDA | Vidal | 0.740 | 0.758 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 0.952 | 0.955 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0.856 | 0.799 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0.952 | 0.948 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 0.744 | 0.802 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 0.996 | 0.908 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0.712 | 0.962 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0.984 | 0.925 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 0.848 | 0.771 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 0.944 | 0.944 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0.808 | 0.849 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0.952 | 0.944 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 0.800 | 0.769 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.972 | 0.960 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.820 | 0.810 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.952 | 0.964 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.776 | 0.785 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.968 | 0.972 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.822 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.941 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.788 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.967 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.848 | 0.835 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.988 | 0.965 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.816 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | Baco | 232 | 0 | 11 | 5 |
| six-head small ResNet, SGD, LS | Cab Franc | 0 | 229 | 2 | 19 |
| six-head small ResNet, SGD, LS | Chardonnay | 0 | 2 | 246 | 2 |
| six-head small ResNet, SGD, LS | Vidal | 15 | 35 | 3 | 197 |
| six-head small ResNet, SGD, MGDA | Baco | 240 | 0 | 6 | 2 |
| six-head small ResNet, SGD, MGDA | Cab Franc | 0 | 185 | 15 | 50 |
| six-head small ResNet, SGD, MGDA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, MGDA | Vidal | 7 | 51 | 7 | 185 |
| six-head small ResNet, SGD, MGDA-GN | Baco | 236 | 0 | 9 | 3 |
| six-head small ResNet, SGD, MGDA-GN | Cab Franc | 0 | 214 | 3 | 33 |
| six-head small ResNet, SGD, MGDA-GN | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, MGDA-GN | Vidal | 11 | 52 | 1 | 186 |
| six-head small ResNet, SGD, MGDA-LN | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, SGD, MGDA-LN | Cab Franc | 0 | 178 | 14 | 58 |
| six-head small ResNet, SGD, MGDA-LN | Chardonnay | 0 | 0 | 246 | 4 |
| six-head small ResNet, SGD, MGDA-LN | Vidal | 25 | 7 | 6 | 212 |
| six-head small ResNet, SGD, MGDA-LGN | Baco | 234 | 0 | 8 | 6 |
| six-head small ResNet, SGD, MGDA-LGN | Cab Franc | 0 | 202 | 5 | 43 |
| six-head small ResNet, SGD, MGDA-LGN | Chardonnay | 0 | 1 | 238 | 11 |
| six-head small ResNet, SGD, MGDA-LGN | Vidal | 14 | 35 | 1 | 200 |
| six-head small ResNet, SGD, SVD-PGA | Baco | 241 | 0 | 5 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 205 | 3 | 42 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 2 | 238 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 9 | 46 | 1 | 194 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 240 | 0 | 6 | 2 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 5 | 42 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 239 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 7 | 42 | 4 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 8 | 5 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 212 | 1 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, SGD, UPGrad | Vidal | 8 | 42 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.594 [0.583, 0.603] | 0.671 [0.647, 0.690] | 0.554 [0.544, 0.564] | 0.437 [0.427, 0.447] | 0.529 [0.516, 0.542] |
| six-head small ResNet, SGD, MGDA | 0.566 [0.551, 0.582] | 0.643 [0.616, 0.667] | 0.525 [0.505, 0.546] | 0.412 [0.398, 0.426] | 0.502 [0.485, 0.519] |
| six-head small ResNet, SGD, MGDA-GN | 0.604 [0.586, 0.623] | 0.808 [0.773, 0.843] | 0.499 [0.475, 0.523] | 0.455 [0.440, 0.470] | 0.582 [0.563, 0.601] |
| six-head small ResNet, SGD, MGDA-LN | 0.626 [0.612, 0.639] | 0.631 [0.608, 0.655] | 0.623 [0.609, 0.639] | 0.464 [0.450, 0.478] | 0.535 [0.518, 0.551] |
| six-head small ResNet, SGD, MGDA-LGN | 0.588 [0.564, 0.611] | 0.655 [0.616, 0.698] | 0.554 [0.525, 0.582] | 0.432 [0.410, 0.453] | 0.520 [0.494, 0.548] |
| six-head small ResNet, SGD, SVD-PGA | 0.572 [0.553, 0.591] | 0.808 [0.773, 0.839] | 0.450 [0.428, 0.473] | 0.432 [0.418, 0.447] | 0.563 [0.543, 0.582] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.574, 0.608] | 0.871 [0.843, 0.894] | 0.446 [0.424, 0.471] | 0.448 [0.436, 0.461] | 0.592 [0.577, 0.607] |
| six-head small ResNet, SGD, UPGrad | 0.583 [0.566, 0.599] | 0.765 [0.737, 0.792] | 0.489 [0.469, 0.509] | 0.436 [0.423, 0.450] | 0.556 [0.538, 0.573] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 84 | 220 | 273 |
| six-head small ResNet, SGD, MGDA | 164 | 91 | 234 | 259 |
| six-head small ResNet, SGD, MGDA-GN | 206 | 49 | 247 | 246 |
| six-head small ResNet, SGD, MGDA-LN | 161 | 94 | 186 | 307 |
| six-head small ResNet, SGD, MGDA-LGN | 167 | 88 | 220 | 273 |
| six-head small ResNet, SGD, SVD-PGA | 206 | 49 | 271 | 222 |
| six-head small ResNet, SGD, OSNMF-PGA | 222 | 33 | 273 | 220 |
| six-head small ResNet, SGD, UPGrad | 195 | 60 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.642 [0.631, 0.653] | 0.668 [0.645, 0.688] | 0.633 [0.620, 0.646] | 0.386 [0.374, 0.397] | 0.489 [0.475, 0.502] |
| six-head small ResNet, SGD, MGDA | 0.666 [0.653, 0.679] | 0.641 [0.613, 0.668] | 0.675 [0.660, 0.690] | 0.405 [0.391, 0.420] | 0.496 [0.479, 0.514] |
| six-head small ResNet, SGD, MGDA-GN | 0.688 [0.672, 0.703] | 0.805 [0.770, 0.836] | 0.648 [0.629, 0.666] | 0.441 [0.425, 0.457] | 0.570 [0.549, 0.589] |
| six-head small ResNet, SGD, MGDA-LN | 0.715 [0.705, 0.725] | 0.629 [0.605, 0.652] | 0.745 [0.735, 0.756] | 0.460 [0.446, 0.474] | 0.531 [0.514, 0.548] |
| six-head small ResNet, SGD, MGDA-LGN | 0.657 [0.637, 0.677] | 0.652 [0.609, 0.691] | 0.659 [0.636, 0.681] | 0.398 [0.376, 0.420] | 0.494 [0.467, 0.519] |
| six-head small ResNet, SGD, SVD-PGA | 0.668 [0.652, 0.684] | 0.805 [0.773, 0.836] | 0.621 [0.604, 0.639] | 0.423 [0.408, 0.438] | 0.555 [0.535, 0.574] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.681 [0.666, 0.695] | 0.867 [0.840, 0.891] | 0.617 [0.600, 0.633] | 0.439 [0.425, 0.452] | 0.583 [0.566, 0.597] |
| six-head small ResNet, SGD, UPGrad | 0.636 [0.622, 0.649] | 0.762 [0.734, 0.789] | 0.593 [0.577, 0.608] | 0.392 [0.380, 0.404] | 0.518 [0.501, 0.534] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 171 | 85 | 272 | 470 |
| six-head small ResNet, SGD, MGDA | 164 | 92 | 241 | 501 |
| six-head small ResNet, SGD, MGDA-GN | 206 | 50 | 261 | 481 |
| six-head small ResNet, SGD, MGDA-LN | 161 | 95 | 189 | 553 |
| six-head small ResNet, SGD, MGDA-LGN | 167 | 89 | 253 | 489 |
| six-head small ResNet, SGD, SVD-PGA | 206 | 50 | 281 | 461 |
| six-head small ResNet, SGD, OSNMF-PGA | 222 | 34 | 284 | 458 |
| six-head small ResNet, SGD, UPGrad | 195 | 61 | 302 | 440 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.684 [0.671, 0.697] | 0.672 [0.655, 0.689] | 0.706 [0.687, 0.723] | 0.801 [0.791, 0.812] | 0.731 [0.718, 0.743] |
| six-head small ResNet, SGD, MGDA | 0.685 [0.673, 0.698] | 0.694 [0.680, 0.708] | 0.670 [0.648, 0.695] | 0.788 [0.777, 0.800] | 0.738 [0.727, 0.749] |
| six-head small ResNet, SGD, MGDA-GN | 0.674 [0.660, 0.688] | 0.656 [0.637, 0.673] | 0.706 [0.684, 0.729] | 0.798 [0.784, 0.812] | 0.720 [0.706, 0.734] |
| six-head small ResNet, SGD, MGDA-LN | 0.681 [0.664, 0.699] | 0.647 [0.625, 0.667] | 0.742 [0.715, 0.773] | 0.816 [0.799, 0.834] | 0.722 [0.704, 0.738] |
| six-head small ResNet, SGD, MGDA-LGN | 0.674 [0.661, 0.687] | 0.619 [0.601, 0.634] | 0.773 [0.753, 0.792] | 0.828 [0.815, 0.841] | 0.708 [0.694, 0.721] |
| six-head small ResNet, SGD, SVD-PGA | 0.685 [0.672, 0.698] | 0.639 [0.622, 0.655] | 0.767 [0.748, 0.787] | 0.829 [0.815, 0.842] | 0.722 [0.708, 0.734] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.686 [0.673, 0.698] | 0.645 [0.630, 0.661] | 0.759 [0.740, 0.778] | 0.825 [0.812, 0.838] | 0.724 [0.711, 0.736] |
| six-head small ResNet, SGD, UPGrad | 0.678 [0.664, 0.692] | 0.656 [0.637, 0.673] | 0.717 [0.695, 0.740] | 0.804 [0.791, 0.817] | 0.723 [0.708, 0.736] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 428 | 209 | 106 | 255 |
| six-head small ResNet, SGD, MGDA | 442 | 195 | 119 | 242 |
| six-head small ResNet, SGD, MGDA-GN | 418 | 219 | 106 | 255 |
| six-head small ResNet, SGD, MGDA-LN | 412 | 225 | 93 | 268 |
| six-head small ResNet, SGD, MGDA-LGN | 394 | 243 | 82 | 279 |
| six-head small ResNet, SGD, SVD-PGA | 407 | 230 | 84 | 277 |
| six-head small ResNet, SGD, OSNMF-PGA | 411 | 226 | 87 | 274 |
| six-head small ResNet, SGD, UPGrad | 418 | 219 | 102 | 259 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 0.594 [0.578, 0.610] | 0.477 [0.452, 0.503] | 0.724 [0.705, 0.741] | 0.661 [0.641, 0.680] | 0.554 [0.531, 0.576] |
| six-head small ResNet, SGD, MGDA | 0.594 [0.578, 0.610] | 0.510 [0.487, 0.533] | 0.688 [0.665, 0.710] | 0.647 [0.628, 0.667] | 0.571 [0.550, 0.590] |
| six-head small ResNet, SGD, MGDA-GN | 0.586 [0.568, 0.603] | 0.465 [0.439, 0.490] | 0.722 [0.699, 0.747] | 0.652 [0.631, 0.676] | 0.543 [0.521, 0.564] |
| six-head small ResNet, SGD, MGDA-LN | 0.591 [0.568, 0.614] | 0.442 [0.409, 0.477] | 0.759 [0.730, 0.790] | 0.673 [0.642, 0.706] | 0.534 [0.502, 0.565] |
| six-head small ResNet, SGD, MGDA-LGN | 0.586 [0.570, 0.602] | 0.404 [0.381, 0.429] | 0.790 [0.770, 0.812] | 0.684 [0.659, 0.709] | 0.508 [0.486, 0.532] |
| six-head small ResNet, SGD, SVD-PGA | 0.602 [0.586, 0.616] | 0.439 [0.417, 0.462] | 0.784 [0.764, 0.804] | 0.696 [0.673, 0.719] | 0.539 [0.516, 0.560] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.602 [0.587, 0.616] | 0.447 [0.424, 0.470] | 0.776 [0.756, 0.795] | 0.691 [0.670, 0.713] | 0.543 [0.522, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.590 [0.572, 0.607] | 0.465 [0.439, 0.492] | 0.730 [0.707, 0.753] | 0.659 [0.636, 0.681] | 0.545 [0.522, 0.569] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, LS | 189 | 207 | 97 | 255 |
| six-head small ResNet, SGD, MGDA | 202 | 194 | 110 | 242 |
| six-head small ResNet, SGD, MGDA-GN | 184 | 212 | 98 | 254 |
| six-head small ResNet, SGD, MGDA-LN | 175 | 221 | 85 | 267 |
| six-head small ResNet, SGD, MGDA-LGN | 160 | 236 | 74 | 278 |
| six-head small ResNet, SGD, SVD-PGA | 174 | 222 | 76 | 276 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 219 | 79 | 273 |
| six-head small ResNet, SGD, UPGrad | 184 | 212 | 95 | 257 |
