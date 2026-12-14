# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.577 [0.548, 0.605] | 0.607 [0.561, 0.654] | 0.553 [0.518, 0.589] | 0.508 [0.481, 0.535] | 0.553 [0.519, 0.586] |
| CNN + ECA, mean pool | 0.569 [0.548, 0.589] | 0.505 [0.477, 0.542] | 0.617 [0.589, 0.638] | 0.500 [0.477, 0.523] | 0.502 [0.477, 0.530] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 65 | 42 | 63 | 78 |
| CNN + ECA, mean pool | 54 | 53 | 54 | 87 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.508 [0.464, 0.556] | 0.511 [0.452, 0.578] | 0.504 [0.434, 0.575] | 0.552 [0.508, 0.600] | 0.531 [0.480, 0.582] |
| CNN + ECA, mean pool | 0.480 [0.423, 0.536] | 0.311 [0.237, 0.385] | 0.681 [0.602, 0.761] | 0.538 [0.449, 0.625] | 0.394 [0.311, 0.469] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69 | 66 | 56 | 57 |
| CNN + ECA, mean pool | 42 | 93 | 36 | 77 |
