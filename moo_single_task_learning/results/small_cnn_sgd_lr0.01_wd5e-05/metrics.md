# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.866 [0.849, 0.881] |
| six-head CNN, SGD, MGDA | 0.848 [0.831, 0.864] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.915 | 0.966 |
| six-head CNN, SGD, LS | Cab Franc | 0.816 | 0.826 |
| six-head CNN, SGD, LS | Chardonnay | 0.976 | 0.938 |
| six-head CNN, SGD, LS | Vidal | 0.756 | 0.738 |
| six-head CNN, SGD, MGDA | Baco | 0.944 | 0.886 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.776 | 0.851 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.956 | 0.968 |
| six-head CNN, SGD, MGDA | Vidal | 0.716 | 0.691 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 227 | 0 | 5 | 16 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 204 | 1 | 45 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 0 | 244 | 6 |
| six-head CNN, SGD, LS | Vidal | 8 | 43 | 10 | 189 |
| six-head CNN, SGD, MGDA | Baco | 234 | 0 | 0 | 14 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 194 | 1 | 55 |
| six-head CNN, SGD, MGDA | Chardonnay | 0 | 0 | 239 | 11 |
| six-head CNN, SGD, MGDA | Vidal | 30 | 34 | 7 | 179 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.644 [0.627, 0.663] | 0.678 [0.643, 0.710] | 0.627 [0.606, 0.649] | 0.485 [0.466, 0.504] | 0.565 [0.543, 0.586] |
| six-head CNN, SGD, MGDA | 0.543 [0.527, 0.557] | 0.718 [0.690, 0.745] | 0.452 [0.434, 0.471] | 0.404 [0.392, 0.416] | 0.517 [0.501, 0.532] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 173 | 82 | 184 | 309 |
| six-head CNN, SGD, MGDA | 183 | 72 | 270 | 223 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.730 [0.716, 0.744] | 0.676 [0.644, 0.711] | 0.749 [0.736, 0.764] | 0.482 [0.463, 0.501] | 0.563 [0.541, 0.584] |
| six-head CNN, SGD, MGDA | 0.599 [0.586, 0.612] | 0.715 [0.688, 0.742] | 0.559 [0.544, 0.573] | 0.359 [0.347, 0.370] | 0.478 [0.462, 0.493] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 173 | 83 | 186 | 556 |
| six-head CNN, SGD, MGDA | 183 | 73 | 327 | 415 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.671 [0.658, 0.683] | 0.662 [0.647, 0.678] | 0.687 [0.665, 0.712] | 0.789 [0.776, 0.802] | 0.720 [0.708, 0.732] |
| six-head CNN, SGD, MGDA | 0.667 [0.654, 0.680] | 0.626 [0.611, 0.642] | 0.740 [0.715, 0.765] | 0.809 [0.795, 0.824] | 0.706 [0.693, 0.718] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 422 | 215 | 113 | 248 |
| six-head CNN, SGD, MGDA | 399 | 238 | 94 | 267 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.579 [0.561, 0.596] | 0.470 [0.444, 0.492] | 0.702 [0.676, 0.724] | 0.639 [0.617, 0.661] | 0.541 [0.519, 0.563] |
| six-head CNN, SGD, MGDA | 0.572 [0.556, 0.588] | 0.407 [0.384, 0.429] | 0.759 [0.733, 0.781] | 0.654 [0.628, 0.680] | 0.502 [0.478, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 186 | 210 | 105 | 247 |
| six-head CNN, SGD, MGDA | 161 | 235 | 85 | 267 |
