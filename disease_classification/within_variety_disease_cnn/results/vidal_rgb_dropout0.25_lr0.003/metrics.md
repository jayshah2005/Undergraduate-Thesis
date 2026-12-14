# Disease CNN: CNN, Vidal, RGB: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.484 [0.448, 0.516] | 0.385 [0.269, 0.500] | 0.496 [0.460, 0.531] | 0.081 [0.057, 0.105] | 0.134 [0.094, 0.173] |
| CNN, mean pool | 0.400 [0.376, 0.428] | 0.462 [0.462, 0.462] | 0.393 [0.366, 0.424] | 0.081 [0.078, 0.085] | 0.138 [0.133, 0.144] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 10 | 16 | 113 | 111 |
| CNN, mean pool | 12 | 14 | 136 | 88 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.540 [0.488, 0.592] | 0.509 [0.445, 0.572] | 0.610 [0.519, 0.701] | 0.746 [0.696, 0.797] | 0.605 [0.550, 0.658] |
| CNN, mean pool | 0.456 [0.408, 0.504] | 0.387 [0.335, 0.445] | 0.610 [0.519, 0.701] | 0.691 [0.632, 0.748] | 0.496 [0.443, 0.551] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 88 | 85 | 30 | 47 |
| CNN, mean pool | 67 | 106 | 30 | 47 |
