# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.884 [0.870, 0.897] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.882 [0.868, 0.894] |
| six-head small ResNet, SGD, UPGrad | 0.904 [0.892, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.960 | 0.983 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.824 | 0.808 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.964 | 0.949 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.788 | 0.798 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.956 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.828 | 0.796 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.941 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.798 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.968 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.892 | 0.817 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.956 | 0.956 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.851 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 238 | 0 | 8 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 206 | 4 | 40 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 4 | 48 | 1 | 197 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 237 | 0 | 10 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 207 | 4 | 39 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 239 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 52 | 1 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 240 | 0 | 7 | 1 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 223 | 4 | 23 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 239 | 11 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 50 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.544 [0.523, 0.566] | 0.706 [0.667, 0.741] | 0.460 [0.434, 0.487] | 0.404 [0.387, 0.421] | 0.514 [0.492, 0.535] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.529 [0.508, 0.551] | 0.706 [0.667, 0.745] | 0.438 [0.414, 0.465] | 0.394 [0.377, 0.411] | 0.506 [0.482, 0.529] |
| six-head small ResNet, SGD, UPGrad | 0.592 [0.575, 0.610] | 0.698 [0.675, 0.725] | 0.538 [0.515, 0.560] | 0.438 [0.424, 0.454] | 0.539 [0.522, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 180 | 75 | 266 | 227 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 75 | 277 | 216 |
| six-head small ResNet, SGD, UPGrad | 178 | 77 | 228 | 265 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.611 [0.593, 0.629] | 0.703 [0.664, 0.738] | 0.580 [0.558, 0.601] | 0.366 [0.349, 0.383] | 0.481 [0.459, 0.503] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.596 [0.577, 0.614] | 0.703 [0.664, 0.742] | 0.559 [0.539, 0.581] | 0.355 [0.338, 0.371] | 0.472 [0.449, 0.494] |
| six-head small ResNet, SGD, UPGrad | 0.658 [0.642, 0.674] | 0.695 [0.672, 0.723] | 0.646 [0.627, 0.663] | 0.404 [0.388, 0.420] | 0.511 [0.494, 0.529] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 180 | 76 | 312 | 430 |
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 76 | 327 | 415 |
| six-head small ResNet, SGD, UPGrad | 178 | 78 | 263 | 479 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.693 [0.679, 0.707] | 0.666 [0.648, 0.681] | 0.742 [0.720, 0.765] | 0.820 [0.806, 0.834] | 0.735 [0.721, 0.748] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.674 [0.658, 0.690] | 0.686 [0.667, 0.705] | 0.654 [0.626, 0.681] | 0.778 [0.763, 0.793] | 0.729 [0.715, 0.743] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.656, 0.679] | 0.628 [0.612, 0.642] | 0.740 [0.720, 0.759] | 0.810 [0.798, 0.822] | 0.707 [0.695, 0.719] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 424 | 213 | 93 | 268 |
| six-head small ResNet, SGD, OSNMF-PGA | 437 | 200 | 125 | 236 |
| six-head small ResNet, SGD, UPGrad | 400 | 237 | 94 | 267 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.610 [0.592, 0.627] | 0.477 [0.452, 0.503] | 0.759 [0.736, 0.781] | 0.690 [0.667, 0.713] | 0.564 [0.542, 0.586] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.587 [0.566, 0.607] | 0.513 [0.485, 0.540] | 0.670 [0.639, 0.699] | 0.636 [0.612, 0.660] | 0.568 [0.543, 0.591] |
| six-head small ResNet, SGD, UPGrad | 0.571 [0.555, 0.586] | 0.407 [0.384, 0.429] | 0.756 [0.736, 0.776] | 0.652 [0.629, 0.673] | 0.501 [0.478, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 189 | 207 | 85 | 267 |
| six-head small ResNet, SGD, OSNMF-PGA | 203 | 193 | 116 | 236 |
| six-head small ResNet, SGD, UPGrad | 161 | 235 | 86 | 266 |
