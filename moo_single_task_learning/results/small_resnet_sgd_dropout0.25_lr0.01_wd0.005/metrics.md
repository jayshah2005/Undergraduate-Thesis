# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.888 [0.874, 0.901] |
| six-head small ResNet, SGD, UPGrad | 0.899 [0.886, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.899 | 0.982 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.900 | 0.809 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.964 | 0.934 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.838 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.980 | 0.938 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.876 | 0.849 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.956 | 0.988 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.784 | 0.820 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 223 | 0 | 14 | 11 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 2 | 225 | 3 | 20 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 241 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 2 | 51 | 0 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 243 | 0 | 1 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 219 | 1 | 30 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 2 | 239 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 16 | 37 | 1 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.596 [0.576, 0.618] | 0.706 [0.675, 0.741] | 0.540 [0.513, 0.566] | 0.442 [0.424, 0.462] | 0.544 [0.522, 0.566] |
| six-head small ResNet, SGD, UPGrad | 0.627 [0.611, 0.643] | 0.765 [0.737, 0.788] | 0.556 [0.533, 0.578] | 0.471 [0.456, 0.486] | 0.583 [0.566, 0.599] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 75 | 227 | 266 |
| six-head small ResNet, SGD, UPGrad | 195 | 60 | 219 | 274 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.693 [0.676, 0.709] | 0.703 [0.668, 0.734] | 0.690 [0.673, 0.708] | 0.439 [0.420, 0.458] | 0.541 [0.518, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.701 [0.686, 0.715] | 0.762 [0.734, 0.789] | 0.681 [0.663, 0.697] | 0.451 [0.435, 0.467] | 0.567 [0.549, 0.584] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 180 | 76 | 230 | 512 |
| six-head small ResNet, SGD, UPGrad | 195 | 61 | 237 | 505 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.676 [0.663, 0.688] | 0.656 [0.642, 0.670] | 0.712 [0.687, 0.734] | 0.801 [0.787, 0.814] | 0.721 [0.709, 0.732] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.653, 0.682] | 0.650 [0.631, 0.669] | 0.701 [0.676, 0.723] | 0.793 [0.779, 0.807] | 0.714 [0.700, 0.728] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 418 | 219 | 104 | 257 |
| six-head small ResNet, SGD, UPGrad | 414 | 223 | 108 | 253 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 0.580 [0.563, 0.598] | 0.447 [0.424, 0.470] | 0.730 [0.705, 0.756] | 0.651 [0.627, 0.676] | 0.530 [0.508, 0.551] |
| six-head small ResNet, SGD, UPGrad | 0.572 [0.553, 0.591] | 0.442 [0.414, 0.470] | 0.719 [0.696, 0.744] | 0.639 [0.615, 0.663] | 0.522 [0.498, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 219 | 95 | 257 |
| six-head small ResNet, SGD, UPGrad | 175 | 221 | 99 | 253 |
