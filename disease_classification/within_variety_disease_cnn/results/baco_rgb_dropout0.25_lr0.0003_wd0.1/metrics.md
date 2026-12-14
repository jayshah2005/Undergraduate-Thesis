# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.427 [0.395, 0.460] | 0.374 [0.318, 0.430] | 0.468 [0.426, 0.511] | 0.348 [0.310, 0.384] | 0.360 [0.316, 0.404] |
| CNN, mean pool | 0.431 [0.399, 0.464] | 0.168 [0.121, 0.215] | 0.631 [0.582, 0.681] | 0.257 [0.194, 0.316] | 0.203 [0.149, 0.258] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 67 | 75 | 66 |
| CNN, mean pool | 18 | 89 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.500 [0.456, 0.548] | 0.326 [0.267, 0.385] | 0.708 [0.646, 0.779] | 0.571 [0.500, 0.650] | 0.415 [0.356, 0.474] |
| CNN, mean pool | 0.516 [0.472, 0.565] | 0.333 [0.274, 0.400] | 0.735 [0.664, 0.805] | 0.600 [0.524, 0.681] | 0.429 [0.365, 0.495] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 44 | 91 | 33 | 80 |
| CNN, mean pool | 45 | 90 | 30 | 83 |
