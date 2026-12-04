# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.869 [0.854, 0.883] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.873 [0.858, 0.886] |
| six-head small ResNet, SGD, UPGrad | 0.889 [0.876, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.956 | 0.983 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.792 | 0.776 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.968 | 0.953 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.760 | 0.766 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.956 | 1.000 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.820 | 0.774 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.945 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.760 | 0.782 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.940 | 1.000 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.856 | 0.811 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.960 | 0.945 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.810 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 237 | 0 | 9 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 198 | 3 | 49 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 4 | 56 | 0 | 190 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 237 | 0 | 10 | 1 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 205 | 3 | 42 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 239 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 59 | 1 | 190 |
| six-head small ResNet, SGD, UPGrad | Baco | 233 | 0 | 9 | 6 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 214 | 5 | 31 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 240 | 10 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 50 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.548 [0.527, 0.570] | 0.706 [0.671, 0.741] | 0.467 [0.440, 0.493] | 0.406 [0.389, 0.424] | 0.516 [0.494, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.535 [0.513, 0.555] | 0.714 [0.678, 0.749] | 0.442 [0.416, 0.469] | 0.398 [0.382, 0.414] | 0.511 [0.490, 0.532] |
| six-head small ResNet, SGD, UPGrad | 0.591 [0.574, 0.607] | 0.769 [0.745, 0.792] | 0.499 [0.477, 0.521] | 0.442 [0.429, 0.456] | 0.562 [0.546, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 180 | 75 | 263 | 230 |
| six-head small ResNet, SGD, OSNMF-PGA | 182 | 73 | 275 | 218 |
| six-head small ResNet, SGD, UPGrad | 196 | 59 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.614 [0.595, 0.633] | 0.703 [0.664, 0.738] | 0.584 [0.562, 0.605] | 0.368 [0.351, 0.386] | 0.483 [0.462, 0.505] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.600 [0.582, 0.618] | 0.711 [0.672, 0.746] | 0.562 [0.540, 0.584] | 0.359 [0.343, 0.375] | 0.477 [0.455, 0.497] |
| six-head small ResNet, SGD, UPGrad | 0.645 [0.629, 0.663] | 0.766 [0.742, 0.789] | 0.604 [0.584, 0.624] | 0.400 [0.386, 0.416] | 0.525 [0.509, 0.544] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 180 | 76 | 309 | 433 |
| six-head small ResNet, SGD, OSNMF-PGA | 182 | 74 | 325 | 417 |
| six-head small ResNet, SGD, UPGrad | 196 | 60 | 294 | 448 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.687 [0.670, 0.703] | 0.691 [0.669, 0.711] | 0.681 [0.657, 0.709] | 0.793 [0.779, 0.808] | 0.738 [0.723, 0.753] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.675 [0.659, 0.691] | 0.686 [0.667, 0.705] | 0.657 [0.629, 0.684] | 0.779 [0.764, 0.795] | 0.730 [0.715, 0.744] |
| six-head small ResNet, SGD, UPGrad | 0.656 [0.641, 0.670] | 0.673 [0.658, 0.689] | 0.626 [0.598, 0.654] | 0.761 [0.747, 0.774] | 0.714 [0.701, 0.727] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 440 | 197 | 115 | 246 |
| six-head small ResNet, SGD, OSNMF-PGA | 437 | 200 | 124 | 237 |
| six-head small ResNet, SGD, UPGrad | 429 | 208 | 135 | 226 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.603 [0.582, 0.623] | 0.523 [0.492, 0.553] | 0.693 [0.665, 0.719] | 0.657 [0.634, 0.680] | 0.582 [0.556, 0.607] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.588 [0.567, 0.608] | 0.513 [0.485, 0.540] | 0.673 [0.645, 0.702] | 0.638 [0.614, 0.662] | 0.569 [0.544, 0.592] |
| six-head small ResNet, SGD, UPGrad | 0.555 [0.535, 0.574] | 0.477 [0.452, 0.503] | 0.642 [0.616, 0.670] | 0.600 [0.577, 0.623] | 0.532 [0.509, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 207 | 189 | 108 | 244 |
| six-head small ResNet, SGD, OSNMF-PGA | 203 | 193 | 115 | 237 |
| six-head small ResNet, SGD, UPGrad | 189 | 207 | 126 | 226 |
