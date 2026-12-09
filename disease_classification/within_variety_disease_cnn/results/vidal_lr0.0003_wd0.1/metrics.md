# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.396 [0.356, 0.436] | 0.346 [0.231, 0.462] | 0.402 [0.357, 0.446] | 0.063 [0.043, 0.085] | 0.107 [0.073, 0.144] |
| CNN, mean pool | 0.412 [0.368, 0.456] | 0.462 [0.346, 0.577] | 0.406 [0.362, 0.451] | 0.083 [0.061, 0.104] | 0.140 [0.104, 0.175] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 9 | 17 | 134 | 90 |
| CNN, mean pool | 12 | 14 | 133 | 91 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.476 [0.440, 0.512] | 0.468 [0.422, 0.514] | 0.494 [0.429, 0.558] | 0.675 [0.638, 0.710] | 0.553 [0.512, 0.593] |
| CNN, mean pool | 0.500 [0.460, 0.536] | 0.503 [0.457, 0.549] | 0.494 [0.429, 0.558] | 0.690 [0.656, 0.723] | 0.582 [0.542, 0.618] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 81 | 92 | 39 | 38 |
| CNN, mean pool | 87 | 86 | 39 | 38 |
