# Disease CNN: small ResNet + CBAM, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.571 [0.555, 0.588] | 0.627 [0.600, 0.655] | 0.542 [0.521, 0.564] | 0.415 [0.398, 0.430] | 0.499 [0.480, 0.518] |
| small ResNet + CBAM, mean pool | 0.596 [0.579, 0.614] | 0.663 [0.635, 0.690] | 0.562 [0.540, 0.584] | 0.439 [0.423, 0.455] | 0.528 [0.509, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 160 | 95 | 226 | 267 |
| small ResNet + CBAM, mean pool | 169 | 86 | 216 | 277 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.685 [0.665, 0.703] | 0.675 [0.651, 0.699] | 0.704 [0.673, 0.734] | 0.801 [0.784, 0.818] | 0.733 [0.714, 0.749] |
| small ResNet + CBAM, mean pool | 0.664 [0.646, 0.681] | 0.598 [0.575, 0.619] | 0.781 [0.753, 0.809] | 0.828 [0.809, 0.848] | 0.695 [0.675, 0.712] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 430 | 207 | 107 | 254 |
| small ResNet + CBAM, mean pool | 381 | 256 | 79 | 282 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 0.606 [0.582, 0.628] | 0.505 [0.470, 0.540] | 0.719 [0.690, 0.750] | 0.669 [0.641, 0.697] | 0.576 [0.545, 0.605] |
| small ResNet + CBAM, mean pool | 0.580 [0.559, 0.602] | 0.386 [0.354, 0.419] | 0.798 [0.770, 0.827] | 0.683 [0.647, 0.719] | 0.494 [0.461, 0.525] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + CBAM, attention pool | 200 | 196 | 99 | 253 |
| small ResNet + CBAM, mean pool | 153 | 243 | 71 | 281 |
