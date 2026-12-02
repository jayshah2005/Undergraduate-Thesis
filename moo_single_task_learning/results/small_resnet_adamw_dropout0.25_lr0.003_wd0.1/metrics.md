# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.865 [0.852, 0.878] |
| six-head small ResNet, AdamW, MGDA | 0.826 [0.810, 0.841] |
| six-head small ResNet, AdamW, MGDA-GN | 0.814 [0.797, 0.831] |
| six-head small ResNet, AdamW, MGDA-LN | 0.802 [0.788, 0.815] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.944 | 1.000 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.856 | 0.733 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.984 | 0.976 |
| six-head small ResNet, AdamW, LS | Vidal | 0.676 | 0.768 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.940 | 0.910 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.796 | 0.724 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.984 | 0.891 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.584 | 0.764 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.750 | 0.791 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.796 | 0.909 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.972 | 0.871 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.736 | 0.694 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.827 | 0.732 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.712 | 0.957 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.972 | 0.725 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.696 | 0.883 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 234 | 0 | 1 | 13 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 214 | 1 | 35 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 1 | 246 | 3 |
| six-head small ResNet, AdamW, LS | Vidal | 0 | 77 | 4 | 169 |
| six-head small ResNet, AdamW, MGDA | Baco | 233 | 0 | 14 | 1 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 3 | 199 | 7 | 41 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 1 | 246 | 3 |
| six-head small ResNet, AdamW, MGDA | Vidal | 20 | 75 | 9 | 146 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 186 | 0 | 31 | 31 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 2 | 199 | 3 | 46 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 2 | 1 | 243 | 4 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 45 | 19 | 2 | 184 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 205 | 0 | 41 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 24 | 178 | 29 | 19 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 5 | 0 | 243 | 2 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 46 | 8 | 22 | 174 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.576 [0.563, 0.590] | 0.675 [0.659, 0.690] | 0.525 [0.509, 0.544] | 0.424 [0.413, 0.435] | 0.520 [0.509, 0.533] |
| six-head small ResNet, AdamW, MGDA | 0.636 [0.619, 0.654] | 0.608 [0.580, 0.635] | 0.651 [0.629, 0.673] | 0.474 [0.454, 0.494] | 0.533 [0.511, 0.552] |
| six-head small ResNet, AdamW, MGDA-GN | 0.567 [0.548, 0.587] | 0.627 [0.596, 0.655] | 0.535 [0.511, 0.562] | 0.411 [0.394, 0.429] | 0.497 [0.476, 0.516] |
| six-head small ResNet, AdamW, MGDA-LN | 0.564 [0.549, 0.579] | 0.678 [0.655, 0.698] | 0.505 [0.487, 0.523] | 0.415 [0.403, 0.427] | 0.515 [0.500, 0.529] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 172 | 83 | 234 | 259 |
| six-head small ResNet, AdamW, MGDA | 155 | 100 | 172 | 321 |
| six-head small ResNet, AdamW, MGDA-GN | 160 | 95 | 229 | 264 |
| six-head small ResNet, AdamW, MGDA-LN | 173 | 82 | 244 | 249 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.675 [0.664, 0.685] | 0.672 [0.652, 0.688] | 0.677 [0.664, 0.689] | 0.417 [0.406, 0.429] | 0.515 [0.502, 0.527] |
| six-head small ResNet, AdamW, MGDA | 0.711 [0.696, 0.726] | 0.605 [0.578, 0.633] | 0.748 [0.730, 0.765] | 0.453 [0.433, 0.474] | 0.518 [0.497, 0.539] |
| six-head small ResNet, AdamW, MGDA-GN | 0.653 [0.636, 0.670] | 0.625 [0.594, 0.652] | 0.663 [0.643, 0.683] | 0.390 [0.371, 0.409] | 0.480 [0.459, 0.500] |
| six-head small ResNet, AdamW, MGDA-LN | 0.636 [0.621, 0.651] | 0.676 [0.652, 0.695] | 0.623 [0.605, 0.640] | 0.382 [0.368, 0.396] | 0.488 [0.473, 0.504] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 172 | 84 | 240 | 502 |
| six-head small ResNet, AdamW, MGDA | 155 | 101 | 187 | 555 |
| six-head small ResNet, AdamW, MGDA-GN | 160 | 96 | 250 | 492 |
| six-head small ResNet, AdamW, MGDA-LN | 173 | 83 | 280 | 462 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.679 [0.665, 0.693] | 0.658 [0.641, 0.675] | 0.717 [0.693, 0.742] | 0.804 [0.790, 0.819] | 0.724 [0.710, 0.736] |
| six-head small ResNet, AdamW, MGDA | 0.676 [0.662, 0.690] | 0.648 [0.631, 0.666] | 0.726 [0.704, 0.748] | 0.807 [0.793, 0.821] | 0.719 [0.705, 0.732] |
| six-head small ResNet, AdamW, MGDA-GN | 0.669 [0.655, 0.683] | 0.678 [0.659, 0.695] | 0.654 [0.632, 0.679] | 0.776 [0.763, 0.788] | 0.724 [0.710, 0.737] |
| six-head small ResNet, AdamW, MGDA-LN | 0.654 [0.641, 0.668] | 0.600 [0.582, 0.617] | 0.751 [0.729, 0.773] | 0.809 [0.795, 0.823] | 0.689 [0.675, 0.703] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 419 | 218 | 102 | 259 |
| six-head small ResNet, AdamW, MGDA | 413 | 224 | 99 | 262 |
| six-head small ResNet, AdamW, MGDA-GN | 432 | 205 | 125 | 236 |
| six-head small ResNet, AdamW, MGDA-LN | 382 | 255 | 90 | 271 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.587 [0.568, 0.606] | 0.455 [0.429, 0.482] | 0.736 [0.710, 0.761] | 0.659 [0.634, 0.685] | 0.538 [0.513, 0.563] |
| six-head small ResNet, AdamW, MGDA | 0.580 [0.561, 0.598] | 0.437 [0.409, 0.462] | 0.741 [0.719, 0.764] | 0.655 [0.631, 0.680] | 0.524 [0.498, 0.549] |
| six-head small ResNet, AdamW, MGDA-GN | 0.575 [0.556, 0.594] | 0.490 [0.460, 0.518] | 0.670 [0.648, 0.696] | 0.626 [0.603, 0.648] | 0.550 [0.525, 0.573] |
| six-head small ResNet, AdamW, MGDA-LN | 0.568 [0.553, 0.583] | 0.391 [0.369, 0.414] | 0.767 [0.744, 0.787] | 0.654 [0.629, 0.679] | 0.490 [0.468, 0.511] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 216 | 93 | 259 |
| six-head small ResNet, AdamW, MGDA | 173 | 223 | 91 | 261 |
| six-head small ResNet, AdamW, MGDA-GN | 194 | 202 | 116 | 236 |
| six-head small ResNet, AdamW, MGDA-LN | 155 | 241 | 82 | 270 |
