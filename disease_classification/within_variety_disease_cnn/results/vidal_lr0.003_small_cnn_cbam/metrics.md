# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.536 [0.496, 0.576] | 0.308 [0.192, 0.423] | 0.562 [0.518, 0.607] | 0.075 [0.051, 0.106] | 0.121 [0.080, 0.171] |
| CNN + CBAM, mean pool | 0.508 [0.464, 0.552] | 0.308 [0.192, 0.423] | 0.531 [0.487, 0.580] | 0.071 [0.044, 0.099] | 0.115 [0.071, 0.162] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 8 | 18 | 98 | 126 |
| CNN + CBAM, mean pool | 8 | 18 | 105 | 119 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.460 [0.412, 0.504] | 0.405 [0.347, 0.462] | 0.584 [0.506, 0.662] | 0.686 [0.633, 0.737] | 0.509 [0.452, 0.561] |
| CNN + CBAM, mean pool | 0.504 [0.460, 0.548] | 0.480 [0.428, 0.538] | 0.558 [0.481, 0.636] | 0.709 [0.664, 0.754] | 0.572 [0.523, 0.622] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70 | 103 | 32 | 45 |
| CNN + CBAM, mean pool | 83 | 90 | 34 | 43 |
