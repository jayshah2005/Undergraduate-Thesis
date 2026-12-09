# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.408 [0.368, 0.448] | 0.538 [0.423, 0.654] | 0.393 [0.353, 0.433] | 0.093 [0.075, 0.111] | 0.159 [0.128, 0.190] |
| CNN, mean pool | 0.400 [0.360, 0.440] | 0.500 [0.385, 0.615] | 0.388 [0.344, 0.433] | 0.087 [0.067, 0.107] | 0.148 [0.114, 0.182] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 14 | 12 | 136 | 88 |
| CNN, mean pool | 13 | 13 | 137 | 87 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.536 [0.484, 0.584] | 0.514 [0.457, 0.572] | 0.584 [0.494, 0.675] | 0.736 [0.686, 0.786] | 0.605 [0.552, 0.652] |
| CNN, mean pool | 0.496 [0.452, 0.540] | 0.474 [0.422, 0.526] | 0.545 [0.468, 0.623] | 0.701 [0.658, 0.746] | 0.566 [0.516, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 89 | 84 | 32 | 45 |
| CNN, mean pool | 82 | 91 | 35 | 42 |
