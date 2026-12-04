# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.882 [0.867, 0.896] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.881 [0.866, 0.895] |
| six-head small ResNet, SGD, UPGrad | 0.896 [0.884, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.972 | 0.960 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.820 | 0.817 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.948 | 0.963 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.788 | 0.788 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.968 | 0.972 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.822 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.956 | 0.941 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.788 | 0.788 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.948 | 0.967 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.848 | 0.835 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.988 | 0.965 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.816 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 241 | 0 | 5 | 2 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 205 | 3 | 42 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 1 | 3 | 237 | 9 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 9 | 43 | 1 | 197 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 240 | 0 | 6 | 2 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 5 | 42 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 239 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 7 | 42 | 4 | 197 |
| six-head small ResNet, SGD, UPGrad | Baco | 235 | 0 | 8 | 5 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 212 | 1 | 37 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 247 | 3 |
| six-head small ResNet, SGD, UPGrad | Vidal | 8 | 42 | 0 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.572 [0.553, 0.591] | 0.812 [0.780, 0.843] | 0.448 [0.426, 0.473] | 0.432 [0.418, 0.447] | 0.564 [0.545, 0.583] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.591 [0.574, 0.608] | 0.871 [0.843, 0.894] | 0.446 [0.424, 0.471] | 0.448 [0.436, 0.461] | 0.592 [0.577, 0.607] |
| six-head small ResNet, SGD, UPGrad | 0.583 [0.566, 0.599] | 0.765 [0.737, 0.792] | 0.489 [0.469, 0.509] | 0.436 [0.423, 0.450] | 0.556 [0.538, 0.573] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 207 | 48 | 272 | 221 |
| six-head small ResNet, SGD, OSNMF-PGA | 222 | 33 | 273 | 220 |
| six-head small ResNet, SGD, UPGrad | 195 | 60 | 252 | 241 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.668 [0.653, 0.683] | 0.809 [0.777, 0.840] | 0.620 [0.602, 0.637] | 0.423 [0.409, 0.438] | 0.556 [0.537, 0.575] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.681 [0.666, 0.695] | 0.867 [0.840, 0.891] | 0.617 [0.600, 0.633] | 0.439 [0.425, 0.452] | 0.583 [0.566, 0.597] |
| six-head small ResNet, SGD, UPGrad | 0.636 [0.622, 0.649] | 0.762 [0.734, 0.789] | 0.593 [0.577, 0.608] | 0.392 [0.380, 0.404] | 0.518 [0.501, 0.534] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 207 | 49 | 282 | 460 |
| six-head small ResNet, SGD, OSNMF-PGA | 222 | 34 | 284 | 458 |
| six-head small ResNet, SGD, UPGrad | 195 | 61 | 302 | 440 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.684 [0.671, 0.696] | 0.642 [0.626, 0.658] | 0.759 [0.740, 0.778] | 0.825 [0.813, 0.837] | 0.722 [0.709, 0.734] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.686 [0.673, 0.698] | 0.645 [0.630, 0.661] | 0.759 [0.740, 0.778] | 0.825 [0.812, 0.838] | 0.724 [0.711, 0.736] |
| six-head small ResNet, SGD, UPGrad | 0.678 [0.664, 0.692] | 0.656 [0.637, 0.673] | 0.717 [0.695, 0.740] | 0.804 [0.791, 0.817] | 0.723 [0.708, 0.736] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 409 | 228 | 87 | 274 |
| six-head small ResNet, SGD, OSNMF-PGA | 411 | 226 | 87 | 274 |
| six-head small ResNet, SGD, UPGrad | 418 | 219 | 102 | 259 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.600 [0.586, 0.615] | 0.444 [0.422, 0.467] | 0.776 [0.756, 0.795] | 0.690 [0.669, 0.711] | 0.541 [0.519, 0.561] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.602 [0.587, 0.616] | 0.447 [0.424, 0.470] | 0.776 [0.756, 0.795] | 0.691 [0.670, 0.713] | 0.543 [0.522, 0.563] |
| six-head small ResNet, SGD, UPGrad | 0.590 [0.572, 0.607] | 0.465 [0.439, 0.492] | 0.730 [0.707, 0.753] | 0.659 [0.636, 0.681] | 0.545 [0.522, 0.569] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 176 | 220 | 79 | 273 |
| six-head small ResNet, SGD, OSNMF-PGA | 177 | 219 | 79 | 273 |
| six-head small ResNet, SGD, UPGrad | 184 | 212 | 95 | 257 |
