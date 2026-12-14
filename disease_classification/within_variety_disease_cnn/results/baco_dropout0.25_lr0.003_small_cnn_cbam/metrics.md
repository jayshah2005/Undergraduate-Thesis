# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.573 [0.552, 0.597] | 0.654 [0.617, 0.692] | 0.511 [0.489, 0.539] | 0.504 [0.485, 0.526] | 0.569 [0.542, 0.595] |
| CNN + CBAM, mean pool | 0.569 [0.548, 0.589] | 0.505 [0.477, 0.542] | 0.617 [0.589, 0.638] | 0.500 [0.477, 0.523] | 0.502 [0.478, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 70 | 37 | 69 | 72 |
| CNN + CBAM, mean pool | 54 | 53 | 54 | 87 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.532 [0.488, 0.581] | 0.489 [0.430, 0.548] | 0.584 [0.522, 0.646] | 0.584 [0.536, 0.636] | 0.532 [0.479, 0.585] |
| CNN + CBAM, mean pool | 0.460 [0.411, 0.508] | 0.452 [0.385, 0.519] | 0.469 [0.398, 0.540] | 0.504 [0.452, 0.555] | 0.477 [0.418, 0.531] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66 | 69 | 47 | 66 |
| CNN + CBAM, mean pool | 61 | 74 | 60 | 53 |
