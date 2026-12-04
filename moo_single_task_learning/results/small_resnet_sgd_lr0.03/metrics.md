# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.858 [0.842, 0.873] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.830 [0.817, 0.842] |
| six-head small ResNet, SGD, UPGrad | 0.908 [0.896, 0.920] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.956 | 0.992 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.880 | 0.764 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.928 | 0.899 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.668 | 0.784 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.895 | 0.991 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.968 | 0.658 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.764 | 0.864 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.692 | 0.935 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.931 | 0.906 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.952 | 0.869 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.964 | 0.964 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.784 | 0.895 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 237 | 0 | 0 | 11 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 220 | 9 | 21 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 4 | 232 | 14 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 2 | 64 | 17 | 167 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 222 | 0 | 26 | 0 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 1 | 242 | 0 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 54 | 191 | 5 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 1 | 72 | 4 | 173 |
| six-head small ResNet, SGD, UPGrad | Baco | 231 | 7 | 6 | 4 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 238 | 1 | 11 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 1 | 241 | 8 |
| six-head small ResNet, SGD, UPGrad | Vidal | 24 | 28 | 2 | 196 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.627 [0.614, 0.640] | 0.616 [0.592, 0.639] | 0.633 [0.617, 0.649] | 0.464 [0.450, 0.479] | 0.530 [0.512, 0.546] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.620 [0.606, 0.635] | 0.643 [0.620, 0.667] | 0.609 [0.590, 0.627] | 0.459 [0.444, 0.475] | 0.536 [0.518, 0.553] |
| six-head small ResNet, SGD, UPGrad | 0.587 [0.574, 0.600] | 0.706 [0.678, 0.733] | 0.525 [0.511, 0.540] | 0.435 [0.423, 0.447] | 0.538 [0.521, 0.555] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 157 | 98 | 181 | 312 |
| six-head small ResNet, SGD, OSNMF-PGA | 164 | 91 | 193 | 300 |
| six-head small ResNet, SGD, UPGrad | 180 | 75 | 234 | 259 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.719 [0.709, 0.729] | 0.613 [0.586, 0.637] | 0.756 [0.745, 0.767] | 0.464 [0.450, 0.480] | 0.529 [0.511, 0.545] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.702 [0.688, 0.715] | 0.641 [0.617, 0.668] | 0.724 [0.709, 0.739] | 0.444 [0.427, 0.462] | 0.525 [0.506, 0.543] |
| six-head small ResNet, SGD, UPGrad | 0.657 [0.644, 0.670] | 0.703 [0.676, 0.730] | 0.642 [0.628, 0.655] | 0.404 [0.391, 0.417] | 0.513 [0.496, 0.530] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 157 | 99 | 181 | 561 |
| six-head small ResNet, SGD, OSNMF-PGA | 164 | 92 | 205 | 537 |
| six-head small ResNet, SGD, UPGrad | 180 | 76 | 266 | 476 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.639 [0.625, 0.653] | 0.623 [0.608, 0.641] | 0.668 [0.640, 0.693] | 0.768 [0.753, 0.782] | 0.688 [0.675, 0.701] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.678 [0.666, 0.690] | 0.645 [0.631, 0.659] | 0.737 [0.717, 0.759] | 0.812 [0.800, 0.825] | 0.719 [0.708, 0.731] |
| six-head small ResNet, SGD, UPGrad | 0.686 [0.676, 0.696] | 0.642 [0.631, 0.653] | 0.765 [0.745, 0.784] | 0.828 [0.815, 0.840] | 0.723 [0.714, 0.732] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 397 | 240 | 120 | 241 |
| six-head small ResNet, SGD, OSNMF-PGA | 411 | 226 | 95 | 266 |
| six-head small ResNet, SGD, UPGrad | 409 | 228 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.536 [0.517, 0.555] | 0.404 [0.381, 0.429] | 0.685 [0.659, 0.710] | 0.590 [0.565, 0.615] | 0.480 [0.458, 0.503] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.590 [0.575, 0.604] | 0.442 [0.422, 0.462] | 0.756 [0.736, 0.776] | 0.670 [0.650, 0.693] | 0.533 [0.515, 0.551] |
| six-head small ResNet, SGD, UPGrad | 0.596 [0.583, 0.610] | 0.429 [0.414, 0.447] | 0.784 [0.761, 0.804] | 0.691 [0.669, 0.712] | 0.530 [0.513, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 160 | 236 | 111 | 241 |
| six-head small ResNet, SGD, OSNMF-PGA | 175 | 221 | 86 | 266 |
| six-head small ResNet, SGD, UPGrad | 170 | 226 | 76 | 276 |
