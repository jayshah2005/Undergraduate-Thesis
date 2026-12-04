# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.890 [0.876, 0.903] |
| six-head CNN, SGD, MGDA | 0.846 [0.830, 0.862] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.952 | 0.925 |
| six-head CNN, SGD, LS | Cab Franc | 0.824 | 0.892 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.904 |
| six-head CNN, SGD, LS | Vidal | 0.804 | 0.834 |
| six-head CNN, SGD, MGDA | Baco | 0.964 | 0.956 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.724 | 0.804 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.988 | 0.895 |
| six-head CNN, SGD, MGDA | Vidal | 0.708 | 0.717 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 236 | 0 | 11 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 206 | 10 | 34 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 19 | 25 | 5 | 201 |
| six-head CNN, SGD, MGDA | Baco | 239 | 0 | 7 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 181 | 4 | 65 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 247 | 3 |
| six-head CNN, SGD, MGDA | Vidal | 11 | 44 | 18 | 177 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.599 [0.586, 0.611] | 0.635 [0.616, 0.651] | 0.580 [0.562, 0.596] | 0.439 [0.427, 0.451] | 0.519 [0.506, 0.531] |
| six-head CNN, SGD, MGDA | 0.575 [0.556, 0.594] | 0.510 [0.471, 0.549] | 0.609 [0.586, 0.631] | 0.402 [0.380, 0.424] | 0.450 [0.422, 0.477] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 162 | 93 | 207 | 286 |
| six-head CNN, SGD, MGDA | 130 | 125 | 193 | 300 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.697 [0.687, 0.707] | 0.633 [0.613, 0.648] | 0.720 [0.708, 0.732] | 0.438 [0.425, 0.450] | 0.518 [0.504, 0.529] |
| six-head CNN, SGD, MGDA | 0.613 [0.595, 0.633] | 0.508 [0.473, 0.547] | 0.650 [0.628, 0.671] | 0.333 [0.312, 0.355] | 0.402 [0.376, 0.429] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 162 | 94 | 208 | 534 |
| six-head CNN, SGD, MGDA | 130 | 126 | 260 | 482 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.661 [0.646, 0.675] | 0.584 [0.564, 0.603] | 0.798 [0.778, 0.817] | 0.836 [0.822, 0.849] | 0.688 [0.671, 0.703] |
| six-head CNN, SGD, MGDA | 0.695 [0.680, 0.710] | 0.739 [0.722, 0.757] | 0.618 [0.590, 0.645] | 0.773 [0.760, 0.788] | 0.756 [0.743, 0.769] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 372 | 265 | 73 | 288 |
| six-head CNN, SGD, MGDA | 471 | 166 | 138 | 223 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.578 [0.561, 0.592] | 0.366 [0.341, 0.391] | 0.815 [0.798, 0.835] | 0.690 [0.664, 0.716] | 0.479 [0.453, 0.502] |
| six-head CNN, SGD, MGDA | 0.616 [0.598, 0.635] | 0.604 [0.578, 0.629] | 0.631 [0.602, 0.659] | 0.648 [0.627, 0.668] | 0.625 [0.605, 0.645] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 145 | 251 | 65 | 287 |
| six-head CNN, SGD, MGDA | 239 | 157 | 130 | 222 |
