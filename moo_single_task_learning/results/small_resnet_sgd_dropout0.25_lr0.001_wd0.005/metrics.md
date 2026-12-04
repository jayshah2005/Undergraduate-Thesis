# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.872 [0.857, 0.886] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.877 [0.863, 0.891] |
| six-head small ResNet, SGD, UPGrad | 0.907 [0.896, 0.917] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.956 | 1.000 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.800 | 0.794 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.944 | 0.940 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.788 | 0.764 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.972 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.790 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.948 | 0.952 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.776 | 0.773 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.996 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.880 | 0.815 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.960 | 0.968 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.792 | 0.850 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 237 | 0 | 9 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 200 | 3 | 47 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0 | 50 | 3 | 197 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 241 | 0 | 6 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 3 | 44 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 237 | 12 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 53 | 3 | 194 |
| six-head small ResNet, SGD, UPGrad | Baco | 247 | 0 | 1 | 0 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 220 | 5 | 25 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 240 | 10 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 50 | 2 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.547 [0.527, 0.568] | 0.741 [0.706, 0.776] | 0.446 [0.420, 0.473] | 0.409 [0.393, 0.425] | 0.527 [0.506, 0.548] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.532 [0.512, 0.553] | 0.722 [0.686, 0.757] | 0.434 [0.410, 0.460] | 0.397 [0.381, 0.413] | 0.513 [0.491, 0.533] |
| six-head small ResNet, SGD, UPGrad | 0.567 [0.548, 0.586] | 0.718 [0.690, 0.745] | 0.489 [0.465, 0.513] | 0.421 [0.406, 0.436] | 0.530 [0.513, 0.549] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 189 | 66 | 273 | 220 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 71 | 279 | 214 |
| six-head small ResNet, SGD, UPGrad | 183 | 72 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.615 [0.597, 0.632] | 0.738 [0.703, 0.773] | 0.573 [0.553, 0.593] | 0.374 [0.358, 0.389] | 0.496 [0.475, 0.516] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.600 [0.582, 0.619] | 0.719 [0.684, 0.754] | 0.559 [0.539, 0.581] | 0.360 [0.344, 0.376] | 0.480 [0.459, 0.500] |
| six-head small ResNet, SGD, UPGrad | 0.644 [0.627, 0.660] | 0.715 [0.688, 0.742] | 0.620 [0.598, 0.640] | 0.394 [0.378, 0.409] | 0.508 [0.489, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 189 | 67 | 317 | 425 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 72 | 327 | 415 |
| six-head small ResNet, SGD, UPGrad | 183 | 73 | 282 | 460 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.679 [0.664, 0.694] | 0.662 [0.644, 0.681] | 0.709 [0.684, 0.734] | 0.801 [0.787, 0.816] | 0.725 [0.710, 0.739] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.673 [0.657, 0.688] | 0.681 [0.661, 0.700] | 0.659 [0.629, 0.687] | 0.779 [0.764, 0.795] | 0.727 [0.712, 0.741] |
| six-head small ResNet, SGD, UPGrad | 0.656 [0.641, 0.670] | 0.584 [0.564, 0.601] | 0.784 [0.762, 0.806] | 0.827 [0.812, 0.843] | 0.684 [0.669, 0.699] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 422 | 215 | 105 | 256 |
| six-head small ResNet, SGD, OSNMF-PGA | 434 | 203 | 123 | 238 |
| six-head small ResNet, SGD, UPGrad | 372 | 265 | 78 | 283 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.591 [0.572, 0.610] | 0.472 [0.442, 0.503] | 0.724 [0.699, 0.747] | 0.658 [0.635, 0.683] | 0.550 [0.525, 0.576] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.587 [0.567, 0.607] | 0.508 [0.480, 0.535] | 0.676 [0.648, 0.705] | 0.638 [0.613, 0.662] | 0.565 [0.542, 0.588] |
| six-head small ResNet, SGD, UPGrad | 0.570 [0.552, 0.587] | 0.361 [0.333, 0.389] | 0.804 [0.781, 0.827] | 0.675 [0.645, 0.705] | 0.470 [0.443, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 187 | 209 | 97 | 255 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 195 | 114 | 238 |
| six-head small ResNet, SGD, UPGrad | 143 | 253 | 69 | 283 |
