# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.588 [0.548, 0.628] | 0.308 [0.192, 0.423] | 0.621 [0.580, 0.661] | 0.086 [0.056, 0.116] | 0.134 [0.086, 0.179] |
| CNN + CBAM, mean pool | 0.460 [0.420, 0.500] | 0.423 [0.346, 0.538] | 0.464 [0.420, 0.504] | 0.084 [0.066, 0.102] | 0.140 [0.110, 0.171] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8 | 18 | 85 | 139 |
| CNN + CBAM, mean pool | 11 | 15 | 120 | 104 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.492 [0.444, 0.540] | 0.451 [0.387, 0.514] | 0.584 [0.506, 0.662] | 0.709 [0.660, 0.755] | 0.551 [0.496, 0.605] |
| CNN + CBAM, mean pool | 0.552 [0.508, 0.596] | 0.578 [0.526, 0.636] | 0.494 [0.416, 0.571] | 0.719 [0.682, 0.757] | 0.641 [0.597, 0.684] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 78 | 95 | 32 | 45 |
| CNN + CBAM, mean pool | 100 | 73 | 39 | 38 |
