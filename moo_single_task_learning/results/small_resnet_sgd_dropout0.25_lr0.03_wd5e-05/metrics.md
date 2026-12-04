# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.795 [0.782, 0.809] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.845 [0.830, 0.860] |
| six-head small ResNet, SGD, UPGrad | 0.914 [0.901, 0.928] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.847 | 1.000 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.968 | 0.639 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.760 | 0.896 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.604 | 0.766 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.931 | 0.996 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.844 | 0.733 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.964 | 0.920 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.640 | 0.741 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.959 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.940 | 0.874 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.980 | 0.946 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.788 | 0.876 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 210 | 1 | 11 | 26 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 242 | 4 | 4 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 44 | 190 | 16 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0 | 92 | 7 | 151 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 231 | 0 | 0 | 17 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 211 | 7 | 32 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 1 | 1 | 241 | 7 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0 | 76 | 14 | 160 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 0 | 13 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 235 | 1 | 14 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 4 | 245 | 1 |
| six-head small ResNet, SGD, UPGrad | Vidal | 10 | 30 | 13 | 197 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.595 [0.579, 0.611] | 0.667 [0.643, 0.690] | 0.558 [0.538, 0.578] | 0.438 [0.423, 0.452] | 0.529 [0.512, 0.545] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.611 [0.591, 0.630] | 0.761 [0.733, 0.788] | 0.533 [0.507, 0.558] | 0.458 [0.441, 0.474] | 0.571 [0.553, 0.590] |
| six-head small ResNet, SGD, UPGrad | 0.575 [0.561, 0.588] | 0.675 [0.655, 0.690] | 0.523 [0.505, 0.542] | 0.423 [0.412, 0.434] | 0.520 [0.507, 0.531] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 170 | 85 | 218 | 275 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 61 | 230 | 263 |
| six-head small ResNet, SGD, UPGrad | 172 | 83 | 235 | 258 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.668 [0.654, 0.682] | 0.664 [0.641, 0.688] | 0.670 [0.652, 0.687] | 0.410 [0.394, 0.426] | 0.507 [0.490, 0.524] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.654 [0.639, 0.670] | 0.758 [0.727, 0.785] | 0.619 [0.600, 0.637] | 0.407 [0.392, 0.422] | 0.529 [0.511, 0.547] |
| six-head small ResNet, SGD, UPGrad | 0.594 [0.580, 0.608] | 0.672 [0.656, 0.688] | 0.567 [0.549, 0.586] | 0.349 [0.338, 0.360] | 0.459 [0.447, 0.471] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 170 | 86 | 245 | 497 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 62 | 283 | 459 |
| six-head small ResNet, SGD, UPGrad | 172 | 84 | 321 | 421 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.647 [0.634, 0.660] | 0.590 [0.575, 0.604] | 0.748 [0.726, 0.770] | 0.805 [0.790, 0.820] | 0.681 [0.669, 0.694] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.643 [0.626, 0.659] | 0.595 [0.575, 0.614] | 0.729 [0.701, 0.756] | 0.795 [0.777, 0.813] | 0.680 [0.663, 0.697] |
| six-head small ResNet, SGD, UPGrad | 0.689 [0.680, 0.698] | 0.648 [0.637, 0.658] | 0.762 [0.742, 0.781] | 0.828 [0.816, 0.839] | 0.727 [0.719, 0.736] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 376 | 261 | 91 | 270 |
| six-head small ResNet, SGD, OSNMF-PGA | 379 | 258 | 98 | 263 |
| six-head small ResNet, SGD, UPGrad | 413 | 224 | 86 | 275 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.548 [0.532, 0.564] | 0.356 [0.336, 0.376] | 0.764 [0.741, 0.790] | 0.629 [0.603, 0.657] | 0.455 [0.433, 0.476] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.545 [0.525, 0.564] | 0.369 [0.341, 0.396] | 0.744 [0.716, 0.773] | 0.619 [0.585, 0.650] | 0.462 [0.434, 0.489] |
| six-head small ResNet, SGD, UPGrad | 0.600 [0.587, 0.614] | 0.439 [0.424, 0.455] | 0.781 [0.761, 0.801] | 0.693 [0.672, 0.714] | 0.538 [0.523, 0.554] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 141 | 255 | 83 | 269 |
| six-head small ResNet, SGD, OSNMF-PGA | 146 | 250 | 90 | 262 |
| six-head small ResNet, SGD, UPGrad | 174 | 222 | 77 | 275 |
