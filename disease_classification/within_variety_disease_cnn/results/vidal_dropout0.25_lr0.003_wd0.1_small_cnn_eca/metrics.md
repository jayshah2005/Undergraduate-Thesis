# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.456 [0.428, 0.484] | 0.231 [0.192, 0.308] | 0.482 [0.451, 0.513] | 0.049 [0.040, 0.066] | 0.081 [0.066, 0.108] |
| CNN + ECA, mean pool | 0.472 [0.420, 0.524] | 0.462 [0.346, 0.577] | 0.473 [0.420, 0.527] | 0.092 [0.068, 0.116] | 0.154 [0.114, 0.192] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 6 | 20 | 116 | 108 |
| CNN + ECA, mean pool | 12 | 14 | 118 | 106 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.520 [0.476, 0.560] | 0.526 [0.468, 0.578] | 0.506 [0.442, 0.584] | 0.705 [0.667, 0.742] | 0.603 [0.554, 0.645] |
| CNN + ECA, mean pool | 0.516 [0.476, 0.556] | 0.532 [0.480, 0.584] | 0.481 [0.416, 0.545] | 0.697 [0.662, 0.729] | 0.603 [0.562, 0.645] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 91 | 82 | 38 | 39 |
| CNN + ECA, mean pool | 92 | 81 | 40 | 37 |
