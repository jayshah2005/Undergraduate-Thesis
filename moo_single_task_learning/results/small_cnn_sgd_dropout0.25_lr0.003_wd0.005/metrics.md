# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.910 [0.899, 0.921] |
| six-head CNN, SGD, MGDA | 0.853 [0.838, 0.869] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.956 | 0.956 |
| six-head CNN, SGD, LS | Cab Franc | 0.888 | 0.851 |
| six-head CNN, SGD, LS | Chardonnay | 0.988 | 0.972 |
| six-head CNN, SGD, LS | Vidal | 0.808 | 0.860 |
| six-head CNN, SGD, MGDA | Baco | 0.895 | 0.974 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.776 | 0.795 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.927 |
| six-head CNN, SGD, MGDA | Vidal | 0.768 | 0.727 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 237 | 0 | 5 | 6 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 222 | 2 | 26 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 2 | 247 | 1 |
| six-head CNN, SGD, LS | Vidal | 11 | 37 | 0 | 202 |
| six-head CNN, SGD, MGDA | Baco | 222 | 0 | 10 | 16 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 194 | 7 | 49 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 50 | 2 | 192 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.622 [0.608, 0.636] | 0.827 [0.800, 0.851] | 0.515 [0.499, 0.531] | 0.469 [0.458, 0.481] | 0.599 [0.583, 0.614] |
| six-head CNN, SGD, MGDA | 0.587 [0.571, 0.604] | 0.529 [0.494, 0.565] | 0.617 [0.600, 0.635] | 0.417 [0.398, 0.436] | 0.466 [0.442, 0.491] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 211 | 44 | 239 | 254 |
| six-head CNN, SGD, MGDA | 135 | 120 | 189 | 304 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.671 [0.657, 0.684] | 0.824 [0.797, 0.852] | 0.619 [0.602, 0.633] | 0.427 [0.414, 0.440] | 0.563 [0.547, 0.578] |
| six-head CNN, SGD, MGDA | 0.669 [0.654, 0.684] | 0.527 [0.492, 0.562] | 0.718 [0.702, 0.733] | 0.392 [0.372, 0.413] | 0.450 [0.425, 0.474] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 211 | 45 | 283 | 459 |
| six-head CNN, SGD, MGDA | 135 | 121 | 209 | 533 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.672 [0.658, 0.685] | 0.656 [0.639, 0.672] | 0.701 [0.679, 0.720] | 0.795 [0.782, 0.807] | 0.719 [0.705, 0.731] |
| six-head CNN, SGD, MGDA | 0.688 [0.676, 0.700] | 0.650 [0.634, 0.666] | 0.756 [0.740, 0.773] | 0.825 [0.814, 0.836] | 0.727 [0.715, 0.739] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 418 | 219 | 108 | 253 |
| six-head CNN, SGD, MGDA | 414 | 223 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.578 [0.561, 0.595] | 0.455 [0.429, 0.480] | 0.716 [0.696, 0.739] | 0.643 [0.622, 0.665] | 0.533 [0.510, 0.554] |
| six-head CNN, SGD, MGDA | 0.599 [0.584, 0.614] | 0.444 [0.422, 0.470] | 0.773 [0.756, 0.793] | 0.688 [0.668, 0.709] | 0.540 [0.519, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 180 | 216 | 100 | 252 |
| six-head CNN, SGD, MGDA | 176 | 220 | 80 | 272 |
