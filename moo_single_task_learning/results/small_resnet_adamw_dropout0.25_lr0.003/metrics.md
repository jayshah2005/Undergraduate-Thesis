# Six-head CNN (MOO): small ResNet, AdamW, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, AdamW, LS | 0.891 [0.880, 0.902] |
| six-head small ResNet, AdamW, MGDA | 0.773 [0.753, 0.791] |
| six-head small ResNet, AdamW, MGDA-GN | 0.806 [0.787, 0.826] |
| six-head small ResNet, AdamW, MGDA-LN | 0.841 [0.826, 0.858] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 0.984 | 0.844 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0.808 | 0.967 |
| six-head small ResNet, AdamW, LS | Chardonnay | 0.988 | 0.943 |
| six-head small ResNet, AdamW, LS | Vidal | 0.784 | 0.824 |
| six-head small ResNet, AdamW, MGDA | Baco | 0.827 | 0.911 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0.616 | 0.794 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0.904 | 0.938 |
| six-head small ResNet, AdamW, MGDA | Vidal | 0.744 | 0.550 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 0.831 | 0.967 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0.844 | 0.715 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0.956 | 0.766 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 0.592 | 0.831 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 0.754 | 1.000 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0.860 | 0.799 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0.968 | 0.840 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0.780 | 0.768 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, AdamW, LS | Cab Franc | 0 | 202 | 11 | 37 |
| six-head small ResNet, AdamW, LS | Chardonnay | 1 | 0 | 247 | 2 |
| six-head small ResNet, AdamW, LS | Vidal | 44 | 7 | 3 | 196 |
| six-head small ResNet, AdamW, MGDA | Baco | 205 | 0 | 0 | 43 |
| six-head small ResNet, AdamW, MGDA | Cab Franc | 0 | 154 | 8 | 88 |
| six-head small ResNet, AdamW, MGDA | Chardonnay | 0 | 3 | 226 | 21 |
| six-head small ResNet, AdamW, MGDA | Vidal | 20 | 37 | 7 | 186 |
| six-head small ResNet, AdamW, MGDA-GN | Baco | 206 | 15 | 23 | 4 |
| six-head small ResNet, AdamW, MGDA-GN | Cab Franc | 0 | 211 | 18 | 21 |
| six-head small ResNet, AdamW, MGDA-GN | Chardonnay | 0 | 6 | 239 | 5 |
| six-head small ResNet, AdamW, MGDA-GN | Vidal | 7 | 63 | 32 | 148 |
| six-head small ResNet, AdamW, MGDA-LN | Baco | 187 | 0 | 34 | 27 |
| six-head small ResNet, AdamW, MGDA-LN | Cab Franc | 0 | 215 | 7 | 28 |
| six-head small ResNet, AdamW, MGDA-LN | Chardonnay | 0 | 4 | 242 | 4 |
| six-head small ResNet, AdamW, MGDA-LN | Vidal | 0 | 50 | 5 | 195 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.564 [0.548, 0.580] | 0.565 [0.537, 0.596] | 0.564 [0.546, 0.582] | 0.401 [0.385, 0.418] | 0.469 [0.449, 0.491] |
| six-head small ResNet, AdamW, MGDA | 0.614 [0.592, 0.634] | 0.584 [0.549, 0.616] | 0.629 [0.602, 0.653] | 0.449 [0.426, 0.471] | 0.508 [0.482, 0.531] |
| six-head small ResNet, AdamW, MGDA-GN | 0.639 [0.628, 0.650] | 0.725 [0.698, 0.749] | 0.594 [0.586, 0.602] | 0.481 [0.470, 0.491] | 0.578 [0.562, 0.592] |
| six-head small ResNet, AdamW, MGDA-LN | 0.587 [0.574, 0.600] | 0.702 [0.675, 0.725] | 0.527 [0.511, 0.544] | 0.434 [0.422, 0.447] | 0.537 [0.520, 0.551] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 144 | 111 | 215 | 278 |
| six-head small ResNet, AdamW, MGDA | 149 | 106 | 183 | 310 |
| six-head small ResNet, AdamW, MGDA-GN | 185 | 70 | 200 | 293 |
| six-head small ResNet, AdamW, MGDA-LN | 179 | 76 | 233 | 260 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.661 [0.650, 0.672] | 0.609 [0.595, 0.623] | 0.753 [0.737, 0.770] | 0.813 [0.802, 0.825] | 0.697 [0.685, 0.708] |
| six-head small ResNet, AdamW, MGDA | 0.690 [0.678, 0.702] | 0.747 [0.732, 0.763] | 0.590 [0.568, 0.609] | 0.763 [0.753, 0.773] | 0.755 [0.744, 0.765] |
| six-head small ResNet, AdamW, MGDA-GN | 0.658 [0.645, 0.670] | 0.669 [0.651, 0.684] | 0.640 [0.623, 0.659] | 0.766 [0.756, 0.776] | 0.714 [0.701, 0.726] |
| six-head small ResNet, AdamW, MGDA-LN | 0.641 [0.624, 0.658] | 0.587 [0.564, 0.611] | 0.737 [0.712, 0.762] | 0.797 [0.781, 0.814] | 0.676 [0.657, 0.694] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 388 | 249 | 89 | 272 |
| six-head small ResNet, AdamW, MGDA | 476 | 161 | 148 | 213 |
| six-head small ResNet, AdamW, MGDA-GN | 426 | 211 | 130 | 231 |
| six-head small ResNet, AdamW, MGDA-LN | 374 | 263 | 95 | 266 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 0.563 [0.548, 0.578] | 0.376 [0.354, 0.399] | 0.773 [0.756, 0.790] | 0.651 [0.628, 0.673] | 0.477 [0.454, 0.498] |
| six-head small ResNet, AdamW, MGDA | 0.604 [0.588, 0.620] | 0.604 [0.581, 0.626] | 0.605 [0.582, 0.625] | 0.632 [0.616, 0.648] | 0.618 [0.600, 0.635] |
| six-head small ResNet, AdamW, MGDA-GN | 0.579 [0.564, 0.594] | 0.513 [0.492, 0.533] | 0.653 [0.636, 0.673] | 0.625 [0.609, 0.641] | 0.563 [0.546, 0.580] |
| six-head small ResNet, AdamW, MGDA-LN | 0.572 [0.552, 0.592] | 0.412 [0.379, 0.442] | 0.753 [0.727, 0.778] | 0.652 [0.624, 0.679] | 0.505 [0.474, 0.534] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, AdamW, LS | 149 | 247 | 80 | 272 |
| six-head small ResNet, AdamW, MGDA | 239 | 157 | 139 | 213 |
| six-head small ResNet, AdamW, MGDA-GN | 203 | 193 | 122 | 230 |
| six-head small ResNet, AdamW, MGDA-LN | 163 | 233 | 87 | 265 |
