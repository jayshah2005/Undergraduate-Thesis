# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.865 [0.849, 0.880] |
| six-head CNN, SGD, MGDA | 0.852 [0.835, 0.868] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.971 |
| six-head CNN, SGD, LS | Cab Franc | 0.772 | 0.791 |
| six-head CNN, SGD, LS | Chardonnay | 0.984 | 0.943 |
| six-head CNN, SGD, LS | Vidal | 0.748 | 0.751 |
| six-head CNN, SGD, MGDA | Baco | 0.944 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.792 | 0.767 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.952 | 0.926 |
| six-head CNN, SGD, MGDA | Vidal | 0.720 | 0.726 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 6 | 5 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 193 | 4 | 53 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 246 | 4 |
| six-head CNN, SGD, LS | Vidal | 7 | 51 | 5 | 187 |
| six-head CNN, SGD, MGDA | Baco | 234 | 0 | 5 | 9 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 198 | 1 | 51 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 4 | 238 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 56 | 13 | 180 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.631 [0.616, 0.646] | 0.604 [0.576, 0.631] | 0.645 [0.629, 0.661] | 0.468 [0.452, 0.485] | 0.527 [0.507, 0.546] |
| six-head CNN, SGD, MGDA | 0.579 [0.560, 0.599] | 0.518 [0.486, 0.549] | 0.611 [0.586, 0.637] | 0.407 [0.387, 0.430] | 0.456 [0.432, 0.480] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 154 | 101 | 175 | 318 |
| six-head CNN, SGD, MGDA | 132 | 123 | 192 | 301 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.708 [0.695, 0.721] | 0.602 [0.574, 0.629] | 0.745 [0.730, 0.759] | 0.449 [0.431, 0.467] | 0.514 [0.493, 0.534] |
| six-head CNN, SGD, MGDA | 0.674 [0.658, 0.690] | 0.516 [0.480, 0.547] | 0.729 [0.710, 0.747] | 0.396 [0.374, 0.419] | 0.448 [0.422, 0.473] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 154 | 102 | 189 | 553 |
| six-head CNN, SGD, MGDA | 132 | 124 | 201 | 541 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.665 [0.651, 0.679] | 0.612 [0.593, 0.630] | 0.759 [0.734, 0.784] | 0.818 [0.802, 0.834] | 0.700 [0.686, 0.714] |
| six-head CNN, SGD, MGDA | 0.689 [0.675, 0.703] | 0.680 [0.662, 0.697] | 0.706 [0.684, 0.731] | 0.803 [0.791, 0.817] | 0.736 [0.723, 0.750] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 390 | 247 | 87 | 274 |
| six-head CNN, SGD, MGDA | 433 | 204 | 106 | 255 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.570 [0.551, 0.588] | 0.386 [0.359, 0.412] | 0.776 [0.750, 0.801] | 0.659 [0.629, 0.689] | 0.487 [0.460, 0.513] |
| six-head CNN, SGD, MGDA | 0.603 [0.587, 0.620] | 0.497 [0.472, 0.523] | 0.722 [0.699, 0.744] | 0.668 [0.647, 0.692] | 0.570 [0.549, 0.593] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 153 | 243 | 79 | 273 |
| six-head CNN, SGD, MGDA | 197 | 199 | 98 | 254 |
