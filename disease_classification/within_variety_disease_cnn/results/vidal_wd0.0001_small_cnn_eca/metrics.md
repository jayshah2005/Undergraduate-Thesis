# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.304 [0.272, 0.336] | 0.500 [0.385, 0.615] | 0.281 [0.250, 0.312] | 0.075 [0.058, 0.091] | 0.130 [0.101, 0.158] |
| CNN + ECA, mean pool | 0.468 [0.432, 0.504] | 0.231 [0.192, 0.308] | 0.496 [0.455, 0.536] | 0.050 [0.040, 0.068] | 0.083 [0.066, 0.111] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 13 | 13 | 161 | 63 |
| CNN + ECA, mean pool | 6 | 20 | 113 | 111 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.492 [0.452, 0.532] | 0.486 [0.439, 0.532] | 0.506 [0.442, 0.571] | 0.689 [0.653, 0.724] | 0.569 [0.528, 0.609] |
| CNN + ECA, mean pool | 0.540 [0.492, 0.588] | 0.549 [0.486, 0.607] | 0.519 [0.442, 0.597] | 0.720 [0.677, 0.760] | 0.623 [0.572, 0.671] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 84 | 89 | 38 | 39 |
| CNN + ECA, mean pool | 95 | 78 | 37 | 40 |
