# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.875 [0.859, 0.889] |
| six-head small ResNet, SGD, UPGrad | 0.851 [0.836, 0.866] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.976 | 0.953 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.804 | 0.807 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.941 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.760 | 0.792 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.887 | 0.991 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.816 | 0.810 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.908 | 0.950 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.792 | 0.695 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 242 | 0 | 5 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 201 | 9 | 40 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 240 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 12 | 47 | 1 | 190 |
| six-head small ResNet, SGD, UPGrad | Baco | 220 | 0 | 0 | 28 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 204 | 10 | 36 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 227 | 23 |
| six-head small ResNet, SGD, UPGrad | Vidal | 2 | 48 | 2 | 198 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.592 [0.574, 0.611] | 0.753 [0.718, 0.788] | 0.509 [0.487, 0.531] | 0.442 [0.427, 0.458] | 0.557 [0.537, 0.578] |
| six-head small ResNet, SGD, UPGrad | 0.583 [0.567, 0.599] | 0.675 [0.643, 0.702] | 0.535 [0.517, 0.554] | 0.429 [0.414, 0.444] | 0.524 [0.505, 0.542] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 192 | 63 | 242 | 251 |
| six-head small ResNet, SGD, UPGrad | 172 | 83 | 229 | 264 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.685 [0.669, 0.700] | 0.750 [0.715, 0.785] | 0.663 [0.647, 0.679] | 0.434 [0.417, 0.451] | 0.550 [0.528, 0.572] |
| six-head small ResNet, SGD, UPGrad | 0.653 [0.640, 0.667] | 0.672 [0.641, 0.703] | 0.647 [0.632, 0.662] | 0.396 [0.382, 0.411] | 0.499 [0.480, 0.517] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 192 | 64 | 250 | 492 |
| six-head small ResNet, SGD, UPGrad | 172 | 84 | 262 | 480 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.667 [0.651, 0.682] | 0.639 [0.620, 0.659] | 0.717 [0.693, 0.742] | 0.800 [0.785, 0.814] | 0.710 [0.695, 0.726] |
| six-head small ResNet, SGD, UPGrad | 0.675 [0.660, 0.689] | 0.622 [0.603, 0.641] | 0.770 [0.745, 0.792] | 0.827 [0.811, 0.841] | 0.710 [0.694, 0.724] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 407 | 230 | 102 | 259 |
| six-head small ResNet, SGD, UPGrad | 396 | 241 | 83 | 278 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.574, 0.610] | 0.465 [0.437, 0.492] | 0.733 [0.707, 0.756] | 0.662 [0.639, 0.686] | 0.546 [0.523, 0.570] |
| six-head small ResNet, SGD, UPGrad | 0.587 [0.570, 0.607] | 0.407 [0.379, 0.434] | 0.790 [0.767, 0.815] | 0.685 [0.658, 0.714] | 0.510 [0.484, 0.538] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 212 | 94 | 258 |
| six-head small ResNet, SGD, UPGrad | 161 | 235 | 74 | 278 |
