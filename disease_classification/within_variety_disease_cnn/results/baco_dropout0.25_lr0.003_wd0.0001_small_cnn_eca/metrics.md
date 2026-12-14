# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.573 [0.560, 0.585] | 0.486 [0.467, 0.514] | 0.638 [0.624, 0.645] | 0.505 [0.490, 0.519] | 0.495 [0.478, 0.516] |
| CNN + ECA, mean pool | 0.577 [0.556, 0.597] | 0.514 [0.486, 0.551] | 0.624 [0.603, 0.645] | 0.509 [0.486, 0.532] | 0.512 [0.486, 0.543] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 52 | 55 | 51 | 90 |
| CNN + ECA, mean pool | 55 | 52 | 53 | 88 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.500 [0.464, 0.540] | 0.578 [0.526, 0.630] | 0.407 [0.354, 0.460] | 0.538 [0.507, 0.570] | 0.557 [0.516, 0.597] |
| CNN + ECA, mean pool | 0.516 [0.476, 0.552] | 0.556 [0.504, 0.607] | 0.469 [0.416, 0.522] | 0.556 [0.520, 0.590] | 0.556 [0.515, 0.597] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78 | 57 | 67 | 46 |
| CNN + ECA, mean pool | 75 | 60 | 60 | 53 |
