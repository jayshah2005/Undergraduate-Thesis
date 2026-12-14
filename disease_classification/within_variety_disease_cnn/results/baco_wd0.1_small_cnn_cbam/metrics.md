# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.613 [0.581, 0.645] | 0.645 [0.598, 0.692] | 0.589 [0.546, 0.631] | 0.543 [0.512, 0.577] | 0.590 [0.554, 0.622] |
| CNN + CBAM, mean pool | 0.581 [0.569, 0.593] | 0.701 [0.673, 0.720] | 0.489 [0.482, 0.504] | 0.510 [0.500, 0.521] | 0.591 [0.571, 0.604] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 69 | 38 | 58 | 83 |
| CNN + CBAM, mean pool | 75 | 32 | 72 | 69 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.512 [0.468, 0.553] | 0.452 [0.393, 0.511] | 0.584 [0.522, 0.646] | 0.565 [0.515, 0.611] | 0.502 [0.448, 0.553] |
| CNN + CBAM, mean pool | 0.504 [0.476, 0.532] | 0.652 [0.607, 0.696] | 0.327 [0.283, 0.372] | 0.537 [0.515, 0.558] | 0.589 [0.560, 0.616] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61 | 74 | 47 | 66 |
| CNN + CBAM, mean pool | 88 | 47 | 76 | 37 |
