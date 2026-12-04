# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.843 [0.826, 0.860] |
| six-head CNN, SGD, MGDA | 0.845 [0.828, 0.861] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.940 |
| six-head CNN, SGD, LS | Cab Franc | 0.732 | 0.810 |
| six-head CNN, SGD, LS | Chardonnay | 0.916 | 0.923 |
| six-head CNN, SGD, LS | Vidal | 0.768 | 0.706 |
| six-head CNN, SGD, MGDA | Baco | 0.927 | 0.966 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.888 | 0.779 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.876 | 0.916 |
| six-head CNN, SGD, MGDA | Vidal | 0.688 | 0.729 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 4 | 7 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 183 | 7 | 60 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 8 | 229 | 13 |
| six-head CNN, SGD, LS | Vidal | 15 | 35 | 8 | 192 |
| six-head CNN, SGD, MGDA | Baco | 230 | 0 | 5 | 13 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 222 | 2 | 26 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 6 | 219 | 25 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 57 | 13 | 172 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.592 [0.576, 0.608] | 0.580 [0.553, 0.608] | 0.598 [0.578, 0.619] | 0.428 [0.412, 0.445] | 0.493 [0.474, 0.512] |
| six-head CNN, SGD, MGDA | 0.587 [0.571, 0.602] | 0.557 [0.529, 0.580] | 0.602 [0.584, 0.621] | 0.420 [0.404, 0.436] | 0.479 [0.460, 0.496] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 107 | 198 | 295 |
| six-head CNN, SGD, MGDA | 142 | 113 | 196 | 297 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.648 [0.633, 0.662] | 0.578 [0.551, 0.605] | 0.673 [0.655, 0.691] | 0.379 [0.361, 0.395] | 0.457 [0.437, 0.476] |
| six-head CNN, SGD, MGDA | 0.668 [0.654, 0.682] | 0.555 [0.527, 0.578] | 0.708 [0.690, 0.724] | 0.396 [0.378, 0.413] | 0.462 [0.443, 0.479] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 148 | 108 | 243 | 499 |
| six-head CNN, SGD, MGDA | 142 | 114 | 217 | 525 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.674 [0.660, 0.688] | 0.661 [0.642, 0.680] | 0.698 [0.679, 0.717] | 0.794 [0.783, 0.806] | 0.722 [0.708, 0.735] |
| six-head CNN, SGD, MGDA | 0.660 [0.646, 0.674] | 0.644 [0.628, 0.661] | 0.690 [0.665, 0.715] | 0.785 [0.771, 0.800] | 0.708 [0.694, 0.721] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 421 | 216 | 109 | 252 |
| six-head CNN, SGD, MGDA | 410 | 227 | 112 | 249 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.584 [0.567, 0.603] | 0.470 [0.439, 0.500] | 0.713 [0.693, 0.733] | 0.648 [0.627, 0.670] | 0.545 [0.519, 0.570] |
| six-head CNN, SGD, MGDA | 0.563 [0.545, 0.582] | 0.437 [0.414, 0.462] | 0.705 [0.676, 0.733] | 0.625 [0.599, 0.650] | 0.514 [0.492, 0.537] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 186 | 210 | 101 | 251 |
| six-head CNN, SGD, MGDA | 173 | 223 | 104 | 248 |
