# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.897 [0.883, 0.911] |
| six-head CNN, SGD, MGDA | 0.867 [0.853, 0.881] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.952 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.852 | 0.835 |
| six-head CNN, SGD, LS | Chardonnay | 0.952 | 0.960 |
| six-head CNN, SGD, LS | Vidal | 0.832 | 0.803 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 0.968 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.708 | 0.812 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.957 |
| six-head CNN, SGD, MGDA | Vidal | 0.800 | 0.733 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 236 | 0 | 6 | 6 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 213 | 4 | 33 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 238 | 12 |
| six-head CNN, SGD, LS | Vidal | 0 | 42 | 0 | 208 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 3 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 177 | 7 | 66 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 8 | 41 | 1 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.636 [0.618, 0.655] | 0.698 [0.667, 0.725] | 0.604 [0.580, 0.629] | 0.477 [0.458, 0.496] | 0.567 [0.546, 0.587] |
| six-head CNN, SGD, MGDA | 0.543 [0.524, 0.560] | 0.686 [0.647, 0.722] | 0.469 [0.448, 0.489] | 0.400 [0.384, 0.416] | 0.506 [0.483, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 77 | 195 | 298 |
| six-head CNN, SGD, MGDA | 175 | 80 | 262 | 231 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.687 [0.671, 0.702] | 0.695 [0.664, 0.723] | 0.685 [0.667, 0.702] | 0.432 [0.415, 0.449] | 0.533 [0.513, 0.552] |
| six-head CNN, SGD, MGDA | 0.620 [0.604, 0.635] | 0.684 [0.648, 0.723] | 0.598 [0.582, 0.615] | 0.370 [0.354, 0.386] | 0.480 [0.459, 0.501] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 78 | 234 | 508 |
| six-head CNN, SGD, MGDA | 175 | 81 | 298 | 444 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.661 [0.648, 0.674] | 0.601 [0.584, 0.619] | 0.767 [0.748, 0.789] | 0.820 [0.806, 0.835] | 0.694 [0.681, 0.707] |
| six-head CNN, SGD, MGDA | 0.652 [0.638, 0.666] | 0.581 [0.562, 0.598] | 0.778 [0.759, 0.798] | 0.822 [0.808, 0.837] | 0.681 [0.665, 0.696] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 383 | 254 | 84 | 277 |
| six-head CNN, SGD, MGDA | 370 | 267 | 80 | 281 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.564 [0.547, 0.582] | 0.366 [0.341, 0.391] | 0.787 [0.767, 0.807] | 0.659 [0.631, 0.685] | 0.471 [0.444, 0.496] |
| six-head CNN, SGD, MGDA | 0.557 [0.540, 0.574] | 0.346 [0.318, 0.371] | 0.795 [0.776, 0.815] | 0.656 [0.625, 0.684] | 0.453 [0.424, 0.479] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 145 | 251 | 75 | 277 |
| six-head CNN, SGD, MGDA | 137 | 259 | 72 | 280 |
