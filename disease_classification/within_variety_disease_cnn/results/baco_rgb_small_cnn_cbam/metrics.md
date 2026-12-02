# Disease CNN: CNN + CBAM, Baco, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.484 [0.440, 0.528] | 0.458 [0.393, 0.523] | 0.504 [0.447, 0.560] | 0.412 [0.368, 0.456] | 0.434 [0.383, 0.483] |
| CNN + CBAM, mean pool | 0.403 [0.367, 0.440] | 0.402 [0.346, 0.458] | 0.404 [0.355, 0.454] | 0.339 [0.303, 0.376] | 0.368 [0.326, 0.412] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 49 | 58 | 70 | 71 |
| CNN + CBAM, mean pool | 43 | 64 | 84 | 57 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.484 [0.431, 0.536] | 0.356 [0.289, 0.422] | 0.637 [0.558, 0.717] | 0.539 [0.469, 0.612] | 0.429 [0.364, 0.492] |
| CNN + CBAM, mean pool | 0.500 [0.456, 0.548] | 0.289 [0.230, 0.348] | 0.752 [0.681, 0.823] | 0.582 [0.500, 0.672] | 0.386 [0.322, 0.453] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 48 | 87 | 41 | 72 |
| CNN + CBAM, mean pool | 39 | 96 | 28 | 85 |
