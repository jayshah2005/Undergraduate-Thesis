# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.566 [0.541, 0.588] | 0.671 [0.624, 0.714] | 0.511 [0.485, 0.538] | 0.415 [0.393, 0.435] | 0.513 [0.484, 0.540] |
| CNN + CBAM, mean pool | 0.561 [0.540, 0.582] | 0.722 [0.675, 0.765] | 0.479 [0.456, 0.501] | 0.417 [0.399, 0.435] | 0.529 [0.501, 0.553] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 171 | 84 | 241 | 252 |
| CNN + CBAM, mean pool | 184 | 71 | 257 | 236 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.648 [0.629, 0.667] | 0.575 [0.551, 0.598] | 0.778 [0.748, 0.809] | 0.821 [0.800, 0.841] | 0.676 [0.656, 0.695] |
| CNN + CBAM, mean pool | 0.663 [0.642, 0.683] | 0.630 [0.603, 0.655] | 0.723 [0.693, 0.754] | 0.800 [0.782, 0.820] | 0.705 [0.683, 0.724] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 366 | 271 | 80 | 281 |
| CNN + CBAM, mean pool | 401 | 236 | 100 | 261 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.560 [0.537, 0.584] | 0.348 [0.313, 0.381] | 0.798 [0.767, 0.830] | 0.660 [0.620, 0.700] | 0.456 [0.419, 0.492] |
| CNN + CBAM, mean pool | 0.579 [0.555, 0.604] | 0.434 [0.396, 0.470] | 0.741 [0.707, 0.773] | 0.654 [0.621, 0.688] | 0.522 [0.487, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 138 | 258 | 71 | 281 |
| CNN + CBAM, mean pool | 172 | 224 | 91 | 261 |
