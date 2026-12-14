# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.597 [0.577, 0.617] | 0.710 [0.682, 0.738] | 0.511 [0.489, 0.539] | 0.524 [0.507, 0.542] | 0.603 [0.582, 0.623] |
| CNN + CBAM, mean pool | 0.589 [0.573, 0.605] | 0.701 [0.673, 0.720] | 0.504 [0.482, 0.532] | 0.517 [0.503, 0.531] | 0.595 [0.577, 0.610] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 76 | 31 | 69 | 72 |
| CNN + CBAM, mean pool | 75 | 32 | 70 | 71 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.500 [0.456, 0.544] | 0.526 [0.459, 0.593] | 0.469 [0.407, 0.531] | 0.542 [0.500, 0.586] | 0.534 [0.483, 0.583] |
| CNN + CBAM, mean pool | 0.500 [0.452, 0.548] | 0.533 [0.467, 0.600] | 0.460 [0.389, 0.531] | 0.541 [0.496, 0.586] | 0.537 [0.484, 0.587] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 71 | 64 | 60 | 53 |
| CNN + CBAM, mean pool | 72 | 63 | 61 | 52 |
