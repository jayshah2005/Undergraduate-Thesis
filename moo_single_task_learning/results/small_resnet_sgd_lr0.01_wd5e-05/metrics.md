# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.840 [0.824, 0.855] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.851 [0.837, 0.866] |
| six-head small ResNet, SGD, UPGrad | 0.900 [0.888, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.903 | 0.949 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.828 | 0.755 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.932 | 0.963 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.696 | 0.707 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.899 | 0.987 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.896 | 0.749 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.952 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.656 | 0.735 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.964 | 0.934 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.840 | 0.875 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.984 | 0.953 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.812 | 0.832 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 224 | 0 | 0 | 24 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 207 | 6 | 37 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 6 | 233 | 11 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 12 | 61 | 3 | 174 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 223 | 0 | 0 | 25 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 224 | 1 | 25 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 3 | 238 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 3 | 72 | 11 | 164 |
| six-head small ResNet, SGD, UPGrad | Baco | 239 | 0 | 7 | 2 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 210 | 3 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 2 | 0 | 246 | 2 |
| six-head small ResNet, SGD, UPGrad | Vidal | 15 | 30 | 2 | 203 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.594 [0.586, 0.602] | 0.667 [0.647, 0.682] | 0.556 [0.548, 0.564] | 0.437 [0.429, 0.445] | 0.528 [0.516, 0.538] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.595 [0.578, 0.614] | 0.757 [0.722, 0.792] | 0.511 [0.493, 0.531] | 0.445 [0.430, 0.460] | 0.560 [0.540, 0.581] |
| six-head small ResNet, SGD, UPGrad | 0.603 [0.586, 0.620] | 0.761 [0.729, 0.788] | 0.521 [0.501, 0.542] | 0.451 [0.436, 0.466] | 0.566 [0.548, 0.584] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 170 | 85 | 219 | 274 |
| six-head small ResNet, SGD, OSNMF-PGA | 193 | 62 | 241 | 252 |
| six-head small ResNet, SGD, UPGrad | 194 | 61 | 236 | 257 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.692 [0.685, 0.699] | 0.664 [0.645, 0.680] | 0.702 [0.695, 0.709] | 0.435 [0.426, 0.444] | 0.526 [0.513, 0.536] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.688 [0.673, 0.703] | 0.754 [0.719, 0.789] | 0.666 [0.651, 0.681] | 0.438 [0.422, 0.454] | 0.554 [0.533, 0.575] |
| six-head small ResNet, SGD, UPGrad | 0.614 [0.599, 0.628] | 0.758 [0.730, 0.789] | 0.565 [0.547, 0.581] | 0.375 [0.362, 0.388] | 0.502 [0.486, 0.519] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 170 | 86 | 221 | 521 |
| six-head small ResNet, SGD, OSNMF-PGA | 193 | 63 | 248 | 494 |
| six-head small ResNet, SGD, UPGrad | 194 | 62 | 323 | 419 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.673 [0.659, 0.687] | 0.628 [0.611, 0.645] | 0.753 [0.734, 0.773] | 0.818 [0.806, 0.830] | 0.710 [0.696, 0.724] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.675 [0.664, 0.687] | 0.625 [0.612, 0.639] | 0.765 [0.742, 0.787] | 0.824 [0.811, 0.839] | 0.711 [0.700, 0.722] |
| six-head small ResNet, SGD, UPGrad | 0.683 [0.671, 0.695] | 0.637 [0.622, 0.653] | 0.765 [0.745, 0.787] | 0.827 [0.814, 0.840] | 0.720 [0.708, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 400 | 237 | 89 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 398 | 239 | 85 | 276 |
| six-head small ResNet, SGD, UPGrad | 406 | 231 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.584 [0.568, 0.602] | 0.417 [0.389, 0.444] | 0.773 [0.753, 0.793] | 0.673 [0.650, 0.699] | 0.515 [0.490, 0.540] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.584 [0.571, 0.599] | 0.407 [0.386, 0.427] | 0.784 [0.761, 0.807] | 0.679 [0.656, 0.705] | 0.509 [0.490, 0.528] |
| six-head small ResNet, SGD, UPGrad | 0.591 [0.575, 0.607] | 0.419 [0.394, 0.444] | 0.784 [0.764, 0.804] | 0.686 [0.662, 0.710] | 0.520 [0.497, 0.543] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 165 | 231 | 80 | 272 |
| six-head small ResNet, SGD, OSNMF-PGA | 161 | 235 | 76 | 276 |
| six-head small ResNet, SGD, UPGrad | 166 | 230 | 76 | 276 |
