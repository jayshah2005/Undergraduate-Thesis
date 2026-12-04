# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.900 [0.888, 0.912] |
| six-head CNN, SGD, MGDA | 0.872 [0.857, 0.887] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.988 | 0.965 |
| six-head CNN, SGD, LS | Cab Franc | 0.832 | 0.835 |
| six-head CNN, SGD, LS | Chardonnay | 0.984 | 0.976 |
| six-head CNN, SGD, LS | Vidal | 0.796 | 0.819 |
| six-head CNN, SGD, MGDA | Baco | 1.000 | 0.969 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.736 | 0.814 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.917 |
| six-head CNN, SGD, MGDA | Vidal | 0.780 | 0.777 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 245 | 0 | 0 | 3 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 208 | 4 | 38 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 246 | 3 |
| six-head CNN, SGD, LS | Vidal | 9 | 40 | 2 | 199 |
| six-head CNN, SGD, MGDA | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 184 | 16 | 50 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 1 | 243 | 6 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 41 | 6 | 195 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.603 [0.588, 0.618] | 0.682 [0.655, 0.706] | 0.562 [0.544, 0.578] | 0.446 [0.433, 0.459] | 0.540 [0.523, 0.556] |
| six-head CNN, SGD, MGDA | 0.553 [0.536, 0.571] | 0.627 [0.592, 0.663] | 0.515 [0.497, 0.535] | 0.401 [0.384, 0.417] | 0.489 [0.467, 0.510] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 81 | 216 | 277 |
| six-head CNN, SGD, MGDA | 160 | 95 | 239 | 254 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.694 [0.682, 0.706] | 0.680 [0.652, 0.703] | 0.699 [0.686, 0.713] | 0.438 [0.423, 0.453] | 0.533 [0.515, 0.550] |
| six-head CNN, SGD, MGDA | 0.629 [0.614, 0.643] | 0.625 [0.594, 0.660] | 0.631 [0.615, 0.646] | 0.369 [0.352, 0.385] | 0.464 [0.443, 0.485] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 174 | 82 | 223 | 519 |
| six-head CNN, SGD, MGDA | 160 | 96 | 274 | 468 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.689 [0.676, 0.702] | 0.642 [0.625, 0.658] | 0.773 [0.748, 0.798] | 0.833 [0.818, 0.849] | 0.725 [0.712, 0.738] |
| six-head CNN, SGD, MGDA | 0.651 [0.636, 0.666] | 0.570 [0.549, 0.590] | 0.795 [0.773, 0.817] | 0.831 [0.814, 0.848] | 0.676 [0.660, 0.692] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 409 | 228 | 82 | 279 |
| six-head CNN, SGD, MGDA | 363 | 274 | 74 | 287 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.598 [0.580, 0.615] | 0.424 [0.399, 0.449] | 0.793 [0.770, 0.815] | 0.697 [0.669, 0.725] | 0.527 [0.503, 0.552] |
| six-head CNN, SGD, MGDA | 0.561 [0.543, 0.579] | 0.341 [0.313, 0.369] | 0.810 [0.787, 0.832] | 0.668 [0.635, 0.701] | 0.452 [0.421, 0.479] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 168 | 228 | 73 | 279 |
| six-head CNN, SGD, MGDA | 135 | 261 | 67 | 285 |
