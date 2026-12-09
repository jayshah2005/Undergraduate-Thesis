# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.585 [0.548, 0.621] | 0.636 [0.570, 0.701] | 0.546 [0.504, 0.596] | 0.515 [0.481, 0.550] | 0.569 [0.525, 0.612] |
| CNN, mean pool | 0.573 [0.544, 0.601] | 0.598 [0.551, 0.645] | 0.553 [0.518, 0.589] | 0.504 [0.477, 0.532] | 0.547 [0.513, 0.581] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68 | 39 | 64 | 77 |
| CNN, mean pool | 64 | 43 | 63 | 78 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.544 [0.488, 0.601] | 0.474 [0.400, 0.548] | 0.628 [0.540, 0.717] | 0.604 [0.538, 0.673] | 0.531 [0.467, 0.593] |
| CNN, mean pool | 0.528 [0.476, 0.581] | 0.407 [0.341, 0.474] | 0.673 [0.593, 0.743] | 0.598 [0.528, 0.670] | 0.485 [0.416, 0.548] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 64 | 71 | 42 | 71 |
| CNN, mean pool | 55 | 80 | 37 | 76 |
