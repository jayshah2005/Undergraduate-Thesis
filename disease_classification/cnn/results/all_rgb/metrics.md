# Disease CNN: CNN, all 998 leaves, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.570 [0.549, 0.590] | 0.757 [0.714, 0.796] | 0.473 [0.450, 0.497] | 0.426 [0.409, 0.443] | 0.545 [0.521, 0.568] |
| CNN, mean pool | 0.566 [0.544, 0.587] | 0.737 [0.694, 0.780] | 0.477 [0.456, 0.499] | 0.422 [0.403, 0.439] | 0.536 [0.510, 0.560] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 193 | 62 | 260 | 233 |
| CNN, mean pool | 188 | 67 | 258 | 235 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.654 [0.635, 0.673] | 0.615 [0.590, 0.641] | 0.723 [0.695, 0.751] | 0.797 [0.780, 0.815] | 0.694 [0.674, 0.714] |
| CNN, mean pool | 0.649 [0.629, 0.667] | 0.593 [0.568, 0.619] | 0.748 [0.723, 0.776] | 0.806 [0.788, 0.824] | 0.684 [0.662, 0.703] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 392 | 245 | 100 | 261 |
| CNN, mean pool | 378 | 259 | 91 | 270 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.584 [0.561, 0.606] | 0.447 [0.414, 0.480] | 0.739 [0.710, 0.767] | 0.658 [0.627, 0.688] | 0.532 [0.502, 0.562] |
| CNN, mean pool | 0.572 [0.551, 0.596] | 0.404 [0.371, 0.439] | 0.761 [0.733, 0.790] | 0.656 [0.623, 0.689] | 0.500 [0.468, 0.534] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 177 | 219 | 92 | 260 |
| CNN, mean pool | 160 | 236 | 84 | 268 |
