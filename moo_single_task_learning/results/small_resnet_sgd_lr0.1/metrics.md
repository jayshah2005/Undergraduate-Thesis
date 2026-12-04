# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.830 [0.815, 0.844] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.869 [0.853, 0.885] |
| six-head small ResNet, SGD, UPGrad | 0.877 [0.863, 0.892] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.948 | 0.880 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.924 | 0.736 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.952 | 0.872 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.496 | 0.861 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.907 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.872 | 0.793 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.940 | 0.925 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.756 | 0.778 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.907 | 0.815 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.880 | 0.932 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.956 | 0.945 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.764 | 0.820 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 235 | 0 | 5 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 3 | 231 | 8 | 8 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 8 | 238 | 4 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 29 | 75 | 22 | 124 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 225 | 0 | 7 | 16 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 218 | 1 | 31 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 8 | 235 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 49 | 11 | 189 |
| six-head small ResNet, SGD, UPGrad | Baco | 225 | 0 | 8 | 15 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 11 | 220 | 1 | 18 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 2 | 0 | 239 | 9 |
| six-head small ResNet, SGD, UPGrad | Vidal | 38 | 16 | 5 | 191 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.631 [0.615, 0.647] | 0.608 [0.580, 0.631] | 0.643 [0.621, 0.663] | 0.468 [0.450, 0.486] | 0.529 [0.510, 0.548] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.660 [0.646, 0.675] | 0.596 [0.569, 0.620] | 0.694 [0.675, 0.712] | 0.502 [0.483, 0.520] | 0.545 [0.525, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.624 [0.607, 0.640] | 0.690 [0.659, 0.722] | 0.590 [0.570, 0.609] | 0.466 [0.449, 0.482] | 0.556 [0.536, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 155 | 100 | 176 | 317 |
| six-head small ResNet, SGD, OSNMF-PGA | 152 | 103 | 151 | 342 |
| six-head small ResNet, SGD, UPGrad | 176 | 79 | 202 | 291 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.718 [0.704, 0.731] | 0.605 [0.578, 0.629] | 0.757 [0.741, 0.772] | 0.463 [0.443, 0.482] | 0.525 [0.503, 0.543] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.741 [0.729, 0.753] | 0.594 [0.566, 0.617] | 0.792 [0.780, 0.805] | 0.497 [0.477, 0.515] | 0.541 [0.520, 0.560] |
| six-head small ResNet, SGD, UPGrad | 0.703 [0.689, 0.716] | 0.688 [0.656, 0.719] | 0.709 [0.694, 0.724] | 0.449 [0.432, 0.466] | 0.543 [0.522, 0.564] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 155 | 101 | 180 | 562 |
| six-head small ResNet, SGD, OSNMF-PGA | 152 | 104 | 154 | 588 |
| six-head small ResNet, SGD, UPGrad | 176 | 80 | 216 | 526 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.666 [0.651, 0.680] | 0.684 [0.664, 0.703] | 0.634 [0.615, 0.654] | 0.768 [0.757, 0.778] | 0.724 [0.709, 0.737] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.683 [0.672, 0.695] | 0.771 [0.757, 0.786] | 0.529 [0.510, 0.548] | 0.743 [0.734, 0.752] | 0.757 [0.747, 0.767] |
| six-head small ResNet, SGD, UPGrad | 0.670 [0.657, 0.683] | 0.622 [0.604, 0.639] | 0.756 [0.737, 0.776] | 0.818 [0.806, 0.830] | 0.707 [0.693, 0.720] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 436 | 201 | 132 | 229 |
| six-head small ResNet, SGD, OSNMF-PGA | 491 | 146 | 170 | 191 |
| six-head small ResNet, SGD, UPGrad | 396 | 241 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.599 [0.583, 0.615] | 0.558 [0.535, 0.581] | 0.645 [0.625, 0.665] | 0.639 [0.622, 0.654] | 0.596 [0.576, 0.614] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.575, 0.606] | 0.634 [0.611, 0.657] | 0.543 [0.520, 0.565] | 0.609 [0.595, 0.623] | 0.621 [0.604, 0.637] |
| six-head small ResNet, SGD, UPGrad | 0.584 [0.568, 0.599] | 0.414 [0.391, 0.439] | 0.776 [0.756, 0.795] | 0.675 [0.653, 0.697] | 0.513 [0.491, 0.535] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 221 | 175 | 125 | 227 |
| six-head small ResNet, SGD, OSNMF-PGA | 251 | 145 | 161 | 191 |
| six-head small ResNet, SGD, UPGrad | 164 | 232 | 79 | 273 |
