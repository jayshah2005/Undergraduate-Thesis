# Disease CNN: CNN, Baco, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.456 [0.415, 0.496] | 0.224 [0.168, 0.280] | 0.631 [0.574, 0.688] | 0.316 [0.250, 0.377] | 0.262 [0.201, 0.321] |
| CNN, mean pool | 0.472 [0.423, 0.520] | 0.411 [0.346, 0.486] | 0.518 [0.461, 0.582] | 0.393 [0.340, 0.443] | 0.402 [0.344, 0.459] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 24 | 83 | 52 | 89 |
| CNN, mean pool | 44 | 63 | 68 | 73 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.528 [0.480, 0.581] | 0.452 [0.385, 0.526] | 0.619 [0.540, 0.699] | 0.587 [0.528, 0.652] | 0.510 [0.451, 0.571] |
| CNN, mean pool | 0.512 [0.468, 0.560] | 0.370 [0.311, 0.430] | 0.681 [0.611, 0.752] | 0.581 [0.518, 0.651] | 0.452 [0.394, 0.511] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 61 | 74 | 43 | 70 |
| CNN, mean pool | 50 | 85 | 36 | 77 |
