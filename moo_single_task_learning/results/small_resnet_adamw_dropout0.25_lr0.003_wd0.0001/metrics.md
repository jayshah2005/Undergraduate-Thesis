# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.865 [0.851, 0.878] |
| six-head small ResNet, AdamW, MGDA | 0.858 [0.842, 0.875] |
| six-head small ResNet, AdamW, MGDA-GN | 0.771 [0.755, 0.787] |
| six-head small ResNet, AdamW, MGDA-LN | 0.787 [0.770, 0.805] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.820 [0.803, 0.835] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.907 | 0.843 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.800 | 0.930 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.992 | 0.939 |
| six-head small ResNet, AdamW, LS | Vidal | 0.760 | 0.754 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.899 | 0.961 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.796 | 0.816 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.964 | 0.976 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.772 | 0.702 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.702 | 0.926 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.880 | 0.625 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.828 | 0.818 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.672 | 0.820 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.790 | 0.817 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.640 | 0.982 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.976 | 0.672 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.740 | 0.797 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 0.875 | 0.804 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 0.668 | 0.971 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 0.964 | 0.806 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 0.772 | 0.751 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 225 | 0 | 7 | 16 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 200 | 5 | 45 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 0 | 248 | 1 |
| six-head small ResNet, AdamW, LS | Vidal | 41 | 15 | 4 | 190 |
| six-head small ResNet, AdamW, MGDA | Baco | 223 | 0 | 0 | 25 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 199 | 3 | 48 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 0 | 241 | 9 |
| six-head small ResNet, AdamW, MGDA | Vidal | 9 | 45 | 3 | 193 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 174 | 28 | 32 | 14 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 220 | 9 | 21 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 41 | 207 | 2 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 14 | 63 | 5 | 168 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 196 | 0 | 52 | 0 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 9 | 160 | 37 | 44 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 2 | 1 | 244 | 3 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 33 | 2 | 30 | 185 |
| six-head small ResNet, AdamW, MGDA-LGN | Baco | 217 | 0 | 9 | 22 |
| six-head small ResNet, AdamW, MGDA-LGN | Cab Franc | 2 | 167 | 42 | 39 |
| six-head small ResNet, AdamW, MGDA-LGN | Chardonnay | 6 | 0 | 241 | 3 |
| six-head small ResNet, AdamW, MGDA-LGN | Vidal | 45 | 5 | 7 | 193 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.553 [0.543, 0.566] | 0.722 [0.702, 0.741] | 0.467 [0.452, 0.481] | 0.412 [0.403, 0.421] | 0.524 [0.513, 0.536] |
| six-head small ResNet, AdamW, MGDA | 0.537 [0.517, 0.557] | 0.608 [0.580, 0.635] | 0.501 [0.477, 0.527] | 0.387 [0.370, 0.403] | 0.473 [0.453, 0.491] |
| six-head small ResNet, AdamW, MGDA-GN | 0.623 [0.612, 0.634] | 0.651 [0.639, 0.659] | 0.609 [0.592, 0.625] | 0.462 [0.452, 0.473] | 0.541 [0.531, 0.550] |
| six-head small ResNet, AdamW, MGDA-LN | 0.632 [0.618, 0.647] | 0.580 [0.561, 0.600] | 0.659 [0.641, 0.680] | 0.468 [0.452, 0.485] | 0.518 [0.503, 0.534] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.615 [0.598, 0.632] | 0.553 [0.525, 0.580] | 0.647 [0.625, 0.669] | 0.448 [0.429, 0.468] | 0.495 [0.475, 0.515] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 184 | 71 | 263 | 230 |
| six-head small ResNet, AdamW, MGDA | 155 | 100 | 246 | 247 |
| six-head small ResNet, AdamW, MGDA-GN | 166 | 89 | 193 | 300 |
| six-head small ResNet, AdamW, MGDA-LN | 148 | 107 | 168 | 325 |
| six-head small ResNet, AdamW, MGDA-LGN | 141 | 114 | 174 | 319 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.628 [0.615, 0.640] | 0.719 [0.699, 0.738] | 0.597 [0.581, 0.613] | 0.381 [0.370, 0.392] | 0.498 [0.485, 0.511] |
| six-head small ResNet, AdamW, MGDA | 0.607 [0.588, 0.625] | 0.605 [0.574, 0.633] | 0.608 [0.585, 0.629] | 0.348 [0.330, 0.364] | 0.442 [0.421, 0.461] |
| six-head small ResNet, AdamW, MGDA-GN | 0.650 [0.638, 0.662] | 0.652 [0.641, 0.664] | 0.650 [0.633, 0.666] | 0.391 [0.380, 0.403] | 0.489 [0.478, 0.499] |
| six-head small ResNet, AdamW, MGDA-LN | 0.685 [0.672, 0.697] | 0.582 [0.562, 0.602] | 0.721 [0.705, 0.736] | 0.419 [0.403, 0.434] | 0.487 [0.471, 0.502] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.648 [0.633, 0.662] | 0.551 [0.523, 0.578] | 0.682 [0.664, 0.698] | 0.374 [0.356, 0.391] | 0.445 [0.425, 0.464] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 184 | 72 | 299 | 443 |
| six-head small ResNet, AdamW, MGDA | 155 | 101 | 291 | 451 |
| six-head small ResNet, AdamW, MGDA-GN | 167 | 89 | 260 | 482 |
| six-head small ResNet, AdamW, MGDA-LN | 149 | 107 | 207 | 535 |
| six-head small ResNet, AdamW, MGDA-LGN | 141 | 115 | 236 | 506 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.663 [0.653, 0.673] | 0.615 [0.603, 0.628] | 0.748 [0.731, 0.765] | 0.812 [0.801, 0.823] | 0.700 [0.690, 0.710] |
| six-head small ResNet, AdamW, MGDA | 0.686 [0.672, 0.699] | 0.725 [0.710, 0.739] | 0.618 [0.590, 0.643] | 0.770 [0.757, 0.782] | 0.747 [0.735, 0.758] |
| six-head small ResNet, AdamW, MGDA-GN | 0.662 [0.650, 0.674] | 0.637 [0.622, 0.653] | 0.706 [0.687, 0.723] | 0.793 [0.782, 0.804] | 0.707 [0.694, 0.719] |
| six-head small ResNet, AdamW, MGDA-LN | 0.694 [0.680, 0.710] | 0.727 [0.710, 0.744] | 0.637 [0.612, 0.665] | 0.779 [0.767, 0.793] | 0.752 [0.740, 0.766] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.666 [0.652, 0.680] | 0.628 [0.609, 0.647] | 0.734 [0.717, 0.753] | 0.806 [0.795, 0.818] | 0.706 [0.691, 0.720] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 392 | 245 | 91 | 270 |
| six-head small ResNet, AdamW, MGDA | 462 | 175 | 138 | 223 |
| six-head small ResNet, AdamW, MGDA-GN | 406 | 231 | 106 | 255 |
| six-head small ResNet, AdamW, MGDA-LN | 463 | 174 | 131 | 230 |
| six-head small ResNet, AdamW, MGDA-LGN | 400 | 237 | 96 | 265 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.564 [0.551, 0.578] | 0.384 [0.364, 0.404] | 0.767 [0.747, 0.784] | 0.650 [0.628, 0.671] | 0.483 [0.464, 0.502] |
| six-head small ResNet, AdamW, MGDA | 0.599 [0.582, 0.616] | 0.568 [0.545, 0.591] | 0.634 [0.605, 0.659] | 0.636 [0.616, 0.655] | 0.600 [0.581, 0.618] |
| six-head small ResNet, AdamW, MGDA-GN | 0.570 [0.555, 0.584] | 0.432 [0.409, 0.455] | 0.724 [0.705, 0.741] | 0.638 [0.618, 0.658] | 0.515 [0.495, 0.536] |
| six-head small ResNet, AdamW, MGDA-LN | 0.608 [0.590, 0.628] | 0.568 [0.543, 0.596] | 0.653 [0.628, 0.679] | 0.648 [0.628, 0.670] | 0.606 [0.585, 0.627] |
| six-head small ResNet, AdamW, MGDA-LGN | 0.582 [0.566, 0.598] | 0.434 [0.407, 0.460] | 0.747 [0.727, 0.767] | 0.659 [0.637, 0.681] | 0.524 [0.499, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 152 | 244 | 82 | 270 |
| six-head small ResNet, AdamW, MGDA | 225 | 171 | 129 | 223 |
| six-head small ResNet, AdamW, MGDA-GN | 171 | 225 | 97 | 255 |
| six-head small ResNet, AdamW, MGDA-LN | 225 | 171 | 122 | 230 |
| six-head small ResNet, AdamW, MGDA-LGN | 172 | 224 | 89 | 263 |
