# Disease CNN: CNN, Chardonnay, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.576 [0.532, 0.620] | 0.443 [0.377, 0.508] | 0.703 [0.641, 0.766] | 0.587 [0.525, 0.650] | 0.505 [0.443, 0.562] |
| CNN, mean pool | 0.552 [0.512, 0.596] | 0.492 [0.434, 0.549] | 0.609 [0.547, 0.672] | 0.545 [0.500, 0.598] | 0.517 [0.468, 0.563] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 54 | 68 | 38 | 90 |
| CNN, mean pool | 60 | 62 | 50 | 78 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.616 [0.564, 0.668] | 0.489 [0.398, 0.580] | 0.685 [0.617, 0.753] | 0.457 [0.390, 0.529] | 0.473 [0.398, 0.546] |
| CNN, mean pool | 0.632 [0.576, 0.684] | 0.534 [0.443, 0.625] | 0.685 [0.617, 0.753] | 0.480 [0.411, 0.549] | 0.505 [0.432, 0.577] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 45 | 51 | 111 |
| CNN, mean pool | 47 | 41 | 51 | 111 |
