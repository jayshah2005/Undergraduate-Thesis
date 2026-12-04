# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.877 [0.861, 0.892] |
| six-head CNN, SGD, MGDA | 0.862 [0.846, 0.877] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.944 | 0.996 |
| six-head CNN, SGD, LS | Cab Franc | 0.796 | 0.783 |
| six-head CNN, SGD, LS | Chardonnay | 0.944 | 0.987 |
| six-head CNN, SGD, LS | Vidal | 0.824 | 0.763 |
| six-head CNN, SGD, MGDA | Baco | 0.972 | 0.972 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.764 | 0.780 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.968 | 0.960 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.735 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 234 | 1 | 0 | 13 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 199 | 2 | 49 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 12 | 236 | 2 |
| six-head CNN, SGD, LS | Vidal | 1 | 42 | 1 | 206 |
| six-head CNN, SGD, MGDA | Baco | 241 | 0 | 1 | 6 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 191 | 6 | 53 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 242 | 8 |
| six-head CNN, SGD, MGDA | Vidal | 7 | 54 | 3 | 186 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.616 [0.600, 0.632] | 0.725 [0.694, 0.757] | 0.560 [0.542, 0.578] | 0.460 [0.445, 0.475] | 0.563 [0.543, 0.583] |
| six-head CNN, SGD, MGDA | 0.544 [0.523, 0.566] | 0.627 [0.588, 0.667] | 0.501 [0.479, 0.525] | 0.394 [0.375, 0.413] | 0.484 [0.459, 0.509] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 70 | 217 | 276 |
| six-head CNN, SGD, MGDA | 160 | 95 | 246 | 247 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.708 [0.696, 0.721] | 0.723 [0.691, 0.754] | 0.704 [0.691, 0.717] | 0.457 [0.442, 0.473] | 0.560 [0.541, 0.580] |
| six-head CNN, SGD, MGDA | 0.621 [0.604, 0.638] | 0.625 [0.586, 0.664] | 0.620 [0.601, 0.637] | 0.362 [0.343, 0.381] | 0.458 [0.434, 0.483] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 185 | 71 | 220 | 522 |
| six-head CNN, SGD, MGDA | 160 | 96 | 282 | 460 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.681 [0.671, 0.689] | 0.647 [0.634, 0.658] | 0.742 [0.729, 0.756] | 0.816 [0.807, 0.824] | 0.722 [0.712, 0.730] |
| six-head CNN, SGD, MGDA | 0.651 [0.636, 0.666] | 0.573 [0.553, 0.592] | 0.789 [0.767, 0.812] | 0.828 [0.813, 0.844] | 0.677 [0.660, 0.693] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 412 | 225 | 93 | 268 |
| six-head CNN, SGD, MGDA | 365 | 272 | 76 | 285 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.592 [0.582, 0.603] | 0.444 [0.429, 0.462] | 0.759 [0.741, 0.773] | 0.674 [0.658, 0.689] | 0.536 [0.521, 0.551] |
| six-head CNN, SGD, MGDA | 0.563 [0.544, 0.580] | 0.348 [0.321, 0.376] | 0.804 [0.781, 0.827] | 0.667 [0.636, 0.697] | 0.458 [0.428, 0.484] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 176 | 220 | 85 | 267 |
| six-head CNN, SGD, MGDA | 138 | 258 | 69 | 283 |
