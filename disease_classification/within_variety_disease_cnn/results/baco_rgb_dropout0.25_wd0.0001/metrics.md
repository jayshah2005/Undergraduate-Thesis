# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.524 [0.496, 0.553] | 0.327 [0.280, 0.374] | 0.674 [0.638, 0.709] | 0.432 [0.386, 0.478] | 0.372 [0.326, 0.419] |
| CNN, mean pool | 0.415 [0.383, 0.452] | 0.290 [0.243, 0.336] | 0.511 [0.461, 0.560] | 0.310 [0.270, 0.351] | 0.300 [0.259, 0.341] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 35 | 72 | 46 | 95 |
| CNN, mean pool | 31 | 76 | 69 | 72 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.452, 0.536] | 0.356 [0.304, 0.415] | 0.655 [0.584, 0.726] | 0.552 [0.494, 0.618] | 0.432 [0.380, 0.489] |
| CNN, mean pool | 0.516 [0.472, 0.565] | 0.326 [0.267, 0.393] | 0.743 [0.681, 0.814] | 0.603 [0.527, 0.685] | 0.423 [0.357, 0.491] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 48 | 87 | 39 | 74 |
| CNN, mean pool | 44 | 91 | 29 | 84 |
