# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.851 [0.836, 0.866] |
| six-head small ResNet, AdamW, MGDA | 0.838 [0.821, 0.854] |
| six-head small ResNet, AdamW, MGDA-GN | 0.842 [0.826, 0.857] |
| six-head small ResNet, AdamW, MGDA-LN | 0.783 [0.764, 0.801] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.871 | 0.809 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.924 | 0.837 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.888 | 0.899 |
| six-head small ResNet, AdamW, LS | Vidal | 0.720 | 0.865 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.956 | 0.898 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.728 | 0.798 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.980 | 0.950 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.688 | 0.694 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.867 | 0.853 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.828 | 0.881 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.992 | 0.867 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.680 | 0.756 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.754 | 0.949 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.576 | 0.966 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.968 | 0.680 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.832 | 0.703 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 216 | 0 | 16 | 16 |
| six-head small ResNet, AdamW, LS | Cab Franc | 6 | 231 | 3 | 10 |
| six-head small ResNet, AdamW, LS | Chardonnay | 24 | 2 | 222 | 2 |
| six-head small ResNet, AdamW, LS | Vidal | 21 | 43 | 6 | 180 |
| six-head small ResNet, AdamW, MGDA | Baco | 237 | 0 | 5 | 6 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 182 | 3 | 65 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 0 | 245 | 5 |
| six-head small ResNet, AdamW, MGDA | Vidal | 27 | 46 | 5 | 172 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 215 | 0 | 15 | 18 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 2 | 207 | 6 | 35 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 0 | 248 | 2 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 35 | 28 | 17 | 170 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 187 | 0 | 53 | 8 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 1 | 144 | 31 | 74 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 2 | 0 | 242 | 6 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 7 | 5 | 30 | 208 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.580 [0.564, 0.596] | 0.678 [0.651, 0.706] | 0.529 [0.509, 0.550] | 0.427 [0.413, 0.441] | 0.524 [0.507, 0.541] |
| six-head small ResNet, AdamW, MGDA | 0.572 [0.556, 0.588] | 0.690 [0.663, 0.722] | 0.511 [0.491, 0.531] | 0.422 [0.408, 0.437] | 0.524 [0.506, 0.543] |
| six-head small ResNet, AdamW, MGDA-GN | 0.602 [0.584, 0.620] | 0.635 [0.604, 0.667] | 0.584 [0.562, 0.606] | 0.441 [0.423, 0.460] | 0.521 [0.499, 0.542] |
| six-head small ResNet, AdamW, MGDA-LN | 0.594 [0.578, 0.610] | 0.627 [0.600, 0.651] | 0.576 [0.556, 0.596] | 0.434 [0.418, 0.449] | 0.513 [0.494, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 173 | 82 | 232 | 261 |
| six-head small ResNet, AdamW, MGDA | 176 | 79 | 241 | 252 |
| six-head small ResNet, AdamW, MGDA-GN | 162 | 93 | 205 | 288 |
| six-head small ResNet, AdamW, MGDA-LN | 160 | 95 | 209 | 284 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.607 [0.592, 0.622] | 0.676 [0.648, 0.703] | 0.584 [0.566, 0.602] | 0.359 [0.346, 0.372] | 0.469 [0.452, 0.485] |
| six-head small ResNet, AdamW, MGDA | 0.650 [0.635, 0.664] | 0.688 [0.656, 0.719] | 0.637 [0.621, 0.654] | 0.396 [0.380, 0.411] | 0.502 [0.483, 0.521] |
| six-head small ResNet, AdamW, MGDA-GN | 0.678 [0.663, 0.693] | 0.633 [0.598, 0.664] | 0.694 [0.677, 0.712] | 0.416 [0.398, 0.435] | 0.502 [0.480, 0.523] |
| six-head small ResNet, AdamW, MGDA-LN | 0.647 [0.633, 0.660] | 0.625 [0.598, 0.648] | 0.655 [0.640, 0.671] | 0.385 [0.369, 0.399] | 0.476 [0.457, 0.493] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 173 | 83 | 309 | 433 |
| six-head small ResNet, AdamW, MGDA | 176 | 80 | 269 | 473 |
| six-head small ResNet, AdamW, MGDA-GN | 162 | 94 | 227 | 515 |
| six-head small ResNet, AdamW, MGDA-LN | 160 | 96 | 256 | 486 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.690 [0.677, 0.703] | 0.658 [0.642, 0.673] | 0.748 [0.726, 0.773] | 0.822 [0.807, 0.836] | 0.731 [0.718, 0.743] |
| six-head small ResNet, AdamW, MGDA | 0.662 [0.648, 0.675] | 0.604 [0.587, 0.620] | 0.765 [0.745, 0.784] | 0.819 [0.805, 0.833] | 0.696 [0.682, 0.709] |
| six-head small ResNet, AdamW, MGDA-GN | 0.710 [0.697, 0.723] | 0.771 [0.757, 0.785] | 0.604 [0.579, 0.629] | 0.774 [0.763, 0.787] | 0.773 [0.762, 0.783] |
| six-head small ResNet, AdamW, MGDA-LN | 0.679 [0.660, 0.697] | 0.689 [0.666, 0.713] | 0.662 [0.632, 0.693] | 0.783 [0.766, 0.799] | 0.733 [0.716, 0.750] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 419 | 218 | 91 | 270 |
| six-head small ResNet, AdamW, MGDA | 385 | 252 | 85 | 276 |
| six-head small ResNet, AdamW, MGDA-GN | 491 | 146 | 143 | 218 |
| six-head small ResNet, AdamW, MGDA-LN | 439 | 198 | 122 | 239 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.602 [0.584, 0.618] | 0.455 [0.429, 0.477] | 0.767 [0.741, 0.793] | 0.687 [0.662, 0.712] | 0.547 [0.524, 0.568] |
| six-head small ResNet, AdamW, MGDA | 0.568 [0.552, 0.586] | 0.379 [0.354, 0.404] | 0.781 [0.759, 0.804] | 0.661 [0.634, 0.690] | 0.482 [0.456, 0.507] |
| six-head small ResNet, AdamW, MGDA-GN | 0.627 [0.610, 0.644] | 0.634 [0.611, 0.657] | 0.619 [0.594, 0.645] | 0.652 [0.635, 0.669] | 0.643 [0.625, 0.660] |
| six-head small ResNet, AdamW, MGDA-LN | 0.592 [0.568, 0.618] | 0.520 [0.485, 0.558] | 0.673 [0.639, 0.705] | 0.642 [0.615, 0.670] | 0.575 [0.546, 0.604] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 180 | 216 | 82 | 270 |
| six-head small ResNet, AdamW, MGDA | 150 | 246 | 77 | 275 |
| six-head small ResNet, AdamW, MGDA-GN | 251 | 145 | 134 | 218 |
| six-head small ResNet, AdamW, MGDA-LN | 206 | 190 | 115 | 237 |
