# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.888 [0.874, 0.902] |
| six-head CNN, SGD, MGDA | 0.877 [0.864, 0.890] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.931 | 1.000 |
| six-head CNN, SGD, LS | Cab Franc | 0.896 | 0.812 |
| six-head CNN, SGD, LS | Chardonnay | 0.956 | 0.892 |
| six-head CNN, SGD, LS | Vidal | 0.768 | 0.861 |
| six-head CNN, SGD, MGDA | Baco | 0.996 | 0.988 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.744 | 0.798 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.972 | 0.949 |
| six-head CNN, SGD, MGDA | Vidal | 0.796 | 0.768 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 231 | 0 | 16 | 1 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 224 | 4 | 22 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 3 | 239 | 8 |
| six-head CNN, SGD, LS | Vidal | 0 | 49 | 9 | 192 |
| six-head CNN, SGD, MGDA | Baco | 247 | 0 | 1 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 186 | 11 | 53 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 243 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 3 | 47 | 1 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.610 [0.592, 0.627] | 0.698 [0.663, 0.733] | 0.564 [0.544, 0.584] | 0.453 [0.436, 0.470] | 0.549 [0.528, 0.570] |
| six-head CNN, SGD, MGDA | 0.557 [0.540, 0.575] | 0.671 [0.635, 0.710] | 0.499 [0.481, 0.517] | 0.409 [0.393, 0.425] | 0.508 [0.486, 0.530] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 77 | 215 | 278 |
| six-head CNN, SGD, MGDA | 171 | 84 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.662 [0.648, 0.676] | 0.695 [0.660, 0.727] | 0.651 [0.636, 0.666] | 0.407 [0.391, 0.423] | 0.514 [0.493, 0.534] |
| six-head CNN, SGD, MGDA | 0.626 [0.612, 0.641] | 0.668 [0.633, 0.703] | 0.612 [0.597, 0.627] | 0.373 [0.357, 0.389] | 0.478 [0.458, 0.500] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 178 | 78 | 259 | 483 |
| six-head CNN, SGD, MGDA | 171 | 85 | 288 | 454 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.684 [0.674, 0.694] | 0.664 [0.653, 0.675] | 0.720 [0.701, 0.740] | 0.807 [0.796, 0.818] | 0.729 [0.720, 0.738] |
| six-head CNN, SGD, MGDA | 0.674 [0.662, 0.686] | 0.622 [0.608, 0.636] | 0.767 [0.745, 0.789] | 0.825 [0.811, 0.839] | 0.709 [0.697, 0.721] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 423 | 214 | 101 | 260 |
| six-head CNN, SGD, MGDA | 396 | 241 | 84 | 277 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.595 [0.583, 0.607] | 0.467 [0.452, 0.485] | 0.739 [0.719, 0.759] | 0.668 [0.650, 0.687] | 0.550 [0.536, 0.565] |
| six-head CNN, SGD, MGDA | 0.584 [0.570, 0.599] | 0.407 [0.386, 0.427] | 0.784 [0.761, 0.804] | 0.679 [0.655, 0.704] | 0.509 [0.488, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 211 | 92 | 260 |
| six-head CNN, SGD, MGDA | 161 | 235 | 76 | 276 |
