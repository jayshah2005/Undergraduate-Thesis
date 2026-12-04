# Six-head CNN (MOO): small ResNet, SGD, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.884 [0.867, 0.900] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.890 [0.874, 0.905] |
| six-head small ResNet, SGD, UPGrad | 0.898 [0.885, 0.911] |

| model | variety | recall | precision |
|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 0.960 | 0.944 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0.812 | 0.886 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0.944 | 0.944 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 0.820 | 0.768 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 0.960 | 0.967 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0.812 | 0.857 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0.952 | 0.975 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 0.836 | 0.771 |
| six-head small ResNet, SGD, UPGrad | Baco | 0.992 | 0.996 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0.868 | 0.819 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0.932 | 0.991 |
| six-head small ResNet, SGD, UPGrad | Vidal | 0.800 | 0.797 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | Baco | 238 | 0 | 0 | 10 |
| six-head small ResNet, SGD, SVD-PGA | Cab Franc | 0 | 203 | 7 | 40 |
| six-head small ResNet, SGD, SVD-PGA | Chardonnay | 0 | 2 | 236 | 12 |
| six-head small ResNet, SGD, SVD-PGA | Vidal | 14 | 24 | 7 | 205 |
| six-head small ResNet, SGD, OSNMF-PGA | Baco | 238 | 0 | 1 | 9 |
| six-head small ResNet, SGD, OSNMF-PGA | Cab Franc | 0 | 203 | 4 | 43 |
| six-head small ResNet, SGD, OSNMF-PGA | Chardonnay | 0 | 2 | 238 | 10 |
| six-head small ResNet, SGD, OSNMF-PGA | Vidal | 8 | 32 | 1 | 209 |
| six-head small ResNet, SGD, UPGrad | Baco | 246 | 0 | 0 | 2 |
| six-head small ResNet, SGD, UPGrad | Cab Franc | 0 | 217 | 1 | 32 |
| six-head small ResNet, SGD, UPGrad | Chardonnay | 0 | 0 | 233 | 17 |
| six-head small ResNet, SGD, UPGrad | Vidal | 1 | 48 | 1 | 200 |

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.566 [0.544, 0.587] | 0.816 [0.780, 0.851] | 0.436 [0.410, 0.462] | 0.428 [0.412, 0.444] | 0.561 [0.541, 0.581] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.551 [0.529, 0.572] | 0.820 [0.784, 0.855] | 0.412 [0.383, 0.438] | 0.419 [0.404, 0.434] | 0.554 [0.535, 0.574] |
| six-head small ResNet, SGD, UPGrad | 0.592 [0.576, 0.608] | 0.773 [0.737, 0.804] | 0.499 [0.483, 0.515] | 0.444 [0.430, 0.457] | 0.564 [0.544, 0.583] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 208 | 47 | 278 | 215 |
| six-head small ResNet, SGD, OSNMF-PGA | 209 | 46 | 290 | 203 |
| six-head small ResNet, SGD, UPGrad | 197 | 58 | 247 | 246 |

## Leafroll, pooled, all 998 leaves, Cab Franc included (extra; six-head models only) (256 + / 742 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.617 [0.601, 0.633] | 0.812 [0.777, 0.848] | 0.550 [0.532, 0.569] | 0.384 [0.369, 0.398] | 0.521 [0.502, 0.540] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.611 [0.595, 0.627] | 0.816 [0.781, 0.852] | 0.540 [0.523, 0.559] | 0.380 [0.367, 0.394] | 0.519 [0.501, 0.536] |
| six-head small ResNet, SGD, UPGrad | 0.652 [0.639, 0.665] | 0.770 [0.734, 0.801] | 0.612 [0.598, 0.625] | 0.406 [0.392, 0.419] | 0.532 [0.512, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 208 | 48 | 334 | 408 |
| six-head small ResNet, SGD, OSNMF-PGA | 209 | 47 | 341 | 401 |
| six-head small ResNet, SGD, UPGrad | 197 | 59 | 288 | 454 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.684 [0.667, 0.701] | 0.699 [0.677, 0.721] | 0.659 [0.634, 0.687] | 0.783 [0.770, 0.798] | 0.739 [0.722, 0.754] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.671 [0.653, 0.687] | 0.639 [0.615, 0.659] | 0.729 [0.706, 0.753] | 0.806 [0.791, 0.821] | 0.713 [0.694, 0.729] |
| six-head small ResNet, SGD, UPGrad | 0.658 [0.645, 0.670] | 0.601 [0.586, 0.617] | 0.759 [0.737, 0.778] | 0.815 [0.801, 0.828] | 0.692 [0.679, 0.705] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 445 | 192 | 123 | 238 |
| six-head small ResNet, SGD, OSNMF-PGA | 407 | 230 | 98 | 263 |
| six-head small ResNet, SGD, UPGrad | 383 | 254 | 87 | 274 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 0.603 [0.583, 0.623] | 0.540 [0.510, 0.571] | 0.673 [0.648, 0.699] | 0.650 [0.629, 0.673] | 0.590 [0.565, 0.615] |
| six-head small ResNet, SGD, OSNMF-PGA | 0.596 [0.578, 0.614] | 0.470 [0.442, 0.500] | 0.739 [0.713, 0.761] | 0.669 [0.645, 0.693] | 0.552 [0.527, 0.576] |
| six-head small ResNet, SGD, UPGrad | 0.560 [0.545, 0.576] | 0.366 [0.343, 0.389] | 0.778 [0.756, 0.798] | 0.650 [0.624, 0.677] | 0.468 [0.447, 0.492] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| six-head small ResNet, SGD, SVD-PGA | 214 | 182 | 115 | 237 |
| six-head small ResNet, SGD, OSNMF-PGA | 186 | 210 | 92 | 260 |
| six-head small ResNet, SGD, UPGrad | 145 | 251 | 78 | 274 |
