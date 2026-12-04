# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.874 [0.859, 0.888] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.887 [0.874, 0.899] |
| six-head small ResNet, SGD, UPGrad | 0.888 [0.877, 0.899] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.984 | 0.972 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.812 | 0.769 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.968 | 0.980 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.732 | 0.775 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.984 | 0.968 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.804 | 0.814 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.972 | 0.972 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.791 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.996 | 0.957 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.832 | 0.839 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.936 | 0.971 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.788 | 0.785 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 203 | 4 | 43 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 1 | 242 | 7 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 7 | 60 | 0 | 183 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 244 | 0 | 1 | 3 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 201 | 6 | 43 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 1 | 243 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 45 | 0 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 247 | 0 | 0 | 1 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 208 | 5 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 234 | 16 |
| six-head small ResNet, SGD, UPGrad | Vidal | 11 | 40 | 2 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.549 [0.529, 0.568] | 0.733 [0.694, 0.773] | 0.454 [0.430, 0.477] | 0.410 [0.394, 0.426] | 0.526 [0.504, 0.547] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.533 [0.515, 0.552] | 0.722 [0.682, 0.757] | 0.436 [0.414, 0.458] | 0.398 [0.383, 0.413] | 0.513 [0.492, 0.534] |
| six-head small ResNet, SGD, UPGrad | 0.582 [0.568, 0.596] | 0.737 [0.714, 0.757] | 0.501 [0.483, 0.521] | 0.433 [0.422, 0.445] | 0.546 [0.532, 0.558] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 187 | 68 | 269 | 224 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 71 | 278 | 215 |
| six-head small ResNet, SGD, UPGrad | 188 | 67 | 246 | 247 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.624 [0.608, 0.640] | 0.730 [0.695, 0.770] | 0.588 [0.569, 0.606] | 0.379 [0.364, 0.395] | 0.499 [0.479, 0.520] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.609 [0.593, 0.625] | 0.719 [0.684, 0.754] | 0.571 [0.553, 0.589] | 0.367 [0.351, 0.382] | 0.485 [0.465, 0.505] |
| six-head small ResNet, SGD, UPGrad | 0.682 [0.671, 0.693] | 0.734 [0.711, 0.754] | 0.664 [0.651, 0.678] | 0.430 [0.418, 0.443] | 0.543 [0.529, 0.556] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 187 | 69 | 306 | 436 |
| six-head small ResNet, SGD, OSNMF-PGA | 184 | 72 | 318 | 424 |
| six-head small ResNet, SGD, UPGrad | 188 | 68 | 249 | 493 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.676 [0.661, 0.691] | 0.669 [0.648, 0.688] | 0.690 [0.668, 0.712] | 0.792 [0.779, 0.805] | 0.725 [0.710, 0.739] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.669 [0.654, 0.683] | 0.705 [0.688, 0.721] | 0.607 [0.582, 0.632] | 0.760 [0.747, 0.772] | 0.731 [0.718, 0.743] |
| six-head small ResNet, SGD, UPGrad | 0.673 [0.661, 0.684] | 0.608 [0.595, 0.620] | 0.789 [0.770, 0.809] | 0.836 [0.823, 0.849] | 0.704 [0.692, 0.714] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 426 | 211 | 112 | 249 |
| six-head small ResNet, SGD, OSNMF-PGA | 449 | 188 | 142 | 219 |
| six-head small ResNet, SGD, UPGrad | 387 | 250 | 76 | 285 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.590 [0.571, 0.608] | 0.487 [0.460, 0.515] | 0.705 [0.682, 0.727] | 0.650 [0.628, 0.672] | 0.557 [0.533, 0.580] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.579 [0.561, 0.596] | 0.543 [0.520, 0.566] | 0.619 [0.594, 0.645] | 0.616 [0.598, 0.634] | 0.577 [0.558, 0.596] |
| six-head small ResNet, SGD, UPGrad | 0.576 [0.560, 0.590] | 0.369 [0.346, 0.389] | 0.810 [0.787, 0.830] | 0.685 [0.658, 0.711] | 0.479 [0.456, 0.501] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 193 | 203 | 104 | 248 |
| six-head small ResNet, SGD, OSNMF-PGA | 215 | 181 | 134 | 218 |
| six-head small ResNet, SGD, UPGrad | 146 | 250 | 67 | 285 |
