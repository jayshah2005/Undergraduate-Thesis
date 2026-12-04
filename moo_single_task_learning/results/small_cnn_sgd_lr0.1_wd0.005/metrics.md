# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.559 [0.544, 0.575] |
| six-head CNN, SGD, MGDA | 0.828 [0.809, 0.846] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.645 | 0.727 |
| six-head CNN, SGD, LS | Cab Franc | 0.560 | 0.500 |
| six-head CNN, SGD, LS | Chardonnay | 0.760 | 0.754 |
| six-head CNN, SGD, LS | Vidal | 0.272 | 0.276 |
| six-head CNN, SGD, MGDA | Baco | 0.948 | 0.975 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.736 | 0.748 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.900 | 0.945 |
| six-head CNN, SGD, MGDA | Vidal | 0.728 | 0.667 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 160 | 4 | 0 | 84 |
| six-head CNN, SGD, LS | Cab Franc | 11 | 140 | 46 | 53 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 19 | 190 | 41 |
| six-head CNN, SGD, LS | Vidal | 49 | 117 | 16 | 68 |
| six-head CNN, SGD, MGDA | Baco | 235 | 0 | 4 | 9 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 184 | 3 | 63 |
| six-head CNN, SGD, MGDA | Chardonnay | 2 | 4 | 225 | 19 |
| six-head CNN, SGD, MGDA | Vidal | 4 | 58 | 6 | 182 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.503 [0.493, 0.511] | 0.698 [0.686, 0.710] | 0.402 [0.389, 0.414] | 0.376 [0.370, 0.382] | 0.489 [0.482, 0.496] |
| six-head CNN, SGD, MGDA | 0.586 [0.572, 0.599] | 0.467 [0.447, 0.486] | 0.647 [0.629, 0.663] | 0.406 [0.390, 0.421] | 0.434 [0.418, 0.449] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 77 | 295 | 198 |
| six-head CNN, SGD, MGDA | 119 | 136 | 174 | 319 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.476 [0.469, 0.482] | 0.695 [0.684, 0.707] | 0.400 [0.392, 0.408] | 0.286 [0.281, 0.290] | 0.405 [0.399, 0.410] |
| six-head CNN, SGD, MGDA | 0.652 [0.639, 0.665] | 0.465 [0.445, 0.484] | 0.717 [0.701, 0.733] | 0.362 [0.345, 0.378] | 0.407 [0.390, 0.422] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 78 | 445 | 297 |
| six-head CNN, SGD, MGDA | 119 | 137 | 210 | 532 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.553 [0.539, 0.567] | 0.553 [0.532, 0.571] | 0.554 [0.535, 0.573] | 0.686 [0.674, 0.698] | 0.612 [0.596, 0.627] |
| six-head CNN, SGD, MGDA | 0.651 [0.635, 0.667] | 0.582 [0.562, 0.601] | 0.773 [0.748, 0.798] | 0.819 [0.802, 0.836] | 0.681 [0.664, 0.697] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 352 | 285 | 161 | 200 |
| six-head CNN, SGD, MGDA | 371 | 266 | 82 | 279 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.509 [0.495, 0.524] | 0.470 [0.447, 0.492] | 0.554 [0.534, 0.574] | 0.542 [0.526, 0.558] | 0.503 [0.485, 0.522] |
| six-head CNN, SGD, MGDA | 0.559 [0.539, 0.578] | 0.354 [0.326, 0.381] | 0.790 [0.764, 0.815] | 0.654 [0.620, 0.687] | 0.459 [0.429, 0.489] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 186 | 210 | 157 | 195 |
| six-head CNN, SGD, MGDA | 140 | 256 | 74 | 278 |
