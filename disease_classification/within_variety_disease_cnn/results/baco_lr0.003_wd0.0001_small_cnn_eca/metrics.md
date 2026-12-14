# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.577 [0.548, 0.605] | 0.542 [0.495, 0.589] | 0.603 [0.567, 0.638] | 0.509 [0.477, 0.541] | 0.525 [0.486, 0.564] |
| CNN + ECA, mean pool | 0.577 [0.560, 0.593] | 0.486 [0.467, 0.514] | 0.645 [0.617, 0.674] | 0.510 [0.490, 0.531] | 0.498 [0.479, 0.521] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 58 | 49 | 56 | 85 |
| CNN + ECA, mean pool | 52 | 55 | 50 | 91 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.516 [0.472, 0.565] | 0.504 [0.437, 0.563] | 0.531 [0.460, 0.593] | 0.562 [0.516, 0.610] | 0.531 [0.480, 0.584] |
| CNN + ECA, mean pool | 0.492 [0.448, 0.536] | 0.415 [0.356, 0.474] | 0.584 [0.513, 0.646] | 0.544 [0.491, 0.598] | 0.471 [0.414, 0.525] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68 | 67 | 53 | 60 |
| CNN + ECA, mean pool | 56 | 79 | 47 | 66 |
