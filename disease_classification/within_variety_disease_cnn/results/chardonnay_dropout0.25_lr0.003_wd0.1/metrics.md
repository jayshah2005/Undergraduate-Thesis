# Disease CNN: CNN, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.524 [0.492, 0.556] | 0.582 [0.549, 0.615] | 0.469 [0.406, 0.523] | 0.511 [0.482, 0.542] | 0.544 [0.516, 0.571] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 71 | 51 | 68 | 60 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, mean pool | 0.652 [0.604, 0.700] | 0.432 [0.341, 0.523] | 0.772 [0.716, 0.827] | 0.507 [0.426, 0.592] | 0.466 [0.382, 0.541] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, mean pool | 38 | 50 | 37 | 125 |
