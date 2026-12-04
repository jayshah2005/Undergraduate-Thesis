# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.883 [0.869, 0.897] |
| six-head CNN, SGD, MGDA | 0.866 [0.851, 0.879] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.944 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.812 | 0.812 |
| six-head CNN, SGD, LS | Chardonnay | 0.968 | 0.927 |
| six-head CNN, SGD, LS | Vidal | 0.808 | 0.798 |
| six-head CNN, SGD, MGDA | Baco | 0.944 | 0.987 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.752 | 0.800 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.931 |
| six-head CNN, SGD, MGDA | Vidal | 0.796 | 0.751 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 234 | 0 | 14 | 0 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 203 | 4 | 43 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, LS | Vidal | 0 | 47 | 1 | 202 |
| six-head CNN, SGD, MGDA | Baco | 234 | 0 | 12 | 2 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 188 | 5 | 57 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 3 | 47 | 1 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.598 [0.590, 0.606] | 0.675 [0.659, 0.686] | 0.558 [0.548, 0.568] | 0.441 [0.433, 0.448] | 0.533 [0.523, 0.542] |
| six-head CNN, SGD, MGDA | 0.557 [0.543, 0.572] | 0.533 [0.498, 0.565] | 0.570 [0.554, 0.586] | 0.391 [0.374, 0.407] | 0.451 [0.428, 0.472] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 172 | 83 | 218 | 275 |
| six-head CNN, SGD, MGDA | 136 | 119 | 212 | 281 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.649 [0.641, 0.656] | 0.672 [0.656, 0.684] | 0.642 [0.632, 0.651] | 0.393 [0.385, 0.400] | 0.496 [0.486, 0.504] |
| six-head CNN, SGD, MGDA | 0.628 [0.615, 0.642] | 0.531 [0.500, 0.562] | 0.662 [0.648, 0.675] | 0.351 [0.334, 0.369] | 0.423 [0.402, 0.445] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 172 | 84 | 266 | 476 |
| six-head CNN, SGD, MGDA | 136 | 120 | 251 | 491 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.679 [0.669, 0.689] | 0.619 [0.604, 0.631] | 0.787 [0.770, 0.803] | 0.837 [0.826, 0.847] | 0.711 [0.700, 0.721] |
| six-head CNN, SGD, MGDA | 0.683 [0.671, 0.696] | 0.651 [0.636, 0.667] | 0.740 [0.717, 0.762] | 0.815 [0.803, 0.828] | 0.724 [0.712, 0.736] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 394 | 243 | 77 | 284 |
| six-head CNN, SGD, MGDA | 415 | 222 | 94 | 267 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.586 [0.572, 0.598] | 0.389 [0.369, 0.409] | 0.807 [0.790, 0.824] | 0.694 [0.673, 0.714] | 0.498 [0.478, 0.517] |
| six-head CNN, SGD, MGDA | 0.592 [0.575, 0.608] | 0.444 [0.422, 0.467] | 0.759 [0.736, 0.781] | 0.674 [0.650, 0.698] | 0.536 [0.514, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 154 | 242 | 68 | 284 |
| six-head CNN, SGD, MGDA | 176 | 220 | 85 | 267 |
