# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.560 [0.532, 0.592] | 0.615 [0.574, 0.656] | 0.508 [0.461, 0.555] | 0.543 [0.518, 0.574] | 0.577 [0.549, 0.606] |
| CNN + CBAM, mean pool | 0.536 [0.500, 0.568] | 0.492 [0.443, 0.541] | 0.578 [0.531, 0.625] | 0.526 [0.487, 0.564] | 0.508 [0.465, 0.548] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 75 | 47 | 63 | 65 |
| CNN + CBAM, mean pool | 60 | 62 | 54 | 74 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.632 [0.584, 0.680] | 0.455 [0.375, 0.534] | 0.728 [0.667, 0.784] | 0.476 [0.402, 0.547] | 0.465 [0.391, 0.535] |
| CNN + CBAM, mean pool | 0.584 [0.532, 0.640] | 0.477 [0.386, 0.568] | 0.642 [0.574, 0.710] | 0.420 [0.357, 0.488] | 0.447 [0.378, 0.513] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 40 | 48 | 44 | 118 |
| CNN + CBAM, mean pool | 42 | 46 | 58 | 104 |
