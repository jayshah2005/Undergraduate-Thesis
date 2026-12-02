# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.492 [0.452, 0.536] | 0.308 [0.192, 0.462] | 0.513 [0.473, 0.554] | 0.068 [0.041, 0.098] | 0.112 [0.068, 0.161] |
| CNN + CBAM, mean pool | 0.612 [0.568, 0.656] | 0.308 [0.192, 0.423] | 0.647 [0.598, 0.692] | 0.092 [0.061, 0.127] | 0.142 [0.094, 0.195] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8 | 18 | 109 | 115 |
| CNN + CBAM, mean pool | 8 | 18 | 79 | 145 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.460 [0.424, 0.500] | 0.428 [0.387, 0.474] | 0.532 [0.455, 0.610] | 0.673 [0.631, 0.717] | 0.523 [0.482, 0.564] |
| CNN + CBAM, mean pool | 0.536 [0.492, 0.580] | 0.514 [0.457, 0.572] | 0.584 [0.519, 0.649] | 0.736 [0.694, 0.775] | 0.605 [0.554, 0.653] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 74 | 99 | 36 | 41 |
| CNN + CBAM, mean pool | 89 | 84 | 32 | 45 |
