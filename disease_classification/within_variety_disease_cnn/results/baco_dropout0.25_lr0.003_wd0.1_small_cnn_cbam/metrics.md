# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.585 [0.573, 0.597] | 0.710 [0.692, 0.720] | 0.489 [0.482, 0.504] | 0.514 [0.503, 0.524] | 0.596 [0.583, 0.604] |
| CNN + CBAM, mean pool | 0.548 [0.516, 0.581] | 0.533 [0.495, 0.579] | 0.560 [0.518, 0.603] | 0.479 [0.446, 0.513] | 0.504 [0.471, 0.540] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76 | 31 | 72 | 69 |
| CNN + CBAM, mean pool | 57 | 50 | 62 | 79 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 [0.456, 0.548] | 0.378 [0.319, 0.437] | 0.646 [0.584, 0.717] | 0.560 [0.500, 0.625] | 0.451 [0.391, 0.509] |
| CNN + CBAM, mean pool | 0.496 [0.448, 0.540] | 0.504 [0.437, 0.570] | 0.487 [0.425, 0.549] | 0.540 [0.492, 0.585] | 0.521 [0.465, 0.573] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 51 | 84 | 40 | 73 |
| CNN + CBAM, mean pool | 68 | 67 | 58 | 55 |
