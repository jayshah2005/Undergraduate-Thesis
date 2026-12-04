# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.908 [0.897, 0.919] |
| six-head CNN, SGD, MGDA | 0.871 [0.854, 0.887] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 1.000 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.860 | 0.805 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.996 |
| six-head CNN, SGD, LS | Vidal | 0.792 | 0.835 |
| six-head CNN, SGD, MGDA | Baco | 0.960 | 0.971 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.772 | 0.828 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.964 | 0.923 |
| six-head CNN, SGD, MGDA | Vidal | 0.788 | 0.761 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 248 | 0 | 0 | 0 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 215 | 1 | 34 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 0 | 52 | 0 | 198 |
| six-head CNN, SGD, MGDA | Baco | 238 | 0 | 7 | 3 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 193 | 6 | 51 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 0 | 241 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 40 | 7 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.632 [0.619, 0.646] | 0.647 [0.624, 0.671] | 0.625 [0.606, 0.641] | 0.471 [0.457, 0.486] | 0.545 [0.529, 0.562] |
| six-head CNN, SGD, MGDA | 0.583 [0.566, 0.602] | 0.486 [0.455, 0.518] | 0.633 [0.611, 0.655] | 0.407 [0.386, 0.429] | 0.443 [0.420, 0.467] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 90 | 185 | 308 |
| six-head CNN, SGD, MGDA | 124 | 131 | 181 | 312 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.716 [0.704, 0.727] | 0.645 [0.621, 0.668] | 0.741 [0.728, 0.755] | 0.462 [0.446, 0.478] | 0.538 [0.522, 0.555] |
| six-head CNN, SGD, MGDA | 0.662 [0.646, 0.677] | 0.484 [0.457, 0.516] | 0.724 [0.705, 0.743] | 0.377 [0.356, 0.398] | 0.424 [0.401, 0.448] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 91 | 192 | 550 |
| six-head CNN, SGD, MGDA | 124 | 132 | 205 | 537 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.687 [0.678, 0.695] | 0.659 [0.648, 0.669] | 0.737 [0.723, 0.751] | 0.816 [0.806, 0.824] | 0.729 [0.721, 0.737] |
| six-head CNN, SGD, MGDA | 0.670 [0.655, 0.684] | 0.633 [0.614, 0.650] | 0.737 [0.715, 0.759] | 0.809 [0.796, 0.823] | 0.710 [0.695, 0.724] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 420 | 217 | 95 | 266 |
| six-head CNN, SGD, MGDA | 403 | 234 | 95 | 266 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.596 [0.586, 0.607] | 0.455 [0.439, 0.470] | 0.756 [0.739, 0.770] | 0.677 [0.662, 0.693] | 0.544 [0.530, 0.558] |
| six-head CNN, SGD, MGDA | 0.586 [0.568, 0.604] | 0.437 [0.409, 0.465] | 0.753 [0.730, 0.776] | 0.665 [0.641, 0.691] | 0.527 [0.502, 0.552] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 216 | 86 | 266 |
| six-head CNN, SGD, MGDA | 173 | 223 | 87 | 265 |
