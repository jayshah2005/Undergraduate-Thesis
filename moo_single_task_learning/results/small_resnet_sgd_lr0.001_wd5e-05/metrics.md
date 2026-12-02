# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, UPGrad | 0.873 [0.860, 0.885] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | Baco | 0.927 | 0.950 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.836 | 0.843 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.932 | 0.943 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.796 | 0.762 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | Baco | 230 | 0 | 9 | 9 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 209 | 5 | 36 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 233 | 17 |
| six-head small ResNet, SGD, UPGrad | Vidal | 12 | 39 | 0 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.580 [0.567, 0.594] | 0.706 [0.690, 0.722] | 0.515 [0.497, 0.533] | 0.430 [0.419, 0.441] | 0.534 [0.522, 0.545] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 180 | 75 | 239 | 254 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.665 [0.653, 0.677] | 0.703 [0.688, 0.719] | 0.652 [0.637, 0.668] | 0.411 [0.400, 0.423] | 0.519 [0.506, 0.530] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 180 | 76 | 258 | 484 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.671 [0.657, 0.684] | 0.615 [0.600, 0.631] | 0.770 [0.748, 0.792] | 0.825 [0.810, 0.841] | 0.705 [0.691, 0.718] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 392 | 245 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 0.578 [0.561, 0.595] | 0.391 [0.366, 0.417] | 0.787 [0.761, 0.810] | 0.674 [0.647, 0.702] | 0.495 [0.471, 0.520] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, UPGrad | 155 | 241 | 75 | 277 |
