# Disease CNN: CNN + CBAM, Vidal, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.536 [0.504, 0.568] | 0.462 [0.346, 0.577] | 0.545 [0.513, 0.576] | 0.105 [0.079, 0.133] | 0.171 [0.129, 0.217] |
| CNN + CBAM, mean pool | 0.652 [0.620, 0.684] | 0.154 [0.115, 0.231] | 0.710 [0.674, 0.741] | 0.058 [0.041, 0.087] | 0.084 [0.060, 0.126] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 12 | 14 | 102 | 122 |
| CNN + CBAM, mean pool | 4 | 22 | 65 | 159 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.484 [0.440, 0.528] | 0.405 [0.353, 0.457] | 0.662 [0.571, 0.753] | 0.729 [0.674, 0.789] | 0.520 [0.467, 0.569] |
| CNN + CBAM, mean pool | 0.544 [0.492, 0.596] | 0.497 [0.434, 0.566] | 0.649 [0.558, 0.740] | 0.761 [0.709, 0.814] | 0.601 [0.543, 0.657] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70 | 103 | 26 | 51 |
| CNN + CBAM, mean pool | 86 | 87 | 27 | 50 |
