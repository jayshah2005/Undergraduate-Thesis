# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.869 [0.855, 0.883] |
| six-head CNN, SGD, MGDA | 0.870 [0.854, 0.885] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.948 | 0.925 |
| six-head CNN, SGD, LS | Cab Franc | 0.780 | 0.844 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.964 |
| six-head CNN, SGD, LS | Vidal | 0.780 | 0.744 |
| six-head CNN, SGD, MGDA | Baco | 0.948 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.828 | 0.770 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.960 | 0.945 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.778 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 235 | 0 | 5 | 8 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 195 | 3 | 52 |
| six-head CNN, SGD, LS | Chardonnay | 1 | 0 | 242 | 7 |
| six-head CNN, SGD, LS | Vidal | 18 | 36 | 1 | 195 |
| six-head CNN, SGD, MGDA | Baco | 235 | 1 | 4 | 8 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 207 | 8 | 35 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 240 | 10 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 61 | 2 | 186 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.594 [0.579, 0.610] | 0.816 [0.792, 0.839] | 0.479 [0.458, 0.501] | 0.447 [0.436, 0.459] | 0.578 [0.564, 0.592] |
| six-head CNN, SGD, MGDA | 0.552 [0.535, 0.568] | 0.486 [0.455, 0.518] | 0.586 [0.566, 0.609] | 0.378 [0.360, 0.396] | 0.425 [0.403, 0.446] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 208 | 47 | 257 | 236 |
| six-head CNN, SGD, MGDA | 124 | 131 | 204 | 289 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.657 [0.640, 0.672] | 0.812 [0.789, 0.836] | 0.604 [0.584, 0.623] | 0.414 [0.400, 0.428] | 0.549 [0.532, 0.564] |
| six-head CNN, SGD, MGDA | 0.640 [0.625, 0.654] | 0.484 [0.453, 0.512] | 0.694 [0.677, 0.712] | 0.353 [0.333, 0.372] | 0.409 [0.386, 0.430] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 208 | 48 | 294 | 448 |
| six-head CNN, SGD, MGDA | 124 | 132 | 227 | 515 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.684 [0.672, 0.695] | 0.681 [0.669, 0.695] | 0.690 [0.670, 0.709] | 0.795 [0.784, 0.805] | 0.734 [0.724, 0.744] |
| six-head CNN, SGD, MGDA | 0.689 [0.676, 0.702] | 0.733 [0.717, 0.749] | 0.612 [0.587, 0.637] | 0.769 [0.758, 0.781] | 0.751 [0.739, 0.762] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 434 | 203 | 112 | 249 |
| six-head CNN, SGD, MGDA | 467 | 170 | 140 | 221 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.592 [0.578, 0.607] | 0.490 [0.470, 0.510] | 0.707 [0.688, 0.727] | 0.653 [0.635, 0.671] | 0.560 [0.542, 0.578] |
| six-head CNN, SGD, MGDA | 0.600 [0.583, 0.618] | 0.576 [0.553, 0.601] | 0.628 [0.602, 0.653] | 0.635 [0.617, 0.653] | 0.604 [0.586, 0.623] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 194 | 202 | 103 | 249 |
| six-head CNN, SGD, MGDA | 228 | 168 | 131 | 221 |
