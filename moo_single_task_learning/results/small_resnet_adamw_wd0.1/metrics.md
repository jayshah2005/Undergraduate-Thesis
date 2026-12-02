# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.863 [0.849, 0.877] |
| six-head small ResNet, AdamW, MGDA | 0.838 [0.822, 0.853] |
| six-head small ResNet, AdamW, MGDA-GN | 0.762 [0.748, 0.775] |
| six-head small ResNet, AdamW, MGDA-LN | 0.810 [0.792, 0.827] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.802 [0.786, 0.818] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.887 | 0.995 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.828 | 0.815 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.928 | 0.983 |
| six-head small ResNet, AdamW, LS | Vidal | 0.808 | 0.704 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.859 | 0.914 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.724 | 0.854 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.980 | 0.869 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.788 | 0.727 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.766 | 0.964 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.788 | 0.652 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.972 | 0.734 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.520 | 0.774 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.923 | 0.877 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.812 | 0.730 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.864 | 0.923 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.640 | 0.711 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.879 | 0.826 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.728 | 0.867 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.968 | 0.766 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.632 | 0.760 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 220 | 0 | 3 | 25 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 207 | 1 | 42 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0 | 0 | 232 | 18 |
| six-head small ResNet, AdamW, LS | Vidal | 1 | 47 | 0 | 202 |
| six-head small ResNet, AdamW, MGDA | Baco | 213 | 0 | 21 | 14 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 181 | 12 | 57 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 1 | 1 | 245 | 3 |
| six-head small ResNet, AdamW, MGDA | Vidal | 19 | 30 | 4 | 197 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 190 | 14 | 14 | 30 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 197 | 46 | 7 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 6 | 243 | 1 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 7 | 85 | 28 | 130 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 229 | 1 | 1 | 17 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 9 | 203 | 4 | 34 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 1 | 19 | 216 | 14 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 22 | 55 | 13 | 160 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 218 | 0 | 15 | 15 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0 | 182 | 39 | 29 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0 | 2 | 242 | 6 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 46 | 26 | 20 | 158 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.612 [0.591, 0.632] | 0.651 [0.612, 0.686] | 0.592 [0.568, 0.615] | 0.452 [0.432, 0.472] | 0.534 [0.509, 0.558] |
| six-head small ResNet, AdamW, MGDA | 0.619 [0.602, 0.635] | 0.471 [0.435, 0.502] | 0.696 [0.677, 0.714] | 0.444 [0.421, 0.466] | 0.457 [0.431, 0.482] |
| six-head small ResNet, AdamW, MGDA-GN | 0.610 [0.592, 0.627] | 0.616 [0.588, 0.639] | 0.606 [0.584, 0.629] | 0.447 [0.429, 0.465] | 0.518 [0.498, 0.536] |
| six-head small ResNet, AdamW, MGDA-LN | 0.561 [0.544, 0.579] | 0.706 [0.678, 0.737] | 0.487 [0.465, 0.509] | 0.416 [0.401, 0.430] | 0.523 [0.506, 0.542] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.619 [0.598, 0.639] | 0.682 [0.643, 0.718] | 0.586 [0.562, 0.611] | 0.460 [0.440, 0.481] | 0.550 [0.525, 0.574] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 166 | 89 | 201 | 292 |
| six-head small ResNet, AdamW, MGDA | 120 | 135 | 150 | 343 |
| six-head small ResNet, AdamW, MGDA-GN | 157 | 98 | 194 | 299 |
| six-head small ResNet, AdamW, MGDA-LN | 180 | 75 | 253 | 240 |
| six-head small ResNet, AdamW, MGDA-LGN | 174 | 81 | 204 | 289 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.701 [0.686, 0.716] | 0.648 [0.613, 0.688] | 0.720 [0.704, 0.736] | 0.444 [0.424, 0.464] | 0.527 [0.502, 0.552] |
| six-head small ResNet, AdamW, MGDA | 0.712 [0.699, 0.724] | 0.469 [0.434, 0.500] | 0.796 [0.783, 0.809] | 0.443 [0.419, 0.465] | 0.455 [0.429, 0.480] |
| six-head small ResNet, AdamW, MGDA-GN | 0.694 [0.680, 0.709] | 0.613 [0.586, 0.637] | 0.722 [0.705, 0.740] | 0.433 [0.415, 0.452] | 0.507 [0.488, 0.526] |
| six-head small ResNet, AdamW, MGDA-LN | 0.636 [0.619, 0.652] | 0.703 [0.672, 0.730] | 0.613 [0.593, 0.632] | 0.385 [0.370, 0.401] | 0.498 [0.480, 0.516] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.676 [0.657, 0.694] | 0.680 [0.641, 0.719] | 0.675 [0.654, 0.694] | 0.419 [0.398, 0.440] | 0.519 [0.493, 0.543] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 166 | 90 | 208 | 534 |
| six-head small ResNet, AdamW, MGDA | 120 | 136 | 151 | 591 |
| six-head small ResNet, AdamW, MGDA-GN | 157 | 99 | 206 | 536 |
| six-head small ResNet, AdamW, MGDA-LN | 180 | 76 | 287 | 455 |
| six-head small ResNet, AdamW, MGDA-LGN | 174 | 82 | 241 | 501 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.674 [0.661, 0.687] | 0.636 [0.620, 0.653] | 0.742 [0.720, 0.765] | 0.813 [0.800, 0.826] | 0.714 [0.701, 0.726] |
| six-head small ResNet, AdamW, MGDA | 0.690 [0.676, 0.704] | 0.732 [0.713, 0.750] | 0.618 [0.596, 0.643] | 0.772 [0.760, 0.783] | 0.751 [0.738, 0.763] |
| six-head small ResNet, AdamW, MGDA-GN | 0.656 [0.639, 0.672] | 0.604 [0.584, 0.625] | 0.748 [0.723, 0.773] | 0.809 [0.792, 0.825] | 0.692 [0.675, 0.708] |
| six-head small ResNet, AdamW, MGDA-LN | 0.650 [0.633, 0.666] | 0.601 [0.581, 0.623] | 0.737 [0.712, 0.762] | 0.801 [0.784, 0.818] | 0.687 [0.670, 0.704] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.685 [0.669, 0.702] | 0.719 [0.699, 0.739] | 0.626 [0.596, 0.657] | 0.772 [0.757, 0.788] | 0.745 [0.731, 0.760] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 405 | 232 | 93 | 268 |
| six-head small ResNet, AdamW, MGDA | 466 | 171 | 138 | 223 |
| six-head small ResNet, AdamW, MGDA-GN | 385 | 252 | 91 | 270 |
| six-head small ResNet, AdamW, MGDA-LN | 383 | 254 | 95 | 266 |
| six-head small ResNet, AdamW, MGDA-LGN | 458 | 179 | 135 | 226 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.582 [0.566, 0.598] | 0.424 [0.399, 0.449] | 0.759 [0.736, 0.781] | 0.664 [0.640, 0.688] | 0.518 [0.495, 0.540] |
| six-head small ResNet, AdamW, MGDA | 0.608 [0.591, 0.626] | 0.586 [0.561, 0.611] | 0.634 [0.611, 0.656] | 0.643 [0.625, 0.660] | 0.613 [0.593, 0.632] |
| six-head small ResNet, AdamW, MGDA-GN | 0.567 [0.547, 0.587] | 0.391 [0.361, 0.422] | 0.764 [0.739, 0.790] | 0.651 [0.621, 0.682] | 0.489 [0.459, 0.517] |
| six-head small ResNet, AdamW, MGDA-LN | 0.555 [0.533, 0.576] | 0.376 [0.343, 0.409] | 0.756 [0.730, 0.781] | 0.634 [0.601, 0.665] | 0.472 [0.440, 0.503] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.596 [0.576, 0.619] | 0.558 [0.528, 0.591] | 0.639 [0.608, 0.670] | 0.635 [0.613, 0.660] | 0.594 [0.569, 0.618] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 168 | 228 | 85 | 267 |
| six-head small ResNet, AdamW, MGDA | 232 | 164 | 129 | 223 |
| six-head small ResNet, AdamW, MGDA-GN | 155 | 241 | 83 | 269 |
| six-head small ResNet, AdamW, MGDA-LN | 149 | 247 | 86 | 266 |
| six-head small ResNet, AdamW, MGDA-LGN | 221 | 175 | 127 | 225 |
