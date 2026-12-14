# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.592 [0.560, 0.624] | 0.192 [0.115, 0.308] | 0.638 [0.603, 0.674] | 0.058 [0.035, 0.088] | 0.089 [0.054, 0.133] |
| CNN + CBAM, mean pool | 0.420 [0.372, 0.468] | 0.538 [0.423, 0.654] | 0.406 [0.357, 0.455] | 0.095 [0.073, 0.116] | 0.162 [0.125, 0.197] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 5 | 21 | 81 | 143 |
| CNN + CBAM, mean pool | 14 | 12 | 133 | 91 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.476 [0.432, 0.520] | 0.434 [0.382, 0.486] | 0.571 [0.494, 0.649] | 0.694 [0.647, 0.739] | 0.534 [0.483, 0.582] |
| CNN + CBAM, mean pool | 0.540 [0.488, 0.588] | 0.555 [0.491, 0.613] | 0.506 [0.416, 0.584] | 0.716 [0.674, 0.757] | 0.625 [0.573, 0.671] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 75 | 98 | 33 | 44 |
| CNN + CBAM, mean pool | 96 | 77 | 38 | 39 |
