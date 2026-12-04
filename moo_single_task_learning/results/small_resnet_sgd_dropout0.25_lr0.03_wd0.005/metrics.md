# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.889 [0.872, 0.906] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.888 [0.871, 0.904] |
| six-head small ResNet, SGD, UPGrad | 0.851 [0.835, 0.867] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.843 | 0.968 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.904 | 0.846 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.956 | 0.968 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.852 | 0.795 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.956 | 0.871 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.824 | 0.869 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.932 | 0.955 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.840 | 0.857 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.907 | 0.938 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.852 | 0.766 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.912 | 0.908 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.732 | 0.799 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 209 | 7 | 1 | 31 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 1 | 226 | 3 | 20 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 2 | 5 | 239 | 4 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 4 | 29 | 4 | 213 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 237 | 0 | 5 | 6 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 17 | 206 | 1 | 26 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 10 | 4 | 233 | 3 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 27 | 5 | 210 |
| six-head small ResNet, SGD, UPGrad | Baco | 225 | 0 | 9 | 14 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 1 | 213 | 9 | 27 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 17 | 228 | 5 |
| six-head small ResNet, SGD, UPGrad | Vidal | 14 | 48 | 5 | 183 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.622 [0.608, 0.635] | 0.557 [0.533, 0.580] | 0.655 [0.639, 0.671] | 0.455 [0.438, 0.472] | 0.501 [0.482, 0.519] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.627 [0.608, 0.647] | 0.761 [0.725, 0.796] | 0.558 [0.535, 0.582] | 0.471 [0.454, 0.489] | 0.582 [0.561, 0.603] |
| six-head small ResNet, SGD, UPGrad | 0.624 [0.612, 0.635] | 0.631 [0.612, 0.647] | 0.621 [0.604, 0.637] | 0.463 [0.450, 0.474] | 0.534 [0.519, 0.547] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 142 | 113 | 170 | 323 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 61 | 218 | 275 |
| six-head small ResNet, SGD, UPGrad | 161 | 94 | 187 | 306 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.624 [0.609, 0.638] | 0.555 [0.527, 0.578] | 0.648 [0.631, 0.666] | 0.352 [0.336, 0.368] | 0.431 [0.412, 0.449] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.646 [0.627, 0.665] | 0.758 [0.719, 0.793] | 0.608 [0.586, 0.628] | 0.400 [0.382, 0.418] | 0.524 [0.501, 0.545] |
| six-head small ResNet, SGD, UPGrad | 0.695 [0.683, 0.707] | 0.629 [0.609, 0.645] | 0.718 [0.704, 0.732] | 0.435 [0.420, 0.450] | 0.514 [0.499, 0.528] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 142 | 114 | 261 | 481 |
| six-head small ResNet, SGD, OSNMF-PGA | 194 | 62 | 291 | 451 |
| six-head small ResNet, SGD, UPGrad | 161 | 95 | 209 | 533 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.686 [0.670, 0.701] | 0.699 [0.680, 0.716] | 0.665 [0.634, 0.695] | 0.786 [0.771, 0.801] | 0.740 [0.726, 0.753] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.629 [0.615, 0.643] | 0.521 [0.502, 0.540] | 0.820 [0.803, 0.837] | 0.836 [0.822, 0.851] | 0.642 [0.626, 0.658] |
| six-head small ResNet, SGD, UPGrad | 0.654 [0.638, 0.669] | 0.592 [0.573, 0.611] | 0.765 [0.740, 0.789] | 0.816 [0.799, 0.833] | 0.686 [0.671, 0.701] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 445 | 192 | 121 | 240 |
| six-head small ResNet, SGD, OSNMF-PGA | 332 | 305 | 65 | 296 |
| six-head small ResNet, SGD, UPGrad | 377 | 260 | 85 | 276 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.596 [0.575, 0.616] | 0.520 [0.492, 0.548] | 0.682 [0.651, 0.710] | 0.648 [0.623, 0.672] | 0.577 [0.553, 0.601] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.543 [0.528, 0.557] | 0.280 [0.258, 0.303] | 0.838 [0.818, 0.855] | 0.661 [0.629, 0.692] | 0.394 [0.366, 0.420] |
| six-head small ResNet, SGD, UPGrad | 0.553 [0.535, 0.572] | 0.351 [0.323, 0.379] | 0.781 [0.753, 0.807] | 0.644 [0.611, 0.676] | 0.454 [0.425, 0.483] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 206 | 190 | 112 | 240 |
| six-head small ResNet, SGD, OSNMF-PGA | 111 | 285 | 57 | 295 |
| six-head small ResNet, SGD, UPGrad | 139 | 257 | 77 | 275 |
