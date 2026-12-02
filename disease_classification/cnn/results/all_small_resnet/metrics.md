# Disease CNN: small ResNet, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.580 [0.557, 0.603] | 0.710 [0.675, 0.745] | 0.513 [0.487, 0.540] | 0.430 [0.411, 0.450] | 0.536 [0.514, 0.559] |
| small ResNet, mean pool | 0.567 [0.545, 0.587] | 0.639 [0.604, 0.675] | 0.529 [0.503, 0.556] | 0.413 [0.394, 0.431] | 0.502 [0.479, 0.523] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 181 | 74 | 240 | 253 |
| small ResNet, mean pool | 163 | 92 | 232 | 261 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.661 [0.643, 0.678] | 0.597 [0.575, 0.617] | 0.776 [0.745, 0.806] | 0.824 [0.805, 0.844] | 0.692 [0.673, 0.710] |
| small ResNet, mean pool | 0.669 [0.651, 0.686] | 0.612 [0.587, 0.634] | 0.770 [0.742, 0.798] | 0.825 [0.807, 0.843] | 0.703 [0.683, 0.720] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 380 | 257 | 81 | 280 |
| small ResNet, mean pool | 390 | 247 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet, attention pool | 0.579 [0.557, 0.600] | 0.389 [0.359, 0.422] | 0.793 [0.764, 0.821] | 0.678 [0.642, 0.715] | 0.494 [0.463, 0.524] |
| small ResNet, mean pool | 0.590 [0.567, 0.612] | 0.414 [0.381, 0.447] | 0.787 [0.759, 0.815] | 0.686 [0.653, 0.721] | 0.517 [0.483, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet, attention pool | 154 | 242 | 73 | 279 |
| small ResNet, mean pool | 164 | 232 | 75 | 277 |
