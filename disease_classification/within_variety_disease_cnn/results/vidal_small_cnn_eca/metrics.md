# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.576 [0.532, 0.620] | 0.308 [0.192, 0.462] | 0.607 [0.562, 0.652] | 0.083 [0.049, 0.121] | 0.131 [0.078, 0.191] |
| CNN + ECA, mean pool | 0.504 [0.464, 0.540] | 0.269 [0.192, 0.346] | 0.531 [0.491, 0.571] | 0.062 [0.044, 0.084] | 0.101 [0.072, 0.136] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 8 | 18 | 88 | 136 |
| CNN + ECA, mean pool | 7 | 19 | 105 | 119 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.496 [0.452, 0.536] | 0.474 [0.422, 0.526] | 0.545 [0.468, 0.623] | 0.701 [0.661, 0.741] | 0.566 [0.519, 0.610] |
| CNN + ECA, mean pool | 0.468 [0.428, 0.508] | 0.439 [0.393, 0.491] | 0.532 [0.455, 0.610] | 0.679 [0.637, 0.722] | 0.533 [0.489, 0.576] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 82 | 91 | 35 | 42 |
| CNN + ECA, mean pool | 76 | 97 | 36 | 41 |
