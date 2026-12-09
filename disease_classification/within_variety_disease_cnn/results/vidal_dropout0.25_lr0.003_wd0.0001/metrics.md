# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.588 [0.548, 0.628] | 0.231 [0.115, 0.346] | 0.629 [0.585, 0.674] | 0.067 [0.038, 0.101] | 0.104 [0.057, 0.157] |
| CNN, mean pool | 0.300 [0.272, 0.332] | 0.538 [0.423, 0.654] | 0.272 [0.241, 0.308] | 0.079 [0.062, 0.095] | 0.138 [0.109, 0.165] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 6 | 20 | 83 | 141 |
| CNN, mean pool | 14 | 12 | 163 | 61 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.544 [0.500, 0.588] | 0.578 [0.520, 0.636] | 0.468 [0.403, 0.532] | 0.709 [0.674, 0.740] | 0.637 [0.591, 0.679] |
| CNN, mean pool | 0.520 [0.476, 0.568] | 0.503 [0.445, 0.561] | 0.558 [0.481, 0.636] | 0.719 [0.677, 0.762] | 0.592 [0.540, 0.638] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 100 | 73 | 41 | 36 |
| CNN, mean pool | 87 | 86 | 34 | 43 |
