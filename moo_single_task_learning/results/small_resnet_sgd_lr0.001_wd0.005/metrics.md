# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.870 [0.855, 0.883] |
| six-head small ResNet, SGD, UPGrad | 0.887 [0.873, 0.900] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.919 | 0.962 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.815 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.968 | 0.903 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.780 | 0.799 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.927 | 0.979 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.824 | 0.848 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.968 | 0.953 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.828 | 0.778 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 228 | 1 | 18 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 6 | 41 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 9 | 44 | 2 | 195 |
| six-head small ResNet, SGD, UPGrad | Baco | 230 | 0 | 9 | 9 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 206 | 2 | 42 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 242 | 8 |
| six-head small ResNet, SGD, UPGrad | Vidal | 5 | 37 | 1 | 207 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.574 [0.555, 0.592] | 0.667 [0.631, 0.702] | 0.525 [0.503, 0.548] | 0.421 [0.403, 0.438] | 0.516 [0.493, 0.539] |
| six-head small ResNet, SGD, UPGrad | 0.584 [0.567, 0.600] | 0.710 [0.682, 0.733] | 0.519 [0.497, 0.540] | 0.433 [0.419, 0.447] | 0.538 [0.520, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 170 | 85 | 234 | 259 |
| six-head small ResNet, SGD, UPGrad | 181 | 74 | 237 | 256 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.665 [0.649, 0.681] | 0.664 [0.625, 0.703] | 0.666 [0.648, 0.682] | 0.407 [0.389, 0.425] | 0.504 [0.481, 0.528] |
| six-head small ResNet, SGD, UPGrad | 0.682 [0.669, 0.695] | 0.707 [0.676, 0.734] | 0.674 [0.659, 0.689] | 0.428 [0.413, 0.442] | 0.533 [0.515, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 170 | 86 | 248 | 494 |
| six-head small ResNet, SGD, UPGrad | 181 | 75 | 242 | 500 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.663 [0.648, 0.677] | 0.689 [0.670, 0.706] | 0.618 [0.593, 0.645] | 0.761 [0.747, 0.774] | 0.723 [0.710, 0.736] |
| six-head small ResNet, SGD, UPGrad | 0.663 [0.652, 0.675] | 0.597 [0.582, 0.611] | 0.781 [0.765, 0.798] | 0.828 [0.815, 0.840] | 0.693 [0.681, 0.705] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 439 | 198 | 138 | 223 |
| six-head small ResNet, SGD, UPGrad | 380 | 257 | 79 | 282 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.570 [0.552, 0.587] | 0.513 [0.487, 0.535] | 0.634 [0.605, 0.659] | 0.611 [0.592, 0.631] | 0.558 [0.537, 0.578] |
| six-head small ResNet, SGD, UPGrad | 0.564 [0.549, 0.579] | 0.354 [0.331, 0.376] | 0.801 [0.784, 0.818] | 0.667 [0.641, 0.691] | 0.462 [0.438, 0.484] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 203 | 193 | 129 | 223 |
| six-head small ResNet, SGD, UPGrad | 140 | 256 | 70 | 282 |
