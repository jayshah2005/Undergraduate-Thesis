# Disease CNN: CNN, Vidal, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.552 [0.500, 0.604] | 0.346 [0.231, 0.500] | 0.576 [0.522, 0.629] | 0.087 [0.054, 0.123] | 0.138 [0.086, 0.197] |
| CNN, mean pool | 0.540 [0.492, 0.588] | 0.346 [0.231, 0.462] | 0.562 [0.513, 0.616] | 0.084 [0.058, 0.113] | 0.135 [0.092, 0.182] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9 | 17 | 95 | 129 |
| CNN, mean pool | 9 | 17 | 98 | 126 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 [0.420, 0.512] | 0.428 [0.376, 0.480] | 0.558 [0.480, 0.636] | 0.685 [0.635, 0.733] | 0.527 [0.476, 0.574] |
| CNN, mean pool | 0.492 [0.444, 0.540] | 0.451 [0.393, 0.509] | 0.584 [0.494, 0.675] | 0.709 [0.660, 0.759] | 0.551 [0.496, 0.603] |

Confusion counts (P ≥ 0.5 called positive):

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 74 | 99 | 34 | 43 |
| CNN, mean pool | 78 | 95 | 32 | 45 |
