# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.886 [0.870, 0.902] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.896 [0.881, 0.910] |
| six-head small ResNet, SGD, UPGrad | 0.901 [0.889, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.952 | 0.971 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.812 | 0.886 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.932 | 0.955 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.848 | 0.752 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.960 | 0.967 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.828 | 0.866 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.975 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.844 | 0.784 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.968 | 0.949 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.848 | 0.872 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.992 | 0.954 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.796 | 0.822 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 236 | 0 | 0 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 203 | 3 | 44 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 3 | 233 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 7 | 23 | 8 | 212 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 238 | 0 | 1 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 207 | 4 | 39 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 30 | 1 | 211 |
| six-head small ResNet, SGD, UPGrad | Baco | 240 | 0 | 1 | 7 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 212 | 4 | 34 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 248 | 2 |
| six-head small ResNet, SGD, UPGrad | Vidal | 13 | 31 | 7 | 199 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.544 [0.524, 0.563] | 0.847 [0.816, 0.878] | 0.387 [0.361, 0.412] | 0.417 [0.403, 0.430] | 0.559 [0.542, 0.575] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.575 [0.555, 0.595] | 0.800 [0.765, 0.835] | 0.458 [0.434, 0.483] | 0.433 [0.418, 0.449] | 0.562 [0.542, 0.582] |
| six-head small ResNet, SGD, UPGrad | 0.604 [0.591, 0.619] | 0.706 [0.678, 0.733] | 0.552 [0.535, 0.568] | 0.449 [0.436, 0.463] | 0.549 [0.532, 0.567] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 216 | 39 | 302 | 191 |
| six-head small ResNet, SGD, OSNMF-PGA | 204 | 51 | 267 | 226 |
| six-head small ResNet, SGD, UPGrad | 180 | 75 | 221 | 272 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.602 [0.586, 0.617] | 0.844 [0.812, 0.871] | 0.519 [0.501, 0.536] | 0.377 [0.365, 0.389] | 0.521 [0.504, 0.537] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.629 [0.615, 0.644] | 0.797 [0.762, 0.832] | 0.571 [0.555, 0.588] | 0.391 [0.378, 0.404] | 0.524 [0.506, 0.543] |
| six-head small ResNet, SGD, UPGrad | 0.659 [0.646, 0.672] | 0.703 [0.672, 0.730] | 0.644 [0.629, 0.659] | 0.405 [0.391, 0.419] | 0.514 [0.496, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 216 | 40 | 357 | 385 |
| six-head small ResNet, SGD, OSNMF-PGA | 204 | 52 | 318 | 424 |
| six-head small ResNet, SGD, UPGrad | 180 | 76 | 264 | 478 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.664 [0.649, 0.678] | 0.625 [0.604, 0.644] | 0.734 [0.715, 0.756] | 0.806 [0.793, 0.819] | 0.704 [0.688, 0.718] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.674 [0.659, 0.689] | 0.648 [0.628, 0.669] | 0.720 [0.701, 0.740] | 0.804 [0.791, 0.816] | 0.718 [0.702, 0.733] |
| six-head small ResNet, SGD, UPGrad | 0.671 [0.659, 0.682] | 0.604 [0.590, 0.619] | 0.789 [0.770, 0.809] | 0.835 [0.821, 0.848] | 0.701 [0.689, 0.713] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 398 | 239 | 96 | 265 |
| six-head small ResNet, SGD, OSNMF-PGA | 413 | 224 | 101 | 260 |
| six-head small ResNet, SGD, UPGrad | 385 | 252 | 76 | 285 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.576 [0.557, 0.594] | 0.422 [0.394, 0.447] | 0.750 [0.730, 0.770] | 0.655 [0.630, 0.679] | 0.513 [0.486, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.598 [0.582, 0.614] | 0.480 [0.455, 0.505] | 0.730 [0.710, 0.750] | 0.667 [0.647, 0.687] | 0.558 [0.536, 0.580] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.557, 0.587] | 0.364 [0.341, 0.386] | 0.807 [0.787, 0.827] | 0.679 [0.654, 0.703] | 0.474 [0.451, 0.498] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 167 | 229 | 88 | 264 |
| six-head small ResNet, SGD, OSNMF-PGA | 190 | 206 | 95 | 257 |
| six-head small ResNet, SGD, UPGrad | 144 | 252 | 68 | 284 |
