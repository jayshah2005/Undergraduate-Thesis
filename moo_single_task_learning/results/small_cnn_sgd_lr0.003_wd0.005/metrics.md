# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.897 [0.883, 0.910] |
| six-head CNN, SGD, MGDA | 0.880 [0.865, 0.894] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.911 | 0.911 |
| six-head CNN, SGD, LS | Cab Franc | 0.892 | 0.885 |
| six-head CNN, SGD, LS | Chardonnay | 0.980 | 0.939 |
| six-head CNN, SGD, LS | Vidal | 0.804 | 0.848 |
| six-head CNN, SGD, MGDA | Baco | 0.996 | 0.996 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.836 | 0.760 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.904 | 0.974 |
| six-head CNN, SGD, MGDA | Vidal | 0.784 | 0.807 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 226 | 0 | 14 | 8 |
| six-head CNN, SGD, LS | Cab Franc | 3 | 223 | 1 | 23 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 245 | 5 |
| six-head CNN, SGD, LS | Vidal | 19 | 29 | 1 | 201 |
| six-head CNN, SGD, MGDA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 209 | 3 | 38 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 15 | 226 | 9 |
| six-head CNN, SGD, MGDA | Vidal | 1 | 51 | 2 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.575 [0.560, 0.590] | 0.710 [0.686, 0.733] | 0.505 [0.487, 0.521] | 0.426 [0.413, 0.438] | 0.532 [0.517, 0.547] |
| six-head CNN, SGD, MGDA | 0.552 [0.533, 0.571] | 0.725 [0.682, 0.765] | 0.462 [0.444, 0.483] | 0.411 [0.395, 0.427] | 0.525 [0.501, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 181 | 74 | 244 | 249 |
| six-head CNN, SGD, MGDA | 185 | 70 | 265 | 228 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.678 [0.667, 0.689] | 0.707 [0.684, 0.730] | 0.668 [0.656, 0.681] | 0.424 [0.411, 0.436] | 0.530 [0.515, 0.545] |
| six-head CNN, SGD, MGDA | 0.639 [0.623, 0.656] | 0.723 [0.680, 0.766] | 0.611 [0.594, 0.627] | 0.390 [0.373, 0.408] | 0.507 [0.483, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 181 | 75 | 246 | 496 |
| six-head CNN, SGD, MGDA | 185 | 71 | 289 | 453 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.683 [0.670, 0.696] | 0.636 [0.620, 0.651] | 0.767 [0.745, 0.792] | 0.828 [0.814, 0.843] | 0.719 [0.706, 0.732] |
| six-head CNN, SGD, MGDA | 0.680 [0.669, 0.692] | 0.650 [0.636, 0.664] | 0.734 [0.715, 0.753] | 0.812 [0.800, 0.823] | 0.722 [0.711, 0.733] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 405 | 232 | 84 | 277 |
| six-head CNN, SGD, MGDA | 414 | 223 | 96 | 265 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.591 [0.574, 0.608] | 0.417 [0.391, 0.442] | 0.787 [0.761, 0.810] | 0.688 [0.660, 0.714] | 0.519 [0.495, 0.542] |
| six-head CNN, SGD, MGDA | 0.588 [0.574, 0.604] | 0.442 [0.419, 0.465] | 0.753 [0.733, 0.773] | 0.668 [0.647, 0.690] | 0.532 [0.511, 0.553] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 165 | 231 | 75 | 277 |
| six-head CNN, SGD, MGDA | 175 | 221 | 87 | 265 |
