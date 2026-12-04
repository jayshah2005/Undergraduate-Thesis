# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.799 [0.783, 0.815] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.803 [0.785, 0.820] |
| six-head small ResNet, SGD, UPGrad | 0.799 [0.778, 0.819] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.855 | 0.914 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.968 | 0.740 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.824 | 0.824 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.548 | 0.725 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.907 | 0.840 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.800 | 0.752 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.884 | 0.957 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.620 | 0.665 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.927 | 0.858 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.748 | 0.792 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.888 | 0.925 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.632 | 0.622 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 212 | 0 | 13 | 23 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 2 | 242 | 1 | 5 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 20 | 206 | 24 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 18 | 65 | 30 | 137 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 225 | 0 | 3 | 20 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 4 | 200 | 3 | 43 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 6 | 8 | 221 | 15 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 33 | 58 | 4 | 155 |
| six-head small ResNet, SGD, UPGrad | Baco | 230 | 0 | 1 | 17 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 187 | 5 | 58 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 7 | 0 | 222 | 21 |
| six-head small ResNet, SGD, UPGrad | Vidal | 31 | 49 | 12 | 158 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.614 [0.594, 0.635] | 0.698 [0.663, 0.733] | 0.570 [0.546, 0.596] | 0.456 [0.437, 0.477] | 0.552 [0.527, 0.575] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.611 [0.592, 0.630] | 0.608 [0.569, 0.643] | 0.613 [0.590, 0.635] | 0.448 [0.427, 0.468] | 0.516 [0.490, 0.541] |
| six-head small ResNet, SGD, UPGrad | 0.571 [0.555, 0.588] | 0.627 [0.600, 0.655] | 0.542 [0.521, 0.564] | 0.415 [0.399, 0.431] | 0.499 [0.480, 0.518] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 178 | 77 | 212 | 281 |
| six-head small ResNet, SGD, OSNMF-PGA | 155 | 100 | 191 | 302 |
| six-head small ResNet, SGD, UPGrad | 160 | 95 | 226 | 267 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.680 [0.662, 0.697] | 0.695 [0.656, 0.730] | 0.675 [0.655, 0.695] | 0.425 [0.405, 0.445] | 0.527 [0.504, 0.551] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.706 [0.692, 0.721] | 0.605 [0.566, 0.645] | 0.741 [0.726, 0.756] | 0.447 [0.426, 0.468] | 0.514 [0.489, 0.540] |
| six-head small ResNet, SGD, UPGrad | 0.593 [0.575, 0.610] | 0.625 [0.594, 0.652] | 0.582 [0.562, 0.602] | 0.340 [0.325, 0.356] | 0.441 [0.422, 0.459] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 178 | 78 | 241 | 501 |
| six-head small ResNet, SGD, OSNMF-PGA | 155 | 101 | 192 | 550 |
| six-head small ResNet, SGD, UPGrad | 160 | 96 | 310 | 432 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.680 [0.664, 0.697] | 0.755 [0.733, 0.776] | 0.548 [0.521, 0.576] | 0.747 [0.735, 0.760] | 0.751 [0.737, 0.766] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.627 [0.612, 0.642] | 0.620 [0.603, 0.639] | 0.640 [0.612, 0.668] | 0.752 [0.738, 0.768] | 0.680 [0.665, 0.694] |
| six-head small ResNet, SGD, UPGrad | 0.680 [0.665, 0.696] | 0.719 [0.700, 0.739] | 0.612 [0.587, 0.640] | 0.766 [0.753, 0.779] | 0.742 [0.728, 0.756] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 481 | 156 | 163 | 198 |
| six-head small ResNet, SGD, OSNMF-PGA | 395 | 242 | 130 | 231 |
| six-head small ResNet, SGD, UPGrad | 458 | 179 | 140 | 221 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.595 [0.574, 0.616] | 0.624 [0.593, 0.654] | 0.562 [0.534, 0.591] | 0.616 [0.597, 0.636] | 0.620 [0.596, 0.642] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.524 [0.505, 0.544] | 0.409 [0.384, 0.434] | 0.653 [0.625, 0.682] | 0.570 [0.546, 0.597] | 0.476 [0.454, 0.501] |
| six-head small ResNet, SGD, UPGrad | 0.594 [0.574, 0.615] | 0.563 [0.535, 0.593] | 0.628 [0.599, 0.653] | 0.630 [0.609, 0.652] | 0.595 [0.572, 0.618] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 247 | 149 | 154 | 198 |
| six-head small ResNet, SGD, OSNMF-PGA | 162 | 234 | 122 | 230 |
| six-head small ResNet, SGD, UPGrad | 223 | 173 | 131 | 221 |
