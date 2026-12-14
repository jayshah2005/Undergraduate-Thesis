# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.415 [0.375, 0.460] | 0.523 [0.449, 0.589] | 0.333 [0.284, 0.390] | 0.373 [0.336, 0.410] | 0.436 [0.386, 0.483] |
| CNN, mean pool | 0.472 [0.423, 0.516] | 0.449 [0.383, 0.514] | 0.489 [0.433, 0.546] | 0.400 [0.350, 0.447] | 0.423 [0.366, 0.477] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 56 | 51 | 94 | 47 |
| CNN, mean pool | 48 | 59 | 72 | 69 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.532 [0.484, 0.585] | 0.407 [0.341, 0.474] | 0.681 [0.602, 0.761] | 0.604 [0.538, 0.678] | 0.487 [0.425, 0.549] |
| CNN, mean pool | 0.520 [0.472, 0.569] | 0.400 [0.341, 0.459] | 0.664 [0.593, 0.735] | 0.587 [0.525, 0.656] | 0.476 [0.418, 0.534] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 55 | 80 | 36 | 77 |
| CNN, mean pool | 54 | 81 | 38 | 75 |
