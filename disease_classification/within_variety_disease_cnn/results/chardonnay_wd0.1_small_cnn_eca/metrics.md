# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.548 [0.524, 0.572] | 0.615 [0.582, 0.639] | 0.484 [0.445, 0.523] | 0.532 [0.510, 0.556] | 0.570 [0.545, 0.593] |
| CNN + ECA, mean pool | 0.568 [0.540, 0.596] | 0.525 [0.484, 0.566] | 0.609 [0.570, 0.641] | 0.561 [0.530, 0.592] | 0.542 [0.509, 0.573] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 75 | 47 | 66 | 62 |
| CNN + ECA, mean pool | 64 | 58 | 50 | 78 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.660 [0.612, 0.704] | 0.477 [0.398, 0.557] | 0.759 [0.704, 0.815] | 0.519 [0.447, 0.590] | 0.497 [0.425, 0.563] |
| CNN + ECA, mean pool | 0.520 [0.476, 0.564] | 0.591 [0.523, 0.659] | 0.481 [0.426, 0.537] | 0.382 [0.344, 0.421] | 0.464 [0.416, 0.511] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 42 | 46 | 39 | 123 |
| CNN + ECA, mean pool | 52 | 36 | 84 | 78 |
