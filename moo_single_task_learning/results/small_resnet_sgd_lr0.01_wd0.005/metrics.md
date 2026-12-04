# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.873 [0.860, 0.887] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.896 [0.883, 0.909] |
| six-head small ResNet, SGD, UPGrad | 0.878 [0.863, 0.891] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.927 | 0.970 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.808 | 0.815 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.964 | 0.964 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.792 | 0.753 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.964 | 0.976 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.872 | 0.813 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.960 | 0.984 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.817 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.952 | 0.987 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.772 | 0.814 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.968 | 0.968 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.820 | 0.754 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 230 | 1 | 1 | 16 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 202 | 8 | 40 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 7 | 45 | 0 | 198 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 239 | 0 | 1 | 8 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 218 | 3 | 29 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 2 | 240 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 5 | 48 | 0 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 236 | 0 | 2 | 10 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 193 | 5 | 52 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 3 | 0 | 242 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0 | 44 | 1 | 205 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.567 [0.551, 0.583] | 0.753 [0.725, 0.780] | 0.471 [0.452, 0.489] | 0.424 [0.411, 0.437] | 0.542 [0.525, 0.559] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.618 [0.598, 0.639] | 0.788 [0.753, 0.824] | 0.529 [0.505, 0.554] | 0.464 [0.447, 0.482] | 0.584 [0.563, 0.606] |
| six-head small ResNet, SGD, UPGrad | 0.575 [0.559, 0.591] | 0.745 [0.710, 0.780] | 0.487 [0.469, 0.503] | 0.429 [0.415, 0.443] | 0.544 [0.525, 0.563] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 192 | 63 | 261 | 232 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 54 | 232 | 261 |
| six-head small ResNet, SGD, UPGrad | 190 | 65 | 253 | 240 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.662 [0.649, 0.677] | 0.750 [0.719, 0.777] | 0.632 [0.617, 0.647] | 0.413 [0.399, 0.428] | 0.533 [0.515, 0.551] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.701 [0.685, 0.717] | 0.785 [0.750, 0.824] | 0.673 [0.655, 0.690] | 0.453 [0.436, 0.471] | 0.574 [0.552, 0.597] |
| six-head small ResNet, SGD, UPGrad | 0.633 [0.620, 0.645] | 0.742 [0.707, 0.773] | 0.596 [0.582, 0.608] | 0.388 [0.374, 0.400] | 0.509 [0.490, 0.526] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 192 | 64 | 273 | 469 |
| six-head small ResNet, SGD, OSNMF-PGA | 201 | 55 | 243 | 499 |
| six-head small ResNet, SGD, UPGrad | 190 | 66 | 300 | 442 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.687 [0.676, 0.698] | 0.684 [0.672, 0.697] | 0.693 [0.670, 0.715] | 0.797 [0.785, 0.809] | 0.736 [0.727, 0.746] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.685 [0.676, 0.694] | 0.680 [0.669, 0.691] | 0.695 [0.681, 0.709] | 0.797 [0.789, 0.806] | 0.734 [0.725, 0.742] |
| six-head small ResNet, SGD, UPGrad | 0.668 [0.655, 0.682] | 0.634 [0.619, 0.650] | 0.729 [0.706, 0.753] | 0.805 [0.791, 0.819] | 0.709 [0.697, 0.722] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 436 | 201 | 111 | 250 |
| six-head small ResNet, SGD, OSNMF-PGA | 433 | 204 | 110 | 251 |
| six-head small ResNet, SGD, UPGrad | 404 | 233 | 98 | 263 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.595 [0.580, 0.610] | 0.492 [0.472, 0.513] | 0.710 [0.688, 0.733] | 0.657 [0.636, 0.676] | 0.563 [0.545, 0.580] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.592 [0.582, 0.604] | 0.487 [0.470, 0.505] | 0.710 [0.696, 0.724] | 0.654 [0.641, 0.668] | 0.559 [0.543, 0.574] |
| six-head small ResNet, SGD, UPGrad | 0.571 [0.553, 0.588] | 0.414 [0.389, 0.439] | 0.747 [0.722, 0.770] | 0.648 [0.622, 0.673] | 0.505 [0.481, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 195 | 201 | 102 | 250 |
| six-head small ResNet, SGD, OSNMF-PGA | 193 | 203 | 102 | 250 |
| six-head small ResNet, SGD, UPGrad | 164 | 232 | 89 | 263 |
