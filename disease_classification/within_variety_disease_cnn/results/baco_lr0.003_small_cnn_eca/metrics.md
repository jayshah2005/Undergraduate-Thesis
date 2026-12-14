# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.569 [0.548, 0.585] | 0.495 [0.467, 0.523] | 0.624 [0.603, 0.645] | 0.500 [0.478, 0.519] | 0.498 [0.476, 0.523] |
| CNN + ECA, mean pool | 0.565 [0.552, 0.577] | 0.477 [0.467, 0.495] | 0.631 [0.610, 0.645] | 0.495 [0.481, 0.510] | 0.486 [0.474, 0.502] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 53 | 54 | 53 | 88 |
| CNN + ECA, mean pool | 51 | 56 | 52 | 89 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.484 [0.435, 0.536] | 0.474 [0.407, 0.541] | 0.496 [0.425, 0.566] | 0.529 [0.479, 0.581] | 0.500 [0.443, 0.556] |
| CNN + ECA, mean pool | 0.520 [0.472, 0.573] | 0.430 [0.356, 0.504] | 0.628 [0.558, 0.699] | 0.580 [0.520, 0.640] | 0.494 [0.427, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 64 | 71 | 57 | 56 |
| CNN + ECA, mean pool | 58 | 77 | 42 | 71 |
