# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, pooled, Baco + Chardonnay + Vidal (leafroll never uses Cab Franc) (255 + / 493 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.602 [0.583, 0.620] | 0.624 [0.596, 0.651] | 0.590 [0.566, 0.615] | 0.440 [0.423, 0.459] | 0.516 [0.497, 0.536] |
| CNN + ECA, mean pool | 0.594 [0.574, 0.615] | 0.643 [0.612, 0.675] | 0.568 [0.544, 0.592] | 0.435 [0.417, 0.455] | 0.519 [0.498, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 159 | 96 | 202 | 291 |
| CNN + ECA, mean pool | 164 | 91 | 213 | 280 |

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.671 [0.653, 0.688] | 0.641 [0.619, 0.661] | 0.726 [0.698, 0.753] | 0.805 [0.788, 0.822] | 0.713 [0.696, 0.729] |
| CNN + ECA, mean pool | 0.675 [0.660, 0.690] | 0.650 [0.630, 0.669] | 0.720 [0.695, 0.745] | 0.804 [0.789, 0.819] | 0.719 [0.704, 0.733] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 408 | 229 | 99 | 262 |
| CNN + ECA, mean pool | 414 | 223 | 101 | 260 |

## Red blotch, pooled, all 998 leaves, scored without Cab Franc (same models as all 998) (396 + / 352 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.590 [0.568, 0.610] | 0.455 [0.422, 0.485] | 0.741 [0.713, 0.770] | 0.664 [0.636, 0.693] | 0.540 [0.510, 0.567] |
| CNN + ECA, mean pool | 0.588 [0.570, 0.608] | 0.457 [0.427, 0.485] | 0.736 [0.710, 0.761] | 0.661 [0.634, 0.688] | 0.540 [0.514, 0.566] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 180 | 216 | 91 | 261 |
| CNN + ECA, mean pool | 181 | 215 | 93 | 259 |
