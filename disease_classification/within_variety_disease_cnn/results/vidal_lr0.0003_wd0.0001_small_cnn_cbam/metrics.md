# Disease CNN: CNN + CBAM, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.432 [0.388, 0.472] | 0.269 [0.192, 0.385] | 0.451 [0.406, 0.496] | 0.054 [0.038, 0.073] | 0.090 [0.064, 0.122] |
| CNN + CBAM, mean pool | 0.384 [0.340, 0.428] | 0.538 [0.423, 0.654] | 0.366 [0.321, 0.411] | 0.090 [0.071, 0.108] | 0.154 [0.121, 0.186] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 7 | 19 | 123 | 101 |
| CNN + CBAM, mean pool | 14 | 12 | 142 | 82 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.520 [0.476, 0.564] | 0.526 [0.474, 0.578] | 0.506 [0.429, 0.584] | 0.705 [0.664, 0.746] | 0.603 [0.555, 0.646] |
| CNN + CBAM, mean pool | 0.552 [0.504, 0.600] | 0.566 [0.503, 0.630] | 0.519 [0.429, 0.597] | 0.726 [0.684, 0.767] | 0.636 [0.586, 0.684] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 91 | 82 | 38 | 39 |
| CNN + CBAM, mean pool | 98 | 75 | 37 | 40 |
