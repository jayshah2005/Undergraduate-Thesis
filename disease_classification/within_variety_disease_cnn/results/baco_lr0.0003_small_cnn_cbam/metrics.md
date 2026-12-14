# Disease CNN: CNN + CBAM, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.597 [0.560, 0.633] | 0.430 [0.374, 0.495] | 0.723 [0.681, 0.773] | 0.541 [0.489, 0.598] | 0.479 [0.428, 0.533] |
| CNN + CBAM, mean pool | 0.560 [0.536, 0.585] | 0.505 [0.477, 0.542] | 0.603 [0.567, 0.638] | 0.491 [0.465, 0.519] | 0.498 [0.472, 0.525] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 46 | 61 | 39 | 102 |
| CNN + CBAM, mean pool | 54 | 53 | 56 | 85 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.516 [0.468, 0.565] | 0.548 [0.481, 0.622] | 0.478 [0.416, 0.540] | 0.556 [0.512, 0.602] | 0.552 [0.498, 0.605] |
| CNN + CBAM, mean pool | 0.476 [0.427, 0.524] | 0.474 [0.415, 0.541] | 0.478 [0.407, 0.540] | 0.520 [0.472, 0.568] | 0.496 [0.444, 0.547] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 74 | 61 | 59 | 54 |
| CNN + CBAM, mean pool | 64 | 71 | 59 | 54 |
