# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.891 [0.878, 0.904] |
| six-head CNN, SGD, MGDA | 0.872 [0.858, 0.885] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.976 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.860 | 0.782 |
| six-head CNN, SGD, LS | Chardonnay | 0.948 | 0.979 |
| six-head CNN, SGD, LS | Vidal | 0.780 | 0.816 |
| six-head CNN, SGD, MGDA | Baco | 0.980 | 0.988 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.816 | 0.776 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.968 | 0.942 |
| six-head CNN, SGD, MGDA | Vidal | 0.724 | 0.780 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 242 | 4 | 1 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 215 | 4 | 31 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 237 | 12 |
| six-head CNN, SGD, LS | Vidal | 0 | 55 | 0 | 195 |
| six-head CNN, SGD, MGDA | Baco | 243 | 0 | 3 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 204 | 5 | 41 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 3 | 59 | 7 | 181 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.610 [0.595, 0.626] | 0.706 [0.678, 0.733] | 0.560 [0.544, 0.578] | 0.453 [0.439, 0.468] | 0.552 [0.535, 0.570] |
| six-head CNN, SGD, MGDA | 0.568 [0.551, 0.586] | 0.722 [0.682, 0.761] | 0.489 [0.471, 0.509] | 0.422 [0.407, 0.437] | 0.533 [0.510, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 75 | 217 | 276 |
| six-head CNN, SGD, MGDA | 184 | 71 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.659 [0.647, 0.671] | 0.703 [0.672, 0.730] | 0.644 [0.631, 0.658] | 0.405 [0.392, 0.419] | 0.514 [0.496, 0.531] |
| six-head CNN, SGD, MGDA | 0.635 [0.620, 0.650] | 0.719 [0.680, 0.758] | 0.606 [0.592, 0.621] | 0.387 [0.371, 0.401] | 0.503 [0.482, 0.524] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 76 | 264 | 478 |
| six-head CNN, SGD, MGDA | 184 | 72 | 292 | 450 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.687 [0.677, 0.696] | 0.650 [0.639, 0.661] | 0.753 [0.734, 0.773] | 0.823 [0.812, 0.834] | 0.726 [0.718, 0.735] |
| six-head CNN, SGD, MGDA | 0.674 [0.662, 0.686] | 0.639 [0.623, 0.655] | 0.737 [0.717, 0.759] | 0.811 [0.799, 0.823] | 0.715 [0.703, 0.726] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 414 | 223 | 89 | 272 |
| six-head CNN, SGD, MGDA | 407 | 230 | 95 | 266 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.599 [0.588, 0.610] | 0.444 [0.432, 0.460] | 0.773 [0.756, 0.790] | 0.688 [0.669, 0.705] | 0.540 [0.527, 0.553] |
| six-head CNN, SGD, MGDA | 0.587 [0.571, 0.603] | 0.439 [0.417, 0.462] | 0.753 [0.730, 0.776] | 0.667 [0.644, 0.691] | 0.530 [0.509, 0.551] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 220 | 80 | 272 |
| six-head CNN, SGD, MGDA | 174 | 222 | 87 | 265 |
