# Six-head CNN (MOO): CNN, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head CNN, SGD, LS | 0.864 [0.850, 0.879] |
| six-head CNN, SGD, MGDA | 0.878 [0.862, 0.893] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 0.911 | 0.900 |
| six-head CNN, SGD, LS | Cab Franc | 0.808 | 0.878 |
| six-head CNN, SGD, LS | Chardonnay | 0.952 | 0.967 |
| six-head CNN, SGD, LS | Vidal | 0.784 | 0.723 |
| six-head CNN, SGD, MGDA | Baco | 0.988 | 0.972 |
| six-head CNN, SGD, MGDA | Cab Franc | 0.824 | 0.777 |
| six-head CNN, SGD, MGDA | Chardonnay | 0.956 | 0.972 |
| six-head CNN, SGD, MGDA | Vidal | 0.744 | 0.791 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | Baco | 226 | 0 | 4 | 18 |
| six-head CNN, SGD, LS | Cab Franc | 0 | 202 | 2 | 46 |
| six-head CNN, SGD, LS | Chardonnay | 0 | 1 | 238 | 11 |
| six-head CNN, SGD, LS | Vidal | 25 | 27 | 2 | 196 |
| six-head CNN, SGD, MGDA | Baco | 245 | 0 | 3 | 0 |
| six-head CNN, SGD, MGDA | Cab Franc | 0 | 206 | 2 | 42 |
| six-head CNN, SGD, MGDA | Chardonnay | 1 | 3 | 239 | 7 |
| six-head CNN, SGD, MGDA | Vidal | 6 | 56 | 2 | 186 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.576 [0.563, 0.588] | 0.741 [0.718, 0.765] | 0.491 [0.475, 0.507] | 0.430 [0.418, 0.440] | 0.544 [0.529, 0.557] |
| six-head CNN, SGD, MGDA | 0.618 [0.604, 0.630] | 0.678 [0.655, 0.702] | 0.586 [0.570, 0.602] | 0.459 [0.446, 0.471] | 0.547 [0.532, 0.562] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 189 | 66 | 251 | 242 |
| six-head CNN, SGD, MGDA | 173 | 82 | 204 | 289 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.646 [0.634, 0.658] | 0.738 [0.715, 0.762] | 0.615 [0.600, 0.631] | 0.398 [0.386, 0.410] | 0.517 [0.503, 0.531] |
| six-head CNN, SGD, MGDA | 0.709 [0.698, 0.719] | 0.676 [0.652, 0.699] | 0.721 [0.709, 0.732] | 0.455 [0.442, 0.468] | 0.544 [0.528, 0.559] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 189 | 67 | 286 | 456 |
| six-head CNN, SGD, MGDA | 173 | 83 | 207 | 535 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.664 [0.651, 0.677] | 0.612 [0.595, 0.628] | 0.756 [0.740, 0.776] | 0.816 [0.804, 0.829] | 0.700 [0.686, 0.713] |
| six-head CNN, SGD, MGDA | 0.679 [0.664, 0.694] | 0.655 [0.636, 0.672] | 0.723 [0.695, 0.748] | 0.807 [0.791, 0.822] | 0.723 [0.708, 0.737] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 390 | 247 | 88 | 273 |
| six-head CNN, SGD, MGDA | 417 | 220 | 100 | 261 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head CNN, SGD, LS | 0.571 [0.556, 0.586] | 0.391 [0.369, 0.414] | 0.773 [0.753, 0.793] | 0.660 [0.637, 0.682] | 0.491 [0.468, 0.513] |
| six-head CNN, SGD, MGDA | 0.591 [0.571, 0.610] | 0.460 [0.432, 0.487] | 0.739 [0.710, 0.764] | 0.664 [0.637, 0.691] | 0.543 [0.517, 0.568] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head CNN, SGD, LS | 155 | 241 | 80 | 272 |
| six-head CNN, SGD, MGDA | 182 | 214 | 92 | 260 |
