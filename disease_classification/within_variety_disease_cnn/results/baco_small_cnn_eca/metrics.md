# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.577 [0.548, 0.605] | 0.542 [0.505, 0.589] | 0.603 [0.574, 0.631] | 0.509 [0.479, 0.537] | 0.525 [0.493, 0.559] |
| CNN + ECA, mean pool | 0.577 [0.560, 0.593] | 0.692 [0.654, 0.720] | 0.489 [0.482, 0.504] | 0.507 [0.493, 0.520] | 0.585 [0.565, 0.602] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 58 | 49 | 56 | 85 |
| CNN + ECA, mean pool | 74 | 33 | 72 | 69 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.520 [0.488, 0.556] | 0.511 [0.467, 0.563] | 0.531 [0.478, 0.575] | 0.566 [0.531, 0.600] | 0.537 [0.498, 0.579] |
| CNN + ECA, mean pool | 0.484 [0.440, 0.532] | 0.489 [0.430, 0.556] | 0.478 [0.407, 0.549] | 0.528 [0.483, 0.577] | 0.508 [0.456, 0.557] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69 | 66 | 53 | 60 |
| CNN + ECA, mean pool | 66 | 69 | 59 | 54 |
