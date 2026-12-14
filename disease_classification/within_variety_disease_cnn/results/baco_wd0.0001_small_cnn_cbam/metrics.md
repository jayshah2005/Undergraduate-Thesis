# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.577 [0.565, 0.593] | 0.495 [0.467, 0.533] | 0.638 [0.624, 0.645] | 0.510 [0.495, 0.528] | 0.502 [0.481, 0.526] |
| CNN + CBAM, mean pool | 0.585 [0.560, 0.609] | 0.654 [0.617, 0.692] | 0.532 [0.504, 0.567] | 0.515 [0.493, 0.537] | 0.576 [0.548, 0.603] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 53 | 54 | 51 | 90 |
| CNN + CBAM, mean pool | 70 | 37 | 66 | 75 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.480 [0.435, 0.524] | 0.422 [0.363, 0.481] | 0.549 [0.478, 0.611] | 0.528 [0.477, 0.577] | 0.469 [0.416, 0.520] |
| CNN + CBAM, mean pool | 0.492 [0.440, 0.544] | 0.496 [0.422, 0.570] | 0.487 [0.416, 0.558] | 0.536 [0.484, 0.586] | 0.515 [0.452, 0.574] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 57 | 78 | 51 | 62 |
| CNN + CBAM, mean pool | 67 | 68 | 58 | 55 |
