# Disease CNN: small ResNet + ECA, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.544 [0.524, 0.563] | 0.667 [0.635, 0.694] | 0.481 [0.454, 0.505] | 0.399 [0.383, 0.414] | 0.499 [0.480, 0.518] |
| small ResNet + ECA, mean pool | 0.591 [0.571, 0.610] | 0.647 [0.616, 0.678] | 0.562 [0.538, 0.586] | 0.433 [0.415, 0.451] | 0.519 [0.498, 0.539] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 170 | 85 | 256 | 237 |
| small ResNet + ECA, mean pool | 165 | 90 | 216 | 277 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.663 [0.645, 0.681] | 0.650 [0.626, 0.672] | 0.687 [0.659, 0.717] | 0.786 [0.770, 0.803] | 0.711 [0.694, 0.728] |
| small ResNet + ECA, mean pool | 0.672 [0.654, 0.689] | 0.625 [0.601, 0.645] | 0.756 [0.729, 0.784] | 0.819 [0.800, 0.837] | 0.709 [0.691, 0.726] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 414 | 223 | 113 | 248 |
| small ResNet + ECA, mean pool | 398 | 239 | 88 | 273 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | 0.574 [0.552, 0.598] | 0.460 [0.427, 0.495] | 0.702 [0.673, 0.733] | 0.634 [0.607, 0.664] | 0.533 [0.504, 0.564] |
| small ResNet + ECA, mean pool | 0.587 [0.564, 0.608] | 0.422 [0.389, 0.455] | 0.773 [0.744, 0.801] | 0.676 [0.642, 0.710] | 0.519 [0.487, 0.550] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| small ResNet + ECA, attention pool | 182 | 214 | 105 | 247 |
| small ResNet + ECA, mean pool | 167 | 229 | 80 | 272 |
