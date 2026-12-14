# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.552 [0.516, 0.588] | 0.231 [0.192, 0.308] | 0.589 [0.549, 0.629] | 0.061 [0.049, 0.082] | 0.097 [0.078, 0.130] |
| CNN, mean pool | 0.548 [0.520, 0.576] | 0.192 [0.192, 0.192] | 0.589 [0.558, 0.621] | 0.052 [0.048, 0.056] | 0.081 [0.077, 0.086] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 6 | 20 | 92 | 132 |
| CNN, mean pool | 5 | 21 | 92 | 132 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 [0.424, 0.516] | 0.410 [0.358, 0.462] | 0.597 [0.506, 0.688] | 0.696 [0.642, 0.755] | 0.516 [0.466, 0.566] |
| CNN, mean pool | 0.468 [0.420, 0.516] | 0.376 [0.318, 0.434] | 0.675 [0.584, 0.766] | 0.722 [0.660, 0.788] | 0.494 [0.436, 0.551] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 71 | 102 | 31 | 46 |
| CNN, mean pool | 65 | 108 | 25 | 52 |
