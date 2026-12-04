# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.855 [0.840, 0.869] |
| six-head CNN, SGD, MGDA | 0.839 [0.821, 0.856] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.887 | 0.969 |
| six-head CNN, SGD, LS | Cab Franc | 0.764 | 0.816 |
| six-head CNN, SGD, LS | Chardonnay | 0.988 | 0.888 |
| six-head CNN, SGD, LS | Vidal | 0.780 | 0.753 |
| six-head CNN, SGD, MGDA | Baco | 0.944 | 0.987 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.716 | 0.737 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.940 | 0.967 |
| six-head CNN, SGD, MGDA | Vidal | 0.756 | 0.687 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 220 | 0 | 23 | 5 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 191 | 2 | 57 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 247 | 2 |
| six-head CNN, SGD, LS | Vidal | 7 | 42 | 6 | 195 |
| six-head CNN, SGD, MGDA | Baco | 234 | 0 | 0 | 14 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 179 | 8 | 63 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 5 | 235 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 2 | 59 | 0 | 189 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.644 [0.628, 0.659] | 0.624 [0.600, 0.647] | 0.655 [0.635, 0.675] | 0.483 [0.465, 0.500] | 0.545 [0.526, 0.562] |
| six-head CNN, SGD, MGDA | 0.608 [0.594, 0.622] | 0.529 [0.506, 0.553] | 0.649 [0.633, 0.665] | 0.438 [0.422, 0.454] | 0.480 [0.461, 0.497] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 159 | 96 | 170 | 323 |
| six-head CNN, SGD, MGDA | 135 | 120 | 173 | 320 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.727 [0.715, 0.740] | 0.621 [0.594, 0.645] | 0.764 [0.749, 0.779] | 0.476 [0.459, 0.494] | 0.539 [0.520, 0.557] |
| six-head CNN, SGD, MGDA | 0.691 [0.678, 0.703] | 0.527 [0.504, 0.551] | 0.748 [0.733, 0.761] | 0.419 [0.402, 0.437] | 0.467 [0.449, 0.485] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 159 | 97 | 175 | 567 |
| six-head CNN, SGD, MGDA | 135 | 121 | 187 | 555 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.655 [0.641, 0.668] | 0.626 [0.611, 0.641] | 0.706 [0.681, 0.734] | 0.790 [0.775, 0.806] | 0.699 [0.686, 0.710] |
| six-head CNN, SGD, MGDA | 0.696 [0.679, 0.713] | 0.736 [0.717, 0.755] | 0.626 [0.596, 0.657] | 0.776 [0.762, 0.791] | 0.756 [0.741, 0.770] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 399 | 238 | 106 | 255 |
| six-head CNN, SGD, MGDA | 469 | 168 | 135 | 226 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.555 [0.537, 0.572] | 0.404 [0.381, 0.427] | 0.724 [0.696, 0.753] | 0.623 [0.595, 0.650] | 0.490 [0.467, 0.512] |
| six-head CNN, SGD, MGDA | 0.608 [0.586, 0.631] | 0.578 [0.548, 0.609] | 0.642 [0.611, 0.670] | 0.645 [0.622, 0.669] | 0.610 [0.586, 0.635] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 160 | 236 | 97 | 255 |
| six-head CNN, SGD, MGDA | 229 | 167 | 126 | 226 |
