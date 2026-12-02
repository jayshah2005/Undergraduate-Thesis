# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.596 [0.576, 0.616] | 0.718 [0.682, 0.753] | 0.533 [0.509, 0.560] | 0.443 [0.425, 0.461] | 0.548 [0.526, 0.568] |
| CNN + CBAM, mean pool | 0.582 [0.563, 0.599] | 0.706 [0.671, 0.737] | 0.517 [0.493, 0.540] | 0.431 [0.414, 0.446] | 0.535 [0.515, 0.555] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 183 | 72 | 230 | 263 |
| CNN + CBAM, mean pool | 180 | 75 | 238 | 255 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.675 [0.656, 0.693] | 0.614 [0.592, 0.636] | 0.784 [0.753, 0.817] | 0.834 [0.813, 0.855] | 0.707 [0.689, 0.725] |
| CNN + CBAM, mean pool | 0.683 [0.666, 0.700] | 0.634 [0.612, 0.655] | 0.770 [0.740, 0.798] | 0.830 [0.811, 0.848] | 0.719 [0.701, 0.735] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 391 | 246 | 78 | 283 |
| CNN + CBAM, mean pool | 404 | 233 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.590 [0.568, 0.612] | 0.402 [0.371, 0.432] | 0.801 [0.770, 0.832] | 0.694 [0.657, 0.732] | 0.509 [0.477, 0.540] |
| CNN + CBAM, mean pool | 0.606 [0.584, 0.628] | 0.447 [0.417, 0.477] | 0.784 [0.756, 0.812] | 0.700 [0.668, 0.733] | 0.545 [0.516, 0.575] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 159 | 237 | 70 | 282 |
| CNN + CBAM, mean pool | 177 | 219 | 76 | 276 |
