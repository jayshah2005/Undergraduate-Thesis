# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, UPGrad | 0.889 [0.876, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | Baco | 0.940 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.856 | 0.811 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.960 | 0.945 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.810 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | Baco | 233 | 0 | 9 | 6 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 214 | 5 | 31 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 240 | 10 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 50 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.591 [0.574, 0.607] | 0.769 [0.745, 0.792] | 0.499 [0.477, 0.521] | 0.442 [0.429, 0.456] | 0.562 [0.546, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 196 | 59 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.645 [0.629, 0.663] | 0.766 [0.742, 0.789] | 0.604 [0.584, 0.624] | 0.400 [0.386, 0.416] | 0.525 [0.509, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 196 | 60 | 294 | 448 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.656 [0.641, 0.670] | 0.673 [0.658, 0.689] | 0.626 [0.598, 0.654] | 0.761 [0.747, 0.774] | 0.714 [0.701, 0.727] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 429 | 208 | 135 | 226 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.555 [0.535, 0.574] | 0.477 [0.452, 0.503] | 0.642 [0.616, 0.670] | 0.600 [0.577, 0.623] | 0.532 [0.509, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 189 | 207 | 126 | 226 |
