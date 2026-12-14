# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.532 [0.484, 0.580] | 0.385 [0.269, 0.500] | 0.549 [0.500, 0.598] | 0.090 [0.062, 0.119] | 0.146 [0.101, 0.192] |
| CNN + ECA, mean pool | 0.664 [0.612, 0.716] | 0.385 [0.269, 0.500] | 0.696 [0.638, 0.750] | 0.128 [0.087, 0.173] | 0.192 [0.132, 0.256] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 10 | 16 | 101 | 123 |
| CNN + ECA, mean pool | 10 | 16 | 68 | 156 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.436 [0.408, 0.464] | 0.416 [0.382, 0.451] | 0.481 [0.429, 0.532] | 0.643 [0.611, 0.672] | 0.505 [0.473, 0.538] |
| CNN + ECA, mean pool | 0.484 [0.440, 0.528] | 0.457 [0.405, 0.509] | 0.545 [0.467, 0.623] | 0.693 [0.646, 0.737] | 0.551 [0.502, 0.597] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72 | 101 | 40 | 37 |
| CNN + ECA, mean pool | 79 | 94 | 35 | 42 |
