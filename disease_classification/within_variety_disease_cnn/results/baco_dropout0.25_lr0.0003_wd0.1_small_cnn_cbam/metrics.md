# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.585 [0.560, 0.609] | 0.701 [0.664, 0.729] | 0.496 [0.461, 0.532] | 0.514 [0.493, 0.534] | 0.593 [0.569, 0.614] |
| CNN + CBAM, mean pool | 0.597 [0.577, 0.617] | 0.701 [0.673, 0.720] | 0.518 [0.489, 0.546] | 0.524 [0.507, 0.543] | 0.600 [0.580, 0.616] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 75 | 32 | 71 | 70 |
| CNN + CBAM, mean pool | 75 | 32 | 68 | 73 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.480 [0.423, 0.536] | 0.578 [0.504, 0.652] | 0.363 [0.283, 0.442] | 0.520 [0.474, 0.567] | 0.547 [0.491, 0.603] |
| CNN + CBAM, mean pool | 0.484 [0.440, 0.528] | 0.504 [0.437, 0.570] | 0.460 [0.398, 0.522] | 0.527 [0.484, 0.569] | 0.515 [0.465, 0.564] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 78 | 57 | 72 | 41 |
| CNN + CBAM, mean pool | 68 | 67 | 61 | 52 |
